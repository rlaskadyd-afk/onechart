from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
PS4=[4.5,3.1, 2.8,3.4,6.4,2.3, 2.9,4.0,8.4,2.4, 3.5,3.9,9.7,2.9, 3.3,4.2,9.0,2.5, 3.2,3.9,8.1,2.6, 3.2,2.8,6.0,1.4, 1.9,1.5,1.4,1.0, 0.5,0.2,0.2,0.1]
PS5=[4.5,3.3, 2.3,3.3,3.9,2.0, 2.4,3.3,7.1,6.3, 3.3,4.9,8.2,4.5, 2.4,3.8,9.5,2.8, 2.5,4.0,7.9,1.5, 1.6,2.6]
def cum(a):
    s=0;o=[0]
    for v in a: s+=v;o.append(round(s,1))
    return o
c4=cum(PS4); c5=cum(PS5)
print(c4[6],c5[6],c4[14],c5[14],c4[24],c5[24],c4[-1])
g6=round(c5[6]-c4[6],1); g14=round(c5[14]-c4[14],1); g24=round(c5[24]-c4[24],1); P24=c4[24]
W,H=1200,1500
X0,X1,Y0,Y1=110,1130,1010,350   # plot box (Y0 bottom)
QMAX=36; VMAX=125
def px(q): return X0+(X1-X0)*q/QMAX
def py(v): return Y0-(Y0-Y1)*v/VMAX
C4="#9aa7bd"; C5="#2f8cff"; BG="#0b1220"; INK="#f3f6fb"; SUB="#a9b4c6"; MUT="#6b7280"; GRID="#1f2a3d"
svg=[]
for v in range(0,126,25):
    svg.append(f'<line x1="{X0}" y1="{py(v):.1f}" x2="{X1}" y2="{py(v):.1f}" stroke="{GRID}" stroke-width="{2 if v==0 else 1.2}"/>')
    svg.append(f'<text x="{X0-14}" y="{py(v)+6:.1f}" text-anchor="end" class="ax">{v}M</text>')
for yr in range(1,10):
    q=(yr-1)*4
    svg.append(f'<line x1="{px(q):.1f}" y1="{Y0}" x2="{px(q):.1f}" y2="{Y0+8}" stroke="#3a4760" stroke-width="2"/>')
    svg.append(f'<text x="{px(q+2):.1f}" y="{Y0+34}" text-anchor="middle" class="ax">Yr {yr}</text>')
def path(c): return "M"+" L".join(f"{px(i):.1f},{py(v):.1f}" for i,v in enumerate(c))
svg.append(f'<path d="{path(c4)}" stroke="{C4}" stroke-width="5" fill="none" stroke-linejoin="round"/>')
svg.append(f'<path d="{path(c5)} L{px(24):.1f},{py(c5[24]):.1f}" stroke="{C5}" stroke-width="7" fill="none" stroke-linejoin="round"/>')
# gap bracket at q24
x=px(24)
svg.append(f'<line x1="{x:.1f}" y1="{py(P24):.1f}" x2="{x:.1f}" y2="{py(97.9):.1f}" stroke="#ffb020" stroke-width="4"/>')
for v,c in [(P24,C4),(97.9,C5)]:
    svg.append(f'<circle cx="{x:.1f}" cy="{py(v):.1f}" r="9" fill="{c}" stroke="{BG}" stroke-width="3"/>')
svg.append(f'<circle cx="{px(34):.1f}" cy="{py(c4[-1]):.1f}" r="8" fill="{C4}" stroke="{BG}" stroke-width="3"/>')
# chip shortage marker q6, near-catch-up q14
for q,col in [(6,"#ffb020"),(14,"#ffb020")]:
    svg.append(f'<line x1="{px(q):.1f}" y1="{py(c4[q])-6:.1f}" x2="{px(q):.1f}" y2="{py(c5[q])+6:.1f}" stroke="{col}" stroke-width="3"/>')
svg="".join(svg)
def lab(x,y,html,cls="",w=300,al="left"):
    return f'<div class="lab {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;text-align:{al}">{html}</div>'
labs=(lab(px(6)+16,py(c5[6])+4,f'<b class="o">−{-g6}M</b> after 1.5 years<br>2021 chip shortage caps PS5 supply',w=330)
 +lab(px(14)+16,py(c5[14])+6,f'<b class="o">−{-g14}M</b> by Mar 2024<br>PS5 nearly catches up',w=260)
 +lab(px(24)-332,py(100)-110,'<span class="g">PS4 at the same age</span><br><b class="big g">'+f'{P24}M</b>',w=300,al="right")
 +lab(px(24)+22,py(100)-8,f'<b class="o">−{-g24}M</b><br><span class="s">gap now</span>',w=140)
 +lab(px(24)+22,py(97.9)+48,'<span class="b">PS5 · Sep 30, 2026</span><br><b class="big b">97.9M</b><br><span class="s">passed 100M on Nov 10, 2026</span>',w=300)
 +lab(px(34)-300,py(c4[-1])+16,'<span class="g">PS4 lifetime</span> <b class="g">~117M</b><br><span class="s">flatlined once PS5 arrived</span>',w=300,al="right"))
fam=[("PS2","2000",160,"160M+",C4),("PS4","2013",117,"117M+",C4),("PS1","1994",102.4,"102.4M+",C4),("PS5","2020",100,"100M+ · still selling",C5),("PS3","2006",87.4,"87.4M+",C4),("PSP","2004",76.4,"76.4M+",C4)]
bars=""
BX=250; BWm=560; by=1150
for i,(n,yr,v,t,c) in enumerate(fam):
    y=by+i*44
    bars+=f'<div class="fn" style="top:{y}px">{n}<i>{yr}</i></div><div class="bar" style="top:{y+6}px;left:{BX}px;width:{BWm*v/160:.0f}px;background:{c}"></div><div class="fv" style="top:{y}px;left:{BX+BWm*v/160+14:.0f}px;color:{"#cfe3ff" if c==C5 else INK}">{t}</div>'
css=f'''*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter Tight","Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
.eyebrow{{position:absolute;left:56px;top:54px;font-weight:800;font-size:22px;letter-spacing:3px;color:{C5}}}
h1{{position:absolute;left:54px;top:92px;font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-1.5px}}
h1 span{{color:{C5}}}
.sub{{position:absolute;left:56px;top:262px;font-size:23px;font-weight:500;color:{SUB};width:1090px;line-height:1.35}}
.leg{{position:absolute;left:140px;top:380px;font-size:20px;font-weight:700;text-align:left;line-height:1.6}}
.leg i{{display:inline-block;width:34px;height:6px;border-radius:3px;vertical-align:middle;margin-right:10px}}
svg{{position:absolute;left:0;top:0}}
.ax{{font:600 17px "Inter Tight";fill:#7d8aa0}}
.lab{{position:absolute;font-size:17px;font-weight:500;color:{SUB};line-height:1.3}}
.lab b{{font-weight:800}} .o{{color:#ffb020;font-size:22px}} .g{{color:#c7d0de}} .b{{color:#7db8ff}}
.lab .big{{font-size:40px;line-height:1.1;font-weight:900}} .s{{font-size:15px;color:#8995aa}}
.sec{{position:absolute;left:56px;top:1094px;font-weight:800;font-size:20px;letter-spacing:2.5px;color:{SUB}}}
.sec b{{color:{INK}}}
.fn{{position:absolute;left:56px;width:180px;font-size:24px;font-weight:900;line-height:32px}}
.fn i{{font-style:normal;font-size:15px;font-weight:600;color:#7d8aa0;margin-left:10px}}
.bar{{position:absolute;height:22px;border-radius:4px}}
.fv{{position:absolute;font-size:20px;font-weight:800;line-height:32px}}
.side{{position:absolute;left:930px;top:1150px;width:220px;font-size:16px;color:#8995aa;line-height:1.4;border-left:2px solid {GRID};padding-left:16px}}
.side b{{display:block;font-size:44px;color:{INK};font-weight:900;line-height:1.05}}
.foot{{position:absolute;left:56px;bottom:26px;font-size:13.5px;color:#6b7686;width:900px;line-height:1.4}}
.wm{{position:absolute;right:48px;bottom:30px;font-size:18px;color:{MUT};font-weight:600}}'''
body=('<div class="eyebrow">PLAYSTATION TURNS 32 TODAY · DEC 3, 1994 → 2026</div>'
 +'<h1><span>PS5</span> is shadowing PS4<br>almost unit for unit</h1>'
 +'<div class="sub">Consoles shipped worldwide, lined up by quarters since launch. Six years in: about 5% apart.</div>'
 +f'<svg width="{W}" height="{H}">{svg}</svg>'
 +f'<div class="leg"><i style="background:{C5}"></i>PS5 (Nov 2020)<br><i style="background:{C4}"></i>PS4 (Nov 2013)</div>'
 +labs
 +'<div class="sec"><b>THE WHOLE FAMILY</b> · LIFETIME UNITS SHIPPED</div>'+bars
 +'<div class="side"><b>643M+</b>PlayStation consoles shipped across six systems in 32 years<br><br>Vita not included: Sony never disclosed it</div>'
 +'<div class="foot">Sources: Sony Interactive Entertainment, Business Data &amp; Sales (quarterly sell-in, incl. returned/refurbished units; lifetime figures as published, PS5 as of Nov 10, 2026); Sony FY2026 Q2 results, Nov 2026, via VGC, Gematsu, GameSpot. Year shown = first launch.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/psrace.html"),"w").write(html)
out=os.environ.get("OUT",str(ROOT / "research/psrace-draft.png"))
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/psrace.html").as_uri()],check=True,capture_output=True)
print(out)
