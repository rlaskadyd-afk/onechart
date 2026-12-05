from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
W,H=1200,1500
INK="#141414"; BLUE="#1f4fd8"; RED="#e5251b"; GR="#b9b4a8"
SW_,SH_=1104,680
BASE=600          # baseline y
SC=0.36           # px per $M
slots=8; SLW=SW_/slots; BW=100
def cx(i): return SLW*i+SLW/2
svg=[]
# gridlines
for v in (250,500,750,1000):
    y=BASE-v*SC
    svg.append(f'<line x1="0" x2="{SW_}" y1="{y:.1f}" y2="{y:.1f}" stroke="#ddd6c8" stroke-width="1.5"/>')
svg.append(f'<line x1="0" x2="{SW_}" y1="{BASE}" y2="{BASE}" stroke="{INK}" stroke-width="3"/>')
# $1B dashed line
y1b=BASE-1000*SC
svg.append(f'<line x1="0" x2="{SW_}" y1="{y1b:.1f}" y2="{y1b:.1f}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="10 7"/>')
svg.append(f'<text x="{cx(0)+60:.1f}" y="{y1b-12:.1f}" class="ax" style="fill:{RED};font-weight:800;font-size:22px">$1 BILLION</text>')
data=[("1998",1,"$1M","price paid"),("FY21",400,"$400M+",""),("FY22",500,"$500M+",""),("FY23",680,"$680M+",""),("FY24",800,"~$800M",""),("FY25",920,"~$920M",""),("FY26",1000,"$1B+","")]
for i,(lab,v,txt,sub) in enumerate(data):
    x=cx(i)-BW/2
    h=max(v*SC,3)
    col=GR
    if i==0: col=RED
    if i==6: col=BLUE
    svg.append(f'<rect x="{x:.1f}" y="{BASE-h:.1f}" width="{BW}" height="{h:.1f}" fill="{col}"/>')
    fill=RED if i==0 else (BLUE if i==6 else INK)
    svg.append(f'<text x="{cx(i):.1f}" y="{BASE-h-14:.1f}" text-anchor="middle" class="bv" style="fill:{fill}">{txt}</text>')
    svg.append(f'<text x="{cx(i):.1f}" y="{BASE+36}" text-anchor="middle" class="ax2">{lab}</text>')
    if sub: svg.append(f'<text x="{cx(i):.1f}" y="{BASE+60}" text-anchor="middle" class="ax3">{sub}</text>')
# FY27 ghost bar
i=7; h=1100*SC; x=cx(i)-BW/2
svg.append(f'<rect x="{x:.1f}" y="{BASE-h:.1f}" width="{BW}" height="{h:.1f}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="9 7"/>')
svg.append(f'<text x="{cx(i):.1f}" y="{BASE-h-14:.1f}" text-anchor="middle" class="bv" style="fill:{BLUE}">+10%</text>')
svg.append(f'<text x="{cx(i):.1f}" y="{BASE+36}" text-anchor="middle" class="ax2">FY27</text>')
svg.append(f'<text x="{cx(i):.1f}" y="{BASE+60}" text-anchor="middle" class="ax3">~10% guide</text>')
# break marker between 1998 and FY21
bx=(cx(0)+cx(1))/2
svg.append(f'<text x="{bx:.1f}" y="{BASE-8}" text-anchor="middle" class="ax2" style="fill:#8b867c;font-size:26px">…</text>')
def bubble(x,y,w,lines,tx,ty,col=INK,anchor=None):
    h=18+30*len(lines)
    ax,ay=anchor if anchor else (x+w/2,y+h)
    svg.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{col}" stroke-width="2"/>')
    svg.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6" fill="{col}"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{col}" stroke-width="2"/>')
    for k,l in enumerate(lines):
        svg.append(f'<text x="{x+16}" y="{y+34+30*k}" class="bb">{l}</text>')
B="font-weight:800"
bubble(10,16,262,[f"<tspan style='{B}'>1998:</tspan> Smucker buys it","for $1M, about 1/1000 of","today's yearly sales"],cx(0),BASE-64,col=RED,anchor=(cx(0),16+18+90))
bubble(340,16,290,[f"<tspan style='{B}'>FY22:</tspan> $500M goal hit","a year ahead of schedule"],cx(2)+BW/2+19,BASE-500*SC,col="#6f6a60",anchor=(cx(2)+BW/2+19,16+18+60))
bubble(650,16,410,[f"<tspan style='{B}'>Q2 FY27:</tspan> sales +15%, record volume","\u201cDemand is exceeding our","available supply\u201d"],cx(6)-BW/2-19,BASE-1000*SC,col=BLUE,anchor=(cx(6)-BW/2-19,16+18+90))
svgs=f'<svg width="{SW_}" height="{SH_}" viewBox="0 0 {SW_} {SH_}">'+"".join(svg)+'</svg>'
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f3efe6;font-family:"Inter Tight","Inter",sans-serif;color:#141414;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:24px;letter-spacing:3px;color:#e5251b}
.pill{position:absolute;right:48px;top:52px;background:#141414;color:#fff;font-family:"Anton";font-size:32px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}
h1{position:absolute;left:45px;top:100px;font-family:"Anton";font-weight:400;font-size:96px;line-height:1.02;white-space:nowrap;text-transform:uppercase;width:1110px}
h1 em{font-style:normal;color:#1f4fd8}
.sub{position:absolute;left:48px;top:322px;font-size:27px;font-weight:500;color:#3a3833;line-height:1.32;width:1100px}
.sub b{font-weight:800;color:#141414}
.hdr{position:absolute;left:48px;top:448px;font-weight:800;font-size:21px;letter-spacing:2.5px;border-bottom:5px solid #141414;padding-bottom:6px}
#ch{position:absolute;left:48px;top:500px}
.ax{font-size:19px;font-weight:600;fill:#77726a;font-family:"Inter Tight","Inter",sans-serif}
.ax2{font-size:23px;font-weight:800;fill:#141414;font-family:"Inter Tight","Inter",sans-serif}
.ax3{font-size:18px;font-weight:600;fill:#77726a;font-family:"Inter Tight","Inter",sans-serif}
.bv{font-size:36px;font-family:"Anton";paint-order:stroke;stroke:#f3efe6;stroke-width:8px;stroke-linejoin:round}
.bb{font-size:21px;font-weight:500;fill:#141414;font-family:"Inter Tight","Inter",sans-serif}
.band{position:absolute;left:0;top:1196px;width:1200px;height:196px;background:#141414;color:#fff}
.bt{position:absolute;left:48px;top:16px;font-weight:800;font-size:19px;letter-spacing:2.5px;color:#f3efe6;opacity:.8}
.stats{position:absolute;left:48px;top:58px;width:1104px;display:flex;gap:18px}
.st{flex:1;border-left:6px solid #1f4fd8;padding:2px 0 2px 14px}
.st .v{font-family:"Anton";font-size:46px;line-height:1.05}
.st .l{font-size:18px;font-weight:600;color:#d8d3c7;line-height:1.28;margin-top:4px}
.foot{position:absolute;left:48px;bottom:22px;font-size:14px;color:#8b867c;width:900px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
body=f'''<div class="eyebrow">UNCRUSTABLES · J.M. SMUCKER</div><div class="pill">1998–2026</div>
<h1>Bought for $1 million.<br>Now sells <em>$1 billion+.</em></h1>
<div class="sub">Smucker paid $1M for Uncrustables in 1998. Today it's the <b>No. 2 brand in the whole freezer aisle</b>, and Smucker says <b>demand now beats supply</b> at its factories.</div>
<div class="hdr">UNCRUSTABLES ANNUAL NET SALES (FISCAL YEARS END APRIL 30)</div>
<div id="ch">{svgs}</div>
<div class="band"><div class="bt">WHY THE FREEZER SHELVES RUN THIN</div><div class="stats">
<div class="st"><div class="v">+15%</div><div class="l">brand net sales, Aug–Oct 2026 quarter</div></div>
<div class="st"><div class="v">+18%</div><div class="l">volume/mix gain for the sandwiches in that quarter</div></div>
<div class="st"><div class="v">3 PLANTS</div><div class="l">CO, KY and AL; Smucker is \u201ccapacity constrained\u201d</div></div>
<div class="st"><div class="v">~APR 2027</div><div class="l">Alabama plant phase 2 due, end of FY27</div></div>
</div></div>
<div class="foot">Sources: J.M. Smucker Q2 FY27 release and prepared remarks (Nov 24, 2026); FY21–FY26 annual reports and earnings remarks; Fast Company (1998 deal). Bars show the figures Smucker reported ("topped", "exceeded", "approximately"). FY27 bar is outline only: ~10% growth guidance, not a reported number.</div>
<div class="wm">@n3wyork_kim</div>'''
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/uncrustables.html"),"w").write(html)
out=os.environ.get("OUT",str(ROOT / "src/uncrustables_draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/uncrustables.html").as_uri()],check=True,capture_output=True)
print(out)
