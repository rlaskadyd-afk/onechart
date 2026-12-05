from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xc import *
W,H=1600,1670
im,d=new(W,H)
header(d,"전기차 충전 1kWh 얼마?","2026년 11월 · 원/kWh · 오른쪽은 60kWh 채울 때 계산값")
rows=[("공공 완속 (30kW 미만)",295.0,"pub"),
("공공 중속 (30~49kW)",307.2,"pub"),
("공공 급속 (50~99kW)",325.6,"pub"),
("테슬라 슈퍼차저 (회원)",339.0,"tes"),
("공공 급속 (100~199kW)",348.4,"pub"),
("민간 급속 회원가 평균",358.1,"avg"),
("공공 초급속 (200kW 이상)",393.1,"pub"),
("민간 급속 로밍가 평균",418.5,"avg"),
("E-pit 일반 회원",460.0,"ep"),
("민간 급속 비회원가 평균",466.5,"avg"),
("E-pit 비회원",530.0,"ep")]
col={"pub":"#2ecc71","tes":"#ff6b6b","avg":"#ffd166","ep":"#5b9bff"}
leg=[("pub","기후에너지환경부 공공"),("tes","테슬라"),("avg","소비자원 민간 20곳 평균"),("ep","E-pit(현대차그룹)")]
lx=60
for k,t in leg:
    d.rectangle([lx,172,lx+22,194],fill=col[k]); d.text((lx+32,168),t,font=F(22),fill="#cfd8ea")
    lx+=32+d.textlength(t,font=F(22))+34
top=215; rh=78; x0=500; maxw=640; mx=530.0
d.text((x0+maxw+30,top-30),"",font=F(10))
ct(d,1420,top-34,"60kWh 채우면",F(22),"#9aa5b8")
for i,(n,p,k) in enumerate(rows):
    y=top+i*rh
    d.rectangle([48,y,1552,y+rh-6],fill="#161d2e" if i%2==0 else "#1a2236")
    d.text((64,y+20),n,font=F(27),fill="#ffffff")
    w=int(maxw*p/mx)
    d.rectangle([x0,y+14,x0+w,y+rh-20],fill=col[k])
    lab=f"{p:g}원" if p!=int(p) else f"{int(p)}원"
    d.text((x0+w+12,y+20),lab,font=F(28),fill="#ffffff")
    ct(d,1420,y+20,f"{round(p*60):,}원",F(30),"#e8edf7")
y=top+len(rows)*rh+10
d.text((48,y),"막대는 kWh당 요금(0원 기준) · 민간 평균은 한국소비자원 조사(2025.12 발표), 나머지는 2026년 11월 확인값",font=F(20,False),fill="#8693ab")
y+=50
d.text((48,y),"알아두면 좋은 숫자",font=F(34),fill="#ffffff")
by=y+56; bw=486; g=22; bh=190
boxes=[
 ("제일 싼 곳 vs 제일 비싼 곳","1.8배",["295원 vs 530원 (kWh당)","60kWh면 17,700원 vs 31,800원"],"#ffd166"),
 ("민간 회원 vs 비회원 평균","+108.4원",["급속 358.1원 → 466.5원","50kWh 채우면 약 5,420원 차이"],"#2ecc71"),
 ("테슬라 슈퍼차저 혼잡 수수료","분당 최대 500원",["충전기 70% 이상 사용 중이거나","배터리 80% 이상일 때 붙을 수 있음"],"#ff6b6b"),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g)
    box(d,xx,by,xx+bw,by+bh,cc,a,b,c,bigsize=44)
y=by+bh+28
n=["* 공공 요금은 기후에너지환경부 충전요금표(2026.8.1 적용, 11/19 확인), 60kWh 계산값은 단가×60을 반올림한 값",
"* 슈퍼차저 339원·혼잡 수수료는 테슬라코리아 슈퍼차저 위치 페이지 표기(11/26 확인), 위치·시간대에 따라 다를 수 있음",
"* E-pit 일반 460원·비회원 530원은 E-pit 공식 요금 안내(11/16 확인). 비회원은 선결제 5만 원 후 차감·환불, 미출차 수수료 15분 뒤 분당 100원",
"* 민간 평균은 한국소비자원이 민간 충전사업자 20곳을 조사한 급속 평균(회원 358.1·로밍 418.5·비회원 466.5원)",
"출처: E-pit 요금안내 · 자동차연구소 · 네비디아 · 한국소비자원 조사 보도(경향신문 12/17 등)"]
ey=notes(d,n,y,size=19,gap=32)
watermark(d,W,H)
im.save(str(ROOT / "infographic-6.png"))
print("6 ok",ey,H-84)
