from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
W,H=1200,1500
PAD=48
TW=W-2*PAD  # 1104
TH=690
TY=480
BG="#f3efe6"; INK="#141414"; MUTE="#8a857a"
G=3
def tile(x,y,w,h,fill,fg,name,pct,size="m",sub=""):
    cls={"nf":"l nf","rk":"m rk","xl":"xl","l":"l","m":"m","s":"s","row":"row"}[size]
    if size=="row":
        inner=f'<span class="n">{name}</span><span class="p">{pct}</span>'
    else:
        inner=f'<div class="n">{name}</div><div class="p">{pct}</div>'+(f'<div class="sb">{sub}</div>' if sub else "")
    return f'<div class="t {cls}" style="left:{x:.2f}px;top:{y:.2f}px;width:{w:.2f}px;height:{h:.2f}px;background:{fill};color:{fg}">{inner}</div>'
T=[]
sw=0.496*TW; rw=TW-sw
# streaming
r1=23.5/49.6*TH; r2=11.9/49.6*TH; r3=TH-r1-r2
yt=15.8/23.5*sw
T.append(tile(0,0,yt,r1,"#e5251b","#fff","YouTube","15.8%","xl","of all U.S. TV time"))
T.append(tile(yt,0,sw-yt,r1,"#141414","#fff","Netflix","7.7%","nf","less than half of YouTube"))
ws=[4.8,4.2,2.9]; x=0
cols=["#3b3833","#4d4a44","#625f58"]
nm=["Disney","Prime Video","Roku"]
for i,v in enumerate(ws):
    w=v/11.9*sw
    T.append(tile(x,r1,w,r2,cols[i],"#fff",nm[i],f"{v}%","rk" if v<3 else "m")); x+=w
ow=7.1/14.3*sw
T.append(tile(0,r1+r2,ow,r3,"#b9b3a6","#141414","Other streaming","7.1%","m"))
small=[("Paramount",2.3,"#716e66"),("Tubi",1.9,"#7f7c74"),("Peacock",1.6,"#8d8a82"),("WBD (HBO Max)",1.4,"#9b978e")]
cw=sw-ow; y=r1+r2
for n,v,c in small:
    h=v/7.2*r3
    T.append(tile(ow,y,cw,h,c,"#fff" if v>1.7 else "#141414",n,f"{v}%","row")); y+=h
# right column
rx=sw
hs=[18.9,17.5,14.0]; y=0
rc=[("Cable TV","18.9%","#d8d1c1"),("Broadcast TV","17.5%","#e1dbcd"),("Other uses","14.0%","#cfc8b8")]
tot=sum(hs)
for (n,p,c),v in zip(rc,hs):
    h=v/tot*TH
    T.append(tile(rx,y,rw,h,c,"#141414",n,p,"l")); y+=h
tm="\n".join(T)
s=1  # px per percent in comparison strip
K=40
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter Tight","Inter",sans-serif;color:{INK};overflow:hidden}}
.abs{{position:absolute}}
.pill{{position:absolute;right:{PAD}px;top:{PAD+4}px;background:{INK};color:#fff;font-family:"Anton";font-size:34px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}}
.eyebrow{{position:absolute;left:{PAD}px;top:{PAD+6}px;font-weight:700;font-size:24px;letter-spacing:3px;color:#e5251b}}
h1{{position:absolute;left:{PAD-3}px;top:92px;font-family:"Anton";font-weight:400;font-size:132px;line-height:1.0;letter-spacing:.5px;text-transform:uppercase}}
h1 em{{font-style:normal;color:#e5251b}}
.sub{{position:absolute;left:{PAD}px;top:366px;font-size:29px;font-weight:500;color:#3a3833;line-height:1.3;width:1100px}}
.sub b{{font-weight:800;color:{INK}}}
.hdr{{position:absolute;top:{TY-40}px;font-weight:800;font-size:21px;letter-spacing:2.5px;border-bottom:5px solid {INK};padding-bottom:6px;white-space:nowrap}}
#tm{{position:absolute;left:{PAD}px;top:{TY}px;width:{TW}px;height:{TH}px}}
.t{{position:absolute;border:{G}px solid {BG};padding:14px 14px;overflow:hidden}}
.t .n{{font-weight:800;text-transform:uppercase;letter-spacing:1px;line-height:1.1}}
.t .p{{font-family:"Anton";line-height:1.0}}
.t .sb{{font-weight:600;opacity:.85}}
.xl .n{{font-size:34px}} .xl .p{{font-size:122px;margin-top:6px}} .xl .sb{{font-size:25px;margin-top:8px}}
.l .n{{font-size:28px}} .l .p{{font-size:88px;margin-top:6px}} .nf .p{{font-size:60px}} .nf .sb{{font-size:21px;margin-top:10px;line-height:1.25}} .m.rk .p{{font-size:34px}} .m.rk .n{{font-size:18px}}
.m .n{{font-size:20px}} .m .p{{font-size:54px;margin-top:5px}}
.row{{display:flex;align-items:center;justify-content:space-between;padding:0 16px}}
.row .n{{font-size:18px;letter-spacing:.8px}} .row .p{{font-size:30px;line-height:1}}
.cmp{{position:absolute;left:{PAD}px;top:{TY+TH+34}px;width:{TW}px}}
.cl{{font-weight:800;font-size:21px;letter-spacing:2px;margin-bottom:10px;color:#3a3833}}
.bar{{display:flex;height:64px;margin-bottom:12px;position:relative}}
.bar div{{height:64px;display:flex;align-items:center;padding-left:16px;font-weight:800;font-size:23px;letter-spacing:1px;color:#fff;white-space:nowrap;border-right:{G}px solid {BG}}}
.bar .tot{{position:absolute;top:0;height:64px;display:flex;align-items:center;font-family:"Anton";font-size:46px;color:{INK};padding-left:18px;border:none}}
.src{{position:absolute;left:{PAD}px;bottom:30px;font-size:17px;line-height:1.45;color:#6a665c;width:820px;font-weight:500}}
.wm{{position:absolute;right:{PAD}px;bottom:30px;font-size:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="eyebrow">WHO OWNS U.S. TV TIME?</div>
<div class="pill">AUG 2026</div>
<h1>YouTube beats<br><em>Netflix + Disney</em></h1>
<div class="sub">Share of all U.S. TV time. Every box is sized to its slice of <b>100%</b>.</div>
<div class="hdr" style="left:{PAD}px;width:{sw-6:.0f}px">STREAMING &nbsp;49.6%</div>
<div class="hdr" style="left:{PAD+sw+0:.0f}px;width:{rw:.0f}px;border-bottom-color:#a39d8e;color:#5c584f">NOT STREAMING &nbsp;50.4%</div>
<div id="tm">{tm}</div>
<div class="cmp">
 <div class="cl">THE MATH &nbsp;·&nbsp; NETFLIX + DISNEY, COMBINED</div>
 <div class="bar"><div style="width:{15.8*K}px;background:#e5251b">YOUTUBE</div><div class="tot" style="left:{15.8*K}px">15.8%</div></div>
 <div class="bar"><div style="width:{7.7*K}px;background:#141414">NETFLIX 7.7</div><div style="width:{4.8*K}px;background:#3b3833">DISNEY 4.8</div><div class="tot" style="left:{12.5*K}px">12.5%</div></div>
</div>
<div class="src">Source: Nielsen, The Gauge (August 2026: Jul 27 – Aug 30), total day, persons 2+. Disney = Disney+, Hulu &amp; ESPN+. Other streaming 7.1%. Shares rounded.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "src/tvtime.html"),"w").write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={ROOT}/infographic-64.png",(ROOT / "src/tvtime.html").as_uri()],check=True,capture_output=True)
