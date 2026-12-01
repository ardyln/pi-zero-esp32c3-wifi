# Wiring: ESP32-C3 Super Mini as Wi-Fi (ESP-Hosted-Linux, SPI) for the Pi Zero W, next to the existing OLED.
# ESP shares SPI0 with the OLED: OLED on CE0, ESP on CE1. Data Ready moved off GPIO27 (OLED RST) to GPIO23.
names = {1:"3.3V",2:"5V",3:"GPIO2",4:"5V",5:"GPIO3",6:"GND",7:"GPIO4",8:"GPIO14",9:"GND",10:"GPIO15",
11:"GPIO17",12:"GPIO18",13:"GPIO27",14:"GND",15:"GPIO22",16:"GPIO23",17:"3.3V",18:"GPIO24",19:"GPIO10 MOSI",
20:"GND",21:"GPIO9 MISO",22:"GPIO25",23:"GPIO11 SCLK",24:"GPIO8 CE0",25:"GND",26:"GPIO7 CE1",27:"ID_SD",
28:"ID_SC",29:"GPIO5",30:"GND",31:"GPIO6",32:"GPIO12",33:"GPIO13",34:"GND",35:"GPIO19",36:"GPIO16",
37:"GPIO26",38:"GPIO20",39:"GND",40:"GPIO21"}
oled = {17:"VCC",20:"GND",19:"DIN",23:"CLK",24:"CS",22:"DC",13:"RST"}
# pin -> (ESP32-C3 pin, role, colour)
esp = {2:("5V","power","#e53935"),25:("GND","ground","#212121"),19:("GPIO7","MOSI","#1e63d6"),
21:("GPIO2","MISO","#8e24aa"),23:("GPIO6","SCLK","#f9c623"),26:("GPIO10","CS","#fb8c00"),
15:("GPIO3","Handshake","#2e9e44"),16:("GPIO4","Data Ready","#00acc1")}
W,H=1460,1200; o=[]; a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
a('<text x="40" y="44" font-size="24" font-weight="bold" fill="#222">ESP32-C3 Super Mini → Pi Zero W, as its Wi-Fi (ESP-Hosted, SPI)</text>')
a('<text x="40" y="72" font-size="15" fill="#555">Header from above, SD-card end at the top. Coloured = new ESP wire. Grey ring = OLED wire already there. 19 and 23 carry both.</text>')
x0,y0,dy=470,130,38; hx=x0-30
a(f'<rect x="{hx-12}" y="{y0-24}" width="104" height="{19*dy+48}" rx="6" fill="#2b2b2b"/>')
a(f'<text x="{hx+40}" y="{y0-34}" font-size="13" fill="#555" text-anchor="middle">▲ SD-card end</text>')
for p in range(1,41):
    r=(p-1)//2; odd=p%2==1; cx=hx+20 if odd else hx+60; cy=y0+r*dy
    e=esp.get(p); ol=oled.get(p)
    if e: a(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{e[2]}" stroke="{"#9e9e9e" if ol else "#000"}" stroke-width="{5 if ol else 2}"/>')
    elif ol: a(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#e0e0e0" stroke="#9e9e9e" stroke-width="3"/>')
    else: a(f'<rect x="{cx-7}" y="{cy-7}" width="14" height="14" fill="#c9a227" opacity="0.5"/>')
    tc="#000" if (e and e[1] in ("SCLK","CS","Data Ready")) or (ol and not e) else "#fff"
    a(f'<text x="{cx}" y="{cy+4}" font-size="10" text-anchor="middle" fill="{tc}" font-weight="bold">{p}</text>')
    nm=names[p]; col="#c62828" if nm in ("3.3V","5V") else "#555"
    lab=[]
    if e: lab.append(f'ESP {e[0]} ({e[1]})')
    if ol: lab.append(f'OLED {ol}')
    if odd:
        a(f'<text x="{hx-22}" y="{cy+5}" font-size="13" text-anchor="end" fill="{col}">{nm}</text>')
        if lab: a(f'<text x="{hx-120}" y="{cy+5}" font-size="14" text-anchor="end" font-weight="{"bold" if e else "normal"}" fill="{"#000" if e else "#888"}">{" + ".join(lab)} →</text>')
    else:
        a(f'<text x="{hx+102}" y="{cy+5}" font-size="13" fill="{col}">{nm}</text>')
        if lab: a(f'<text x="{hx+200}" y="{cy+5}" font-size="14" font-weight="{"bold" if e else "normal"}" fill="{"#000" if e else "#888"}">← {" + ".join(lab)}</text>')
mx,my=930,130
a(f'<text x="{mx}" y="{my}" font-size="17" font-weight="bold" fill="#222">ESP32-C3 Super Mini</text>')
a(f'<text x="{mx}" y="{my+20}" font-size="13" fill="#555">check the labels printed on your board</text>')
rows=[("5V","pin 2 (5V)","#e53935"),("GND","pin 25 (GND)","#212121"),("GPIO7","pin 19 MOSI *","#1e63d6"),
("GPIO2","pin 21 MISO","#8e24aa"),("GPIO6","pin 23 SCLK *","#f9c623"),("GPIO10","pin 26 CE1","#fb8c00"),
("GPIO3","pin 15 Handshake","#2e9e44"),("GPIO4","pin 16 Data Ready","#00acc1")]
for i,(n,t,c) in enumerate(rows):
    py=my+55+i*34
    a(f'<circle cx="{mx+12}" cy="{py}" r="10" fill="{c}" stroke="#000" stroke-width="2"/>')
    a(f'<text x="{mx+32}" y="{py+5}" font-size="15" font-weight="bold" fill="#222">{n}</text>')
    a(f'<text x="{mx+100}" y="{py+5}" font-size="14" fill="#444">→ {t}</text>')
notes=["* 19 and 23 already hold the OLED's DIN and CLK:",
"  join both wires on a breadboard row, one wire to the pin.",
"Optional: 10 kΩ from ESP GPIO10 to ESP 3V3 (CS pull-up).",
"ESP has no EN/reset pin out: none needed (in-band reboot).",
"Power the ESP from 5V (pin 2), not from the Pi's 3.3V.",
"All signals are 3.3 V on both boards: no level shifter."]
for i,t in enumerate(notes): a(f'<text x="{mx}" y="{my+360+i*22}" font-size="13" fill="#333">{t}</text>')
# board drawing: chip side up, USB-C at the top (as on Direnc's pinout photo)
bx,by=1000,640
a(f'<text x="{bx-70}" y="{by-14}" font-size="16" font-weight="bold" fill="#222">Your board, chip side up, USB-C at the top</text>')
a(f'<rect x="{bx}" y="{by+20}" width="190" height="330" rx="10" fill="#1b1b1b"/>')
a(f'<rect x="{bx+60}" y="{by}" width="70" height="46" rx="8" fill="#bdbdbd" stroke="#777"/>')
a(f'<text x="{bx+95}" y="{by+28}" font-size="12" text-anchor="middle" fill="#333">USB-C</text>')
a(f'<rect x="{bx+60}" y="{by+150}" width="70" height="70" fill="#333" stroke="#555"/>')
a(f'<text x="{bx+95}" y="{by+190}" font-size="11" text-anchor="middle" fill="#aaa">C3 chip</text>')
left=["GPIO5","GPIO6","GPIO7","GPIO8","GPIO9","GPIO10","GPIO20","GPIO21"]
right=["5V","GND","3V3","GPIO4","GPIO3","GPIO2","GPIO1","GPIO0"]
use={"GPIO6":("#f9c623","23"),"GPIO7":("#1e63d6","19"),"GPIO10":("#fb8c00","26"),"5V":("#e53935","2"),
"GND":("#212121","25"),"GPIO4":("#00acc1","16"),"GPIO3":("#2e9e44","15"),"GPIO2":("#8e24aa","21")}
for i,(l,r) in enumerate(zip(left,right)):
    py=by+70+i*36
    for nm,px,anchor,tx in ((l,bx+14,"end",bx-12),(r,bx+176,"start",bx+202)):
        u=use.get(nm)
        a(f'<circle cx="{px}" cy="{py}" r="9" fill="{u[0] if u else "#c9a227"}" stroke="#000" stroke-width="{2 if u else 0}"/>')
        txt=(f"{nm} → Pi {u[1]}" if anchor=="start" else f"Pi {u[1]} ← {nm}") if u else nm
        a(f'<text x="{tx}" y="{py+5}" font-size="14" text-anchor="{anchor}" font-weight="{"bold" if u else "normal"}" fill="{"#000" if u else "#999"}">{txt}</text>')
a(f'<text x="{bx-140}" y="{by+380}" font-size="13" fill="#c62828">Ignore the board’s own MISO/MOSI/SCK labels (GPIO9/10/8): ESP-Hosted uses</text>')
a(f'<text x="{bx-140}" y="{by+400}" font-size="13" fill="#c62828">GPIO2/7/6 + CS GPIO10 as above. GPIO8 = LED, GPIO9 = BOOT button: leave free.</text>')
a('</svg>')
open("./wiring.svg","w").write("\n".join(o))
