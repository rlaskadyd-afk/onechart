from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=2622
im,d=new(W,H)
header(d,"증안펀드 36년 역사 한 장 정리","1990년부터 2026년 지금까지 6번 · 규모, 집행 여부, 반등 계기 비교")
NAVY="#1e3a8a"; TEAL="#0f766e"; PURPLE="#6d28d9"
def wrap(t,f,w):
    out=[];cur=""
    for ch in t:
        if d.textlength(cur+ch,font=f)>w and cur: out.append(cur); cur=ch
        else: cur+=ch
    if cur: out.append(cur)
    return out
def mtext(x,y,w,h,t,f,fill,center=True,lh=None):
    lines=[]
    for part in t.split("\n"): lines+=wrap(part,f,w-20)
    lh=lh or int(f.size*1.35)
    ty=y+(h-lh*len(lines))/2
    for i,l in enumerate(lines):
        if center: ct(d,x+w/2,ty+i*lh,l,f,fill)
        else: d.text((x+10,ty+i*lh),l,font=f,fill=fill)
# ---- section 1 matrix ----
y=180
d.text((48,y),"① 역대 증안펀드 비교표",font=F(34),fill=INK); y+=62
years=["1990","2003","2008","2020","2022","2026 지금"]
lw=200; cw=(W-48*2-lw)/6; x0=48
hdr_c=["#475569","#475569","#475569","#475569","#475569","#c2410c"]
d.rectangle([x0,y,W-48,y+60],fill=HEAD)
d.text((x0+16,y+15),"구분",font=F(26),fill=INK)
for i,yr in enumerate(years):
    cx=x0+lw+cw*i
    if i==5: d.rectangle([cx,y,cx+cw,y+60],fill="#ffedd5")
    ct(d,cx+cw/2,y+14,yr,F(28),hdr_c[i])
y+=60
EX="#128a43"; NO="#9ca3af"
rows=[
("배경",["3저 호황 종료","카드사태·이라크전 우려","글로벌 금융위기","코로나19 확산","금리인상·경기둔화","증시 변동성 확대"],None,96),
("직전 코스피\n하락폭",["1년간 30%+","10개월간 약 40%","1년간 50%+","2개월간 약 30%","1년간 약 24%","—"],"heat",80),
("규모",["4.86조원","4,000억원","5,150억원","10.76조원","10.76조원\n(기존 약정)","10.76조원\n→ 증액 결정"],"size",96),
("시총 대비",["5.6%","0.1%","0.1%","0.7%","—","—"],None,70),
("출자기관",["증권·은행·보험·상장사 627곳","증권유관기관 4곳","증권유관기관 4곳","금융권 10조 + 유관기관 0.76조","2020년 펀드 재가동","기존 출자기관 + 증액 추진"],None,110),
("매입 대상",["코스피 추종 50~60종목","대표종목·인덱스 포트폴리오","지수상품","지수상품(ETF)","지수상품(ETF)","—"],None,96),
("실제 집행",["집행","집행","집행","미집행","미집행","납입 개시\n(시장 투입 전)"],"exec",90),
("반등 계기",["반등 못 함\n(약 2년간 하락)","美 이라크 최후통첩\n+ 카드종합대책","美 연준\nMBS 매입 발표","발표 + 재정·통화정책\n+ 개인 순매수","—","—"],None,110),
]
heatc={"1년간 30%+":"#fde2e2","10개월간 약 40%":"#fbcaca","1년간 50%+":"#f8a5a5","2개월간 약 30%":"#fde2e2","1년간 약 24%":"#feefef"}
for r,(lab,vals,kind,rh) in enumerate(rows):
    d.rectangle([x0,y,W-48,y+rh],fill=ROW1 if r%2==0 else ROW2)
    mtext(x0,y,lw,rh,lab,F(24),INK,center=False)
    for i,v in enumerate(vals):
        cx=x0+lw+cw*i
        if i==5: d.rectangle([cx,y,cx+cw,y+rh],fill="#fff7ed")
        f=F(22,False); col=INK
        if kind=="heat" and v in heatc:
            d.rounded_rectangle([cx+10,y+12,cx+cw-10,y+rh-12],radius=10,fill=heatc[v]); f=F(22)
        if kind=="size":
            f=F(26) if "\n" not in v else F(22); col=NAVY
        if kind=="exec":
            c= EX if v=="집행" else (NO if v=="미집행" else "#c2410c")
            d.rounded_rectangle([cx+14,y+14,cx+cw-14,y+rh-14],radius=12,fill=c); col="#ffffff"; f=F(22)
        if v=="—": col="#b8bec8"
        mtext(cx,y,cw,rh,v,f,col)
    y+=rh
for i in range(7):
    cx=x0+lw+cw*i; d.line([cx,y-sum(r[3] for r in rows)-60,cx,y],fill=LINE,width=1)
d.line([x0,y,W-48,y],fill=LINE,width=2)
# ---- section 2 commitments ----
y+=56
d.text((48,y),"② 지금 증안펀드, 누가 얼마 약정했나 (기존 10.76조원)",font=F(34),fill=INK); y+=62
cm=[("산업은행","2조원",2.0,TEAL),("KB국민은행","1조원",1.0,NAVY),("신한은행","1조원",1.0,NAVY),("하나은행","1조원",1.0,NAVY),("우리은행","1조원",1.0,NAVY),("NH농협금융","7,000억원",0.7,NAVY),("미래에셋그룹","6,000억원",0.6,PURPLE),("그 외 보험·증권사 등","3.46조원",3.46,"#94a3b8")]
bx0=420; bx1=1300; mx=3.6
for i,(n,v,val,c) in enumerate(cm):
    rh=54
    d.rectangle([48,y,W-48,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((64,y+12),n,font=F(25),fill=INK)
    d.rounded_rectangle([bx0,y+14,bx0+(bx1-bx0)*val/mx,y+rh-14],radius=8,fill=c)
    d.text((bx0+(bx1-bx0)*val/mx+14,y+11),v,font=F(25),fill=INK)
    y+=rh
y+=18
# scenario card
d.rounded_rectangle([48,y,W-48,y+150],radius=16,fill="#fff7ed",outline="#fdba74",width=2)
d.text((76,y+20),"검토 중인 증액 시나리오 (11/28 보도)",font=F(26),fill="#c2410c")
lines=["5대 금융그룹이 각각 최대 2조원으로 늘리면 → 5대 몫 4.7조원에서 10조원으로 (+5.3조원)","나머지 그대로면 전체 16조원+ · 산업은행·보험·증권이 4조원 더 약정하면 20조원대"]
for k,l in enumerate(lines): d.text((76,y+64+k*38),l,font=F(23,False),fill=INK)
y+=150+56
# ---- section 3 scale ----
d.text((48,y),"③ 이게 큰 돈일까? 시가총액 대비 규모 (한국 = 펀드 규모, 해외 = 주식 매입액)",font=F(34),fill=INK); y+=62
sc=[("일본 (2010년 이후)",6.5,"#64748b"),("홍콩 (1998년)",6.0,"#64748b"),("한국 1990년",5.6,"#c2410c"),("중국 (2015년)",3.0,"#64748b"),("한국 2020년 (미집행)",0.7,"#c2410c"),("한국 2003년",0.1,"#c2410c"),("한국 2008년",0.1,"#c2410c")]
bx0=420; bx1=1360
for i,(n,v,c) in enumerate(sc):
    rh=52
    d.rectangle([48,y,W-48,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((64,y+11),n,font=F(24),fill=INK)
    w=max(6,(bx1-bx0)*v/6.5)
    d.rounded_rectangle([bx0,y+14,bx0+w,y+rh-14],radius=8,fill=c)
    d.text((bx0+w+14,y+9),("약 " if n.startswith(("일본","홍콩","중국")) else "")+f"{v}%",font=F(25),fill=INK)
    y+=rh
y+=22
cards=[("10.76조원","= 11월 2~6일 한 주 외국인\n코스피 순매도(10.4조원)와 비슷"),("2008년 5,150억원","= 리먼 파산 이후\n외국인 순매도 약 3일분"),("실제로 가동되면","2008년 이후 18년 만")]
cw2=(W-96-40)/3
for i,(a,b) in enumerate(cards):
    x=48+i*(cw2+20)
    d.rounded_rectangle([x,y,x+cw2,y+150],radius=16,fill="#f8fafc",outline=LINE,width=2)
    ct(d,x+cw2/2,y+18,a,F(30),NAVY)
    for k,l in enumerate(b.split("\n")): ct(d,x+cw2/2,y+70+k*34,l,F(22,False),SUB)
y+=150+40
y=notes(d,["— = 해당 없음 또는 아직 정해지지 않음 · '그 외' 3.46조원은 전체 10.76조원에서 표에 적힌 기관 약정액을 뺀 값",
 "출처: 자본시장연구원 '증안펀드의 바람직한 역할'(2026.11.23, 표1·본문), 한국금융연구원 보고서(KDI 경제교육정보센터),",
 "연합뉴스(2026.11.28, 11.30), 파이낸셜뉴스(11.29)"],y,size=19,gap=30)
print("END",y)
watermark(d,W,H)
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
p=f"{ROOT}/infographic-{n}.png"; im.save(p); print(p,im.size)
