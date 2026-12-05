from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s,b=True): return ImageFont.truetype(B if b else R,s,index=1)
BG="#ffffff"; INK="#111827"; SUB="#4b5563"; MUTE="#6b7280"; LINE="#d5dbe6"
HEAD="#e6ecf7"; ROW1="#f6f8fb"; ROW2="#ffffff"
GREEN="#128a43"; RED="#d3302f"; BLUE="#1b62d6"; GOLD="#a8620a"; ORANGE="#c2410c"
def new(W,H):
    im=Image.new("RGB",(W,H),BG); return im, ImageDraw.Draw(im)
def ct(d,x,y,t,f,fill):
    w=d.textlength(t,font=f); d.text((x-w/2,y),t,font=f,fill=fill)
def header(d,title,sub):
    d.text((60,36),title,font=F(60),fill=INK)
    d.text((62,110),sub,font=F(24,False),fill=SUB)
def watermark(d,W,H,color=MUTE):
    wm="@n3wyork_kim"; wmf=F(18)
    w=d.textlength(wm,font=wmf)
    d.text((W-48-w,H-32-18),wm,font=wmf,fill=color)
def notes(d,lines,y,x=48,size=19,gap=32,color=SUB):
    f=F(size,False)
    for i,t in enumerate(lines): d.text((x,y+i*gap),t,font=f,fill=color)
    return y+len(lines)*gap
def box(d,x0,y0,x1,y1,col,top,big,cap_lines,bigsize=44):
    d.rounded_rectangle([x0,y0,x1,y1],radius=18,fill="#f6f8fb",outline=col,width=4)
    cx=(x0+x1)/2
    ct(d,cx,y0+14,top,F(24),INK)
    ct(d,cx,y0+50,big,F(bigsize),col)
    for i,c in enumerate(cap_lines):
        ct(d,cx,y1-18-28*(len(cap_lines)-i),c,F(20,False),SUB)
