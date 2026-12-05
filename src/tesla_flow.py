from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
W,H=1200,1500
PAD=48
BG="#f3eee2"; INK="#1b2330"; MUTE="#8b8676"; BLUE="#1f3fae"; EMER="#0e8a5f"; CRIM="#b3202f"; SLATE="#6c7a90"; TAUPE="#d6cdb9"; DK="#2b3850"
K=5.3  # px per $1 of every $100
rev=dict(auto=73.30,en=10.27,sv=16.42)  # per $100 (exact: /28046)
R=28046.0
def u(m): return m/R*100
auto,en,sv=u(20560),u(2881),u(4605)
cost=u(22552); gp=u(5494)
rd,sga,op=u(2761),u(2015),u(718)
oth=u(445-90-117); tax=u(152); nci=u(17); net=u(787)
x0,x1,x2,x3,x4,x5=48,330,620,830,968,1138
NW=14
def rib(xa,ya,ha,xb,yb,hb,col,op_=0.9):
    xm=(xa+xb)/2
    return (f'<path d="M{xa},{ya:.2f} C{xm},{ya:.2f} {xm},{yb:.2f} {xb},{yb:.2f} L{xb},{yb+hb:.2f} '
            f'C{xm},{yb+hb:.2f} {xm},{ya+ha:.2f} {xa},{ya+ha:.2f} Z" fill="{col}" fill-opacity="{op_}"/>')
def node(x,y,h,col): return f'<rect x="{x}" y="{y:.2f}" width="{NW}" height="{h:.2f}" fill="{col}"/>'
S=[]
# column 0 sources (top->bottom: energy, services, auto)
gap=22
hE,hS,hA=en*K,sv*K,auto*K
top0=360
yE=top0; yS=yE+hE+gap; yA=yS+hS+gap
c0end=yA+hA
center=(top0+c0end)/2
Hrev=100*K
yR=center-Hrev/2
# col1 inflow positions
rE,rS,rA=yR,yR+hE,yR+hE+hS
S.append(rib(x0+NW,yE,hE,x1,rE,hE,EMER))
S.append(rib(x0+NW,yS,hS,x1,rS,hS,SLATE))
S.append(rib(x0+NW,yA,hA,x1,rA,hA,BLUE))
S+= [node(x0,yE,hE,EMER),node(x0,yS,hS,SLATE),node(x0,yA,hA,BLUE),node(x1,yR,Hrev,INK)]
# col2
g2=40
tot2=(gp+cost)*K+g2
t2=center-tot2/2
yG=t2; yC=t2+gp*K+g2
hG,hC=gp*K,cost*K
S.append(rib(x1+NW,yR,hG,x2,yG,hG,DK,0.92))
S.append(rib(x1+NW,yR+hG,hC,x2,yC,hC,TAUPE,0.95))
S+=[node(x2,yG,hG,DK),node(x2,yC,hC,"#a79e88")]
# col3 split of GP
hR,hSG,hO=rd*K,sga*K,op*K
yRd,ySg,yOp=346,422,484
sR,sS,sO=yG,yG+hR,yG+hR+hSG
S.append(rib(x2+NW,sR,hR,x3,yRd,hR,CRIM))
S.append(rib(x2+NW,sS,hSG,x3,ySg,hSG,"#8f9bb0"))
S.append(rib(x2+NW,sO,hO,x3,yOp,hO,INK))
S+=[node(x3,yRd,hR,CRIM),node(x3,ySg,hSG,"#8f9bb0"),node(x3,yOp,hO,INK)]
# tail
hN=net*K
S.append(rib(x3+NW,yOp,hO,x5,yOp,hN,INK))
S.append(node(x5,yOp,hN,INK))
svg="\n".join(S)
print(dict(auto=auto,en=en,sv=sv,cost=cost,gp=gp,rd=rd,sga=sga,op=op,oth=oth,tax=tax,nci=nci,net=net,yG=yG,yC=yC,c0end=c0end,yR=yR,hN=hN))

# KPI
def barrow(label,now,prev,col,y,bold=False):
    sc=6.4  # px per pct
    return f'''<div class="mr" style="top:{y}px"><div class="ml">{label}</div>
<div class="mb"><div class="ghost" style="width:{prev*sc:.1f}px"></div><div class="now" style="width:{now*sc:.1f}px;background:{col}"></div>
<span class="mv" style="left:{now*sc+14:.1f}px;color:{col if col!=SLATE else '#4b586d'}">{now:.1f}%</span><span class="mp" style="left:{now*sc+120:.1f}px">vs {prev:.1f}% a year ago</span></div></div>'''
kp="".join([
 barrow("ENERGY",33.1,31.4,EMER,0),
 barrow("AUTOMOTIVE",18.5,17.0,BLUE,58),
 barrow("SERVICES &amp; OTHER",15.9,10.5,SLATE,116),
 barrow("TESLA TOTAL",19.6,18.0,INK,174)])

html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:{BG};font-family:"Inter Tight","Inter",sans-serif;color:{INK};overflow:hidden;position:relative}}
.a{{position:absolute}}
.eyebrow{{position:absolute;left:{PAD}px;top:44px;font-weight:800;font-size:23px;letter-spacing:3.5px;color:{BLUE}}}
.pill{{position:absolute;right:{PAD}px;top:30px;background:{INK};color:#fff;font-family:"Antonio";font-weight:700;font-size:28px;letter-spacing:1.5px;padding:6px 16px 4px;line-height:1.1}}
h1{{position:absolute;left:{PAD-3}px;top:82px;font-family:"Antonio";font-weight:700;font-size:122px;line-height:1.02;letter-spacing:.5px;white-space:nowrap}}
h1 em{{font-style:normal;color:{BLUE}}}
.sub{{position:absolute;left:{PAD}px;top:228px;width:1104px;font-size:28px;line-height:1.3;font-weight:500;color:#3a4150}}
.sub b{{font-weight:800;color:{INK}}}
svg{{position:absolute;left:0;top:0}}
.lb{{position:absolute;font-weight:800;line-height:1.1;letter-spacing:.6px}}
.lb .v{{font-family:"Antonio";font-weight:700;letter-spacing:.5px}}
.lb .b{{font-weight:600;opacity:.9;letter-spacing:0}}
.w{{color:#fff}}
.badge{{position:absolute;width:30px;height:30px;border-radius:50%;background:{CRIM};color:#fff;font-weight:800;font-size:19px;display:flex;align-items:center;justify-content:center}}
.card{{position:absolute;background:#fbf8f0;border:2px solid {INK};padding:16px 20px 18px 62px}}
.card .t{{font-family:"Antonio";font-weight:700;font-size:35px;line-height:1.05;letter-spacing:.3px}}
.card .d{{font-size:18px;line-height:1.26;margin-top:6px;color:#3a4150;font-weight:500}}
.card .badge{{left:16px;top:18px;width:32px;height:32px}}
.mini{{display:flex;align-items:center;margin-top:9px;font-size:17px;font-weight:800;letter-spacing:.4px}}
.mini .nm{{width:172px;margin-right:10px;white-space:nowrap;color:#4a5160}}
.mini .br{{height:20px}}
.mini .nv{{margin-left:9px;font-family:"Antonio";font-size:25px;font-weight:700}}
.kh{{position:absolute;top:1110px;font-weight:800;font-size:21px;letter-spacing:2.5px;border-bottom:5px solid {INK};padding-bottom:7px;white-space:nowrap}}
.mr{{position:absolute;left:0;width:720px;height:48px}}
.ml{{position:absolute;left:0;top:14px;width:236px;white-space:nowrap;font-weight:800;font-size:19px;letter-spacing:1.5px;color:#3a4150}}
.mb{{position:absolute;left:240px;top:0;height:48px;width:600px}}
.ghost{{position:absolute;left:0;top:0;height:48px;background:repeating-linear-gradient(135deg,#cfc7b2 0 4px,#e3dccb 4px 8px)}}
.now{{position:absolute;left:0;top:7px;height:34px;opacity:.95}}
.mv{{position:absolute;top:2px;font-family:"Antonio";font-weight:700;font-size:40px;line-height:44px}}
.mp{{position:absolute;top:14px;font-size:17px;font-weight:600;color:#6e6a5c;white-space:nowrap}}
.yoy{{position:absolute;left:0;width:100%;height:54px;border-top:2px solid #cdc5b0}}
.yoy .n{{position:absolute;left:0;top:14px;font-weight:800;font-size:19px;letter-spacing:1.4px;color:#3a4150}}
.yoy .p{{position:absolute;right:0;top:3px;font-family:"Antonio";font-weight:700;font-size:40px;line-height:46px}}
.src{{position:absolute;left:{PAD}px;bottom:30px;width:880px;font-size:15.5px;line-height:1.42;color:#68645a;font-weight:500}}
.wm{{position:absolute;right:{PAD}px;bottom:30px;font-size:18px;font-weight:700;color:{MUTE}}}
</style></head><body>
<div class="eyebrow">TESLA · Q3 2026 · WHERE THE MONEY WENT</div>
<div class="pill">JUL–SEP 2026</div>
<h1>EVERY <em>$100</em> TESLA MADE</h1>
<div class="sub">Tesla booked <b>$28.05B</b> in revenue. Once the cost of building and selling it, then R&amp;D and overhead, were paid, shareholders kept <b>$2.8</b> of every $100.</div>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg}</svg>

<!-- source labels inside ribbons -->
<div class="lb w" style="left:{x0+NW+16}px;top:{yE+hE/2-14:.0f}px;font-size:19px;white-space:nowrap"><span class="v" style="font-size:27px">ENERGY</span> &nbsp;$10.3 · $2.88B</div>
<div class="lb w" style="left:{x0+NW+16}px;top:{yS+hS/2-24:.0f}px;font-size:20px"><span class="v" style="font-size:32px">SERVICES &amp; OTHER</span><br><span class="b">$16.4 · $4.61B</span></div>
<div class="lb w" style="left:{x0+NW+16}px;top:{yA+hA/2-42:.0f}px;font-size:22px"><span class="v" style="font-size:58px">AUTOMOTIVE</span><br><span class="b" style="font-size:30px">$73.3 · $20.56B</span></div>
<!-- revenue label -->
<div class="lb" style="left:{x1}px;top:{yR+Hrev+30:.0f}px;font-size:18px;letter-spacing:1px;color:{INK};white-space:nowrap"><span class="v" style="font-size:40px">$100</span> &nbsp;TOTAL REVENUE · $28.05B</div>
<!-- cost label -->
<div class="lb" style="left:{x1+NW+20}px;top:{yC+hC/2-52:.0f}px;font-size:21px;color:#3c3626;letter-spacing:1.2px">COST OF BUILDING,<br>DELIVERING &amp; SERVING<br><span class="v" style="font-size:64px;line-height:1.05">$80.4</span> <span class="b" style="font-size:26px">· $22.55B</span></div>
<!-- gp label -->
<div class="lb w" style="left:{x1+NW+22}px;top:{yR+hG/2-30:.0f}px;font-size:19px;letter-spacing:1.4px">GROSS PROFIT<br><span class="v" style="font-size:44px">$19.6</span> <span class="b" style="font-size:21px">· $5.49B</span></div>
<!-- col3 labels -->
<div class="lb" style="left:{x3+NW+14}px;top:{yRd-6}px;font-size:19px;letter-spacing:1.4px;color:{CRIM}">R&amp;D <span class="b" style="color:#3a4150;letter-spacing:.2px">&nbsp;+69% vs last year</span><br><span class="v" style="font-size:42px">$9.8</span> <span class="b" style="font-size:20px;color:#3a4150">· $2.76B</span></div>
<div class="lb" style="left:{x3+NW+14}px;top:{ySg-8}px;font-size:19px;letter-spacing:1.4px;color:#58657b">SG&amp;A<br><span class="v" style="font-size:38px;color:#58657b">$7.2</span> <span class="b" style="font-size:20px;color:#3a4150">· $2.02B</span></div>
<div class="lb" style="left:{x3-186}px;top:{yOp+hO+22:.0f}px;width:170px;text-align:right;font-size:17px;letter-spacing:1.2px">OPERATING PROFIT<br><span class="v" style="font-size:34px">$2.6</span> <span class="b" style="font-size:18px">· $0.72B</span></div>
<div class="lb" style="right:{W-x5-NW}px;top:{yOp+hN+12:.0f}px;text-align:right;font-size:18px;letter-spacing:1.5px;line-height:1.05;width:300px">NET INCOME TO SHAREHOLDERS<br><span class="v" style="font-size:54px">$2.8</span> <span class="b" style="font-size:21px">· $0.79B</span></div>
<div class="lb" style="right:{W-x5-NW}px;top:{yOp+hN+110:.0f}px;text-align:right;font-size:17px;letter-spacing:0;line-height:1.28;width:350px;color:#5e5a4e;font-weight:600">Operating profit, plus $0.8 interest &amp; other, less $0.5 tax and &lt;$0.1 minority stakes</div>

<!-- callouts -->
<div class="card" style="left:690px;top:660px;width:462px">
 <div class="badge" style="background:{EMER}">1</div>
 <div class="t" style="color:{EMER}">ENERGY: 10% OF SALES, 17% OF PROFIT</div>
 <div class="d">33.1% gross margin vs 18.5% for cars. Includes $526M of tariff refunds booked against cost (net of $339M owed back to customers).</div>
 <div class="mini"><span class="nm">% OF REVENUE</span><span class="br" style="width:{10.27*8:.0f}px;background:#a9d8c4"></span><span class="nv" style="color:{EMER}">10.3%</span></div>
 <div class="mini" style="margin-top:5px"><span class="nm">% OF GROSS PROFIT</span><span class="br" style="width:{17.36*8:.0f}px;background:{EMER}"></span><span class="nv" style="color:{EMER}">17.4%</span></div>
</div>
<div class="card" style="left:690px;top:940px;width:462px;height:146px">
 <div class="badge">2</div>
 <div class="t" style="color:{CRIM}">R&amp;D WAS 3.5X NET INCOME</div>
 <div class="mini" style="margin-top:10px"><span class="nm">R&amp;D</span><span class="br" style="width:{2761/787*72:.0f}px;background:{CRIM}"></span><span class="nv" style="color:{CRIM}">$2.76B</span></div>
 <div class="mini" style="margin-top:5px"><span class="nm">NET INCOME</span><span class="br" style="width:72px;background:{INK}"></span><span class="nv">$0.79B</span></div>
</div>

<!-- KPI strip -->
<div class="kh" style="left:{PAD}px;width:760px">GROSS MARGIN BY LINE · Q3 2026 <span style="font-weight:600;color:#7a7566;letter-spacing:1px">(HATCHED = Q3 2025)</span></div>
<div class="kh" style="left:{PAD+800}px;width:304px;border-bottom-color:#a39d8e;color:#5c584f">VS Q3 2025</div>
<div class="a" style="left:{PAD}px;top:1172px;width:760px;height:240px">{kp}</div>
<div class="a" style="left:{PAD+800}px;top:1172px;width:304px;height:240px">
 <div class="yoy" style="top:0;border-top:none"><span class="n">REVENUE</span><span class="p" style="color:#4a5160">FLAT</span></div>
 <div class="yoy" style="top:58px"><span class="n">GROSS PROFIT</span><span class="p" style="color:{EMER}">+9%</span></div>
 <div class="yoy" style="top:116px"><span class="n">R&amp;D</span><span class="p" style="color:{CRIM}">+69%</span></div>
 <div class="yoy" style="top:174px"><span class="n">NET INCOME</span><span class="p" style="color:{CRIM}">−43%</span></div>
</div>
<div class="src">Source: Tesla Q3 2026 Update (Oct 21, 2026) and Form 10-Q for the quarter ended Sep 30, 2026 (SEC), GAAP. “$100” view = each line ÷ $28,046M revenue, rounded; may not sum exactly. Net income = attributable to common stockholders. Margins = line revenue less its cost of revenue.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "src/tesla_flow.html"),"w").write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={ROOT}/src/tesla-flow-draft.png",(ROOT / "src/tesla_flow.html").as_uri()],check=True,capture_output=True)
