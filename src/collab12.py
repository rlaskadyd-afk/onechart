from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=2300
im,d=new(W,H)
header(d,"12월 첫 주 콜라보 굿즈 출시표","12/1(화)~12/3(목) · 도미노×가나디 · 스벅×헬로키티 · 이디야×데못죽 외")
def wrap(text,f,maxw):
    lines=[];cur=""
    for tok in text.split(" "):
        t=(cur+" "+tok) if cur else tok
        if d.textlength(t,font=f)<=maxw: cur=t; continue
        if cur: lines.append(cur)
        if d.textlength(tok,font=f)<=maxw: cur=tok; continue
        cur=""
        for ch in tok:
            if d.textlength(cur+ch,font=f)>maxw and cur: lines.append(cur);cur=ch
            else: cur+=ch
    if cur: lines.append(cur)
    return lines
SB="#0f766e"; DM="#1b62d6"; ED="#7c3aed"
# ---- day columns
y=190; cw=(1504-40)/3; ch=214
days=[("12/1(화) · 오늘",BLUE,[("도미노피자 × 가나디","인형 키링 3종 · 6,000원"),("투썸플레이스 2차 케이크","신제품 3종 · 한정 수량")]),
      ("12/2(수) · 내일 07:00",SB,[("스타벅스 × 헬로키티 2차","11종 · 25,000~53,000원"),("앱 온라인스토어 등 7곳","오전 7시부터 구매")]),
      ("12/3(목) · 모레 10:00",ED,[("이디야 × 데못죽 2차","온라인 굿즈 4종 · 24,900~39,900원"),("매장·배달 세트","포토카드 랜덤 2매·4매")])]
for i,(t,c,items) in enumerate(days):
    x=48+i*(cw+20)
    d.rounded_rectangle([x,y,x+cw,y+ch],radius=18,fill="#f6f8fb",outline=c,width=4)
    d.rounded_rectangle([x,y,x+cw,y+58],radius=18,fill=c); d.rectangle([x,y+30,x+cw,y+58],fill=c)
    d.text((x+22,y+10),t,font=F(30),fill="#ffffff")
    yy=y+76
    for a,b in items:
        d.text((x+22,yy),a,font=F(26),fill=INK)
        d.text((x+22,yy+36),b,font=F(21,False),fill=SUB)
        yy+=66
y+=ch+34
# ---- starbucks card + ediya card
lw=880; cx1=48+lw+20; rw=1504-lw-20; chh=745
def card(x,yy,w,title,col,sub=None):
    d.rounded_rectangle([x,yy,x+w,yy+chh],radius=18,fill="#f6f8fb",outline=col,width=4)
    d.rounded_rectangle([x,yy,x+w,yy+58],radius=18,fill=col); d.rectangle([x,yy+30,x+w,yy+58],fill=col)
    d.text((x+22,yy+12),title,font=F(28),fill="#ffffff")
card(48,y,lw,"스타벅스 × 헬로키티 2차 · 가격 높은 순",SB)
card(cx1,y,rw,"이디야 × 데못죽 2차 · 12/3 시작",ED)
# starbucks rows
items=[("단테 텀블러","텀블러",591,53000),("조이 콜드컵","텀블러",710,52000),("단테 스트랩 텀블러","텀블러",355,49000),("토트백","굿즈",None,49000),
("그린리본 인형","굿즈",None,47000),("홀리데이 엘마 텀블러","텀블러",473,43000),("코나 텀블러 (카카오 단독)","텀블러",237,42000),("미니 오너먼트 세트 3P","굿즈",None,42000),
("홀리데이 엔도르 텀블러","텀블러",200,37000),("세라믹 머그","머그",355,30000),("키친크로스 세트 2P","굿즈",None,25000)]
cc={"텀블러":BLUE,"머그":GOLD,"굿즈":GREEN}
sx=48+22; sy=y+72
d.text((sx,sy),"종류",font=F(19),fill=MUTE)
x0=sx+300
d.text((x0,sy),"용량",font=F(19),fill=MUTE); d.text((x0+95,sy),"가격",font=F(19),fill=MUTE); d.text((x0+95+270+120,sy),"ml당",font=F(19),fill=MUTE)
sy+=30
rh=46
for i,(n,k,ml,p) in enumerate(items):
    yy=sy+i*rh
    if i%2==0: d.rectangle([48+8,yy,48+lw-8,yy+rh],fill="#eef2f8")
    d.ellipse([sx,yy+15,sx+16,yy+31],fill=cc[k])
    d.text((sx+26,yy+8),n,font=F(22),fill=INK)
    d.text((x0,yy+10),f"{ml}ml" if ml else "",font=F(20,False),fill=SUB)
    bw_=int(270*p/53000)
    d.rounded_rectangle([x0+95,yy+12,x0+95+bw_,yy+rh-12],radius=7,fill=cc[k])
    d.text((x0+95+bw_+10,yy+8),f"{p:,}원",font=F(22),fill=INK)
    if ml and k=="텀블러": d.text((x0+95+270+120,yy+10),f"{round(p/ml)}원",font=F(20,False),fill=SUB)
yy=sy+len(items)*rh+14
tot=sum(p for _,_,_,p in items)
d.line([sx,yy,48+lw-22,yy],fill=LINE,width=2); yy+=12
d.text((sx,yy),f"{len(items)}종 전부 사면 {tot:,}원",font=F(26),fill=RED)
yy+=40
lx=sx
for lab,c_ in [("텀블러 6",BLUE),("머그 1",GOLD),("굿즈 4",GREEN)]:
    d.ellipse([lx,yy+8,lx+14,yy+22],fill=c_); d.text((lx+22,yy+2),lab,font=F(20,False),fill=SUB); lx+=22+d.textlength(lab,font=F(20,False))+28
d.text((lx,yy+2),"· 12/2 07:00 판매 시작",font=F(20,False),fill=SUB)
yy+=30
d.text((sx,yy),"ml당 가격은 가격÷용량(반올림) · 텀블러만 계산 · 조이 콜드컵 710ml가 가장 쌈",font=F(18,False),fill=SUB)
# ediya card
ex=cx1+22; ey=y+74
d.text((ex,ey),"매장 세트 · 포토카드 2매 랜덤",font=F(22),fill=ED); ey+=36
sets=[("A","EX 카페라떼 + 크리미피넛 감자쿠키","8,300원"),("B","EX 딸기듬뿍라떼 + 크리미초코 감자쿠키","8,600원"),("C","L 아메리카노 + L 바닐라빈 딸기라떼","8,100원"),("D","L 복숭아 아이스티 + L 바닐라빈 딸기라떼","8,100원")]
for i,(k,n,p) in enumerate(sets):
    yy2=ey+i*60
    d.rounded_rectangle([ex,yy2,ex+34,yy2+34],radius=8,fill=ED)
    ct(d,ex+17,yy2+2,k,F(24),"#ffffff")
    ls=wrap(n,F(19,False),rw-44-34-14-100)
    for j,l in enumerate(ls): d.text((ex+46,yy2+(0 if len(ls)>1 else 6)+j*24-0),l,font=F(19,False),fill=INK)
    d.text((ex+rw-44-d.textlength(p,font=F(22)),yy2+6),p,font=F(22),fill=INK)
ey+=4*60+6
d.text((ex,ey),"배달 세트 16,700원~ · 포토카드 4매 랜덤",font=F(21),fill=INK); ey+=44
d.line([ex,ey,cx1+rw-22,ey],fill=LINE,width=2); ey+=14
d.text((ex,ey),"온라인 굿즈 4종 · 12/3 10:00 네이버 브랜드스토어",font=F(21),fill=ED); ey+=38
gds=[("아크릴 세트 (스탠드 8종+배경지)","35,900원"),("피규어 마그넷 세트","28,900원"),("DIY 미니 크리스마스 트리 세트","39,900원"),("랜덤 캔뱃지 기획세트","24,900원")]
for i,(n,p) in enumerate(gds):
    yy2=ey+i*42
    if i%2==0: d.rectangle([cx1+8,yy2-2,cx1+rw-8,yy2+36],fill="#eef2f8")
    d.text((ex,yy2+3),n,font=F(20),fill=INK)
    d.text((ex+rw-44-d.textlength(p,font=F(22)),yy2+2),p,font=F(22),fill=INK)
ey+=4*42+10
d.text((ex,ey),"포토카드는 양면 8종(테스타 7명+청려) 중 랜덤",font=F(18,False),fill=SUB)
y+=chh+34
# ---- matrix
d.text((48,y),"브랜드별 조건 한눈에",font=F(32),fill=INK); y+=52
cols=[("브랜드 · 협업",48,330),("시작",378,150),("뭘 파나",528,420),("가격 · 혜택",948,310),("살 때 조건",1258,294)]
d.rectangle([48,y,1552,y+46],fill=HEAD)
for n,x,w in cols: d.text((x+14,y+9),n,font=F(22),fill=INK)
y+=46
rows=[
("도미노피자 × 가나디",DM,"12/1(화)","인형 키링 3종: 피자 배달부 · 산타 · 피자 가나디 (3종 중 1개 랜덤)","특가 6,000원 (M·L 피자 주문 시)","앱 매니아 회원 · 1주문 1개, 최대 4개 · 재고 소진 시 종료"),
("투썸플레이스 홀리데이 2차",BLUE,"12/1(화)","케이크 3종: 윈터 스노우맨 · 스트로베리 썰매 · 윈터 레드 베리","사전예약 12/20까지 · 최대 9,000원 할인 (12종 대상)","한정 수량 · 매장별 판매 여부 다름 · 투썸하트 앱"),
("파리바게뜨 × 카카오프렌즈",GOLD,"예약 중","라이언 산타 케이크 (이글루에 누운 라이언 모양 입체 케이크)","사전예약 시 최대 20% 할인","카카오톡 단독 · 수령 12/21~25 · 선물하기 12/17, 예약하기 12/19까지"),
("스타벅스 × 헬로키티 2차",SB,"12/2(수) 07:00","텀블러·머그 8종 + 굿즈 4종 (가격 확인된 11종은 위 표)","25,000~53,000원","스타벅스 앱 온라인스토어 · 카카오톡 선물하기 · SSG · 네이버 · G마켓 · 무신사 · W컨셉"),
("이디야 × 데못죽 2차",ED,"12/3(목) 10:00","온라인 굿즈 4종 + 매장·배달 세트 포토카드 8종","굿즈 24,900~39,900원 · 세트 8,100~8,600원","굿즈는 네이버 브랜드스토어 한정 · 포카 랜덤 · 세트는 멤버스 적립 제외"),
]
rhm=116
for i,(a,c,s,w_,p,cond) in enumerate(rows):
    yy=y+i*rhm
    d.rectangle([48,yy,1552,yy+rhm],fill=ROW1 if i%2==0 else ROW2)
    d.rectangle([48,yy,56,yy+rhm],fill=c)
    for (n,x,w),txt,fs,b in zip(cols,[a,s,w_,p,cond],[24,21,20,20,19],[True,True,False,False,False]):
        f=F(fs,b)
        ls=wrap(txt,f,w-24)
        th=len(ls)*(fs+8)
        ty=yy+(rhm-th)//2
        for j,l in enumerate(ls): d.text((x+14,ty+j*(fs+8)),l,font=f,fill=INK if b else (SUB if n!="가격 · 혜택" else INK))
y+=len(rows)*rhm
d.line([48,y,1552,y],fill=LINE,width=2); y+=16
n=["* 도미노×가나디: 뉴시스·전자신문·뉴스락·경인매일(11/26) · 투썸: 투썸플레이스 보도자료(뉴스와이어 12/1)·데일리안 · 파리바게뜨: 이코리아(12/1) · 스타벅스 가격: 스타벅스 앱 온라인스토어 상품 목록(11/27)을 옮긴 정리글 2곳과 시간·판매처는 십나 교차",
"* 이디야 가격·구성: 이디야 공식 X(@ediya_coffee)와 공식 이벤트 페이지를 정리한 글 2곳(11/28~30) 기준 · 스노우볼 데미 머그(89ml)는 가격 미표기라 표에서 제외 · 일정·가격·재고는 브랜드 사정으로 바뀔 수 있음"]
nn=[]
for t in n: nn+=wrap(t,F(17,False),1500)
ey=notes(d,nn,y,size=17,gap=28)
Hh=ey+80
im=im.crop((0,0,W,Hh)); d=ImageDraw.Draw(im); watermark(d,W,Hh)
k=36
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out,im.size)
