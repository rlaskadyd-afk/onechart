from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys,os; sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F=xl.F
W,H=1080,1350
im=Image.new('RGB',(W,H),'#fffdf8'); d=ImageDraw.Draw(im)
AF='#d97706'; AS='#2563eb'; NA='#7c3aed'
d.text((54,44),"The World's Most Generous Countries",font=F(44),fill=xl.INK)
d.text((54,106),'Share of take-home income people gave away in 2025',font=F(25,False),fill=xl.SUB)
d.text((54,142),'Charity + people in need + religious giving · 105 countries surveyed',font=F(19,False),fill=xl.MUTE)
tiers=[('No. 1','2.8%',[('NG','Nigeria','2.8%',AF,1)],'#fde68a','#fef3c7',190),
 ('2 – 5','2.0–2.4%',[('GH','Ghana','2.4%',AF,2),('EG','Egypt','2.3%',AF,3),('KE','Kenya','2.1%',AF,4),('IN','India','2.0%',AS,5)],'#fecaca','#fee2e2',200),
 ('6 – 10','1.7–1.9%',[('UG','Uganda','1.9%',AF,6),('PK','Pakistan','1.9%',AS,7),('ZM','Zambia','1.8%',AF,8),('TZ','Tanzania','1.8%',AF,9),('ZW','Zimbabwe','1.7%',AF,10)],'#c7d2fe','#e0e7ff',200),
 ('Big 3','where they land',[('US','USA','0.9%',NA,'47th'),('KR','South Korea','0.6%',AS,'below avg'),('JP','Japan','0.2%',AS,'last · 105th')],'#d1d5db','#f3f4f6',230)]
y=196; LX=54; LW=210; RX=LX+LW+14; RW=W-54-RX
for name,sub,items,c1,c2,h in tiers:
    # gradient band
    for k in range(LW):
        t=k/LW
        a=tuple(int(int(c1[i:i+2],16)*(1-t)+int(c2[i:i+2],16)*t) for i in (1,3,5))
        d.line((LX+k,y,LX+k,y+h-12),fill=a)
    d.rounded_rectangle((RX,y,RX+RW,y+h-12),radius=16,fill='white',outline='#ece7dc',width=2)
    d.text((LX+LW/2,y+(h-12)/2-16),name,font=F(40),fill=xl.INK,anchor='mm')
    d.text((LX+LW/2,y+(h-12)/2+26),sub,font=F(18,False),fill=xl.SUB,anchor='mm')
    n=len(items); cw=RW/max(n,1)
    big = n==1
    for i,(code,nm,val,col,rk) in enumerate(items):
        cx=RX+cw*(i+.5); r=62 if big else 44; cy=y+18+r
        if big: cx=RX+150; cy=y+(h-12)/2
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
        d.text((cx,cy),code,font=F(44 if big else 30),fill='white',anchor='mm')
        if isinstance(rk,int):
            d.ellipse((cx+r*0.55,cy-r-4,cx+r*0.55+34,cy-r+30),fill=xl.INK); d.text((cx+r*0.55+17,cy-r+13),str(rk),font=F(18),fill='white',anchor='mm')
        if big:
            d.text((cx+100,cy-40),nm,font=F(48),fill=xl.INK,anchor='lm')
            d.text((cx+100,cy+22),val,font=F(56),fill=AF,anchor='lm')
            d.text((cx+300,cy+26),'of income donated',font=F(22,False),fill=xl.SUB,anchor='lm')
        else:
            d.text((cx,cy+r+22),nm,font=F(21),fill=xl.INK,anchor='mm')
            d.text((cx,cy+r+52),val,font=F(26),fill=col if col!=NA else NA,anchor='mm')
            if not isinstance(rk,int): d.text((cx,cy+r+82),rk,font=F(17,False),fill=xl.MUTE,anchor='mm')
    y+=h
# continent strip
y+=6
d.text((54,y),'By continent (avg % of income)',font=F(22),fill=xl.INK); y+=40
bars=[('Africa',1.6,AF),('World avg',1.0,'#6b7280'),('Europe',0.6,'#0f766e')]
for nm,v,col in bars:
    d.text((54,y+16),nm,font=F(20,False),fill=xl.INK,anchor='lm')
    w=v/1.8*(W-54-230-80); d.rounded_rectangle((230,y,230+w,y+32),radius=8,fill=col)
    d.text((240+w,y+16),f'{v:.1f}%',font=F(20),fill=xl.INK,anchor='lm'); y+=44
y+=6
d.ellipse((54,y+4,68,y+18),fill=AF); d.text((76,y+11),'Africa',font=F(17,False),fill=xl.SUB,anchor='lm')
d.ellipse((150,y+4,164,y+18),fill=AS); d.text((172,y+11),'Asia',font=F(17,False),fill=xl.SUB,anchor='lm')
d.ellipse((230,y+4,244,y+18),fill=NA); d.text((252,y+11),'North America',font=F(17,False),fill=xl.SUB,anchor='lm')
y+=34
xl.notes(d,['Source: Charities Aid Foundation, World Giving Report 2026 (Jun 2026),',
 'giving in 2025, 60,443 respondents. US rank: CAF America. Korea: CAF data via GiveTimes.',
 'Ties shown in CAF order.'],y,x=54,size=16,gap=24)
xl.watermark(d,W,H,color='#8a8175')
n=48
if os.path.exists(str(ROOT / "infographic-48.png")) and len(sys.argv)>1: pass
im.save(str(ROOT / "infographic-48.png")); print('SAVED 48',y)
