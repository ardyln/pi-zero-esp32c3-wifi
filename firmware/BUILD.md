# ESP32-C3 firmware

ESP-Hosted-Linux's `network_adapter`, built for `esp32c3` with the SPI
transport. Tested build: esp-hosted-linux `ae48e1d` (2026-11-28), ESP-IDF v6.1
at `fff9895c82d744c7237be8847347bdd1b07c6643` (the revision pinned in
`esp/esp_driver/.env`), firmware version NG-1.0.6.

Espressif's `setup.sh` installs the toolchains for every chip. The steps below
do the same for the C3 only (about 5 GB, mostly the ESP-IDF checkout and its
Python environment).

```sh
export IDF_TOOLS_PATH=$PWD/idf-tools          # keeps the toolchain in this folder
git clone --depth 1 https://github.com/espressif/esp-hosted-linux.git
cd esp-hosted-linux/esp/esp_driver
. ./.env                                       # IDF_TAG, IDF_COMMIT
git clone --branch "$IDF_TAG" --depth 100 https://github.com/espressif/esp-idf.git esp-idf
cd esp-idf
git checkout "$IDF_COMMIT"
git submodule update --init --depth 1 --recursive
git apply --recount ../lib/rom.patch ../lib/esp32c5_sdio_slave.patch
grep -q "config OPENTHREAD_RCP_CUSTOM" components/openthread/Kconfig \
  || git apply --recount ../lib/idf-openthread-custom-rcp-v6.1.patch
./install.sh esp32c3
cd ..
. ./esp-idf/export.sh
cd network_adapter
idf.py set-target esp32c3
idf.py build
```

No `menuconfig` changes are needed: on the C3 the transport defaults to SPI,
Handshake to GPIO3 and Data Ready to GPIO4. Check with:

```sh
grep -E "^CONFIG_ESP_SPI_HOST_INTERFACE|^CONFIG_ESP_SPI_GPIO" sdkconfig
```

## Flash

Disconnect the C3's 5V wire from the Pi (Pi off), plug the C3's USB-C into the
computer (it appears as `303a:1001`, `/dev/ttyACM0`), then:

```sh
idf.py -p /dev/ttyACM0 flash
```

If the board doesn't show up at all, try a cable that is known to carry data,
another port, or download mode (hold BOOT, tap RST, release BOOT).

A good boot log (`idf.py -p /dev/ttyACM0 monitor`) ends with:

```
FW_SPI: SPI Ctrl:1 mode: 2, GPIOs: MOSI: 7, MISO: 2, CS: 10, CLK: 6 HS: 3 DR: 4
FW_MAIN: Initial set up done
```

## Lower transmit power in firmware (optional)

Instead of the udev rule, cap the power in the firmware: `idf.py menuconfig` →
Component config → PHY → Max WiFi TX power (`CONFIG_ESP_PHY_MAX_WIFI_TX_POWER`),
e.g. 8.
