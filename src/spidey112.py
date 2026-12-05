from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess, os
W,H=1200,1500
BG="#0f1424"; INK="#f4f5f8"; SUB="#aab1c3"; MUT="#6f7890"; GRID="#252c42"
C={"MCU":"#e8343f","Raimi":"#3f7be0","Amazing":"#34b07a","Verse":"#b04de0"}
F=[("Brand New Day",2026,2524.0,"MCU"),("No Way Home",2021,1921.2,"MCU"),("Far From Home",2019,1137.1,"MCU"),("Spider-Man 3",2007,896.3,"Raimi"),("Homecoming",2017,883.8,"MCU"),("Spider-Man",2002,823.9,"Raimi"),("Spider-Man 2",2004,797.0,"Raimi"),("The Amazing Spider-Man",2012,758.6,"Amazing"),("The Amazing Spider-Man 2",2014,709.7,"Amazing"),("Across the Spider-Verse",2023,690.8,"Verse"),("Into the Spider-Verse",2018,376.2,"Verse")]
MX=2600; BW=560
def fm(v): return "$"+(f"{v/1000:.2f}B" if v>=1000 else f"{v:.0f}M")
rows=""
for i,(t,y,v,e) in enumerate(F,1):
    w=BW*v/MX
    rows+=f'<div class="r"><span class="rk">{i}</span><span class="nm">{t} <em>{y}</em></span><span class="bw"><i style="width:{w:.0f}px;background:{C[e]}"></i><b>{fm(v)}</b></span></div>'
rows+=f'<div class="r ghost"><span class="rk">?</span><span class="nm">Beyond the Spider-Verse <em>2027</em></span><span class="bw"><i style="width:{BW*690.8/MX:.0f}px"></i><b>beat $691M?</b></span></div>'
eq=(f'<div class="eq"><div class="side"><div class="lab">BRAND NEW DAY (2026)</div><div class="bar"><span style="width:{BW*2524/MX:.0f}px;background:{C["MCU"]}">$2.524B</span></div></div>'
 f'<div class="side"><div class="lab">SPIDER-MAN + SPIDER-MAN 2 + SPIDER-MAN 3 (2002–07)</div><div class="bar">'
 +''.join(f'<span style="width:{BW*v/MX:.0f}px;background:{c}">{fm(v)}</span>' for v,c in [(823.9,"#3f7be0"),(797.0,"#5a90ea"),(896.3,"#2d63c4")])
 +'</div></div><div class="diff"><b>+$6.7M</b> one movie vs. three</div></div>')
eras=[("Tom Holland","4 films",6466.1,"MCU"),("Tobey Maguire","3 films",2517.2,"Raimi"),("Andrew Garfield","2 films",1468.3,"Amazing"),("Spider-Verse","2 films",1067.0,"Verse")]
cards="".join(f'<div class="cd" style="border-top-color:{C[e]}"><div class="ct">{n}</div><div class="cv">{fm(v)}</div><div class="cs">{k}</div></div>' for n,k,v,e in eras)
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;background:{BG};font-family:Inter,'Noto Sans',sans-serif;color:{INK};position:relative;overflow:hidden}}
.k{{position:absolute;left:70px;top:56px;font-size:19px;font-weight:800;letter-spacing:.14em;color:#ff5a64}}
.h{{position:absolute;left:68px;top:90px;width:1080px;font-size:50px;line-height:1.1;font-weight:900;letter-spacing:-.02em}}
.s{{position:absolute;left:70px;top:212px;width:1060px;font-size:21px;line-height:1.4;color:{SUB}}}
.eq{{position:absolute;left:70px;top:282px;width:1060px;background:#161d33;border:1px solid {GRID};border-radius:18px;padding:22px 28px 20px}}
.lab{{font-size:15px;font-weight:800;letter-spacing:.1em;color:{SUB};margin-bottom:8px}}.side{{margin-bottom:16px}}
.bar{{display:flex;gap:3px;height:52px}}.bar span{{display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:900;border-radius:6px;color:#fff}}
.diff{{position:absolute;right:28px;top:52px;width:230px;text-align:right;font-size:18px;color:{SUB};line-height:1.3}}.diff b{{display:block;font-size:40px;color:#fff;font-weight:900}}
.tb{{position:absolute;left:70px;top:560px;width:1060px}}
.th{{font-size:15px;font-weight:800;letter-spacing:.12em;color:{MUT};margin-bottom:6px;display:flex;justify-content:space-between}}
.r{{display:flex;align-items:center;height:46px;border-bottom:1px solid {GRID}}}
.rk{{width:40px;font-size:18px;font-weight:800;color:{MUT}}}.nm{{width:350px;flex:none;font-size:20px;font-weight:700}}.nm em{{font-style:normal;font-weight:500;color:{MUT};font-size:17px;margin-left:6px}}
.bw{{display:flex;align-items:center;flex:1}}.bw i{{display:block;height:26px;border-radius:4px}}.bw b{{margin-left:12px;font-size:19px;font-weight:900}}
.ghost .nm,.ghost .rk{{color:#c99be6}}.ghost i{{background:transparent;border:2px dashed #b04de0}}.ghost b{{color:#c99be6;font-weight:700}}
.lg{{display:flex;gap:20px;font-size:15px;color:{SUB};font-weight:600;letter-spacing:0}}.lg i{{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px}}
.cards{{position:absolute;left:70px;top:1180px;width:1060px;display:flex;gap:16px}}
.cd{{flex:1;background:#161d33;border:1px solid {GRID};border-top:4px solid;border-radius:14px;padding:16px 18px}}
.ct{{font-size:16px;font-weight:800;color:{SUB}}}.cv{{font-size:34px;font-weight:900;margin:4px 0 2px}}.cs{{font-size:15px;color:{MUT}}}
.ctl{{position:absolute;left:70px;top:1150px;font-size:15px;font-weight:800;letter-spacing:.12em;color:{MUT}}}
.foot{{position:absolute;left:70px;bottom:34px;width:1000px;font-size:12.5px;line-height:1.45;color:{MUT}}}
.wm{{position:absolute;right:26px;bottom:14px;font-size:12.6px;color:#596179;font-weight:600}}"""
lg="".join(f'<span><i style="background:{C[k]}"></i>{n}</span>' for k,n in [("MCU","Holland / MCU"),("Raimi","Raimi"),("Amazing","Amazing"),("Verse","Spider-Verse")])
body=('<div class="k">SPIDER-MAN AT THE BOX OFFICE · ALL 11 MOVIES</div>'
 +'<div class="h">Brand New Day out-grossed the entire<br>Raimi trilogy. Combined.</div>'
 +'<div class="s">Worldwide gross, not adjusted for inflation. Next up: Beyond the Spider-Verse, June 18, 2027.</div>'
 +eq
 +f'<div class="tb"><div class="th"><span>WORLDWIDE GROSS, RANKED</span><span class="lg">{lg}</span></div>{rows}</div>'
 +'<div class="ctl">BY SPIDER-MAN ERA</div><div class="cards">'+cards+'</div>'
 +'<div class="foot">Live-action Sony/Marvel Spider-Man films and the animated Spider-Verse films; Venom and other spin-offs excluded. Figures from The Numbers as of Dec 5, 2026 (re-releases included). Box Office Mojo totals differ slightly (Brand New Day $2.524B vs. Raimi trilogy ~$2.49B), but Brand New Day beats the trilogy on both. Release date: Marvel.com (Dec 4, 2026).</div>'
 +'<div class="wm">@n3wyork_kim</div>')
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "src/spidey112.html"),"w").write(html)
out=os.environ.get("OUT")
if not out:
    n=110
    while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
    out=f"{ROOT}/infographic-{n}.png"
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000","--screenshot="+out,(ROOT / "src/spidey112.html").as_uri()],check=True,capture_output=True)
print("OUT="+out)
