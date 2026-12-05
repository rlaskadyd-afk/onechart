from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess
W,H=1200,2330
BLUE="#2f5bd3"; RED="#e31937"; INK="#121417"; GREY="#4b5563"; LG="#9ca3af"; LINE="#e5e2da"; AMB="#b7791f"

def bar_row(y,label,sub,pct,val,color,note=None,maxw=640,x0=400):
    w=pct/100*maxw
    s=f'<div class="lab" style="top:{y}px"><b>{label}</b><span>{sub}</span></div>'
    s+=f'<div class="bar" style="top:{y+4}px;left:{x0}px;width:{w:.1f}px;background:{color}"></div>'
    s+=f'<div class="val" style="top:{y+2}px;left:{x0+w+12:.1f}px;color:{color}">{val}</div>'
    return s

html=[]
html.append(f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;background:#f7f6f2;font-family:Inter,'Noto Sans',sans-serif;color:{INK};position:relative;overflow:hidden}}
.abs{{position:absolute}}
.k{{position:absolute;left:70px;top:56px;font-size:20px;font-weight:800;letter-spacing:.14em;color:{RED}}}
.h{{position:absolute;left:68px;top:90px;width:1080px;font-size:56px;line-height:1.07;font-weight:900;letter-spacing:-.02em}}
.s{{position:absolute;left:70px;top:222px;width:1060px;font-size:22px;line-height:1.4;color:{GREY}}}
.pt{{position:absolute;left:70px;font-size:16px;font-weight:800;letter-spacing:.13em;color:{LG}}}
.tag{{position:absolute;font-size:14px;font-weight:800;letter-spacing:.1em;padding:5px 10px;border-radius:6px;color:#fff}}
.tx{{background:{BLUE}}} .tp{{background:{AMB}}}
.ph{{position:absolute;left:70px;width:1060px;font-size:30px;font-weight:900;letter-spacing:-.01em}}
.psrc{{position:absolute;left:70px;width:1060px;font-size:17px;color:{GREY};line-height:1.35}}
.lab{{position:absolute;left:70px;width:320px;font-size:22px;line-height:1.15}}
.lab b{{display:block;font-weight:800}} .lab span{{display:block;font-size:16px;color:{GREY};margin-top:2px}}
.bar{{position:absolute;height:34px;border-radius:5px}}
.val{{position:absolute;font-size:28px;font-weight:900;line-height:38px;white-space:nowrap}}
.note{{position:absolute;font-size:18px;line-height:1.38;color:{GREY}}}
.note b{{color:{INK}}}
.card{{position:absolute;background:#fff;border:1px solid {LINE};border-radius:16px;padding:18px 22px}}
.big{{font-size:44px;font-weight:900;line-height:1;letter-spacing:-.02em}}
.cap{{font-size:17.5px;line-height:1.35;color:{GREY};margin-top:6px}} .cap b{{color:{INK}}}
.sep{{position:absolute;left:70px;width:1060px;height:1px;background:{LINE}}}
.chip{{position:absolute;background:#fff;border:1.5px solid {LINE};border-radius:14px;padding:14px 18px;width:340px;height:132px}}
.chip .n{{font-size:15px;font-weight:800;letter-spacing:.1em;color:{LG}}}
.chip .t{{font-size:23px;font-weight:900;line-height:1.12;margin:4px 0 6px}}
.chip .d{{font-size:17px;line-height:1.3;color:{GREY}}}
.foot{{position:absolute;left:70px;bottom:40px;width:1000px;font-size:12.5px;line-height:1.45;color:{LG}}}
.wm{{position:absolute;right:26px;bottom:14px;font-size:12.6px;color:#b3b0a8;font-weight:600}}
</style></head><body>
<div class="k">THE LIFECYCLE OF AN X ACCOUNT</div>
<div class="h">Most accounts go quiet.<br>A small group writes almost everything.</div>
<div class="s">From signup to “still posting daily,” here is where people really drop off. Blue tags are measured on Twitter/X accounts. The amber tag is a proxy from average apps.</div>
''')

# ---- Panel 1 funnel
y0=300
html.append(f'<div class="sep" style="top:{y0-18}px"></div>')
html.append(f'<div class="pt" style="top:{y0}px">1 · SIGNUP TO SILENCE</div><div class="tag tx" style="left:325px;top:{y0-4}px">X DATA</div>')
html.append(f'<div class="ph" style="top:{y0+30}px">Of 974M Twitter accounts, 44% never posted once.</div>')
rows=[("Signed up","974M accounts",100,"974M",INK),
      ("Posted at least once","542M accounts",56,"56%",BLUE),
      ("Posted more than 10 times","derived*",26,"26%*",BLUE),
      ("Posted 100+ times","lifetime",13,"13%",BLUE),
      ("Posted in the last 30 days","126M accounts",13,"13%",RED)]
ry=y0+92
for i,(a,b,p,v,c) in enumerate(rows):
    html.append(bar_row(ry+i*56,a,b,p,v,c))
# callout for the drop
html.append(f'<div class="note" style="left:740px;top:{ry+2*56-4}px;width:390px"><b>44%</b> never sent a single post. <b>30%</b> sent only 1 to 10, ever.</div>')
html.append(f'<div class="psrc" style="top:{ry+5*56+6}px">Twopcharts count, April 2014 (via The Register, Tech Monitor, PCMag). It counts posting, not logins: Twitter itself reported 241M monthly actives then. *Derived: 100% − 44% never − 30% with 1 to 10 posts.</div>')

# ---- Panel 2
y1=y0+440
html.append(f'<div class="sep" style="top:{y1-18}px"></div>')
html.append(f'<div class="pt" style="top:{y1}px">2 · THE FIRST 30 DAYS, AND TWO YEARS LATER</div>')
html.append(f'<div class="ph" style="top:{y1+30}px">“Quit after 30 days” is the normal ending.</div>')
# line chart (proxy) left
cx0,cx1=110,640; cy0,cy1=y1+420,y1+130   # y bottom (0%), top (100%)
def X(d): return cx0+(cx1-cx0)*d/30
def Y(p): return cy0-(cy0-cy1)*p/100
pts=[(0,100),(1,28.29),(7,17.86),(30,7.88)]
svg=f'<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">'
for p in (0,25,50,75,100):
    svg+=f'<line x1="{cx0}" y1="{Y(p)}" x2="{cx1}" y2="{Y(p)}" stroke="{LINE}" stroke-width="1.2"/><text x="{cx0-12}" y="{Y(p)+6}" text-anchor="end" font="" style="font:500 17px Inter;fill:{LG}">{p}%</text>'
for d,l in ((0,"Signup"),(7,"Day 7"),(14,"Day 14"),(21,"Day 21"),(30,"Day 30")):
    svg+=f'<text x="{X(d)}" y="{cy0+28}" text-anchor="middle" style="font:600 17px Inter;fill:{LG}">{l}</text>'
svg+=f'<text x="{X(1)+14}" y="{cy0+28}" text-anchor="start" style="font:600 17px Inter;fill:{LG}"></text>'
path="M"+" L".join(f"{X(d):.1f},{Y(p):.1f}" for d,p in pts)
svg+=f'<path d="{path} L{X(30):.1f},{cy0} L{X(0):.1f},{cy0} Z" fill="{AMB}" fill-opacity="0.08"/>'
svg+=f'<path d="{path}" fill="none" stroke="{AMB}" stroke-width="4.5" stroke-dasharray="11 7" stroke-linejoin="round"/>'
for d,p in pts:
    svg+=f'<circle cx="{X(d):.1f}" cy="{Y(p):.1f}" r="7" fill="#fff" stroke="{AMB}" stroke-width="3.5"/>'
# adjust medians hollow squares
for d,p in ((1,26),(30,7)):
    svg+=f'<rect x="{X(d)-5:.1f}" y="{Y(p)-5:.1f}" width="10" height="10" fill="{INK}" opacity="0.55" transform="rotate(45 {X(d):.1f} {Y(p):.1f})"/>'
# labels
svg+=f'<text x="{X(1)+16}" y="{Y(28.29)-16}" style="font:800 23px Inter;fill:{INK}">Day 1: 72% gone</text>'
svg+=f'<text x="{X(7)+20}" y="{Y(17.86)-16}" style="font:800 23px Inter;fill:{INK}">Day 7: 82% gone</text>'
svg+=f'<line x1="{X(30)}" y1="{Y(45)+40}" x2="{X(30)}" y2="{Y(7.88)-12}" stroke="{RED}" stroke-width="2.5"/>'
svg+=f'<text x="{X(30)}" y="{Y(45)}" text-anchor="end" style="font:900 28px Inter;fill:{RED}">Day 30: 92% gone</text>'
svg+=f'<text x="{X(30)}" y="{Y(45)+28}" text-anchor="end" style="font:500 17px Inter;fill:{GREY}">only 7.9% still open the app</text>'
svg+='</svg>'
html.append(svg)
html.append(f'<div class="tag tp" style="left:{cx0}px;top:{y1+78}px">PROXY, NOT X DATA</div>')
html.append(f'<div class="psrc" style="left:{cx0}px;width:540px;top:{y1+ 462}px;font-size:16.5px">Share of a signup cohort still active, average of 12 app categories (OneSignal, 2024: 28.29%, 17.86%, 7.88%). Diamonds: Adjust 2024 all-app medians, Day 1 26%, Day 30 7%. X has not published a retention curve, so this is only a benchmark for apps.</div>')

# right: real X new-account cohort
rx=700
html.append(f'<div class="tag tx" style="left:{rx}px;top:{y1+78}px">X DATA</div>')
html.append(f'<div class="note" style="left:{rx+110}px;top:{y1+76}px;width:320px;font-size:17px"><b>500K+ new accounts</b>, April 2020, tracked for 2 years</div>')
cards=[("~25%","suspended in the first 21 days",RED),("4.3%","deactivated by their owners in 21 days",INK),("11.1%","still active after 2 years (20+ posts), many bot-like",BLUE),("3.8%","look like genuine, long-term users",BLUE)]
cyy=y1+130
for i,(n,c,col) in enumerate(cards):
    yy=cyy+i*90
    html.append(f'<div class="abs" style="left:{rx}px;top:{yy}px;width:430px;height:80px;background:#fff;border:1px solid {LINE};border-radius:14px"></div>')
    html.append(f'<div class="abs big" style="left:{rx+18}px;top:{yy+22}px;color:{col};font-size:38px;width:130px">{n}</div>')
    html.append(f'<div class="abs" style="left:{rx+150}px;top:{yy+12}px;width:265px;font-size:17px;line-height:1.3;color:{GREY}">{c}</div>')
html.append(f'<div class="psrc" style="left:{rx}px;width:430px;top:{cyy+4*90+4}px;font-size:16.5px">Cola, Mazza and Tesconi, IEEE Access, 2023. Early Twitter only, before the 2022 ownership change.</div>')

# ---- Panel 3
y2=y1+590
html.append(f'<div class="sep" style="top:{y2-18}px"></div>')
html.append(f'<div class="pt" style="top:{y2}px">3 · WHO KEEPS POSTING</div><div class="tag tx" style="left:345px;top:{y2-4}px">X DATA · PEW</div>')
html.append(f'<div class="ph" style="top:{y2+30}px">A few power users write nearly all of it.</div>')
pew=[("Top 10% of US adult users","2019 · median 138 posts/mo vs 2",80,"80%"),
     ("Top 25% of US adult users","Jun–Sep 2021 · bottom 75% median: 0",97,"97%"),
     ("Top 20% of US adult users","after Musk's takeover, 2022–23",98,"98%")]
py=y2+92
for i,(a,b,p,v) in enumerate(pew):
    yy=py+i*56
    html.append(f'<div class="lab" style="top:{yy}px"><b>{a}</b><span>{b}</span></div>')
    html.append(f'<div class="bar" style="top:{yy+4}px;left:400px;width:{p/100*560:.1f}px;background:{BLUE};border-radius:5px 0 0 5px"></div>')
    html.append(f'<div class="bar" style="top:{yy+4}px;left:{400+p/100*560:.1f}px;width:{(100-p)/100*560:.1f}px;background:#d9ddea;border-radius:0 5px 5px 0"></div>')
    html.append(f'<div class="val" style="top:{yy+2}px;left:{400+560+14}px;color:{BLUE}">{v}</div>')
html.append(f'<div class="note" style="left:400px;top:{py+3*56}px;width:700px;font-size:16.5px">Dark = share of all posts by that group. The group shown is not the same each year, so compare the idea, not the bars.</div>')
cy=py+3*56+62
trio=[("65 posts, 37 likes","A month, on average, for the top-posting quarter of US users, plus 1 repost (Pew, 2021)"),
      ("6 in 10","US adult Twitter users took a break; 1 in 4 said they were unlikely to use it a year later (Pew, 2023)"),
      ("24% → 18%","US adults who say they use Twitter/X: 2018 peak vs 2026 (Pew; survey mode changed in 2023)")]
for i,(n,c) in enumerate(trio):
    xx=70+i*358
    html.append(f'<div class="card" style="left:{xx}px;top:{cy}px;width:344px;height:150px"><div class="big" style="font-size:31px">{n}</div><div class="cap">{c}</div></div>')

# ---- Where are you
y3=cy+150+36
html.append(f'<div class="sep" style="top:{y3-18}px"></div>')
html.append(f'<div class="abs" style="left:70px;top:{y3}px;font-size:40px;font-weight:900;letter-spacing:-.02em;color:{RED}">Where are you on this curve?</div>')
chips=[("1","Signed up, never posted","44% of Twitter accounts (2014)"),
       ("2","Tried it, posted 1–10 times","30% of accounts, lifetime (2014)"),
       ("3","Quit after 30 days","~92% of an average app's signups (proxy)"),
       ("4","Lurker","Bottom 75% of US users: median 0 posts a month (2021)"),
       ("5","Casual","The median US user posts 2 times a month (2019)"),
       ("6","Still posting daily","Top 10%: 138 posts a month, 80% of all posts (2019)")]
for i,(n,t,d) in enumerate(chips):
    cxp=70+(i%3)*360; cyp=y3+64+(i//3)*146
    col = RED if i==5 else INK
    html.append(f'<div class="chip" style="left:{cxp}px;top:{cyp}px"><div class="n">STAGE {n}</div><div class="t" style="color:{col}">{t}</div><div class="d">{d}</div></div>')
html.append(f'<div class="foot">Sources: Twopcharts via The Register, Tech Monitor and PCMag (Apr 2014); Cola, Mazza and Tesconi, “Twitter Newcomers,” IEEE Access 11 (2023); Pew Research Center: “Sizing up Twitter users” (Apr 2019), “The Behaviors and Attitudes of U.S. Adults on Twitter” (Nov 2021), “How U.S. adults on Twitter use the site in the Elon Musk era” (May 2023), Americans’ Use of Social Media fact sheet (2026); OneSignal Mobile App Benchmarks 2024; Adjust 2024 medians. Pew figures cover U.S. adults only. Stage 3 uses an all-app proxy, not X data.</div>')
html.append('<div class="wm">@n3wyork_kim</div></body></html>')
open(str(ROOT / "src/xlifecycle.html"),'w').write("".join(html))
print("y positions",y0,y1,y2,y3,cy)
out=str(ROOT / "work-xlifecycle.png")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "src/xlifecycle.html").as_uri()],check=True,capture_output=True)
