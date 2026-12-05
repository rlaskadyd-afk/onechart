from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1590
im,d=new(W,H)
header(d,"인기가요 1위 점수표","SBS 인기가요 11/29 · 11월 마지막 주 1위 후보 3팀 · 점")
cats=[("온라인 음원","50%",5000),("SNS","20%",2000),("음반","10%",1000),("온에어","10%",1000),("시청자 사전투표","5%",500),("실시간 앱 투표","5%",500)]
acts=[("머무르 (MEOMURU)","꿈꾸던 어른이 되었나요?",[4883,0,0,113,1,0],"#1b62d6"),
("아일릿 (ILLIT)","체포하겠어",[3755,569,11,188,31,280],"#c2185b"),
("투모로우바이투게더 (TXT)","Angel Bite",[1041,2000,1000,0,179,500],"#6a3fc8")]
tot=[sum(a[2]) for a in acts]
assert tot==[4997,4834,4720],tot
# stacked bars
ccol=["#1b62d6","#e08a00","#128a43","#8a1c1c","#7a7f8c","#c2185b"]
top=190
d.text((48,top),"항목별 점수가 쌓인 총점",font=F(32),fill=INK)
# legend
lx=48; ly=top+48
for (n,p,mx),c in zip(cats,ccol):
    d.rectangle([lx,ly+4,lx+22,ly+26],fill=c); d.text((lx+30,ly),f"{n} {p}",font=F(21),fill=INK)
    lx+=30+d.textlength(f"{n} {p}",font=F(21))+28
y=ly+52; bx=48; maxw=1000; scale=maxw/5000
for (n,song,vals,col),t in zip(acts,tot):
    d.text((bx,y),n,font=F(28),fill=INK)
    d.text((bx+d.textlength(n,font=F(28))+14,y+4),f"「{song}」",font=F(22,False),fill=SUB)
    yy=y+44; x=bx
    for v,c in zip(vals,ccol):
        w=v*scale
        if w>0.5: d.rectangle([x,yy,x+w,yy+44],fill=c)
        x+=w
    d.text((x+16,yy+3),f"{t:,}점",font=F(34),fill=INK)
    y+=122
y+=0
# table
top=y+6; hh=56
xs=[48,430,690,950,1210,1552]
cols=["항목","배점(만점)","머무르","아일릿","TXT"]
d.rectangle([48,top,1552,top+hh],fill=HEAD)
d.text((xs[0]+16,top+13),cols[0],font=F(24),fill=INK)
for i in range(1,5): ct(d,(xs[i]+xs[i+1])/2,top+13,cols[i],F(24),INK)
rh=58; y=top+hh
for i,(n,p,mx) in enumerate(cats):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((xs[0]+16,y+13),f"{n} ({p})",font=F(26),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+13,f"{mx:,}",F(26),SUB)
    vs=[a[2][i] for a in acts]
    for j,v in enumerate(vs):
        c=GREEN if v==max(vs) else (MUTE if v==0 else INK)
        ct(d,(xs[j+2]+xs[j+3])/2,y+11,f"{v:,}",F(30),c)
    y+=rh
d.rectangle([48,y,1552,y+rh+4],fill=HEAD)
d.text((xs[0]+16,y+14),"총점",font=F(28),fill=INK)
ct(d,(xs[1]+xs[2])/2,y+14,"10,000",F(26),SUB)
for j,t in enumerate(tot):
    ct(d,(xs[j+2]+xs[j+3])/2,y+11,f"{t:,}",F(34),GREEN if t==max(tot) else INK)
y+=rh+4
d.text((48,y+10),"초록 = 그 항목 1등 · 회색 0 = 0점 · 총점 10,000은 항목별 배점 비율(50·20·10·10·5·5%)을 만점으로 환산한 값",font=F(20,False),fill=SUB)
y+=58
bw=486; g=22; bh=190
boxes=[
 ("머무르 총점 중 음원 비중","97.7%",["4,883점 / 4,997점","음반·SNS·실시간 투표는 0점"],BLUE),
 ("1위와 2위 차이","163점",["머무르 4,997점 · 아일릿 4,834점","TXT는 4,720점으로 3위"],GREEN),
 ("TXT는 팬덤 항목 만점","SNS·음반·투표",["SNS 2,000 · 음반 1,000 · 실시간 500","그래도 음원이 1,041점이라 3위"],"#6a3fc8"),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40 if i<2 else 34)
y+=bh+26
n=["* 점수는 한국경제·머니투데이·서울신문·OSEN·OBC 11/29 보도 기준(각 팀 항목별 점수가 일치). 순위 산정은 음원 50·SNS 20·음반 10·온에어 10·사전투표 5·실시간 5%",
"* 머무르는 작곡·프로듀싱팀 글로리웨이브가 사람이 주제와 가사를 만들고 AI 음악 생성 서비스 수노(Suno)로 멜로디·보컬을 구현한 프로젝트로 보도됨",
"* 환산 만점(10,000점)과 항목별 만점은 배점 비율로 계산한 값"]
ey=notes(d,n,y)
H=ey+84
im=im.crop((0,0,W,H)) if H<im.size[1] else im
d=ImageDraw.Draw(im)
watermark(d,W,im.size[1])
# safe save: next free number, never overwrite
n=15
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
out=f"{ROOT}/infographic-{n}.png"
assert not os.path.exists(out)
im.save(out); print(out, im.size, ey)
