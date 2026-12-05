from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1640
im,d=new(W,H)
header(d,"2026 게임기 가격 얼마나 올랐나","국내 희망소비자가격 기준 · 인상 전 → 지금")
rows=[("PS5 디지털 에디션",598000,858000,"5/1"),
("PS5 디스크(일반)",748000,948000,"5/1"),
("PS5 프로",1118000,1298000,"5/1"),
("닌텐도 스위치 2",648000,758000,"9/1"),
("스위치 OLED",415000,465000,"5/25"),
("스위치 일반",360000,410000,"5/25"),
("스위치 라이트",249800,279800,"5/25")]
xs=[48,360,560,760,940,1060,1170,1552]
cols=["모델","인상 전","지금","오른 돈","인상률","적용일","인상 전(회색) → 지금 막대"]
top=180; hh=58
d.rectangle([48,top,1552,top+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,top+14,c,F(23),INK)
rh=70; y=top+hh; mx=1298000
for i,(n,a,b,dt) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((70,y+17),n,font=F(28),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+18,f"{a:,}원",F(27,False),SUB)
    ct(d,(xs[2]+xs[3])/2,y+17,f"{b:,}원",F(28),INK)
    ct(d,(xs[3]+xs[4])/2,y+18,f"+{b-a:,}",F(27),RED)
    p=round((b-a)/a*100)
    col=RED if p>=25 else (ORANGE if p>=15 else GOLD)
    ct(d,(xs[4]+xs[5])/2,y+17,f"{p}%",F(28),col)
    ct(d,(xs[5]+xs[6])/2,y+18,dt,F(26,False),INK)
    L=350; x0=xs[6]+15
    d.rectangle([x0,y+16,x0+int(L*b/mx),y+rh-16],fill=col)
    d.rectangle([x0,y+16,x0+int(L*a/mx),y+rh-16],fill="#a3acbb")
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"인상률은 반올림 · 적용일은 모두 2026년 · 쿠팡 등 실제 판매가는 출고가와 다를 수 있음",font=F(20,False),fill=SUB)
y+=60
d.text((48,y),"같이 오른 것들",font=F(34),fill=INK)
y+=56
ext=[("닌텐도 스위치 온라인 개인 1개월","4,900원","5,900원","+1,000원",BLUE),
("닌텐도 스위치 온라인 패밀리 플랜","37,900원","47,900원","+10,000원",BLUE),
("엑스박스 시리즈 X 1TB (미국 가격)","$499 (2020 출시)","$799.99 (2026.8.1~)","+60%",RED),
("엑스박스 시리즈 S 512GB (미국 가격)","$299 (2020 출시)","$499.99 (2026.8.1~)","+67%",RED)]
for i,(a,b,c,dd,cc) in enumerate(ext):
    d.rectangle([48,y,1552,y+68],fill=ROW1 if i%2==0 else ROW2)
    d.rectangle([48,y,56,y+68],fill=cc)
    d.text((72,y+18),a,font=F(26),fill=INK)
    d.text((640,y+19),b,font=F(25,False),fill=SUB)
    d.text((900,y+19),"→",font=F(25),fill=INK)
    d.text((950,y+18),c,font=F(26),fill=INK)
    ct(d,1440,y+18,dd,F(27),cc)
    y+=68
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"엑스박스는 한국 공식 출고가가 따로 안 나와서 마이크로소프트 미국 권장가로 넣음 · 2TB 시리즈 X는 단종",font=F(20,False),fill=SUB)
y+=62
bw=486; g=22; bh=196
boxes=[("제일 많이 오른 건","PS5 디지털 +43%",["59만8천 → 85만8천원","디스크판과 차이 15만 → 9만원"],RED),
("스위치 2","+11만원",["64만8천 → 75만8천원","9월 1일부터 적용"],ORANGE),
("PS5 프로","129만8천원",["5월 1일부터","인상 전보다 18만원 비쌈"],BLUE)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40)
y+=bh+26
n=["* PS5 가격은 플레이스테이션 블로그 공식 공지(4/27 업데이트)와 연합뉴스 4/27 기사 기준",
"* 스위치 2·스위치 1세대·스위치 온라인 요금은 한국닌텐도 발표를 다룬 연합뉴스·ZDNet·게임메카 기사 기준",
"* 엑스박스 미국 가격은 엑스박스 와이어 발표를 정리한 보도(연합뉴스 6/29, GamTrend 10/27) 기준"]
y=notes(d,n,y)
watermark(d,W,H)
im.save(str(ROOT / "infographic-14.png")); print("ok",y,H)
