from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1680
im,d=new(W,H)
header(d,"2026 KBO 시즌 한 장 정리","정규시즌 144경기 최종 순위 + 포스트시즌 결과")
rows=[(1,"KT",90,5,49,"0.647","-","한국시리즈 준우승"),
(2,"삼성",83,3,58,"0.589","8.0","한국시리즈 우승"),
(3,"KIA",79,2,63,"0.556","12.5","플레이오프 탈락"),
(4,"LG",78,1,65,"0.545","14.0","준플레이오프 탈락"),
(5,"두산",73,5,66,"0.525","17.0","와일드카드 탈락"),
(6,"SSG",65,5,74,"0.468","25.0",""),
(7,"롯데",64,3,77,"0.454","27.0",""),
(8,"NC",64,2,78,"0.451","27.5",""),
(9,"한화",57,4,83,"0.407","33.5",""),
(10,"키움",50,4,90,"0.357","40.5","")]
xs=[48,130,300,500,640,760,1060,1552]
cols=["순위","구단","승-무-패","승률","게임차","승률 막대","포스트시즌"]
top=185; hh=58
d.rectangle([48,top,1552,top+hh],fill=HEAD)
for i,c in enumerate(cols):
    ct(d,(xs[i]+xs[i+1])/2,top+14,c,F(24),INK)
rh=64; y=top+hh
for i,(rk,t,w,dr,l,pct,gb,ps) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+16,str(rk),F(30),INK)
    ct(d,(xs[1]+xs[2])/2,y+16,t,F(30),INK)
    ct(d,(xs[2]+xs[3])/2,y+17,f"{w}-{dr}-{l}",F(28),INK)
    ct(d,(xs[3]+xs[4])/2,y+16,pct,F(30),INK)
    ct(d,(xs[4]+xs[5])/2,y+17,gb,F(28),INK)
    bw=int(280*float(pct)/0.647)
    col=BLUE if rk<=5 else "#9aa5b8"
    d.rectangle([xs[5]+20,y+18,xs[5]+20+bw,y+rh-18],fill=col)
    if ps:
        c=GREEN if "우승" in ps and "준" not in ps else (GOLD if "준우승" in ps else SUB)
        ct(d,(xs[6]+xs[7])/2,y+16,ps,F(27),c)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"파랑 막대 = 가을야구 진출 5팀 · 승률 막대는 1위 KT(0.647) 기준 길이",font=F(20,False),fill=SUB)
y+=58
d.text((48,y),"포스트시즌 경기별 점수",font=F(34),fill=INK)
y+=54
ps=[("와일드카드 결정전","LG 1승 · 두산 0승","LG 4-1 두산 (1차전)",BLUE),
("준플레이오프 (5전 3선승)","KIA 3승 · LG 0승","KIA 5-1 · 6-3 · 13-1 LG",BLUE),
("플레이오프 (5전 3선승)","삼성 3승 · KIA 2승","삼성 기준 1-5 · 8-3 · 6-4 · 2-4 · 6-1",BLUE),
("한국시리즈 (7전 4선승)","삼성 4승 · KT 1승","삼성 기준 7-8 · 3-2(12회) · 5-1 · 10-5 · 12-1",GREEN)]
for i,(a,b,c,cc) in enumerate(ps):
    d.rectangle([48,y,1552,y+74],fill=ROW1 if i%2==0 else ROW2)
    d.rectangle([48,y,56,y+74],fill=cc)
    d.text((72,y+20),a,font=F(27),fill=INK)
    d.text((520,y+20),b,font=F(27),fill=INK)
    d.text((860,y+22),c,font=F(25,False),fill=INK)
    y+=74
d.line([48,y,1552,y],fill=LINE,width=2)
y+=34
bw=486; g=22; bh=190
boxes=[
 ("정규시즌 1위 KT","90승 · 한국시리즈 1승 4패",["2위 삼성과 승차 8.0경기","한국시리즈에서 삼성에 준우승"],GOLD),
 ("삼성 한국시리즈 우승","12년 만 · 통산 9번째",["1차전 내주고 4연승","통산 첫 업셋 우승"],GREEN),
 ("시리즈 MVP 구자욱","타율 0.500",["20타수 10안타 · 1홈런","6타점 · 5득점"],BLUE),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=34 if i==0 else 40)
y+=bh+28
n=["* 순위·승무패·승률·승차는 KBO 공식 팀 순위(정규시즌 종료 10/12, 연합뉴스 최종순위 표와 동일) 기준",
"* 포스트시즌 점수는 KBO 공식 기사와 2026 KBO 포스트시즌 기록(위키백과, 야구나라) 기준. 플레이오프와 한국시리즈 점수는 삼성 득점을 앞에 적음",
"* 업셋 우승·통산 9번째 우승·MVP 기록은 KBO 공식 기사와 연합뉴스 11/8 기사 기준"]
notes(d,n,y)
watermark(d,W,H)
im.save(str(ROOT / "infographic-11.png")); print("11 ok",y,H)
