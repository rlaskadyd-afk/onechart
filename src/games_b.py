from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
W,H=1600,1880
im=Image.new("RGB",(W,H),"#0f1420"); d=ImageDraw.Draw(im)
def ct(x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)

d.text((60,36),"한국 게임 구독 요금표",font=F(60),fill="#ffffff")
hf=F(28)
d.text((62,108),"@n3wyork_kim",font=hf,fill="#e8edf7")
hw=d.textlength("@n3wyork_kim",font=hf)
d.text((62+hw+18,112),"2026년 11월 · Game Pass · PS Plus · Nintendo Switch Online",font=F(24,False),fill="#9aa5b8")

cols=["서비스","요금제","월 결제","12개월","연→월환산","안에 들어가는 것"]
xs=[48,270,530,720,950,1148,1552]
top=185; hh=64; rh=86
d.rectangle([48,top,1552,top+hh],fill="#1f2a44")
for i,c in enumerate(cols):
    if i==0: d.text((xs[0]+16,top+16),c,font=F(24),fill="#cfd8ea")
    else: ct((xs[i]+xs[i+1])/2,top+16,c,F(24),"#cfd8ea")

# service, plan, month, year, yearly_per_month, perk
# month/year may be "—"
rows=[
("Game Pass","Essential","10,800","","","50+게임, 클라우드 5시간, 온라인"),
("Game Pass","Premium","14,900","","","200+게임, 1년 내 신작, 클라우드 10시간"),
("Game Pass","Ultimate","19,000","","","400+게임, 출시 당일*, EA Play, 클라우드 15시간"),
("Game Pass","PC Game Pass","15,500","","","PC 300+게임, 출시 당일*, EA Play"),
("PS Plus","Essential","12,000","86,400","7,200","온라인 멀티, 월간 게임"),
("PS Plus","Extra","18,000","145,800","12,150","에센셜 + 게임 카탈로그"),
("PS Plus","Premium","21,000","171,000","14,250","엑스트라 + 클래식, 체험판, 스트리밍"),
("닌텐도 온라인","개인","5,900","24,900","2,075","온라인, 클래식(NES 등), 저장 데이터 맡기기"),
("닌텐도 온라인","패밀리","12개월만","47,900","3,992","패밀리 그룹 전원"),
("닌텐도 +추가팩","개인","12개월만","49,900","4,158","N64·GBA·GC(스위치2) 등"),
("닌텐도 +추가팩","패밀리","12개월만","84,900","7,075","추가팩 + 패밀리 그룹"),
]
cheap="#2ecc71"; exp="#ff6b6b"; gold="#ffd166"
y=top+hh
prev=None
for ri,r in enumerate(rows):
    bg="#161d2e" if ri%2==0 else "#1a2236"
    d.rectangle([48,y,1552,y+rh],fill=bg)
    # service name only when it changes, slightly stronger
    sc="#ffffff" if r[0]!=prev else "#5d6a85"
    d.text((xs[0]+16,y+24),r[0],font=F(26),fill=sc)
    prev=r[0]
    ct((xs[1]+xs[2])/2,y+24,r[1],F(28),"#ffffff")
    def money(val, lo, hi):
        if val in ("12개월만",""): return "#8693ab"
        if val==lo: return cheap
        if val==hi: return exp
        return "#e8edf7"
    ct((xs[2]+xs[3])/2,y+(24 if r[2]!="12개월만" else 30),r[2],F(32 if r[2]!="12개월만" else 24),money(r[2],"5,900","21,000"))
    if r[3]=="":
        ct((xs[3]+xs[5])/2,y+28,"월 단위 구독",F(24),"#8693ab")
    else:
        ct((xs[3]+xs[4])/2,y+24,r[3],F(32),money(r[3],"24,900","171,000"))
        ct((xs[4]+xs[5])/2,y+24,r[4],F(32),money(r[4],"2,075","14,250"))
    d.text((xs[5]+14,y+28),r[5],font=F(18,False),fill="#cfd8ea")
    y+=rh

d.text((48,y+12),"초록 = 그 열에서 제일 쌈 · 빨강 = 제일 비쌈 · 닌텐도 패밀리·추가팩은 12개월권만 판매 · 단위 원",font=F(20,False),fill="#8693ab")

sy=y+64
d.text((48,sy),"연 결제하면 얼마나 아끼나",font=F(34),fill="#ffffff")
boxes=[
 ("닌텐도 온라인 개인","45,900원 절약","월 5,900×12=70,800 → 연 24,900\n거의 3배 차이","#2ecc71"),
 ("PS Plus 에센셜","57,600원 절약","월 12,000×12=144,000 → 연 86,400\n월환산 7,200원","#5b9bff"),
 ("세 서비스 월 요금 합계","28,700원","Game Pass Essential 10,800 + PS Plus 에센셜 12,000\n+ 닌텐도 개인 1개월 5,900","#ffd166"),
]
bx=48; bw=486; gapx=22
for i,(a,b,c,col) in enumerate(boxes):
    x0=bx+i*(bw+gapx)
    d.rounded_rectangle([x0,sy+55,x0+bw,sy+255],radius=18,fill="#161d2e",outline=col,width=3)
    ct(x0+bw/2,sy+70,a,F(24),"#cfd8ea")
    ct(x0+bw/2,sy+108,b,F(40),col)
    # two-line caption
    lines=c.split("\n")
    for li,line in enumerate(lines):
        ct(x0+bw/2,sy+175+li*28,line,F(20,False),"#8693ab")

notes=[
"* Game Pass 가격은 Xbox 한국 스토어 공식 페이지에서 확인(Ultimate ₩19,000, Premium ₩14,900, Essential ₩10,800, PC ₩15,500 /월). 1개월 이용권 기준",
"* PS Plus는 공식 소개 페이지에서 가격이 안 보여서, PlatPrices(2026-11-15 한국 PS Store 확인)와 네다노트(11월)가 같은 금액을 적은 값을 씀",
"* 닌텐도 온라인 개인 1개월 5,900·12개월 24,900·패밀리 12개월 47,900원은 한국 닌텐도 스토어에서 확인. 추가 팩 연 49,900·84,900원은 네다노트(공식 상품 페이지는 못 염)",
"* 라이브러리·출시 당일 타이틀은 지역·시기에 따라 다름. 콜 오브 듀티 등 일부는 Game Pass 출시 당일에서 제외될 수 있음. 패밀리 인원 수는 닌텐도 어카운트 패밀리 그룹 기준",
"출처: Xbox 스토어 · 한국 닌텐도 스토어 · PlatPrices(PS Plus, 11/15) · 네다노트(PS Plus·닌텐도 추가 팩, 11월)"
]
nf=F(19,False)
fy=1550
for i,t in enumerate(notes):
    d.text((48,fy+i*32),t,font=nf,fill="#7d8aa3")

wm="@n3wyork_kim"
wmf=F(52)
wm_w=d.textlength(wm,font=wmf)
d.text((W-48-wm_w, H-32-52), wm, font=wmf, fill="#f4f6fb")
im.save(str(ROOT / "infographic-4b.png"))
print("saved 4", im.size, "table_end", y, "boxes_end", sy+255, "fy", fy)
