from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, sys
OA="#0f766e"   # OpenAI teal-dark
AN="#c2410c"   # Anthropic clay
INK="#111827"; SUB="#4b5563"; MUTE="#6b7280"; GRID="#e5e7eb"
# unit squares: 1 square = Anthropic's Q3 operating loss ($0.567B)
ratio=13.5/0.567
full=int(ratio); frac=ratio-full
sq=""
for i in range(full):
    sq+=f'<span class="sq" style="background:{OA}"></span>'
sq+=f'<span class="sq" style="background:linear-gradient(90deg,{OA} {frac*100:.0f}%,#d1d5db {frac*100:.0f}%)"></span>'
# revenue chart
an=[("Q1\n2025",0.376),("Q2",0.787),("Q3",1.382),("Q4",2.040),("Q1\n2026",4.731),("Q2",11.555),("Q3",16.956)]
X0,X1,Y0,Y1=70,520,30,250; ymax=18
def px(i): return X0+(X1-X0)*i/6
def py(v): return Y1-(Y1-Y0)*v/ymax
svg=f'<svg width="620" height="300" viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Helvetica Neue,Arial,sans-serif">'
for v in (0,5,10,15):
    svg+=f'<line x1="{X0}" x2="{X1+20}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{GRID}"/><text x="{X0-10}" y="{py(v)+5:.1f}" font-size="14" fill="{MUTE}" text-anchor="end">${v}B</text>'
pts=" ".join(f"{px(i):.1f},{py(v):.1f}" for i,(l,v) in enumerate(an))
svg+=f'<polyline points="{pts}" fill="none" stroke="{AN}" stroke-width="4" stroke-linejoin="round"/>'
for i,(l,v) in enumerate(an):
    svg+=f'<circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="5" fill="{AN}"/>'
    for k,part in enumerate(l.split("\n")):
        svg+=f'<text x="{px(i):.1f}" y="{Y1+24+k*17}" font-size="14" fill="{MUTE}" text-anchor="middle">{part}</text>'
# OpenAI known points
oa=[(5,6.7),(6,10.0)]
svg+=f'<polyline points="{px(5):.1f},{py(6.7):.1f} {px(6):.1f},{py(10):.1f}" fill="none" stroke="{OA}" stroke-width="4"/>'
for i,v in oa: svg+=f'<circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="5" fill="{OA}"/>'
svg+=f'<text x="{px(6)+12:.1f}" y="{py(16.956)+5:.1f}" font-size="16" font-weight="700" fill="{AN}">$17.0B</text>'
svg+=f'<text x="{px(6)+12:.1f}" y="{py(10)+5:.1f}" font-size="16" font-weight="700" fill="{OA}">$10.0B</text>'
svg+=f'<text x="{px(5)-12:.1f}" y="{py(11.555)-2:.1f}" font-size="14" fill="{AN}" text-anchor="end">$11.6B</text>'
svg+=f'<text x="{px(5)-10:.1f}" y="{py(6.7)+20:.1f}" font-size="14" fill="{OA}" text-anchor="end">$6.7B</text>'
svg+=f'<text x="{px(1):.1f}" y="{py(14.2):.1f}" font-size="14" fill="{SUB}">Q2 2026: Anthropic out-earns</text><text x="{px(1):.1f}" y="{py(14.2)+18:.1f}" font-size="14" fill="{SUB}">OpenAI for the first time</text>'
svg+=f'<path d="M{px(3)+40:.1f},{py(12.6):.1f} Q{px(4)+20:.1f},{py(12.6):.1f} {px(5)-48:.1f},{py(11.2):.1f}" fill="none" stroke="{MUTE}" stroke-width="1.5" stroke-dasharray="4 3"/>'
svg+='</svg>'

html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1500px;background:#fff;font-family:Inter,"Helvetica Neue",Arial,"Noto Sans",sans-serif;color:{INK};position:relative}}
.wrap{{padding:56px 56px 0}}
.kick{{font-size:17px;letter-spacing:.14em;font-weight:700;color:{MUTE};text-transform:uppercase}}
h1{{font-size:62px;line-height:1.04;font-weight:800;margin-top:12px;letter-spacing:-.02em}}
h1 .o{{color:{OA}}} 
.dek{{font-size:22px;color:{SUB};margin-top:14px;line-height:1.4}}
.heads{{display:grid;grid-template-columns:260px 1fr 1fr;margin-top:36px;border-bottom:2px solid {INK};padding-bottom:12px}}
.heads div{{font-size:28px;font-weight:800}}
.row{{display:grid;grid-template-columns:260px 1fr 1fr;align-items:center;border-bottom:1px solid {GRID};padding:16px 0}}
.lab{{font-size:18px;color:{SUB};font-weight:600;line-height:1.3}}
.v{{font-size:38px;font-weight:800;letter-spacing:-.01em}}
.v small{{display:block;font-size:15px;font-weight:500;color:{MUTE};letter-spacing:0;margin-top:2px}}
.oa{{color:{OA}}} .an{{color:{AN}}}
.sec{{margin-top:34px;font-size:24px;font-weight:800}}
.sec span{{font-weight:500;color:{SUB};font-size:19px}}
.units{{display:grid;grid-template-columns:150px 1fr;row-gap:12px;margin-top:16px;align-items:center}}
.units .n{{font-size:20px;font-weight:800}}
.sq{{display:inline-block;width:28px;height:28px;border-radius:4px;margin:0 5px 5px 0;vertical-align:middle}}
.bottom{{display:grid;grid-template-columns:620px 1fr;gap:20px;margin-top:22px}}
.side{{padding-top:8px}}
.stat{{border-left:4px solid {INK};padding:4px 0 4px 16px;margin-bottom:22px}}
.stat .big{{font-size:30px;font-weight:800}}
.stat .t{{font-size:16px;color:{SUB};line-height:1.35;margin-top:3px}}
.foot{{position:absolute;left:56px;right:200px;bottom:26px;font-size:13px;color:{MUTE};line-height:1.45}}
.wm{{position:absolute;right:48px;bottom:32px;font-size:18px;color:{MUTE};font-weight:600}}
</style></head><body><div class="wrap">
<div class="kick">OpenAI vs Anthropic · as of Dec 3, 2026</div>
<h1>Almost the same price tag.<br><span class="o">24x</span> the quarterly loss.</h1>
<div class="dek">Anthropic is public and worth ~$1.5T. OpenAI is struggling to raise money at $1.25T.<br>Here's what each one actually did in Q3 2026 (Jul–Sep).</div>

<div class="heads"><div></div><div class="oa">OpenAI</div><div class="an">Anthropic</div></div>
<div class="row"><div class="lab">Valuation</div>
 <div class="v oa">$1.25T<small>private round target, cut from $1.4T+</small></div>
 <div class="v an">~$1.5T<small>Nasdaq: ANT, $111.78 at Dec 2 close</small></div></div>
<div class="row"><div class="lab">Q3 2026 revenue</div>
 <div class="v oa">$10.0B<small>+49% vs Q2</small></div>
 <div class="v an">$17.0B<small>+47% vs Q2</small></div></div>
<div class="row"><div class="lab">Q3 2026 operating loss<br><span style="font-weight:400;font-size:15px">incl. stock-based comp</span></div>
 <div class="v oa">−$13.5B</div>
 <div class="v an">−$0.57B</div></div>
<div class="row"><div class="lab">Lost per $1 of revenue</div>
 <div class="v oa">$1.35</div>
 <div class="v an">$0.03</div></div>
<div class="row"><div class="lab">Biggest 2026 raise</div>
 <div class="v oa">$122B<small>now seeking up to $20B more<br>IPO pushed to H1 2027</small></div>
 <div class="v an">$119.5B<small>IPO + private placement, Nov 20<br>largest IPO ever</small></div></div>

<div class="sec">One square = Anthropic's entire Q3 operating loss <span>($567M)</span></div>
<div class="units">
 <div class="n an">Anthropic</div><div><span class="sq" style="background:{AN}"></span></div>
 <div class="n oa">OpenAI</div><div>{sq}</div>
</div>

<div class="bottom">
 <div><div class="sec" style="margin-top:20px">Quarterly revenue <span>($B)</span></div>{svg}</div>
 <div class="side" style="padding-top:64px">
  <div class="stat"><div class="big">45x</div><div class="t">Anthropic's quarterly revenue growth, Q1 2025 → Q3 2026 ($376M → $17.0B)</div></div>
  <div class="stat"><div class="big">+35%</div><div class="t">ANT vs its $83 IPO price. It opened at $111.50 on day one, dipped, and is back there.</div></div>
 </div>
</div>
</div>
<div class="foot">Sources: Anthropic S-1/prospectus (quarterly results) &amp; IPO closing release; FT (Dec 1, 2026) via CoinDesk; Bloomberg via Quartz, Yahoo Finance (OpenAI Q3); StockAnalysis, Nasdaq (ANT). OpenAI figures are private, investor-reported; its Q3 loss excl. stock comp was ~$10.9B. The two count cloud-partner revenue differently. OpenAI quarterly data before Q2 2026 not shown.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open("chart.html","w").write(html)
out=sys.argv[1]
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1080,1500","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "work-openai-anthropic/chart.html").as_uri()],check=True,capture_output=True)
print("ok",out)
