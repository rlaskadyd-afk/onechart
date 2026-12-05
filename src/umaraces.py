from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import subprocess, os
H=[("Symboli Rudolf",1981,16,13,1,1,684824200),("Tokai Teio",1988,12,9,0,0,625633500),("El Condor Pasa",1995,11,8,3,0,453000800),
("Oguri Cap",1985,32,22,6,1,912512000),("Daiwa Scarlet",2004,12,8,4,0,786685000),("Grass Wonder",1995,15,9,1,0,691646000),
("Kitasan Black",2012,20,12,2,4,1876843000),("Special Week",1995,17,10,4,2,1092623000),("Mejiro McQueen",1987,21,12,6,1,1014657700),
("Silence Suzuka",1994,16,9,1,0,455984000),("Mr. C.B.",1980,15,8,3,1,409598100),("Gold Ship",2009,28,13,3,2,1397767000),
("Vodka",2004,26,10,5,3,1333565800),("Rice Shower",1989,25,6,5,2,729497200),("Twin Turbo",1988,35,6,2,0,186707600),("Haru Urara",1996,113,0,5,7,1129000)]
H.sort(key=lambda h:(-h[3]/h[2],-h[3]))
def tier(r):
    if r>=0.75: return ("S","#e8457c")
    if r>=0.55: return ("A","#1b1b1b")
    if r>=0.40: return ("B","#6b7280")
    if r>0: return ("C","#a8a29e")
    return ("0","#2f7fd8")
rows=""; TOP=480; RH=60
for k,(nm,yr,st,w,s2,s3,e) in enumerate(H):
    r=w/st; t,c=tier(r); top=TOP+k*RH
    alt=" alt" if k%2 else ""
    hl=" hu" if w==0 else ""
    eb=e/1876843000*190
    ef=("¥%.2fB"%(e/1e9)) if e>=1e9 else (("¥%dM"%round(e/1e6)) if e>=1e7 else ("¥%.1fM"%(e/1e6)))
    wbar='<div class="wb" style="width:%dpx;background:%s"></div>'%(max(r*260,3),c)
    rows+=('<div class="row'+alt+hl+'" style="top:%dpx">'%top
      +'<div class="rk">%d</div>'%(k+1)
      +'<div class="nm"><b>'+nm+'</b><span>foaled '+str(yr)+'</span></div>'
      +'<div class="tg" style="background:'+c+'">'+t+'</div>'
      +'<div class="wr">'+wbar+'<div class="pc" style="color:'+c+'">%.1f%%</div></div>'%(r*100+1e-9)
      +'<div class="rc"><div><b>%d</b> wins in <b>%d</b></div><span>%d-%d-%d</span></div>'%(w,st,w,s2,s3)
      +'<div class="er"><div class="eb" style="width:%dpx"></div><div class="ev">'%max(eb,3)+ef+'</div></div>'
      +'</div>')
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1600px;background:#f6f2ec;font-family:"Inter Tight","Inter",sans-serif;color:#1b1b1b;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:23px;letter-spacing:3px;color:#e8457c}
.pill{position:absolute;right:48px;top:52px;background:#1b1b1b;color:#fff;font-family:"Anton";font-size:30px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}
h1{position:absolute;left:45px;top:98px;font-family:"Anton";font-weight:400;font-size:96px;line-height:1.03;text-transform:uppercase;white-space:nowrap}
h1 em{font-style:normal;color:#e8457c}
.sub{position:absolute;left:48px;top:310px;font-size:26px;font-weight:500;color:#3a3833;line-height:1.34;width:1100px}
.sub b{font-weight:800;color:#1b1b1b}
.hd{position:absolute;top:440px;font-size:15px;font-weight:800;letter-spacing:2px;color:#6b665c}
.line{position:absolute;left:48px;top:468px;width:1104px;height:4px;background:#1b1b1b}
.row{position:absolute;left:48px;width:1104px;height:60px;border-bottom:1px solid #e2dccf}
.row.alt{background:#efe9df}
.row.hu{background:#e6eefb;border:2px solid #2f7fd8}
.row>div{position:absolute;top:0;height:60px;display:flex;align-items:center}
.rk{left:10px;width:40px;font-family:"Anton";font-size:26px;color:#8b867c}
.nm{left:56px;width:250px;flex-direction:column;align-items:flex-start!important;justify-content:center}
.nm b{font-size:24px;font-weight:800;line-height:1.1}
.nm span{font-size:14px;font-weight:600;color:#8b867c}
.tg{left:312px;width:38px;height:38px!important;top:11px!important;justify-content:center;color:#fff;font-family:"Anton";font-size:24px;border-radius:6px}
.wr{left:368px;width:380px}
.wb{height:24px;border-radius:2px}
.pc{font-family:"Anton";font-size:26px;margin-left:10px}
.rc{left:700px;width:170px;flex-direction:column;align-items:flex-start!important;justify-content:center;font-size:18px;font-weight:500}
.rc b{font-weight:800}
.rc span{font-size:14px;color:#8b867c;font-weight:600}
.er{left:868px;width:236px}
.eb{height:16px;background:#c9bfae;border-radius:2px}
.ev{font-size:17px;font-weight:700;margin-left:8px;white-space:nowrap}
.leg{position:absolute;left:48px;top:1452px;width:1104px;font-size:17px;font-weight:600;color:#55514a;line-height:1.5}
.leg i{display:inline-block;width:22px;height:22px;border-radius:4px;color:#fff;font-style:normal;font-family:"Anton";font-size:15px;text-align:center;line-height:22px;margin:0 6px 0 14px;vertical-align:-4px}
.foot{position:absolute;left:48px;bottom:24px;font-size:14px;color:#8b867c;width:940px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
body=('<div class="eyebrow">UMAMUSUME 2ND ANNIVERSARY · REAL RACE RECORDS</div><div class="pill">16 HORSES</div>'
 +'<h1>The Real Horses Behind<br><em>Umamusume</em>, Ranked</h1>'
 +'<div class="sub">Ranked by career win rate. <b>Symboli Rudolf</b> won 13 of 16 starts. <b>Haru Urara</b> ran 113 races, never won once, and became a sensation in Japan anyway.</div>'
 +'<div class="hd" style="left:58px">#</div><div class="hd" style="left:104px">HORSE</div><div class="hd" style="left:352px">TIER</div><div class="hd" style="left:416px">WIN RATE</div><div class="hd" style="left:748px">RECORD · W-2-3</div><div class="hd" style="left:916px">CAREER EARNINGS</div>'
 +'<div class="line"></div>'+rows
 +'<div class="leg">Tier by win rate:<i style="background:#e8457c">S</i>75%+<i style="background:#1b1b1b">A</i>55–74%<i style="background:#6b7280">B</i>40–54%<i style="background:#a8a29e">C</i>under 40%<i style="background:#2f7fd8">0</i>zero wins<br>Top earner: Kitasan Black, ¥1.88B · Busiest: Haru Urara, 113 starts</div>'
 +'<div class="foot">Sources: career records and earnings from each horse&#39;s Wikipedia entry, citing JBIS / netkeiba race records (Oguri Cap includes NAR + JRA starts). Earnings in Japanese yen as reported; El Condor Pasa includes France. Ties sorted by total wins.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/umaraces.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1600","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/umaraces.html").as_uri()],check=True,capture_output=True)
print(out)
