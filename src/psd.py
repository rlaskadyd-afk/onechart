from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F=xl.F
W,H=1080,1262
OUT=str(ROOT / "infographic-58.png")
im=Image.new('RGB',(W,H),'#fffdf8'); d=ImageDraw.Draw(im)
KR='#2563eb'; JP='#dc2626'; SG='#ef4444'; TW='#1d4ed8'; HK='#be123c'; FR='#1e3a8a'; GB='#334155'; US='#0f172a'; DE='#525252'
d.text((54,40),"Which Subways Have Platform Doors?",font=F(46),fill=xl.INK)
d.text((54,104),'Stations with platform screen doors or gates, as of Dec 2026  (year = network completed)',font=F(22,False),fill=xl.SUB)
tiers=[
 ('Every','station',[('SEL','Seoul Lines 1–8','262 / 262 · 2009',KR),('BSN','Busan Metro','all lines · 2016',KR),('SIN','Singapore MRT','all · 2012',SG),('TPE','Taipei Metro','all · 2018',TW),
   ('HKG','Hong Kong MTR','heavy rail · 2025',HK),('TOE','Toei Subway','106 / 106 · 2024',JP),('TKM','Tokyo Metro','180 / 180 · 2026',JP),('OSA','Osaka Metro','134 / 134 · 2026',JP)],'#bbf7d0','#dcfce7',350),
 ('Some','lines only',[('PAR','Paris Metro','Lines 1, 4, 14',FR),('LON','London Tube','8 of 272 stations',GB),('JRE','JR East (Tokyo)','78 stations so far',JP),('JPN','Japan, all rail','14.2% of platforms',JP)],'#fde68a','#fef3c7',190),
 ('None','',[('NYC','New York Subway','0 of 472 stations',US),('BER','Berlin U-Bahn','0 · none planned',DE)],'#fecaca','#fee2e2',190),
]
y=160; LX=54; LW=180; RX=LX+LW+14; RW=W-54-RX
for name,sub,items,c1,c2,h in tiers:
    for k in range(LW):
        t=k/LW
        a=tuple(int(int(c1[i:i+2],16)*(1-t)+int(c2[i:i+2],16)*t) for i in (1,3,5))
        d.line((LX+k,y,LX+k,y+h-14),fill=a)
    d.rounded_rectangle((RX,y,RX+RW,y+h-14),radius=16,fill='white',outline='#ece7dc',width=2)
    if sub:
        d.text((LX+LW/2,y+(h-14)/2-16),name,font=F(38),fill=xl.INK,anchor='mm')
        d.text((LX+LW/2,y+(h-14)/2+24),sub,font=F(19,False),fill=xl.SUB,anchor='mm')
    else:
        d.text((LX+LW/2,y+(h-14)/2),name,font=F(38),fill=xl.INK,anchor='mm')
    per=4; cw=RW/per
    for i,(code,nm,val,col) in enumerate(items):
        rr,cc=divmod(i,per)
        cx=RX+cw*(cc+.5); r=38; cy=y+20+r+rr*166
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
        d.text((cx,cy),code,font=F(22),fill='white',anchor='mm')
        d.text((cx,cy+r+21),nm,font=F(21),fill=xl.INK,anchor='mm')
        d.text((cx,cy+r+49),val,font=F(17,False),fill=xl.SUB,anchor='mm')
    y+=h
# callouts
y+=6
d.rounded_rectangle((54,y,W-54,y+96),radius=16,fill='#eff6ff',outline='#93c5fd',width=2)
d.text((76,y+28),'Seoul: what doors did',font=F(22),fill='#1d4ed8',anchor='lm')
d.text((76,y+66),'Avg 37.1 subway deaths a year before doors → 0.4 after · zero in 2025',font=F(21,False),fill=xl.INK,anchor='lm')
y+=110
d.rounded_rectangle((54,y,W-54,y+96),radius=16,fill='#fff7ed',outline='#fdba74',width=2)
d.text((76,y+28),'Japan: the gap',font=F(22),fill='#c2410c',anchor='lm')
d.text((76,y+66),'2,830 of 19,974 platforms (14.2%) · 53.5% at stations with 100k+ riders/day',font=F(21,False),fill=xl.INK,anchor='lm')
y+=118
xl.notes(d,['Sources: Seoul Metropolitan Govt, Korea Herald; Tokyo Metro (Mar 2026); Toei (Feb 2024); Osaka Metro (Mar 2026);',
 'MTR (May 2025); LTA Singapore; Taipei Metro; Busan Transportation Corp; JR East (Mar 2025); Japan MLIT (FY2024);',
 'RATP; TfL (Jubilee line); MTA (3-station pilot shelved); BVG. Japan % counts platforms, not stations.'],y,x=54,size=15,gap=21)
xl.watermark(d,W,H)
assert not os.path.exists(OUT) or 'force' in sys.argv
im.save(OUT); print('SAVED',y+21*3)
