from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
CAT={"헬스":"#db2777","돈":"#1b62d6","생활":"#128a43","마감":"#d3302f","일":"#a8620a"}
EV={1:[("희귀질환 부담 7%","헬스"),("모두의카드 청소년","생활"),("저축성보험 연금전환","돈"),("유류세 인하 연장","돈"),("미세먼지 계절관리제","생활"),("근로·자녀장려금 마감","마감")],
10:[("4시간 근무 휴게 선택","일")],15:[("종부세 납부 마감","마감")],17:[("PG 정산자금 보호","돈")],18:[("연말정산 미리보기 끝","마감")],24:[("비대면진료 제도화","헬스")],31:[("건강검진 마감","마감"),("연금저축·IRP 납입 마감","마감")]}
T=[ # date,item,who,number,apply,todo,cat
("12/1","희귀·중증난치질환 본인부담","산정특례 등록 약 136만 명","10% → 7%","X","자동 적용 (비급여·식대는 그대로)","헬스"),
("12/1","모두의카드 청소년 확대","만 13~18세","환급 20% 또는 정액형","O","선불·체크카드 발급 후 앱 등록","생활"),
("12/1","저축성보험 연금 전환","만기금 안 찾은 계약","만기 후 최대 3년","O","만기 1년 전부터 예약 가능","돈"),
("12/1","유류세 인하 연장","운전하는 사람 전부","휘발유 15%·경유 25%","X","2027년 1월 31일까지","돈"),
("12/1","미세먼지 계절관리제","배출가스 5등급 차량","평일 06~21시 · 과태료 10만 원","–","수도권·6개 특·광역시 단속, 3월 31일까지","생활"),
("12/1","근로·자녀장려금 기한 후 신청","2025년 소득분","산정액의 95% 지급","O","오늘이 마지막, 홈택스","마감"),
("12/10","4시간 근무 휴게 선택권","하루 딱 4시간 일하는 날","30분 휴게 생략 가능","O","근로자가 명시적으로 요청해야","일"),
("12/15","종합부동산세 납부","고지서 받은 사람","15일 마감","O","홈택스·은행 납부","마감"),
("12/17","PG 정산자금 외부관리","온라인 쇼핑 결제대행사","1년 차 60% → 100%","X","티몬·위메프 사태 재발 방지","돈"),
("12/18","연말정산 미리보기 종료","직장인","12월 18일(금)까지","–","남은 카드·연금저축 계획 확인","마감"),
("12/24","비대면진료 정식 제도화","의원급 의료기관·환자","초진 처방 제한","–","처방 가능 여부 먼저 확인","헬스"),
("12/31","국가건강검진","짝수년도 출생자 등","올해 안에 받아야","O","건보공단 1577-1000","마감"),
("12/31","연금저축·IRP 납입","세액공제 받는 직장인","600만 / 합산 900만 원","O","13.2~16.5% 세액공제","마감"),
]
W=1900; x0=40
H=2600
im,d=new(W,H)
header(d,"12월에 바뀌는 것 · 놓치면 손해인 마감일","2026년 12월 달력 + 13개 항목 한 장 정리")
lx=60; ly=168
for k,v in CAT.items():
    d.rounded_rectangle([lx,ly,lx+120,ly+36],radius=18,fill=v); ct(d,lx+60,ly+4,{"헬스":"건강·의료","돈":"돈·금융","생활":"생활","마감":"마감","일":"일·근로"}[k],F(20),"#ffffff"); lx+=136
# calendar
top=230; cw=(W-2*x0)/7; ch=150
days=["일","월","화","수","목","금","토"]
d.rectangle([x0,top,W-x0,top+48],fill=HEAD)
for i,n in enumerate(days): ct(d,x0+i*cw+cw/2,top+9,n,F(24),RED if i==0 else (BLUE if i==6 else INK))
y0=top+48
for w in range(5):
    for i in range(7):
        day=w*7+i-1  # Dec1 is Tue (index 2)
        cx=x0+i*cw; cy=y0+w*ch
        ev=EV.get(day,[])
        tall=ch*2 if day==1 else ch
        d.rectangle([cx,cy,cx+cw,cy+ch],fill="#ffffff" if ev else "#fafbfc",outline=LINE)
        if 1<=day<=31:
            d.text((cx+12,cy+8),str(day),font=F(26),fill=RED if i==0 else (BLUE if i==6 else (INK if ev else MUTE)))
            if day==25: d.text((cx+52,cy+12),"성탄절",font=F(18,False),fill=RED)
            for j,(t,c) in enumerate(ev[:3] if day!=1 else ev[:3]):
                d.rounded_rectangle([cx+8,cy+44+j*34,cx+cw-8,cy+75+j*34],radius=7,fill=CAT[c])
                f=F(19); tt=t
                while d.textlength(tt,font=f)>cw-28: tt=tt[:-1]
                d.text((cx+16,cy+47+j*34),tt,font=f,fill="#ffffff")
        elif day<1:
            d.text((cx+12,cy+8),str(30+day),font=F(24,False),fill="#c4c9d2")
# day1 overflow: extra events listed in day 2 cell? put note under calendar instead
d1=EV[1][3:]
cx=x0+3*cw; cy=y0
d.rectangle([cx,cy,cx+cw,cy+ch],fill="#ffffff",outline=LINE)
d.text((cx+12,cy+8),"2",font=F(26),fill=MUTE); d.text((cx+40,cy+12),"← 1일 이어서",font=F(17,False),fill=MUTE)
for j,(t,c) in enumerate(d1):
    d.rounded_rectangle([cx+8,cy+44+j*34,cx+cw-8,cy+75+j*34],radius=7,fill=CAT[c])
    f=F(19); tt=t
    while d.textlength(tt,font=f)>cw-28: tt=tt[:-1]
    d.text((cx+16,cy+47+j*34),tt,font=f,fill="#ffffff")
y=y0+5*ch+40
# table
cols=[("날짜",100),("항목",360),("누가",320),("핵심 숫자",330),("신청",90),("할 일 / 메모",620)]
xs=[x0]
for _,w in cols: xs.append(xs[-1]+w)
d.rectangle([x0,y,xs[-1],y+56],fill=HEAD)
for k,(n,w) in enumerate(cols): d.text((xs[k]+14,y+13),n,font=F(23),fill=INK) if k!=4 else ct(d,xs[k]+w/2,y+13,n,F(23),INK)
y+=56; RH=70
for r,(dt,it,who,num,ap,todo,c) in enumerate(T):
    d.rectangle([x0,y,xs[-1],y+RH],fill=ROW1 if r%2==0 else ROW2)
    d.rectangle([x0,y+8,x0+6,y+RH-8],fill=CAT[c])
    cy=y+RH/2-16
    d.text((xs[0]+18,cy),dt,font=F(24),fill=CAT[c])
    d.text((xs[1]+14,cy),it,font=F(24),fill=INK)
    d.text((xs[2]+14,cy+2),who,font=F(21,False),fill=SUB)
    d.text((xs[3]+14,cy),num,font=F(23),fill=INK)
    if ap=="O": d.ellipse([xs[4]+28,cy-1,xs[4]+62,cy+33],fill=RED); ct(d,xs[4]+45,cy+1,"O",F(22),"#ffffff")
    elif ap=="X": ct(d,xs[4]+45,cy,"자동",F(21),GREEN)
    else: ct(d,xs[4]+45,cy,"–",F(22,False),MUTE)
    d.text((xs[5]+14,cy+2),todo,font=F(21,False),fill=SUB)
    d.line([x0,y+RH,xs[-1],y+RH],fill=LINE)
    y+=RH
y+=16
d.text((x0+10,y),"신청 O = 내가 직접 해야 혜택   ·   자동 = 따로 할 것 없음",font=F(21,False),fill=SUB)
y+=50
d.rounded_rectangle([x0,y,W-x0,y+92],radius=16,fill="#fff7ed",outline=ORANGE,width=2)
d.text((x0+24,y+14),"그리고 2027년 1월 1일",font=F(26),fill=ORANGE)
d.text((x0+24,y+52),"최저임금 시급 10,320원 → 10,700원 (월 209시간 2,236,300원) · 유류세 인하는 1월 31일까지",font=F(23,False),fill=INK)
y+=92
H2=y+140
notes(d,["출처: 보건복지부·국토교통부(정책브리핑)·고용노동부 고시·국세청 홈택스 안내, 관련 보도 교차 확인 (11월 30일 기준)","세부 조건은 기관 안내 우선 · 종부세 분납/유예, 에너지바우처 등은 개별 확인"],H2-110,size=19)
im=im.crop((0,0,W,H2)); d=ImageDraw.Draw(im)
watermark(d,W,H2)
n=max(int(re.findall(r"(\d+)",p)[-1]) for p in glob.glob(str(ROOT / "infographic-*.png")))+1
out=f"{ROOT}/infographic-{n}.png"; im.save(out); print(out,W,H2)
