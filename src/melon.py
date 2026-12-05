from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
from collections import Counter
D={
2025:[("Drowning","WOODZ"),("HOME SWEET HOME","G-DRAGON"),("Whiplash","aespa"),("나는 반딧불","황가람"),("모르시나요","조째즈")],
2024:[("첫 만남은 계획대로 되지 않아","TWS"),("나는 아픈 건 딱 질색이니까","(여자)아이들"),("Supernova","aespa"),("Love wins all","아이유"),("한 페이지가 될 수 있게","DAY6")],
2023:[("Ditto","NewJeans"),("Hype Boy","NewJeans"),("I AM","IVE"),("OMG","NewJeans"),("사건의 지평선","윤하")],
2022:[("LOVE DIVE","IVE"),("TOMBOY","(여자)아이들"),("취중고백","김민석"),("사랑인가 봐","멜로망스"),("사랑은 늘 도망가","임영웅")],
2021:[("Celebrity","아이유"),("롤린 (Rollin')","브레이브걸스"),("Dynamite","방탄소년단"),("Peaches","Justin Bieber"),("Next Level","aespa")],
2020:[("아무노래","지코"),("METEOR","창모"),("아로하","조정석"),("흔들리는 꽃들 속에서 네 샴푸향이 느껴진거야","장범준"),("에잇","아이유")],
2019:[("2002","Anne-Marie"),("사랑에 연습이 있었다면","임재현"),("그때가 좋았어","케이시"),("작은 것들을 위한 시","방탄소년단"),("넘쳐흘러","엠씨더맥스")],
2018:[("사랑을 했다","iKON"),("그날처럼","장덕철"),("모든 날, 모든 순간","폴킴"),("지나오다","닐로"),("뿜뿜","모모랜드")],
2017:[("첫눈처럼 너에게 가겠다","에일리"),("밤편지","아이유"),("좋니","윤종신"),("좋다고 말해","볼빨간사춘기"),("Shape of You","Ed Sheeran")],
2016:[("CHEER UP","TWICE"),("시간을 달려서","여자친구"),("어디에도","엠씨더맥스"),("널 사랑하지 않아","어반자카파"),("이 사랑","다비치")],
2015:[("뱅뱅뱅","BIGBANG"),("같은 시간 속의 너","나얼"),("꺼내 먹어요","Zion.T"),("이럴거면 그러지말지","백아연"),("Sugar","Maroon 5")],
2014:[("썸","소유, 정기고"),("야생화","박효신"),("눈, 코, 입","태양"),("금요일에 만나요","아이유"),("한여름밤의 꿀","San E, 레이나")],
2013:[("자니","프라이머리"),("눈물","리쌍"),("NoNoNo","에이핑크"),("눈물샤워","배치기"),("?(물음표)","프라이머리")],
2012:[("강남스타일","싸이"),("나혼자 (Alone)","씨스타"),("벚꽃 엔딩","버스커 버스커"),("Loving U","씨스타"),("FANTASTIC BABY","BIGBANG")],
2011:[("Roly-Poly","티아라"),("바람났어","GG"),("내가 제일 잘 나가","2NE1"),("비가 오는 날엔","비스트"),("TV를 껐네...","리쌍")],
2010:[("Bad Girl Good Girl","미쓰에이"),("잔소리","아이유"),("죽을 만큼 아파서","MC몽"),("못해","포맨"),("죽어도 못 보내","2AM")],
}
MARK={2025:"주간 1위 없이 연간 1위",2024:"일간 1위 없이 연간 1위",2019:"주간 최고 3위로 연간 1위",2013:"주간 최고 29위로 연간 1위",2011:"주간 최고 4위로 연간 1위"}
cnt=Counter(a for v in D.values() for _,a in v)
rep=[a for a,c in cnt.most_common() if c>=2]
PAL=["#7c3aed","#db2777","#0d9488","#2563eb","#ea580c","#16a34a","#ca8a04","#374151","#92400e","#dc2626","#65a30d"]
TINT={}
def tint(h,a=0.13):
    h=h.lstrip("#"); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return "#%02x%02x%02x"%tuple(int(255-(255-c)*a) for c in (r,g,b))
for i,a in enumerate(rep): TINT[a]=PAL[i%len(PAL)]
print(cnt.most_common(14))
W=1900; x0=40; yw=150; cw=(W-2*x0-yw)//5; RH=104
top=300
H=top+70+RH*len(D)+420
im,d=new(W,H)
header(d,"멜론 연간차트 TOP5 · 16년 지도","2010~2025 · 해마다 1~5위 전부 한 표로")
d.text((60,160),"색칠된 칸 = 이 표에 2번 이상 나온 가수 · ★ = 주간/일간 1위 없이 연간 1위 찍은 곡",font=F(24,False),fill=SUB)
# legend chips
lx=60; ly=205
for a in rep:
    t=f"{a} ×{cnt[a]}"; f=F(21); w=d.textlength(t,font=f)+30
    if lx+w>W-40: lx=60; ly+=44
    d.rounded_rectangle([lx,ly,lx+w,ly+36],radius=18,fill=tint(TINT[a],0.18),outline=TINT[a],width=2)
    d.text((lx+15,ly+5),t,font=f,fill=TINT[a]); lx+=w+12
top=ly+60
y=top
d.rectangle([x0,y,W-x0,y+60],fill=HEAD)
ct(d,x0+yw/2,y+14,"연도",F(26),INK)
for k in range(5): ct(d,x0+yw+k*cw+cw/2,y+14,f"{k+1}위",F(26),GOLD if k==0 else INK)
y+=60
def fit(t,f,maxw):
    if d.textlength(t,font=f)<=maxw: return t
    while d.textlength(t+"…",font=f)>maxw: t=t[:-1]
    return t.rstrip()+"…"
for r,(yr,row) in enumerate(D.items()):
    d.rectangle([x0,y,W-x0,y+RH],fill=ROW1 if r%2==0 else ROW2)
    ct(d,x0+yw/2,y+(22 if yr in MARK else 32),str(yr),F(32),INK)
    if yr in MARK: ct(d,x0+yw/2,y+66,"★",F(22),RED)
    for k,(s,a) in enumerate(row):
        cx=x0+yw+k*cw
        if a in TINT:
            d.rounded_rectangle([cx+6,y+6,cx+cw-6,y+RH-6],radius=12,fill=tint(TINT[a]))
            d.rectangle([cx+6,y+14,cx+12,y+RH-14],fill=TINT[a])
        sf=F(26 if k==0 else 24); af=F(21,False)
        if d.textlength(s,font=sf)>cw-36: sf=F(21)
        d.text((cx+22,y+16),fit(s,sf,cw-36),font=sf,fill=INK)
        d.text((cx+22,y+56),fit(a,af,cw-36),font=F(21) if a in TINT else af,fill=TINT.get(a,SUB))
    d.line([x0,y+RH,W-x0,y+RH],fill=LINE,width=1)
    y+=RH
d.line([x0+yw,top,x0+yw,y],fill=LINE,width=2)
d.line([x0+yw+cw,top,x0+yw+cw,y],fill=LINE,width=2)
# star notes
y+=26
d.text((x0,y),"★ 반짝 화력보다 1년 버티기",font=F(30),fill=RED); y+=50
for yr in sorted(MARK,reverse=True):
    s,a=D[yr][0]
    d.text((x0+10,y),f"{yr}  {s} · {a}",font=F(24),fill=INK)
    d.text((x0+620,y),MARK[yr],font=F(24,False),fill=SUB); y+=40
# right: TOP10 entries
bx=W/2+150; by=y-50-40*len(MARK)
d.text((bx,by),"연간 TOP10 최다 진입 (2005~2025)",font=F(28),fill=INK)
T=[("아이유",13),("BIGBANG",9),("2NE1",7),("IVE",6),("씨스타",5)]
for i,(a,c) in enumerate(T):
    yy=by+52+i*44
    d.text((bx,yy),a,font=F(24),fill=INK)
    d.rounded_rectangle([bx+170,yy+6,bx+170+c*38,yy+32],radius=8,fill=BLUE if i else GOLD)
    d.text((bx+180+c*38,yy),f"{c}회",font=F(24),fill=INK)
notes(d,["출처: 멜론 연간차트(가이섬 Melon 연간 차트 아카이브), 나무위키·서리위키 '멜론 연간차트' 문서 교차 확인","2026년 연간차트는 아직 미발표"],H-110,size=19)
watermark(d,W,H)
import glob,re
n=max(int(re.findall(r"(\d+)",p)[-1]) for p in glob.glob(str(ROOT / "infographic-*.png")))+1
out=f"{ROOT}/infographic-{n}.png"
im=im.crop((0,0,W,H)); im.save(out); print(out,H)
