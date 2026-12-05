from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, glob, re, os
W,H=1200,1500
PAD=48; TW=W-2*PAD
BG="#f3efe6"; INK="#141414"; MUTE="#8a857a"; RED="#e5251b"; GRY="#8a857a"; LT="#d8d1c1"
games=[("GENSHIN IMPACT","LAUNCHED 2020 · AS OF MAR 2025",[("JAPAN",22),("CHINA",37),("US",16)]),
       ("HONKAI: STAR RAIL","LAUNCHED 2023 · AS OF MAR 2025",[("JAPAN",29),("CHINA",36),("US",13)]),
       ("ZENLESS ZONE ZERO","LAUNCHED 2024 · AS OF JUL 2026",[("JAPAN",42),("CHINA",27),("US",10)])]
col={"JAPAN":(RED,"#fff"),"CHINA":(INK,"#fff"),"US":(GRY,"#fff"),"OTHER":(LT,INK)}
BH=92; G=3
rows=""
y0=470; step=146
for i,(n,s,segs) in enumerate(games):
    segs=segs+[("OTHER",100-sum(v for _,v in segs))]
    top=max(v for _,v in segs[:3])
    hi = i==2
    bars=""
    for k,v in segs:
        c,f=col[k]
        tag=" · #1" if v==top and k!="OTHER" else ""
        w=v/100*TW
        small = w<130
        bars+=f'<div class="seg" style="width:{w:.2f}px;background:{c};color:{f}"><span class="k">{k}{tag if not small else ""}</span><span class="v">{v}%</span></div>'
    rows+=f'''<div class="row" style="top:{y0+i*step}px"><div class="rt"><span class="gn{' hi' if hi else ''}">{n}</span><span class="gs">{s}</span></div><div class="bar">{bars}</div></div>'''
# slope chart
SY=y0+3*step+34   # panel B top
SH=400
def Y(v): return 110+(47-v)*10.5-20
x1,x2=360,820
t=(47-27)/((47-27)+(42-27)); cx=x1+t*(x2-x1); cy=Y(47-20*t)+20
svg=f'''<svg width="{TW}" height="390" viewBox="0 0 {TW} 390" xmlns="http://www.w3.org/2000/svg" font-family="Inter Tight, Inter, sans-serif">
<line x1="{x1}" y1="50" x2="{x1}" y2="365" stroke="#cfc8b8" stroke-width="2"/>
<line x1="{x2}" y1="50" x2="{x2}" y2="365" stroke="#cfc8b8" stroke-width="2"/>
<text x="{x1}" y="14" text-anchor="middle" font-weight="800" font-size="20" letter-spacing="2" fill="{INK}">FIRST 11 DAYS</text>
<text x="{x1}" y="36" text-anchor="middle" font-weight="600" font-size="18" fill="#6a665c">JUL 2024</text>
<text x="{x2}" y="14" text-anchor="middle" font-weight="800" font-size="20" letter-spacing="2" fill="{INK}">FIRST 2 YEARS</text>
<text x="{x2}" y="36" text-anchor="middle" font-weight="600" font-size="18" fill="#6a665c">JUL 2026</text>
<line x1="{x1}" y1="{Y(47)+20}" x2="{x2}" y2="{Y(27)+20}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<line x1="{x1}" y1="{Y(27)+20}" x2="{x2}" y2="{Y(42)+20}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>
<circle cx="{x1}" cy="{Y(47)+20}" r="13" fill="{INK}"/><circle cx="{x2}" cy="{Y(27)+20}" r="13" fill="{INK}"/>
<circle cx="{x1}" cy="{Y(27)+20}" r="13" fill="{RED}"/><circle cx="{x2}" cy="{Y(42)+20}" r="13" fill="{RED}"/>
<text x="{x1-30}" y="{Y(47)+20+16}" text-anchor="end" font-family="Anton" font-size="56" fill="{INK}">47%</text>
<text x="{x1-30}" y="{Y(47)+20-34}" text-anchor="end" font-weight="800" font-size="19" letter-spacing="1.5" fill="{INK}">CHINA</text>
<text x="{x1-30}" y="{Y(27)+20+16}" text-anchor="end" font-family="Anton" font-size="56" fill="{RED}">27%</text>
<text x="{x1-30}" y="{Y(27)+20-34}" text-anchor="end" font-weight="800" font-size="19" letter-spacing="1.5" fill="{RED}">JAPAN</text>
<text x="{x2+30}" y="{Y(42)+20+16}" text-anchor="start" font-family="Anton" font-size="56" fill="{RED}">42%</text>
<text x="{x2+30}" y="{Y(42)+20-34}" text-anchor="start" font-weight="800" font-size="19" letter-spacing="1.5" fill="{RED}">JAPAN</text>
<text x="{x2+30}" y="{Y(27)+20+16}" text-anchor="start" font-family="Anton" font-size="56" fill="{INK}">27%</text>
<text x="{x2+30}" y="{Y(27)+20-34}" text-anchor="start" font-weight="800" font-size="19" letter-spacing="1.5" fill="{INK}">CHINA</text>
<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="{BG}" stroke="{INK}" stroke-width="4"/><line x1="{cx:.1f}" y1="{cy+10:.1f}" x2="{cx:.1f}" y2="{cy+92:.1f}" stroke="{INK}" stroke-width="2"/></svg>'''
# crossing label position
t=(47-27)/((47-27)+(42-27)); cx=x1+t*(x2-x1); cy=Y(47-20*t)+20
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter Tight","Inter",sans-serif;color:{INK};overflow:hidden}}
.pill{{position:absolute;right:{PAD}px;top:{PAD+4}px;background:{INK};color:#fff;font-family:"Anton";font-size:34px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}}
.eyebrow{{position:absolute;left:{PAD}px;top:{PAD+6}px;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}}}
h1{{position:absolute;left:{PAD-3}px;top:100px;font-family:"Anton";font-weight:400;font-size:100px;line-height:1.08;letter-spacing:.5px;text-transform:uppercase}}
h1 em{{font-style:normal;color:{RED}}}
.sub{{position:absolute;left:{PAD}px;top:330px;font-size:28px;font-weight:500;color:#3a3833;line-height:1.3;width:1100px}}
.sub b{{font-weight:800;color:{INK}}}
.hdr{{position:absolute;left:{PAD}px;width:{TW}px;font-weight:800;font-size:21px;letter-spacing:2.5px;border-bottom:5px solid {INK};padding-bottom:6px;white-space:nowrap}}
.row{{position:absolute;left:{PAD}px;width:{TW}px}}
.rt{{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:10px}}
.gn{{font-weight:800;font-size:26px;letter-spacing:1.5px}} .gn.hi{{color:{RED}}}
.gs{{font-weight:700;font-size:17px;letter-spacing:1.5px;color:#6a665c}}
.bar{{display:flex;height:{BH}px}}
.seg{{height:{BH}px;border-right:{G}px solid {BG};padding:11px 0 0 14px;overflow:hidden;white-space:nowrap}}
.seg .k{{display:block;font-weight:800;font-size:17px;letter-spacing:1.2px;line-height:1.1}}
.seg .v{{display:block;font-family:"Anton";font-size:44px;line-height:1.1;margin-top:3px}}
.chart{{position:absolute;left:{PAD}px;top:{SY+36}px}}
.cross{{position:absolute;left:{PAD+cx:.0f}px;top:{SY+36+cy+92:.0f}px;transform:translateX(-50%);background:{RED};color:#fff;font-weight:800;font-size:17px;letter-spacing:1.5px;padding:6px 12px;white-space:nowrap}}
.src{{position:absolute;left:{PAD}px;bottom:30px;font-size:16px;line-height:1.45;color:#6a665c;width:880px;font-weight:500}}
.wm{{position:absolute;right:{PAD}px;bottom:30px;font-size:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="eyebrow">WHO PAYS FOR HOYOVERSE?</div>
<div class="pill">MOBILE · LIFETIME</div>
<h1>HoYoverse's first game<br>where <em>Japan beats China</em></h1>
<div class="sub">Share of lifetime mobile spending, by market. <b>Zenless Zone Zero 3.4</b> went live Dec 2.</div>
<div class="hdr" style="top:{y0-52-8}px">1 · SHARE OF SPENDING, BY GAME</div>
{rows}
<div class="hdr" style="top:{SY-14}px">2 · ZENLESS ZONE ZERO: THE FLIP</div>
<div class="chart">{svg}</div>
<div class="cross">JAPAN OVERTAKES CHINA</div>
<div class="src">Source: AppMagic via PocketGamer.biz (Jul 16, 2024; Mar 25, 2025; Jul 13, 2026). Gross App Store + Google Play spend only; excludes PC, console, web shop and China third-party Android. Shares are cumulative; Other = remainder.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "src/hoyo_japan.html"),"w").write(html)
out=str(ROOT / "src/hoyo_draft.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/hoyo_japan.html").as_uri()],check=True,capture_output=True)
print(cx,cy)
