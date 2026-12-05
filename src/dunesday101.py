from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
W,H=1200,1500
BG="#f5f0e6"; INK="#16130f"; SUB="#4a4339"; MUTE="#7a7266"; GRID="#e2d9c8"
AV="#5b2bb5"; DU="#c46a1f"; DU2="#e3a15e"
X0=330; SC=720/3.0
def bar(y,label,sub,v,col,txt):
    w=v*SC
    return f'<div class="lab" style="top:{y}px">{label}<span>{sub}</span></div><div class="bar" style="left:{X0}px;top:{y}px;width:{w:.0f}px;background:{col}"></div><div class="val" style="left:{X0+w+14:.0f}px;top:{y+6}px;color:{col}">{txt}</div>'
rows=bar(318,"Avengers: Endgame","2019",2.943,AV,"$2.94B")
rows+=bar(390,"Avengers: Infinity War","2018",2.052,AV,"$2.05B")
rows+=bar(462,"The Avengers","2012",1.521,AV,"$1.52B")
rows+=bar(534,"Avengers: Age of Ultron","2015",1.405,AV,"$1.41B")
d1=0.411*SC; d2=0.715*SC; yD=640
rows+=f'''<div class="lab" style="top:{yD}px">Dune + Dune: Part Two<span>2021 + 2024, combined</span></div>
<div class="bar" style="left:{X0}px;top:{yD}px;width:{d1:.0f}px;background:{DU2}"></div>
<div class="bar" style="left:{X0+d1:.0f}px;top:{yD}px;width:{d2:.0f}px;background:{DU};border-radius:0 4px 4px 0"></div>
<div class="inb" style="left:{X0+10}px;top:{yD+14}px">$0.41B</div>
<div class="inb" style="left:{X0+d1+10:.0f}px;top:{yD+14}px">$0.71B</div>
<div class="val" style="left:{X0+d1+d2+14:.0f}px;top:{yD+6}px;color:{DU}">$1.13B</div>
<div class="gap" style="left:{X0+d1+d2:.0f}px;top:{yD+62}px;width:{(1.405-1.126)*SC:.0f}px"></div>
<div class="gapt" style="left:{X0+d1+d2-40:.0f}px;top:{yD+74}px">$0.28B short of the weakest Avengers</div>
<div class="vline" style="left:{X0+1.405*SC:.0f}px;top:520px;height:{yD+70-520}px"></div>'''
for t in [0,1,2,3]:
    rows+=f'<div class="tick" style="left:{X0+t*SC-20:.0f}px">&#36;{t}B</div><div class="tl" style="left:{X0+t*SC:.0f}px"></div>'
tab=[("Avengers: Endgame",2019,"$356M","$357.1M","$2.94B","8.3x",AV),
("Avengers: Infinity War",2018,"$350M","$257.7M","$2.05B","5.9x",AV),
("The Avengers",2012,"$220M","$207.4M","$1.52B","6.9x",AV),
("Avengers: Age of Ultron",2015,"$250M","$191.3M","$1.41B","5.6x",AV),
("Dune: Part Two",2024,"$190M","$82.5M","$0.71B","3.8x",DU),
("Dune*",2021,"$165M","$41.0M","$0.41B","2.5x",DU)]
tr="".join(f'<tr><td class="f"><i style="background:{c}"></i>{n}</td><td>{y}</td><td>{b}</td><td>{o}</td><td><b>{w}</b></td><td><b style="color:{c}">{m}</b></td></tr>' for n,y,b,o,w,m,c in tab)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
div{{position:absolute}}
.tag{{right:56px;top:52px;background:{INK};color:{BG};font-weight:800;font-size:17px;letter-spacing:1.5px;padding:8px 14px;border-radius:6px}}
h1{{position:absolute;left:56px;top:96px;width:1090px;font-family:"Oswald";font-weight:700;font-size:62px;line-height:1.04;text-transform:uppercase;letter-spacing:-.3px}}
h1 .a{{color:{AV}}} h1 .d{{color:{DU}}}
.dek{{left:56px;top:244px;font-size:19px;color:{SUB};font-weight:500}}
.lab{{left:56px;width:260px;font-size:19px;font-weight:800;line-height:22px;text-align:right}}
.lab span{{display:block;font-size:14px;font-weight:600;color:{MUTE}}}
.bar{{height:48px;border-radius:0 4px 4px 0}}
.val{{font-family:"Archivo";font-weight:900;font-size:30px;line-height:36px}}
.inb{{font-size:15px;font-weight:800;color:#fff}}
.vline{{width:0;border-left:2px dashed {INK};opacity:.55}}
.gap{{height:0;border-top:3px solid {INK}}}
.gapt{{font-size:15px;font-weight:800;color:{INK};white-space:nowrap}}
.tick{{top:770px;width:40px;text-align:center;font-size:13px;font-weight:700;color:{MUTE}}}
.tl{{top:300px;height:462px;width:0;border-left:1px solid {GRID};z-index:-1}}
.sep{{left:56px;top:612px;width:1088px;border-top:1.5px solid {GRID}}}
.box{{left:56px;top:812px;width:1088px;background:#fffdf8;border:1.5px solid {GRID};border-radius:14px;padding:16px 22px 10px}}
.ht{{position:static;font-size:14px;font-weight:800;letter-spacing:1.6px;color:{MUTE};margin-bottom:6px}}
table{{width:100%;border-collapse:collapse;font-size:18px}}
th{{text-align:right;font-size:13px;font-weight:800;color:{MUTE};letter-spacing:.6px;padding:8px 6px;border-bottom:1.5px solid {GRID};text-transform:uppercase}}
td{{text-align:right;padding:9px 6px;border-bottom:1px solid #efe8db;font-weight:600;color:{SUB};font-variant-numeric:tabular-nums}}
td b{{color:{INK};font-weight:800}}
th:first-child,td.f{{text-align:left}}
td.f{{color:{INK};font-weight:800}}
td.f i{{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:10px}}
tr:last-child td{{border-bottom:none}}
.strip{{left:56px;top:1200px;width:1088px;height:150px;background:{INK};border-radius:14px;color:{BG}}}
.st{{left:28px;top:20px;font-size:14px;font-weight:800;letter-spacing:1.6px;color:#bfb6a6}}
.sc{{top:52px;font-family:"Archivo";font-weight:900;font-size:34px;line-height:40px;white-space:nowrap}}
.ss{{top:100px;font-size:15px;font-weight:600;color:#cfc6b6}}
.sq{{top:50px;font-size:22px;line-height:1.3;font-weight:800}}
.sq span{{color:{DU2}}}
.foot{{left:56px;top:1376px;width:930px;font-size:12.5px;line-height:1.4;color:#8a8275}}
.wm{{right:56px;bottom:34px;font-size:18px;line-height:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="tag">DUNESDAY · DEC 18</div>
<h1>Every <span class="a">Avengers</span> movie<br>outgrossed both <span class="d">Dune</span> films combined</h1>
<div class="dek">Worldwide box office. Avengers: Doomsday and Dune: Part Three open the same day.</div>
<div class="sep"></div>
{rows}
<div class="box"><div class="ht">THE FULL TALE OF THE TAPE</div>
<table><tr><th>Film</th><th>Year</th><th>Budget</th><th>US opening</th><th>Worldwide</th><th>Gross ÷ budget</th></tr>{tr}</table></div>
<div class="strip">
<div class="st">LAST TIME TWO GIANTS SHARED A DATE · JUL 21, 2023</div>
<div class="sc" style="left:28px;color:#f4a6c9">Barbie $1.45B</div>
<div class="ss" style="left:28px">$162.0M US opening</div>
<div class="sc" style="left:310px;color:{BG}">Oppenheimer $0.98B</div>
<div class="ss" style="left:310px">$82.5M US opening</div>
<div class="sq" style="left:790px;width:300px">Both won. <span>Can Dunesday<br>do it twice?</span></div>
</div>
<div class="foot">*Dune (2021) opened same-day on HBO Max in the US; The Numbers lists $0.43B incl. re-releases (combined $1.15B, still below Ultron). Budgets are reported production budgets. Sources: Box Office Mojo title pages, cross-checked with The Numbers franchise tables (Dec 3, 2026). Release dates: Marvel Studios, Warner Bros./Legendary.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "src/dunesday101.html"),"w").write(html)
out=os.environ.get("OUT",str(ROOT / "src/dunesday-draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/dunesday101.html").as_uri()],check=True,capture_output=True)
print(out)
