from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=2280
im,d=new(W,H)
header(d,"올해 사이드카, 몇 번 울렸게?","2026년 코스피·코스닥 사이드카 기록 총정리 · 11/30 오늘 매수 사이드카까지")
UP="#d3302f"; DN="#1b62d6"; NAVY="#1e3a8a"
y=175
d.text((48,y),"① 월별 발동 횟수 (코스피+코스닥 합계)",font=F(34),fill=INK); y+=60
mon=[1,4,11,6,8,15,27,9,0,8,15]
ev={3:"미국·이란 전쟁",6:"단일종목 레버리지 ETF 상장(5/27) 뒤",7:"반도체 조정·반대매매",9:"0회"}
cx0=110; cx1=W-60; ch=420; base=y+ch
n=12; bw=(cx1-cx0)/n
for g in (0,10,20,30):
    gy=base-ch*g/30*0.86
    d.line([cx0-10,gy,cx1,gy],fill="#eceff4",width=2)
    d.text((48,gy-14),str(g),font=F(20,False),fill=MUTE)
def mc(v):
    t=v/27
    a=(254,226,226); b=(185,28,28)
    return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
for i in range(12):
    x=cx0+bw*i
    if i<11:
        v=mon[i]; h=ch*v/30*0.86
        d.rounded_rectangle([x+14,base-h,x+bw-14,base],radius=10,fill=mc(v) if v>0 else "#e5e7eb")
        ct(d,x+bw/2,base-h-40,f"{v}회",F(26),INK if v<27 else UP)
    else:
        d.rounded_rectangle([x+14,base-40,x+bw-14,base],radius=10,outline="#cbd5e1",width=2)
        ct(d,x+bw/2,base-80,"진행 전",F(20,False),MUTE)
    ct(d,x+bw/2,base+12,f"{i+1}월",F(24),INK)
# annotations
def ann(i,txt,yoff):
    x=cx0+bw*i+bw/2
    tw=d.textlength(txt,font=F(20))
    d.rounded_rectangle([x-tw/2-12,yoff,x+tw/2+12,yoff+36],radius=8,fill="#fff7ed",outline="#fdba74")
    ct(d,x,yoff+5,txt,F(20),"#c2410c")
ann(2,"미국·이란 전쟁",base-ch*11/30*0.86-100)
ann(5,"레버리지 ETF 상장 후",base-ch*15/30*0.86-100)
ann(6,"역대 월 최다",base-ch*27/30*0.86-30-60) if False else None
y=base+60
d.text((48,y),"7월 27회 = 코스피 15 + 코스닥 12 · 6월 15회 = 코스피 10 + 코스닥 5 · 11월은 11/30까지 누적 합계(104회)에서 계산",font=F(21,False),fill=SUB)
y+=70
# ---- section 2 records table ----
d.text((48,y),"② 얼마나 이례적이냐면",font=F(34),fill=INK); y+=60
cols=[("구분",330),("2026년",230),("2008년 금융위기",230),("2002~2025 누적",230),("비고",W-96-1020)]
xs=[48]
for _,w in cols: xs.append(xs[-1]+w)
d.rectangle([48,y,W-48,y+56],fill=HEAD)
for i,(c,w) in enumerate(cols):
    if i==0: d.text((xs[0]+16,y+13),c,font=F(24),fill=INK)
    else: ct(d,xs[i]+w/2,y+13,c,F(24),UP if i==1 else INK)
y+=56
rec=[
 ("코스피 사이드카",["63회","26회","60회","24년치보다 많음"]),
 ("  └ 매수 / 매도",["30 / 33","",  "",  "11/30 기준"]),
 ("코스피+코스닥 사이드카",["104회","45회","","2008년의 2.3배"]),
 ("코스닥 사이드카",["40회","","","11/26 기준 (매수 22 · 매도 18)"]),
 ("서킷브레이커",["16회","","","11/23 기준 · 코스피 11 · 코스닥 5"]),
 ("  └ 6~7월에 몰린 횟수",["10회","","","두 시장 같은 날 발동 5번"]),
]
for r,(lab,vals) in enumerate(rec):
    rh=58
    d.rectangle([48,y,W-48,y+rh],fill=ROW1 if r%2==0 else ROW2)
    d.text((xs[0]+16,y+14),lab,font=F(24) if not lab.startswith(" ") else F(22,False),fill=INK if not lab.startswith(" ") else SUB)
    for i,v in enumerate(vals):
        if not v: ct(d,xs[i+1]+cols[i+1][1]/2,y+10,"·",F(28,False),"#c4c9d2"); continue
        if i==0:
            d.rounded_rectangle([xs[1]+40,y+9,xs[2]-40,y+rh-9],radius=10,fill="#fee2e2")
            ct(d,xs[1]+cols[1][1]/2,y+12,v,F(27),UP)
        elif i==3: d.text((xs[4]+14,y+16),v,font=F(20,False),fill=SUB)
        else: ct(d,xs[i+1]+cols[i+1][1]/2,y+12,v,F(26),INK)
    y+=rh
y+=60
# ---- section 3 November log ----
d.text((48,y),"③ 11월, 위아래로 롤러코스터",font=F(34),fill=INK); y+=60
logc=[("날짜",170),("방향",160),("무슨 일",W-96-330)]
xs=[48]
for _,w in logc: xs.append(xs[-1]+w)
d.rectangle([48,y,W-48,y+54],fill=HEAD)
for i,(c,w) in enumerate(logc): ct(d,xs[i]+w/2,y+12,c,F(24),INK) if i<2 else d.text((xs[2]+16,y+12),c,font=F(24),fill=INK)
y+=54
log=[("11/5 (목)","매도","코스피 종가 −5.28%"),("11/6 (금)","매도","코스피 −6.02% · 서킷브레이커까지 발동"),("11/10 (화)","매수","장중 +5.62%까지 갔다가 종가 +4.39%로 상승폭 축소"),("11/24 (화)","매수","오전 9시 6분 발동 · 올해 양 시장 합계 100회 돌파"),("11/25 (수)","매도","장중 6% 넘게 급락 · 코스피 4700선까지 밀림"),("11/30 (월)","매수","낮 12시 16분 · 코스피200 선물 +5.05% · 증안펀드 기대감")]
for r,(dt,dr,tx) in enumerate(log):
    rh=58
    d.rectangle([48,y,W-48,y+rh],fill=ROW1 if r%2==0 else ROW2)
    ct(d,xs[0]+85,y+14,dt,F(23),INK)
    c=UP if dr=="매수" else DN
    d.rounded_rectangle([xs[1]+28,y+11,xs[2]-28,y+rh-11],radius=10,fill=c)
    ct(d,xs[1]+80,y+13,("▲ " if dr=="매수" else "▼ ")+dr,F(22),"#ffffff")
    d.text((xs[2]+16,y+14),tx,font=F(23,False),fill=INK)
    y+=rh
y+=60
# ---- section 4 rules ----
d.text((48,y),"④ 사이드카, 정확히 뭐야?",font=F(34),fill=INK); y+=60
cards=[("발동 조건 (코스피)","코스피200 선물이 전일 대비\n5% 이상 움직인 채 1분 지속"),("발동 조건 (코스닥)","코스닥150 선물 6% 이상\n+ 현물 3% 이상, 1분 지속"),("효과","그 방향 프로그램매매 호가만\n5분 정지 (거래 전체 정지 X)"),("9시 6분 쏠림","올해 코스피 61회 중 22회(36.1%)\n개장 5분 뒤 가장 이른 시각")]
cw=(W-96-3*20)/4
for i,(a,b) in enumerate(cards):
    x=48+i*(cw+20)
    d.rounded_rectangle([x,y,x+cw,y+170],radius=16,fill="#f8fafc",outline=LINE,width=2)
    ct(d,x+cw/2,y+20,a,F(25),NAVY)
    for k,l in enumerate(b.split("\n")): ct(d,x+cw/2,y+76+k*36,l,F(21,False),INK)
y+=170+26
d.text((48,y),"1996년 11월 25일 코스피 첫 도입 · 미국 NYSE는 1987년 도입 후 1999년 폐지",font=F(22,False),fill=SUB)
y+=60
y=notes(d,["· = 기사에 해당 수치 없음 · 같은 날 두 시장에서 발동하면 각각 1회로 셈 (한국거래소 집계 기준)",
 "출처: 이투데이(11/24), 이데일리(11/25), 법률방송뉴스(11/26), 뉴스1·파이낸셜뉴스(10/15), 머니투데이·EBN(11/30) — 모두 한국거래소 인용"],y,size=19,gap=30)
print("END",y)
watermark(d,W,H)
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
p=f"{ROOT}/infographic-{n}.png"; im.save(p); print(p)
