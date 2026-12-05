from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
W,H=1200,1500
INK="#111827"; SUB="#4b5563"; MUTE="#6b7280"; GRID="#e5e7eb"; BG="#f6f7f9"
TOP="#1b62d6"; MID="#9aa3b2"; REL="#d3302f"
# name, P, GF, GA, Pts, pos, label dx, dy, anchor
T=[("Arsenal",13,20,10,30,1),("Man City",13,26,16,26,2),("Liverpool",13,21,12,25,3),("Brighton",13,26,10,23,4),
("Bournemouth",13,20,15,22,5),("Brentford",13,25,12,21,6),("Leeds",13,17,11,20,7),("Chelsea",13,24,24,19,8),
("Newcastle",13,18,19,19,9),("Hull",13,17,14,18,10),("Spurs*",12,14,11,18,11),("Aston Villa",13,18,20,18,12),
("Everton",13,14,17,17,13),("Coventry",13,15,24,15,14),("Forest",13,13,18,13,15),("Ipswich",13,17,26,12,16),
("Fulham*",12,12,15,11,17),("Sunderland",13,9,21,9,18),("Man Utd",13,15,29,8,19),("Palace",13,15,32,7,20)]
gf=sum(t[2] for t in T); ga=sum(t[3] for t in T); assert gf==ga, (gf,ga)
avg=gf/20
# plot area
PX0,PY0,PX1,PY1=130,360,1130,1150
XMIN,XMAX=7,28; YMIN,YMAX=4,34   # y: conceded, fewer = top
def X(v): return PX0+(v-XMIN)/(XMAX-XMIN)*(PX1-PX0)
def Y(v): return PY0+(v-YMIN)/(YMAX-YMIN)*(PY1-PY0)
def col(p): return TOP if p<=4 else (REL if p>=18 else MID)
# label offsets (dx,dy, anchor)
OFF={"Arsenal":(0,-34,"middle"),"Brighton":(0,-34,"middle"),"Man City":(-24,6,"end"),"Liverpool":(-20,6,"end"),
"Bournemouth":(-20,6,"end"),"Brentford":(20,6,"start"),"Leeds":(-18,-14,"end"),"Chelsea":(22,6,"start"),
"Newcastle":(20,-6,"start"),"Hull":(-18,18,"end"),"Spurs*":(-18,6,"end"),"Aston Villa":(18,18,"start"),
"Everton":(-18,6,"end"),"Coventry":(18,6,"start"),"Forest":(-18,6,"end"),"Ipswich":(18,6,"start"),
"Fulham*":(-18,6,"end"),"Sunderland":(16,6,"start"),"Man Utd":(20,6,"start"),"Palace":(20,6,"start")}
import math
s=[]
# quadrant tints
ax,ay=X(avg),Y(avg)
s.append(f'<rect x="{ax}" y="{PY0}" width="{PX1-ax}" height="{ay-PY0}" fill="#eaf1fd"/>')
s.append(f'<rect x="{PX0}" y="{ay}" width="{ax-PX0}" height="{PY1-ay}" fill="#fdeeee"/>')
# grid
for v in range(8,29,4):
    s.append(f'<line x1="{X(v)}" y1="{PY0}" x2="{X(v)}" y2="{PY1}" stroke="{GRID}" stroke-width="1"/>')
    s.append(f'<text x="{X(v)}" y="{PY1+30}" class="tick" text-anchor="middle">{v}</text>')
for v in range(10,35,4):
    s.append(f'<line x1="{PX0}" y1="{Y(v)}" x2="{PX1}" y2="{Y(v)}" stroke="{GRID}" stroke-width="1"/>')
    s.append(f'<text x="{PX0-14}" y="{Y(v)+6}" class="tick" text-anchor="end">{v}</text>')
s.append(f'<rect x="{PX0}" y="{PY0}" width="{PX1-PX0}" height="{PY1-PY0}" fill="none" stroke="#cfd5de" stroke-width="1.5"/>')
# avg lines
s.append(f'<line x1="{ax}" y1="{PY0}" x2="{ax}" y2="{PY1}" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="6 6"/>')
s.append(f'<line x1="{PX0}" y1="{ay}" x2="{PX1}" y2="{ay}" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="6 6"/>')
s.append(f'<text x="{ax+8}" y="{PY1-12}" class="avg">league avg {avg:.1f}</text>')
s.append(f'<text x="{PX0+8}" y="{ay-10}" class="avg">league avg {avg:.1f}</text>')
# quadrant names
s.append(f'<text x="{PX1-16}" y="630" class="q" text-anchor="end" fill="{TOP}">SCORE MORE, CONCEDE LESS</text>')
s.append(f'<text x="{PX0+16}" y="{PY0+32}" class="q">TIGHT BUT BLUNT</text>')
s.append(f'<text x="{PX1-16}" y="{PY1-40}" class="q" text-anchor="end">FUN TO WATCH</text>')
s.append(f'<text x="{PX0+16}" y="{PY1-40}" class="q" fill="{REL}">IN TROUBLE</text>')
# dots
for n,p,f,a,pts,pos in sorted(T,key=lambda t:-t[4]):
    r=6+pts*0.62
    c=col(pos)
    s.append(f'<circle cx="{X(f):.1f}" cy="{Y(a):.1f}" r="{r:.1f}" fill="{c}" fill-opacity="0.9" stroke="#fff" stroke-width="2.5"/>')
for n,p,f,a,pts,pos in T:
    dx,dy,anc=OFF[n]; c=col(pos); bold = pos<=4 or pos>=18 or n=="Chelsea"
    cls="lb" if bold else "lbm"
    s.append(f'<text x="{X(f)+dx:.1f}" y="{Y(a)+dy:.1f}" class="{cls}" text-anchor="{anc}" fill="{INK if bold else SUB}">{n} <tspan class="pt" fill="{c if c!=MID else MUTE}">{pts}</tspan></text>')
# axis titles
s.append(f'<text x="{(PX0+PX1)/2}" y="{PY1+66}" class="axt" text-anchor="middle">GOALS SCORED  →</text>')
s.append(f'<text transform="translate({PX0-62},{(PY0+PY1)/2}) rotate(-90)" class="axt" text-anchor="middle">←  GOALS CONCEDED (fewer is better)</text>')
svg=f'<svg class="ab" style="left:0;top:0" width="{W}" height="1260" viewBox="0 0 {W} 1260">{"".join(s)}</svg>'
# callouts (HTML)
def call(x,y,w,head,body,color):
    return f'<div class="ab call" style="left:{x}px;top:{y}px;width:{w}px;border-color:{color}"><b style="color:{color}">{head}</b><br>{body}</div>'
calls = call(548,374,290,"Arsenal: top on 30","Only 20 scored, 6th-best. But 10 conceded, joint-best.",TOP)
calls+= call(890,374,236,"Brighton: +16","Best goal difference in the league. Still 4th.",TOP)
calls+= call(890,922,236,"Chelsea: GD exactly 0","24 scored, 24 conceded. Won it in stoppage time last night.",INK)
calls+= call(640,1000,240,"Man Utd: 1 win in 13","29 conceded, 2nd-most. 19th on 8 pts.",REL)
res=[("Bournemouth","0–0","Brighton"),("Aston Villa","2–1","Everton"),("Brentford","1–1","Arsenal"),("Chelsea","2–1","Palace"),
("Hull","1–1","Forest"),("Liverpool","2–1","Sunderland"),("Man City","2–0","Leeds"),("Newcastle","2–1","Man Utd")]
cells=""
for i,(h,sc,a) in enumerate(res):
    cx=48+ (i%4)*276; cy=1290+(i//4)*44
    cells+=f'<div class="ab rs" style="left:{cx+18}px;top:{cy}px"><span class="h">{h}</span> <span class="sc">{sc}</span> <span class="h">{a}</span></div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
.ab{{position:absolute}}
.eyebrow{{left:48px;top:46px;font-weight:800;font-size:19px;letter-spacing:3px;color:{MUTE}}}
h1{{position:absolute;left:46px;top:78px;font-family:"Archivo";font-weight:900;font-stretch:112%;font-size:58px;line-height:1.05;letter-spacing:-1px;width:1110px}}
h1 .a{{color:{TOP}}}
.sub{{left:48px;top:222px;font-size:21px;font-weight:500;color:{SUB};line-height:1.4;width:1100px}}
.sub b{{color:{INK}}}
.lg{{top:300px;font-size:16px;font-weight:700;color:{SUB};display:flex;align-items:center;gap:8px}}
.lg i{{display:inline-block;width:15px;height:15px;border-radius:50%}}
svg text{{font-family:"Inter",sans-serif}}
.tick{{font-size:16px;fill:{MUTE};font-weight:600}}
.avg{{font-size:14px;fill:{MUTE};font-weight:700}}
.q{{font-size:15px;font-weight:800;letter-spacing:1.8px;fill:#8a93a3}}
.lb{{font-size:18px;font-weight:800}}
.lbm{{font-size:16px;font-weight:600}}
.pt{{font-weight:800}}
.axt{{font-size:15px;font-weight:800;letter-spacing:1.6px;fill:{MUTE}}}
.call{{background:#fff;border-left:4px solid;border-radius:6px;padding:9px 12px;font-size:14.5px;line-height:1.36;color:{SUB};box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.call b{{font-size:16px}}
.strip{{left:48px;top:1244px;width:1104px;height:150px;background:#fff;border:1.5px solid {GRID};border-radius:14px}}
.stag{{left:66px;top:1260px;font-size:14px;font-weight:800;letter-spacing:1.6px;color:{MUTE}}}
.rs{{font-size:16.5px;line-height:30px;white-space:nowrap}}
.rs .h{{font-weight:600;color:{SUB}}} .rs .sc{{font-family:"Archivo";font-weight:900;color:{INK};padding:0 4px}}
.foot{{left:48px;top:1410px;width:930px;font-size:12.5px;line-height:1.4;color:#8a8f98}}
.wm{{position:absolute;right:48px;bottom:32px;font-size:18px;line-height:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="ab eyebrow">PREMIER LEAGUE · AFTER MATCHWEEK 13</div>
<h1><span class="a">Arsenal</span> are top of the league.<br>Their attack isn't even top 5.</h1>
<div class="ab sub">Every club, goals scored vs goals conceded. Up and right is good. Bubble size = points (number next to each name). Dashed lines = league average.</div>
<div class="ab lg" style="left:48px"><i style="background:{TOP}"></i>Top 4 · Champions League places</div>
<div class="ab lg" style="left:370px"><i style="background:{MID}"></i>5th–17th</div>
<div class="ab lg" style="left:500px"><i style="background:{REL}"></i>Bottom 3 · relegation zone</div>
{svg}
{calls}
<div class="ab strip"></div>
<div class="ab stag">LAST NIGHT · WED DEC 2, 2026</div>
{cells}
<div class="ab foot">Sources: Sky Sports, BBC Sport and Football Web Pages league tables (Dec 2, 2026, 22:10 UK), cross-checked with Opta Analyst and @premierleague. *Spurs and Fulham have played 12; one Matchweek 13 game is left. Points shown next to names.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "src/pl92.html"),"w").write(html)
out=os.environ.get("OUT",str(ROOT / "research/pl92/draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/pl92.html").as_uri()],check=True,capture_output=True)
print(out, gf, avg)
