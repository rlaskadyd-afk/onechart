from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
from collections import Counter
C=[ # (kr label, group, nominees)
("올해의\n게임","major",["007","CTRL","GTA6","ZELDA","PBZ","RE"]),
("게임\n디렉션","craft",["CTRL","GTA6","PRAG","PBZ","RE"]),
("내러티브","craft",["007","BLOOD","CTRL","GTA6","RE"]),
("아트\n디렉션","craft",["CTRL","GTA6","MOUSE","PBZ","ZELDA"]),
("음악","craft",["AC8","GTA6","ZELDA","MIX","PBZ"]),
("오디오","craft",["AC8","CTRL","GTA6","RE","SWGR"]),
("연기","craft",["RE","WOLV","GTA6","007","SAROS"]),
("임팩트","indie",["BIG","CAIRN","FA","LIS","LILY","MIX"]),
("인디","indie",["BIG","CAIRN","DEN","MEW","MINA"]),
("데뷔\n인디","indie",["DRESS","ESO","ORB","REPL","SILVER"]),
("액션","genre",["AC8","GEARS","ONI","PBZ","SAROS"]),
("액션\n어드벤처","genre",["007","CTRL","GTA6","ZELDA","PRAG","RE"]),
("RPG","genre",["BLOOD","FFR","FE","MHS3","TRAILS"]),
("패밀리","genre",["BIG","LEGO","NSSR","POKO","YOSHI"]),
("심/전략","genre",["MEW","PZ2","POKO","STS2","SWZ"]),
("스포츠\n레이싱","genre",["FC27","FH6","NSSR","SCR","SWGR"]),
("멀티\n플레이","genre",["BIG","COD","GEARS","MARA","MECHA","ORB"]),
("접근성","genre",["ACBF","FH6","GEARS","WOLV","RHG"]),
("진행형\n게임","live",["ARC","FF14","FN","NMS","W3"]),
("커뮤니티\n지원","live",["CD","HD2","NMS","WF","W3"]),
]
N={"GTA6":("GTA 6","Rockstar"),"CTRL":("컨트롤 레조넌트","Remedy"),"RE":("바이오하자드 레퀴엠","Capcom"),"PBZ":("팬텀 블레이드 제로","S-Game"),"007":("007 퍼스트 라이트","IO Interactive"),"BIG":("Big Walk","Panic"),"ZELDA":("젤다의 전설 시간의 오카리나","Nintendo"),"AC8":("에이스 컴뱃 8","Bandai Namco"),"GEARS":("기어스 오브 워: E-Day","Xbox"),"PRAG":("프라그마타","Capcom"),"SAROS":("사로스","PlayStation"),"MIX":("Mixtape","Annapurna"),"BLOOD":("Blood of Dawnwalker","Rebel Wolves"),"MEW":("Mewgenics","Edmund McMillen"),"POKO":("포켓몬 포코피아","Nintendo"),"NSSR":("스위치 스포츠 리조트","Nintendo"),"SWGR":("Star Wars: Galactic Racer","Secret Mode"),"ORB":("Orbitals","Kepler"),"CAIRN":("Cairn","The Game Bakers"),"WOLV":("마블 울버린","PlayStation"),"FH6":("포르자 호라이즌 6","Xbox"),"NMS":("노 맨즈 스카이","Hello Games"),"W3":("위쳐 3","CD Projekt Red")}
cnt=Counter(g for _,_,ns in C for g in ns)
games=[g for g in N if cnt[g]>=2]
games.sort(key=lambda g:-cnt[g])
assert cnt["GTA6"]==8 and cnt["CTRL"]==6 and cnt["RE"]==6 and cnt["PBZ"]==5 and cnt["007"]==4 and cnt["BIG"]==4 and cnt["ZELDA"]==4 and cnt["AC8"]==3 and cnt["GEARS"]==3, cnt
print({g:cnt[g] for g in games})
GC={"major":"#b45309","craft":"#7c3aed","indie":"#0f766e","genre":"#1d4ed8","live":"#be185d"}
GN={"major":"대상","craft":"제작·연출","indie":"인디·임팩트","genre":"장르","live":"라이브 서비스"}
W=1960
lw=420; cw=68; tw=90
x0=40; xc=x0+lw+tw
RH=50
top=270
H=top+130+RH*len(games)+620
im,d=new(W,H)
header(d,"더 게임 어워드 2026 · 후보 지도","부문별 후보 전체를 한 표로 · 2개 이상 오른 23개 게임 × 20개 부문")
d.text((48,165),"칸이 채워진 곳 = 그 부문 후보 · 시상식 12월 10일(현지) LA · 심사위원 90% + 팬 투표 10%",font=F(24,False),fill=SUB)
# group bands
gy=top-50
i=0
while i<len(C):
    g=C[i][1]; j=i
    while j<len(C) and C[j][1]==g: j+=1
    d.rounded_rectangle([xc+i*cw+3,gy,xc+j*cw-3,gy+36],radius=8,fill=GC[g])
    ct(d,xc+(i+j)*cw/2,gy+4,GN[g] if (j-i)>1 else GN[g][:2],F(19),"#ffffff")
    i=j
hy=top-6
d.rectangle([x0,hy,xc+len(C)*cw,hy+80],fill=HEAD)
d.text((x0+16,hy+24),"게임 (퍼블리셔)",font=F(24),fill=INK)
ct(d,x0+lw+tw/2,hy+24,"후보 수",F(22),INK)
for k,(lab,g,_) in enumerate(C):
    ls=lab.split("\n")
    for j,l in enumerate(ls): ct(d,xc+k*cw+cw/2,hy+(26 if len(ls)==1 else 12)+j*28,l,F(19),INK)
y=hy+80
for r,g in enumerate(games):
    d.rectangle([x0,y,xc+len(C)*cw,y+RH],fill=ROW1 if r%2==0 else ROW2)
    nm,pub=N[g]
    d.text((x0+16,y+10),nm,font=F(24),fill=INK)
    d.text((x0+22+d.textlength(nm,font=F(24)),y+15),pub,font=F(17,False),fill=MUTE)
    c=cnt[g]
    bc="#b45309" if c>=6 else ("#d97706" if c>=4 else ("#f59e0b" if c==3 else "#cbd5e1"))
    d.rounded_rectangle([x0+lw+18,y+9,x0+lw+tw-18,y+RH-9],radius=8,fill=bc)
    ct(d,x0+lw+tw/2,y+10,str(c),F(24),"#ffffff" if c>=3 else INK)
    for k,(lab,gg,ns) in enumerate(C):
        cx=xc+k*cw
        if g in ns:
            d.rounded_rectangle([cx+10,y+10,cx+cw-10,y+RH-10],radius=7,fill=GC[gg])
            if gg=="major": ct(d,cx+cw/2,y+11,"★",F(22),"#ffffff")
    y+=RH
for k in range(len(C)+1): d.line([xc+k*cw,hy,xc+k*cw,y],fill="#e5e7eb",width=1)
d.line([x0,y,xc+len(C)*cw,y],fill=LINE,width=2)
y+=50
# bottom: publishers + korea
d.text((48,y),"퍼블리셔별 후보 수",font=F(32),fill=INK)
d.text((1040,y),"한국 이름이 보이는 부문",font=F(32),fill=INK)
y+=58
pubs=[("Nintendo",12),("Capcom",11),("Annapurna",9),("PlayStation",9),("Rockstar",8),("Xbox",8),("Bandai Namco",7),("Remedy",6)]
for i,(p,v) in enumerate(pubs):
    yy=y+i*50
    d.rectangle([48,yy,960,yy+50],fill=ROW1 if i%2==0 else ROW2)
    d.text((64,yy+10),p,font=F(23),fill=INK)
    d.rounded_rectangle([300,yy+13,300+520*v/12,yy+37],radius=7,fill="#1d4ed8" if i<2 else "#93c5fd")
    d.text((300+520*v/12+12,yy+8),f"{v}",font=F(25),fill=INK)
kr=[("커뮤니티 지원","붉은사막 (펄어비스)"),("e스포츠 선수","Chovy 정지훈 (Gen.G)"),("e스포츠 팀","Gen.G (리그 오브 레전드)")]
for i,(a,b) in enumerate(kr):
    yy=y+i*104
    d.rounded_rectangle([1040,yy,W-48,yy+90],radius=14,fill="#f8fafc",outline=LINE,width=2)
    d.text((1068,yy+12),a,font=F(21,False),fill=MUTE)
    d.text((1068,yy+42),b,font=F(28),fill=INK)
yy=y+3*104
d.text((1040,yy+6),"Players' Voice(팬 투표) 후보는 11/30(현지)부터 공개",font=F(21,False),fill=SUB)
y+=8*50+40
y=notes(d,["후보 수는 표의 20개 부문 기준 (상위 게임은 GameSpot 집계와 일치) · 이름 옆 작은 글씨 = 퍼블리셔/스튜디오",
 "표에 없는 부문: 모바일, VR/AR, 격투, 기대작, 유저 창작, 각색, e스포츠·크리에이터 (2개 이상 후보 게임 없음)",
 "출처: 위키백과 'The Game Awards 2026' 후보 목록, GameSpot 최다 후보 집계, thegameawards.com"],y,size=19,gap=30)
print("END",y,H)
watermark(d,W,H)
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
p=f"{ROOT}/infographic-{n}.png"; im.save(p); print(p)
