from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F=xl.F
W,H=1080,1350
OUT=str(ROOT / "infographic-54.png")
im=Image.new('RGB',(W,H),'#fffdf8'); d=ImageDraw.Draw(im)
SOV='#dc2626'; USA='#2563eb'; OWN='#a16207'; JPH='#f59e0b'
d.text((54,40),"The Race to Space, Country by Country",font=F(44),fill=xl.INK)
d.text((54,102),'The order in which countries first sent one of their citizens into space',font=F(24,False),fill=xl.SUB)
# legend
ly=146
for x,col,t in [(54,OWN,'own rocket'),(210,SOV,'rode a Soviet / Russian rocket'),(560,USA,'rode a US Space Shuttle')]:
    d.ellipse((x,ly,x+18,ly+18),fill=col); d.text((x+26,ly+9),t,font=F(19,False),fill=xl.SUB,anchor='lm')
tiers=[
 ('No. 1','1961',[('SU','Soviet Union','1961 · Gagarin',OWN,1)],'#fde68a','#fef3c7',118),
 ('2 – 5','1961–1978',[('US','USA','1961 · Shepard',OWN,2),('CS','Czechoslovakia','1978 · Remek',SOV,3),('PL','Poland','1978 · Hermaszewski',SOV,4),('DD','East Germany','1978 · Jähn',SOV,5)],'#fecaca','#fee2e2',148),
 ('6 – 10','1979–1981',[('BG','Bulgaria','1979 · Ivanov',SOV,6),('HU','Hungary','1980 · Farkas',SOV,7),('VN','Vietnam','1980 · Pham Tuan',SOV,8),('CU','Cuba','1980 · Tamayo',SOV,9),('MN','Mongolia','1981 · Gürragchaa',SOV,10)],'#c7d2fe','#e0e7ff',148),
 ('11 – 20','1981–1988',[('RO','Romania','1981 · Prunariu',SOV,11),('FR','France','1982 · Chrétien',SOV,12),('DE','West Germany','1983 · Merbold',USA,13),('IN','India','1984 · Sharma',SOV,14),('CA','Canada','1984 · Garneau',USA,15),
   ('SA','Saudi Arabia','1985 · Al Saud',USA,16),('NL','Netherlands','1985 · Ockels',USA,17),('MX','Mexico','1985 · Neri Vela',USA,18),('SY','Syria','1987 · Faris',SOV,19),('AF','Afghanistan','1988 · Mohmand',SOV,20)],'#bbf7d0','#dcfce7',252),
 ('21 – 30','1990–1999',[('JP','Japan','1990 · Akiyama',SOV,21),('GB','UK','1991 · Sharman',SOV,22),('AT','Austria','1991 · Viehböck',SOV,23),('RU','Russia','1992 · Kaleri',OWN,24),('BE','Belgium','1992 · Frimout',USA,25),
   ('IT','Italy','1992 · Malerba',USA,26),('CH','Switzerland','1992 · Nicollier',USA,'26='),('UA','Ukraine','1997 · Kadenyuk',USA,28),('ES','Spain','1998 · Duque',USA,29),('SK','Slovakia','1999 · Bella',SOV,30)],'#e9d5ff','#f3e8ff',252),
]
y=184; LX=54; LW=200; RX=LX+LW+14; RW=W-54-RX
for name,sub,items,c1,c2,h in tiers:
    for k in range(LW):
        t=k/LW
        a=tuple(int(int(c1[i:i+2],16)*(1-t)+int(c2[i:i+2],16)*t) for i in (1,3,5))
        d.line((LX+k,y,LX+k,y+h-12),fill=a)
    d.rounded_rectangle((RX,y,RX+RW,y+h-12),radius=16,fill='white',outline='#ece7dc',width=2)
    d.text((LX+LW/2,y+(h-12)/2-16),name,font=F(38),fill=xl.INK,anchor='mm')
    d.text((LX+LW/2,y+(h-12)/2+24),sub,font=F(18,False),fill=xl.SUB,anchor='mm')
    n=len(items)
    if n==1:
        code,nm,val,col,rk=items[0]; cx=RX+80; cy=y+(h-12)/2; r=40
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col); d.text((cx,cy),code,font=F(30),fill='white',anchor='mm')
        d.text((cx+66,cy-20),'Soviet Union',font=F(34),fill=xl.INK,anchor='lm')
        d.text((cx+66,cy+22),'Yuri Gagarin · Vostok 1 · 12 April 1961',font=F(21,False),fill=xl.SUB,anchor='lm')
    else:
        per=5; cw=RW/per
        rows=(n+per-1)//per
        for i,(code,nm,val,col,rk) in enumerate(items):
            rr,cc=divmod(i,per)
            cx=RX+cw*(cc+.5); r=29; cy=y+14+r+rr*118
            if code=='JP':
                d.rounded_rectangle((cx-cw/2+5,cy-r-8,cx+cw/2-5,cy+r+56),radius=12,fill='#fff7e6',outline=JPH,width=3)
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
            d.text((cx,cy),code,font=F(22),fill='white',anchor='mm')
            rs=str(rk); bw=max(28,d.textlength(rs,font=F(15))+12)
            bx=cx+r*0.55
            d.rounded_rectangle((bx,cy-r-6,bx+bw,cy-r+20),radius=13,fill=xl.INK); d.text((bx+bw/2,cy-r+7),rs,font=F(15),fill='white',anchor='mm')
            d.text((cx,cy+r+17),nm,font=F(18),fill=xl.INK,anchor='mm')
            d.text((cx,cy+r+43),val,font=F(15,False),fill=xl.SUB,anchor='mm')
    y+=h
# Japan callout
y+=4
d.rounded_rectangle((54,y,W-54,y+86),radius=16,fill='#fff7e6',outline=JPH,width=3)
d.text((76,y+24),'36 years ago today · 2 Dec 1990',font=F(22),fill='#b45309',anchor='lm')
d.text((76,y+60),'TV reporter Toyohiro Akiyama (TBS) became the first Japanese in space, on Soyuz TM-11',font=F(19,False),fill=xl.INK,anchor='lm')
y+=98
d.text((54,y),'Later firsts:',font=F(20),fill=xl.INK)
d.text((190,y),'China 33rd (2003, own rocket) · South Korea 38th (2008) · UAE 41st (2019)',font=F(19,False),fill=xl.SUB)
y+=30
d.text((190,y),'55 countries have now had a citizen fly to space',font=F(19,False),fill=xl.SUB)
y+=36
xl.notes(d,['Sources: Wikipedia, Timeline of space travel by nationality (UTC dates),',
 'cross-checked with WorldSpaceFlight.com chronology of first flights.',
 'Successor states counted separately. #26 is a tie (same flight).'],y,x=54,size=15,gap=21)
xl.watermark(d,W,H)
assert not os.path.exists(OUT) or 'force' in sys.argv
im.save(OUT); print('SAVED',y+44)
