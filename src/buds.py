from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xc import *
W,H=1600,1440
im,d=new(W,H)
header(d,"무선 이어폰 4종 스펙표","2026년 11월 · 한국 공식 출고가 · 제조사 공식 사양 기준")
cols=["항목","에어팟 프로 3","갤럭시 버즈4 프로","갤럭시 버즈4","소니 WF-1000XM6"]
xs=[48,330,620,910,1200,1552]
top=185; hh=64
d.rectangle([48,top,1552,top+hh],fill="#1f2a44")
d.text((xs[0]+16,top+16),cols[0],font=F(24),fill="#cfd8ea")
for i in range(1,5): ct(d,(xs[i]+xs[i+1])/2,top+16,cols[i],F(25),"#ffffff")
# rows: label, values, kind(for highlight: 'min','max',None) numeric list or None
rows=[
("출고가",["369,000","359,000","259,000","499,000"],[369000,359000,259000,499000],"min"),
("형태",["커널형","커널형","오픈형","커널형"],None,None),
("노캔 켠 연속 재생",["8시간","6시간","5시간","8시간"],[8,6,5,8],"max"),
("케이스 포함 총 재생(노캔 켬)",["24시간","26시간","24시간","24시간"],[24,26,24,24],"max"),
("방수·방진",["IP57","IP57","IP54","IPX4"],[57,57,54,4],"max"),
("이어버드 한쪽 무게",["5.55g","5.1g","4.6g","약 6.5g"],[5.55,5.1,4.6,6.5],"min"),
]
rh=96; y=top+hh
good="#2ecc71"; bad="#ff6b6b"
for ri,(lab,vals,nums,mode) in enumerate(rows):
    d.rectangle([48,y,1552,y+rh],fill="#161d2e" if ri%2==0 else "#1a2236")
    d.text((xs[0]+16,y+24),lab,font=F(24),fill="#cfd8ea")
    best=worst=None
    if nums:
        best=min(nums) if mode=="min" else max(nums)
        worst=max(nums) if mode=="min" else min(nums)
    for i,v in enumerate(vals):
        c="#e8edf7"
        if nums:
            if nums[i]==best: c=good
            elif nums[i]==worst and nums.count(worst)==1: c=bad
        f=F(30) if len(v)<10 else F(24)
        ct(d,(xs[i+1]+xs[i+2])/2,y+(22 if len(v)<10 else 26),v,f,c)
    y+=rh
d.text((48,y+12),"초록 = 그 줄에서 제일 유리 · 빨강 = 제일 불리(가격은 낮을수록, 무게는 가벼울수록 유리) · 단위 가격 원",font=F(20,False),fill="#8693ab")
y+=62
d.text((48,y),"한 줄 요약",font=F(34),fill="#ffffff")
by=y+56; bw=486; g=22; bh=190
boxes=[
 ("제일 싼 곳","259,000원",["갤럭시 버즈4 (오픈형)","프로 대비 10만 원 싸지만 노캔 연속 5시간"],"#2ecc71"),
 ("방수·방진 최강","IP57 둘",["에어팟 프로 3 · 갤럭시 버즈4 프로","소니 XM6은 IPX4"],"#5b9bff"),
 ("소니와 에어팟 차이","130,000원",["499,000 vs 369,000","노캔 연속·케이스 포함은 같은 8시간/24시간"],"#ffd166"),
]
for i,(a,b,c,cc) in enumerate(boxes):
    xx=48+i*(bw+g)
    box(d,xx,by,xx+bw,by+bh,cc,a,b,c,bigsize=44)
y=by+bh+28
n=["* 출고가: 에어팟 프로 3 애플 코리아 구입 페이지, 갤럭시 버즈4 프로·버즈4 삼성전자 뉴스룸(2/26), 소니 WF-1000XM6 소니코리아 보도자료",
"* 재생시간·방수·무게: 애플 코리아 AirPods Pro 3 사양, 삼성 뉴스룸 사양표, 소니코리아 사양 페이지. 노캔 켠 상태 기준",
"* 갤럭시 버즈4 프로 연속 재생은 ANC 켬 6시간(끔 7시간), 총 26시간(끔 30시간)이며 방수 IP57은 이어버드 기준",
"* 같은 가격의 할인·프로모션은 반영하지 않음. 소니 WF-1000XM6 케이스 포함 24시간은 소니코리아 출시 보도자료 문구",
"출처: Apple KR · 삼성전자 뉴스룸 · 소니코리아 · techpick(공식 사양 비교)"]
notes(d,n,y,size=19,gap=32)
watermark(d,W,H)
im.save(str(ROOT / "infographic-8.png"))
print("8 ok",y,H)
