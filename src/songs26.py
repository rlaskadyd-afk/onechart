from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import subprocess, os
C=[("APPLE MUSIC","Global streams",[("Choosin' Texas","Ella Langley"),("Man I Need","Olivia Dean"),("Janice STFU","Drake"),("Golden","HUNTR/X"),("The Fate of Ophelia","Taylor Swift")]),
("APPLE MUSIC","Australia",[("Man I Need","Olivia Dean"),("Choosin' Texas","Ella Langley"),("Ordinary","Alex Warren"),("The Fate of Ophelia","Taylor Swift"),("Rein Me In","Olivia Dean, Sam Fender")]),
("APPLE MUSIC","South Korea",[("RedRed","CORTIS"),("Rude!","Hearts2Hearts"),("404 (New Era)","KiiiKiii"),("Landing in Love","Hanroro"),("0+0","Hanroro")]),
("SHAZAM","Radio airplay",[("I Just Might","Bruno Mars"),("The Fate of Ophelia","Taylor Swift"),("Man I Need","Olivia Dean"),("Opalite","Taylor Swift"),("WHERE IS MY HUSBAND!","RAYE")]),
("SHAZAM","Most Shazamed",[("Jamaican (Bam Bam)","HUGEL & SOLTO"),("Movin' to the Sun","HUGEL, Imael Angel, Ultra Naté"),("Papaoutai (Afro Soul)","mikeeysmind, Chill77, Unjaps"),("Bad Times","Imael Angel"),("Raindance","Dave & Tems")]),
("APPLE MUSIC","Most-read lyrics",[("Choosin' Texas","Ella Langley"),("DtMF","Bad Bunny"),("Beauty and a Beat","Justin Bieber ft. Nicki Minaj"),("Billie Jean","Michael Jackson"),("Golden","HUNTR/X")]),
("APPLE MUSIC","Sing (karaoke)",[("Golden","HUNTR/X"),("Billie Jean","Michael Jackson"),("Choosin' Texas","Ella Langley"),("hate that i made you love me","Ariana Grande"),("Creep","Radiohead")])]
COL={"Choosin' Texas":"#e8742c","Man I Need":"#2f9e6b","Golden":"#e8457c","The Fate of Ophelia":"#7b5cd6","Billie Jean":"#2f7fd8"}
X0=48; CW=1104/7; TOP=560; RH=146
cells=""
for j,(plat,name,songs) in enumerate(C):
    x=X0+j*CW
    cells+='<div class="ch" style="left:%dpx;width:%dpx"><span>%s</span><b>%s</b></div>'%(x,CW-8,plat,name)
    for i,(s,a) in enumerate(songs):
        y=TOP+i*RH
        c=COL.get(s)
        st='background:%s;color:#fff'%c if c else 'background:#fff;color:#1b1b1b'
        sub='rgba(255,255,255,.85)' if c else '#77726a'
        cells+='<div class="cell" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;%s"><div class="rk">%d</div><div class="sn">%s</div><div class="ar" style="color:%s">%s</div></div>'%(x,y,CW-8,RH-8,st,i+1,s,sub,a)
for i in range(5):
    pass
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f4f1ea;font-family:"Inter Tight","Inter",sans-serif;color:#1b1b1b;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:23px;letter-spacing:3px;color:#e8742c}
.pill{position:absolute;right:48px;top:52px;background:#1b1b1b;color:#fff;font-family:"Anton";font-size:30px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}
h1{position:absolute;left:45px;top:98px;font-family:"Anton";font-weight:400;font-size:92px;line-height:1.04;text-transform:uppercase;white-space:nowrap}
h1 em{font-style:normal;color:#e8742c}
.sub{position:absolute;left:48px;top:306px;font-size:25px;font-weight:500;color:#3a3833;line-height:1.34;width:1100px}
.sub b{font-weight:800;color:#1b1b1b}
.kp{position:absolute;top:400px;height:74px;background:#1b1b1b;color:#fff;padding:10px 16px}
.kp span{display:block;font-size:14px;font-weight:800;letter-spacing:2px;opacity:.7}
.kp b{font-family:"Anton";font-size:30px;font-weight:400;line-height:1.2}
.kp i{font-style:normal;font-size:16px;font-weight:600;opacity:.8;margin-left:8px}
.ch{position:absolute;top:494px;height:58px;border-top:4px solid #1b1b1b;padding-top:6px}
.ch span{display:block;font-size:12px;font-weight:800;letter-spacing:1.5px;color:#8b867c}
.ch b{font-size:18px;font-weight:800;line-height:1.1}
.cell{position:absolute;padding:10px 11px;border-radius:4px;overflow:hidden}
.rk{font-family:"Anton";font-size:28px;line-height:1;opacity:.55}
.sn{font-size:19px;font-weight:800;line-height:1.15;margin-top:8px}
.ar{font-size:14px;font-weight:600;line-height:1.25;margin-top:5px}
.leg{position:absolute;left:48px;top:1300px;width:1104px;font-size:17px;font-weight:600;color:#3a3833;line-height:1.6}
.leg i{display:inline-block;width:14px;height:14px;border-radius:3px;margin:0 6px 0 14px;vertical-align:-1px}
.foot{position:absolute;left:48px;bottom:24px;font-size:14px;color:#8b867c;width:930px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
leg='Same song in 2+ charts:'+''.join('<i style="background:%s"></i>%s'%(v,k) for k,v in COL.items())
body=('<div class="eyebrow">APPLE MUSIC · SHAZAM YEAR-END CHARTS</div><div class="pill">2026</div>'
 +'<h1>2026&#39;s Biggest Song?<br><em>Depends What You Count</em></h1>'
 +'<div class="sub"><b>Choosin&#39; Texas</b> won streams and lyrics. <b>Golden</b> won karaoke. Radio picked <b>Bruno Mars</b>, Shazam picked a house track, and Korea had its own list entirely.</div>'
 +'<div class="kp" style="left:48px;width:356px"><span>TOP ARTIST</span><b>DRAKE</b><i>55 songs on Daily Top 100</i></div>'
 +'<div class="kp" style="left:420px;width:356px"><span>TOP ALBUM</span><b>ICEMAN</b><i>Drake</i></div>'
 +'<div class="kp" style="left:792px;width:360px"><span>DAYS AT NO.1 (GLOBAL DAILY)</span><b>50+</b><i>Choosin&#39; Texas</i></div>'
 +cells
 +'<div class="leg">'+leg+'</div>'
 +'<div class="foot">Sources: Apple Music year-end charts 2026 (plays Jan 1–Nov 11) as reported by Billboard (Nov 30, 2026), The Music (Dec 1, 2026) and Yonhap (Dec 1, 2026, Korea chart). Top 5 of each chart shown.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/songs26.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/songs26.html").as_uri()],check=True,capture_output=True)
print(out)
