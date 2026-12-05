from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xc import *
W,H=1600,1520
im,d=new(W,H)
header(d,"스마트폰 256GB 가격순","2026년 11월 · 갤럭시 S26 시리즈 vs 아이폰 · 원")
rows=[("아이폰 17e",1150000,"A"),("갤럭시 S26",1403600,"S"),("아이폰 17",1450000,"A"),
("갤럭시 S26+",1601600,"S"),("아이폰 에어",1790000,"A"),("갤럭시 S26 울트라",1947000,"S"),
("아이폰 18 프로",1990000,"A"),("아이폰 18 프로 맥스",2190000,"A")]
colr={"A":"#e8edf7","S":"#5b9bff"}
# legend
d.rectangle([60,168,84,192],fill=colr["S"]); d.text((94,164),"삼성 갤럭시",font=F(24),fill="#cfd8ea")
d.rectangle([260,168,284,192],fill=colr["A"]); d.text((294,164),"애플 아이폰",font=F(24),fill="#cfd8ea")
x0=470; maxw=780; top=215; rh=80
mx=2190000
for i,(n,p,k) in enumerate(rows):
    y=top+i*rh
    d.rectangle([48,y,1552,y+rh-6],fill="#161d2e" if i%2==0 else "#1a2236")
    d.text((64,y+20),n,font=F(30),fill="#ffffff")
    w=int(maxw*p/mx)
    d.rectangle([x0,y+14,x0+w,y+rh-20],fill=colr[k])
    rt(d,1536,y+18,f"{p:,}",F(36),"#ffffff")
    d.text((x0+w+14,y+24),"",font=F(20),fill="#fff")
y=top+len(rows)*rh+10
d.text((48,y),"256GB 모델 기준 · 삼성 가격은 삼성닷컴 기준가, 애플은 애플 코리아 자급제가",font=F(20,False),fill="#8693ab")
y+=50
d.text((48,y),"그래서 얼마나 올랐나",font=F(34),fill="#ffffff")
by=y+56; bw=486; g=22; bh=215
boxes=[
 ("갤럭시 S26 (10/1 인상)","+149,600원",["출시 1,254,000 → 현재 1,403,600","S26 시리즈 3종 같은 폭 인상"],"#5b9bff"),
 ("아이폰 17 (9월 이후)","+160,000원",["출시 1,290,000 → 현재 1,450,000","애플 코리아 판매가 기준"],"#e8edf7"),
 ("같은 급 가격 차이","46,400원 · 43,000원",["S26 vs 17 : 46,400원","울트라 vs 18 프로 : 43,000원"],"#ffd166"),
]
for i,(a,b,c,col) in enumerate(boxes):
    xx=48+i*(bw+g)
    box(d,xx,by,xx+bw,by+bh,col,a,b,c,bigsize=44 if i<2 else 36)
y=by+bh+30
d.text((48,y),"접는 아이폰 iPhone Duo는 3,290,000원부터 (애플 코리아, 저장용량별 가격은 별도)",font=F(22),fill="#cfd8ea")
y+=52
n=["* 출시가는 삼성전자 뉴스룸(2/26)·애플 뉴스룸(2025.9)의 공식 발표값. 현재가는 삼성닷컴·애플 코리아 구입 페이지(11/14 확인)",
"* 갤럭시 S26+ 1,601,600원, 울트라 1,947,000원은 공식 출시가(1,452,000·1,797,400)에 10/1 통신 3사 안내 인상폭 149,600원을 더한 값",
"* 아이폰 에어 1,790,000원, 17e 1,150,000원은 애플 코리아 '부터' 표기, 18 프로·프로 맥스는 애플 코리아 256GB 가격",
"출처: 애플 코리아 구입 페이지 · 애플 뉴스룸 · 삼성전자 뉴스룸 · 싸당(10/1 인상 정리) · 초코머그(11/14)"]
ey=notes(d,n,y)
lw=watermark(d,W,H)
im.save(str(ROOT / "infographic-5.png"))
print("5 ok",ey,H-84)
