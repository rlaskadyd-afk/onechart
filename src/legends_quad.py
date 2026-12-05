from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os
sys.path.insert(0,str(ROOT / "src"))
from xl import watermark
from PIL import Image, ImageDraw, ImageFont
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(s,b=True): return ImageFont.truetype(FB if b else FR,s)
W,H=1800,1900
BGC="#fffdf8"; INK="#111111"; SUBC="#4b5563"; GRID="#f1ede2"; TICK="#a39b8c"
VAL="#128a43"; MAC="#7c3aed"; QNT="#0d9488"; GRO="#1b62d6"; GOLD="#c58a00"; BEN="#9ca3af"
# name, sub, start, end, ret, color, label side (dx,dy)
D=[("Warren Buffett","Berkshire Hathaway",1965,2025,19.7,GOLD,(-30,-58),"r"),
   ("S&P 500","benchmark, same years",1965,2025,10.5,BEN,(-30,26),"r"),
   ("Buffett Partnership","Buffett, net to partners",1957,1969,23.8,VAL,(22,-16),"l"),
   ("Charlie Munger","Wheeler, Munger & Co.",1962,1975,19.8,VAL,(22,8),"l"),
   ("Peter Lynch","Fidelity Magellan",1977,1990,29.2,GRO,(22,-16),"l"),
   ("Julian Robertson","Tiger Management, net",1980,1998,31.7,MAC,(22,-16),"l"),
   ("Joel Greenblatt","Gotham Capital",1985,2006,40.0,VAL,(-22,-16),"r"),
   ("Jim Simons","Medallion Fund, net*",1988,2018,39.2,QNT,(22,-16),"l"),
   ("Stanley Druckenmiller","Duquesne, ~avg",1981,2010,30.0,MAC,(-60,40),"l"),
   ("George Soros","Quantum Fund, ~avg",1969,2000,30.0,MAC,(22,-16),"l"),
   ("Walter Schloss","Schloss Associates",1956,2000,15.3,VAL,(22,-16),"l"),
   ("John Templeton","Templeton Growth Fund",1954,1992,14.5,VAL,(-22,22),"r")]
im=Image.new("RGB",(W,H),BGC); d=ImageDraw.Draw(im)
PL,PR,PT,PB=130,1720,360,1640
XMIN,XMAX=0,66; YMIN,YMAX=0,45
def px(v): return PL+(v-XMIN)/(XMAX-XMIN)*(PR-PL)
def py(v): return PB-(v-YMIN)/(YMAX-YMIN)*(PB-PT)
CX,CY=px(35),py(20)
for x in range(int(CX)+14,PR,22):
    for y in range(PT+10,int(CY)-6,22): d.ellipse([x-1.6,y-1.6,x+1.6,y+1.6],fill="#ece5d3")
for v in range(0,66,5):
    d.line([px(v),PT,px(v),PB],fill=GRID,width=1)
    if v%10==0: t=f"{v} yrs"; d.text((px(v)-d.textlength(t,font=f(17,False))/2,PB+12),t,font=f(17,False),fill=TICK)
for v in range(0,46,5):
    d.line([PL,py(v),PR,py(v)],fill=GRID,width=1)
    t=f"{v}%"; d.text((PL-12-d.textlength(t,font=f(17,False)),py(v)-11),t,font=f(17,False),fill=TICK)
AX=INK
d.line([PL,CY,PR-8,CY],fill=AX,width=4); d.line([CX,PB,CX,PT+8],fill=AX,width=4)
def tri(x,y,dx,dy):
    s=16
    if dx: d.polygon([(x,y),(x-dx*s,y-9),(x-dx*s,y+9)],fill=AX)
    else: d.polygon([(x,y),(x-9,y-dy*s),(x+9,y-dy*s)],fill=AX)
tri(PR,CY,1,0); tri(PL-2,CY,-1,0); tri(CX,PT,0,-1); tri(CX,PB+2,0,1)
ef=f(22)
d.text((PL+10,CY+12),"← SHORT RUN",font=ef,fill="#b45309")
t="LONG RUN →"; d.text((px(57)-d.textlength(t,font=ef),CY+12),t,font=ef,fill="#b45309")
d.text((CX+16,PT+4),"↑ 20%+ A YEAR",font=ef,fill=VAL)
d.text((CX+16,PB-34),"↓ UNDER 20%",font=ef,fill="#d3302f")
qf=f(26); QC="#8b8576"
d.text((PL+14,PT+12),"THE SPRINTERS",font=qf,fill=QC)
t="THE EMPTY CORNER"; d.text((PR-14-d.textlength(t,font=qf),PT+12),t,font=qf,fill=QC)
t2="20%+ for 35+ years: nobody on this chart"; d.text((PR-14-d.textlength(t2,font=f(19,False)),PT+48),t2,font=f(19,False),fill=QC)
d.text((PL+14,PB-44),"GREAT, BUT BRIEF",font=qf,fill=QC)
t="THE MARATHONERS"; d.text((PR-14-d.textlength(t,font=qf),PB-44),t,font=qf,fill=QC)
nf=f(21); sf=f(16,False)
for nm,sub,a,b,r,c,(dx,dy),side in D:
    yrs=b-a+1; x,y=px(yrs),py(r)
    if nm=="Warren Buffett":
        d.ellipse([x-24,y-24,x+24,y+24],outline=INK,width=3)
    d.ellipse([x-11,y-11,x+11,y+11],fill=c,outline="#ffffff",width=2)
    l1=f"{nm}  {r:g}%" if nm!="S&P 500" else f"S&P 500  {r:g}%"
    l2=f"{sub} · {a}–{b}"
    w=max(d.textlength(l1,font=nf),d.textlength(l2,font=sf))
    lx= x+dx if side=="l" else x+dx-w
    if side=="r": 
        d.text((x+dx-d.textlength(l1,font=nf),y+dy),l1,font=nf,fill=INK)
        d.text((x+dx-d.textlength(l2,font=sf),y+dy+27),l2,font=sf,fill=SUBC)
    else:
        d.text((lx,y+dy),l1,font=nf,fill=INK); d.text((lx,y+dy+27),l2,font=sf,fill=SUBC)
d.text((60,44),"Hot Hand vs. Long Game",font=f(62),fill=INK)
d.text((62,126),"Annual returns of legendary investors vs. how long they kept it up",font=f(28,False),fill=SUBC)
d.text((62,170),"Warren Buffett (1930–2026) ran Berkshire for 61 years at 19.7% a year, nearly double the S&P 500's 10.5%.",font=f(22,False),fill="#6b7280")
lx=62; ly=226
for col,n in [(VAL,"Value"),(GRO,"Growth mutual fund"),(MAC,"Global macro / hedge fund"),(QNT,"Quant"),(GOLD,"Berkshire"),(BEN,"Index")]:
    d.ellipse([lx,ly+4,lx+18,ly+22],fill=col); d.text((lx+28,ly),n,font=f(20),fill="#2b3340"); lx+=28+d.textlength(n,font=f(20))+36
d.text((62,PT-30),"Annual return",font=f(17,False),fill=TICK)
t="Years of track record"; d.text((PR-d.textlength(t,font=f(17,False)),PB+40),t,font=f(17,False),fill=TICK)
fn=["Sources: Berkshire Hathaway shareholder letters (per-share market value CAGR vs S&P 500 w/ dividends); Buffett Partnership letters; Columbia 'Superinvestors of Graham-and-Doddsville' (Munger, Schloss);",
    "Fidelity/Forbes (Lynch); Robertson 2000 partner letter (Tiger); Greenblatt bio; Cornell Capital 'Medallion Fund' paper; Reuters/NYT 2010 (Druckenmiller); Guardian 2000 (Soros); NYT 2008 (Templeton).",
    "*Medallion = simple average of annual net returns (66% before fees). Soros & Druckenmiller are reported ~averages. Munger = partnership gross (13.7% to partners). Methods differ; not an apples-to-apples ranking."]
for i,t in enumerate(fn): d.text((48,H-150+i*28),t,font=f(15,False),fill="#8a8175")
watermark(d,W,H,color="#8a8175")
k=61
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"
im.save(out); print(out)
