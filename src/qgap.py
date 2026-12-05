from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os, math
W,H=1200,1500
X0,X1,YT,YB=150,1070,330,960
T0,T1=2011.5,2027.2
LMIN,LMAX=1,10   # log10 range
def px(t): return X0+(X1-X0)*(t-T0)/(T1-T0)
def py(v): return YB-(YB-YT)*(math.log10(v)-LMIN)/(LMAX-LMIN)
def yr(y,m,d=1): return y+(m-1)/12+(d-1)/365
BG="#f7f5f0"; INK="#14161a"; SUB="#4b5563"; MUT="#9ca3af"; GRID="#e4e0d6"; RED="#d7263d"; PUR="#5b4bd6"; BTC="#f7931a"
E=[(yr(2012,8,4),1e9,"Fowler et al.","~1 billion","~1 day"),(yr(2019,5,23),2e7,"Gidney & Ekerå (Google)","20 million","8 hours"),(yr(2025,5,21),897864,"Gidney (Google)","898,000","under a week"),(yr(2026,2,12),94000,"Iceberg Quantum ‘Pinnacle’","94,000","~1 month")]
HW=[(yr(2019,10,23),53,"Google Sycamore"),(yr(2021,11,16),127,"IBM Eagle"),(yr(2022,11,9),433,"IBM Osprey"),(yr(2023,12,4),1121,"IBM Condor"),(yr(2024,8,24),105,"Google Willow"),(yr(2025,11,7),98,"Quantinuum Helios")]
svg=[]
for k in range(LMIN,LMAX+1):
    v=10**k
    svg.append(f'<line x1="{X0}" y1="{py(v):.1f}" x2="{X1}" y2="{py(v):.1f}" stroke="{GRID}" stroke-width="{1.2}"/>')
    lab={1:"10",2:"100",3:"1K",4:"10K",5:"100K",6:"1M",7:"10M",8:"100M",9:"1B",10:"10B"}[k]
    svg.append(f'<text x="{X0-16}" y="{py(v)+6:.1f}" text-anchor="end" class="ax">{lab}</text>')
for y in range(2012,2027,2):
    svg.append(f'<line x1="{px(y):.1f}" y1="{YB}" x2="{px(y):.1f}" y2="{YB+8}" stroke="#c9c3b5" stroke-width="2"/><text x="{px(y):.1f}" y="{YB+32}" text-anchor="middle" class="ax">{y}</text>')
# gap band today
gx=px(yr(2026,12,3))
svg.append(f'<line x1="{gx:.1f}" y1="{py(94000):.1f}" x2="{gx:.1f}" y2="{py(1121):.1f}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
svg.append(f'<line x1="{px(yr(2026,2,12)):.1f}" y1="{py(94000):.1f}" x2="{gx:.1f}" y2="{py(94000):.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 6" opacity=".7"/>')
svg.append(f'<line x1="{px(yr(2023,12,4)):.1f}" y1="{py(1121):.1f}" x2="{gx:.1f}" y2="{py(1121):.1f}" stroke="{PUR}" stroke-width="2" stroke-dasharray="6 6" opacity=".7"/>')
svg.append('<path d="M'+" L".join(f"{px(t):.1f},{py(v):.1f}" for t,v,*_ in E)+f'" stroke="{RED}" stroke-width="5" fill="none" stroke-linejoin="round"/>')
for t,v,*_ in E: svg.append(f'<circle cx="{px(t):.1f}" cy="{py(v):.1f}" r="9" fill="{RED}" stroke="{BG}" stroke-width="3"/>')
for t,v,n in HW: svg.append(f'<circle cx="{px(t):.1f}" cy="{py(v):.1f}" r="8" fill="{PUR}" stroke="{BG}" stroke-width="3"/>')
# btc ecc point
bt=yr(2026,9,4)
svg.append(f'<rect x="{px(bt)-9:.1f}" y="{py(19397)-9:.1f}" width="18" height="18" transform="rotate(45 {px(bt):.1f} {py(19397):.1f})" fill="{BTC}" stroke="{BG}" stroke-width="3"/>')
svg="".join(svg)
def L(x,y,html,cls="",w=260,align="left"): return f'<div class="lab {cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;text-align:{align}">{html}</div>'
labs="".join([
 L(px(E[0][0])+14,py(1e9)-62,'<b class="r">~1 billion qubits</b><br>Fowler et al. · 2012'),
 L(px(E[1][0])+10,py(2e7)-62,'<b class="r">20 million</b><br>Gidney &amp; Ekerå · Google · 2019'),
 L(px(E[2][0])-262,py(897864)+4,'<b class="r">898,000</b><br>Gidney · Google · 2025',w=250,align="right"),
 L(px(E[3][0])-262,py(94000)-12,'<b class="r">94,000</b><br>Iceberg Quantum · Feb 2026',w=250,align="right"),
 L(px(bt)-280,py(19397)+0,'<b class="o">19,397 for Bitcoin’s curve</b><br>IonQ · secp256k1 · Sep 2026',w=262,align="right"),
 L(px(yr(2019,10,23))-50,py(53)+14,'Sycamore 53',"p sm",w=150)+L(px(yr(2021,11,16))-40,py(127)-36,'Eagle 127',"p sm",w=120),
 L(px(yr(2022,11,9))-45,py(433)+14,'Osprey 433',"p sm",w=130),
 L(px(yr(2023,12,4))-222,py(1121)-22,'<b>IBM Condor 1,121</b><br>biggest gate-based chip',"p sm",w=205,align="right"),
 L(px(yr(2024,8,24))-50,py(105)-38,'Willow 105',"p sm",w=120),
 L(px(yr(2025,11,7))-40,py(98)+14,'Helios 98',"p sm",w=120),
 L(gx+14,py(2500)-30,'<span class="gap">84×</span><br>gap left',"",w=110),
])
css=f'''@import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800;900&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{W}px;height:{H}px;background:{BG};color:{INK};font-family:"Inter Tight",sans-serif;position:relative;overflow:hidden}}
.eyebrow{{position:absolute;left:56px;top:50px;font-size:19px;font-weight:800;letter-spacing:3px;color:{RED}}}
h1{{position:absolute;left:54px;top:86px;font-weight:900;font-size:60px;line-height:1.05;letter-spacing:-1.4px;width:1100px}}
h1 span{{color:{RED}}}
.sub{{position:absolute;left:56px;top:232px;font-size:21px;font-weight:500;color:{SUB};width:1090px;line-height:1.38}}
svg{{position:absolute;left:0;top:0}} .ax{{font:600 17px "Inter Tight";fill:#8a8577}}
.lab{{position:absolute;font-size:15.5px;font-weight:500;color:{SUB};line-height:1.3}} .lab b{{font-size:20px;font-weight:900}}
.r{{color:{RED}}} .o{{color:#d97706}} .p{{color:{PUR}}} .p b{{color:{PUR};font-size:16px}} .sm{{font-size:15px;font-weight:700}}
.gap{{font-size:40px;font-weight:900;color:{INK};line-height:1}}
.leg{{position:absolute;left:{X0+520}px;top:{YT-6}px;font-size:16px;font-weight:700;line-height:1.75;color:{SUB}}}
.leg i{{display:inline-block;width:14px;height:14px;border-radius:50%;vertical-align:-1px;margin-right:9px}}
table{{position:absolute;left:56px;top:1046px;width:1088px;border-collapse:collapse;font-size:18px}}
th{{text-align:left;font-size:13.5px;letter-spacing:1.6px;color:{MUT};font-weight:800;padding:0 10px 10px;border-bottom:2px solid {INK}}}
td{{padding:15px 10px;border-bottom:1px solid {GRID};color:{SUB};font-weight:600;vertical-align:top}} td b{{color:{INK};font-weight:900;font-size:21px}}
td.g{{font-size:30px;font-weight:900;color:{INK}}} td small{{display:block;font-size:13.5px;color:{MUT};font-weight:600;margin-top:2px}}
.nist{{position:absolute;left:56px;top:1290px;width:1088px;background:#ece8de;border-radius:12px;padding:14px 20px;font-size:17px;color:{INK};font-weight:600;line-height:1.4}}
.nist b{{font-weight:900}}
.foot{{position:absolute;left:56px;bottom:24px;font-size:12.8px;color:#8a8577;width:960px;line-height:1.42}}
.wm{{position:absolute;right:48px;bottom:26px;font-size:12.6px;color:{MUT};font-weight:600}}'''
table=('<table><tr><th>TARGET</th><th>QUBITS NEEDED (LATEST PAPER)</th><th>BIGGEST CHIP TODAY</th><th>GAP</th></tr>'
 '<tr><td><b>RSA-2048</b><small>web logins, banking, email</small></td><td><b>94,000</b><small>Iceberg Quantum, Feb 2026 · ~1 month run</small></td><td><b>1,121</b><small>IBM Condor, Dec 2023</small></td><td class="g">84×</td></tr>'
 '<tr><td><b style="color:#d97706">Bitcoin (secp256k1)</b><small>the curve behind BTC signatures</small></td><td><b>19,397</b><small>IonQ, Sep 2026 · ~26 days, 63% success</small></td><td><b>1,121</b><small>IBM Condor, Dec 2023</small></td><td class="g" style="color:#d97706">17×</td></tr></table>')
body=('<div class="eyebrow">THE QUANTUM GAP · DEC 3, 2026</div>'
 +'<h1>Qubits needed to break RSA:<br><span>10,000× fewer</span> than in 2012.</h1>'
 +'<div class="sub">Red: published estimates of physical qubits needed to crack 2048-bit RSA. Purple: real gate-based quantum chips. The papers keep shrinking. The chips are still in the hundreds to low thousands.</div>'
 +f'<svg width="{W}" height="{H}">{svg}</svg>'
 +f'<div class="leg"><i style="background:{RED}"></i>Qubits needed (paper estimate)<br><i style="background:{PUR}"></i>Qubits built (gate-based chip)<br><i style="background:{BTC};border-radius:2px;transform:rotate(45deg)"></i>Bitcoin-curve estimate</div>'
 +labs+table
 +'<div class="nist"><b>The clock that is real:</b> NIST says RSA and elliptic-curve signatures are deprecated after <b>2030</b> and disallowed after <b>2035</b>. On Dec 2, 2026 the NSA urged faster migration; Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed it.</div>'
 +'<div class="foot">Sources: Fowler et al., Phys. Rev. A 86 (2012, 2,000-bit); Gidney &amp; Ekerå, Quantum 5 (2019/21); Gidney, arXiv 2505.15917 (2025); Webster et al. “Pinnacle”, arXiv Feb 2026 (v2); Häner et al. (IonQ), arXiv Sep 2026; chip counts as announced by IBM, Google, Quantinuum. Compiled via Q-Day Monitor (Quantum Investor’s Notebook, v1.3) &amp; QuantumArena FT Shor Leaderboard; NIST IR 8547. Estimates assume ~0.1% gate error across every qubit and error correction for days; chip qubit counts are not equivalent.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/qgap.html"),"w").write(html)
out=str(ROOT / "src/qgap-draft.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000","--screenshot="+out,(ROOT / "src/qgap.html").as_uri()],check=True,capture_output=True)
print(out)
