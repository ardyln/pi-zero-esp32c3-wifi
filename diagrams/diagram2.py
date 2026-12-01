# Point-to-point wiring: Pi Zero W (header pins) -> ESP32-C3 Super Mini, existing OLED wires in grey.
W,H=1500,1110; o=[]; a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
a('<text x="40" y="44" font-size="24" font-weight="bold" fill="#222">Wiring: ESP32-C3 Super Mini as Wi-Fi for the Pi Zero W</text>')
a('<text x="40" y="70" font-size="15" fill="#555">Both boards component side up. Coloured = new wires. Grey = OLED wires already in place. ● = join two wires (breadboard row or splice).</text>')
# ---- Pi Zero W board (horizontal, SD card at the left, header along the top edge)
px,py,pw,ph=40,720,760,300
a(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18" fill="#1f7a3a"/>')
a(f'<rect x="{px-14}" y="{py+100}" width="60" height="80" rx="4" fill="#9e9e9e"/><text x="{px+60}" y="{py+214}" font-size="13" fill="#fff" text-anchor="start">micro-SD</text>')
a(f'<text x="{px+pw/2}" y="{py+200}" font-size="22" fill="#e8f5e9" text-anchor="middle" font-weight="bold">Raspberry Pi Zero W</text>')
a(f'<text x="{px+pw/2}" y="{py+228}" font-size="14" fill="#c8e6c9" text-anchor="middle">header along this edge ▲  (pin 1 = square pad, SD-card end)</text>')
hx0=px+120; pitch=30
a(f'<rect x="{hx0-16}" y="{py+8}" width="{19*pitch+32}" height="78" rx="4" fill="#222"/>')
def wx(n):
    x,_=pin(n); return x-8 if n%2 else x+8
def pin(n):
    col=(n-1)//2; x=hx0+col*pitch
    y=py+62 if n%2 else py+28     # odd = inner row (lower), even = edge row (upper)
    return x,y
oled_pins={17:"VCC",20:"GND",19:"DIN",23:"CLK",24:"CS",22:"DC",13:"RST"}
# wires: pi pin -> (c3 pad, label, colour)
esp={2:("5V","5V","#e53935"),25:("GND","GND","#212121"),19:("GPIO7","MOSI","#1e63d6"),21:("GPIO2","MISO","#8e24aa"),
23:("GPIO6","SCLK","#f9a825"),26:("GPIO10","CS","#fb8c00"),15:("GPIO3","Handshake","#2e9e44"),16:("GPIO4","Data Ready","#00acc1")}
# ---- ESP32-C3 Super Mini, rotated: USB-C to the right; top row = GPIO21..GPIO5 (left->right), bottom row = GPIO0..5V
cx,cy,cw,ch=880,300,470,190
a(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="#1b1b1b"/>')
a(f'<rect x="{cx+cw-20}" y="{cy+60}" width="70" height="70" rx="10" fill="#bdbdbd" stroke="#777"/><text x="{cx+cw+15}" y="{cy+100}" font-size="12" text-anchor="middle" fill="#333">USB-C</text>')
a(f'<rect x="{cx+170}" y="{cy+62}" width="66" height="66" fill="#333" stroke="#555"/><text x="{cx+203}" y="{cy+100}" font-size="11" text-anchor="middle" fill="#aaa">C3</text>')
a(f'<text x="{cx+cw/2-20}" y="{cy-128}" font-size="20" font-weight="bold" fill="#222" text-anchor="middle">ESP32-C3 Super Mini</text>')
a(f'<text x="{cx+cw/2-20}" y="{cy-106}" font-size="13" fill="#555" text-anchor="middle">chip side up, USB-C pointing right</text>')
top=["GPIO21","GPIO20","GPIO10","GPIO9","GPIO8","GPIO7","GPIO6","GPIO5"]
bot=["GPIO0","GPIO1","GPIO2","GPIO3","GPIO4","3V3","GND","5V"]
pp=50; pad={}
for i,(t,b) in enumerate(zip(top,bot)):
    x=cx+40+i*pp; pad[t]=(x,cy+22); pad[b]=(x,cy+ch-22)
used={v[0]:v for v in esp.values()}
for nm,(x,y) in pad.items():
    u=used.get(nm)
    a(f'<circle cx="{x}" cy="{y}" r="10" fill="{u[2] if u else "#c9a227"}" stroke="#000" stroke-width="{2 if u else 0}"/>')
    ty=y-30 if y<cy+ch/2 else y+40
    a(f'<text x="{x}" y="{ty}" font-size="12" text-anchor="middle" font-weight="{"bold" if u else "normal"}" fill="{"#000" if u else "#999"}" transform="rotate(-50 {x} {ty})">{nm}</text>' if False else
      f'<text x="{x}" y="{y+5 + (26 if y>cy+ch/2 else -18)}" font-size="11" text-anchor="middle" font-weight="{"bold" if u else "normal"}" fill="{"#fff" if not u else "#fff"}"></text>')
# pad labels inside the board edge
for nm,(x,y) in pad.items():
    u=used.get(nm); ly=y+28 if y<cy+ch/2 else y-18
    a(f'<text x="{x}" y="{ly}" font-size="11" text-anchor="middle" fill="{"#fff" if u else "#888"}" font-weight="{"bold" if u else "normal"}">{nm.replace("GPIO","")}</text>')
a(f'<text x="{cx+10}" y="{cy+ch/2+5}" font-size="11" fill="#888">GPIO no.</text>')
# ---- OLED module (top left)
ox,oy=70,110
a(f'<rect x="{ox}" y="{oy}" width="300" height="150" rx="10" fill="#1d3b6e"/>')
a(f'<rect x="{ox+90}" y="{oy+15}" width="120" height="90" fill="#000"/>')
a(f'<text x="{ox+150}" y="{oy+64}" font-size="12" fill="#8ab4f8" text-anchor="middle">OLED (already wired)</text>')
opads={}
for i,n in enumerate(["VCC","GND","DIN","CLK","CS","DC","RST"]):
    x=ox+30+i*40; y=oy+135; opads[n]=(x,y)
    a(f'<circle cx="{x}" cy="{y}" r="7" fill="#c9a227"/><text x="{x}" y="{y-14}" font-size="10" fill="#fff" text-anchor="middle">{n}</text>')
# ---- OLED grey wires: down from OLED pad to a lane, across, down to the header pin
lanes_o={"VCC":285,"GND":295,"DIN":305,"CLK":315,"CS":325,"DC":335,"RST":345}
for n,p in {v:k for k,v in oled_pins.items()}.items():
    sx,sy=opads[n]; tx,ty=pin(p); ly=lanes_o[n]+300
    w_=wx(p); a(f'<polyline points="{sx},{sy} {sx},{ly} {w_},{ly} {w_},{py+4} {tx},{ty}" fill="none" stroke="#9e9e9e" stroke-width="3" stroke-linejoin="round"/>')
# ---- ESP wires. Bottom-row pads: up from pin to lane, right, up to pad. Top-row pads: around the left of the C3 and over the top.
lane={2:560,25:575,21:590,15:605,16:620,19:240,23:225,26:210}
xturn={19:830,23:845,26:860}
for p,(nm,lab,col) in esp.items():
    sx,sy=pin(p); tx,ty=pad[nm]; ly=lane[p]
    if ty>cy+ch/2:   # bottom row: approach from below
        w_=wx(p); pts=f"{sx},{sy} {w_},{py+4} {w_},{ly} {tx},{ly} {tx},{ty}"
    else:            # top row: go up the left side of the C3, over the top, down to the pad
        xt=xturn[p]
        w_=wx(p); pts=f"{sx},{sy} {w_},{py+4} {w_},{ly+430} {xt},{ly+430} {xt},{ly} {tx},{ly} {tx},{ty}"
    a(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
# junction dots where OLED DIN/CLK meet the ESP MOSI/SCLK wires (just above the header)
for p in (19,23):
    x=wx(p); y=lane[p]+430
    a(f'<circle cx="{x}" cy="{y}" r="8" fill="#000"/>')
# ---- header pins
for n in range(1,41):
    x,y=pin(n)
    if n in esp: a(f'<circle cx="{x}" cy="{y}" r="13" fill="{esp[n][2]}" stroke="#fff" stroke-width="2"/>')
    elif n in oled_pins: a(f'<circle cx="{x}" cy="{y}" r="12" fill="#bdbdbd"/>')
    else: a(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#c9a227" opacity="0.7"/>')
    if n==1: a(f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="none" stroke="#fff" stroke-width="2"/>')
    if n in esp or n in oled_pins or n in (1,2,39,40):
        a(f'<text x="{x}" y="{y+4}" font-size="11" text-anchor="middle" fill="{'#fff' if n in (25,19,21) else '#000'}" font-weight="bold">{n}</text>')
# ---- legend
lx,ly=840,740
a(f'<text x="{lx}" y="{ly}" font-size="17" font-weight="bold" fill="#222">Wires (Pi pin → ESP pad)</text>')
rows=[(2,"5V","5V","power","#e53935"),(25,"GND","GND","ground","#212121"),(19,"MOSI","GPIO7","+ OLED DIN ●","#1e63d6"),
(21,"MISO","GPIO2","","#8e24aa"),(23,"SCLK","GPIO6","+ OLED CLK ●","#f9a825"),(26,"CE1","GPIO10","chip select","#fb8c00"),
(15,"GPIO22","GPIO3","Handshake","#2e9e44"),(16,"GPIO23","GPIO4","Data Ready","#00acc1")]
for i,(p,f,e,n,c) in enumerate(rows):
    y=ly+30+i*28
    a(f'<rect x="{lx}" y="{y-12}" width="34" height="8" rx="3" fill="{c}"/>')
    a(f'<text x="{lx+44}" y="{y}" font-size="15" fill="#222"><tspan font-weight="bold">pin {p}</tspan> ({f}) → <tspan font-weight="bold">{e}</tspan>  <tspan fill="#666">{n}</tspan></text>')
notes=["● At pins 19 and 23, the OLED wire and the ESP wire share the pin:",
"   put both in one breadboard row and run one jumper to the pin.",
"Power the ESP from pin 2 (5V). No wire to the ESP's 3V3 pad.",
"Leave GPIO8 (LED) and GPIO9 (BOOT button) unconnected."]
for i,t in enumerate(notes): a(f'<text x="{lx}" y="{ly+262+i*20}" font-size="13" fill="#333">{t}</text>')
a('</svg>')
open("./wiring-p2p.svg","w").write("\n".join(o))
