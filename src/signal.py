from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1700; H=2820
im,d=new(W,H)
header(d,"시그널 정주행 지도 · 시즌2 전에 이거 하나면 끝","시즌1 16회 시청률 × 사건 흐름 + 시즌1 vs 시즌2 비교 + 12월 방송표")
NAVY="#1e3a8a"; RED="#b91c1c"
y=180
d.text((48,y),"① 시즌1 (2016) 회차별 시청률 × 어느 사건이 나오나",font=F(34),fill=INK); y+=62
eps=[(1,"1/22(금)",5.415,5.960),(2,"1/23(토)",6.926,7.343),(3,"1/29(금)",8.239,8.910),(4,"1/30(토)",7.666,8.601),(5,"2/5(금)",7.789,7.568),(6,"2/6(토)",7.077,6.710),(7,"2/12(금)",8.612,8.454),(8,"2/13(토)",7.784,7.913),(9,"2/19(금)",7.803,7.672),(10,"2/20(토)",9.195,8.945),(11,"2/26(금)",10.456,11.915),(12,"2/27(토)",10.065,10.865),(13,"3/4(금)",9.667,8.918),(14,"3/5(토)",11.120,12.155),(15,"3/11(금)",10.772,12.145),(16,"3/12(토)",12.544,None)]
arcs=[("김윤정\n유괴 사건",1,2,"#7c3aed"),("경기남부\n연쇄살인",2,4,"#b91c1c"),("대도 사건·\n한영대교",5,7,"#c2410c"),("신다혜\n실종",7,8,"#a16207"),("홍원동\n연쇄살인",9,11,"#0f766e"),("인주\n여고생 사건",11,14,"#1d4ed8"),("이재한·안치수\n사건",11,16,"#111827")]
cols=[70,140,360,120]+[130]*7
xs=[48]
for w in cols: xs.append(xs[-1]+w)
hh=84
d.rectangle([48,y,xs[-1],y+hh],fill=HEAD)
for i,t in enumerate(["회","방송일","전국 시청률 (AGB)","서울"]):
    ct(d,(xs[i]+xs[i+1])/2,y+26,t,F(22),INK)
for k,(nm,a,b,c) in enumerate(arcs):
    i=4+k
    ls=nm.split("\n")
    for j,l in enumerate(ls): ct(d,(xs[i]+xs[i+1])/2,y+12+j*30,l,F(20),c)
y+=hh
RH=54; top=y
def heat(v):
    t=(v-5.4)/(12.6-5.4); a=(254,242,242); b=(239,68,68)
    return tuple(int(a[i]+(b[i]-a[i])*t*0.75) for i in range(3))
for r,(e,dt,nat,seo) in enumerate(eps):
    d.rectangle([48,y,xs[-1],y+RH],fill=ROW1 if r%2==0 else ROW2)
    ct(d,xs[0]+35,y+12,str(e),F(24),INK)
    ct(d,xs[1]+70,y+14,dt,F(21,False),SUB)
    bx0=xs[2]+12; bx1=xs[3]-110
    w=(bx1-bx0)*nat/13
    d.rounded_rectangle([bx0,y+13,bx0+w,y+RH-13],radius=7,fill=RED if e==16 else heat(nat))
    d.text((bx0+w+10,y+11),f"{nat:.2f}%",font=F(23),fill=RED if e==16 else INK)
    ct(d,xs[3]+60,y+13,f"{seo:.2f}%" if seo else "·",F(21,False),INK if seo else "#c4c9d2")
    for k,(nm,a,b,c) in enumerate(arcs):
        i=4+k
        if a<=e<=b:
            rr=[xs[i]+18,y+(4 if e>a else 12),xs[i+1]-18,y+RH-(4 if e<b else 12)]
            d.rectangle(rr,fill=c)
    y+=RH
for k in range(len(cols)+1): d.line([xs[k],top,xs[k],y],fill="#e5e7eb",width=1)
d.line([48,y,xs[-1],y],fill=LINE,width=2)
y+=14
d.text((48,y),"평균 8.82% (AGB 전국) · 마지막 16회 12.54%가 최고 · 막대 색이 진할수록 높음 · 서울 16회 수치는 출처에 없음",font=F(21,False),fill=SUB)
y+=70
# ---- section 2 ----
d.text((48,y),"② 시즌1 vs 시즌2, 뭐가 달라?",font=F(34),fill=INK); y+=62
cc=[300,(W-96-300)/2,(W-96-300)/2]; xs=[48]
for w in cc: xs.append(xs[-1]+w)
d.rectangle([48,y,W-48,y+58],fill=HEAD)
for i,t in enumerate(["","시그널 (2016)","두 번째 시그널 (2026)"]):
    ct(d,(xs[i]+xs[i+1])/2,y+13,t,F(26),INK if i<2 else "#c2410c")
y+=58
cmp=[("방송 기간","2016.1.22 ~ 3.12","2026.12.7 ~ 12.28 (예정)"),("요일·시간","금·토 밤 8시 30분","월·화 밤 10시"),("회차","16부작","8부작 (첫 주 3회 몰아서)"),("극본","김은희","김은희"),("연출","김원석","안태진 (영화 '올빼미')"),("제작사","에이스토리","스튜디오드래곤 · 비에이엔터 · 바람픽쳐스"),("돌아오는 주연","이제훈 · 김혜수 · 조진웅","박해영 · 차수현 · 이재한 그대로"),("새 얼굴","—","안재홍 · 조우진(특별출연)"),("손현주 (장영철)","특별출연","주요 인물로"),("이야기","무전으로 장기 미제 사건 추적","과거가 바뀌며 현재까지 뒤틀림")]
for r,(a,b,c) in enumerate(cmp):
    rh=56
    d.rectangle([48,y,W-48,y+rh],fill=ROW1 if r%2==0 else ROW2)
    d.text((xs[0]+18,y+14),a,font=F(23),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+14,b,F(23,False),INK if b!="—" else "#b8bec8")
    same = b==c
    ct(d,(xs[2]+xs[3])/2,y+14,c,F(23) if not same else F(23,False),"#c2410c" if not same else INK)
    y+=rh
d.line([xs[2],y-56*len(cmp),xs[2],y],fill=LINE,width=1)
y+=60
# ---- section 3 calendar ----
d.text((48,y),"③ 12월 방송표 (tvN 밤 10시)",font=F(34),fill=INK); y+=62
cal=[("12/7","월","1·2회","연속 방송"),("12/8","화","3회",""),("12/14","월","4회",""),("12/15","화","5회",""),("12/21","월","6회",""),("12/22","화","7회",""),("12/28","월","8회","최종회")]
cw=(W-96-6*14)/7
for i,(dt,dw,ep,note) in enumerate(cal):
    x=48+i*(cw+14)
    hot = i==0 or i==6
    d.rounded_rectangle([x,y,x+cw,y+170],radius=16,fill="#fff7ed" if hot else "#f8fafc",outline="#fdba74" if hot else LINE,width=2)
    ct(d,x+cw/2,y+16,f"{dt} ({dw})",F(23),SUB)
    ct(d,x+cw/2,y+56,ep,F(40),"#c2410c" if hot else NAVY)
    if note: ct(d,x+cw/2,y+120,note,F(20,False),SUB)
y+=170+60
# ---- section 4 awards ----
d.text((48,y),"④ 시즌1이 받은 상 (2016)",font=F(34),fill=INK); y+=62
aw=[("백상예술대상","드라마 작품상"),("백상예술대상","여자 최우수연기상 · 김혜수"),("백상예술대상","극본상 · 김은희"),("APAN 스타 어워즈","중편 남자 최우수상 · 조진웅"),("APAN 스타 어워즈","작가상 · 김은희"),("tvN10 어워즈","드라마 연기대상 · 조진웅"),("tvN10 어워즈","여자배우상 · 김혜수"),("tvN10 어워즈","PD 초이스 · 이제훈"),("아시아 아티스트 어워즈","드라마 부문 대상 · 조진웅")]
gw=(W-96-2*16)/3
for i,(a,b) in enumerate(aw):
    x=48+(i%3)*(gw+16); yy=y+(i//3)*96
    d.rounded_rectangle([x,yy,x+gw,yy+82],radius=14,fill=ROW1,outline=LINE,width=2)
    d.text((x+20,yy+10),a,font=F(20,False),fill=MUTE)
    d.text((x+20,yy+38),b,font=F(24),fill=INK)
y+=3*96+30
y=notes(d,["시청률: AGB 닐슨 전국·서울 (한국어·영어 위키백과 시청률 표 대조) · 사건 구간: 한국어 위키백과 '사건별 인물' 화수 기준",
 "시즌2 정보: tvN 공식입장(매일경제 11/6), bnt뉴스(11/24), 위키백과 '두 번째 시그널' · · = 출처에 수치 없음"],y,size=19,gap=30)
print("END",y)
watermark(d,W,H)
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
p=f"{ROOT}/infographic-{n}.png"; im.save(p); print(p)
