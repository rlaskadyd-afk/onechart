from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
import math
W=1600; H=2560
im,d=new(W,H)
header(d,"11월 수출 1,216억 달러, 뭐가 다 했나","2026년 11월 수출입동향(12/1 산업통상부 발표) · 품목·월별·지역 한 장 정리")
def heat(p):
    if p<0:
        t=min(1,abs(p)/40); a=(239,246,255); b=(96,145,230)
    else:
        t=min(1,math.log10(1+p)/math.log10(1+420)); a=(255,241,241); b=(214,48,47)
    return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def txtcol(p): return "#ffffff" if (p>=0 and math.log10(1+p)/math.log10(421)>0.62) else INK
# KPI strip
y=172
k=[("총 수출","1,216.4억$","전년比 +100.2% · 월 역대 1위",RED),("수입","730.3억$","전년比 +42.4%",BLUE),("무역수지","+486.1억$","3개월 연속 400억$↑",GREEN),("일평균 수출","52.9억$","전년比 +96%",ORANGE),("1~11월 누적","1조 518억$","세계 4번째 1조$",GOLD)]
bw=(W-96-4*16)/5
for i,(a,b_,c,col) in enumerate(k):
    x0=48+i*(bw+16)
    d.rounded_rectangle([x0,y,x0+bw,y+128],radius=16,fill="#f6f8fb",outline=col,width=3)
    ct(d,x0+bw/2,y+12,a,F(22),SUB); ct(d,x0+bw/2,y+40,b_,F(36),col); ct(d,x0+bw/2,y+92,c,F(18,False),SUB)
y+=160
d.text((48,y),"① 품목별 11월 수출 순위 (억 달러) — 증감 칸 색이 진할수록 많이 늘어남",font=F(30),fill=INK); y+=54
items=[("반도체","IT",564,629.8,264.9,"HBM·데이터센터 eSSD 수요, 역대 최대"),
("컴퓨터","IT",59,71.3,410.3,"AI 인프라 투자 → 기업용 SSD"),
("자동차","모빌리티",65,62.3,-2.8,"신차는 늘고 중고차가 줄어"),
("석유제품","석유·화학",69,61.2,86.7,"중동 정세 → 고유가"),
("석유화학","석유·화학",40,42.6,36.8,"중동 정세 → 고유가"),
("일반기계","소재·기계",41,42.1,10.1,"AI 데이터센터용 칠러"),
("선박","모빌리티",26,25.0,34.8,"탱커·가스운반선 물량 증가"),
("철강","소재·기계",23,22.4,22.8,"AI 데이터센터용 철근, 6개월 연속↑"),
("전기기기","소재·기계",20,19.6,53.0,"발전기·변압기·전선 수요"),
("디스플레이","IT",19,18.1,25.7,"2개월 연속 IT 전품목 플러스"),
("무선통신기기","IT",19,17.6,2.4,"2개월 연속 IT 전품목 플러스"),
("화장품","소비재",14,14.5,52.8,"역대 11월 최대, 美·中 호조"),
("농수산식품","소비재",11,11.9,15.2,"역대 11월 최대, 면류·음료"),
("이차전지","모빌리티",7,8.2,22.7,"전기차용 물량 회복")]
cols=[("순위",70),("품목",190),("분야",130),("10월",110),("11월",130),("전년比",140),("전체 수출 중 비중",330),("왜 늘었/줄었나",W-96-70-190-130-110-130-140-330)]
xs=[48]
for _,w in cols: xs.append(xs[-1]+w)
rh=58
d.rounded_rectangle([48,y,W-48,y+52],radius=10,fill=HEAD)
for i,(nm,w) in enumerate(cols):
    if i==7: d.text((xs[i]+16,y+12),nm,font=F(22),fill=INK)
    else: ct(d,xs[i]+w/2,y+12,nm,F(22),INK)
y+=52
catc={"IT":"#6d28d9","모빌리티":"#0f766e","석유·화학":"#a8620a","소재·기계":"#475569","소비재":"#be185d"}
for r,(nm,cat,o,n,p,why) in enumerate(items):
    y0=y+r*rh
    d.rectangle([48,y0,W-48,y0+rh],fill=ROW1 if r%2==0 else ROW2)
    ct(d,xs[0]+35,y0+12,str(r+1),F(26),RED if r<3 else INK)
    d.text((xs[1]+14,y0+11),nm,font=F(26),fill=INK)
    cw=d.textlength(cat,font=F(19)); cx=xs[2]+65
    d.rounded_rectangle([cx-cw/2-10,y0+13,cx+cw/2+10,y0+45],radius=14,fill="#ffffff",outline=catc[cat],width=2)
    ct(d,cx,y0+16,cat,F(19),catc[cat])
    ct(d,xs[3]+55,y0+14,f"{o:,}",F(24,False),MUTE)
    ct(d,xs[4]+65,y0+11,f"{n:,.1f}",F(27),INK)
    d.rounded_rectangle([xs[5]+10,y0+8,xs[6]-10,y0+rh-8],radius=10,fill=heat(p))
    s=("+" if p>=0 else "")+f"{p:.1f}%"
    ct(d,xs[5]+70,y0+13,s,F(24),txtcol(p) if p>=0 else BLUE)
    sh=n/1216.4*100
    bx0=xs[6]+12; bx1=xs[7]-90
    d.rounded_rectangle([bx0,y0+20,bx1,y0+38],radius=9,fill="#eef1f6")
    d.rounded_rectangle([bx0,y0+20,bx0+max(10,(bx1-bx0)*sh/55),y0+38],radius=9,fill=catc[cat])
    d.text((bx1+10,y0+14),f"{sh:.1f}%",font=F(22),fill=INK)
    d.text((xs[7]+16,y0+15),why,font=F(21,False),fill=SUB)
y+=len(items)*rh
d.line([48,y,W-48,y],fill=LINE,width=2)
d.text((48,y+10),"10월은 산업부 10월 동향 표의 반올림 값. 비중 = 품목 수출 ÷ 총수출 1,216.4억$ (직접 계산). 20대 품목 중 17개 증가, 위는 금액이 발표된 14개.",font=F(18,False),fill=MUTE)
y+=62
# section 2 monthly
d.text((48,y),"② 2026년 월별 수출 vs 반도체 (억 달러) — 반도체 비중 31% → 52%",font=F(30),fill=INK); y+=54
mon=[(1,658.5,205.4),(2,674.5,251.6),(3,861.3,328.3),(4,858.9,319.0),(5,877.5,371.6),(6,1022.5,448.2),(7,988.9,410.1),(8,982.5,466.5),(9,1209.4,603.0),(10,1152.8,564.4),(11,1216.4,629.8)]
c2=[("월",90),("전체 수출",170),("반도체",150),("반도체 비중",150),("전체 수출 막대 (빨강 = 반도체 몫)",W-96-90-170-150-150)]
x2=[48]
for _,w in c2: x2.append(x2[-1]+w)
d.rounded_rectangle([48,y,W-48,y+50],radius=10,fill=HEAD)
for i,(nm,w) in enumerate(c2):
    if i==4: d.text((x2[i]+16,y+11),nm,font=F(22),fill=INK)
    else: ct(d,x2[i]+w/2,y+11,nm,F(22),INK)
y+=50; rh2=46
top3={11:"역대 1위",9:"2위",10:"3위"}
for r,(m,t,s) in enumerate(mon):
    y0=y+r*rh2
    d.rectangle([48,y0,W-48,y0+rh2],fill=ROW1 if r%2==0 else ROW2)
    ct(d,x2[0]+45,y0+9,f"{m}월",F(24),INK)
    ct(d,x2[1]+85,y0+9,f"{t:,.1f}",F(24),INK)
    ct(d,x2[2]+75,y0+9,f"{s:,.1f}",F(24),RED)
    sh=s/t*100
    d.rounded_rectangle([x2[3]+14,y0+7,x2[4]-14,y0+rh2-7],radius=8,fill=heat((sh-30)*15))
    ct(d,x2[3]+75,y0+9,f"{sh:.1f}%",F(23),INK if sh<45 else "#ffffff")
    bx0=x2[4]+16; full=x2[5]-16-150-bx0
    tw=full*t/1250; sw=full*s/1250
    d.rounded_rectangle([bx0,y0+13,bx0+tw,y0+33],radius=8,fill="#d9dee7")
    d.rounded_rectangle([bx0,y0+13,bx0+sw,y0+33],radius=8,fill="#e0524f")
    if m in top3:
        lab=top3[m]; lw=d.textlength(lab,font=F(19))
        lx=bx0+tw+14
        d.rounded_rectangle([lx,y0+9,lx+lw+20,y0+37],radius=12,fill="#fff7ed",outline="#fdba74")
        d.text((lx+10,y0+10),lab,font=F(19),fill=ORANGE)
y+=len(mon)*rh2
d.line([48,y,W-48,y],fill=LINE,width=2)
d.text((48,y+10),"1~10월은 각 월 발표 당시 잠정치(9월은 이후 1,213억$로 수정). 순위는 월 수출액 기준. 비중은 직접 계산.",font=F(18,False),fill=MUTE)
y+=62
# section 3 region
d.text((48,y),"③ 지역별 11월 수출 — 중국 단일국 첫 300억$ 돌파",font=F(30),fill=INK); y+=54
reg=[("중국",306.2,154.3,"사상 첫 300억$↑, 반도체·컴퓨터 세 자릿수↑"),("미국",262.2,153.3,"반도체 등 AI 품목 + 이차전지·자동차·철강"),("아세안",223.5,114.3,"월 기준 역대 최대"),("EU",66.4,24.4,"12개월 연속 플러스"),("중동",18.1,-16.8,"정세 불확실성·물류비 증가로 감소")]
c3=[("지역",140),("11월",150),("전년比",160),("규모",420),("메모",W-96-140-150-160-420)]
x3=[48]
for _,w in c3: x3.append(x3[-1]+w)
d.rounded_rectangle([48,y,W-48,y+50],radius=10,fill=HEAD)
for i,(nm,w) in enumerate(c3):
    if i==4: d.text((x3[i]+16,y+11),nm,font=F(22),fill=INK)
    else: ct(d,x3[i]+w/2,y+11,nm,F(22),INK)
y+=50; rh3=54
for r,(nm,v,p,memo) in enumerate(reg):
    y0=y+r*rh3
    d.rectangle([48,y0,W-48,y0+rh3],fill=ROW1 if r%2==0 else ROW2)
    ct(d,x3[0]+70,y0+11,nm,F(26),INK)
    ct(d,x3[1]+75,y0+11,f"{v:,.1f}",F(26),INK)
    d.rounded_rectangle([x3[2]+12,y0+8,x3[3]-12,y0+rh3-8],radius=10,fill=heat(p))
    s=("+" if p>=0 else "")+f"{p:.1f}%"
    ct(d,x3[2]+80,y0+12,s,F(24),txtcol(p) if p>=0 else BLUE)
    bx0=x3[3]+14; bw_=x3[4]-14-bx0
    d.rounded_rectangle([bx0,y0+18,bx0+bw_,y0+36],radius=9,fill="#eef1f6")
    d.rounded_rectangle([bx0,y0+18,bx0+bw_*v/320,y0+36],radius=9,fill=RED if p>=0 else BLUE)
    d.text((x3[4]+16,y0+14),memo,font=F(21,False),fill=SUB)
y+=len(reg)*rh3
d.line([48,y,W-48,y],fill=LINE,width=2)
y+=24
y=notes(d,["출처: 산업통상부 「2026년 11월 수출입 동향」(12/1)·「10월 수출입 동향」(11/1), 연합뉴스·뉴스핌 12/1 보도, KustomsFlow 월별 통계(산업부 원문 집계)",
"금액은 잠정치, 증감률은 전년 동월 대비. 억$ = 억 달러."],y,size=19,gap=30)
H2=y+80
im=im.crop((0,0,W,H2)); d=ImageDraw.Draw(im)
watermark(d,W,H2)
import os
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
out=f"{ROOT}/infographic-{n}.png"
im.save(out); print(out,W,H2)
