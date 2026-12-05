from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import pandas as pd, subprocess, json
INK="#0f172a"; SUB="#475569"; MUTE="#6b7280"; LINE="#e2e8f0"
BLUE="#1d5fd1"; RED="#e0344b"; GREEN="#15803d"; GREY="#94a3b8"
# --- game margins (PHI), verified bref + ESPN
games=[("NYK",6),("CLE",8),("MIL",11),("DET",-13),("IND",5),("NYK",5),("CHA",5),("CHI",19),("DET",6),("CLE",-24),
("CHI",6),("BOS",-22),("TOR",11),("IND",7),("BKN",12),("ORL",5),("MIL",3),("POR",-17),("MIA",7),("IND",24),("HOU",-38),("MEM",6),("DEN",16)]
assert len(games)==23 and sum(m for _,m in games)==48
W,H=960,330; top=20; zero=top+ (30/70)*260  # range +30..-40 over 260px
def y(v): return zero - v*(260/70)
PL=40; bw=(W-PL)/23
s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
for g in (20,10,-10,-20,-30):
    s.append(f'<line x1="{PL}" x2="{W}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{LINE}" stroke-width="1"/>')
    s.append(f'<text x="0" y="{y(g)+4:.1f}" text-anchor="start" font-size="13" fill="{MUTE}">{g:+d}</text>')
for i,(o,m) in enumerate(games):
    x=PL+i*bw+5; c=BLUE if m>0 else RED
    y0=min(y(m),zero); h=abs(y(m)-zero)
    s.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw-10:.1f}" height="{h:.1f}" rx="4" fill="{c}"/>')
    ty=y(m)-8 if m>0 else y(m)+20
    s.append(f'<text x="{x+(bw-10)/2:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{c}">{m:+d}</text>')
    s.append(f'<text x="{x+(bw-10)/2:.1f}" y="{H-4}" text-anchor="middle" font-size="12" fill="{SUB}">{o}</text>')
s.append(f'<line x1="0" x2="{W}" y1="{zero:.1f}" y2="{zero:.1f}" stroke="{INK}" stroke-width="1.5"/>')
s.append('</svg>'); svg1="".join(s)
# --- East dumbbell
df=pd.read_csv('east.csv')
ab={'NY':'NYK','WSH':'WAS'}
df['lab']=df.ab.map(lambda a:ab.get(a,a))
df=df.sort_values(['W','L'],ascending=[False,True]).reset_index(drop=True)
RW=34; W2=960; L0=170; R0=820
def xv(v): return L0+(v-4)/(19-4)*(R0-L0)
H2=60+RW*len(df)
s=[f'<svg width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}" xmlns="http://www.w3.org/2000/svg">']
for t in range(4,20,2):
    s.append(f'<line x1="{xv(t):.1f}" x2="{xv(t):.1f}" y1="30" y2="{H2-8}" stroke="{LINE}"/>')
    s.append(f'<text x="{xv(t):.1f}" y="20" text-anchor="middle" font-size="13" fill="{MUTE}">{t}</text>')
s.append(f'<text x="{R0+70}" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="{MUTE}">GAP</text>')
for i,r in df.iterrows():
    yy=48+i*RW; hl=r.ab=='PHI'
    if hl: s.append(f'<rect x="0" y="{yy-16}" width="{W2}" height="32" rx="8" fill="#eef4ff"/>')
    name=f'{r.lab}  {r.W}-{r.L}'
    s.append(f'<text x="8" y="{yy+5}" font-size="17" font-weight="{800 if hl else 600}" fill="{INK}">{r.lab}</text>')
    s.append(f'<text x="72" y="{yy+5}" font-size="16" fill="{SUB}">{int(r.W)}-{int(r.L)}</text>')
    gap=round(r.W-r.expW,1); c=BLUE if gap>=1 else (RED if gap<=-1 else GREY)
    s.append(f'<line x1="{xv(r.expW):.1f}" x2="{xv(r.W):.1f}" y1="{yy}" y2="{yy}" stroke="{c}" stroke-width="{6 if hl else 4}" stroke-linecap="round" opacity="0.55"/>')
    s.append(f'<circle cx="{xv(r.expW):.1f}" cy="{yy}" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.append(f'<circle cx="{xv(r.W):.1f}" cy="{yy}" r="8" fill="{c if abs(gap)>=1 else INK}"/>')
    s.append(f'<text x="{R0+70}" y="{yy+6}" text-anchor="middle" font-size="17" font-weight="800" fill="{c}">{gap:+.1f}</text>')
s.append('</svg>'); svg2="".join(s)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1680px;background:#fff;font-family:Inter,"Helvetica Neue",Arial,"Noto Sans",sans-serif;color:{INK};position:relative}}
.wrap{{padding:54px 60px 0}}
.kick{{font-size:17px;font-weight:800;letter-spacing:.12em;color:{BLUE};text-transform:uppercase}}
h1{{font-size:54px;line-height:1.08;font-weight:900;letter-spacing:-.02em;margin-top:12px}}
h1 span{{color:{RED}}}
.dek{{font-size:21px;color:{SUB};margin-top:14px;line-height:1.4}}
.chips{{display:flex;gap:14px;margin-top:28px}}
.chip{{flex:1;border:1.5px solid {LINE};border-radius:14px;padding:14px 16px}}
.chip b{{display:block;font-size:30px;font-weight:900}}
.chip i{{font-style:normal;font-size:15px;color:{SUB};line-height:1.35;display:block;margin-top:4px}}
.sec{{margin-top:34px;font-size:22px;font-weight:800}}
.sec small{{font-weight:500;font-size:16px;color:{SUB};margin-left:8px}}
.leg{{font-size:15px;color:{SUB};margin:8px 0 10px}}
.dot{{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:-1px;margin-right:6px}}
.foot{{position:absolute;left:60px;bottom:30px;font-size:13px;color:{MUTE};line-height:1.5;width:820px}}
.wm{{position:absolute;right:48px;bottom:32px;font-size:18px;font-weight:600;color:{MUTE}}}
</style></head><body><div class="wrap">
<div class="kick">NBA · Eastern Conference · through Dec 2, 2026</div>
<h1>The Sixers are 18-5.<br>They've played like a <span>13-10</span> team.</h1>
<div class="dek">Philly has outscored opponents by just 48 points all season (+2.1 a game).<br>That's 5th-best in the East, behind four teams with worse records.</div>
<div class="chips">
<div class="chip"><b style="color:{BLUE}">+9.0</b><i>average margin<br>in their 18 wins</i></div>
<div class="chip"><b style="color:{RED}">−22.8</b><i>average margin in their<br>5 losses (all by 13+)</i></div>
<div class="chip"><b>9 of 18</b><i>wins decided by<br>6 points or fewer</i></div>
<div class="chip"><b>13-0</b><i>in clutch games,<br>still unbeaten (ESPN)</i></div>
</div>
<div class="sec">Every Sixers game, final margin <small>in order, Oct 20 → Dec 2</small></div>
<div class="leg"><span class="dot" style="background:{BLUE};border-radius:3px"></span>Win &nbsp;&nbsp;<span class="dot" style="background:{RED};border-radius:3px"></span>Loss</div>
{svg1}
<div class="sec">Actual wins vs. wins their point differential predicts <small>East, by record</small></div>
<div class="leg"><span class="dot" style="background:{INK}"></span>Actual wins &nbsp;&nbsp;<span class="dot" style="border:2px solid {INK};background:#fff"></span>Expected wins &nbsp;&nbsp;·&nbsp;&nbsp;gap = actual − expected</div>
{svg2}
</div>
<div class="foot">Expected wins: Pythagorean formula (points scored¹⁴ ÷ (scored¹⁴ + allowed¹⁴)) × games played. Records and points through all Dec 2, 2026 (ET) games.<br>Sources: Basketball-Reference, ESPN scores &amp; standings (cross-checked). Clutch record per ESPN Insights (score within 5, last 5 min).</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open('chart.html','w').write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1080,1680","--virtual-time-budget=3000",f"--screenshot={ROOT}/work-nba-clutch/preview.png",(ROOT / "work-nba-clutch/chart.html").as_uri()],check=True,capture_output=True)
print(df[['lab','W','L','expW']].round(1).to_string())
