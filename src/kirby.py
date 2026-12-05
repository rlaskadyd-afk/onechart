from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
# (title, year, platform, type, metacritic, critic_reviews)  -- metacritic.com live 2026-12-02, cross-checked vs Wikipedia
R=[
("Kirby 64: The Crystal Shards",2000,"N64","M",77,22),
("Kirby Air Ride",2003,"GameCube","S",61,28),
("Kirby Air Riders",2025,"Switch 2","S",79,116),
("Kirby & the Amazing Mirror",2004,"GBA","M",80,24),
("Forgotten Land: Switch 2 Ed. + Star-Crossed World",2025,"Switch 2","E",83,84),
("Kirby and the Forgotten Land",2022,"Switch","M",85,142),
("Kirby and the Rainbow Curse",2015,"Wii U","S",73,72),
("Kirby Battle Royale",2018,"3DS","S",57,32),
("Kirby: Canvas Curse",2005,"DS","S",86,48),
("Kirby Fighters 2",2020,"Switch","S",65,39),
("Kirby Fighters Deluxe",2014,"3DS","S",66,10),
("Kirby Mass Attack",2011,"DS","S",83,46),
("Kirby: Nightmare in Dream Land",2002,"GBA","E",81,24),
("Kirby: Planet Robobot",2016,"3DS","M",81,72),
("Kirby: Squeak Squad",2006,"DS","M",71,29),
("Kirby Star Allies",2018,"Switch","M",73,87),
("Kirby Super Star Ultra",2008,"DS","E",76,40),
("Kirby: Triple Deluxe",2014,"3DS","M",80,68),
("3D Classics: Kirby's Adventure",2011,"3DS","E",77,7),
("Kirby's Blowout Blast",2017,"3DS","S",69,21),
("Kirby's Dream Buffet",2022,"Switch","S",67,52),
("Kirby's Dream Collection",2012,"Wii","C",82,6),
("Kirby's Epic Yarn",2010,"Wii","S",86,70),
("Kirby's Extra Epic Yarn",2019,"3DS","E",79,46),
("Kirby's Return to Dream Land Deluxe",2023,"Switch","E",79,113),
("Kirby's Return to Dream Land",2011,"Wii","M",77,49),
("Super Kirby Clash",2019,"Switch","S",74,5),
("Team Kirby Clash Deluxe",2017,"3DS","S",57,4),
("Dedede's Drum Dash Deluxe",2014,"3DS","S",65,10),
]
assert len(R)==29
R.sort(key=lambda r:(-r[4],-r[5]))
ranks=[]; 
for i,r in enumerate(R):
    ranks.append(ranks[-1] if i and r[4]==R[i-1][4] else i+1)
TIERS=[("85+  MUST-PLAY",85,100,"#0f7a3d"),("80–84  GREAT",80,84,"#3f9b5f"),("75–79  GOOD",75,79,"#6b8e23"),("70–74  OKAY",70,74,"#b7791f"),("UNDER 70  MIXED",0,69,"#c2410c")]
TYPE={"M":("Mainline","#1f2937","#ffffff"),"E":("Remake / Port","#e0e7ff","#3730a3"),"S":("Spin-off","#fce7f3","#9d174d"),"C":("Collection","#f3f4f6","#374151")}
def heat(v):
    if v>=85: return "#0f7a3d","#ffffff"
    if v>=80: return "#5fb37a","#ffffff"
    if v>=75: return "#c6e6b3",INK
    if v>=70: return "#fbe7a1",INK
    if v>=65: return "#f9c48a",INK
    return "#ef6b5b","#ffffff"
cols=[("#",76),("Game",560),("Year",92),("Platform",140),("Type",176),("Meta",104),("Score on a 50–90 scale",360),("Critics",110)]
X=[50]
for _,w in cols: X.append(X[-1]+w)
W=X[-1]+50
RH=52; SH=46; top=300
H=top+70+len(R)*RH+len(TIERS)*SH+900
im,d=new(W,H)
# title
d.text((58,34),"Every Kirby Game, Ranked by Critics",font=F(58),fill=INK)
d.text((60,110),"29 Kirby games with a Metacritic score, 2000–2025 · grouped by score tier",font=F(25,False),fill=SUB)
# next-up banner
d.rounded_rectangle([56,158,W-56,218],radius=14,fill="#fdf2f8",outline="#f9a8d4",width=2)
msg="NEXT UP:  Kirby and the World Beyond  ·  Switch 2  ·  March 4, 2027  ·  $69.99 digital / $79.99 physical  ·  no score yet"
ct(d,W/2,172,msg,F(23),"#9d174d")
# legend
lx=60; ly=240
for k in ["M","E","S","C"]:
    lab,bg,fg=TYPE[k]; f=F(18); w=d.textlength(lab,font=f)+26
    d.rounded_rectangle([lx,ly,lx+w,ly+32],radius=16,fill=bg); d.text((lx+13,ly+4),lab,font=f,fill=fg); lx+=w+10
d.text((lx+12,ly+4),"Mainline = core platformer series, per Wikipedia's Kirby series table",font=F(19,False),fill=SUB)
# header row
hy=top
d.rectangle([X[0],hy,X[-1],hy+56],fill=HEAD)
for i,(lab,w) in enumerate(cols):
    if i==1: d.text((X[i]+14,hy+14),lab,font=F(22),fill=INK)
    else: ct(d,(X[i]+X[i+1])/2,hy+14,lab,F(21),INK)
y=hy+56; n=0
for (tn,lo,hi,tc) in TIERS:
    rows=[(ranks[i],r) for i,r in enumerate(R) if lo<=r[4]<=hi]
    if not rows: continue
    d.rectangle([X[0],y,X[-1],y+SH],fill=tc)
    d.text((X[0]+16,y+8),tn,font=F(23),fill="#ffffff")
    nm=sum(1 for _,r in rows if r[3]=="M")
    s=f"{len(rows)} games · {nm} mainline · avg {sum(r[4] for _,r in rows)/len(rows):.1f}"
    d.text((X[-1]-16-d.textlength(s,font=F(20)),y+10),s,font=F(20),fill="#ffffff")
    y+=SH
    for rk,r in rows:
        n+=1
        d.rectangle([X[0],y,X[-1],y+RH],fill=ROW1 if n%2 else ROW2)
        d.line([X[0],y+RH,X[-1],y+RH],fill=LINE,width=1)
        cx=(X[0]+X[1])/2; cy=y+RH/2
        d.ellipse([cx-18,cy-18,cx+18,cy+18],fill=tc); ct(d,cx,cy-14,str(rk),F(19),"#ffffff")
        d.text((X[1]+14,y+11),r[0],font=F(23 if r[3]=="M" else 22, r[3]=="M" or True),fill=INK)
        ct(d,(X[2]+X[3])/2,y+12,str(r[1]),F(21,False),INK)
        ct(d,(X[3]+X[4])/2,y+12,r[2],F(21,False),INK)
        lab,bg,fg=TYPE[r[3]]; f=F(17); kw=d.textlength(lab,font=f)+22; kx=(X[4]+X[5])/2-kw/2
        d.rounded_rectangle([kx,cy-15,kx+kw,cy+15],radius=15,fill=bg); d.text((kx+11,cy-13),lab,font=f,fill=fg)
        bg,fg=heat(r[4]); d.rounded_rectangle([X[5]+10,y+7,X[6]-10,y+RH-7],radius=8,fill=bg)
        ct(d,(X[5]+X[6])/2,y+10,str(r[4]),F(24),fg)
        # bar 50..90
        x0=X[6]+16; bw=X[7]-X[6]-32
        d.rounded_rectangle([x0,cy-7,x0+bw,cy+7],radius=7,fill="#eef1f6")
        L=bw*(r[4]-50)/40
        d.rounded_rectangle([x0,cy-7,x0+L,cy+7],radius=7,fill=heat(r[4])[0])
        ct(d,(X[7]+X[8])/2,y+13,str(r[5]),F(20,False),SUB)
        y+=RH
d.rectangle([X[0],top,X[-1],y],outline=LINE,width=2)
# bar scale gridlines labels under table
x0=X[6]+16; bw=X[7]-X[6]-32
for v in (50,70,90):
    xx=x0+bw*(v-50)/40; ct(d,xx,y+6,str(v),F(16,False),MUTE)
y+=40
# summary strip
def avg(t): v=[r[4] for r in R if r[3]==t]; return sum(v)/len(v),len(v)
bx=[("Mainline avg",*avg("M"),"#1f2937"),("Remake / Port avg",*avg("E"),"#3730a3"),("Spin-off avg",*avg("S"),"#9d174d")]
gap=24; bwid=(W-112-gap*3)/4
for i,(lab,a,c,col) in enumerate(bx):
    x=56+i*(bwid+gap)
    d.rounded_rectangle([x,y,x+bwid,y+128],radius=16,fill="#f6f8fb",outline=col,width=3)
    ct(d,x+bwid/2,y+12,lab,F(21),INK); ct(d,x+bwid/2,y+40,f"{a:.1f}",F(42),col); ct(d,x+bwid/2,y+92,f"{c} games",F(17,False),SUB)
x=56+3*(bwid+gap)
d.rounded_rectangle([x,y,x+bwid,y+128],radius=16,fill="#f6f8fb",outline="#0f7a3d",width=3)
ct(d,x+bwid/2,y+12,"Best vs worst gap",F(21),INK); ct(d,x+bwid/2,y+40,"29 pts",F(42),"#0f7a3d"); ct(d,x+bwid/2,y+92,"86 (Canvas Curse, Epic Yarn) vs 57",F(17,False),SUB)
y+=158
y=notes(d,[
"Sources: Metacritic critic Metascores and critic review counts (checked Dec 2, 2026), cross-checked against Wikipedia 'Kirby (series)' reception table.",
"Year = release year listed on Metacritic. Games with no Metascore (pre-2000 originals, mobile, etc.) are not included.",
"World Beyond date and prices: Nintendo announcement, Dec 1, 2026. Ties share a rank; ties ordered by number of critic reviews.",
],y,x=52,size=18,gap=30)
H=y+70
im=im.crop((0,0,W,H)); d=ImageDraw.Draw(im)
watermark(d,W,H)
import os,glob,re
if len(sys.argv)>1 and sys.argv[1]=="final":
    nums=[int(m.group(1)) for p in glob.glob(str(ROOT / "infographic-*.png")) for m in [re.search(r"infographic-(\d+)\.png$",p)] if m]
    out=f"{ROOT}/infographic-{max(nums)+1}.png"; assert not os.path.exists(out)
else: out=str(ROOT / "src/v53a.png")
im.save(out); print(out, im.size)
print({t:avg(t) for t in "MESC"})
