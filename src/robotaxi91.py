from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os, math
W,H=1200,1500
TS="#e0262f"; WY="#0e9488"; INK="#111827"; SUB="#4b5563"; MUTE="#6b7280"; GRID="#e5e7eb"; BG="#f6f7f9"
S=186
def sq(v,m): return S*math.sqrt(v/m)
def card(x,y,tag,title,tv,wv,tlab,wlab,tsub,wsub,winner,wtxt,note):
    m=max(tv,wv); ts=sq(tv,m); ws=sq(wv,m)
    base=y+320
    wc=TS if winner=="T" else WY
    return f'''<div class="card" style="left:{x}px;top:{y}px"></div>
<div class="ctag" style="left:{x+26}px;top:{y+22}px">{tag}</div>
<div class="ctit" style="left:{x+26}px;top:{y+48}px">{title}</div>
<div class="win" style="left:{x+26}px;top:{y+88}px;color:{wc};border-color:{wc}">{wtxt}</div>
<div class="sq" style="left:{x+40}px;top:{base-ts:.0f}px;width:{ts:.0f}px;height:{ts:.0f}px;background:{TS}"></div>
<div class="sq" style="left:{x+290}px;top:{base-ws:.0f}px;width:{ws:.0f}px;height:{ws:.0f}px;background:{WY}"></div>
<div class="v" style="left:{x+40}px;top:{base+12}px;color:{TS}">{tlab}</div>
<div class="vs" style="left:{x+40}px;top:{base+50}px">{tsub}</div>
<div class="v" style="left:{x+290}px;top:{base+12}px;color:{WY}">{wlab}</div>
<div class="vs" style="left:{x+290}px;top:{base+50}px">{wsub}</div>
<div class="cn" style="left:{x+26}px;top:{y+396}px">{note}</div>'''
def dots(x,y,n,col,per=5,sz=30,gap=12):
    s=""
    for i in range(n):
        r,c=divmod(i,per); s+=f'<div class="dot" style="left:{x+c*(sz+gap)}px;top:{y-(r+1)*(sz+gap)+gap}px;width:{sz}px;height:{sz}px;background:{col}"></div>'
    return s
cx=[48,612]; cy=[336,792]
cards = card(cx[0],cy[0],"SAME CITY · AUSTIN, TX","Service area, sq mi",690,150,"690","150","Tesla · Dec 2, 2026","Waymo · since Jul 2026","T","Tesla 4.6x bigger","Tesla added 248 sq mi on Dec 2 alone, north to Round Rock.")
cards+= card(cx[1],cy[0],"BIGGEST ZONE EACH","Largest single-metro area, sq mi",690,350,"690","350+","Tesla · Austin","Waymo · Phoenix","T","Tesla ~2x bigger","Waymo's Phoenix zone grew past 350 sq mi in Aug 2026.")
cards+= card(cx[0],cy[1],"DRIVEN WITH NO ONE AT THE WHEEL","Total autonomous miles",10.17,300,"10.2M","300M+","Tesla · Dec 2, 2026","Waymo · Oct 28, 2026","W","Waymo ~30x more","Tesla's tiny square is not a typo. Area = miles.")
# cities card custom
x,y=cx[1],cy[1]; base=y+320
cards+=f'''<div class="card" style="left:{x}px;top:{y}px"></div>
<div class="ctag" style="left:{x+26}px;top:{y+22}px">FOOTPRINT</div>
<div class="ctit" style="left:{x+26}px;top:{y+48}px">U.S. cities with rides</div>
<div class="win" style="left:{x+26}px;top:{y+88}px;color:{WY};border-color:{WY}">Waymo ~2x more</div>
{dots(x+40,base,8,TS)}{dots(x+290,base,15,WY)}
<div class="v" style="left:{x+40}px;top:{base+12}px;color:{TS}">8</div>
<div class="vs" style="left:{x+40}px;top:{base+50}px">Tesla · TX + FL only</div>
<div class="v" style="left:{x+290}px;top:{base+12}px;color:{WY}">15</div>
<div class="vs" style="left:{x+290}px;top:{base+50}px">Waymo · Oct 28, 2026</div>
<div class="cn" style="left:{x+26}px;top:{y+396}px">1 dot = 1 city. Tesla: Austin, Dallas, Fort Worth, Houston,<br>San Antonio, Miami, Orlando, Tampa.</div>'''
# pace strip
PW=420
p1=80600/230400*PW
pace=f'''<div class="ab strip"></div>
<div class="ab ctag" style="left:74px;top:1272px">BUT TESLA IS SPEEDING UP · ROBOTAXI MILES PER DAY</div>
<div class="ab pl" style="left:74px;top:1304px">~6 weeks ago</div><div class="ab pb" style="left:220px;top:1304px;width:{p1:.0f}px;background:#f3a3a7"></div><div class="ab pv" style="left:{220+p1+12:.0f}px;top:1300px">80,600</div>
<div class="ab pl" style="left:74px;top:1342px">Now</div><div class="ab pb" style="left:220px;top:1342px;width:{PW}px;background:{TS}"></div><div class="ab pv" style="left:{220+PW+12}px;top:1338px;color:{TS}">230,400 <span>2.9x</span></div>
<div class="ab math" style="left:862px;top:1274px">Even at that pace, Tesla needs <b>~3.4 years</b> to drive the 300M miles Waymo already had in October.</div>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
.ab{{position:absolute}}
.eyebrow{{left:48px;top:46px;font-weight:800;font-size:19px;letter-spacing:3px;color:{MUTE}}}
h1{{position:absolute;left:46px;top:78px;font-family:"Archivo";font-weight:900;font-stretch:112%;font-size:60px;line-height:1.05;letter-spacing:-1px;width:1110px}}
h1 .t{{color:{TS}}} h1 .w{{color:{WY}}}
.sub{{left:48px;top:226px;font-size:22px;font-weight:500;color:{SUB};line-height:1.38;width:1110px}}
.sub b{{color:{INK}}}
.lg{{font-size:17px;font-weight:700;display:flex;align-items:center;gap:8px}}
.lg i{{display:inline-block;width:16px;height:16px;border-radius:2px}}
.card{{position:absolute;width:540px;height:440px;background:#fff;border:1.5px solid {GRID};border-radius:16px}}
.ctag{{position:absolute;font-size:14px;font-weight:800;letter-spacing:1.6px;color:{MUTE}}}
.ctit{{position:absolute;font-size:26px;font-weight:800}}
.win{{position:absolute;font-size:16px;font-weight:800;border:2px solid;border-radius:999px;padding:4px 12px}}
.sq{{position:absolute;border-radius:3px}}
.dot{{position:absolute;border-radius:50%}}
.v{{position:absolute;font-family:"Archivo";font-weight:900;font-size:34px;line-height:36px}}
.vs{{position:absolute;font-size:14.5px;font-weight:600;color:{MUTE}}}
.cn{{position:absolute;font-size:14.5px;font-weight:500;color:{SUB};line-height:1.35;width:490px}}
.strip{{left:48px;top:1250px;width:1104px;height:130px;background:#fff;border:1.5px solid {GRID};border-radius:16px}}
.pl{{font-size:16px;font-weight:700;color:{SUB};line-height:26px}}
.pb{{height:26px;border-radius:3px}}
.pv{{font-family:"Archivo";font-weight:900;font-size:26px}}
.pv span{{font-family:"Inter";font-size:15px;font-weight:800;color:#fff;background:{TS};border-radius:999px;padding:2px 8px;margin-left:6px;vertical-align:4px}}
.math{{font-size:16px;line-height:1.38;color:{SUB};width:270px}}
.math b{{color:{INK};font-size:19px}}
.foot{{left:48px;top:1396px;width:900px;font-size:12.5px;line-height:1.38;color:#8a8f98}}
.wm{{position:absolute;right:48px;bottom:32px;font-size:18px;line-height:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="ab eyebrow">ROBOTAXI SCOREBOARD · DECEMBER 2026</div>
<h1><span class="t">Tesla</span> has the bigger map.<br><span class="w">Waymo</span> has 30x the miles.</h1>
<div class="ab sub">Tesla's Robotaxi just passed <b>10 million</b> autonomous miles and grew Austin to <b>690 sq mi</b>. Here's how that stacks up. Squares are drawn to scale: area = value.</div>
<div class="ab lg" style="left:48px;top:298px"><i style="background:{TS}"></i>Tesla Robotaxi</div>
<div class="ab lg" style="left:240px;top:298px"><i style="background:{WY}"></i>Waymo</div>
{cards}
{pace}
<div class="ab foot">Sources: Tesla robotaxi page &amp; @robotaxi (10.17M mi, Dec 2 2026); Robotaxi Tracker / Not a Tesla App (Austin 442→690 sq mi, Dec 2); Sawyer Merritt / Digg (80,600→230,400 mi/day; 8 cities); Alphabet Q3 2026 call, CNBC (Waymo 300M+ mi, 15 cities, Oct 28); KXAN / robotracker.app (Waymo Austin 150 sq mi); Axios / KJZZ (Waymo Phoenix 350+ sq mi, Aug 13). Tesla's counter is a live estimate from fleet pace. 3.4 yrs = (300M − 10.17M) ÷ 230,400/day.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open("robotaxi91.html","w").write(html)
out=os.environ.get("OUT",str(ROOT / "src/robotaxi91-draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/robotaxi91.html").as_uri()],check=True,capture_output=True)
print(out)
