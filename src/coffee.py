from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1500
im,d=new(W,H)
header(d,"아메리카노 한 잔 얼마?","2026년 11월 · 프랜차이즈 기본 사이즈 정가 · 원")
rows=[("컴포즈커피",1500,1800),("메가커피",1700,2000),("빽다방",1700,2000),("더벤티",1500,2000),
("이디야",3200,3200),("스타벅스",4700,4700),("투썸플레이스",4700,4700),("파스쿠찌",4700,4700),("할리스",4700,4700),("커피빈",5000,5000)]
xs=[48,380,610,840,1180,1552]
cols=["브랜드","HOT","ICE","하루 1잔씩 1년 (ICE×365일)","ICE 가격 막대"]
top=185; hh=60
d.rectangle([48,top,1552,top+hh],fill=HEAD)
d.text((xs[0]+16,top+15),cols[0],font=F(24),fill=INK)
for i in (1,2): ct(d,(xs[i]+xs[i+1])/2,top+15,cols[i],F(24),INK)
ct(d,(xs[3]+xs[4])/2,top+15,cols[3],F(22),INK)
ct(d,(xs[4]+xs[5])/2,top+15,cols[4],F(24),INK)
rh=78; y=top+hh
mx=5000
for i,(n,h,ic) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((xs[0]+16,y+20),n,font=F(30),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+22,f"{h:,}",F(30),INK)
    c=GREEN if ic==1800 else (RED if ic==5000 else INK)
    ct(d,(xs[2]+xs[3])/2,y+22,f"{ic:,}",F(32),c)
    ct(d,(xs[3]+xs[4])/2,y+22,f"{ic*365:,}원",F(30),c)
    w=int(300*ic/mx); col=GREEN if ic<=2000 else (BLUE if ic<4000 else ORANGE)
    d.rectangle([xs[4]+20,y+20,xs[4]+20+w,y+rh-22],fill=col)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"초록 = 조사 브랜드 중 ICE 최저 · 빨강 = 최고 · 1년 비용은 정가×365일 계산값(할인·쿠폰 제외)",font=F(20,False),fill=SUB)
y+=62
d.text((48,y),"그래서 얼마나 차이?",font=F(34),fill=INK)
by=y+56; bw=486; g=22; bh=190
boxes=[
 ("스타벅스 vs 메가커피","2,700원 차이",["4,700원 vs 2,000원 (ICE 기준)","2.35배"],ORANGE),
 ("하루 1잔, 1년이면","985,500원 차이",["스타벅스 1,715,500원","메가커피 730,000원"],BLUE),
 ("4,700원이면 메가커피","2잔 + 700원",["ICE 2,000원 × 2 = 4,000원","스타벅스 1잔값으로 2잔"],GREEN),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,by,xx+bw,by+bh,cc,a,b,c,bigsize=40)
y=by+bh+28
n=["* 가격은 2026.11.15 기준 아맵리카노(전국 매장 메뉴판 집계)와 2026.11.09 기준 커피꿀딜(HOT·ICE 기본 정가)이 같은 값을 적은 브랜드만 실음",
"* 백화점·휴게소·역사 같은 특수 입점 매장은 더 비쌀 수 있고, 컵 크기는 브랜드마다 다름(음료량 비교 아님)",
"출처: 아맵리카노(amapricano.com, 11/15) · 커피꿀딜(coffeehoneydeal.com, 11/09)"]
notes(d,n,y)
watermark(d,W,H)
im.save(str(ROOT / "infographic-9.png")); print("9 ok",y,H)
