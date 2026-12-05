from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
W,H=1200,1500
BG="#f6f4ef"; INK="#111418"; SUB="#4b5563"; MUT="#9ca3af"; GRID="#e4e0d6"; RED="#d6202f"; DK="#1f2a44"
def bar(title,total_note,segs):
    s=''.join(f'<div class="seg" style="width:{p}%;background:{c};color:{tc}">{(lab+"&nbsp;<b>"+str(p)+"%</b>") if p>=15 else ("<b>"+str(p)+"%</b>" if p>=8 else ("<b>"+str(p)+"</b>" if p>=3 else ""))}</div>' for lab,p,c,tc in segs)
    leg=''.join(f'<span><i style="background:{c}"></i>{lab} {p}%</span>' for lab,p,c,tc in segs if p<15)
    return f'<div class="blk"><div class="bt">{title}<em>{total_note}</em></div><div class="bar">{s}</div><div class="leg">{leg}</div></div>'
g=[("North America ",79,RED,"#fff"),("Asia Pacific ",10,"#3d4a63","#fff"),("China",5,"#7b8496","#fff"),("Japan",3,"#a9b0bd","#fff"),("EMEA",3,"#cfd3da","#333")]
pl=[("HPC / AI ",68,DK,"#fff"),("Smartphone ",21,"#5b6b8c","#fff"),("IoT",4,"#97a3ba","#fff"),("Auto",4,"#b9c2d3","#333"),("Other",2,"#d6dbe4","#333"),("Consumer",1,"#e6e9ef","#333")]
nd=[("2nm ",8,"#9a1420","#fff"),("3nm ",33,RED,"#fff"),("5nm ",28,"#f08a3c","#fff"),("7nm ",10,"#f3b77a","#3a2a1a"),("16/20",6,"#d9d4c8","#333"),("28",6,"#c9c3b5","#333"),("40nm+",9,"#b5ae9e","#fff")]
bars=bar("WHO PAYS",' · customer HQ region, share of net revenue',g)+bar("FOR WHAT",' · share of net revenue by platform',pl)+bar("WHICH NODE",' · share of wafer revenue',nd)
# arizona capability strip under node bar
cap=('<div class="cap">'
 '<div class="c" style="width:41%;border-color:#9a1420"><b style="color:#9a1420">41% · not made in Arizona yet</b><br>3nm: Fab 2, 2H 2027<br>2nm / A16: Fab 3, by 2030</div>'
 '<div class="c" style="width:28%;border-color:#f08a3c"><b style="color:#c25e12">28% · Arizona makes</b><br>N4 in Fab 1 since Q4 2024</div>'
 '<div class="c" style="width:31%;border-color:#c9c3b5"><b style="color:#6b6455">31% · older nodes</b><br>7nm and up</div></div>')
tl=[("2020","Arizona plan announced: <b>$12B</b>",0),("Q4 2024","Fab 1 starts high-volume <b>N4</b>",1),("Apr 2025","Fab 3 breaks ground (N2/A16)",0),("Early 2026","Fab 4 + first packaging fab begin",0),("Jul 2026","More 2nm-and-below fabs announced",0),("Dec 4, 2026","Phase 5 groundbreaking, South Campus",2),("2H 2027","Fab 2 volume <b>N3</b> (target)",3),("By 2030","Fab 3 volume <b>N2 / A16</b> (target)",3)]
cols={0:"#9aa1ad",1:"#f08a3c",2:RED,3:"#ffffff"}
items=''.join(f'<div class="ti"><span class="dot" style="background:{cols[k]};{"border:2.5px dashed #9a1420;" if k==3 else ""}"></span><span class="td" style="{"color:"+RED+";font-weight:900" if k==2 else ""}">{d}</span><span class="tx">{t}</span></div>' for d,t,k in tl)
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;background:{BG};font-family:Inter,'Noto Sans',sans-serif;color:{INK};position:relative;overflow:hidden}}
.k{{position:absolute;left:70px;top:56px;font-size:19px;font-weight:800;letter-spacing:.14em;color:{RED}}}
.h{{position:absolute;left:68px;top:90px;width:1080px;font-size:41px;line-height:1.14;font-weight:900;letter-spacing:-.02em}}
.s{{position:absolute;left:70px;top:204px;width:1060px;font-size:21px;line-height:1.4;color:{SUB}}}
.wrap{{position:absolute;left:70px;top:296px;width:1060px}}
.blk{{margin-bottom:40px}}.bt{{font-size:17px;font-weight:900;letter-spacing:.12em;margin-bottom:10px}}.bt em{{font-style:normal;font-weight:500;letter-spacing:0;color:{MUT};font-size:17px}}
.bar{{display:flex;height:70px;border-radius:10px;overflow:hidden;gap:2px}}
.seg{{display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:600;white-space:nowrap;overflow:hidden}}.seg b{{font-weight:900;font-size:21px}}
.leg{{margin-top:9px;font-size:16px;color:{SUB};display:flex;gap:18px;justify-content:flex-end}}.leg i{{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.cap{{display:flex;gap:2px;margin-top:-4px}}.c{{border-top:4px solid;padding:9px 10px 0 2px;font-size:16px;line-height:1.4;color:{SUB}}}.c b{{font-size:17px}}
.az{{position:absolute;left:70px;top:1000px;width:1060px;background:#fff;border:1px solid {GRID};border-radius:18px;padding:28px 32px 24px}}
.az .t{{font-size:19px;font-weight:900;letter-spacing:.12em;margin-bottom:4px}}.az .t em{{font-style:normal;color:{RED}}}
.az .st{{font-size:17px;color:{SUB};margin-bottom:12px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,auto);grid-auto-flow:column;column-gap:34px}}
.ti{{display:flex;align-items:center;height:46px;border-bottom:1px solid #eeeae2;font-size:17.5px}}
.dot{{width:14px;height:14px;border-radius:50%;margin-right:12px;flex:none}}.td{{width:118px;font-weight:700;color:{SUB};flex:none}}.tx{{color:#22262d}}
.foot{{position:absolute;left:70px;bottom:34px;width:1000px;font-size:12.5px;line-height:1.45;color:{MUT}}}
.wm{{position:absolute;right:26px;bottom:14px;font-size:12.6px;color:#b3b0a8;font-weight:600}}"""
body=('<div class="k">TSMC · Q3 2026 · WHERE THE MONEY COMES FROM</div>'
 +'<div class="h">79% of TSMC’s revenue comes from North America.<br>41% comes from chips Arizona can’t make yet.</div>'
 +'<div class="s">Q3 2026 net revenue: <b style="color:#111">$46.72B</b> (+41% YoY). HPC/AI was 57% of sales a year ago. Now it’s 68%.</div>'
 +'<div class="wrap">'+bars+cap+'</div>'
 +'<div class="az"><div class="t">TSMC ARIZONA · <em>$12B → $265B</em></div><div class="st">Current plan: 6 wafer fabs, 2 advanced packaging fabs and an R&amp;D center in north Phoenix.</div><div class="grid">'+items+'</div></div>'
 +'<div class="foot">Revenue by geography is based on customer headquarters, not where chips are used. TSMC reports N4 within its 5nm family. Rounded shares as published. Sources: TSMC 3Q26 Management Report &amp; Earnings Release (Oct 15, 2026); TSMC Arizona project page (accessed Dec 5, 2026); AP and West Valley Post on the Dec 4, 2026 groundbreaking; Nikkei Asia.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/tsmc110.html"),"w").write(html)
out=str(ROOT / "infographic-110.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000","--screenshot="+out,(ROOT / "src/tsmc110.html").as_uri()],check=True,capture_output=True)
print(out)
