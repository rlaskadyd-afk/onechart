from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
from PIL import Image, ImageDraw, ImageFont
import math
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
W,H=1600,2160
im=Image.new("RGB",(W,H),"#0f1420"); d=ImageDraw.Draw(im)
def ct(x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)

d.text((60,36),"AI 구독 뭐가 돈값 함?",font=F(64),fill="#ffffff")
handle_f=F(28)
d.text((62,112),"@n3wyork_kim",font=handle_f,fill="#e8edf7")
hw=d.textlength("@n3wyork_kim",font=handle_f)
d.text((62+hw+18,116),"2×2 체감 차트 · 가격은 사실(미국 기준, 세전, 월결제) · 세로축 위치는 내 주관",font=F(24,False),fill="#9aa5b8")

cx0,cx1,cy0,cy1=130,1540,245,1280
d.rectangle([cx0,cy0,cx1,cy1],fill="#131a2b",outline="#2a3552",width=2)
pmin,pmax=4,260
def X(p): return cx0+60+(math.log(p)-math.log(pmin))/(math.log(pmax)-math.log(pmin))*(cx1-cx0-120)
def Y(v): return cy1-40-v*(cy1-cy0-80)
xd=X(50); yd=Y(0.40)
d.line([xd,cy0,xd,cy1],fill="#3a4768",width=3); d.line([cx0,yd,cx1,yd],fill="#3a4768",width=3)
q=lambda x,y,t,c: d.text((x,y),t,font=F(34),fill=c)
q(cx0+25,cy0+18,"싸고 쓸만함","#2ecc71")
q(xd+25,cy0+18,"비싸도 돈값 하는 쪽","#ffd166")
q(cx0+25,cy1-62,"가볍게 맛보기","#7d8aa3")
q(xd+25,cy1-62,"지갑 주의","#ff6b6b")
d.text((xd+25,yd+330),"(내 기준 여긴 비어있음)",font=F(24,False),fill="#5d6a85")
for p in [5,10,20,50,100,200]:
    x=X(p); d.line([x,cy1,x,cy1+10],fill="#5d6a85",width=2); ct(x,cy1+14,f"${p}",F(26),"#9aa5b8")
ct((cx0+cx1)/2,cy1+52,"월 구독료 (로그 간격) →",F(26),"#cfd8ea")
d.text((cx0-100,cy0-50),"↑ 쓸모·한도 체감 (주관)",font=F(26),fill="#cfd8ea")

col={"ChatGPT":"#10a37f","Claude":"#e8845f","Gemini":"#5b9bff","Grok":"#d8dde8"}
# Unique labels: Gemini Ultra tiers distinguished by price
pts=[("Gemini","AI Plus",4.99,.18),("ChatGPT","Go",8,.26),("Grok","Plus",8,.34),
("Gemini","AI Pro",19.99,.47),("ChatGPT","Plus",20,.55),("Claude","Pro",20,.62),
("Grok","Premium",30,.70),
("Grok","Super",100,.50),("Gemini","Ultra $99.99",99.99,.57),("ChatGPT","Pro 100",100,.64),("Claude","Max",100,.71),
("Grok","Ultra",200,.77),("Gemini","Ultra $199.99",199.99,.84),("ChatGPT","Pro 200",200,.91),("Claude","Ultra",200,.98)]
ff=F(24)
for b,t,p,v in pts:
    label=f"{b} {t}"
    x=X(p); y=Y(v)
    w=d.textlength(label,font=ff)+66
    x0=x-w/2
    if x0<cx0+10: x0=cx0+10
    if x0+w>cx1-10: x0=cx1-10-w
    d.rounded_rectangle([x0,y-22,x0+w,y+22],radius=20,fill="#0f1420",outline=col[b],width=3)
    d.ellipse([x0+12,y-9,x0+30,y+9],fill=col[b])
    d.text((x0+40,y-18),label,font=ff,fill="#ffffff")

ty=cy1+120
d.text((60,ty),"실제 요금제 (월, USD)",font=F(38),fill="#ffffff")
hdr=["","입문","일반","상위","최상위"]
tx=[60,330,640,950,1260,1540]
th=60; ty2=ty+64
d.rectangle([60,ty2,1540,ty2+th],fill="#1f2a44")
for i,h in enumerate(hdr):
    if h: ct((tx[i]+tx[i+1])/2,ty2+12,h,F(28),"#cfd8ea")
rows=[("ChatGPT",["Go $8","Plus $20","Pro $100","Pro $200"]),
("Claude",["Free $0","Pro $20","Max $100","Ultra $200"]),
("Gemini",["AI Plus $4.99","AI Pro $19.99","Ultra $99.99","Ultra $199.99"]),
("Grok",["Plus $8","Premium $30","Super $100","Ultra $200"])]
y=ty2+th; rh=82
for ri,(n,v) in enumerate(rows):
    d.rectangle([60,y,1540,y+rh],fill="#161d2e" if ri%2==0 else "#1a2236")
    d.ellipse([78,y+30,98,y+50],fill=col[n]); d.text((112,y+20),n,font=F(32),fill="#ffffff")
    for i,t in enumerate(v): ct((tx[i+1]+tx[i+2])/2,y+22,t,F(31),"#e8edf7")
    y+=rh

notes=["* 기본 월결제 미국 가격, 세금 별도. 한국 가격·환율은 다를 수 있음. Claude Pro는 연결제 시 월 $17($200 일시불)",
"* ChatGPT Pro는 $100·$200·$500 3단계(표는 앞 두 개). 구글 AI Pro는 저장공간 5TB 포함, Grok Premium은 Plus의 4배 사용량",
"* 위치(세로축)는 성능 순위가 아니라 내 사용 체감 기준의 주관. 같은 가격대 안에서 순서도 개인차 있음",
"출처: Claude(claude.com/pricing) · xAI(x.ai/pricing) · ToolsGavel(11/17) · Endless(11/26) · Zemith(11/18) 가격 스냅샷"]
nf=F(21,False)
for i,t in enumerate(notes):
    d.text((60,y+20+i*36),t,font=nf,fill="#7d8aa3")

wm="@n3wyork_kim"
wmf=F(56)
wm_w=d.textlength(wm,font=wmf)
wm_h=56
pad_r, pad_b = 48, 36
wm_x, wm_y = W-pad_r-wm_w, H-pad_b-wm_h
d.text((wm_x, wm_y), wm, font=wmf, fill="#f4f6fb")

im.save(str(ROOT / "infographic-2b.png"))
print("saved 2b", im.size, "wm", wm_w, wm_x, wm_y)
# print label widths for collision check
ff=F(24)
for b,t,p,v in pts:
    label=f"{b} {t}"
    print(f"  {label!r:30} w={d.textlength(label,font=ff)+66:.0f} x={X(p):.0f} y={Y(v):.0f}")
