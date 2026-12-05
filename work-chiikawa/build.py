from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
rows=[(1,"Demon Slayer: Mugen Train",2020,40.75),(2,"Demon Slayer: Infinity Castle Pt. 1",2025,40.36),
(3,"Spirited Away",2001,31.68),(4,"Titanic",1997,27.77),(5,"Frozen",2014,25.50),(6,"Your Name.",2016,25.17),
(7,"Princess Mononoke",1997,21.46),(8,"Kokuho",2025,20.90),(9,"One Piece Film Red",2022,20.34),
(10,"Harry Potter: Sorcerer's Stone",2001,20.30),(11,"Howl's Moving Castle",2004,19.60),
(12,"Chiikawa the Movie",2026,19.20),(13,"Bayside Shakedown 2",2003,17.35),
(14,"Harry Potter: Chamber of Secrets",2002,17.30),(15,"The First Slam Dunk",2022,16.67)]
MAXW=490; MAXV=41.0
def bar(r,name,yr,v,hl=False,ts=False):
    w=v/MAXV*MAXW
    cls="row hl" if hl else ("row ts" if ts else "row")
    note=""
    if hl: note='<div class="callout">¥0.4B behind Howl\'s &middot; ¥1.1B behind One Piece Film Red</div>'
    return f'<div class="{cls}"><div class="rk">{r}</div><div class="nm">{name} <span class="yr">{yr}</span></div><div class="track"><div class="b" style="width:{w:.1f}px"></div><div class="v">¥{v:.1f}B</div>{note}</div></div>'
body="".join(bar(*r,hl=(r[0]==12)) for r in rows)
body+='<div class="gap">&middot; &middot; &middot;</div>'+bar(34,"Toy Story 5",2026,13.04,ts=True)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;background:#fffaf6;font-family:Inter,"Noto Sans",sans-serif;color:#1f2937;position:relative}}
.wrap{{padding:56px 60px 0 60px}}
.kick{{font-size:19px;font-weight:700;letter-spacing:2.5px;color:#d9578a}}
h1{{font-size:50px;line-height:1.08;font-weight:800;letter-spacing:-1.2px;margin-top:14px}}
h1 em{{font-style:normal;color:#d9578a}}
.sub{{font-size:22px;color:#4b5563;margin-top:14px;line-height:1.35}}
.sec{{font-size:17px;font-weight:700;letter-spacing:1.6px;color:#6b7280;margin:34px 0 12px}}
.row{{display:flex;align-items:center;height:34px}}
.rk{{width:34px;font-size:17px;font-weight:700;color:#9ca3af;text-align:right;padding-right:12px}}
.nm{{width:340px;font-size:18px;font-weight:500;white-space:nowrap;overflow:hidden}}
.yr{{color:#9ca3af;font-weight:400;font-size:15px;margin-left:4px}}
.track{{flex:1;display:flex;align-items:center;position:relative}}
.b{{height:20px;background:#d5dae2;border-radius:3px}}
.v{{font-size:16px;font-weight:600;color:#6b7280;margin-left:10px;white-space:nowrap}}
.row.hl{{background:#fde7ef;border-radius:8px;height:42px;margin:3px 0}}
.row.hl .rk,.row.hl .nm{{color:#b83268;font-weight:800}} .row.hl .yr{{color:#d9578a}}
.row.hl .b{{background:#e8669a;height:24px}} .row.hl .v{{color:#b83268;font-weight:800;font-size:18px}}
.callout{{position:absolute;left:0;top:30px;font-size:14px;color:#b83268;font-weight:600;white-space:nowrap;display:none}}
.row.ts .b{{background:#9cc3e6}} .row.ts .v{{color:#3b7bb8}} .row.ts .nm{{color:#3b7bb8;font-weight:700}} .row.ts .rk{{color:#3b7bb8}}
.gap{{padding-left:46px;color:#c0c6cf;font-size:18px;height:22px;line-height:18px;letter-spacing:3px}}
.gapnote{{font-size:15px;color:#b83268;font-weight:600;margin:8px 0 0 46px}}
.cards{{display:flex;gap:24px;margin-top:30px}}
.card{{flex:1;background:#fff;border:1.5px solid #f1dbe4;border-radius:16px;padding:20px 22px}}
.ct{{font-size:16px;font-weight:800;letter-spacing:1.8px;color:#6b7280}}
.big{{font-size:30px;font-weight:800;margin-top:6px;letter-spacing:-.5px}}
.big span{{color:#d9578a}}
.m{{display:flex;align-items:center;margin-top:12px;font-size:16px}}
.m .l{{width:96px;color:#4b5563;font-weight:600}}
.m .bb{{height:16px;border-radius:3px}}
.m .n{{margin-left:8px;font-weight:700;white-space:nowrap}}
.pk{{background:#e8669a}} .bl{{background:#9cc3e6}}
.small{{font-size:15px;color:#6b7280;margin-top:12px;line-height:1.35}}
.foot{{position:absolute;left:60px;bottom:28px;width:800px;font-size:13px;line-height:1.45;color:#9ca3af}}
.wm{{position:absolute;right:48px;bottom:28px;font-size:18px;color:#6b7280;font-weight:600}}
</style></head><body><div class="wrap">
<div class="kick">BOX OFFICE &middot; JAPAN + KOREA &middot; 2026</div>
<h1>Chiikawa outsold <em>Toy Story 5</em><br>in Japan <em>and</em> Korea</h1>
<div class="sub">The tiny creature that started as posts on X is now<br>Japan's No.12 movie of all time &mdash; and still in theaters.</div>
<div class="sec">JAPAN'S ALL-TIME BOX OFFICE &middot; DOMESTIC GROSS (¥ BILLION)</div>
{body}
<div class="gapnote">Chiikawa sits ¥0.4B behind Howl's (#11) and ¥1.1B behind One Piece Film Red (#9)</div>
<div class="cards">
 <div class="card"><div class="ct">JAPAN</div><div class="big"><span>+47%</span> more box office</div>
  <div class="m"><div class="l">Chiikawa</div><div class="bb pk" style="width:200px"></div><div class="n">¥19.2B &middot; 13.15M</div></div>
  <div class="m"><div class="l">Toy Story 5</div><div class="bb bl" style="width:136px"></div><div class="n">¥13.0B &middot; 9.38M</div></div>
  <div class="small">Gross &middot; tickets sold. Toy Story 5 had the biggest<br>opening ever for a foreign film in Japan.</div></div>
 <div class="card"><div class="ct">SOUTH KOREA</div><div class="big"><span>#1</span> animated film of 2026</div>
  <div class="m"><div class="l">Chiikawa</div><div class="bb pk" style="width:200px"></div><div class="n">3.18M</div></div>
  <div class="m"><div class="l">Toy Story 5</div><div class="bb bl" style="width:185px"></div><div class="n">2.94M</div></div>
  <div class="small">Tickets sold. Chiikawa is No.8 among all<br>films in Korea this year.</div></div>
</div></div>
<div class="foot">Sources: Kogyo Tsushinsha all-time list via Wikipedia JP (Nov 23) &amp; Oricon (Chiikawa ¥19.2B / 13.15M as of Nov 29); Toy Story 5 via Oricon, Cinema Today, Mubiran; Korea KOBIS admissions via Allpick / Movierank (Dec 2) &amp; Korea Herald. Nominal yen, not inflation-adjusted. ¥1B = 10 oku yen.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open("chart.html","w").write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1080,1350","--virtual-time-budget=3000",f"--screenshot={ROOT}/work-chiikawa/preview.png",(ROOT / "work-chiikawa/chart.html").as_uri()],check=True,capture_output=True)
