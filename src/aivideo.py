from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1340
im,d=new(W,H)
header(d,"AI 영상 1초에 얼마? 1080p 가격표","11/30 기준 · 공식 API 가격 · 소리 포함 1080p · 가격 조사 2곳 대조")
R=1336
rows=[("MAGI-2","Sand.ai",0.08,"11/24 출시 · 최대 30초"),
("Veo 3.1 Lite","구글",0.08,""),
("Gemini Omni 1.2 Flash","구글",0.104,""),
("Veo 3.1 Fast","구글",0.12,""),
("Veo 3.1","구글",0.40,""),
("Seedance 2.5","바이트댄스",0.5686,"")]
y=172; bw=360; g=21; bh=190
boxes=[("1초 최저가","$0.08",["MAGI-2 · Veo 3.1 Lite","소리 포함 1080p"],GREEN),
("30초 영상 한 편","$2.40",["MAGI-2 기준","약 3,200원"],BLUE),
("최고가 대비","약 7.1배 쌈",["Seedance 2.5 $0.569/초","30초면 $17.06"],RED),
("X에 도는 $0.04","앱 할인가",["API 가격 아님","구독·멤버십 할인 기준"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=42)
y+=bh+34
d.text((48,y),"모델별 1초 가격과 길이별 비용",font=F(32),fill=INK)
d.text((560,y+8),"싼 순 · 달러 · 30초 원화는 1달러 1,336원(11/29 환율) 환산",font=F(21,False),fill=SUB)
y+=56
xs=[48,110,450,610,760,1000,1140,1280,1552]
cols=["#","모델","회사","1초","1초 비교","5초","10초","30초 (원화)"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=80
for i,(m,c,p,note) in enumerate(rows):
    col=GREEN if p<0.1 else (BLUE if p<0.2 else (ORANGE if p<0.5 else RED))
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+24,str(i+1),F(26),col)
    d.text((xs[1]+16,y+(12 if note else 23)),m,font=F(27),fill=INK)
    if note: d.text((xs[1]+16,y+48),note,font=F(19,False),fill=SUB)
    ct(d,(xs[2]+xs[3])/2,y+26,c,F(23,False),SUB)
    ps={0.104:"$0.104",0.5686:"$0.569"}.get(p,"$%.2f"%p)
    ct(d,(xs[3]+xs[4])/2,y+23,ps,F(28),col)
    bx=xs[4]+16; bl=210; L=max(8,int(bl*p/0.6))
    d.rounded_rectangle([bx,y+30,bx+L,y+50],radius=9,fill=col)
    ct(d,(xs[5]+xs[6])/2,y+25,"$%.2f"%(p*5),F(24,False),INK)
    ct(d,(xs[6]+xs[7])/2,y+25,"$%.2f"%(p*10),F(24,False),INK)
    ct(d,(xs[7]+xs[8])/2,y+12,"$%.2f"%(p*30),F(26),col)
    ct(d,(xs[7]+xs[8])/2,y+46,"약 {:,}원".format(int(round(p*30*R,-2))),F(19,False),SUB)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
y+=34
d.text((48,y),"알고 쓰면 좋은 것",font=F(28),fill=INK)
y+=48
tips=[("소리 끄면 반값","Veo 3.1 $0.40→$0.20 · Lite $0.08→$0.05",GREEN),
("해상도 낮추면 확 쌈","Seedance 2.5 720p $0.231 (1080p의 약 40%)",BLUE)]
for i,(a,b,c) in enumerate(tips):
    xx=48+i*762
    d.rounded_rectangle([xx,y,xx+742,y+78],radius=14,fill=ROW1,outline=c,width=3)
    d.text((xx+22,y+20),a,font=F(26),fill=c)
    d.text((xx+(230 if i==0 else 290),y+26),b,font=F(21,False),fill=INK)
y+=78+30
n=["* 가격: revid AI 영상 가격 지수(11/26)와 UGC Copilot 가격 지수(11월) 대조 · 구글은 Vertex AI, 시댄스는 BytePlus, MAGI-2는 Higgsfield API 공식가",
"* 실패·재생성도 따로 과금 · X의 $0.04/초는 YouArt 등 앱 구독 할인가(revid 확인) · 원화는 반올림한 참고값"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-22.png")
im.save(out); print(out,y,H)
