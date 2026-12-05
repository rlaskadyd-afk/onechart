from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1790
im,d=new(W,H)
header(d,"10월 '트리플 감소' 한 장 정리","국가데이터처 2026년 10월 산업활동동향 · 전월 대비 · 11/30 발표")
y=172; bw=360; g=21; bh=190
boxes=[("전산업 생산","-2.1%",["작년 10월 이후 최대 낙폭","지수 120.3 (2020=100)"],RED),
("소매판매(소비)","-4.2%",["2020년 7월 이후 최대","6년 3개월 만"],RED),
("설비투자","-0.9%",["기계류 -3.6%","운송장비 +7.5%"],ORANGE),
("반도체 생산","-7.4%",["5월(-10.0%) 이후 최대","9월엔 +19.2%였음"],BLUE)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=46)
y+=bh+34
d.text((48,y),"세부 항목 전월 대비 증감",font=F(32),fill=INK)
d.text((440,y+8),"가운데 선 = 0% · 오른쪽 초록 = 증가 · 왼쪽 빨강 = 감소",font=F(21,False),fill=SUB)
y+=56
groups=[("생산",[("광공업",-3.6),("반도체",-7.4),("기계장비",-7.2),("자동차",-5.3),("전자부품",6.5),("서비스업",-1.6),("도소매",-6.3),("전문·과학·기술",-5.7),("숙박·음식점",-3.1)]),
("소비",[("준내구재 (의복 등)",-6.6),("내구재 (통신기기·컴퓨터 등)",-5.9),("비내구재 (음식료품 등)",-2.6)]),
("투자·건설",[("운송장비 투자",7.5),("기계류 투자",-3.6),("토목",-8.0),("건설기성 전체",-5.6),("건축",-4.5)])]
rh=50; x0=48; x1=1552; gx=200; lx=560; cx=1060; half=430; mx=8.5
d.rectangle([x0,y,x1,y+50],fill=HEAD)
ct(d,(x0+gx)/2+24,y+10,"구분",F(24),INK); d.text((gx+40,y+10),"항목",font=F(24),fill=INK); ct(d,cx,y+10,"전월 대비 (%)",F(24),INK)
y+=50; top=y; k=0
for gname,items in groups:
    gy=y
    for n,v in items:
        d.rectangle([x0,y,x1,y+rh],fill=ROW1 if k%2==0 else ROW2); k+=1
        d.text((gx+40,y+11),n,font=F(24,False),fill=INK)
        L=int(half*abs(v)/mx); col=GREEN if v>0 else RED
        if v>0: d.rounded_rectangle([cx,y+13,cx+L,y+37],radius=8,fill=col); d.text((cx+L+12,y+9),f"+{v}%",font=F(25),fill=col)
        else:
            d.rounded_rectangle([cx-L,y+13,cx,y+37],radius=8,fill=col); t=f"{v}%"; w=d.textlength(t,font=F(25)); d.text((cx-L-12-w,y+9),t,font=F(25),fill=col)
        y+=rh
    gc={"생산":BLUE,"소비":ORANGE,"투자·건설":GOLD}[gname]
    d.rectangle([x0,gy,x0+8,y],fill=gc)
    ct(d,(x0+gx)/2+14,(gy+y)/2-16,gname,F(27),gc)
    d.line([x0,y,x1,y],fill=LINE,width=2)
d.line([cx,top,cx,y],fill=INK,width=2)
y+=34
d.text((48,y),"왜 이렇게 됐나 · 경기 신호",font=F(28),fill=INK)
y+=48
tw=742
cards=[("9월 반짝 반등 기저효과","9월 반도체 +19.2% · 자동차 +39.7% 급증 뒤 되돌림",BLUE),
("경기지수 동반 하락","동행 -0.4p · 선행 -0.4p · 같이 내린 건 1년 만",RED),
("공장 덜 돌았다","제조업 평균가동률 74.7% (-2.1%p)",ORANGE),
("소비 3품목군 다 감소","내구재·준내구재·비내구재 동반 감소 · 6개월 만",GOLD)]
for i,(a,b,c) in enumerate(cards):
    xx=48+(i%2)*(tw+20); yy=y+(i//2)*96
    d.rounded_rectangle([xx,yy,xx+tw,yy+82],radius=14,fill=ROW1,outline=c,width=3)
    d.text((xx+22,yy+10),a,font=F(25),fill=c)
    d.text((xx+22,yy+46),b,font=F(21,False),fill=INK)
y+=96*2+16
n=["* 출처: 국가데이터처 '2026년 10월 산업활동동향'(11/30) · 뉴스핌, 디지털타임스 보도 수치 대조 · 전월 대비 증감률",
"* 데이터처는 9월 증가의 기저효과가 컸고 반도체 생산 자체는 견조하다고 설명"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-23.png")
im.save(out); print(out,y,H)
