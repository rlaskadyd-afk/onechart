from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys,os,glob,re; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1560
im,d=new(W,H)
header(d,"12월 올영세일 한 장 정리 (올해 마지막)","11/30 기준 · 올리브영 공식몰 기획전 가격 · 언론 보도 대조")
y=172; bw=360; g=21; bh=190
boxes=[("세일 기간","11.29~12.5",["일요일~토요일 7일","매장·온라인몰·앱 동시"],BLUE),
("최대 할인","70%",["일부 특가 상품","반값 특가·99특가 운영"],RED),
("선착순 쿠폰팩","하루 3번",["세일 기간 매일","선착순이라 빨리 소진"],GREEN),
("현대카드 플러스","3만원 할인",["즉시할인 3만원","+ 캐시백 1만원"],GOLD)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=42)
y+=bh+34
d.text((48,y),"공식몰 기획전 인기템 10개 할인율",font=F(32),fill=INK)
d.text((540,y+8),"정가 → 세일가 · 쿠폰 적용 전 · '~'는 옵션 중 최저가",font=F(21,False),fill=SUB)
y+=56
def pct(a,b): return int((1-b/a)*100+0.5)
rows=[("토리든","다이브인 히알루론산 마스크 10매 어워즈기획",30000,14500,False),
("에스네이처","아쿠아 스쿠알란 수분크림 60ml 더블기획",43000,20900,False),
("메디힐","마데카소사이드 마스크 10+2매 어워즈기획",20000,9900,False),
("이니스프리","레티놀 시카 모공 앰플 30ml 더블기획",48000,25200,False),
("이니스프리","포어 블러 파우더 11g",18000,10800,False),
("웰라쥬","블루 100 앰플 75ml 더블 어워즈기획",50000,30900,False),
("롬앤","더 쥬시 래스팅 틴트 (기획/단품)",13000,8900,True),
("바닐라코","클린잇제로 클렌징밤 100ml 기획",20000,13900,True),
("메디힐","더마 토너패드 100+100매 기획",39900,28330,True),
("바이오던스","콜라겐 리얼 딥 마스크 7+1매 기획",35000,27900,False)]
rows.sort(key=lambda r:-pct(r[2],r[3]))
xs=[48,110,330,900,1050,1200,1552]
cols=["#","브랜드","상품","정가","세일가","할인율"]
hh=54
d.rectangle([48,y,1552,y+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,y+12,c,F(24),INK)
y+=hh; rh=60
for i,(b,n,a,s,t) in enumerate(rows):
    p=pct(a,s)
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+14,str(i+1),F(25),RED if i<3 else MUTE)
    d.text((xs[1]+16,y+14),b,font=F(25),fill=INK)
    d.text((xs[2]+12,y+16),n,font=F(23,False),fill=INK)
    ct(d,(xs[3]+xs[4])/2,y+16,f"{a:,}",F(23,False),MUTE)
    ct(d,(xs[4]+xs[5])/2,y+14,f"{s:,}"+("~" if t else ""),F(25),BLUE)
    col=RED if p>=50 else (ORANGE if p>=35 else GOLD)
    bx=xs[5]+20; bl=230
    d.rounded_rectangle([bx,y+19,bx+bl,y+41],radius=10,fill="#eef1f6")
    d.rounded_rectangle([bx,y+19,bx+int(bl*p/60),y+41],radius=10,fill=col)
    d.text((bx+bl+16,y+12),f"{p}%",font=F(27),fill=col)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
y+=30
d.text((48,y),"2026 올영세일 4번 일정 (전부 일요일 시작 · 7일)",font=F(28),fill=INK)
y+=50
tl=[("3월","3.1~3.7"),("6월","5.31~6.6"),("9월","8.30~9.5"),("12월","11.29~12.5")]
tw=360
for i,(m,dd) in enumerate(tl):
    xx=48+i*(tw+21); last=i==3
    d.rounded_rectangle([xx,y,xx+tw,y+86],radius=14,fill="#fff4e0" if last else ROW1,outline=ORANGE if last else LINE,width=3 if last else 2)
    d.text((xx+22,y+22),m,font=F(32),fill=ORANGE if last else INK)
    d.text((xx+(100 if last else 120),y+(34 if last else 26)),dd,font=F(28,False),fill=INK)
    if last: d.text((xx+tw-86,y+8),"진행 중",font=F(19),fill=RED)
y+=86+30
d.text((48,y),"결제 제휴",font=F(24),fill=INK); d.text((175,y+2),"네이버페이 · KB국민카드 · 롯데카드 · 카카오페이 · 현대카드 플러스",font=F(23,False),fill=INK)
y+=42
d.text((48,y),"어워즈 팝업",font=F(24),fill=INK); d.text((200,y+2),"2026 어워즈 38개 부문 158개 상품 · 전국 25개 거점 매장 · 올리브영N 성수 12/1~27, 12/6~28",font=F(23,False),fill=INK)
y+=56
n=["* 상품 가격은 올리브영 공식몰 '올해 마지막 올영세일' 기획전(11/30 새벽 표시가) 기준 · 할인율은 정가 대비 세일가로 계산(반올림), 쿠폰·카드 할인 별도",
"* 기간·혜택은 공식 기획전, 국제뉴스·제주교통복지신문(11/28), 아시아타임즈(11/29) 보도 대조 · 가격과 재고는 세일 중 바뀔 수 있음"]
y=notes(d,n,y,size=19)
watermark(d,W,H)
nums=[int(re.findall(r"(\d+)",os.path.basename(p))[0]) for p in glob.glob(str(ROOT / "infographic-*.png"))]
out=str(ROOT / "infographic-18.png")
im.save(out); print(out,y,H)
