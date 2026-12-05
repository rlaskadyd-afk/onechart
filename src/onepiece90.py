from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
W,H=1200,1500
RED="#d7262e"; INK="#14161a"; SUB="#4a4f57"; MUTE="#6b7280"; GRID="#e4e1da"; BAR="#2b3442"; SEA="#1f6fb2"
L=[("One Piece","1997–","Shueisha",600,"circ"),
("Doraemon","1969–96","Shogakukan",300,"sold"),
("Golgo 13","1968–","Shogakukan",300,"circ"),
("Detective Conan","1994–","Shogakukan",270,"circ"),
("Dragon Ball","1984–95","Shueisha",260,"sold"),
("Naruto","1999–2014","Shueisha",250,"circ"),
("Demon Slayer","2016–20","Shueisha",220,"circ"),
("Slam Dunk","1990–96","Shueisha",185,"circ"),
("KochiKame","1976–2016","Shueisha",157.2,"circ"),
("Jujutsu Kaisen","2018–24","Shueisha",150,"circ"),
("Crayon Shin-chan","1990–","Futabasha",148,"circ"),
("Attack on Titan","2009–21","Kodansha",140,"circ")]
BW=540  # px for 600M
rows=""; TOP=640; RH=46
for i,(t,y,p,v,k) in enumerate(L):
    top=TOP+i*RH; w=v/600*BW
    hl = i==0
    col = RED if hl else ("#3b4656" if t not in ("Dragon Ball","Naruto","Doraemon","Golgo 13") else "#8a95a5")
    val=("%g"%v)+"M"
    rows+=f'''<div class="row{' alt' if i%2 else ''}" style="top:{top}px">
<div class="rk">{i+1}</div><div class="tt{' hl' if hl else ''}">{t}<span>{y} · {p}</span></div>
<div class="bar" style="width:{w:.0f}px;background:{col}"></div><div class="val{' hl' if hl else ''}" style="left:{470+w+12:.0f}px">{val}</div></div>'''
PV=[("Demon Slayer",220,23),("Doraemon",300,45),("Dragon Ball",260,42),("Slam Dunk",185,31),("One Piece",600,114),("Jujutsu Kaisen",150,30),("Attack on Titan",140,34),("Naruto",250,72)]
cols=""; x0=48; cw=138
for j,(t,v,n) in enumerate(PV):
    r=v/n; h=r/9.6*64
    c = "#0f7b6c" if j==0 else (RED if t=="One Piece" else "#9aa3b0")
    cols+=f'''<div class="pv" style="left:{x0+j*cw}px"><div class="pvn" style="bottom:{52+h+8:.0f}px;color:{c if j==0 or t=='One Piece' else INK}">{r:.1f}M</div>
<div class="pvb" style="height:{h:.0f}px;background:{c}"></div><div class="pvt">{t}</div><div class="pvs">{n} vols</div></div>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:#fbfaf7;font-family:"Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
.ab{{position:absolute}}
.eyebrow{{left:48px;top:48px;font-weight:800;font-size:20px;letter-spacing:3px;color:{RED}}}
h1{{position:absolute;left:46px;top:84px;font-family:"Archivo";font-weight:900;font-stretch:112%;font-size:62px;line-height:1.04;letter-spacing:-1px;width:1110px}}
h1 em{{font-style:normal;color:{RED}}}
.sub{{left:48px;top:236px;font-size:23px;font-weight:500;color:{SUB};line-height:1.38;width:1100px}}
.sub b{{color:{INK};font-weight:700}}
.hero{{left:48px;top:330px;width:1104px;height:262px;background:#fff;border:1.5px solid {GRID};border-radius:14px}}
.hl1{{position:absolute;left:24px;font-size:16px;font-weight:800;letter-spacing:1.6px;color:{MUTE}}}
.seg{{position:absolute;height:44px;display:flex;align-items:center;padding-left:14px;font-size:17px;font-weight:700;color:#fff;white-space:nowrap;overflow:hidden}}
.tot{{position:absolute;font-family:"Archivo";font-weight:900;font-size:30px}}
.note{{position:absolute;font-size:16px;font-weight:700}}
.lh{{left:48px;top:606px;font-size:15px;font-weight:800;letter-spacing:1.8px;color:{MUTE}}}
.row{{position:absolute;left:48px;width:1104px;height:{RH}px;border-bottom:1px solid {GRID}}}
.row.alt{{background:#f3f1ec}}
.rk{{position:absolute;left:10px;top:0;height:{RH}px;line-height:{RH}px;width:34px;font-family:"Archivo";font-weight:800;font-size:20px;color:{MUTE}}}
.tt{{position:absolute;left:50px;top:6px;font-size:20px;font-weight:700;line-height:1.05}}
.tt span{{display:block;font-size:13px;font-weight:500;color:{MUTE};margin-top:3px}}
.tt.hl{{color:{RED};font-weight:800}}
.bar{{position:absolute;left:470px;top:11px;height:24px;border-radius:3px}}
.val{{position:absolute;top:0;height:{RH}px;line-height:{RH}px;font-family:"Archivo";font-weight:800;font-size:21px}}
.val.hl{{color:{RED};font-size:24px}}
.pvh{{left:48px;top:1210px;font-size:15px;font-weight:800;letter-spacing:1.8px;color:{MUTE}}}
.pvh2{{left:48px;top:1232px;font-size:17px;font-weight:500;color:{SUB}}}
.pv{{position:absolute;top:1250px;width:128px;height:162px}}
.pvb{{position:absolute;left:34px;bottom:52px;width:60px;border-radius:3px 3px 0 0}}
.pvn{{position:absolute;left:0;width:128px;text-align:center;bottom:122px;font-family:"Archivo";font-weight:800;font-size:20px}}
.pv:nth-child(n){{}}
.pvt{{position:absolute;left:0;bottom:26px;width:128px;text-align:center;font-size:15px;font-weight:700}}
.pvs{{position:absolute;left:0;bottom:8px;width:128px;text-align:center;font-size:13px;color:{MUTE}}}
.base{{left:48px;top:1359px;width:1104px;height:2px;background:{INK}}}
.wm{{position:absolute;right:48px;bottom:32px;font-size:18px;line-height:18px;font-weight:700;color:#6b7280}}
.foot{{left:48px;top:1428px;width:880px;font-size:12.5px;line-height:1.35;color:#8a8f98}}
</style></head><body>
<div class="ab eyebrow">ALL-TIME MANGA SALES · TOP 12</div>
<h1>One Piece has outsold <em>Dragon Ball and Naruto combined</em></h1>
<div class="ab sub">Copies in circulation, millions. One Piece crossed <b>600M</b> with Vol. 114 in March 2026 — and Vol. 116 drops <b>Dec 4</b>. Even the #2 and #3 series on the list put together only tie it.</div>
<div class="ab hero">
 <div class="hl1" style="top:18px">ONE PIECE</div>
 <div class="seg" style="left:24px;top:42px;width:675px;background:{RED}">Japan 450M</div>
 <div class="seg" style="left:699px;top:42px;width:225px;background:#f08a8f">Overseas 150M</div>
 <div class="tot" style="left:938px;top:46px;color:{RED}">600M</div>
 <div class="hl1" style="top:100px">DRAGON BALL + NARUTO</div>
 <div class="seg" style="left:24px;top:124px;width:390px;background:#4b5666">Dragon Ball 260M</div>
 <div class="seg" style="left:414px;top:124px;width:375px;background:#7b8696">Naruto 250M</div>
 <div style="position:absolute;left:789px;top:124px;width:135px;height:44px;border:2px dashed {RED};border-left:none;border-radius:0 4px 4px 0"></div>
 <div class="note" style="left:800px;top:136px;color:{RED}">−90M short</div>
 <div class="tot" style="left:938px;top:128px">510M</div>
 <div class="hl1" style="top:182px">DORAEMON + GOLGO 13 (#2 + #3)</div>
 <div class="seg" style="left:24px;top:206px;width:450px;background:#4b5666">Doraemon 300M</div>
 <div class="seg" style="left:474px;top:206px;width:450px;background:#7b8696">Golgo 13 300M</div>
 <div class="tot" style="left:938px;top:210px">600M</div>
 <div class="note" style="left:1040px;top:218px;color:{MUTE}">a tie</div>
</div>
<div class="ab lh">RANK · SERIES · RUN · PUBLISHER</div>
{rows}
<div class="ab pvh">COPIES PER VOLUME</div>
<div class="ab pvh2">Fewer books, bigger hits: Demon Slayer moved ~9.6M per volume across just 23 volumes.</div>
{cols}
<div class="ab base"></div>
<div class="ab foot">Sources: Shueisha / ONE PIECE.com (600M, Mar 4 2026), ORICON, Anime News Network, Wikipedia "List of best-selling manga" (publisher figures; most are copies in print incl. digital, Doraemon &amp; Dragon Ball are copies sold). Figure dates vary 2014–2026. Per-volume = total / volumes at time of figure (One Piece: Vol. 114).</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open("onepiece90.html","w").write(html)
out=os.environ.get("OUT",str(ROOT / "src/onepiece90-draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/onepiece90.html").as_uri()],check=True,capture_output=True)
print(out)
