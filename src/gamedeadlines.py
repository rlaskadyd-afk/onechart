from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=1760
im,d=new(W,H)
header(d,"게임 연말 마감 캘린더","11/30(월)~1/5(화) · PS Plus 월간 게임 + 스팀 어워드·겨울 세일 · 한국시간")
PS="#1b62d6"; ST="#0f766e"; AW="#b45309"
# ---- gantt ----
gx0=390; gx1=1540; days=37  # day0 = 11/30
def X(day): return gx0+(gx1-gx0)*day/days
top=190
d.text((48,top),"한눈에 보는 일정",font=F(32),fill=INK)
ty=top+54
# axis header
d.rectangle([48,ty,1552,ty+44],fill=HEAD)
marks=[(0,"11/30"),(7,"12/7"),(14,"12/14"),(21,"12/21"),(28,"12/28"),(35,"1/4")]
for dd_,lab in marks:
    ct(d,X(dd_),ty+8,lab,F(20),INK)
d.text((64,ty+8),"항목",font=F(22),fill=INK)
rows=[
 ("PS Plus 11월 게임 받기",PS,"point",1,1,"오늘(11/30) 마감"),
 ("PS Plus 12월 게임 받기",PS,"bar",1,36,"12/1(화) ~ 1/4(월)"),
 ("스팀 어워드 후보 추천",AW,"point",1.125,1.125,"12/1(화) 03:00 마감"),
 ("스팀 겨울 세일",ST,"bar",18.125,36.125,"12/18(금) 03:00 ~ 1/5(화) 03:00"),
 ("스팀 어워드 본투표",AW,"bar",18.125,34.125,"12/18 ~ 1/3(일) 03:00"),
]
y=ty+44; rh=64
for i,(lab,c,kind,a,b,txt) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((64,y+17),lab,font=F(26),fill=INK)
    # grid lines
    for dd_,_ in marks: d.line([X(dd_),y,X(dd_),y+rh],fill=LINE,width=1)
    if kind=="bar":
        d.rounded_rectangle([X(a),y+14,X(b),y+rh-14],radius=10,fill=c)
        tw=d.textlength(txt,font=F(22))
        if X(b)-X(a)>tw+30: d.text((X(a)+16,y+19),txt,font=F(22),fill="#ffffff")
        else: d.text((X(b)+12,y+19),txt,font=F(22),fill=INK)
    else:
        cx=X(a)
        d.polygon([(cx,y+12),(cx+16,y+rh/2),(cx,y+rh-12),(cx-16,y+rh/2)],fill=c)
        d.text((cx+26,y+19),txt,font=F(22),fill=INK)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"세로선은 7일 간격 · 한국시간 새벽 3시는 스팀(태평양 시간 오전 10시) 기준 환산 · 스팀 겨울 세일은 정확히 18일(432시간)",font=F(19,False),fill=SUB)
y+=58
# ---- two cards ----
cw=738; ch=510; cx0=48; cx1=48+cw+28
def card(x,yy,title,col):
    d.rounded_rectangle([x,yy,x+cw,yy+ch],radius=18,fill="#f6f8fb",outline=col,width=4)
    d.rectangle([x+4,yy+4,x+cw-4,yy+58],fill=col)
    d.text((x+22,yy+13),title,font=F(28),fill="#ffffff")
card(cx0,y,"PS Plus 한국 월간 게임",PS)
card(cx1,y,"스팀 어워드 2026 명예의 전당 후보 10",AW)
# PS card content
px=cx0+22; py=y+76
d.text((px,py),"11월 게임 · 11/30(월)까지 받기",font=F(23),fill=RED); py+=40
for g,pl in [("Dead Island 2",""),("툼 레이더 IV-VI 리마스터",""),("Monster Train 2","")]:
    d.text((px+10,py),"· "+g,font=F(26),fill=INK); py+=38
py+=8
d.text((px,py),"12월 게임 · 12/1(화) ~ 1/4(월)",font=F(23),fill=GREEN); py+=40
for g,pl in [("드래곤볼 제노버스 2","PS5·PS4"),("Hello Neighbor (헬로 네이버)","PS5·PS4")]:
    d.text((px+10,py),"· "+g,font=F(26),fill=INK)
    d.text((px+10+d.textlength("· "+g,font=F(26))+14,py+5),pl,font=F(20,False),fill=SUB); py+=38
py+=12
d.line([px,py,cx0+cw-22,py],fill=LINE,width=2); py+=14
d.text((px,py),"글로벌 12월 라인업은 다름",font=F(22),fill=INK); py+=34
d.text((px,py),"토니 호크 프로 스케이터 3+4 · 드래곤볼 제노버스 2",font=F(21,False),fill=SUB); py+=30
d.text((px,py),"어메네시아: 더 벙커 (한국 라인업에는 없음)",font=F(21,False),fill=SUB)
# awards card
hof=["GTA 5","더 위쳐 3: 와일드 헌트","PUBG: 배틀그라운드","세키로: 섀도우 다이 트와이스","레드 데드 리뎀션 2","바이오하자드 빌리지","엘든 링","발더스 게이트 3","검은 신화: 오공","할로우 나이트: 실크송"]
ax=cx1+22; ay=y+76
d.text((ax,ay),"10주년 기념 신설 부문 · 역대 수상작 중 투표",font=F(22),fill=INK); ay+=40
for i,g in enumerate(hof):
    col_=i%2; row_=i//2
    xx=ax+col_*350; yy=ay+row_*46
    d.rounded_rectangle([xx,yy,xx+338,yy+38],radius=10,fill="#ffffff",outline=LINE,width=2)
    fs=21 if len(g)<=16 else 18
    d.text((xx+12,yy+(38-fs-6)//2),g,font=F(fs),fill=INK)
ay+=5*46+16
d.line([ax,ay,cx1+cw-22,ay],fill=LINE,width=2); ay+=14
d.text((ax,ay),"시상 부문 총 14개 · 최종 후보 5개씩 본투표",font=F(22),fill=INK); ay+=34
d.text((ax,ay),"투표 마감과 동시에 수상작 발표(1/3 03:00)",font=F(21,False),fill=SUB)
y+=ch+28
bw=486; g_=22; bh=186
boxes=[
 ("오늘 마감","PS Plus 11월 게임 3종",["Dead Island 2 · 툼 레이더 IV-VI 리마스터","Monster Train 2 · 11/30(월)까지"],RED),
 ("스팀 겨울 세일까지","D-18",["12/18(금) 새벽 3시 시작(한국시간)","1/5(화) 새벽 3시 종료"],ST),
 ("한국 PS Plus 12월","2종 (글로벌은 3종)",["드래곤볼 제노버스 2 + Hello Neighbor","토니 호크 3+4·어메네시아는 한국 제외"],PS),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g_); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=34)
y+=bh+26
n=["* PS Plus: 소니 인터랙티브 엔터테인먼트 코리아 12월 월간 게임 발표(PlayStation.Blog 한국어 11/26, 게임인 11/27). 글로벌 라인업은 PlayStation.Blog 11/25",
"* 스팀: Steamworks 2026 겨울 할인 문서(12/17~1/4 오전 10시 태평양 시간)와 스팀 어워드 2026 페이지, 게임동아 11/24 보도. 한국시간은 17시간 차이로 환산한 값",
"* D-18은 11/30 기준 12/18까지 남은 일수. 일정은 Valve·소니 사정으로 바뀔 수 있음"]
ey=notes(d,n,y)
H=ey+80
im=im.crop((0,0,W,H)) if H<im.size[1] else im
d=ImageDraw.Draw(im)
watermark(d,W,im.size[1])
n_=26
while os.path.exists(f"{ROOT}/infographic-{n_}.png"): n_+=1
out=f"{ROOT}/infographic-{n_}.png"
assert not os.path.exists(out)
im.save(out); print(out, im.size, ey)
