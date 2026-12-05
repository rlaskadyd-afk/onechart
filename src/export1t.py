from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import subprocess, os
W,H=1200,1500
years=list(range(2006,2026))
D={
"China":[969,1220.5,1430.7,1201.6,1577.8,1898.4,2048.7,2209,2342.3,2273.5,2097.6,2263.3,2486.7,2499.5,2590,3316,3544.4,3379,3575.8,3771.8],
"United States":[1026,1148.2,1287.4,1056,1278.5,1482.5,1545.7,1579.6,1620.5,1502.6,1451,1546.3,1664,1643.2,1424.9,1754.3,2065.2,2018.1,2061.7,2185.2],
"Germany":[1108.1,1321.2,1446.2,1120,1258.9,1474,1401.1,1445.1,1494.2,1326.2,1334.4,1448.2,1560.5,1489.4,1382.5,1627.4,1676.5,1702.3,1676.4,1764.2],
"Netherlands":[463.6,550.8,637.9,497.9,574.3,667.1,655.4,671.6,672.4,570.4,570.6,652.1,726.7,708.6,674.6,840,963.5,935,920.5,989.2],
"Japan":[646.7,714.3,781.4,580.7,769.8,823.2,798.6,715.1,690.2,624.9,645.1,698.3,738.1,705.6,641.3,756,746.8,717.3,707,738.3],
"South Korea":[325.5,371.5,422,363.5,466.4,555.2,547.9,559.6,573.1,526.8,495.4,573.7,604.9,542.2,512.5,644.4,683.6,632.2,683.6,709.3],
}
COL={"China":"#141414","United States":"#55606e","Germany":"#8a8f98","Netherlands":"#b9b4a8","Japan":"#c9c3b6","South Korea":"#1f4fd8"}
SW={"China":4,"United States":4,"Germany":4,"Netherlands":3,"Japan":3,"South Korea":6}
CX0,CX1,CY0,CY1=110,870,10,640
SVGW,SVGH=1104,690
YMAX=4000
def X(y): return CX0+(y-2006)/(2026-2006)*(CX1-CX0)
def Y(v): return CY1-(v/YMAX)*(CY1-CY0)
svg=[]
for v in range(0,4001,1000):
    if v==1000: continue
    svg.append(f'<line x1="{CX0}" x2="{CX1+10}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#ddd6c8" stroke-width="1.5"/>')
    lbl = "$0" if v==0 else "$"+str(v//1000)+"T"
    svg.append(f'<text x="{CX0-14}" y="{Y(v)+8:.1f}" text-anchor="end" class="ax">'+lbl+'</text>')
svg.append(f'<line x1="{CX0}" x2="{CX1+10}" y1="{Y(1000):.1f}" y2="{Y(1000):.1f}" stroke="#e5251b" stroke-width="3" stroke-dasharray="10 7"/>')
svg.append(f'<text x="{CX0-14}" y="{Y(1000)+8:.1f}" text-anchor="end" class="ax" fill="#e5251b" style="font-weight:800;fill:#e5251b">$1T</text>')
for y in [2006,2010,2014,2018,2022,2026]:
    svg.append(f'<text x="{X(y):.1f}" y="{CY1+36}" text-anchor="middle" class="ax">{y}</text>')
order=["Japan","Netherlands","Germany","United States","China","South Korea"]
for k in order:
    pts=" ".join(f"{X(y):.1f},{Y(v):.1f}" for y,v in zip(years,D[k]))
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{COL[k]}" stroke-width="{SW[k]}" stroke-linejoin="round" stroke-linecap="round"/>')
kx0,ky0=X(2025),Y(709.3); kx1,ky1=X(2026),Y(1051.8)
svg.append(f'<line x1="{kx0:.1f}" y1="{ky0:.1f}" x2="{kx1:.1f}" y2="{ky1:.1f}" stroke="#1f4fd8" stroke-width="6" stroke-dasharray="3 9" stroke-linecap="round"/>')
svg.append(f'<circle cx="{kx1:.1f}" cy="{ky1:.1f}" r="11" fill="#1f4fd8" stroke="#f3efe6" stroke-width="4"/>')
def lab(k,txt,dy=0,col=None,bold=True):
    v=D[k][-1]
    svg.append(f'<text x="{X(2026)+24:.1f}" y="{Y(v)+8+dy:.1f}" class="el" style="fill:{col or COL[k]};font-weight:{800 if bold else 600}">{txt}</text>')
lab("China","China $3.77T")
lab("United States","US $2.19T")
lab("Germany","Germany $1.76T",col="#6f747c")
svg.append(f'<text x="{kx1-6:.1f}" y="{ky1-44:.1f}" class="el" style="fill:#1f4fd8;font-weight:800">Korea $1.05T</text>')
svg.append(f'<text x="{kx1-6:.1f}" y="{ky1-22:.1f}" class="el2" style="fill:#1f4fd8">Jan–Nov 2026</text>')
lab("Netherlands","NL $989B",dy=-2,col="#8f8a7e",bold=False)
lab("Japan","Japan $738B",dy=10,col="#8f8a7e",bold=False)
svg.append(f'<text x="{X(2026)+24:.1f}" y="{Y(709.3)+42:.1f}" class="el2" style="fill:#1f4fd8">Korea 2025: $709B</text>')
def bubble(x,y,w,lines,tx,ty,col="#141414"):
    h=20+30*len(lines)
    svg.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{x+w/2:.1f}" y2="{y+h if y<ty else y:.1f}" stroke="{col}" stroke-width="2"/>')
    svg.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6" fill="{col}"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{col}" stroke-width="2"/>')
    for i,l in enumerate(lines):
        svg.append(f'<text x="{x+16}" y="{y+36+30*i}" class="bb">{l}</text>')
bubble(124,24,296,["<tspan style='font-weight:800'>2006–07:</tspan> US, Germany","and China join the club"],X(2007),Y(1220.5))
bubble(434,24,240,["<tspan style='font-weight:800'>Netherlands:</tspan> $989B","in 2025, $11B short"],X(2025),Y(989.2),col="#8f8a7e")
bubble(140,140,250,["<tspan style='font-weight:800'>Japan</tspan> never topped","$823B (2011 peak)"],X(2011),Y(823.2),col="#8f8a7e")
svgs=f'<svg width="{SVGW}" height="{SVGH}" viewBox="0 0 {SVGW} {SVGH}">'+"".join(svg)+'</svg>'
cards=[("#1","USA","2006","$1.03T","#55606e"),("#2","GERMANY","2006","$1.11T","#8a8f98"),("#3","CHINA","2007","$1.22T","#141414"),("#4","SOUTH KOREA","2026","$1.05T*","#1f4fd8")]
ch=""
for i,(n,c,yr,v,col) in enumerate(cards):
    x=48+i*((1104-48)/4+16)
    hl=' hl' if i==3 else ''
    ch+=f'<div class="card{hl}" style="left:{x:.0f}px;border-top-color:{col}"><div class="cn">{n} · JOINED {yr}</div><div class="cc">{c}</div><div class="cv">first year: {v}</div></div>'
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f3efe6;font-family:"Inter Tight","Inter",sans-serif;color:#141414;overflow:hidden;position:relative}
.pill{position:absolute;right:48px;top:52px;background:#141414;color:#fff;font-family:"Anton";font-size:32px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:24px;letter-spacing:3px;color:#e5251b}
h1{position:absolute;left:45px;top:100px;font-family:"Anton";font-weight:400;font-size:96px;line-height:1.02;white-space:nowrap;text-transform:uppercase;width:1110px}
h1 em{font-style:normal;color:#1f4fd8}
.sub{position:absolute;left:48px;top:332px;font-size:27px;font-weight:500;color:#3a3833;line-height:1.32;width:1100px}
.sub b{font-weight:800;color:#141414}
.card{position:absolute;top:440px;width:264px;height:122px;background:#fff;border-top:8px solid;padding:14px 18px}
.card.hl{background:#1f4fd8;color:#fff}
.cn{font-size:17px;font-weight:800;letter-spacing:1.5px;opacity:.75}
.cc{font-family:"Anton";font-size:38px;line-height:1.15;margin-top:4px}
.cv{font-size:19px;font-weight:600;opacity:.85}
.hdr{position:absolute;left:48px;top:596px;font-weight:800;font-size:21px;letter-spacing:2.5px;border-bottom:5px solid #141414;padding-bottom:6px}
#ch{position:absolute;left:48px;top:640px}
.ax{font-size:21px;font-weight:600;fill:#77726a;font-family:"Inter Tight","Inter",sans-serif}
.el{font-size:22px;font-family:"Inter Tight","Inter",sans-serif}
.el2{font-size:18px;font-weight:600;font-family:"Inter Tight","Inter",sans-serif}
.bb{font-size:21px;font-weight:500;fill:#141414;font-family:"Inter Tight","Inter",sans-serif}
.stats{position:absolute;left:48px;top:1340px;width:1104px;display:flex;gap:16px}
.st{flex:1;border-left:6px solid #1f4fd8;padding:2px 0 2px 14px}
.st .v{font-family:"Anton";font-size:34px;line-height:1.1}
.st .l{font-size:17px;font-weight:600;color:#55514a}
.foot{position:absolute;left:48px;bottom:24px;font-size:14px;color:#8b867c;width:900px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
body=f'''<div class="eyebrow">MERCHANDISE EXPORTS · US$</div><div class="pill">2006–2026</div>
<h1>The $1 Trillion Export Club<br>Just Got <em>Member No.4</em></h1>
<div class="sub">Only four countries have ever shipped <b>$1 trillion+</b> of goods in a single year. <b>South Korea</b> did it in 11 months, after exporting $709B in all of 2025.</div>
{ch}
<div class="hdr">ANNUAL GOODS EXPORTS BY COUNTRY</div>
<div id="ch">{svgs}</div>
<div class="stats">
<div class="st"><div class="v">$121.6B</div><div class="l">Korea's Nov 2026 exports, ~2x a year ago</div></div>
<div class="st"><div class="v">$63.0B</div><div class="l">chips in November alone (+259%)</div></div>
<div class="st"><div class="v">&gt;$1.1T</div><div class="l">full-year 2026 forecast (Korea Finance Ministry)</div></div>
</div>
<div class="foot">Sources: WTO merchandise exports via World Bank (TX.VAL.MRCH.CD.WT), 2006–2025; Korea Customs Service &amp; Ministry of Trade, Industry and Resources (Jan–Nov 2026: $1,051.8B); Yonhap, Dec 1–2, 2026. *Korea = Jan–Nov 2026 cumulative.</div>
<div class="wm">@n3wyork_kim</div>'''
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/export1t.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/export1t.html").as_uri()],check=True,capture_output=True)
print(out)
