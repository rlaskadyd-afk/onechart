from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
# (era, kr, en, kind, year, rt, meta, cinema, ww_usd_m, budget_usd_m, osc_nom, osc_win)
R=[
("공화국 말기","애콜라이트","The Acolyte","S",2024,79,67,None,None,None,None,None),
("공화국 말기","에피소드 1 보이지 않는 위험","The Phantom Menace","M",1999,54,51,"A−",1046.515,115,3,0),
("공화국 말기","에피소드 2 클론의 습격","Attack of the Clones","M",2002,62,54,"A−",653.780,115,1,0),
("공화국 말기","클론전쟁 (극장판 애니)","The Clone Wars","M",2008,18,35,"B−",68.283,8.5,0,0),
("공화국 말기","에피소드 3 시스의 복수","Revenge of the Sith","M",2005,79,68,"A−",905.596,113,1,0),
("제국 시대","한 솔로","Solo: A Star Wars Story","M",2018,69,62,"A−",392.925,299.8,1,0),
("제국 시대","오비완 케노비","Obi-Wan Kenobi","S",2022,82,73,None,None,None,None,None),
("제국 시대","안도르 시즌1","Andor S1","S",2022,96,74,None,None,None,None,None),
("제국 시대","안도르 시즌2","Andor S2","S",2025,97,92,None,None,None,None,None),
("제국 시대","로그 원","Rogue One","M",2016,84,65,"A",1058.682,271,2,0),
("오리지널 3부작","에피소드 4 새로운 희망","A New Hope","M",1977,93,90,None,775.398,11,10,6),
("오리지널 3부작","에피소드 5 제국의 역습","The Empire Strikes Back","M",1980,93,82,"A+",550.016,18,3,1),
("오리지널 3부작","에피소드 6 제다이의 귀환","Return of the Jedi","M",1983,83,58,"A+",482.466,32.5,4,0),
("신공화국","만달로리안 시즌1","The Mandalorian S1","S",2019,93,70,None,None,None,None,None),
("신공화국","만달로리안 시즌2","The Mandalorian S2","S",2020,93,76,None,None,None,None,None),
("신공화국","북 오브 보바 펫","The Book of Boba Fett","S",2021,66,59,None,None,None,None,None),
("신공화국","만달로리안 시즌3","The Mandalorian S3","S",2023,84,70,None,None,None,None,None),
("신공화국","아소카","Ahsoka","S",2023,85,68,None,None,None,None,None),
("신공화국","스켈레톤 크루","Skeleton Crew","S",2024,92,72,None,None,None,None,None),
("신공화국","만달로리안과 그로구","The Mandalorian and Grogu","M",2026,61,53,"A−",345.167,165,None,None),
("시퀄 3부작 이후","에피소드 7 깨어난 포스","The Force Awakens","M",2015,93,80,"A",2071.310,535.5,5,0),
("시퀄 3부작 이후","에피소드 8 라스트 제다이","The Last Jedi","M",2017,91,84,"A",1334.408,343.2,4,0),
("시퀄 3부작 이후","에피소드 9 라이즈 오브 스카이워커","The Rise of Skywalker","M",2019,51,53,"B+",1077.022,490.2,3,0),
("시퀄 3부작 이후","스타파이터","Star Wars: Starfighter","U",2027,None,None,None,None,None,None,None),
]
assert len(R)==24
films=[r for r in R if r[3]=="M"]
assert sum(r[10] for r in films if r[10] is not None)==37 and sum(r[11] for r in films if r[11] is not None)==7
rank={r[1]:i+1 for i,r in enumerate(sorted(films,key=lambda r:-r[8]))}
ERA_C={"공화국 말기":"#1d4ed8","제국 시대":"#b91c1c","오리지널 3부작":"#a16207","신공화국":"#0f766e","시퀄 3부작 이후":"#7c3aed"}
ERA_S={"공화국 말기":"애콜라이트 ~ 에피소드 3","제국 시대":"3편 이후 ~ 4편 직전","오리지널 3부작":"1977~1983 원조","신공화국":"6편 이후 ~ 7편 이전","시퀄 3부작 이후":"7~9편 + 신작"}
def heat(v,lo):
    # lo = threshold shift (RT 0, Meta -10)
    v=v-lo
    if v>=90: return "#0f7a3d","#ffffff"
    if v>=80: return "#5fb37a","#ffffff"
    if v>=70: return "#c6e6b3",INK
    if v>=60: return "#fbe7a1",INK
    if v>=50: return "#f9c48a",INK
    return "#ef6b5b","#ffffff"
def mult_c(x):
    if x>=20: return "#0f7a3d","#ffffff"
    if x>=8: return "#5fb37a","#ffffff"
    if x>=3.5: return "#c6e6b3",INK
    if x>=2: return "#fbe7a1",INK
    return "#f9c48a",INK
def usd(m):
    return f"{m/100:.1f}억$" if m>=100 else f"{m*100:,.0f}만$".replace(".0","")
cols=[("순서",70),("작품",470),("구분",96),("공개",86),("로튼 평론",150),("메타",104),("시네마\n스코어",104),("전 세계 흥행 (영화 순위)",300),("제작비",126),("흥행\n배수",104),("오스카\n후보/수상",120)]
X=[50]
for _,w in cols: X.append(X[-1]+w)
W=X[-1]+50
RH=64; SH=54
top=262
nsec=len(ERA_C)
H=top+92+len(R)*RH+nsec*SH+380
im,d=new(W,H)
header(d,"스타워즈 정주행 지도 · 영화 13편+시리즈 10시즌","시간순 24칸에 평점·흥행·제작비·오스카까지")
d.text((62,162),"위에서 아래로 보면 정주행 순서 · 스타파이터 티저 공개(11/30) 기념 · 칸 색이 진할수록 높음",font=F(24,False),fill=SUB)
# legend
lx=62; ly=204
for lab,(bg,fg) in [("90+",heat(95,0)),("80대",heat(85,0)),("70대",heat(75,0)),("60대",heat(65,0)),("50대",heat(55,0)),("50 미만",heat(40,0))]:
    w=d.textlength(lab,font=F(19))+26
    d.rounded_rectangle([lx,ly,lx+w,ly+32],radius=8,fill=bg); d.text((lx+13,ly+3),lab,font=F(19),fill=fg); lx+=w+8
d.text((lx+10,ly+4),"← 로튼 기준 (메타는 10점 낮춰 같은 색)",font=F(19,False),fill=SUB)
# header row
hy=top
d.rectangle([X[0],hy,X[-1],hy+84],fill=HEAD)
for i,(lab,w) in enumerate(cols):
    ls=lab.split("\n"); f=F(21)
    for j,l in enumerate(ls):
        yy=hy+(28 if len(ls)==1 else 14)+j*28
        if i==1: d.text((X[i]+14,yy),l,font=F(22),fill=INK)
        else: ct(d,(X[i]+X[i+1])/2,yy,l,f,INK)
y=hy+84
n=0; era=None
maxww=max(r[8] for r in films)
for r in R:
    if r[0]!=era:
        era=r[0]; c=ERA_C[era]
        sec=[q for q in R if q[0]==era]
        sf=[q for q in sec if q[3]=="M"]
        rts=[q[5] for q in sec if q[5] is not None]
        d.rectangle([X[0],y,X[-1],y+SH],fill=c)
        d.text((X[0]+16,y+10),era,font=F(26),fill="#ffffff")
        ew=d.textlength(era,font=F(26))
        d.text((X[0]+30+ew,y+15),ERA_S[era],font=F(20,False),fill="#f1f5f9")
        parts=[f"{len(sec)}칸"]
        if sf and any(q[8] for q in sf): parts.append(f"영화 흥행 합계 {sum(q[8] for q in sf if q[8])/100:.1f}억$")
        if rts: parts.append(f"평균 로튼 {sum(rts)/len(rts):.0f}%")
        s=" · ".join(parts); f=F(21)
        d.text((X[-1]-16-d.textlength(s,font=f),y+13),s,font=f,fill="#ffffff")
        y+=SH
    n+=1
    d.rectangle([X[0],y,X[-1],y+RH],fill=ROW1 if n%2 else ROW2)
    d.line([X[0],y+RH,X[-1],y+RH],fill=LINE,width=1)
    c=ERA_C[r[0]]
    # order circle
    cx=(X[0]+X[1])/2; d.ellipse([cx-19,y+RH/2-19,cx+19,y+RH/2+19],fill=c); ct(d,cx,y+RH/2-15,str(n),F(21),"#ffffff")
    d.text((X[1]+14,y+5),r[1],font=F(25),fill=INK)
    d.text((X[1]+14,y+37),r[2],font=F(16,False),fill=MUTE)
    kind={"M":("영화","#1f2937","#ffffff"),"S":("시리즈","#e0e7ff","#3730a3"),"U":("개봉 예정","#fde68a","#92400e")}[r[3]]
    kf=F(18); kw=d.textlength(kind[0],font=kf)+20; kx=(X[2]+X[3])/2-kw/2
    d.rounded_rectangle([kx,y+RH/2-16,kx+kw,y+RH/2+16],radius=16,fill=kind[1]); d.text((kx+10,y+RH/2-14),kind[0],font=kf,fill=kind[2])
    ct(d,(X[3]+X[4])/2,y+18,str(r[4]),F(22,False),INK)
    if r[3]=="U":
        msg="2027년 5월 28일 개봉 예정 · 9편 약 5년 뒤 이야기 · 라이언 고슬링 주연 · 감독 숀 레비"
        d.rounded_rectangle([X[4]+6,y+8,X[-1]-6,y+RH-8],radius=10,fill="#fff7d6",outline="#f2c94c",width=2)
        ct(d,(X[4]+X[-1])/2,y+16,msg,F(22),"#92400e")
        y+=RH; continue
    for k,(v,lo) in enumerate([(r[5],0),(r[6],-10)]):
        x0,x1=X[4+k],X[5+k]
        bg,fg=heat(v,lo)
        d.rounded_rectangle([x0+8,y+8,x1-8,y+RH-8],radius=8,fill=bg)
        ct(d,(x0+x1)/2,y+15,f"{v}%" if k==0 else str(v),F(24),fg)
    if r[3]=="S":
        d.text((X[6]+16,y+19),"디즈니+ 시리즈 (극장 흥행·오스카 해당 없음)",font=F(19,False),fill=MUTE)
        y+=RH; continue
    if r[7]: ct(d,(X[6]+X[7])/2,y+16,r[7],F(24),GREEN if r[7].startswith("A") else ORANGE)
    else: ct(d,(X[6]+X[7])/2,y+18,"·",F(22,False),MUTE)
    # box office bar
    x0=X[7]+12; bw=X[8]-X[7]-24
    L=int((bw-175)*r[8]/maxww)
    d.rounded_rectangle([x0,y+14,x0+max(L,6),y+RH-14],radius=6,fill="#f59e0b" if rank[r[1]]<=3 else "#94a3b8")
    d.text((x0+max(L,6)+8,y+16),f"{r[8]/100:.1f}억$",font=F(21),fill=INK)
    rk=f"{rank[r[1]]}위"; ct(d,X[8]-30,y+18,rk,F(18),GOLD if rank[r[1]]<=3 else MUTE)
    ct(d,(X[8]+X[9])/2,y+18,usd(r[9]),F(21,False),INK)
    m=r[8]/r[9]; bg,fg=mult_c(m)
    d.rounded_rectangle([X[9]+8,y+8,X[10]-8,y+RH-8],radius=8,fill=bg)
    ct(d,(X[9]+X[10])/2,y+15,f"{m:.1f}배",F(22),fg)
    if r[10] is None: ct(d,(X[10]+X[11])/2,y+19,"내년 3월 발표",F(17,False),MUTE)
    else:
        t=f"{r[10]} / {r[11]}"; ct(d,(X[10]+X[11])/2,y+16,t,F(23),GOLD if r[11] else (INK if r[10] else MUTE))
    y+=RH
d.rectangle([X[0],top,X[-1],y],outline=LINE,width=2)
y+=26
y=notes(d,[
"· 순서: Empire 공식 시간순 정리 기준(신공화국 시리즈는 시기가 겹침) · 스타파이터 개봉일·설정: StarWars.com",
"· 로튼(평론가 신선도)·메타크리틱·시네마스코어: 위키피디아 'List of Star Wars films / television series' 표기 기준",
"· 흥행: 재개봉 포함 전 세계 총액(위키피디아, 북미는 Box Office Mojo·The Numbers와 대조) · 흥행 순위는 영화 13편 중",
"· 제작비: 위키피디아 표기(자료마다 차이 있음) · 흥행 배수 = 전 세계 흥행 ÷ 제작비 (마케팅비 제외)",
"· 오스카: 경쟁 부문 후보/수상(특별공로상 제외), 13편 합계 후보 37 · 수상 7 · 만달로리안과 그로구는 2027년 3월 시상식 대상",
],y,x=52,size=19,gap=33)
H=y+70
im=im.crop((0,0,W,H)); d=ImageDraw.Draw(im)
watermark(d,W,H)
import os,glob,re
if len(sys.argv)>2: out=sys.argv[2]
elif len(sys.argv)>1 and sys.argv[1]=="final":
    nums=[int(m.group(1)) for p in glob.glob(str(ROOT / "infographic-*.png")) for m in [re.search(r"infographic-(\d+)\.png$",p)] if m]
    out=f"{ROOT}/infographic-{max(nums)+1}.png"
    assert not os.path.exists(out)
else: out=str(ROOT / "src/v37a.png")
im.save(out); print(out, im.size, y)
