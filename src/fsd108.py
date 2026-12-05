from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
W,H=1200,1500
X0,X1,YT,YB=110,1110,330,880
T0,T1=2020.55,2027.15
VMAX=36
def yr(y,m,d=1): return y+(m-1)/12+(d-1)/365
def px(t): return X0+(X1-X0)*(t-T0)/(T1-T0)
def py(v): return YB-(YB-YT)*v/VMAX
BG="#f7f6f2"; INK="#121417"; SUB="#4b5563"; MUT="#9ca3af"; GRID="#e5e2da"; RED="#e31937"; BLUE="#2f5bd3"; GRN="#1a9e6a"
S=[(yr(2020,10),1,"US"),(yr(2022,3),1,"Canada"),(yr(2025,2),3,"Mexico, Puerto Rico, China*"),(yr(2025,9),2,"Australia, New Zealand"),(yr(2025,11),1,"South Korea"),(yr(2026,4,10),1,"Netherlands"),(yr(2026,5),2,"Lithuania, Estonia"),(yr(2026,6),2,"Denmark, Belgium"),(yr(2026,9),3,"Slovenia, Czechia, Croatia"),(yr(2026,10),2,"Slovakia, Latvia"),(yr(2026,11,10),1,"Finland"),(yr(2026,11,20),1,"Italy")]
svg=[]
for v in range(0,VMAX+1,5):
    svg.append(f'<line x1="{X0}" y1="{py(v):.1f}" x2="{X1}" y2="{py(v):.1f}" stroke="{GRID}" stroke-width="1.2"/><text x="{X0-14}" y="{py(v)+6:.1f}" text-anchor="end" class="ax">{v}</text>')
for y in range(2021,2028):
    svg.append(f'<line x1="{px(y):.1f}" y1="{YB}" x2="{px(y):.1f}" y2="{YB+8}" stroke="#c9c3b5" stroke-width="2"/><text x="{px(y):.1f}" y="{YB+32}" text-anchor="middle" class="ax">{y}</text>')
# flat-years shade
a,b=px(S[0][0]),px(S[2][0])
svg.append(f'<rect x="{a:.1f}" y="{YT}" width="{b-a:.1f}" height="{YB-YT}" fill="#efece4"/>')
svg.append(f'<text x="{(a+b)/2:.1f}" y="{py(13):.1f}" text-anchor="middle" class="big">4 years, 4 months</text><text x="{(a+b)/2:.1f}" y="{py(13)+30:.1f}" text-anchor="middle" class="note">North America only: US + Canada</text>')
# step path
pts=[];c=0;today=yr(2026,12,4)
for i,(t,n,_) in enumerate(S):
    if i==0: pts.append((px(t),py(0)))
    pts.append((px(t),py(c))); c+=n; pts.append((px(t),py(c)))
pts.append((px(today),py(c)))
d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
area=d+f" L{px(today):.1f},{YB} L{px(S[0][0]):.1f},{YB} Z"
svg.append(f'<path d="{area}" fill="{RED}" fill-opacity="0.08"/>')
svg.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>')
c=0
for t,n,_ in S:
    c+=n; svg.append(f'<circle cx="{px(t):.1f}" cy="{py(c):.1f}" r="5.5" fill="#fff" stroke="{RED}" stroke-width="3"/>')
# EU vote ghost
ev=yr(2026,12,15)
svg.append(f'<path d="M{px(today):.1f},{py(20):.1f} L{px(ev):.1f},{py(20):.1f} L{px(ev):.1f},{py(35):.1f} L{px(2027.1):.1f},{py(35):.1f}" fill="none" stroke="{BLUE}" stroke-width="3.5" stroke-dasharray="9 7"/>')
svg.append(f'<circle cx="{px(ev):.1f}" cy="{py(35):.1f}" r="7" fill="{BLUE}"/>')
svg.append(f'<text x="{px(ev)-16:.1f}" y="{py(35)-18:.1f}" text-anchor="end" class="bl">35 if the EU says yes on Dec 15</text>')
svg.append(f'<text x="{px(ev)-16:.1f}" y="{py(35)+10:.1f}" text-anchor="end" class="note">one vote adds the other 15 EU states</text>')
svg.append(f'<circle cx="{px(today):.1f}" cy="{py(20):.1f}" r="9" fill="{RED}"/>')
svg.append(f'<text x="{px(yr(2026,8))-14:.1f}" y="{py(20)+8:.1f}" text-anchor="end" class="rd">20 markets today →</text>')
# callouts
svg.append(f'<text x="{px(yr(2025,2))-10:.1f}" y="{py(3)-56:.1f}" text-anchor="end" class="note">Feb 2025: first markets</text><text x="{px(yr(2025,2))-10:.1f}" y="{py(3)-30:.1f}" text-anchor="end" class="note">outside US/Canada</text>')
svg.append(f'<text x="{px(yr(2026,4,10))-12:.1f}" y="{py(9)-58:.1f}" text-anchor="end" class="note">Apr 2026: Dutch RDW approval.</text><text x="{px(yr(2026,4,10))-12:.1f}" y="{py(9)-32:.1f}" text-anchor="end" class="note">Every EU yes since builds on it</text>')
svg="".join(svg)
rows="";c=0
for t,n,names in S:
    c+=n
    y=int(t); m=round((t-y)*12)+1
    mon=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][m-1]
    dd={"Netherlands":"Apr 10, ","Finland":"Nov 10, ","Italy":"Nov 20, "}.get(names,mon+" ")
    rows+=f'<div class="r"><span class="dt">{dd}{y}</span><span class="nm">{names}</span><span class="ct">+{n}</span><span class="tot">{c}</span></div>'
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;background:{BG};font-family:Inter,'Noto Sans',sans-serif;color:{INK};position:relative;overflow:hidden}}
.k{{position:absolute;left:70px;top:58px;font-size:20px;font-weight:800;letter-spacing:.14em;color:{RED}}}
.h{{position:absolute;left:68px;top:92px;width:1080px;font-size:54px;line-height:1.08;font-weight:900;letter-spacing:-.02em}}
.s{{position:absolute;left:70px;top:226px;width:1060px;font-size:21px;line-height:1.4;color:{SUB}}}
svg{{position:absolute;left:0;top:0}}
.ax{{font:500 18px Inter;fill:{MUT}}}.big{{font:800 26px Inter;fill:{INK}}}.note{{font:500 19px Inter;fill:{SUB}}}.bl{{font:800 22px Inter;fill:{BLUE}}}.rd{{font:900 26px Inter;fill:{RED}}}
.tb{{position:absolute;left:70px;top:948px;width:640px}}
.th{{font-size:15px;font-weight:800;letter-spacing:.12em;color:{MUT};margin-bottom:8px}}
.r{{display:flex;align-items:center;height:33px;border-bottom:1px solid {GRID};font-size:18px}}
.dt{{width:150px;color:{SUB};font-weight:600}}.nm{{flex:1;font-weight:700}}.ct{{width:52px;text-align:right;color:{RED};font-weight:800}}.tot{{width:60px;text-align:right;font-weight:900}}
.side{{position:absolute;left:750px;top:948px;width:380px}}
.card{{background:#fff;border:1px solid {GRID};border-radius:16px;padding:20px 22px;margin-bottom:16px}}
.card .t{{font-size:15px;font-weight:800;letter-spacing:.12em;margin-bottom:8px}}
.card .b{{font-size:18px;line-height:1.42;color:#2b2f36}}.card b{{color:{INK}}}
.meter{{display:flex;gap:4px;margin:12px 0 8px}}.meter i{{flex:1;height:16px;border-radius:3px;background:#dfe5f6}}
.foot{{position:absolute;left:70px;bottom:36px;width:980px;font-size:12.5px;line-height:1.45;color:{MUT}}}
.wm{{position:absolute;right:26px;bottom:14px;font-size:12.6px;color:#b3b0a8;font-weight:600}}"""
meter="".join(f'<i style="background:{BLUE if i<12 else ("#7f9be6" if i<14 else "#dfe5f6")}"></i>' for i in range(15))
body=(f'<div class="k">TESLA FSD (SUPERVISED) · WHERE IT’S APPROVED</div>'
 +'<div class="h">2 markets in its first 4 years.<br>18 more in the last 21 months.</div>'
 +'<div class="s">Cumulative markets where Tesla’s supervised FSD (sold as “Tesla Assisted Driving” in Europe and China) is approved for public roads, Oct 2020 – Dec 4, 2026.</div>'
 +f'<svg width="{W}" height="{H}">{svg}</svg>'
 +f'<div class="tb"><div class="th">APPROVAL LOG</div>{rows}</div>'
 +'<div class="side">'
 +f'<div class="card"><div class="t" style="color:{RED}">DEC 4 · CHINA</div><div class="b">After a <b>partial approval</b>, Tesla began pushing <b>V14.3.8</b> to newer HW4 Model 3/Y/S/X owners. China had only a limited version since Feb 2025.</div></div>'
 +f'<div class="card"><div class="t" style="color:{BLUE}">DEC 15 · THE EU VOTE</div><div class="b">Needs <b>15 of 27</b> states and 65% of the EU population.</div><div class="meter">{meter}</div><div class="b"><b>12</b> already approved it at home. <b>Germany</b> and <b>France</b> say they’ll back it. That’s 14 named.</div></div>'
 +'</div>'
 +'<div class="foot">*China counted from its limited Feb 2025 release. Markets include Puerto Rico. Supervised only: the driver must stay attentive. Sources: Not a Tesla App (Nov 11, 2026); The Droid Guy FSD country list (Nov 22, 2026); Tesla News Wire FSD Tracker; Italy MIT (Nov 20, 2026); Traficom (Nov 2026); French Transport Ministry &amp; Philippe Tabarot (Dec 4, 2026); Tesla Europe on X; Tesla quarterly updates. EU-state stances may change before the vote.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/fsd108.html"),"w").write(html)
out=str(ROOT / "infographic-108.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000","--screenshot="+out,(ROOT / "src/fsd108.html").as_uri()],check=True,capture_output=True)
print(out)
