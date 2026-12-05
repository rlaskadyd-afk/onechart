from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
W,H=1600,1240
im=Image.new("RGB",(W,H),"#0f1420"); d=ImageDraw.Draw(im)
def ct(x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)

d.text((60,36),"한국 OTT 월 요금표",font=F(60),fill="#ffffff")
handle_f=F(28)
d.text((62,108),"@n3wyork_kim",font=handle_f,fill="#e8edf7")
hw=d.textlength("@n3wyork_kim",font=handle_f)
d.text((62+hw+18,112),"2026년 11월 기준 · 웹 결제 · 부가세 포함 · 단위 원/월",font=F(24,False),fill="#9aa5b8")

cols=["서비스","광고형","베이직","스탠다드","프리미엄","광고 빼는 값"]
xs=[60,360,590,820,1050,1280,1540]
top=185; hh=70; rh=105
d.rectangle([60,top,1540,top+hh],fill="#1f2a44")
for i,c in enumerate(cols):
    if i==0: d.text((xs[0]+20,top+16),c,font=F(30),fill="#cfd8ea")
    else: ct((xs[i]+xs[i+1])/2,top+16,c,F(30),"#cfd8ea")
rows=[
("넷플릭스",["7,000","—","13,500","17,000"],"+10,000","프리미엄 4대·4K·HDR"),
("티빙",["5,500","9,500","13,500","17,000"],"+11,500","프리미엄 4대·4K"),
("웨이브",["5,500","7,900","10,900","13,900"],"+8,400","프리미엄 4대·4K"),
("디즈니+",["7,000","—","11,500","16,500"],"+9,500","프리미엄 4대·4K·HDR"),
]
cheap="#2ecc71"; exp="#ff6b6b"
y=top+hh
for ri,(n,v,gap,note) in enumerate(rows):
    bg="#161d2e" if ri%2==0 else "#1a2236"
    d.rectangle([60,y,1540,y+rh],fill=bg)
    d.text((xs[0]+20,y+14),n,font=F(38),fill="#ffffff")
    d.text((xs[0]+20,y+72),note,font=F(19,False),fill="#8693ab")
    for i,t in enumerate(v):
        col="#e8edf7"
        nums=[int(r[1][i].replace(",","")) for r in rows if r[1][i]!="—"]
        if t=="—": col="#4b5670"
        else:
            n_=int(t.replace(",",""))
            if n_==min(nums): col=cheap
            elif n_==max(nums): col=exp
        ct((xs[i+1]+xs[i+2])/2,y+28,t,F(42),col)
    ct((xs[5]+xs[6])/2,y+30,gap,F(40),"#ffd166")
    y+=rh

d.text((60,y+14),"초록 = 열에서 제일 쌈 · 빨강 = 제일 비쌈 · — = 해당 요금제 없음 · 광고 빼는 값 = 프리미엄 − 광고형",font=F(20,False),fill="#8693ab")
sy=y+70
d.text((60,sy),"넷플·티빙·웨이브·디즈니+ 4개 합치면",font=F(34),fill="#ffffff")
boxes=[("광고형만","25,000원","7,000+5,500+5,500+7,000","#2ecc71"),
       ("스탠다드만","49,400원","13,500+13,500+10,900+11,500","#ffd166"),
       ("프리미엄 풀로","64,400원","17,000+17,000+13,900+16,500","#ff6b6b")]
bx=60; bw=470; gapx=35
for i,(a,b,c,col) in enumerate(boxes):
    x0=bx+i*(bw+gapx)
    d.rounded_rectangle([x0,sy+60,x0+bw,sy+240],radius=18,fill="#161d2e",outline=col,width=3)
    ct(x0+bw/2,sy+75,a,F(24),"#cfd8ea")
    ct(x0+bw/2,sy+112,b,F(60),col)
    ct(x0+bw/2,sy+190,c,F(22,False),"#8693ab")

# Watermark first so footnotes can reserve space
wm="@n3wyork_kim"
wmf=F(52)
wm_w=d.textlength(wm,font=wmf)
wm_h=52
pad_r, pad_b = 48, 32
wm_x, wm_y = W-pad_r-wm_w, H-pad_b-wm_h
d.text((wm_x, wm_y), wm, font=wmf, fill="#f4f6fb")

fy=H-200
notes=["* 디즈니+ 11/10 이후 신규·재가입 기준(기존 구독자는 당분간 이전 요금). 광고형 7,000원은 11/17부터 전체 오픈",
"* 티빙은 ~2027.1.31까지 한시로 전 요금제 동시시청 4대, 2/1부터 원래 사양(베이직 1대·광고형·스탠다드 2대)",
"* 넷플릭스는 베이직 없음(신규). 웨이브 베이직은 720p·1대. 쿠팡플레이는 쿠팡 회원이면 광고 포함 무료, 와우 멤버십 7,890원",
"출처: 디즈니+ 코리아 공지(10/30) · K-OTT 요금표(11/11 확인) · 헌트랩 · 정주행(11월)"]
nf=F(20,False)
# last two lines may meet the watermark; keep a gap
limit=wm_x-24
for i,t in enumerate(notes):
    if d.textlength(t,font=nf)>limit:
        # wrap at last space/· that fits
        cut=t
        while d.textlength(cut,font=nf)>limit and len(cut)>1:
            cut=cut[:-1]
        # snap back to a separator if possible
        for sep in [" · ",". ",", "," "]:
            j=cut.rfind(sep)
            if j>40:
                cut=cut[:j+len(sep)].rstrip() if sep!=" · " else cut[:j]
                break
        d.text((60,fy+i*34),cut,font=nf,fill="#7d8aa3")
    else:
        d.text((60,fy+i*34),t,font=nf,fill="#7d8aa3")

im.save(str(ROOT / "infographic-1b.png"))
print("saved 1b", im.size, "wm", wm_w, wm_x, wm_y)
