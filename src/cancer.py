from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
P=["'93-95","'96-00","'01-05","'06-10","'11-15","'16-20","'19-23"]
R=[ # rank,name,count,share,male,female,surv7,delta
(None,"모든 암",288613,100.0,None,None,[42.9,45.2,54.2,65.5,70.8,71.7,73.7],30.8),
(1,"갑상선",35440,12.3,6,2,[94.5,95.0,98.4,100.0,100.2,100.1,100.2],5.7),
(2,"폐",32953,11.4,2,4,[12.5,13.7,16.6,20.3,27.7,37.6,42.5],30.0),
(3,"대장",32610,11.3,4,3,[56.2,58.9,67.0,73.9,76.2,74.4,75.6],19.4),
(4,"유방",29871,10.3,None,1,[79.3,83.7,88.7,91.2,92.8,94.0,94.7],15.4),
(5,"위",28943,10.0,3,5,[43.9,47.3,58.0,68.4,75.9,78.0,78.6],34.7),
(6,"전립선",22640,7.8,1,None,[59.2,69.4,81.1,92.0,94.3,95.6,96.9],37.7),
(7,"간",14707,5.1,5,8,[11.8,14.1,20.6,28.4,34.8,39.2,40.4],28.6),
(8,"췌장",9748,3.4,8,6,[10.7,8.7,8.4,8.7,11.1,15.1,17.0],6.3),
(9,"담낭·담도",7997,2.8,10,9,[18.7,20.7,23.1,26.9,28.4,28.4,29.0],10.3),
(10,"신장",7367,2.6,7,None,[64.3,67.0,73.7,78.6,82.6,85.7,87.9],23.6),
]
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def heat(v):
    v=max(0,min(100,v))
    red=(248,196,196); yel=(253,236,170); grn=(178,228,190)
    c=lerp(red,yel,v/50) if v<50 else lerp(yel,grn,(v-50)/50)
    return "#%02x%02x%02x"%c
W=1900; x0=40
cols=[("순위",80),("암종",170),("2023 발생자수",300),("비중",100),("남",80),("여",80)]+[(p,122) for p in P]+[("30년 증감",146)]
tot=sum(w for _,w in cols); assert tot<=W-2*x0, tot
RH=86
H=300+130+RH*len(R)+300
im,d=new(W,H)
header(d,"한국인 암 10종 · 발생 vs 5년 생존율 30년","2023 국가암등록통계(2026.1 발표) · 발생 순위 + 생존율 히트맵")
d.text((60,160),"생존율 = 5년 상대생존율(같은 성·나이 일반인 대비) · 남/여 = 성별 발생 순위(TOP10 밖은 –)",font=F(24,False),fill=SUB)
# legend
lx=60; ly=210
d.text((lx,ly),"생존율 색",font=F(22),fill=INK)
for k,v in enumerate([10,30,50,70,90,100]):
    bx=lx+120+k*96
    d.rounded_rectangle([bx,ly-2,bx+88,ly+34],radius=8,fill=heat(v)); ct(d,bx+44,ly+2,f"{v}%",F(20),INK)
top=270
# group header
xs=[x0]
for _,w in cols: xs.append(xs[-1]+w)
gx0=xs[6]; gx1=xs[13]
d.rounded_rectangle([xs[2],top,xs[6]-4,top+40],radius=8,fill=BLUE); ct(d,(xs[2]+xs[6])/2,top+5,"2023년 발생",F(22),"#ffffff")
d.rounded_rectangle([gx0+4,top,gx1-4,top+40],radius=8,fill=GREEN); ct(d,(gx0+gx1)/2,top+5,"진단 시기별 5년 생존율 (%)",F(22),"#ffffff")
y=top+50
d.rectangle([x0,y,xs[-1],y+60],fill=HEAD)
for k,(n,w) in enumerate(cols): ct(d,xs[k]+w/2,y+15,n,F(22),INK)
y+=60
mx=35440
for r,(rk,nm,c,sh,m,f,sv,dl) in enumerate(R):
    bg=("#eef2f7" if r==0 else (ROW1 if r%2 else ROW2))
    d.rectangle([x0,y,xs[-1],y+RH],fill=bg)
    cy=y+RH/2-17
    ct(d,xs[0]+40,cy,"" if rk is None else str(rk),F(28),GOLD if rk==1 else INK)
    d.text((xs[1]+14,cy-2),nm,font=F(30),fill=INK)
    if r==0:
        ct(d,xs[2]+150,cy,f"{c:,}명",F(28),INK)
    else:
        bw=int((cols[2][1]-150)*c/mx)
        d.rounded_rectangle([xs[2]+12,y+28,xs[2]+12+bw,y+RH-28],radius=6,fill="#9db8ea")
        d.text((xs[2]+20+bw,cy),f"{c:,}",font=F(26),fill=INK)
    ct(d,xs[3]+50,cy,f"{sh:.1f}%",F(24,False),SUB)
    for k,v in ((4,m),(5,f)):
        if v is None: ct(d,xs[k]+40,cy,"–",F(26,False),MUTE)
        else:
            col=BLUE if k==4 else "#db2777"
            if v==1: d.ellipse([xs[k]+20,cy-4,xs[k]+60,cy+36],fill=col); ct(d,xs[k]+40,cy,"1",F(26),"#ffffff")
            else: ct(d,xs[k]+40,cy,str(v),F(26),col)
    for j,v in enumerate(sv):
        bx=xs[6+j]
        d.rounded_rectangle([bx+5,y+8,bx+cols[6+j][1]-5,y+RH-8],radius=10,fill=heat(v))
        ct(d,bx+cols[6+j][1]/2,cy,f"{v:.1f}",F(28 if j==6 else 25),INK)
    ct(d,xs[13]+73,cy,f"+{dl:.1f}%p",F(26),GREEN if dl>=20 else INK)
    d.line([x0,y+RH,xs[-1],y+RH],fill=LINE,width=1)
    y+=RH
# bottom insight cards
y+=34
cards=[("조기 발견하면","92.7%","조기 진단 환자 5년 생존율"),("멀리 퍼진 뒤면","27.8%","원격 전이로 진단된 환자"),("평생 암 걸릴 확률","남 44.6% · 여 38.2%","현재 발생률이 이어진다고 가정"),("암 사망률 (10만 명당)","한국 64.3","일본 78.6 · 미국 82.3 (세계표준인구)")]
cw=(xs[-1]-x0-3*20)/4
for k,(a,b,c2) in enumerate(cards):
    bx=x0+k*(cw+20)
    d.rounded_rectangle([bx,y,bx+cw,y+170],radius=16,fill="#f6f8fb",outline=LINE,width=2)
    ct(d,bx+cw/2,y+18,a,F(24),SUB)
    ct(d,bx+cw/2,y+56,b,F(40 if len(b)<8 else 32),RED if k==1 else (GREEN if k in (0,3) else BLUE))
    ct(d,bx+cw/2,y+122,c2,F(19,False),MUTE)
notes(d,["출처: 보건복지부·중앙암등록본부 '2023년 국가암등록통계'(국가암정보센터 cancer.go.kr), 연합뉴스 2026.1.20 보도 교차 확인","30년 증감 = '93-'95 대비 '19-'23 생존율 차이 · 갑상선 100% 초과는 일반인보다 생존율이 높다는 뜻"],H-120,size=19)
watermark(d,W,H)
n=max(int(re.findall(r"(\d+)",p)[-1]) for p in glob.glob(str(ROOT / "infographic-*.png")))+1
out=f"{ROOT}/infographic-{n}.png"; im.save(out); print(out,W,H)
