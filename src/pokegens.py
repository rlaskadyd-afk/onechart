from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import subprocess, os
G=[("I","1996","Kanto","Red & Green","Bulbasaur","Charmander","Squirtle",151,"#001–151"),
("II","1999","Johto","Gold & Silver","Chikorita","Cyndaquil","Totodile",100,"#152–251"),
("III","2002","Hoenn","Ruby & Sapphire","Treecko","Torchic","Mudkip",135,"#252–386"),
("IV","2006","Sinnoh","Diamond & Pearl","Turtwig","Chimchar","Piplup",107,"#387–493"),
("V","2010","Unova","Black & White","Snivy","Tepig","Oshawott",156,"#494–649"),
("VI","2013","Kalos","X & Y","Chespin","Fennekin","Froakie",72,"#650–721"),
("VII","2016","Alola","Sun & Moon","Rowlet","Litten","Popplio",88,"#722–809"),
("VIII","2019","Galar + Hisui","Sword & Shield","Grookey","Scorbunny","Sobble",96,"#810–905"),
("IX","2022","Paldea","Scarlet & Violet","Sprigatito","Fuecoco","Quaxly",120,"#906–1025"),
("X","2027","Unnamed islands","Winds & Waves","Browt","Pombon","Gecqua",3,"TBA")]
rows=""
TOP=470; RH=88
for k,(g,y,reg,game,s1,s2,s3,n,rng) in enumerate(G):
    top=TOP+k*RH
    cls="row"+(" alt" if k%2 else "")+(" fut" if g=="X" else "")
    bw=n/156*200
    col="#ef3b2c" if n==156 else ("#9aa0a6" if n==72 else ("#d6d2c8" if g=="X" else "#1b1b1b"))
    tag=""
    if n==156: tag='<span class="tag red">MOST</span>'
    if n==72: tag='<span class="tag gray">FEWEST</span>'
    if g=="X": tag='<span class="tag soon">REVEALED SO FAR</span>'
    rows+=('<div class="'+cls+'" style="top:'+str(top)+'px">'
      +'<div class="c gen">'+g+'</div>'
      +'<div class="c yr">'+y+'</div>'
      +'<div class="c reg"><b>'+reg+'</b><span>'+game+'</span></div>'
      +'<div class="c st"><i class="d gr"></i>'+s1+'<br><i class="d fi"></i>'+s2+'<br><i class="d wa"></i>'+s3+'</div>'
      +'<div class="c bar"><div class="b" style="width:'+("%.0f"%max(bw,6))+'px;background:'+col+'"></div><div class="n" style="color:'+(col if n in (156,72) else "#1b1b1b")+'">'+str(n)+'</div>'+tag+'<div class="rg">'+rng+'</div></div>'
      +'</div>')
css='''*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1500px;background:#f4f1ea;font-family:"Inter Tight","Inter",sans-serif;color:#1b1b1b;overflow:hidden;position:relative}
.eyebrow{position:absolute;left:48px;top:58px;font-weight:800;font-size:24px;letter-spacing:3px;color:#ef3b2c}
.pill{position:absolute;right:48px;top:52px;background:#1b1b1b;color:#fff;font-family:"Anton";font-size:32px;letter-spacing:1px;padding:8px 20px 6px;line-height:1.1}
h1{position:absolute;left:45px;top:98px;font-family:"Anton";font-weight:400;font-size:100px;line-height:1.02;text-transform:uppercase;white-space:nowrap}
h1 em{font-style:normal;color:#ef3b2c}
.sub{position:absolute;left:48px;top:318px;font-size:27px;font-weight:500;color:#3a3833;line-height:1.32;width:1100px}
.sub b{font-weight:800;color:#1b1b1b}
.hd{position:absolute;top:428px;font-size:16px;font-weight:800;letter-spacing:2px;color:#6b665c}
.line{position:absolute;left:48px;top:458px;width:1104px;height:4px;background:#1b1b1b}
.row{position:absolute;left:48px;width:1104px;height:88px;border-bottom:1px solid #ddd7ca}
.row.alt{background:#ece7dc}
.row.fut{border:2px dashed #b9b2a3;background:transparent}
.c{position:absolute;top:0;height:88px;display:flex;align-items:center}
.gen{left:14px;width:90px;font-family:"Anton";font-size:46px}
.yr{left:104px;width:90px;font-size:26px;font-weight:700;color:#55514a}
.reg{left:198px;width:250px;flex-direction:column;align-items:flex-start;justify-content:center}
.reg b{font-size:27px;font-weight:800;line-height:1.15}
.reg span{font-size:19px;font-weight:500;color:#6b665c}
.st{left:452px;width:190px;font-size:17px;font-weight:600;line-height:1.38;color:#2c2a26;display:block;padding-top:9px}
.d{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px;vertical-align:1px}
.gr{background:#3fa34d}.fi{background:#ef6c2c}.wa{background:#2f7fd8}
.bar{left:650px;width:450px}
.b{height:34px;border-radius:2px}
.n{font-family:"Anton";font-size:36px;margin-left:12px}
.rg{position:absolute;right:12px;font-size:16px;font-weight:600;color:#8b867c}
.tag{font-size:13px;font-weight:800;letter-spacing:1.5px;padding:4px 8px;margin-left:10px;border-radius:3px}
.tag.red{background:#ef3b2c;color:#fff}.tag.gray{background:#9aa0a6;color:#fff}.tag.soon{background:#1b1b1b;color:#fff}
.fut .gen,.fut .yr,.fut .reg b{color:#8b867c}
.foot{position:absolute;left:48px;bottom:24px;font-size:14px;color:#8b867c;width:930px;line-height:1.35}
.wm{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}
.note{position:absolute;left:48px;top:1366px;width:1104px;font-size:20px;font-weight:600;color:#3a3833}
.note b{color:#ef3b2c}'''
body=('<div class="eyebrow">POKÉMON 30TH ANNIVERSARY</div><div class="pill">1996–2027</div>'
 +'<h1>30 Years, <em>1,029 Pokémon</em><br>One Generation at a Time</h1>'
 +'<div class="sub">Every generation added a new region, three starters and a new chunk of the Pokédex. <b>Gen V</b> added the most. <b>Gen VI</b> added less than half as many.</div>'
 +'<div class="hd" style="left:62px">GEN</div><div class="hd" style="left:152px">YEAR</div><div class="hd" style="left:246px">REGION · DEBUT GAMES</div><div class="hd" style="left:500px">STARTERS</div><div class="hd" style="left:698px">NEW POKÉMON</div><div class="hd" style="right:60px">DEX #</div>'
 +'<div class="line"></div>'+rows
 +'<div class="note">Average new Pokémon per finished generation: <b>114</b> · Gen I alone still holds 15% of the whole Pokédex</div>'
 +'<div class="foot">Sources: Bulbapedia, "Generation" (new/total Pokémon per generation); The Pokémon Company press release, Feb 27, 2026 (Pokémon Winds &amp; Waves, 2027, starters Browt, Pombon, Gecqua). Year = first Japanese release of the debut games. Gen X count = species revealed so far.</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/pokegens.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=1
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "src/pokegens.html").as_uri()],check=True,capture_output=True)
print(out)
