from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
W,H=1600,1460
im=Image.new("RGB",(W,H),"#0f1420"); d=ImageDraw.Draw(im)
def ct(x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)

d.text((60,36),"한국 테슬라 트림 비교",font=F(60),fill="#ffffff")
hf=F(28)
d.text((62,108),"@n3wyork_kim",font=hf,fill="#e8edf7")
hw=d.textlength("@n3wyork_kim",font=hf)
d.text((62+hw+18,112),"모델3·모델Y · 2026년 11월 · 판매가·국고·인증거리·제로백",font=F(24,False),fill="#9aa5b8")

cols=["트림","판매가","국고 보조금","구간","국비 반영가","인증 복합","겨울","0-100","구동"]
xs=[48,428,588,748,848,1018,1168,1298,1428,1552]

top=185; hh=64; rh=92
d.rectangle([48,top,1552,top+hh],fill="#1f2a44")
for i,c in enumerate(cols):
    if i==0: d.text((xs[0]+16,top+16),c,font=F(24),fill="#cfd8ea")
    else: ct((xs[i]+xs[i+1])/2,top+16,c,F(24),"#cfd8ea")

# rows: name, sub, price, subidy, band, after, range, winter, accel, drive
# flags for color: cheapest price, full subsidy, longest range, fastest
rows=[
 ("모델3 RWD","세단 · 5인승 · LFP","4,699만","168만","전액","4,531만","431km","365km","6.2초","RWD"),
 ("모델3 프리미엄 LR","세단 · 5인승 · NCM","5,999만","210만","50%","5,789만","551km","419km","5.2초","RWD"),
 ("모델3 퍼포먼스","세단 · 5인승 · AWD","6,999만","200만","50%","6,799만","477km","413km","3.1초","AWD"),
 ("모델Y 프리미엄 RWD","SUV · 5인승 · LFP","4,999만","170만","전액","4,829만","400km","302km","5.9초","RWD"),
 ("모델Y 프리미엄 LR","SUV · 5인승 · NCM","6,699만","210만","50%","6,489만","523km","396km","4.3초","AWD"),
 ("모델Y L","SUV · 6인승 · AWD","7,299만","215만","50%","7,084만","560km","478km","4.5초","AWD"),
]
cheap="#2ecc71"; exp="#ff6b6b"; gold="#ffd166"; fullc="#5b9bff"
y=top+hh
for ri,r in enumerate(rows):
    bg="#161d2e" if ri%2==0 else "#1a2236"
    d.rectangle([48,y,1552,y+rh],fill=bg)
    d.text((xs[0]+16,y+12),r[0],font=F(28),fill="#ffffff")
    d.text((xs[0]+16,y+52),r[1],font=F(18,False),fill="#8693ab")
    # price
    pc=cheap if r[2]=="4,699만" else (exp if r[2]=="7,299만" else "#e8edf7")
    ct((xs[1]+xs[2])/2,y+26,r[2],F(30),pc)
    ct((xs[2]+xs[3])/2,y+26,r[3],F(30),"#e8edf7")
    bc=fullc if r[4]=="전액" else "#9aa5b8"
    ct((xs[3]+xs[4])/2,y+26,r[4],F(30),bc)
    ct((xs[4]+xs[5])/2,y+26,r[5],F(30),"#e8edf7")
    rc=cheap if r[6]=="560km" else "#e8edf7"
    ct((xs[5]+xs[6])/2,y+26,r[6],F(30),rc)
    wc="#ff8b6b" if r[7]=="302km" else "#e8edf7"
    if r[7]=="478km": wc=cheap
    ct((xs[6]+xs[7])/2,y+26,r[7],F(30),wc)
    ac=gold if r[8]=="3.1초" else "#e8edf7"
    ct((xs[7]+xs[8])/2,y+26,r[8],F(30),ac)
    ct((xs[8]+xs[9])/2,y+26,r[9],F(28),"#cfd8ea")
    y+=rh

d.text((48,y+14),"초록 = 그 열에서 제일 유리 · 주황/빨강 = 겨울 최단·판매가 최고 · 파랑 = 보조금 전액(기본가 5,300만 미만) · 노랑 = 제일 빠른 제로백",font=F(20,False),fill="#8693ab")

sy=y+70
d.text((48,sy),"한눈에 보면",font=F(34),fill="#ffffff")
boxes=[
 ("국비 빼면 최저","4,531만 원","모델3 RWD · 국고 168만","#2ecc71"),
 ("인증 복합 최장","560km","모델Y L · 겨울도 478km","#5b9bff"),
 ("제로백 최단","3.1초","모델3 퍼포먼스 · AWD","#ffd166"),
]
bx=48; bw=486; gapx=22
for i,(a,b,c,col) in enumerate(boxes):
    x0=bx+i*(bw+gapx)
    d.rounded_rectangle([x0,sy+55,x0+bw,sy+240],radius=18,fill="#161d2e",outline=col,width=3)
    ct(x0+bw/2,sy+72,a,F(24),"#cfd8ea")
    ct(x0+bw/2,sy+112,b,F(56),col)
    ct(x0+bw/2,sy+190,c,F(22,False),"#8693ab")

notes=[
"* 판매가는 테슬라코리아 주문 화면(부가세 포함, 옵션·탁송·취등록세 별도). 2026.7.1 인상 후 금액이고, 11월에도 그대로라는 확인이 여러 곳 있음",
"* 국고 보조금·인증 주행(상온/저온)은 환경부 KENCIS·무공해차 통합누리집, ETRcar 기준일 2026-11-27. 지자체 보조금·예산 소진은 ev.or.kr에서 확인",
"* 0-100은 테슬라코리아 주문 화면 표기(션샤인카 2026-11-04 확인). 제조사 표기 주행(430·538·458·400·505·543km)은 인증값과 다를 수 있음",
"* 2026 보조금 구간: 기본가 5,300만 미만 전액, 5,300만~8,500만 미만 50%. 모델3 RWD 2027년형 인증(452km)은 표의 431km와 별개",
"출처: 연합뉴스(7/1 인상) · 중앙일보(11/5, 모델3 시작가) · ETRcar(가격·KENCIS·국고, 11/27) · 겟차(11/23) · 션샤인카(주문화면 11/4)"
]
nf=F(20,False)
fy=1140
for i,t in enumerate(notes):
    d.text((48,fy+i*34),t,font=nf,fill="#7d8aa3")

wm="@n3wyork_kim"
wmf=F(52)
wm_w=d.textlength(wm,font=wmf)
d.text((W-48-wm_w, H-32-52), wm, font=wmf, fill="#f4f6fb")
im.save(str(ROOT / "infographic-3.png"))
print("saved 3", im.size, "table_end", y, "boxes_end", sy+240, "fy", fy, "wm", W-48-wm_w)
