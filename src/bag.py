from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1390
im,d=new(W,H)
header(d,"비행기 짐 규정 한눈에","2026년 11월 · 국제선 일반석 · 일본·중국·동남아 기준")
cols=["항공사","가장 싼 운임 위탁","그 위 운임 위탁","기내 반입 (10kg)","위탁 1개 크기"]
xs=[48,290,640,1000,1340,1552]
top=185; hh=60
d.rectangle([48,top,1552,top+hh],fill=HEAD)
d.text((xs[0]+16,top+15),cols[0],font=F(24),fill=INK)
for i in range(1,5): ct(d,(xs[i]+xs[i+1])/2,top+15,cols[i],F(24),INK)
rows=[
("대한항공",("23kg 1개","(세이버 포함)",0),("23kg 1개","(일반석 동일)"),("가방+소지품","합쳐 10kg"),"세 변 합 158cm"),
("아시아나",("23kg 1개","",0),("23kg 1개","(일반석 동일)"),("가방 10kg","소지품 1개 별도"),"세 변 합 158cm"),
("제주항공",("베이직 0kg","",1),("스탠다드 15kg","BIZ LITE 30kg"),("가방+소지품","합쳐 10kg"),"세 변 합 158cm"),
("진에어",("15kg","(운임 구분 없음)",0),("15kg","(운임 구분 없음)"),("가방 10kg","일부 노선 12kg"),"세 변 합 203cm"),
("트리니티항공","옛 티웨이",),
("에어부산",("특가·이벤트 0kg","",1),("실속·일반 15kg",""),("가방 10kg","소지품 1개 별도"),"세 변 합 203cm"),
]
rows[4]=("트리니티항공",("이벤트 0kg","",1),("스마트 15kg","일반 20kg"),("가방+소지품","합쳐 10kg"),"세 변 합 203cm")
rh=104; y=top+hh
for i,r in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    nm=r[0]
    d.text((xs[0]+16,y+(rh-36)//2-(14 if nm=="트리니티항공" else 0)),nm,font=F(28),fill=INK)
    if nm=="트리니티항공": d.text((xs[0]+16,y+(rh-36)//2+26),"(옛 티웨이)",font=F(20,False),fill=SUB)
    a=r[1]; c=RED if a[2]==1 else (GREEN if a[2]==0 else INK)
    def cell(i,l1,l2,col):
        cx=(xs[i]+xs[i+1])/2
        if l2:
            ct(d,cx,y+20,l1,F(30),col); ct(d,cx,y+62,l2,F(21,False),SUB)
        else: ct(d,cx,y+34,l1,F(30),col)
    cell(1,a[0],a[1],c)
    cell(2,r[2][0],r[2][1],INK)
    cell(3,r[3][0],r[3][1],INK)
    cell(4,r[4],"",INK)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"빨강 = 가장 싼 운임에 위탁 수하물 없음(0kg) · 기내 가방 크기는 전부 55×40×20cm(세 변 합 115cm) 이내",font=F(20,False),fill=SUB)
y+=62
d.text((48,y),"티켓 사기 전에 이것만",font=F(34),fill=INK)
by=y+56; bw=486; g=22; bh=190
boxes=[
 ("싼 표 위탁 0kg","3곳",["제주항공 · 트리니티항공 · 에어부산","진에어는 모든 운임 15kg"],RED),
 ("기내 짐 무게","6곳 모두 10kg",["대한항공·제주항공·트리니티는 소지품 합산","아시아나·진에어·에어부산은 가방 기준"],BLUE),
 ("위탁 가방 크기 한도","158cm vs 203cm",["대한항공·아시아나·제주항공 158cm","진에어·트리니티·에어부산 203cm"],GREEN),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,by,xx+bw,by+bh,cc,a,b,c,bigsize=40)
y=by+bh+28
n=["* 일반 국제선(일본·중국·동남아) 기준이며 미주·괌·사이판·유럽·호주 등은 기준이 다름. 대한항공·아시아나 미주 노선은 일반석 23kg 2개(대한항공 세이버는 1개)",
"* 아시아나는 항공사 공식 안내 페이지, 트리니티항공(옛 티웨이)은 공식 무료 수하물 안내 페이지와 핀체커(10/27)·써니트립(11월)을 교차 확인",
"* 제주항공·진에어·에어부산은 핀체커·써니트립·아낌(9/4)이 같은 값을 적은 항목, 대한항공은 핀체커와 트래블와이즈 기준. 운임·노선별로 바뀌니 발권 전 재확인",
"출처: 아시아나항공 · 트리니티항공(티웨이) 공식 안내 · 핀체커 · 써니트립 · 아낌 · 트래블와이즈 · 론네(기내 규정)"]
notes(d,n,y)
watermark(d,W,H)
im.save(str(ROOT / "infographic-10.png")); print("10 ok",y,H)
