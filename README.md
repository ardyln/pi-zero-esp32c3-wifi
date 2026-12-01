# pi-zero-esp32c3-wifi

Wi-Fi for a Raspberry Pi Zero W whose onboard Wi-Fi has failed, using an
**ESP32-C3 Super Mini** as a Wi-Fi co-processor over SPI. The Pi gets an
ordinary `wlan0` (cfg80211, NetworkManager, wpa_supplicant), driven by
Espressif's [ESP-Hosted-Linux](https://github.com/espressif/esp-hosted-linux)
driver. A 1.5" SSD1351 OLED keeps working on the same SPI bus.

![Wiring](diagrams/wiring-p2p.png)

Status: working since 2026-12-02 on a Pi Zero W (Raspberry Pi OS Trixie Lite
32-bit, kernel 6.18.60+rpt-rpi-v6). About 10 ms to the router; on the LAN
~0.9 MB/s down and ~0.8 MB/s up (~7 Mbit/s) at a 20 MHz SPI clock and 13 dBm
transmit power. It comes up on its own at boot.

## Why

The Zero W's own Wi-Fi chip (BCM43438 on SDIO) fails intermittently: the
firmware loads, then SDIO times out ("dongle is not responding"). A ~180 TL
ESP32-C3 board gives it Wi-Fi again without giving up the single USB port.

## What's here

| Path | What |
|---|---|
| `driver/` | ESP-Hosted-Linux host driver source, **unmodified**, from esp-hosted-linux commit `ae48e1d` (2026-11-28), plus `dkms.conf` so it rebuilds on kernel updates |
| `overlay/esp32-spi-ce1.dts` | Device-tree overlay: ESP on SPI0 **CE1**, Handshake GPIO22, Data Ready **GPIO23**, no reset line, 10 MHz cap (raise with `max_frequency=`) |
| `udev/90-esp32c3-txpower.rules` | Limits the C3's transmit power to 13 dBm (see *Known issues*) |
| `firmware/BUILD.md` | How to build and flash the ESP32-C3 firmware |
| `diagrams/` | Wiring diagrams (PNG + SVG) and the scripts that draw them |

## Wiring

Pi header pin → ESP32-C3 Super Mini (labels as printed on the board):

| Pi pin | Pi function | ESP32-C3 | Role |
|---|---|---|---|
| 2 | 5V | 5V | power |
| 25 | GND | GND | ground |
| 19 | GPIO10 MOSI | GPIO7 | MOSI (shared with OLED DIN) |
| 21 | GPIO9 MISO | GPIO2 | MISO |
| 23 | GPIO11 SCLK | GPIO6 | SCLK (shared with OLED CLK) |
| 26 | GPIO7 CE1 | GPIO10 | chip select |
| 15 | GPIO22 | GPIO3 | Handshake (ESP → Pi) |
| 16 | GPIO23 | GPIO4 | Data Ready (ESP → Pi) |

- Espressif's reference Pi wiring uses CE0 and GPIO27 for Data Ready. Here the
  OLED (`dtoverlay=ssd1351-spi,dc_pin=25,reset_pin=27`) already owns CE0 and
  GPIO27, so the ESP moves to CE1 and Data Ready to GPIO23. Without an OLED you
  can use the same overlay as is.
- Pins 19 and 23 carry both devices: join the OLED wire and the ESP wire in one
  breadboard row and run one jumper to the pin.
- The Super Mini has no EN/reset pin broken out. No reset wire is needed: the
  driver restarts the ESP over SPI (`CMD_HOST_REBOOT`).
- Power the C3 from the Pi's 5V (pin 2), not its 3.3V rail. Leave the C3's
  GPIO8 (LED) and GPIO9 (BOOT button) free.
- Ignore the SCK/MISO/MOSI labels some shops print for the Super Mini
  (GPIO8/9/10, Arduino defaults); ESP-Hosted uses the pins above.
- Optional: 10 kΩ from the C3's GPIO10 to its 3V3 (chip-select pull-up).

## Setup

### 1. ESP32-C3 firmware

Build and flash ESP-Hosted's `network_adapter` for `esp32c3`. SPI is the
default transport on the C3, with Handshake GPIO3 and Data Ready GPIO4, so no
configuration changes are needed. Steps: [firmware/BUILD.md](firmware/BUILD.md).

While flashing over the C3's USB-C, disconnect its 5V wire from the Pi (and keep
the Pi off), so the laptop's USB power and the Pi's 5V are never joined.

### 2. Driver (DKMS) on the Pi

```sh
sudo apt install dkms linux-headers-rpi-v6 device-tree-compiler iw
sudo cp -r driver /usr/src/esp32-spi-ng1.0.6
sudo dkms add esp32-spi/ng1.0.6
sudo dkms install esp32-spi/ng1.0.6      # ~6 min on a Zero W
```

The module declares the `espressif,esp32-spi` device-tree match, so the
kernel loads it at boot once the overlay is in place. DKMS rebuilds it for new
kernels (the matching `linux-headers` must be installed).

### 3. Overlay and config

```sh
dtc -@ -I dts -O dtb -o esp32-spi-ce1.dtbo overlay/esp32-spi-ce1.dts
sudo install -m644 esp32-spi-ce1.dtbo /boot/firmware/overlays/
sudo cp /boot/firmware/config.txt /boot/firmware/config.txt.bak
printf '%s\n' 'dtoverlay=disable-wifi' 'dtoverlay=esp32-spi-ce1,max_frequency=20000000' | sudo tee -a /boot/firmware/config.txt
```

`disable-wifi` switches off the broken onboard chip so it doesn't compete for
`wlan0`. `dtparam=spi=on` isn't needed when another SPI overlay (here the
OLED's) already enables SPI0; without one, add it.

### 4. Transmit-power rule

```sh
sudo install -m644 udev/90-esp32c3-txpower.rules /etc/udev/rules.d/
sudo reboot
```

### 5. Check

```sh
lsmod | grep esp32_spi
sudo dmesg | grep esp32_spi          # "Chipset=ESP32-C3 ... detected over SPI"
iw dev wlan0 info | grep txpower      # 13.00 dBm
nmcli dev wifi connect "<SSID>" --ask
```

## Known issues and lessons

**The Super Mini won't associate at full transmit power.** It authenticated,
then dropped within ~1 s every time (`Drop DISCONNECT_EVENT for unexpected
generation`, wpa_supplicant `auth_failures`, NetworkManager "could not be
found"). Lowering the power fixed it on the first attempt. This matches the
widely reported antenna problem of ESP32-C3 Super Mini clones. The first boot
connected at 20 dBm by luck; after a reboot it failed ~10 times in a row. The
driver supports `iw ... txpower limit`, not `fixed`. A sweep (fresh association
plus 3 minutes of LAN traffic at each level, SPI at 10 MHz):

| TX power | Associates | Down | Up |
|---|---|---|---|
| 8 dBm | yes | 0.50 MB/s | 0.48 MB/s |
| 11 dBm | yes | 0.54 MB/s | 0.60 MB/s |
| 13 dBm | yes | 0.56 MB/s | 0.54 MB/s |
| 15 dBm | yes | 0.59 MB/s | 0.46 MB/s |
| 17 dBm | yes | 0.47 MB/s | **0.10 MB/s** |
| 20 dBm | **no** | | |

The udev rule sets 13 dBm: louder than needed for association, well below
where the board breaks down. Firmware alternative:
`CONFIG_ESP_PHY_MAX_WIFI_TX_POWER` in menuconfig. Your board may differ; repeat
the sweep if it misbehaves.

**Pick the AP by measured signal.** With two access points on one SSID, the
"stronger" one by NetworkManager's percentage was actually 11 dB weaker at the
Pi (`iw dev wlan0 scan`: -71 vs -60 dBm). Pinning it made the C3 unable to
associate. Check `signal:` in dBm before pinning a BSSID.

**Power.** One laptop USB 2 port (~500 mA) powering the Zero W at full CPU
(compiling the driver) plus the C3's transmit peaks (~350 mA) browned the Pi out
once. Use a proper 5 V supply on the Pi's PWR port for heavy work; the USB port
can stay connected to the laptop for gadget networking.

**SPI clock.** The overlay's default cap is 10 MHz (the driver asks for 30);
the setup above raises it to 20 MHz with `max_frequency=20000000`. With ~15 cm
jumper wires and the OLED on the same bus: 10 MHz ≈ 0.6 MB/s each way, 20 MHz
≈ 0.9 MB/s down / 0.8 MB/s up, no checksum errors or resets in `dmesg`. The
occasional Wi-Fi drops seen during testing happened at both clocks, so they
were not caused by the bus. Shorter wires with a ground next to SCLK may
reach 30 MHz. If a new clock might break Wi-Fi on a headless Pi, keep a way
back (USB gadget networking, or a boot-time script that restores the old
`config.txt` when Wi-Fi doesn't come up).

**USB keyboard and USB networking on one port.** Raspberry Pi OS's USB
gadget setup uses `dtoverlay=dwc2,dr_mode=peripheral`, so the Zero's data port
can't host a keyboard. `dr_mode=otg` keeps gadget networking with a normal
cable to a computer and switches to host mode with an OTG adapter (tested:
gadget still enumerates in OTG mode). Power the Pi from the PWR port when it
hosts devices.

**Logs across resets.** Trixie keeps the journal in RAM only. The Zero W also
has no undervoltage detection (`vcgencmd get_throttled` stays 0x0), so a
brown-out leaves no trace. A persistent journal helps:
`/etc/systemd/journald.conf.d/persistent.conf` with `[Journal]`
`Storage=persistent` and `SystemMaxUse=50M`.

**Framebuffer numbering.** With the onboard Wi-Fi disabled, the OLED came up as
`fb0` instead of `fb1`; `fbcon=map:1` fell back to it, so the console stayed on
the OLED.

## Licence

The driver in `driver/` is Espressif's, GPL-2.0-only (some shared headers are
Apache-2.0 or dual-licensed; each file's SPDX tag is authoritative, see
`LICENSES/`). The overlay is derived from Espressif's `esp32-spi.dts`
(GPL-2.0-only). Everything else in this repository is GPL-2.0-only too
(`LICENSE`).

Not affiliated with Espressif or Raspberry Pi.
