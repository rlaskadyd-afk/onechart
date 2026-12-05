from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys; sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F=xl.F
CAT={'P':('Performing arts','#7c3aed','#efe9fe'),'R':('Rituals & festivals','#c2410c','#fdede3'),
     'C':('Crafts, art & know-how','#0f766e','#e2f5f2'),'F':('Food','#be123c','#fde8ee'),'S':('Sports & games','#1d4ed8','#e5edfd')}
JP={2008:[('Kabuki','P'),('Bunraku puppetry','P'),('Nōgaku (Noh)','P')],
2009:[('Gagaku court music','P'),('Ainu dance','P'),('Daimokutate','P'),('Dainichido Bugaku','P'),('Akiu Taue Odori','P'),('Hayachine Kagura','P'),('Aenokoto rite','R'),('Ojiya/Echigo ramie','C')],
2010:[('Kumiodori','P'),('Yūki-tsumugi silk','C')],
2011:[('Sada Shin Noh','P'),('Mibu Hana Taue','R')],
2012:[('Nachi no Dengaku','P')],2013:[('Washoku','F')],2014:[('Washi paper','C')],
2016:[('Yama·Hoko·Yatai floats','R')],2018:[('Raiho-shin masked gods','R')],
2020:[('Wooden architecture skills','C')],2022:[('Furyu-odori','P')],2024:[('Sake (koji brewing)','F')],
2026:[('Shodo calligraphy  NEW','C')]}
KR={2008:[('Jongmyo royal rite','R'),('Gangneung Danoje','R'),('Pansori','P')],
2009:[('Cheoyongmu','P'),('Ganggangsullae','P'),('Yeongdeunggut','R'),('Yeongsanjae','R'),('Namsadang Nori','P')],
2010:[('Daemokjang carpentry','C'),('Gagok','P')],
2011:[('Taekkyeon','S'),('Hansan Mosi weaving','C'),('Jultagi tightrope','P')],
2012:[('Arirang','P')],2013:[('Kimjang (kimchi)','F')],2014:[('Nongak','P')],2015:[('Tugging rituals*','S')],
2016:[('Jeju Haenyeo divers','C')],2018:[('Ssireum wrestling*','S')],2020:[('Yeondeunghoe lanterns','R')],
2021:[('Falconry*','S')],2022:[('Talchum mask dance','P')],2024:[('Jang (soy sauces)','F')]}
assert sum(map(len,JP.values()))==24 and sum(map(len,KR.values()))==23
years=sorted(set(JP)|set(KR))
W=1080; X0=48; YW=92; CW=(W-X0*2-YW-16)//2; JX=X0+YW+8; KX=JX+CW+16
cf=F(17); CH=32; GAP=7
def layout(items,width):
    rows=[[]]; x=0
    for t,c in items:
        w=int(xl_d.textlength(t,font=cf))+24
        if x+w>width-16 and rows[-1]: rows.append([]); x=0
        rows[-1].append((t,c,x,w)); x+=w+GAP
    return rows
tmp=Image.new('RGB',(10,10)); xl_d=ImageDraw.Draw(tmp)
lay={y:(layout(JP.get(y,[]),CW),layout(KR.get(y,[]),CW)) for y in years}
rowh={y:max(len(a) if a[0] else 0,len(b) if b[0] else 0,1)*(CH+GAP)+14 for y,(a,b) in lay.items()}
top=330; H=top+sum(rowh.values())+250
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((X0,40),'Japan vs South Korea',font=F(54),fill=xl.INK)
d.text((X0,104),'Every UNESCO Intangible Cultural Heritage, 2008–2026',font=F(30),fill=xl.INK)
d.text((X0,150),"Japan's Shodo calligraphy was added Dec 1, 2026  →  Japan 24, Korea 23",font=F(21,False),fill=xl.SUB)
d.text((W-X0,52),'@n3wyork_kim',font=F(22),fill=xl.MUTE,anchor='ra')
# legend
lx=X0; ly=196
for k,(n,col,bg) in CAT.items():
    w=int(d.textlength(n,font=F(17,False)))+40
    d.rounded_rectangle((lx,ly,lx+w,ly+30),radius=15,fill=bg)
    d.ellipse((lx+10,ly+10,lx+20,ly+20),fill=col); d.text((lx+26,ly+15),n,font=F(17,False),fill=xl.INK,anchor='lm'); lx+=w+10
# header
hy=250
d.rounded_rectangle((JX,hy,JX+CW,hy+64),radius=12,fill='#bc002d')
d.rounded_rectangle((KX,hy,KX+CW,hy+64),radius=12,fill='#0f3c96')
d.text((JX+20,hy+32),'JAPAN',font=F(30),fill='white',anchor='lm'); d.text((JX+CW-20,hy+32),'24',font=F(40),fill='white',anchor='rm')
d.text((KX+20,hy+32),'SOUTH KOREA',font=F(30),fill='white',anchor='lm'); d.text((KX+CW-20,hy+32),'23',font=F(40),fill='white',anchor='rm')
d.text((X0+YW/2,hy+32),'Year',font=F(20),fill=xl.MUTE,anchor='mm')
y=top+8
for i,yr in enumerate(years):
    h=rowh[yr]
    if i%2==0: d.rectangle((X0,y,W-X0,y+h),fill='#f6f8fb')
    d.text((X0+YW/2,y+7+CH/2),str(yr),font=F(22),fill=xl.INK,anchor='mm')
    for col_x,rows in ((JX,lay[yr][0]),(KX,lay[yr][1])):
        for r,row in enumerate(rows):
            for t,c,x,w in row:
                n,colr,bg=CAT[c]; cy=y+7+r*(CH+GAP)
                new='NEW' in t
                fillbg=colr if new else bg
                d.rounded_rectangle((col_x+8+x,cy,col_x+8+x+w,cy+CH),radius=9,fill=fillbg,outline=colr if not new else None,width=1)
                d.text((col_x+8+x+12,cy+CH/2),t,font=cf,fill='white' if new else xl.INK,anchor='lm')
    y+=h
d.line((X0,y,W-X0,y),fill=xl.LINE,width=2)
# category totals
def tot(D):
    out={k:0 for k in CAT}
    for v in D.values():
        for _,c in v: out[c]+=1
    return out
tj,tk=tot(JP),tot(KR); y+=22
d.text((X0,y),'By category',font=F(22),fill=xl.INK); y+=40
for lab,tt,x in (('JP',tj,JX),('KR',tk,KX)):
    bx=x+8; scale=(CW-70)/24
    d.text((x-40,y+14),lab,font=F(18),fill=xl.MUTE,anchor='lm') if False else None
    for k in CAT:
        if tt[k]==0: continue
        w=tt[k]*scale; d.rectangle((bx,y,bx+w,y+30),fill=CAT[k][1])
        if w>26: d.text((bx+w/2,y+15),str(tt[k]),font=F(17),fill='white',anchor='mm')
        bx+=w
    d.text((bx+10,y+15),'JP' if lab=='JP' else 'KR',font=F(17),fill=xl.MUTE,anchor='lm')
y+=56
xl.notes(d,['* Multinational inscription shared with other countries (Ssireum jointly with North Korea). Representative List only.',
 'Sources: UNESCO ICH country pages & decision 21.COM 7.b.8; Kyodo, Nikkei (Dec 1, 2026). Categories: OneChart grouping.'],y,x=X0,size=16,gap=26)
xl.watermark(d,W,H)
import os
n=47
while os.path.exists(f'{ROOT}/infographic-{n}.png'): n+=1
im.save(f'{ROOT}/infographic-{n}.png'); print(n,H,tj,tk)
