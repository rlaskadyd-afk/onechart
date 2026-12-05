from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=2400
im,d=new(W,H)
header(d,"네이버 멤버십 총정리","12/1 개편 · 이름 바뀜 + 스무살클럽(20대 초반 1년 무료) · 2026.12.1 기준")
NG="#03a94d"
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
def card(x,y,w,h,title,col):
    d.rounded_rectangle([x,y,x+w,y+h],radius=18,fill="#f6f8fb",outline=col,width=4)
    d.rounded_rectangle([x,y,x+w,y+58],radius=18,fill=col); d.rectangle([x,y+30,x+w,y+58],fill=col)
    d.text((x+22,y+12),title,font=F(28),fill="#ffffff")
# ---- A. eligibility strip
y=190
d.text((48,y),"나도 해당돼? 출생연도 판별",font=F(32),fill=INK)
d.text((48+d.textlength("나도 해당돼? 출생연도 판별",font=F(32))+16,y+10),"세는 나이 20~24세 = 올해 기준 2003~2007년생",font=F(22,False),fill=SUB)
y+=58
years=list(range(2001,2010)); n=len(years); g=10; tw=(1504-g*(n-1))/n; th=196
for i,yr in enumerate(years):
    x=48+i*(tw+g); age=2026-yr+1; ok=2003<=yr<=2007
    col=NG if ok else LINE
    d.rounded_rectangle([x,y,x+tw,y+th],radius=16,fill="#e9f8ef" if ok else "#f3f4f6",outline=col,width=4 if ok else 2)
    ct(d,x+tw/2,y+12,f"{yr}년생",F(26),INK if ok else MUTE)
    ct(d,x+tw/2,y+54,f"세는 나이 {age}",F(20,False),SUB if ok else MUTE)
    ct(d,x+tw/2,y+86,"O" if ok else "X",F(52),GREEN if ok else "#9ca3af")
    ct(d,x+tw/2,y+th-40,"1년 무료" if ok else "대상 아님",F(20),GREEN if ok else MUTE)
y+=th+34
# ---- B. clubs + price
lw=940; rw=1504-lw-24; ch=500
card(48,y,lw,ch,"스무살클럽 혜택 5가지 (20~24세)",NG)
card(48+lw+24,y,rw,ch,"구독료 한눈에",BLUE)
rows=[("멤버십 1년 무료","이용권 바로 지급","올해 2003~2007년생"),
("노크잇 (패션)","기본 적립 + 10% 추가 → 최대 15% 적립","상시"),
("에어비앤비","첫 이용 12% 할인 · 이후 매월 7% 할인","상시"),
("에어로케이 항공권","30% 할인","상시"),
("메가MGC커피","아이스 아메리카노 월 2잔 25% 할인","2027년 2월까지")]
hx=48+22; hy=y+72
d.text((hx,hy),"혜택",font=F(20),fill=MUTE); d.text((hx+250,hy),"내용",font=F(20),fill=MUTE); d.text((hx+760,hy),"기간",font=F(20),fill=MUTE)
hy+=32
for i,(a,b,c) in enumerate(rows):
    yy=hy+i*68
    if i%2==0: d.rectangle([56,yy,48+lw-8,yy+64],fill="#eef2f8")
    d.text((hx,yy+17),a,font=F(24),fill=INK)
    ls=wrap(b,F(21,False),480)
    for j,l in enumerate(ls): d.text((hx+250,yy+(18 if len(ls)==1 else 6)+j*26),l,font=F(21,False),fill=INK)
    ls=wrap(c,F(20,False),150)
    for j,l in enumerate(ls): d.text((hx+760,yy+(20 if len(ls)==1 else 8)+j*24),l,font=F(20,False),fill=SUB)
d.text((hx,y+ch-56),"노크잇은 기본 적립에 10%를 더해 최대 15% · 대상은 세는 나이 기준(2026년 현재)",font=F(19,False),fill=SUB)
# price card
px=48+lw+24+22; py=y+76
d.text((px,py),"월 구독료",font=F(22),fill=SUB); d.text((px+rw-44-d.textlength("4,900원",font=F(40)),py-8),"4,900원",font=F(40),fill=INK); py+=60
d.text((px,py),"연간 이용권 (월 환산)",font=F(22),fill=SUB); d.text((px+rw-44-d.textlength("3,900원",font=F(40)),py-8),"3,900원",font=F(40),fill=BLUE); py+=60
d.line([px,py,px+rw-44,py],fill=LINE,width=2); py+=16
for a,b in [("1년 정가 (4,900원×12)","58,800원"),("연간 이용권 1년 (3,900원×12)","46,800원"),("두 방식 차이","12,000원")]:
    d.text((px,py),a,font=F(21,False),fill=INK); d.text((px+rw-44-d.textlength(b,font=F(24)),py-2),b,font=F(24),fill=INK); py+=40
py+=6
d.line([px,py,px+rw-44,py],fill=LINE,width=2); py+=16
d.rounded_rectangle([px,py,px+rw-44,py+84],radius=12,fill="#e9f8ef",outline=NG,width=2)
ct(d,px+(rw-44)/2,py+10,"스무살클럽 1년 무료 = 최대",F(21),INK)
ct(d,px+(rw-44)/2,py+40,"46,800~58,800원 어치",F(30),GREEN)
y+=ch+36
# ---- C. calc + super series
card(48,y,lw,470,"쇼핑 적립 계산표 · 월 쇼핑액별",BLUE)
card(48+lw+24,y,rw,470,"이름·혜택 바뀐 것",ORANGE)
cx=48+22; cy=y+74
cols=[("월 쇼핑액",0,150),("총 적립(최대)",150,170),("멤버십 추가분",320,170),("4,900원 내면",490,160),("연간권 3,900원",650,200)]
d.rectangle([56,cy-4,48+lw-8,cy+36],fill=HEAD)
for nme,ox,w in cols: d.text((cx+ox,cy+3),nme,font=F(20),fill=INK)
cy+=44
calc=[(100000,5000,4000),(200000,10000,8000),(500000,16000,11000),(1000000,26000,16000),(3000000,66000,36000)]
for i,(spend,tot,ext) in enumerate(calc):
    yy=cy+i*50
    if i%2==0: d.rectangle([56,yy,48+lw-8,yy+46],fill="#eef2f8")
    n1=ext-4900; n2=ext-3900
    vals=[f"{spend//10000}만원",f"{tot:,}원",f"{ext:,}원",f"{n1:+,}원",f"{n2:+,}원"]
    colr=[INK,INK,BLUE,GREEN if n1>0 else RED,GREEN if n2>0 else RED]
    for (nme,ox,w),v,c_ in zip(cols,vals,colr):
        d.text((cx+ox,yy+8),v,font=F(24),fill=c_)
cy+=5*50+12
d.text((cx,cy),"구독료 본전선: 월 122,500원(4,900원) · 97,500원(3,900원) 쇼핑",font=F(22),fill=RED); cy+=40
for t in ["월 20만원까지 5%, 초과~300만원까지 2% 적립 (기본 1% 포함) · 멤버십 추가분은 4%·1%","포인트 결제 금액 등은 적립 제외 · 실제 적립은 상품·스토어별로 다를 수 있음"]:
    d.text((cx,cy),t,font=F(18,False),fill=SUB); cy+=27
# super series
rx=48+lw+24+22; ry=y+74
items=[("슈퍼적립","10% 적립"),("슈퍼할인","10% 할인"),("슈퍼단골","재구매 시 5% 추가 적립"),("베이비바우처","→ 맘키즈클럽"),("펫바우처","→ 마이펫클럽"),("네이버플러스 멤버십","→ 네이버 멤버십"),("20대 전용","스무살클럽 신설")]
for i,(a,b) in enumerate(items):
    yy=ry+i*46
    if i%2==0: d.rectangle([48+lw+24+8,yy-4,48+lw+24+rw-8,yy+40],fill="#eef2f8")
    d.text((rx,yy+4),a,font=F(21),fill=INK)
    d.text((rx+rw-44-d.textlength(b,font=F(21,False)),yy+5),b,font=F(21,False),fill=ORANGE if "→" in b or "신설" in b else INK)
ry+=7*46+6
d.text((rx,ry),"'슈퍼시리즈'는 쇼핑 전용 혜택 이름이고 맘키즈·마이펫·스무살클럽은 바우처를 바꾼 '슈퍼클럽'",font=F(17,False),fill=SUB) if False else None
y+=470+36
# ---- D. 3 grouped cards
d.text((48,y),"기본 혜택 전체 (가입자 공통)",font=F(32),fill=INK)
d.text((48+d.textlength("기본 혜택 전체 (가입자 공통)",font=F(32))+16,y+10),"월 4,900원으로 받는 것",font=F(22,False),fill=SUB)
y+=56
gw=(1504-2*20)/3; gh=450
groups=[("쇼핑",BLUE,["쇼핑·예약·여행 최대 5% 적립","슈퍼적립 상품 10% 적립","슈퍼단골: 90일 내 같은 스토어 재구매 +5%","N배송 1만원 이상 무료배송·반품","N배송 새벽배송(지역별)","컬리N마트 2만원 이상 새벽·당일 무료배송","패밀리 최대 3명 무료 초대"]),
("콘텐츠",GREEN,["매월 1개 선택: 넷플릭스","· 스포티파이 · PC Game Pass · 웹툰","웹툰·시리즈 쿠키 10개 무료","MYBOX 80GB 무료 저장공간","EBS eBook 초중고 올패스","(500여 종 · 멤버십 전용가 월 9,900원)"]),
("라이프",ORANGE,["편의점·영화관·배달·주유","베이커리·카셰어링 할인·적립","매달 멤버십데이","멤버십 전용 고객센터 365일","내년 초 Npay 커넥트 연계","오프라인 결제 혜택 예정","유지율 약 95% (네이버 발표)"])]
for i,(t,c,its) in enumerate(groups):
    x=48+i*(gw+20)
    card(x,y,gw,gh,t,c)
    yy=y+76
    for it in its:
        if it.startswith("·") or it.startswith("(") :
            d.text((x+44,yy-6),it,font=F(21,False),fill=SUB); yy+=36; continue
        d.ellipse([x+24,yy+10,x+36,yy+22],fill=c)
        ls=wrap(it,F(22),gw-80)
        for j,l in enumerate(ls): d.text((x+46,yy+j*28),l,font=F(22),fill=INK)
        yy+=len(ls)*28+16
y+=gh+30
nt=["* 스무살클럽·개편·구독료: 네이버 보도자료(12/1)와 연합뉴스·한국경제·중앙일보·이투데이 보도 교차 · 적립률·혜택 목록: 네이버 멤버십 안내 페이지(혜택·제휴는 변경될 수 있음)",
"* 총 적립·추가분·순이익은 위 적립 규칙으로 직접 계산한 값(적립 제외 상품 반영 전 기준) · 세는 나이는 2026-출생연도+1"]
nn=[]
for t in nt: nn+=wrap(t,F(17,False),1500)
ey=notes(d,nn,y,size=17,gap=28)
Hh=ey+80
im=im.crop((0,0,W,Hh)); d=ImageDraw.Draw(im); watermark(d,W,Hh)
k=39
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out,im.size)
