from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1620
im,d=new(W,H)
header(d,"GTA 6 나라별 가격, 한국은 싼 편?","11/30 기준 · PS5 디지털 스탠다드 · PS·MS 스토어 표시가 · 원화는 11/29 환율 환산")
rows=[("일본","¥9,800",82048,102811),("인도","Rs 5,999",86200,107753),("한국","₩89,800",89800,112800),
("캐나다","CA$109.99",103137,131267),("튀르키예","3,999 TL",105146,131439),("미국","$79.99",106829,133539),
("브라질","R$449.90",107546,131450),("싱가포르","S$109",112787,140725),("호주","A$129.95",115470,142128),
("독일·프랑스 등","€79.99",116927,146162),("영국","£69.99",122487,157488),("스위스","CHF 79.90",127653,159607),("노르웨이","NOK 949",129471,162214)]
y=172; bw=360; g=21; bh=190
boxes=[("한국 스탠다드","89,800원",["얼티밋 112,800원","차이 23,000원"],BLUE),
("미국보다","약 16% 쌈",["미국 $79.99","= 약 106,829원"],GREEN),
("첫 주 판매(추정)","5,300만 장",["매출 약 47억 달러","Alinea Analytics 추정"],RED),
("50시간 넘게 한 사람","약 700만 명",["100시간 이상 약 25만 명","출시 1주 기준"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=42)
y+=bh+34
d.text((48,y),"13개국 스탠다드 가격 (싼 순)",font=F(32),fill=INK)
d.text((520,y+8),"원화 환산 · 막대 = 스탠다드 · 오른쪽 = 얼티밋",font=F(21,False),fill=SUB)
y+=56
xs=[48,110,330,560,760,1330,1552]
cols=["#","나라","현지 가격","원화 환산","스탠다드 가격 비교","얼티밋(원)"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=58
bx=xs[4]+20; bl=530; lo=70000; hi=132000
for i,(n,loc,s,u) in enumerate(rows):
    kr=n=="한국"
    d.rectangle([48,y,1552,y+rh],fill="#e8f0ff" if kr else (ROW1 if i%2==0 else ROW2))
    if kr: d.rectangle([48,y,1552,y+rh],outline=BLUE,width=3)
    ct(d,(xs[0]+xs[1])/2,y+13,str(i+1),F(25),BLUE if kr else MUTE)
    d.text((xs[1]+18,y+12),n,font=F(26),fill=BLUE if kr else INK)
    ct(d,(xs[2]+xs[3])/2,y+14,loc,F(24,False),INK)
    col=BLUE if kr else (GREEN if s<100000 else (ORANGE if s<115000 else RED))
    ct(d,(xs[3]+xs[4])/2,y+12,f"{s:,}",F(26),col)
    L=int(bl*(s-lo)/(hi-lo))
    d.rounded_rectangle([bx,y+18,bx+L,y+40],radius=10,fill=col)
    ct(d,(xs[5]+xs[6])/2,y+14,f"{u:,}",F(24,False),INK)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((bx,y+6),"막대는 7만원부터 시작",font=F(18,False),fill=MUTE)
y+=44
d.text((48,y),"한 줄 요약",font=F(28),fill=INK)
y+=48
summ=[("최저 일본","¥9,800 · 약 82,048원 (한국보다 약 7,800원 쌈)",GREEN),
("최고 노르웨이","NOK 949 · 약 129,471원 (한국보다 약 4만원 비쌈)",RED)]
for i,(a,b,c) in enumerate(summ):
    xx=48+i*762
    d.rounded_rectangle([xx,y,xx+742,y+78],radius=14,fill=ROW1,outline=c,width=3)
    d.text((xx+22,y+20),a,font=F(27),fill=c)
    d.text((xx+215,y+25),b,font=F(22,False),fill=INK)
y+=78+30
n=["* 가격: Endgame Tools(11/29 PS·MS 스토어 표시가)와 TotalGTA 표 대조 · 한국은 PS 스토어 화면 직접 확인 · 미국/유로/영국은 Take-Two 발표·스토어 대조",
"* 원화 환산은 Endgame Tools 11/29 환율 기준 · 세금 별도 국가 있음 · 판매량·플레이 시간은 Alinea Analytics 추정치(Polygon·GTA6 Track 보도)"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-21.png")
im.save(out); print(out,y,H)
