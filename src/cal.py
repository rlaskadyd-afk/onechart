from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xc import *
W,H=1600,1760
im,d=new(W,H)
header(d,"12월 신작 달력","2026년 12월 · 넷플릭스 + 게임 · 한국 기준(일부 하루 차이 가능)")
# columns
xd=48; wd=190; xl=xd+wd; wl=640; xr=xl+wl; wr=1552-xr
top=185; hh=60
d.rectangle([48,top,1552,top+hh],fill="#1f2a44")
ct(d,xd+wd/2,top+14,"날짜",F(26),"#cfd8ea")
ct(d,xl+wl/2,top+14,"넷플릭스",F(26),"#ff8b8b")
ct(d,xr+wr/2,top+14,"게임",F(26),"#7fd1ff")
rows=[
("12/1","화",[("트리니티 (시리즈)",1)],[]),
("12/2","수",[],[("아우터 월드 2 확장: 사이드 이펙트 개런티드",1),("PS5 · Xbox · PC",0)]),
("12/3","목",[("나의 미친 페미니스트 여자친구",1),("일본 영화",0)],[("드래곤 퀘스트 몬스터즈",1),("레이맨 레전드 리톨드 · 왈츠앤잼",1)]),
("12/4","금",[],[("몬스터 헌터 와일즈 스위치 2판",1)]),
("12/5","토",[("기프트 (김우빈, 12부작)",1),("방송과 같은 날 공개, 토·일 방영",0)],[]),
("12/10","목",[],[("레이튼 교수와 증기의 신세계",1),("진격의 거인 3",1)]),
("12/11","금",[("천천히 강렬하게 파트 1 (1~8화)",1),("배드 데이 (영화)",1)],[("패스 오브 엑자일 2 정식 (무료)",1),("실크송 확장 Sea of Sorrow (PC 무료)",1)]),
("12/18","금",[("천천히 강렬하게 파트 2 (9~15화)",1),("레이 건 (애니 영화)",1)],[]),
("12/23","수",[("클리프 부스의 더 뻔뻔한 모험",1),("브래드 피트 주연 영화",0)],[]),
("12/24","목",[("에밀리, 파리에 가다 시즌 6",1),("최종 시즌, 10편 일괄 공개",0)],[]),
("12/25","금",[("천천히 강렬하게 파트 3 (16~22화)",1),("크로스 2 (황정민·염정아)",1)],[]),
]
y=top+hh
for i,(dt,wk,A,Bc) in enumerate(rows):
    nl=max(len(A),len(Bc),1)
    rh=64 if nl==1 else 108
    fri= wk=="금"
    bg="#1f2433" if i%2==0 else "#1a2030"
    d.rectangle([48,y,1552,y+rh],fill=bg)
    if fri: d.rectangle([48,y,56,y+rh],fill="#ffd166")
    d.text((xd+22,y+(rh-40)//2-4),dt,font=F(32),fill="#ffd166" if fri else "#ffffff")
    d.text((xd+22+d.textlength(dt,font=F(32))+10,y+(rh-40)//2+4),wk,font=F(22,False),fill="#9aa5b8")
    def block(x,items):
        if not items:
            d.text((x+14,y+(rh-30)//2),"—",font=F(26),fill="#3a4768"); return
        ly=y+(rh-len(items)*40)//2
        for j,(l,bold) in enumerate(items):
            d.text((x+14,ly+j*40),l,font=F(27) if bold else F(22,False),fill="#ffffff" if bold else "#aab6cc")
    block(xl,A); block(xr,Bc)
    y+=rh
y+=10
d.text((48,y),"노란 줄 = 금요일 · — = 그날 해당 없음",font=F(20,False),fill="#8693ab")
y+=50
bw=486; g=22; bh=190
boxes=[
 ("천천히 강렬하게","금요일 3주",["12/11 · 12/18 · 12/25 오후 5시 공개","22화 = 8화 + 7화 + 7화"],"#ff8b8b"),
 ("크리스마스 연휴","12/23~25 3일 연속",["클리프 부스 → 에밀리 6 →","크로스 2 + 천천히 강렬하게 파트 3"],"#ffd166"),
 ("게임 대형 날","12/10",["레이튼 교수 · 진격의 거인 3","12/11엔 PoE2 정식(무료) 이어짐"],"#7fd1ff"),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g)
    box(d,xx,y,xx+bw,y+bh,cc,a,b,c,bigsize=40)
y+=bh+26
n=["* 넷플릭스는 한국 공개일 기준. 공개 직전 바뀔 수 있어 앱 '공개 예정'에서 한 번 더 확인 권장. 크로스 2는 넷플릭스 공식 발표(11/26)",
"* 게임은 SHIFT PLAY 출시 캘린더(11/29 확인)의 공식 발표일. 패스 오브 엑자일 2는 미국 서부 기준 날짜라 한국은 12/12일 수 있음",
"* 드래곤 퀘스트 몬스터즈는 스팀판만 12/4. 아우터 월드 2·몬헌 와일즈·진격의 거인 3은 기종별 출시 기종이 다름",
"출처: YTN·이투데이(천천히 강렬하게) · 넷플릭스 · 넷플릭스 튜덤 · R의 필름공장 · SHIFT PLAY 출시 캘린더"]
notes(d,n,y,size=19,gap=32)
watermark(d,W,H)
im.save(str(ROOT / "infographic-7.png"))
print("7 ok",y,H)
