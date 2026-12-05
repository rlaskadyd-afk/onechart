from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys
sys.path.append(str(ROOT / "src"))
import xl
from xl import F, INK, SUB, MUTE, LINE
rows=[("1972","Strike","Apr 1–13",13,"86","Pensions"),
("1973","Lockout","Feb 8–25",17,"0","Salary arbitration"),
("1976","Lockout","Mar 1–17",17,"0","Free agency"),
("1980","Strike","Apr 1–8",8,"0","Free agency"),
("1981","Strike","Jun 12–Jul 31",50,"712","Free-agent compensation"),
("1985","Strike","Aug 6–7",2,"0*","Pensions, arbitration"),
("1990","Lockout","Feb 15–Mar 18",32,"0","Free agency, arbitration"),
("1994–95","Strike","Aug 12–Mar 31",232,"938","Salary cap · no World Series"),
("2021–22","Lockout","Dec 2–Mar 10",99,"0","New CBA"),
("2026","Lockout","Dec 2 – ?",1,"?","New CBA · Dec 2, 2026 –")]
W,H=1080,1350
im,d=xl.new(W,H)
d.text((48,34),"Every MLB shutdown since 1972",font=F(52),fill=INK)
d.text((50,104),"All 10 strikes and lockouts in order. No. 10 begins Dec 2, 2026.",font=F(23,False),fill=SUB)
STR='#d3302f'; LCK='#1b62d6'
# legend
lx=50; ly=146
for lab,c in (("Strike = players walk out",STR),("Lockout = owners shut it down",LCK)):
    d.rounded_rectangle((lx,ly+4,lx+18,ly+22),radius=4,fill=c); d.text((lx+28,ly),lab,font=F(19,False),fill=SUB); lx+=d.textlength(lab,font=F(19,False))+70
# header row
hy=196
cols={'yr':48,'type':172,'bar':292,'gl':730,'iss':842}
d.rectangle((40,hy,W-40,hy+36),fill='#e6ecf7')
for k,lab in (('yr','Year'),('type','Type'),('bar','Days it lasted'),('gl','Games lost'),('iss','Fight over')):
    d.text((cols[k]+(0 if k=='gl' else 6),hy+7),lab,font=F(17),fill=INK)
y=hy+44; rh=78; BW=300; mx=232
for i,(yr,tp,dt,days,gl,iss) in enumerate(rows):
    c=STR if tp=="Strike" else LCK
    now = yr=="2026"
    if now: d.rounded_rectangle((40,y-2,W-40,y+rh-6),radius=12,fill='#fff7e6',outline='#f0b429',width=2)
    elif i%2==0: d.rectangle((40,y-2,W-40,y+rh-6),fill='#f6f8fb')
    cy=y+rh/2-4
    d.text((cols['yr']+6,cy-16),yr,font=F(24 if len(yr)<5 else 20),fill=INK)
    d.rounded_rectangle((cols['type'],cy-15,cols['type']+104,cy+15),radius=15,fill=c)
    xl.ct(d,cols['type']+52,cy-12,tp,F(16),'white')
    bx=cols['bar']+6; bl=max(6,BW*days/mx)
    if now:
        for xx in range(int(bx),int(bx+BW*0.18),14): d.rectangle((xx,cy-13,xx+7,cy-1),fill='#f0b429')
        d.text((bx+BW*0.18+10,cy-20),"Day 1",font=F(22),fill='#a8620a')
    else:
        d.rounded_rectangle((bx,cy-14,bx+bl,cy),radius=4,fill=c)
        d.text((bx+bl+10,cy-21),f"{days} days",font=F(22),fill=INK)
    d.text((bx,cy+6),dt,font=F(15,False),fill=MUTE)
    glc = STR if gl not in ("0","0*","?") else (MUTE if gl!="?" else '#a8620a')
    xl.ct(d,cols['gl']+46,cy-16,gl,F(26),glc)
    f=F(16,False); words=iss.split(" · ")
    if len(words)==1: d.text((cols['iss']+6,cy-12),iss,font=f,fill=SUB)
    else:
        d.text((cols['iss']+6,cy-22),words[0],font=f,fill=SUB); d.text((cols['iss']+6,cy+2),words[1],font=F(16),fill=INK if not now else '#a8620a')
    y+=rh
# callouts
by=y+16; bw=(W-96-28)/3
for j,(big,cap) in enumerate((("232 days","1994–95: the World Series got canceled"),("1,736","regular-season games lost in total"),("26 years","with zero shutdowns (1995–2021)"))):
    X=48+j*(bw+14)
    d.rounded_rectangle((X,by,X+bw,by+96),radius=14,fill='#f6f8fb',outline=LINE,width=2)
    xl.ct(d,X+bw/2,by+12,big,F(32),INK); xl.ct(d,X+bw/2,by+60,cap,F(15,False),SUB)
assert 86+712+938==1736
xl.notes(d,["*1985: games missed during the 2-day strike were made up later. 2022 played a full 162-game season.",
 "Sources: CBS Sports, Washington Post, Congressional Research Service (R41060), Smith College labor study."],by+118,size=16,gap=26,color=MUTE)
xl.watermark(d,W,H)
im.save(sys.argv[1]); print('saved',sys.argv[1],'foot',by+118+52)
