from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
BG="#0f1420"
def new(W,H):
    im=Image.new("RGB",(W,H),BG); return im, ImageDraw.Draw(im)
def ct(d,x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)
def rt(d,x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w,y),t,font=f,fill=fill)
def header(d,title,sub):
    d.text((60,36),title,font=F(60),fill="#ffffff")
    hf=F(28)
    d.text((62,108),"@n3wyork_kim",font=hf,fill="#e8edf7")
    hw=d.textlength("@n3wyork_kim",font=hf)
    d.text((62+hw+18,112),sub,font=F(24,False),fill="#9aa5b8")
def watermark(d,W,H):
    wm="@n3wyork_kim"; wmf=F(52)
    w=d.textlength(wm,font=wmf)
    d.text((W-48-w,H-32-52),wm,font=wmf,fill="#f4f6fb")
    return W-48-w
def notes(d,lines,y,x=48,size=20,gap=34,color="#7d8aa3"):
    f=F(size,False)
    for i,t in enumerate(lines): d.text((x,y+i*gap),t,font=f,fill=color)
    return y+len(lines)*gap
def box(d,x0,y0,x1,y1,col,top,big,cap_lines,bigsize=48):
    d.rounded_rectangle([x0,y0,x1,y1],radius=18,fill="#161d2e",outline=col,width=3)
    cx=(x0+x1)/2
    ct(d,cx,y0+14,top,F(24),"#cfd8ea")
    ct(d,cx,y0+50,big,F(bigsize),col)
    for i,c in enumerate(cap_lines):
        ct(d,cx,y1-18-28*(len(cap_lines)-i),c,F(20,False),"#8693ab")
