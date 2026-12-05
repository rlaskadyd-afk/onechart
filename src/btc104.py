from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import json, subprocess, os, datetime as dt
rows=[r for r in json.load(open(str(ROOT / "btc_data/cb.json"))) if r[5]>0]
D=lambda r: dt.datetime.fromtimestamp(r[0],dt.UTC).date()
def cyc(p0,p1,maxd):
    s=[r for r in rows if p0<=D(r)<=p1]
    pk=max(s,key=lambda r:r[4]); pd=D(pk)
    pts=[((D(r)-pd).days,(r[4]/pk[4]-1)*100) for r in rows if 0<=(D(r)-pd).days<=maxd]
    return pk,pd,pts
A=cyc(dt.date(2017,1,1),dt.date(2018,6,1),520)
B=cyc(dt.date(2021,1,1),dt.date(2022,6,1),520)
C=cyc(dt.date(2025,1,1),dt.date(2026,12,4),520)
def low(c): return min(c[2],key=lambda t:t[1])
la,lb,lc=low(A),low(B),low(C)
now=C[2][-1]; nowp=rows[-1][4]
print("A",A[0][4],A[1],la,"B",B[0][4],B[1],lb,"C",C[0][4],C[1],lc,"now",now,nowp)
W,H=1200,1500
X0,X1,Y0,Y1=120,1120,330,1000  # Y0 top (0%), Y1 bottom (-90%)
XM=520; YMIN=-90
px=lambda d: X0+(X1-X0)*d/XM
py=lambda v: Y0+(Y1-Y0)*v/YMIN
BG="#0b1220"; INK="#f3f6fb"; SUB="#a9b4c6"; MUT="#6b7280"; GRID="#1f2a3d"
CA="#7c8aa3"; CB="#c3ccda"; CC="#f7931a"
svg=[]
for v in range(0,-91,-10):
    svg.append(f'<line x1="{X0}" y1="{py(v):.1f}" x2="{X1}" y2="{py(v):.1f}" stroke="{GRID}" stroke-width="{2 if v==0 else 1.2}"/>')
    svg.append(f'<text x="{X0-14}" y="{py(v)+6:.1f}" text-anchor="end" class="ax">{v}%</text>')
for d in range(0,521,100):
    svg.append(f'<text x="{px(d):.1f}" y="{Y1+34}" text-anchor="middle" class="ax">{"Peak" if d==0 else f"Day {d}"}</text>')
def path(pts): return "M"+" L".join(f"{px(d):.1f},{py(v):.1f}" for d,v in pts)
svg.append(f'<path d="{path(A[2])}" stroke="{CA}" stroke-width="3.5" fill="none" stroke-linejoin="round"/>')
svg.append(f'<path d="{path(B[2])}" stroke="{CB}" stroke-width="3.5" fill="none" stroke-linejoin="round"/>')
svg.append(f'<path d="{path(C[2])}" stroke="{CC}" stroke-width="5.5" fill="none" stroke-linejoin="round"/>')
for (d,v),col in ((la,CA),(lb,CB)):
    svg.append(f'<circle cx="{px(d):.1f}" cy="{py(v):.1f}" r="8" fill="{BG}" stroke="{col}" stroke-width="4"/>')
d,v=now
svg.append(f'<circle cx="{px(d):.1f}" cy="{py(v):.1f}" r="15" fill="{CC}" opacity="0.25"/><circle cx="{px(d):.1f}" cy="{py(v):.1f}" r="8" fill="{CC}"/>')
svg.append(f'<path d="M{X0+470},{py(-80)+10:.1f} L{px(lb[0])-12:.1f},{py(lb[1]):.1f}" stroke="{CB}" stroke-width="1.5" stroke-dasharray="3 5" fill="none" opacity="0.7"/>')
svg.append(f'<path d="M{X0+470},{py(-86)+10:.1f} L{px(la[0])-12:.1f},{py(la[1]):.1f}" stroke="{CA}" stroke-width="1.5" stroke-dasharray="3 5" fill="none" opacity="0.7"/>')
# target lines
for dd,col in ((lb[1],CB),(la[1],CA)):
    svg.append(f'<line x1="{px(now[0]):.1f}" y1="{py(now[1])+14:.1f}" x2="{px(now[0]):.1f}" y2="{py(dd):.1f}" stroke="{CC}" stroke-width="2" stroke-dasharray="5 6" opacity="0.6"/>')
    svg.append(f'<circle cx="{px(now[0]):.1f}" cy="{py(dd):.1f}" r="5" fill="none" stroke="{CC}" stroke-width="2.5" opacity="0.8"/>')
svg="".join(svg)
f=lambda x: f"${x:,.0f}"
t22=C[0][4]*(1+lb[1]/100); t18=C[0][4]*(1+la[1]/100)
labs=(f'<div class="lab" style="left:{X0+20}px;top:{py(-80)-4:.0f}px;width:520px"><b class="g2">2022 bottom: <span class="mid">{lb[1]:.0f}%</span></b> on day {lb[0]} · {f(B[0][4])} → {f(B[0][4]*(1+lb[1]/100))}</div>'
 +f'<div class="lab" style="left:{X0+20}px;top:{py(-86)-4:.0f}px;width:520px"><b class="g1">2018 bottom: <span class="mid">{la[1]:.0f}%</span></b> on day {la[0]} · {f(A[0][4])} → {f(A[0][4]*(1+la[1]/100))}</div>'
 +f'<div class="lab" style="left:{px(now[0])+22:.0f}px;top:{py(now[1])-58:.0f}px;width:190px"><b class="o">TODAY · day {now[0]}</b><br><span class="big o">{now[1]:.0f}%</span><br>{f(C[0][4])} → {f(nowp)}</div>'
 +f'<div class="lab sm" style="left:{px(now[0])+20:.0f}px;top:{py(lb[1])-14:.0f}px;width:190px">2022-size drop: <b class="o">{f(round(t22,-2))}</b></div>'
 +f'<div class="lab sm" style="left:{px(now[0])+20:.0f}px;top:{py(la[1])-14:.0f}px;width:190px">2018-size drop: <b class="o">{f(round(t18,-2))}</b></div>')
def card(x,title,col,peak,low,dd,days,note):
    return (f'<div class="card" style="left:{x}px;border-top:5px solid {col}"><div class="ct" style="color:{col}">{title}</div>'
      f'<div class="row"><span>Peak close</span><b>{peak}</b></div><div class="row"><span>Lowest close</span><b>{low}</b></div>'
      f'<div class="row"><span>Drawdown</span><b style="color:{col}">{dd}</b></div><div class="row"><span>Peak → low</span><b>{days}</b></div><div class="cn">{note}</div></div>')
cards=(card(56,"2017–18 BEAR",CA,f(A[0][4])+" · "+A[1].strftime("%b %d '%y"),f(A[0][4]*(1+la[1]/100)),f"{la[1]:.1f}%",f"{la[0]} days","Took ~3 years to reclaim the old high")
 +card(422,"2021–22 BEAR",CB,f(B[0][4])+" · "+B[1].strftime("%b %d '%y"),f(B[0][4]*(1+lb[1]/100)),f"{lb[1]:.1f}%",f"{lb[0]} days","FTX collapse marked the bottom")
 +card(788,"2025–26 · NOW",CC,f(C[0][4])+" · "+C[1].strftime("%b %d '%y"),f(nowp)+" (today)",f"{now[1]:.1f}%",f"{now[0]} days, still falling","New cycle low on quantum-crypto jitters"))
css=f'''@import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800;900&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{W}px;height:{H}px;background:{BG};color:{INK};font-family:"Inter Tight",sans-serif;position:relative;overflow:hidden}}
.eyebrow{{position:absolute;left:56px;top:52px;font-size:19px;font-weight:800;letter-spacing:3px;color:{CC}}}
h1{{position:absolute;left:54px;top:88px;font-weight:900;font-size:64px;line-height:1.04;letter-spacing:-1.4px;width:1100px}}
h1 span{{color:{CC}}}
.sub{{position:absolute;left:56px;top:240px;font-size:22px;font-weight:500;color:{SUB};width:1090px;line-height:1.35}}
svg{{position:absolute;left:0;top:0}} .ax{{font:600 17px "Inter Tight";fill:#7d8aa0}}
.lab{{position:absolute;font-size:16px;font-weight:500;color:{SUB};line-height:1.3}} .lab b{{font-weight:800;font-size:18px}}
.lab .mid{{font-size:24px;font-weight:900}} .lab .big{{font-size:40px;line-height:1.08;font-weight:900}} .o{{color:{CC}}} .g1{{color:{CA}}} .g2{{color:{CB}}} .sm{{font-size:15px}} .sm b{{font-size:16px}}
.leg{{position:absolute;left:{px(300):.0f}px;top:{py(-3):.0f}px;font-size:18px;font-weight:700;line-height:1.65;color:{SUB}}}
.leg i{{display:inline-block;width:34px;height:6px;border-radius:3px;vertical-align:middle;margin-right:10px}}
.card{{position:absolute;top:1088px;width:346px;height:300px;background:#111a2b;border-radius:14px;padding:20px 22px}}
.ct{{font-size:18px;font-weight:900;letter-spacing:2px;margin-bottom:12px}}
.row{{display:flex;justify-content:space-between;font-size:16.5px;color:{SUB};padding:8px 0;border-bottom:1px solid {GRID}}} .row b{{color:{INK};font-weight:800}}
.cn{{font-size:15px;color:#8995aa;margin-top:14px;line-height:1.35}}
.foot{{position:absolute;left:56px;bottom:26px;font-size:13.5px;color:#6b7686;width:900px;line-height:1.4}}
.wm{{position:absolute;right:48px;bottom:28px;font-size:12.6px;color:{MUT};font-weight:600}}'''
body=('<div class="eyebrow">BITCOIN BEAR MARKETS, LINED UP · DEC 3, 2026</div>'
 +f'<h1>Bitcoin is down <span>{abs(now[1]):.0f}%</span>.<br>Past bears hit −77% and −84%.</h1>'
 +f'<div class="sub">% below the cycle’s peak daily close, by days since that peak. This one has run {now[0]-lb[0]} days longer than either past bear took to find its bottom.</div>'
 +f'<svg width="{W}" height="{H}">{svg}</svg>'
 +f'<div class="leg"><i style="background:{CC}"></i>2025–26 (peak Oct 6, 2025)<br><i style="background:{CB}"></i>2021–22 (peak Nov 8, 2021)<br><i style="background:{CA}"></i>2017–18 (peak Dec 16, 2017)</div>'
 +labs+cards
 +'<div class="foot">Source: Coinbase Exchange BTC-USD daily closes (UTC), cross-checked with CoinGecko spot; today = intraday price ~06:00 UTC Dec 3, 2026. Drawdowns use daily closes, so intraday highs/lows differ (Oct 6, 2025 intraday high ≈ $126.3K).</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/btc104.html"),"w").write(html)
out=os.environ.get("OUT",str(ROOT / "src/btc104-draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000","--screenshot="+out,(ROOT / "src/btc104.html").as_uri()],check=True,capture_output=True)
print(out)
