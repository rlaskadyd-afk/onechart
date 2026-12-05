from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os, datetime as dt; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=2400
im,d=new(W,H)
header(d,"아이브 5년, 음악방송 1위 83번","2021.12.1 데뷔 · 곡별×방송별 히트맵 + 83번 날짜 타임라인")
SH=["인기가요","음악중심","뮤직뱅크","엠카운트다운","쇼챔피언","더 쇼"]
# song: (name,color,period,[인기,음중,뮤뱅,엠카,쇼챔,더쇼],dates)
D=lambda s:[dt.date.fromisoformat(x) for x in s.split()]
songs=[
("After LIKE","#e11d48","2022.08.30 ~ 10.23",[1,4,4,1,2,2],"2022-08-30 2022-08-31 2022-09-02 2022-09-03 2022-09-06 2022-09-07 2022-09-09 2022-09-15 2022-09-17 2022-09-23 2022-09-24 2022-10-07 2022-10-22 2022-10-23",[1,3,2,3,0,0]),
]
# dates with show index per win: (date, showidx) ; show idx: 0 인기 1 음중 2 뮤뱅 3 엠카 4 쇼챔 5 더쇼
S={"인":0,"음":1,"뮤":2,"엠":3,"챔":4,"더":5}
raw={
"Eleven":"2021-12-08챔 2021-12-14더 2021-12-15챔 2021-12-17뮤 2021-12-18음 2022-01-08음 2022-01-09인 2022-01-15음 2022-01-16인 2022-01-22음 2022-01-23인 2022-02-11뮤 2022-02-18뮤",
"Love Dive":"2022-04-12더 2022-04-13챔 2022-04-15뮤 2022-04-19더 2022-04-22뮤 2022-04-29뮤 2022-05-05엠 2022-05-08인 2022-07-03인 2022-07-17인",
"After LIKE":"2022-08-30더 2022-08-31챔 2022-09-02뮤 2022-09-03음 2022-09-06더 2022-09-07챔 2022-09-09뮤 2022-09-15엠 2022-09-17음 2022-09-23뮤 2022-09-24음 2022-10-07뮤 2022-10-22음 2022-10-23인",
"Kitsch":"2023-04-08음 2023-04-09인",
"I AM":"2023-04-18더 2023-04-19챔 2023-04-20엠 2023-04-21뮤 2023-04-22음 2023-04-23인 2023-04-27엠 2023-06-18인 2023-06-25인",
"Either Way":"2023-10-29인",
"Baddie":"2023-10-25챔 2023-10-26엠 2023-11-12인 2023-11-19인 2023-12-03인",
"Rebel Heart":"2025-01-23엠 2025-01-24뮤 2025-01-25음 2025-01-26인 2025-01-30엠 2025-02-02인 2025-02-06엠 2025-02-08음 2025-02-09인 2025-02-14뮤 2025-02-22음",
"Attitude":"2025-02-13엠 2025-02-16인 2025-02-23인 2025-03-01음",
"XOXZ":"2025-09-05뮤 2025-09-06음 2025-09-07인 2025-10-18음 2025-10-19인",
"Bang Bang":"2026-02-26엠 2026-02-27뮤 2026-02-28음 2026-03-01인 2026-03-06뮤 2026-03-07음 2026-03-08인 2026-03-13뮤",
"Blackhole":"2026-03-04챔",
}
col={"After LIKE":"#e11d48","Eleven":"#2563eb","Rebel Heart":"#7c3aed","Love Dive":"#0d9488","I AM":"#ea580c","Bang Bang":"#ca8a04","Baddie":"#4d7c0f","XOXZ":"#be185d","Attitude":"#6b7280","Kitsch":"#a16207","Either Way":"#475569","Blackhole":"#111827"}
order=["After LIKE","Eleven","Rebel Heart","Love Dive","I AM","Bang Bang","Baddie","XOXZ","Attitude","Kitsch","Either Way","Blackhole"]
wins={}
for k,v in raw.items():
    L=[]
    for t in v.split():
        L.append((dt.date.fromisoformat(t[:10]),S[t[10]]))
    wins[k]=L
# verify against gayo.wiki numbers
exp={"After LIKE":(14,[1,4,4,1,2,2]),"Eleven":(13,[3,4,3,0,2,1]),"Rebel Heart":(11,[3,3,2,3,0,0]),"Love Dive":(10,[3,0,3,1,1,2]),"I AM":(9,[3,1,1,2,1,1]),"Bang Bang":(8,[2,2,3,1,0,0]),"Baddie":(5,[3,0,0,1,1,0]),"XOXZ":(5,[2,2,1,0,0,0]),"Attitude":(4,[2,1,0,1,0,0]),"Kitsch":(2,[1,1,0,0,0,0]),"Either Way":(1,[1,0,0,0,0,0]),"Blackhole":(1,[0,0,0,0,1,0])}
cnt={}
for k in order:
    c=[0]*6
    for _,s in wins[k]: c[s]+=1
    assert (len(wins[k]),c)==exp[k],(k,len(wins[k]),c,exp[k])
    cnt[k]=c
tot=sum(len(v) for v in wins.values()); assert tot==83
colsum=[sum(cnt[k][i] for k in order) for i in range(6)]; assert colsum==[24,18,17,10,8,6],colsum
yr={}
for v in wins.values():
    for dd,_ in v: yr[dd.year]=yr.get(dd.year,0)+1
assert yr=={2021:5,2022:32,2023:17,2025:20,2026:9},yr
# ---- KPI
y=196; bw=358; g=24; bh=196
kp=[("통산 음악방송 1위","83회",["6개 방송 합계","2021.12.8 ~ 2026.3.13"],BLUE),
    ("1위 한 노래","12곡",["Eleven부터 Blackhole까지","2024년은 1위 0회"],GREEN),
    ("한 곡 최다","After LIKE 14회",["2022.8.30 ~ 10.23","6개 방송 전부 1위"],RED),
    ("데뷔 후 첫 1위까지","7일",["12/1 데뷔 → 12/8 쇼챔피언","Eleven 첫 1위"],ORANGE)]
for i,(a,b,c,cc) in enumerate(kp):
    x=48+i*(bw+g); box(d,x,y,x+bw,y+bh,cc,a,b,c,bigsize=36 if len(b)>6 else 50)
y+=bh+30
# ---- year strip
d.text((48,y),"연도별 음악방송 1위",font=F(30),fill=INK); y+=50
yrs=[2021,2022,2023,2024,2025,2026]
cw=(1504-5*14)/6; barmax=110
for i,yy in enumerate(yrs):
    x=48+i*(cw+14); v=yr.get(yy,0)
    d.rounded_rectangle([x,y,x+cw,y+190],radius=16,fill=ROW1,outline=LINE,width=2)
    ct(d,x+cw/2,y+10,str(yy),F(24),INK)
    ct(d,x+cw/2,y+44,f"{v}회",F(40),BLUE if v else MUTE)
    bl=barmax*v/32
    d.rounded_rectangle([x+20,y+110,x+cw-20,y+126],radius=8,fill="#e3e8f2")
    if v: d.rounded_rectangle([x+20,y+110,x+20+(cw-40)*v/32,y+126],radius=8,fill=BLUE)
    cap={2021:"Eleven",2022:"Eleven·Love Dive·After LIKE",2023:"Kitsch·I AM·Baddie 외",2024:"1위 기록 없음",2025:"Rebel Heart·Attitude·XOXZ",2026:"Bang Bang·Blackhole"}[yy]
    cf=F(17,False)
    if d.textlength(cap,font=cf)>cw-16: cf=F(15,False)
    ct(d,x+cw/2,y+142,cap,cf,SUB)
    ct(d,x+cw/2,y+164,"(활동 곡)" if False else "",F(14,False),SUB)
y+=190+34
# ---- heatmap
d.text((48,y),"곡별 × 방송별 1위 횟수",font=F(30),fill=INK)
d.text((48+d.textlength("곡별 × 방송별 1위 횟수",font=F(30))+16,y+8),"색이 진할수록 많이 1위 · 인기가요가 24회로 최다",font=F(21,False),fill=SUB)
y+=52
SX=650; SW=118; TX=SX+6*SW
rh=46
d.rectangle([48,y,1552,y+rh+8],fill=HEAD)
d.text((64,y+10),"노래",font=F(22),fill=INK)
d.text((396,y+10),"첫 1위 ~ 마지막 1위",font=F(22),fill=INK)
for i,s in enumerate(SH):
    f=F(21) if len(s)<6 else F(19)
    ct(d,SX+i*SW+SW/2,y+11,s,f,INK)
ct(d,TX+97,y+10,"합계",F(22),INK)
y+=rh+8
def heat(v):
    if v==0: return "#ffffff",LINE
    t=min(v,4)/4
    a=(238,243,252); b=(27,98,214)
    c=tuple(int(a[j]+(b[j]-a[j])*t) for j in range(3))
    return "#%02x%02x%02x"%c,("#ffffff" if v>=3 else INK)
for r,k in enumerate(order):
    yy=y+r*rh
    d.rectangle([48,yy,1552,yy+rh],fill=ROW1 if r%2==0 else ROW2)
    d.ellipse([64,yy+14,82,yy+32],fill=col[k])
    d.text((94,yy+7),k,font=F(26),fill=INK)
    p,q=raw[k],wins[k]
    a_,b_=q[0][0],q[-1][0]
    ps=f"{a_.year}.{a_.month:02d}.{a_.day:02d}" if a_==b_ else (f"{a_.year}.{a_.month:02d}.{a_.day:02d} ~ {b_.month:02d}.{b_.day:02d}" if a_.year==b_.year else f"{a_.year}.{a_.month:02d}.{a_.day:02d} ~ {b_.year}.{b_.month:02d}.{b_.day:02d}")
    d.text((396,yy+10),ps,font=F(21,False),fill=SUB)
    for i in range(6):
        v=cnt[k][i]; bgc,fg=heat(v)
        d.rounded_rectangle([SX+i*SW+6,yy+5,SX+(i+1)*SW-6,yy+rh-5],radius=8,fill=bgc)
        ct(d,SX+i*SW+SW/2,yy+8,str(v) if v else "–",F(24) if v else F(22,False),fg)
    n=len(q)
    d.rounded_rectangle([TX+12,yy+14,TX+12+int(120*n/14),yy+rh-14],radius=6,fill=col[k])
    d.text((TX+12+int(120*n/14)+10,yy+7),str(n),font=F(26),fill=INK)
yy=y+12*rh
d.rectangle([48,yy,1552,yy+rh+6],fill=HEAD)
d.text((94,yy+9),"합계",font=F(26),fill=INK)
for i,v in enumerate(colsum):
    ct(d,SX+i*SW+SW/2,yy+9,str(v),F(26),BLUE)
d.text((TX+12,yy+9),"83",font=F(28),fill=RED)
y=yy+rh+6+36
# ---- timeline
d.text((48,y),"83번 날짜 타임라인",font=F(30),fill=INK)
d.text((48+d.textlength("83번 날짜 타임라인",font=F(30))+16,y+8),"점 하나 = 1위 한 번 · 색은 위 표의 노래 색",font=F(21,False),fill=SUB)
y+=54
tx0=190; tx1=1536
t0=dt.date(2021,12,1); t1=dt.date(2026,4,1)
TX_=lambda dd: tx0+(tx1-tx0)*(dd-t0).days/(t1-t0).days
ry=38
top=y
d.rectangle([48,top,1552,top+34],fill=HEAD)
for yy_ in range(2022,2027):
    xx=TX_(dt.date(yy_,1,1))
    ct(d,xx,top+4,str(yy_),F(20),INK)
y=top+34
order_rows=[0,1,2,3,4,5]
for i,s in enumerate(SH):
    ry0=y+i*ry
    d.rectangle([48,ry0,1552,ry0+ry],fill=ROW1 if i%2==0 else ROW2)
    d.text((64,ry0+8),s,font=F(22),fill=INK)
for yy_ in range(2022,2027):
    xx=TX_(dt.date(yy_,1,1)); d.line([xx,y,xx,y+6*ry],fill=LINE,width=2)
# 2024 band label
x24a=TX_(dt.date(2024,1,1)); x24b=TX_(dt.date(2025,1,1))
ct(d,(x24a+x24b)/2,y+6*ry/2-16,"2024년 · 1위 0회",F(26),MUTE)
for k in order:
    for dd,si in wins[k]:
        cx=TX_(dd); cy=y+si*ry+ry/2
        d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=col[k],outline="#ffffff",width=2)
y+=6*ry+14
d.line([48,y,1552,y],fill=LINE,width=2)
y+=18
# insight boxes
bw=486; g=23; bh=176
bx=[("그랜드슬램","I AM · 2023.4.18~23",["활동 첫 주에 6개 방송 전부 1위","인기가요 3번 · 통산 1위 9회"],ORANGE),
    ("1위 가장 많이 한 방송","인기가요 24회",["음악중심 18 · 뮤직뱅크 17","엠카 10 · 쇼챔 8 · 더 쇼 6"],GREEN),
    ("2026년 1위","9회 (Bang Bang 8 + Blackhole 1)",["2/26~3/13 사이 · 마지막은 3/13 뮤직뱅크","Looks Can Kill은 1위 없음(11/11 기준)"],BLUE)]
for i,(a,b,c,cc) in enumerate(bx):
    x=48+i*(bw+g); box(d,x,y,x+bw,y+bh,cc,a,b,c,bigsize=30)
y+=bh+26
n=["* 음악방송 1위 기록: 가요위키(gayo.wiki) 아이브 페이지 곡별·방송별 표, 나무위키 IVE/수상 날짜별 목록(2026.3.13 기준 83회)을 대조. 방송별 합계(24·18·17·10·8·6)와 곡별·연도별 합이 두 곳 모두 일치",
"* 최근 활동 Looks Can Kill은 11/11 기준 음악방송 1위 기록 없음(트렌드픽 11/11, 나무위키 Looks Can Kill) · 83회는 2026.3.13 마지막 1위까지 합친 기록 · 데뷔일 2021.12.1"]
ey=notes(d,n,y,size=17,gap=28)
Hh=ey+78
im=im.crop((0,0,W,Hh)); d=ImageDraw.Draw(im)
watermark(d,W,Hh)
k=35
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out,im.size)
