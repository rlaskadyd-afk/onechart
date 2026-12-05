from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import subprocess, os
S=[("End of Beginning","Djo"),("Babydoll","Dominic Fike"),("back to friends","sombr"),("Beauty and a Beat","Justin Bieber"),("Swim","BTS"),("Man I Need","Olivia Dean"),("The Fate of Ophelia","Taylor Swift"),("DtMF","Bad Bunny"),("Billie Jean","Michael Jackson"),("Iris","Goo Goo Dolls")]
A=[("Choosin' Texas","Ella Langley"),("Man I Need","Olivia Dean"),("Janice STFU","Drake"),("Golden","HUNTR/X"),("The Fate of Ophelia","Taylor Swift"),("DtMF","Bad Bunny"),("Beauty and a Beat","Justin Bieber"),("Ordinary","Alex Warren"),("Be Her","Ella Langley"),("Raindance","Dave & Tems")]
COL={"Man I Need":"#2f9e6b","The Fate of Ophelia":"#7b5cd6","DtMF":"#e8742c","Beauty and a Beat":"#2f7fd8"}
SG="#1db954"; AP="#fa2d48"
TOP=690; RH=64; LX=48; RX=752; BW=400
rows=""; svg=""
for side,(lst,x,al) in enumerate([(S,LX,"left"),(A,RX,"left")]):
    for i,(s,a) in enumerate(lst):
        y=TOP+i*RH
        c=COL.get(s)
        bg=c if c else "#fff"; fg="#fff" if c else "#1b1b1b"; sub="rgba(255,255,255,.85)" if c else "#77726a"
        rows+='<div class="r" style="left:%dpx;top:%dpx;width:%dpx;background:%s;color:%s"><b class="n">%d</b><span class="s">%s</span><span class="a" style="color:%s">%s</span></div>'%(x,y,BW,bg,fg,i+1,s,sub,a)
for s,c in COL.items():
    i=[k for k,(t,_) in enumerate(S) if t==s][0]; j=[k for k,(t,_) in enumerate(A) if t==s][0]
    y1=TOP+i*RH+27; y2=TOP+j*RH+27; x1=LX+BW; x2=RX
    svg+='<path d="M%d %d C%d %d,%d %d,%d %d" stroke="%s" stroke-width="5" fill="none"/>'%(x1,y1,x1+150,y1,x2-150,y2,x2,y2,c)
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f4f1ea;font-family:"Inter Tight","Inter",sans-serif;color:#1b1b1b;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:23px;letter-spacing:3px;color:#6b6760}
.pill{position:absolute;right:48px;top:52px;background:#1b1b1b;color:#fff;font-family:"Anton";font-size:30px;padding:8px 20px 6px;line-height:1.1}
h1{position:absolute;left:45px;top:98px;font-family:"Anton";font-weight:400;font-size:92px;line-height:1.04;text-transform:uppercase;white-space:nowrap}
h1 .g{color:#1aa34a}h1 .p{color:#fa2d48}
.sub{position:absolute;left:48px;top:306px;font-size:25px;font-weight:500;color:#3a3833;line-height:1.34;width:1100px}
.sub b{font-weight:800;color:#1b1b1b}
table{position:absolute;left:48px;top:392px;width:1104px;border-collapse:collapse;font-size:20px}
td,th{padding:10px 12px;border-bottom:1px solid #d8d2c6;text-align:left}
th{font-size:15px;letter-spacing:2px;font-weight:800;border-bottom:3px solid #1b1b1b}
td.k{font-size:14px;letter-spacing:1.5px;font-weight:800;color:#8b867c;width:200px}
td.v{font-weight:800;width:452px}
td.v i{font-style:normal;font-weight:500;color:#77726a;font-size:16px;margin-left:6px}
.hd{position:absolute;top:628px;width:400px;font-family:"Anton";font-size:34px;line-height:1;border-bottom:5px solid}
.r{position:absolute;height:56px;border-radius:4px;display:flex;align-items:center;padding:0 14px;gap:12px;white-space:nowrap;overflow:hidden}
.n{font-family:"Anton";font-weight:400;font-size:26px;width:30px;opacity:.6}
.s{font-size:20px;font-weight:800}
.a{font-size:15px;font-weight:600}
.mid{position:absolute;left:452px;top:1340px;width:296px;text-align:center;font-size:15px;font-weight:700;color:#6b6760}
.leg{position:absolute;left:48px;top:1338px;width:1104px;font-size:18px;font-weight:600;color:#3a3833;line-height:1.5}
.foot{position:absolute;left:48px;bottom:24px;font-size:14px;color:#8b867c;width:930px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
body=('<div class="eyebrow">2026 YEAR-END · SAME YEAR, TWO SCOREBOARDS</div><div class="pill">2026</div>'
 +'<h1><span class="g">Spotify</span> vs <span class="p">Apple Music</span><br>Only 4 Songs Agree</h1>'
 +'<div class="sub">Both crowned a different <b>artist</b>, <b>album</b> and <b>#1 song</b>. Out of each Top 10, just four tracks made both lists. Lines connect them.</div>'
 +'<table><tr><th></th><th style="color:#1aa34a">SPOTIFY WRAPPED</th><th style="color:#fa2d48">APPLE MUSIC REPLAY</th></tr>'
 +'<tr><td class="k">TOP ARTIST</td><td class="v">Bad Bunny<i>5th time · 19.58B streams</i></td><td class="v">Drake<i>2nd year running</i></td></tr>'
 +'<tr><td class="k">TOP ALBUM</td><td class="v">DeBÍ TiRAR MáS FOToS<i>Bad Bunny</i></td><td class="v">ICEMAN<i>Drake</i></td></tr>'
 +'<tr><td class="k">#1 SONG</td><td class="v">End of Beginning<i>Djo</i></td><td class="v">Choosin&#39; Texas<i>Ella Langley</i></td></tr></table>'
 +'<div class="hd" style="left:48px;color:#1aa34a;border-color:#1db954">SPOTIFY TOP 10 SONGS</div>'
 +'<div class="hd" style="left:752px;color:#fa2d48;border-color:#fa2d48">APPLE MUSIC TOP 10 SONGS</div>'
 +'<svg style="position:absolute;left:0;top:0" width="1200" height="1500">'+svg+'</svg>'+rows
 +'<div class="leg">K-pop angle: <b>BTS</b> placed #5 artist, #5 song (Swim) and #2 album (ARIRANG) on Spotify. <b>Golden</b> hit #4 on Apple but missed Spotify&#39;s Top 10.</div>'
 +'<div class="foot">Sources: Spotify Newsroom, 2026 Wrapped global charts (Dec 2, 2026); Apple Music Top Songs of 2026: Global (plays Jan 1–Nov 11) via Billboard and The Music (Nov 30–Dec 1, 2026).</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/spotapple.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/spotapple.html").as_uri()],check=True,capture_output=True)
print(out)
