from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
D=[(2014,"Ed Sheeran",0.86,"Happy","Pharrell Williams"),
(2015,"Drake",1.8,"Lean On","Major Lazer, MØ, DJ Snake"),
(2016,"Drake",4.7,"One Dance","Drake"),
(2017,"Ed Sheeran",6.3,"Shape of You","Ed Sheeran"),
(2018,"Drake",8.2,"God's Plan","Drake"),
(2019,"Post Malone",6.5,"Señorita","Shawn Mendes, Camila Cabello"),
(2020,"Bad Bunny",8.3,"Blinding Lights","The Weeknd"),
(2021,"Bad Bunny",9.1,"drivers license","Olivia Rodrigo"),
(2022,"Bad Bunny",18.5,"As It Was","Harry Styles"),
(2023,"Taylor Swift",26.1,"Flowers","Miley Cyrus"),
(2024,"Taylor Swift",26.6,"Espresso","Sabrina Carpenter"),
(2025,"Bad Bunny",19.8,"Die With A Smile","Lady Gaga, Bruno Mars"),
(2026,"Bad Bunny",19.5,"End of Beginning","Djo")]
C={"Bad Bunny":"#e8742c","Taylor Swift":"#7b5cd6","Drake":"#2f7fd8","Ed Sheeran":"#2f9e6b","Post Malone":"#c9a227"}
SH={"Bad Bunny":"Bad Bunny","Taylor Swift":"Taylor","Drake":"Drake","Ed Sheeran":"Sheeran","Post Malone":"Post"}
W,H=1200,1500
X0=48; CW=1104/13; BW=58; BASE=820; MAXH=350
bars=""
for i,(y,a,s,so,sa) in enumerate(D):
    cx=X0+CW*i+CW/2; h=s/26.6*MAXH; top=BASE-h
    lab=("%.2fB"%s if s<1 else "%.1fB"%s)+("+" if y==2026 else "")
    bars+=f'<div class="bar" style="left:{cx-BW/2:.1f}px;top:{top:.1f}px;height:{h:.1f}px;background:{C[a]}"></div>'
    bars+=f'<div class="val" style="left:{cx-50:.1f}px;top:{top-50:.1f}px">{lab}<span style="color:{C[a]}">{SH[a]}</span></div>'
    bars+=f'<div class="yr" style="left:{cx-40:.1f}px;top:{BASE+10}px">{y}</div>'
# crown tally
T=[("Bad Bunny",[2020,2021,2022,2025,2026]),("Drake",[2015,2016,2018]),("Taylor Swift",[2023,2024]),("Ed Sheeran",[2014,2017]),("Post Malone",[2019])]
tally=""
for k,(a,ys) in enumerate(T):
    y0=960+k*50
    dots="".join(f'<i style="background:{C[a]}"></i>' for _ in ys)
    tally+=f'<div class="tr" style="top:{y0}px"><b style="color:{C[a]}">{a}</b><span class="dots">{dots}</span><span class="n">{len(ys)}</span><span class="ys">{" · ".join(str(v) for v in ys)}</span></div>'
# songs
songs=""
for i,(y,a,s,so,sa) in enumerate(D):
    col=i//7; row=i%7
    x=48+col*560; y0=1268+row*0  # placeholder
songs_html=""
for i,(y,a,s,so,sa) in enumerate(D):
    match = a in sa or (a=="Drake" and sa=="Drake")
    cls="sg m" if match else "sg"
    songs_html+=f'<div class="{cls}"><span class="sy">{y}</span><b>{so}</b><span class="sa">{sa}</span>{"<em>✓ #1 artist too</em>" if match else ""}</div>'
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f5f2ec;font-family:"Inter Tight","Inter",sans-serif;color:#17171a;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:54px;font-weight:800;font-size:21px;letter-spacing:3px;color:#6b6760}
h1{position:absolute;left:46px;top:90px;font-family:"Anton";font-weight:400;font-size:76px;line-height:1.05;text-transform:uppercase}
h1 .o{color:#e8742c}h1 .p{color:#7b5cd6}
.sub{position:absolute;left:48px;top:268px;font-size:24px;font-weight:500;color:#3a3833;line-height:1.38;width:1100px}
.sub b{font-weight:800;color:#17171a}
.axis{position:absolute;left:48px;top:820px;width:1104px;border-top:3px solid #17171a}
.grid{position:absolute;left:48px;width:1104px;border-top:1px dashed #d4cdc0}
.gl{position:absolute;left:48px;font-size:14px;color:#9a948a;font-weight:600}
.bar{position:absolute;width:58px;border-radius:5px 5px 0 0}
.val{position:absolute;width:100px;text-align:center;font-weight:800;font-size:19px;line-height:1.1}
.val span{display:block;font-size:13px;font-weight:800;letter-spacing:.3px}
.yr{position:absolute;width:80px;text-align:center;font-size:17px;font-weight:700;color:#55524c}
.call{position:absolute;font-size:16px;font-weight:600;color:#3a3833;line-height:1.3;background:#f5f2ec}
.call b{font-weight:800}
.h2{position:absolute;left:48px;font-size:17px;letter-spacing:2.5px;font-weight:800;color:#6b6760}
.tr{position:absolute;left:48px;width:1104px;height:40px;display:flex;align-items:center;gap:16px;border-bottom:1px solid #e0dacf}
.tr b{width:170px;font-size:22px;font-weight:800}
.dots{display:flex;gap:7px;width:200px}
.dots i{display:block;width:26px;height:26px;border-radius:50%}
.n{font-family:"Anton";font-size:28px;width:30px}
.ys{font-size:18px;color:#55524c;font-weight:600}
.songs{position:absolute;left:48px;top:1266px;width:1104px;display:grid;grid-template-columns:repeat(3,1fr);column-gap:22px;row-gap:6px}
.sg{font-size:17px;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:2px 0}
.sg .sy{font-weight:800;color:#9a948a;margin-right:8px}
.sg b{font-weight:800}
.sg .sa{color:#6b6760;margin-left:6px;font-size:15px}
.sg em{font-style:normal;font-size:13px;font-weight:800;color:#1aa34a;margin-left:6px}
.foot{position:absolute;left:48px;bottom:22px;font-size:13px;color:#8b867c;width:900px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
grid=""
for v in (10,20):
    yy=BASE-v/26.6*MAXH
    grid+=f'<div class="grid" style="top:{yy:.1f}px"></div><div class="gl" style="top:{yy-20:.1f}px">{v}B streams</div>'
body=('<div class="eyebrow">SPOTIFY WRAPPED · GLOBAL #1 ARTIST, 2014–2026</div>'
 +'<h1><span class="o">Bad Bunny</span> has 5 crowns.<br><span class="p">Taylor</span> still owns the biggest year.</h1>'
 +'<div class="sub">13 years of Spotify&#39;s most-streamed artist, and only <b>5 names</b>. Bar height = that artist&#39;s global streams in the winning year. Bad Bunny&#39;s 2026 win: <b>19.5B+</b>, still ~<b>7B short</b> of Taylor&#39;s <b>26.6B</b> (2024).</div>'
 +grid+bars+'<div class="axis"></div>'
 +'<div class="call" style="left:96px;top:560px;width:330px"><b>0.86B → 26.6B</b><br>the winning total grew ~31x in a decade</div>'
 +'<div class="h2" style="top:915px">WHO WON IT, AND HOW OFTEN</div>'+tally
 +'<div class="h2" style="top:1228px">THE #1 SONG THAT YEAR · TOP ARTIST ALSO HAD THE TOP SONG ONLY 3 TIMES (LAST: 2018)</div>'
 +'<div class="songs">'+songs_html+'</div>'
 +'<div class="foot">Sources: Spotify Newsroom year-end Wrapped lists 2014–2026 (2026 list published Dec 2, 2026); Guinness World Records (Taylor Swift 26.6B, 2024); Time, Billboard, Wikipedia &quot;List of most-streamed artists on Spotify&quot;. 2026 = &quot;more than 19.5B&quot; per Spotify.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/wrapped93.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/wrapped93.html").as_uri()],check=True,capture_output=True)
print(out)
