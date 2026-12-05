from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1500
im,d=new(W,H)
header(d,"보검 매직컬 시즌1 → 시즌2 한 장 정리","11/30 기준 · 시청률 닐슨코리아 전국 가구 · tvN 발표·언론 보도 대조")
y=172; bw=360; g=21; bh=190
boxes=[("시즌1 최고 시청률","3.8%",["5회 (2/27 방송)","전국 가구 기준"],RED),
("2049 시청률","7주 연속 1위",["전채널 동시간대","지상파 포함"],BLUE),
("동영상 조회수","2억 6천만",["시즌1 누적","4/2 기준"],GREEN),
("IMDb 평점","9.5",["약 200개 국가·지역","에서 공개"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40)
y+=bh+34
d.text((48,y),"시즌1 회차별 전국 시청률",font=F(32),fill=INK)
d.text((470,y+8),"2026.1.30 ~ 4.3 · 금요일 저녁 · 10부작",font=F(21,False),fill=SUB)
y+=60
r=[2.815,3.054,2.615,3.385,3.755,3.611,3.598,2.572,3.080,2.479]
guest=["","","","박해준·최대훈","","비","비·윤남노","김소현","",""]
ch=300; base=y+ch; x0=110; cw=(1552-x0)/10
for v in [1,2,3,4]:
    yy=base-int(ch*v/4.2)
    d.line([x0,yy,1552,yy],fill="#eef1f6",width=2)
    d.text((56,yy-14),f"{v}%",font=F(19,False),fill=MUTE)
d.line([x0,base,1552,base],fill=LINE,width=2)
mx=max(r); mn=min(r)
for i,v in enumerate(r):
    cx=x0+cw*i+cw/2; bh2=int(ch*v/4.2)
    col=RED if v==mx else (MUTE if v==mn else BLUE)
    d.rounded_rectangle([cx-48,base-bh2,cx+48,base],radius=8,fill=col)
    ct(d,cx,base-bh2-36,f"{v:.1f}",F(26),col)
    ct(d,cx,base+10,f"{i+1}회",F(22),INK)
    if guest[i]: ct(d,cx,base+42,guest[i],F(18,False),SUB)
ct(d,x0+cw*4+cw/2,base-int(ch*mx/4.2)+16,"자체 최고",F(19),"#ffffff")
ct(d,x0+cw*9+cw/2,base-int(ch*mn/4.2)+16,"최저 종영",F(19),"#ffffff")
y=base+86
d.text((48,y),"시즌1 vs 시즌2 뭐가 달라졌나",font=F(32),fill=INK)
y+=56
xs=[48,300,920,1552]
hh=52
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(["항목","시즌1","시즌2 (11/29 첫 방송)"]): ct(d,(xs[i]+xs[i+1])/2,y+11,c,F(24),INK)
y+=hh; rh=58
rows=[("방송","tvN 금요일 저녁 8시 35분","tvN 일요일 저녁 7시 45분"),
("촬영지","전북 무주 시골 마을 (겨울)","경남 통영 바다 마을 (여름)"),
("출연","박보검 · 이상이 · 곽동연","박보검 · 이상이 2인 체제"),
("박보검","이용사 자격증 · 파마는 못 선보임","미용사 자격증 추가 취득 → 파마 가능"),
("이상이","네일 자격증 따고 네일 담당","영업 신고 마친 '네일 이 원장'"),
("화제","무주 마을 관광객 몰림","1회에 곽동연이 입대 전 손님으로 등장")]
for i,(a,b,c) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    d.text((70,y+14),a,font=F(24),fill=INK)
    d.text((xs[1]+20,y+15),b,font=F(23,False),fill=INK)
    d.text((xs[2]+20,y+15),c,font=F(23),fill=ORANGE if i in (2,3) else BLUE)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
y+=22
n=["* 고경표는 고정 멤버였으나 11/14 음주운전 사고로 활동을 중단해 방송에서 편집됨(제작진 입장·머니투데이 11/29)",
"* 시즌1 시청률: 나무위키 방영 목록(닐슨) + 이데일리(5회 3.8%)·bnt뉴스(9회 3.1%)·텐아시아(10회 2.5%) 대조 · 2049·조회수·IMDb는 tvN 발표(텐아시아 4/6)",
"* 시즌2 1회 시청률은 이 이미지 만든 시점(11/30 아침)에 아직 발표 전"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-19.png")
im.save(out); print(out,y,H)
