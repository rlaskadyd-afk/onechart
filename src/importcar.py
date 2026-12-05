from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1650
im,d=new(W,H)
header(d,"10월 수입차 브랜드 판매 순위 TOP 15","KAIDA 10월 신규등록 기준 · 11/4 발표 · 11월 실적은 12월 초 발표")
T=31117
rows=[("테슬라",9165,"미국"),("벤츠",6744,"독일"),("BMW",5633,"독일"),("볼보",1682,"스웨덴"),("BYD",1594,"중국"),
("렉서스",1346,"일본"),("토요타",1038,"일본"),("폭스바겐",950,"독일"),("포르쉐",768,"독일"),("미니",704,"영국·독일"),
("아우디",461,"독일"),("폴스타",244,"스웨덴·중국"),("랜드로버",231,"영국"),("지커",129,"중국"),("혼다",101,"일본")]
y=172; bw=360; g=21; bh=190
boxes=[("10월 수입차 전체","31,117대",["작년 10월보다 +29.3%","9월보다 -10.8%"],BLUE),
("테슬라 점유율","29.5%",["9,165대 · 브랜드 1위","벤츠+BMW 합보다 적음"],RED),
("모델 1위","모델Y 프리미엄",["5,501대","2위 벤츠 E 200 2,836대"],GREEN),
("1~10월 누적","310,846대",["작년 같은 기간보다 +24.6%","작년 같은 기간 249,412대"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40 if i==2 else 44)
y+=bh+34
d.text((48,y),"브랜드별 10월 등록 대수",font=F(32),fill=INK)
d.text((440,y+8),"점유율 = 브랜드 대수 ÷ 전체 31,117대 (반올림)",font=F(21,False),fill=SUB)
y+=56
xs=[48,110,360,540,720,1552]
cols=["#","브랜드","대수","점유율","판매량 비교"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=52
cc={"미국":RED,"독일":BLUE,"중국":ORANGE,"일본":GREEN}
for i,(b,n,c) in enumerate(rows):
    col=RED if b=="테슬라" else (BLUE if i<3 else (ORANGE if n>=1000 else GOLD))
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+11,str(i+1),F(25),RED if i<3 else MUTE)
    d.text((xs[1]+20,y+10),b,font=F(26),fill=INK)
    ct(d,(xs[2]+xs[3])/2,y+10,f"{n:,}",F(26),col)
    ct(d,(xs[3]+xs[4])/2,y+12,f"{n/T*100:.1f}%",F(24,False),INK)
    bx=xs[4]+20; bl=780; L=max(6,int(bl*n/9165))
    d.rounded_rectangle([bx,y+15,bx+L,y+37],radius=9,fill=col)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
y+=34
d.text((48,y),"10월 베스트셀링 모델 TOP 3",font=F(28),fill=INK)
y+=48
top=[("1","테슬라 모델Y 프리미엄","5,501대",RED),("2","벤츠 E 200","2,836대",BLUE),("3","테슬라 모델3","2,199대",RED)]
tw=488
for i,(r,m,n,c) in enumerate(top):
    xx=48+i*(tw+20)
    d.rounded_rectangle([xx,y,xx+tw,y+86],radius=14,fill=ROW1,outline=c,width=3)
    d.text((xx+22,y+20),r,font=F(36),fill=c)
    d.text((xx+70,y+14),m,font=F(25),fill=INK)
    d.text((xx+70,y+48),n,font=F(22,False),fill=SUB)
y+=86+30
n=["* 출처: 한국수입자동차협회(KAIDA) 10월 수입 승용차 신규등록(11/4) · 전자신문, 엠투데이, 오토뷰 보도 대조",
"* 중국 브랜드(BYD+지커) 합계 1,723대 · 11월 실적은 12월 초 KAIDA 발표 예정"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-24.png")
im.save(out); print(out,y,H)
