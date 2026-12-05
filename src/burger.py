from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
rows=[("치즈버거","맥도날드",3200,5000),("불고기버거","맥도날드",3800,5500),("데리버거","롯데리아",3800,6300),
("통새우버거","맘스터치",4100,6600),("불고기버거","맘스터치",4200,6700),("불고기버거","롯데리아",5100,7500),
("싸이버거","맘스터치",5200,7700),("빅맥","맥도날드",5700,7600),("클래식 치즈버거","롯데리아",5700,8000),
("징거버거","KFC",5900,8100),("타워버거","KFC",6900,9100),("와퍼","버거킹",7400,9600),
("치즈와퍼","버거킹",8000,10200),("한우불고기버거","롯데리아",9200,11200)]
rows.sort(key=lambda r:(r[2],r[3]))
rh=60; top=185; hh=58
H=top+hh+len(rows)*rh+800
W=1600
im,d=new(W,H)
header(d,"버거 단품 vs 세트 가격","2026년 11월 · 매장 정가 · 원")
xs=[48,400,600,780,960,1180,1552]
cols=["메뉴","브랜드","단품","세트","세트 추가금","단품 가격 막대"]
d.rectangle([48,top,1552,top+hh],fill=HEAD)
d.text((xs[0]+16,top+14),cols[0],font=F(24),fill=INK)
for i in range(1,6): ct(d,(xs[i]+xs[i+1])/2,top+14,cols[i],F(24),INK)
y=top+hh
lo=min(r[2] for r in rows); hi=max(r[2] for r in rows)
big={"빅맥","와퍼","싸이버거","징거버거"}
for i,(m,b,s,t) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((xs[0]+16,y+13),m,font=F(28),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+15,b,F(26),SUB)
    c=GREEN if s==lo else (RED if s==hi else INK)
    ct(d,(xs[2]+xs[3])/2,y+14,f"{s:,}",F(30),c)
    c2=GREEN if t==min(r[3] for r in rows) else (RED if t==max(r[3] for r in rows) else INK)
    ct(d,(xs[3]+xs[4])/2,y+14,f"{t:,}",F(30),c2)
    ct(d,(xs[4]+xs[5])/2,y+15,f"+{t-s:,}",F(28),BLUE)
    bw=int(330*s/hi)
    colr={"맥도날드":"#d4a017","롯데리아":"#d3302f","맘스터치":"#e07b00","KFC":"#8a1c1c","버거킹":"#1b62d6"}[b]
    d.rectangle([xs[5]+20,y+16,xs[5]+20+bw,y+rh-16],fill=colr)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"초록 = 가장 쌈 · 빨강 = 가장 비쌈 · 막대 색은 브랜드(맥도날드 노랑, 롯데리아 빨강, 맘스터치 주황, KFC 갈색, 버거킹 파랑) · 단품 오름차순",font=F(20,False),fill=SUB)
y+=62
d.text((48,y),"숫자로 보면",font=F(34),fill=INK)
by=y+56; bw=486; g=22; bh=190
boxes=[
 ("단품 가장 쌈 vs 가장 비쌈","약 2.9배",["맥도날드 치즈버거 3,200원","롯데리아 한우불고기버거 9,200원"],RED),
 ("빅맥 vs 와퍼 (단품)","1,700원 차이",["빅맥 5,700원","와퍼 7,400원"],BLUE),
 ("단품 → 세트 추가금","1,700~2,500원",["맥도날드 불고기버거 +1,700원","맘스터치 싸이버거 +2,500원"],GREEN),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,by,xx+bw,by+bh,cc,a,b,c,bigsize=40)
y=by+bh+28
n=["* 단품·세트 가격은 한국물가정보 패스트푸드 가격표 기준. 빅맥·와퍼·싸이버거·롯데리아 불고기버거는 K메뉴판(11/9), 한우불고기버거는 롯데이츠와도 같음",
"* 세트 추가금은 세트 가격에서 단품 가격을 뺀 계산값. 세트 구성(감자·음료 크기)은 브랜드마다 다르고 매장·배달앱 가격은 다를 수 있음",
"* 대표 메뉴가 브랜드마다 달라 같은 종류 버거끼리 비교한 것은 아님"]
ey=notes(d,n,y)
im=im.crop((0,0,W,ey+90)); H=ey+90
d=ImageDraw.Draw(im)
watermark(d,W,H)
im.save(str(ROOT / "infographic-13.png")); print("13 ok",ey,H)
