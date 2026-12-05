from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1300
im,d=new(W,H)
header(d,"유럽 1~10월 판매 TOP 10, 모델Y 2위","Dataforce 집계 · 2026년 1~10월 유럽 신차 등록 · 1위와 차이 5,218대")
rows=[("다치아 산데로",181080,-10.7),("테슬라 모델Y",175862,51.6),("폭스바겐 골프",168263,2.6),("폭스바겐 T-록",162492,-9.1),
("르노 클리오",157728,-15.5),("토요타 야리스 크로스",155194,-1.3),("폭스바겐 티구안",154662,-6.3),("푸조 208",153225,-4.4),
("푸조 2008",135389,-8.6),("시트로엥 C3",133863,-2.7)]
y=172; bw=360; g=21; bh=190
boxes=[("1위 산데로와 차이","5,218대",["산데로 181,080대","모델Y 175,862대"],BLUE),
("모델Y 작년 대비","+51.6%",["TOP 10 중 증가폭 최대","산데로는 -10.7%"],RED),
("9월 한 달 모델Y","40,971대",["9월 한 달 등록","이걸로 누적 1위 찍었었음"],GREEN),
("10월 한 달 모델Y","8,309대",["10월 월간 31위","산데로 17,812대로 1위 탈환"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c)
y+=bh+34
d.text((48,y),"모델별 1~10월 누적 등록 대수",font=F(32),fill=INK)
d.text((520,y+8),"막대 = 1위 181,080대 기준 비율",font=F(21,False),fill=SUB)
y+=56
xs=[48,110,470,680,860,1552]
cols=["#","모델","누적 등록","작년 대비","판매량 비교"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=58
for i,(m,n,p) in enumerate(rows):
    tes = "테슬라" in m
    col=RED if tes else (BLUE if i<3 else MUTE)
    d.rectangle([48,y,1552,y+rh],fill="#fdecec" if tes else (ROW1 if i%2==0 else ROW2))
    ct(d,(xs[0]+xs[1])/2,y+13,str(i+1),F(26),RED if i<3 else MUTE)
    d.text((xs[1]+20,y+12),m,font=F(27),fill=INK)
    ct(d,(xs[2]+xs[3])/2,y+12,f"{n:,}",F(27),col)
    ct(d,(xs[3]+xs[4])/2,y+13,f"{p:+.1f}%",F(25),GREEN if p>0 else RED)
    bx=xs[4]+20; bl=650; L=int(bl*n/181080)
    d.rounded_rectangle([bx,y+17,bx+L,y+41],radius=10,fill=RED if tes else ("#9db8e8" if i<3 else "#c9d1de"))
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
y+=30
d.text((48,y),"TOP 10 중 작년보다 늘어난 차: 모델Y(+51.6%), 골프(+2.6%) 딱 2대",font=F(27),fill=INK)
y+=56
n=["* 출처: Dataforce 1~10월 유럽 등록 집계 · Newsauto(11/24), Magazyn Auto, EV News Desk 보도 대조",
"* 남은 11~12월 실적으로 연간 1위가 갈림 · 모델Y는 분기 말 달(12월)에 몰리는 패턴"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=f"{ROOT}/infographic-{max(nums)+1}.png"
assert not os.path.exists(out)
im.save(out); print(out,y,H)
