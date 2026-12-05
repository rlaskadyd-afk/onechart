from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1440
im,d=new(W,H)
header(d,"테슬라 로보택시 8개 도시 크기 순위","11/30 기준 · 무인(안전요원 없음) 운행 구역 · 테슬라 공지·현지 보도 대조")
K=2.59
cities=[("오스틴","텍사스",443,"11/9 확장 272→443 (+63%)",RED),
("샌안토니오","텍사스",275,"11/9 신규 오픈",ORANGE),
("휴스턴","텍사스",254,"",ORANGE),
("댈러스","텍사스",150,"11/25 확장 82→150 (+83%) · 11/19 사이버캡 운행",BLUE),
("포트워스","텍사스",143,"11/3 신규 오픈",BLUE),
("마이애미","플로리다",59,"11/16 확장 31→59 (+92%)",GREEN),
("올랜도","플로리다",26,"",GREEN),
("탬파","플로리다",24,"",GREEN)]
tot=sum(c[2] for c in cities); totk=round(tot*K)
y=172; bw=360; g=21; bh=190
boxes=[("8개 도시 합계",f"약 {totk:,}㎢",[f"{tot:,} 제곱마일",f"서울 면적의 약 {totk/605:.1f}배"],BLUE),
("1위 오스틴",f"{round(443*K):,}㎢",["443 제곱마일",f"서울의 약 {443*K/605:.1f}배"],RED),
("운행 시간","24시간",["8개 도시 전부","11월 중순부터"],GREEN),
("사이버캡 가격","$29,990",["핸들·페달 없는 2인승","12월 텍사스 인도 예정"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=42)
y+=bh+34
d.text((48,y),"도시별 무인 운행 면적",font=F(32),fill=INK)
d.text((410,y+8),"큰 순서 · 1제곱마일 = 2.59㎢ 환산 · 점선 = 서울 전체(605㎢)",font=F(21,False),fill=SUB)
y+=56
xs=[48,110,260,400,540,680,1552]
cols=["#","도시","주","제곱마일","㎢","면적 비교 · 11월 변화"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=78
bx=xs[5]+24; bl=820; mx=1200
top=y
for i,(n,s,m,note,col) in enumerate(cities):
    km=round(m*K)
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+22,str(i+1),F(26),RED if i<3 else MUTE)
    ct(d,(xs[1]+xs[2])/2,y+21,n,F(27),INK)
    ct(d,(xs[2]+xs[3])/2,y+24,s,F(22,False),SUB)
    ct(d,(xs[3]+xs[4])/2,y+21,f"{m:,}",F(27),INK)
    ct(d,(xs[4]+xs[5])/2,y+21,f"{km:,}",F(27),col)
    L=max(6,int(bl*km/mx))
    d.rounded_rectangle([bx,y+12,bx+L,y+36],radius=10,fill=col)
    if note: d.text((bx,y+44),note,font=F(20,False),fill=SUB)
    y+=rh
sx=bx+int(bl*605/mx)
for yy in range(top-6,y,14): d.line([sx,yy,sx,yy+7],fill=INK,width=2)
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((sx-50,y+6),"서울 605㎢",font=F(20),fill=INK)
y+=36
d.text((48,y),"한 줄 요약",font=F(28),fill=INK)
y+=48
summ=[("텍사스 5곳",f"{443+275+254+150+143:,} 제곱마일 · 전체의 {round((443+275+254+150+143)/tot*100)}%",ORANGE),
("플로리다 3곳",f"{59+26+24} 제곱마일 · 마이애미가 올랜도+탬파 합보다 큼",GREEN)]
for i,(a,b,c) in enumerate(summ):
    xx=48+i*762
    d.rounded_rectangle([xx,y,xx+742,y+78],radius=14,fill=ROW1,outline=c,width=3)
    d.text((xx+22,y+20),a,font=F(28),fill=c)
    d.text((xx+210,y+24),b,font=F(23,False),fill=INK)
y+=78+30
n=["* 면적은 테슬라 발표 지도 기준 광고 면적 · 실제 승하차 가능 구역은 이보다 작을 수 있음 (Not a Tesla App 분석)",
"* Not a Tesla App(11/9·11/25), Teslarati(11/17), X 뉴스 요약(11/3~11/26) 대조 · 샌안토니오는 274~275로 보도돼 275 표기"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-20.png")
im.save(out); print(out,y,H)
