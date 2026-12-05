from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import re, sys
sys.path.append(str(ROOT / "src"))
import xl
from xl import F, INK, SUB, MUTE, LINE
def parse(p):
    out={}
    for l in open(p):
        m=re.match(r'^\s*((?:19|20)\d\d)\s[ .]*?\s+(\(?-?[\d.,]+\)?)%?\s+(\(?-?[\d.,]+\)?)%?\s*$',l)
        if m:
            v=lambda s: -float(s.strip('()').replace(',','')) if s.startswith('(') else float(s.replace(',',''))
            out[int(m.group(1))]=(v(m.group(2)),v(m.group(3)))
    return out
a=parse(str(ROOT / "research/brk/2025.txt")); b=parse(str(ROOT / "research/brk/2024.txt"))
assert len(a)==61 and min(a)==1965 and max(a)==2025, (len(a),min(a),max(a))
assert len(b)==60 and all(a[y]==b[y] for y in b), [y for y in b if a[y]!=b[y]]
beat=sum(1 for y in a if a[y][0]>a[y][1]); 
best=max(a,key=lambda y:a[y][0]); worst=min(a,key=lambda y:a[y][0])
print('beat',beat,'best',best,a[best],'worst',worst,a[worst])
W,H=1080,1350
im,d=xl.new(W,H)
d.text((48,34),"61 years of Buffett vs. the market",font=F(50),fill=INK)
d.text((50,102),"Berkshire Hathaway's yearly gain vs. the S&P 500 (with dividends), 1965–2025",font=F(22,False),fill=SUB)
# summary boxes
bx=[("19.7%","a year, Berkshire","#128a43"),("10.5%","a year, S&P 500","#4b5563"),("6,099,294%","total gain since 1964","#128a43"),(f"{beat} of 61","years he beat the S&P","#1b62d6")]
x0=48; gw=(W-96-3*14)/4
for i,(big,cap,col) in enumerate(bx):
    X=x0+i*(gw+14)
    d.rounded_rectangle((X,148,X+gw,250),radius=14,fill="#f6f8fb",outline=LINE,width=2)
    f=F(36 if len(big)<8 else 30); xl.ct(d,X+gw/2,162 if len(big)<8 else 166,big,f,col)
    xl.ct(d,X+gw/2,212,cap,F(17,False),SUB)
# legend
ly=276
d.text((48,ly),"Big number = Berkshire %   ·   small = S&P 500 %   ·   green = beat it, red = lagged",font=F(18,False),fill=SUB)
def col(diff):
    t=min(abs(diff)/40,1.0)
    if diff>=0: c0,c1=(232,246,236),(46,160,90)
    else: c0,c1=(253,236,236),(220,80,75)
    return tuple(int(c0[k]+(c1[k]-c0[k])*t) for k in range(3))
gx0=48+92; gy0=318; cw=(W-48-gx0)/10; chh=120
for i,dec in enumerate(range(1960,2030,10)):
    y=gy0+i*chh
    d.text((48,y+chh/2-14),f"{dec}s",font=F(24),fill=INK)
    for j in range(10):
        yr=dec+j; X=gx0+j*cw
        if yr not in a: 
            continue
        br,sp=a[yr]; diff=br-sp; c=col(diff)
        d.rounded_rectangle((X+3,y+3,X+cw-3,y+chh-3),radius=10,fill=c)
        dark = abs(diff)>26
        tc=(255,255,255) if dark else INK; sc=(255,255,255) if dark else SUB
        xl.ct(d,X+cw/2,y+10,str(yr),F(15,False),sc)
        s=f"{br:+.1f}"
        f=F(24) if len(s)<=5 else F(21)
        xl.ct(d,X+cw/2,y+40,s,f,tc)
        xl.ct(d,X+cw/2,y+80,f"{sp:+.1f}",F(16,False),sc)
        if yr in (best,worst):
            d.rounded_rectangle((X+3,y+3,X+cw-3,y+chh-3),radius=10,outline=INK,width=3)
gy1=gy0+7*chh
fy=gy1+22
d.text((48,fy),f"Best year: {best}, Berkshire {a[best][0]:+.1f}%.   Worst: {worst}, {a[worst][0]:.1f}% (outlined).",font=F(20),fill=INK)
d.text((48,fy+34),"Overall gain 1964–2025: Berkshire 6,099,294% vs. S&P 500 46,061%.",font=F(20),fill=INK)
xl.notes(d,["Berkshire = yearly change in per-share market value. S&P 500 = total return incl. dividends.",
 "Source: Berkshire Hathaway 2025 & 2024 annual shareholder letters. Buffett died Dec 1, 2026, aged 96."],fy+84,size=17,gap=28,color=MUTE)
xl.watermark(d,W,H)
im.save(sys.argv[1]); print('saved',sys.argv[1])
