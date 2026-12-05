from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
import subprocess
RED="#DC2626"; SLATE="#94a3b8"; SLATED="#64748b"
# Jan-Nov 2026 cumulative new registrations, Carisyou Data Research Institute (via Korea Herald, 2026-12-03)
CUM=[("Tesla Model Y","Tesla",90499),("Kia Sorento","Kia",89403),("Hyundai Grandeur","Hyundai",74938),
     ("Kia Sportage","Kia",60620),("Kia Carnival","Kia",57958)]
# November 2026 only, Carisyou (Model Y 11,866 + domestic top 10 as published; Santa Fe is 11th overall)
NOV=[("Tesla Model Y","Tesla",11866),("Hyundai Avante","Hyundai",7926),("Kia Sportage","Kia",7003),("Kia Sorento","Kia",6740),
     ("Kia Seltos","Kia",6275),("Hyundai Tucson","Hyundai",6223),("Kia Ray","Kia",5800),("Kia Carnival","Kia",5529),
     ("Hyundai Sonata","Hyundai",4975),("Hyundai Grandeur","Hyundai",4744)]
assert CUM[0][2]-CUM[1][2]==1096 and NOV[0][2]-NOV[1][2]==3940
assert sum(1 for n in NOV if n[1] in("Kia","Hyundai"))==9
BX=330
def rows(data,top,rh,bh,bw,fs_name,fs_val,hero=True):
    h="";m=data[0][2]
    for i,(n,b,v) in enumerate(data):
        y=top+i*rh; w=v/m*bw; red=(b=="Tesla"); c=RED if red else SLATE
        nm=n.split(" ",1)
        h+=f'<div class="r" style="top:{y}px;height:{rh}px"><div class="k" style="font-size:{fs_val*0.7:.0f}px;line-height:{rh}px;color:{RED if red else "#8b867c"}">{i+1}</div>'
        h+=f'<div class="n" style="line-height:{rh}px;font-size:{fs_name}px"><span class="br" style="color:{RED if red else "#6b7a90"}">{nm[0]}</span> <b style="color:{RED if red else "#17171a"}">{nm[1]}</b></div>'
        h+=f'<div class="b" style="top:{(rh-bh)/2}px;height:{bh}px;width:{w:.1f}px;background:{c}"></div>'
        h+=f'<div class="v" style="left:{BX+w+12:.1f}px;line-height:{rh}px;font-size:{fs_val}px;color:{RED if red else SLATED}">{v:,}</div>'
        if red and hero and data is CUM:
            h+=f'<div class="badge" style="left:{BX+w+12+150:.1f}px;top:{(rh-38)/2}px">+1,096 ahead of #2</div>'
        if red and data is NOV:
            h+=f'<div class="badge s" style="left:{BX+w+12+100:.1f}px;top:{(rh-30)/2}px">+3,940 vs top domestic</div>'
        h+='</div>'
    return h
css=f'''*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:1500px;background:#f5f2ec;font-family:"Inter Tight","Inter",sans-serif;color:#17171a;overflow:hidden;position:relative}}
.eyebrow{{position:absolute;left:48px;top:44px;font-weight:800;font-size:20px;letter-spacing:3px;color:#6b6760}}
h1{{position:absolute;left:46px;top:78px;font-family:"Anton";font-weight:400;font-size:84px;line-height:1.06;text-transform:uppercase;white-space:nowrap}}
h1 .t{{color:{RED}}}
.sub{{position:absolute;left:48px;top:262px;width:1104px;font-size:26px;font-weight:500;color:#3a3833;line-height:1.3}}
.chips{{position:absolute;left:48px;top:322px;width:1104px;height:104px}}
.chip{{position:absolute;top:0;height:104px;border-radius:10px;background:#fffdf8;border:1.5px solid #ddd6c9;padding:12px 18px}}
.chip b{{display:block;font-family:"Anton";font-weight:400;font-size:50px;line-height:1.05;color:#17171a}}
.chip span{{display:block;font-size:14px;font-weight:700;color:#55524c;line-height:1.25;margin-top:4px}}
.chip.red{{background:{RED};border-color:{RED}}} .chip.red b,.chip.red span{{color:#fff}}
.hd{{position:absolute;left:48px;width:1104px;border-bottom:3px solid #17171a;height:34px;font-size:16px;font-weight:800;letter-spacing:2.5px;color:#6b6760}}
.hd span{{position:absolute;bottom:7px}} .hd em{{font-style:normal;color:#8b867c;font-weight:700;letter-spacing:1.5px}}
.r{{position:absolute;left:48px;width:1104px;border-bottom:1px solid #e3ddd0}}
.k{{position:absolute;left:4px;top:0;width:36px;font-family:"Anton"}}
.n{{position:absolute;left:46px;top:0;width:278px;white-space:nowrap;font-weight:800}}
.n .br{{font-weight:700;font-size:0.72em;letter-spacing:.5px;text-transform:uppercase;margin-right:2px}}
.b{{position:absolute;left:{BX}px;border-radius:3px}}
.v{{position:absolute;top:0;font-family:"Inter Tight";font-weight:800;white-space:nowrap}}
.badge{{position:absolute;background:{RED};color:#fff;font-weight:800;font-size:18px;height:38px;line-height:38px;padding:0 14px;border-radius:19px;white-space:nowrap}}
.badge.s{{font-size:15px;height:30px;line-height:30px;border-radius:15px;padding:0 12px}}
.foot{{position:absolute;left:48px;bottom:24px;font-size:12.6px;color:#8b867c;width:960px;line-height:1.4}}
.wm{{position:absolute;right:48px;bottom:24px;font-size:12.6px;color:#8b867c;font-weight:600}}'''
body='<div class="eyebrow">SOUTH KOREA · NEW CAR REGISTRATIONS · 2026</div>'
body+='<h1><span class="t">Tesla</span> Just <span class="t">Beat</span> Hyundai &amp; Kia<br>in Their Own Backyard</h1>'
body+="<div class=\"sub\">South Korea's best-selling passenger cars, Jan–Nov 2026 (new registrations)</div>"
body+='''<div class="chips">
<div class="chip red" style="left:0;width:352px"><b>90,499</b><span>Model Y, Jan–Nov · No.1 overall</span></div>
<div class="chip" style="left:376px;width:352px"><b>12,706</b><span>Tesla Korea, Nov · No.1 import brand</span></div>
<div class="chip" style="left:752px;width:352px"><b>9 of 10</b><span>of November's top cars are Hyundai or Kia</span></div>
</div>'''
body+='<div class="hd" style="top:446px"><span style="left:0">JAN–NOV 2026 · TOP 5 MODELS</span><span style="right:0"><em>NEW REGISTRATIONS</em></span></div>'
body+=rows(CUM,486,92,56,430,30,38)
body+='<div class="hd" style="top:972px"><span style="left:0">NOVEMBER ALONE · TOP 10 MODELS</span><span style="right:0"><em>NEW REGISTRATIONS</em></span></div>'
body+=rows(NOV,1012,36,22,400,20,21)
body+='<div class="foot">Slate bars = Hyundai and Kia (no Genesis model made either list). Source: Carisyou Data Research Institute new-registration data, released Dec 3, 2026, as reported by The Korea Herald (Jan–Nov and November). Carisyou has published Jan–Nov totals for the top five models only, so ranks 6–10 are not shown. Registrations, not manufacturer sales: Kia reports 88,596 domestic Sorento sales, KAIDA counts 90,497 Model Y. Tesla Korea 12,706 (November) and No.1 import brand: KAIDA. November panel: Model Y plus the ten domestic models Carisyou ranked (Santa Fe 11th, 4,660 not shown).</div>'
body+='<div class="wm">@n3wyork_kim</div>'
html='<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>'
open(str(ROOT / "korea_model_y.html"),"w").write(html)
out=str(ROOT / "infographic-korea-model-y.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1500","--virtual-time-budget=3000","--screenshot="+out,(ROOT / "korea_model_y.html").as_uri()],check=True,capture_output=True)
print(out)
