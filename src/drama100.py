from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1600; H=1700
im,d=new(W,H)
header(d,"100일의 거짓말 시청률","tvN 토일드라마 · 1~15회 전국 가구 시청률(닐슨코리아 유료플랫폼) · %")
eps=[(1,"10/10",5.3),(2,"10/11",7.6),(3,"10/17",7.0),(4,"10/18",9.0),(5,"10/24",6.5),(6,"10/25",9.5),
(7,"10/31",7.2),(8,"11/1",9.8),(9,"11/7",7.4),(10,"11/8",10.7),(11,"11/14",8.0),(12,"11/15",10.4),
(13,"11/21",10.0),(14,"11/22",11.7),(15,"11/28",9.5)]
SAT="#9db7e8"; SUN=BLUE
# legend
d.rectangle([60,180,84,204],fill=SAT); d.text((92,178),"토요일 방송",font=F(22),fill=INK)
d.rectangle([260,180,284,204],fill=SUN); d.text((292,178),"일요일 방송",font=F(22),fill=INK)
d.rectangle([460,180,484,204],fill=GOLD); d.text((492,178),"자체 최고(14회)",font=F(22),fill=INK)
base=760; ch=470; scale=ch/12.0
x0=70; bw=64; gap=34
for k in range(0,13,2):
    yy=base-k*scale
    d.line([48,yy,1552,yy],fill=LINE,width=1)
    d.text((52,yy-26),f"{k}",font=F(18,False),fill=MUTE)
for i,(n,dt,v) in enumerate(eps):
    x=x0+60+i*(bw+gap)
    col=GOLD if n==14 else (SUN if n%2==0 else SAT)
    h=v*scale
    d.rectangle([x,base-h,x+bw,base],fill=col)
    ct(d,x+bw/2,base-h-34,f"{v:.1f}",F(26),INK)
    ct(d,x+bw/2,base+8,f"{n}회",F(24),INK)
    ct(d,x+bw/2,base+38,dt,F(19,False),SUB)
d.line([48,base,1552,base],fill=INK,width=2)
y=base+84
d.text((48,y),"주말 쌍으로 보면 (토요일 → 일요일)",font=F(32),fill=INK)
y+=50
pairs=[(1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14)]
dd={n:v for n,_,v in eps}; dtd={n:t for n,t,_ in eps}
xs=[48,330,700,1070,1552]
d.rectangle([48,y,1552,y+54],fill=HEAD)
d.text((xs[0]+16,y+12),"주차",font=F(24),fill=INK)
for i,c in enumerate(["토요일 회차","일요일 회차","일요일이 더 높았나"]):
    ct(d,(xs[i+1]+xs[i+2])/2,y+12,c,F(24),INK)
y+=54
for i,(a,b) in enumerate(pairs):
    d.rectangle([48,y,1552,y+52],fill=ROW1 if i%2==0 else ROW2)
    d.text((xs[0]+16,y+10),f"{i+1}주차 ({dtd[a]}~{dtd[b]})",font=F(24),fill=INK)
    ct(d,(xs[1]+xs[2])/2,y+9,f"{a}회  {dd[a]:.1f}%",F(28),INK)
    ct(d,(xs[2]+xs[3])/2,y+9,f"{b}회  {dd[b]:.1f}%",F(28),BLUE)
    ct(d,(xs[3]+xs[4])/2,y+11,"예" if dd[b]>dd[a] else "아니오",F(26),GREEN)
    y+=52
d.line([48,y,1552,y],fill=LINE,width=2)
y+=30
bwid=486; g=22; bh=190
boxes=[
 ("첫 회 → 자체 최고","5.3% → 11.7%",["1회 5.3% · 14회 11.7%","14회 최고 분당 13.0%"],BLUE),
 ("15회 (11/28)","9.5%",["14회보다 2.2%p 하락","수도권 10.1%로 동시간대 전 채널 1위"],GOLD),
 ("토요일 vs 일요일","7주 연속 일요일이 높음",["1~14회 7쌍 모두 일요일 회차가 높음","첫 토요일 5.3%, 14회 전 토요일 10.0%"],GREEN),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bwid+g); box(d,xx,y,xx+bwid,y+bh,cc,a,b,c,bigsize=36 if i==2 else 42)
y+=bh+26
n=["* 닐슨코리아 유료플랫폼 가입 가구 전국 시청률(소수 첫째 자리 반올림). 1~15회 값은 복수 매체 보도 기준, 15회는 머니투데이·위키트리·마이드라마리스트가 같은 값을 보도",
"* 16회(최종회, 11/29 방송)는 시청률 집계 전이라 제외. 14회 최고 13.0%는 전국 기준(OSEN 11/23)",
"* 막대 아래 날짜는 방송일(2026년). 모든 수치는 방송 직후 보도 기준이며 이후 정정될 수 있음"]
ey=notes(d,n,y)
H=ey+84
im=im.crop((0,0,W,H)) if H<im.size[1] else im
d=ImageDraw.Draw(im)
watermark(d,W,im.size[1])
n_=15
while os.path.exists(f"{ROOT}/infographic-{n_}.png"): n_+=1
out=f"{ROOT}/infographic-{n_}.png"
assert not os.path.exists(out)
im.save(out); print(out, im.size, ey)
