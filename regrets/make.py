from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

from PIL import Image, ImageDraw, ImageFont
import math
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SLAB="/usr/share/fonts/truetype/sand-box/google/Roboto Slab/RobotoSlab-VariableFont_wght.ttf"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
def S(s,w="Bold"):
    f=ImageFont.truetype(SLAB,s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
W,H=1600,2000
BG="#f7f4ee"; INK="#111827"; SUB="#4b5563"; MUTE="#6b7280"; GRID="#e2ddd3"
THEN="#9ca3af"; NOW="#0f9d58"; RED="#d3302f"; GOLD="#b7791f"
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
def tw(t,f): return d.textlength(t,font=f)
def ct(x,y,t,f,c): d.text((x-tw(t,f)/2,y),t,font=f,fill=c)
# header
d.rectangle([0,0,W,14],fill=INK)
d.text((70,56),"TECH'S BIGGEST \"WE PASSED\" MOMENTS",font=F(26),fill=RED)
d.text((66,96),"They said no.",font=S(74),fill=INK)
d.text((66,182),"The price tag kept going.",font=S(74),fill=INK)
d.text((70,286),"What it cost (or was offered) back then  vs.  what it's worth now  ·  log scale  ·  Dec 2026",font=F(25,False),fill=SUB)
# legend
ly=338
d.ellipse([70,ly+6,90,ly+26],fill=THEN); d.text((100,ly),"Then",font=F(24),fill=SUB)
d.ellipse([190,ly+2,218,ly+30],fill=NOW); d.text((228,ly),"Now",font=F(24),fill=SUB)
d.text((320,ly),"×  = how many times bigger",font=F(24),fill=SUB)
# chart geometry
X0,X1=540,1150  # axis x range
lo,hi=1,13  # 10^1 .. 10^13
def X(v): return X0+(math.log10(v)-lo)/(hi-lo)*(X1-X0)
top=410; rowh=230; nrows=4
bot=top+rowh*nrows
for e,lab in [(1,"$10"),(3,"$1K"),(5,"$100K"),(7,"$10M"),(9,"$1B"),(11,"$100B"),(13,"$10T")]:
    x=X(10**e); d.line([x,top,x,bot],fill=GRID,width=2)
    ct(x,bot+10,lab,F(20,False),MUTE)
rows=[
 ("1976","Ronald Wayne","gives up his 10% of Apple",800,"$800",510e9,"$510B","10% of Apple's $5.10T today","637,500,000×"),
 ("2010","Laszlo Hanyecz","pays 10,000 BTC for 2 pizzas",41,"$41",592.67e6,"$593M","10,000 BTC at $59,267","14,455,000×"),
 ("1999","Excite","passes on buying Google",750e3,"$750K",3.546e12,"$3.55T","Alphabet market cap today","4,728,000×"),
 ("2000","Blockbuster","passes on buying Netflix",50e6,"$50M",247.2e9,"$247B","Netflix market cap today","4,944×"),
]
for i,(yr,who,what,tv,tl,nv,nl,ncap,mult) in enumerate(rows):
    y0=top+i*rowh
    if i%2==0: d.rectangle([40,y0+8,W-40,y0+rowh-8],fill="#efeae0")
    cy=y0+rowh//2+18
    d.text((70,y0+30),yr,font=F(24),fill=RED)
    d.text((70,y0+62),who,font=S(40),fill=INK)
    d.text((70,y0+116),what,font=F(24,False),fill=SUB)
    xt,xn=X(tv),X(nv)
    d.line([xt,cy,xn,cy],fill="#bfe3cd",width=14)
    d.ellipse([xt-13,cy-13,xt+13,cy+13],fill=THEN)
    d.ellipse([xn-22,cy-22,xn+22,cy+22],fill=NOW,outline="white",width=4)
    ct(xt,cy+24,tl,F(30),"#6b7280")
    ct(xn,cy-78,nl,F(44),NOW)
    ct(xn,cy+28,ncap,F(18,False),MUTE)
    # multiplier badge
    f=F(34); bw=tw(mult,f)+36; bx1=W-60; bx0=bx1-bw
    d.rounded_rectangle([bx0,cy-34,bx1,cy+30],radius=30,fill=INK)
    d.text((bx0+18,cy-31),mult,font=f,fill="white")
# reverse regrets
ry=bot+70
d.text((70,ry),"AND TWO THAT WENT THE OTHER WAY",font=F(26),fill=RED)
cy0=ry+50; ch=300; gap=40; cw=(W-140-gap)//2
cards=[("Yahoo","2008: rejects Microsoft's bid","$44.6B",2017,"2017: core business sold to Verizon","$4.48B","−90%"),
       ("Kodak","1975: its engineer builds the first","digital camera",None,"Jan 2012: Kodak files for","Chapter 11","")]
for j,c in enumerate(cards):
    x0=70+j*(cw+gap); x1=x0+cw
    d.rounded_rectangle([x0,cy0,x1,cy0+ch],radius=22,fill="white",outline=GRID,width=2)
    d.text((x0+32,cy0+26),c[0],font=S(42),fill=INK)
    if c[6]:
        f=F(30); bw=tw(c[6],f)+30
        d.rounded_rectangle([x1-32-bw,cy0+30,x1-32,cy0+80],radius=25,fill=RED)
        d.text((x1-32-bw+15,cy0+32),c[6],font=f,fill="white")
    d.text((x0+32,cy0+96),c[1],font=F(23,False),fill=SUB)
    d.text((x0+32,cy0+128),c[2],font=F(40),fill=THEN if j==0 else INK)
    d.text((x0+32,cy0+190),c[4],font=F(23,False),fill=SUB)
    d.text((x0+32,cy0+222),c[5],font=F(40),fill=RED)
    if j==0:
        # proportional bars
        bx=x0+330; bwid=x1-40-bx
        d.rounded_rectangle([bx,cy0+142,bx+bwid,cy0+170],radius=8,fill=THEN)
        d.rounded_rectangle([bx,cy0+236,bx+max(8,int(bwid*4.48/44.6)),cy0+264],radius=8,fill=RED)
    else:
        f=F(30); t="37 yrs"; bw=tw(t,f)+30
        d.rounded_rectangle([x1-32-bw,cy0+30,x1-32,cy0+80],radius=25,fill=INK)
        d.text((x1-32-bw+15,cy0+32),t,font=f,fill="white")
# footer
fy=cy0+ch+40
d.line([70,fy,W-70,fy],fill=GRID,width=2)
notes=["Sources: today's values: companiesmarketcap.com (Apple $5.100T, Alphabet $3.546T, Netflix $247.2B, Dec 2026); BTC $59,267, CoinGecko (Dec 3, 2026).",
"Wayne withdrew Apr 12, 1976 for $800 (Wikipedia, Sotheby's); value ignores dilution. Pizza: Bitcoin Wiki, Guinness (May 22, 2010; BTC quoted at $41).",
"Excite/Google 1999: Internet History Podcast, CNBC. Blockbuster/Netflix 2000: Fortune, Newsweek (ex-CEO Antioco disputes a formal offer).",
"Yahoo: Microsoft press release (Feb 1, 2008), NYT (Jun 13, 2017). Kodak: Reuters, Snopes. Multiples rounded."]
for k,t in enumerate(notes): d.text((70,fy+18+k*30),t,font=F(18,False),fill=SUB)
wm="@n3wyork_kim"; wf=F(18); d.text((W-48-tw(wm,wf),H-32-18),wm,font=wf,fill="#6B7280")
im.save(str(ROOT / "infographic-worst-tech-regrets.png"))
print("ok", fy+18+4*30)
