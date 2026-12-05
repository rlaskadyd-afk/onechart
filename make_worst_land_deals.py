from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
import subprocess, os
# (name, meta, price_big, price_note, gdp_M, gdp_label, gdp_basis, price_usd_M or None, multiple_override)
D=[
 ("SINGAPORE","1965 · Malaysia expelled it","$0","expelled, not sold",603869.517,"$603.9B","Singapore, 2025 · World Bank",0,"∞"),
 ("MANHATTAN","1626 · Lenape → Dutch","~$24","≈60 guilders in goods (est.)",1006673.239,"$1.01T","New York County, 2024 · BEA",24/1e6,None),
 ("FLORIDA","1819 · Spain → U.S.","$5M","claims assumed · Spain got $0",1805620.2,"$1.81T","Florida, 2025 · BEA",5,None),
 ("CALIFORNIA","1848 · Mexico → U.S.","$15M","paid for the whole Mexican Cession",4297449.8,"$4.30T","California alone, 2025 · BEA",15,None),
 ("LOUISIANA","1803 · France → U.S.","$15M","828,000 sq mi · ≈3¢ an acre",475377.3+271937.2+195988.2,"$943B","MO + IA + AR only, 2025 · BEA",15,None),
 ("ALASKA","1867 · Russia → U.S.","$7.2M","≈2¢ an acre",73634.8,"$73.6B","Alaska, 2025 · BEA",7.2,None),
]
def fmt(m):
    if m>=1e9: return "%.0fB×"%(m/1e9)
    return "{:,.0f}×".format(m)
MAXG=4297449.8
rows=""
Y0=366; RH=160; BARX=300; BARW=520
for i,(n,meta,pb,pn,g,gl,gb,p,mo) in enumerate(D):
    y=Y0+i*RH
    mult=mo if mo else fmt(g/p)
    bw=max(g/MAXG*BARW,6)
    inf=' inf' if mult=="∞" else ''
    rows+=f'''<div class="row" style="top:{y}px">
<div class="rk">{i+1}</div>
<div class="nm"><b>{n}</b><span>{meta}</span></div>
<div class="mult{inf}">{mult.replace("×","<u>×</u>")}</div>
<div class="pc"><i>PAID</i><b>{pb}</b><em>{pn}</em></div>
<div class="gd"><i>ANNUAL GDP TODAY</i>
<div class="track"><div class="bar" style="width:{bw:.1f}px"></div><b class="gv" style="left:{bw+14:.1f}px">{gl}</b></div>
<em>{gb}</em></div>
</div>'''
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f5f2ec;font-family:"Inter Tight","Inter",sans-serif;color:#17171a;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:50px;font-weight:800;font-size:22px;letter-spacing:3px;color:#6b6760}
h1{position:absolute;left:46px;top:84px;font-family:"Anton";font-weight:400;font-size:96px;line-height:1.05;text-transform:uppercase;white-space:nowrap}
h1 .r{color:#c0392b}
.sub{position:absolute;left:48px;top:206px;width:1100px;font-size:27px;font-weight:500;color:#3a3833;line-height:1.35}
.sub b{font-weight:800;color:#17171a}
.hd{position:absolute;left:48px;top:318px;width:1104px;border-bottom:3px solid #17171a;height:40px;font-size:17px;font-weight:800;letter-spacing:2.5px;color:#6b6760}
.hd span{position:absolute;bottom:8px}
.row{position:absolute;left:48px;width:1104px;height:160px;border-bottom:1px solid #ddd6c9}
.rk{position:absolute;left:0;top:20px;width:40px;height:40px;border-radius:20px;background:#17171a;color:#f5f2ec;font-weight:800;font-size:22px;text-align:center;line-height:40px}
.nm{position:absolute;left:58px;top:12px;width:560px}
.nm b{display:block;font-family:"Anton";font-weight:400;font-size:44px;letter-spacing:1px;line-height:1.1}
.nm span{display:block;font-size:22px;font-weight:600;color:#55524c;margin-top:2px}
.mult{position:absolute;right:0;top:4px;font-family:"Anton";font-size:72px;color:#c0392b;line-height:1.1;text-align:right}
.mult.inf{font-size:84px;top:-8px;font-family:"Inter Tight";font-weight:800}
.mult u{text-decoration:none;font-family:"Inter Tight";font-weight:800;font-size:46px;margin-left:4px}
.pc{position:absolute;left:0;top:94px;width:290px}
.pc i,.gd i{display:block;font-style:normal;font-size:14px;font-weight:800;letter-spacing:2px;color:#8b867c}
.pc b{display:block;font-size:36px;font-weight:800;line-height:1.05;color:#17171a}
.pc em,.gd em{display:block;font-style:normal;font-size:16px;font-weight:600;color:#6b6760;line-height:1.2}
.gd{position:absolute;left:300px;top:94px;width:804px}
.track{position:relative;height:36px}
.bar{position:absolute;left:0;top:4px;height:28px;background:#1f4e79;border-radius:3px}
.gv{position:absolute;top:0;font-size:32px;font-weight:800;line-height:36px;color:#1f4e79;white-space:nowrap}
.pc em{max-width:290px}
.foot{position:absolute;left:48px;bottom:24px;font-size:13px;color:#8b867c;width:900px;line-height:1.38}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}'''
head='<div class="hd"><span style="left:58px">DEAL</span><span style="right:0">GDP TODAY ÷ PRICE PAID</span></div>'
body=('<div class="eyebrow">THEN VS. NOW · SIX BORDERS THAT CHANGED HANDS</div>'
 +'<h1>History&#39;s <span class="r">Worst</span> Land Deals</h1>'
 +'<div class="sub">What each territory cost, vs. what it produces <b>in a single year</b> now. Ranked by the gap.</div>'
 +head+rows
 +'<div class="foot">GDP = annual output in current US$, not a sale value. Multiple = today&#39;s annual GDP ÷ nominal price (42B = 42 billion). Louisiana: Missouri, Iowa, Arkansas lie entirely inside the Purchase (the full area spans 15 states). Manhattan: ~60 guilders in trade goods per Dutch records; &quot;$24&quot; is a later conversion and Lenape likely saw it as shared use. Florida: U.S. assumed up to $5M of citizens&#39; claims against Spain; Mexican Cession also carried $3.25M assumed claims. '
 +'Sources: BEA GDP by State 2025 (rel. Sep 30, 2026) &amp; GDP by County 2024; World Bank NY.GDP.MKTP.CD; U.S. National Archives (Alaska, Guadalupe Hidalgo); State Dept. Office of the Historian (Florida, Guadalupe Hidalgo); U.S. Senate &amp; Britannica (Louisiana); NYC LPC Archaeology &amp; New Netherland Institute (Manhattan); Malaysian Parliament record, 9 Aug 1965 (Singapore).</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "worst_land_deals.html"),"w").write(html)
out=str(ROOT / "infographic-worst-land-deals.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "worst_land_deals.html").as_uri()],check=True,capture_output=True)
print(out)
