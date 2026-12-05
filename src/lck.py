from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1400
im,d=new(W,H)
header(d,"2027 LCK 10개 팀 로스터 한 장 정리","11/29 기준 · 구단 공식 발표 · 초록 = 이번 스토브리그 영입")
N=set("Siwoo Sharvel Cloud Kiin Canyon Career Zeus Doran Kanavi Delight Raptor Taeyoon Kellin Pyosik Deft Andil Cuzz Ucal Bluffing Thanatos Vincenzo Noah".split())
rows=[("젠지",["Siwoo","Sharvel","Chovy","Ruler","Cloud"],"기인·캐니언·Duro 이탈"),
("한화생명",["Kiin","Canyon","Zeka","Gumayusi","Career"],"제우스·카나비·딜라이트 이탈"),
("T1",["Zeus","Oner","Faker","Peyz","Keria"],"제우스 복귀 · 감독 Roach"),
("디플러스 기아",["Doran","Kanavi","ShowMaker","Smash","Delight"],"쇼메이커·Smash 재계약"),
("kt 롤스터",["PerfecT","Raptor","Bdd","Taeyoon","Kellin"],"BFX 출신 3명 합류"),
("농심",["Kingen","Pyosik","Calix","Deft","Andil"],"데프트 전역 후 복귀"),
("DN 수퍼스",["DuDu","Cuzz","Ucal","deokdam","Bluffing"],"표식·샤벨 이탈"),
("한진 브리온",["Casting","GIDEON","Roamer","Teddy","Namgung"],"주전 5명 유지 · 후보 SeTab"),
("BNK 피어엑스",["Thanatos","Vincenzo","VicLa","Noah","미정"],"Kellin 이탈로 서폿 공석")]
xs=[48,290,480,670,860,1050,1240,1552]
xs=[48,280,455,630,805,980,1155,1552]
cols=["팀","탑","정글","미드","원딜","서폿","이번 겨울 핵심"]
top=180; hh=58
d.rectangle([48,top,1552,top+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,top+14,c,F(25),INK)
rh=70; y=top+hh
for i,(t,ps,note) in enumerate(rows):
    hl = t=="한화생명"
    d.rectangle([48,y,1552,y+rh],fill="#fff4e0" if hl else (ROW1 if i%2==0 else ROW2))
    if hl: d.rectangle([48,y,56,y+rh],fill=ORANGE)
    d.text((70,y+19),t,font=F(28),fill=INK)
    for j,p in enumerate(ps):
        if p=="미정": col=MUTE; f=F(25,False)
        else:
            col=GREEN if p in N else INK; f=F(26)
            if p=="Gumayusi": col=ORANGE
        ct(d,(xs[j+1]+xs[j+2])/2,y+21,p,f,col)
    d.text((xs[6]+18,y+22),note,font=F(23,False),fill=SUB)
    y+=rh
d.rectangle([48,y,1552,y+rh],fill=ROW1)
d.text((70,y+19),"키움 DRX",font=F(28),fill=INK)
d.text((xs[1]+20,y+22),"11/16 주전 전원과 결별 → 11/29 기준 1군 선수 공식 발표 없음",font=F(25,False),fill=RED)
y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"주황 = 오늘 로스터 리뷰 방송으로 트렌드 오른 구마유시(한화생명) · 아이디는 공식 발표 표기",font=F(20,False),fill=SUB)
y+=62
bw=360; g=21; bh=190
boxes=[("로스터 확정","8 / 10팀",["BFX 서폿 공석","DRX 1군 발표 전"],BLUE),
("새로 바뀐 주전","22자리",["초록 이름 합계","영입·전역 복귀 포함"],GREEN),
("제우스 T1 복귀","2029년까지",["한화생명 2년 뒤 복귀","3년 계약"],RED),
("그대로 간 팀","한진 브리온",["2026 주전 5명 유지","후보 미드 SeTab 영입"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40)
y+=bh+28
n=["* 로스터는 LoL 스토브(구단 공식 발표만 반영, 11/29 21:12 갱신)와 티모의 버섯농장(Leaguepedia 기준, 11/29 갱신), esport.vision 11/28 정리를 대조",
"* 한화생명 커리어 영입은 11/28 구단 발표(OSEN·데일리e스포츠), 제우스 계약 기간은 T1 11/25 발표(인벤) 기준",
"* 스토브리그 진행 중이라 BFX·DRX 등은 바뀔 수 있음"]
y=notes(d,n,y)
watermark(d,W,H)
import glob,re
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-17.png")

im.save(out); print(out,y,H)
