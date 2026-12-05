from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W,H=1600,1600
im,d=new(W,H)
header(d,"바이브 끝나면 어디로? 음악앱 요금 한 장","2026년 11월 기준 · 정기결제 월 요금(부가세 포함)")
rows=[("멜론","7,590원",8690,"오프라인 저장은 스트리밍 플러스 11,990원"),
("플로","7,590원",8690,"오프라인 저장은 무제한+오프라인 11,990원"),
("스포티파이","—",8690,"베이직은 음악 다운로드 X · 개인 11,990원"),
("애플뮤직","—",8900,"오프라인 저장·무손실 기본 포함 · 가족 13,500원"),
("지니","8,140원",9240,"모바일만 쓰면 1,100원 아낌"),
("유튜브 뮤직","—",11990,"오프라인 포함 · 유튜브 프리미엄 14,900원에도 포함")]
xs=[48,260,450,650,850,1130,1552]
cols=["서비스","모바일 전용","기기 제한 없음","1년 내면","월 요금 막대","포인트"]
top=180; hh=58
d.rectangle([48,top,1552,top+hh],fill=HEAD)
for i,c in enumerate(cols): ct(d,(xs[i]+xs[i+1])/2,top+14,c,F(24),INK)
rh=78; y=top+hh
for i,(n,mob,p,pt) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill=ROW1 if i%2==0 else ROW2)
    ct(d,(xs[0]+xs[1])/2,y+20,n,F(30),INK)
    ct(d,(xs[1]+xs[2])/2,y+21,mob,F(28),SUB if mob=="—" else INK)
    col=GREEN if p==8690 else (RED if p==11990 else BLUE)
    ct(d,(xs[2]+xs[3])/2,y+20,f"{p:,}원",F(30),col)
    ct(d,(xs[3]+xs[4])/2,y+21,f"{p*12:,}원",F(28),INK)
    bw=int(250*p/11990)
    d.rectangle([xs[4]+15,y+24,xs[4]+15+bw,y+rh-24],fill=col)
    f=F(19,False)
    words=pt.split(" · ")
    if len(words)==2:
        d.text((xs[5]+14,y+12),words[0],font=f,fill=SUB); d.text((xs[5]+14,y+42),words[1],font=f,fill=SUB)
    else: d.text((xs[5]+14,y+26),pt,font=f,fill=SUB)
    y+=rh
d.line([48,y,1552,y],fill=LINE,width=2)
d.text((48,y+10),"— = 그 서비스엔 모바일 전용 요금제 없음 · 1년 = 월 정기결제 × 12 단순 계산 · 첫 달 무료 같은 신규 혜택 제외",font=F(20,False),fill=SUB)
y+=62
d.text((48,y),"오프라인 저장(데이터 없이 듣기)까지 되는 최저 요금",font=F(34),fill=INK)
y+=58
off=[("애플뮤직",8900,GREEN),("멜론 스트리밍 플러스",11990,RED),("플로 무제한+오프라인",11990,RED),("스포티파이 개인",11990,RED),("유튜브 뮤직 프리미엄",11990,RED)]
for i,(n,p,c) in enumerate(off):
    d.rectangle([48,y,1552,y+62],fill=ROW1 if i%2==0 else ROW2)
    d.text((72,y+14),n,font=F(27),fill=INK)
    bw=int(820*p/11990)
    d.rectangle([420,y+16,420+bw,y+46],fill=c)
    d.text((420+bw+18,y+13),f"{p:,}원",font=F(28),fill=c)
    y+=62
d.line([48,y,1552,y],fill=LINE,width=2)
y+=34
bw=486; g=22; bh=200
boxes=[("네이버 바이브 종료","12월 31일",["11/27부터 신규가입·정기결제 중단","재생목록 백업도 12/31까지"],RED),
("제일 싼 전 기기 무제한","8,690원",["멜론 · 플로 · 스포티파이 베이직","유튜브 뮤직보다 월 3,300원 쌈"],GREEN),
("1년으로 치면","39,600원 차이",["8,690원 ×12 = 104,280원","11,990원 ×12 = 143,880원"],BLUE)]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g); box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40)
y+=bh+28
n=["* 멜론·플로·지니·애플뮤직·스포티파이 요금은 각 공식 이용권/요금 페이지(2026년 11월) 기준, 비교 블로그(11월 확인분)와 교차 확인",
"* 유튜브 뮤직 11,990원·유튜브 프리미엄 14,900원은 유튜브 공식 블로그(웹/Android 결제 기준). 아이폰 앱 결제는 다를 수 있음",
"* 바이브 종료 일정은 네이버 VIBE 고객센터 공지와 뉴스1·뉴시스 보도 기준. 통신사 할인·묶음 상품은 넣지 않음"]
y=notes(d,n,y)
watermark(d,W,H)
im.save(str(ROOT / "infographic-12.png")); print("ok",y,H)
