from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys, random, subprocess
sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f=lambda s: ImageFont.truetype(B,s)
random.seed(20261201)
COLS,ROWS=9,22
grid=[[random.choices(['2028','2020','2062'],[70,15,15])[0] for c in range(COLS)] for r in range(ROWS)]
tr,tc=random.randint(5,ROWS-4),random.randint(1,COLS-2)
grid[tr][tc]='2026'
cnt=sum(row.count('2026') for row in grid); assert cnt==1, cnt
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
# header box
bx0,by0,bx1,by1=60,44,W-60,196
d.rounded_rectangle((bx0,by0,bx1,by1),radius=18,outline='#d3302f',width=6,fill='white')
hf=f(62); parts=[('Find ','#111827'),('2026','#d3302f'),(' in this picture.','#111827')]
tw=sum(d.textlength(t,font=hf) for t,_ in parts); x=(W-tw)/2; y=(by0+by1)/2
for t,col in parts:
    d.text((x,y),t,font=hf,fill=col,anchor='lm'); x+=d.textlength(t,font=hf)
d.text((W/2,232),'@n3wyork_kim',font=f(26),fill='#6b7280',anchor='mm')
gf=f(34); gx0,gy0,gx1,gy1=50,272,W-50,H-60
cw=(gx1-gx0)/COLS; ch=(gy1-gy0)/ROWS
for r in range(ROWS):
    for c in range(COLS):
        d.text((gx0+cw*(c+.5),gy0+ch*(r+.5)),grid[r][c],font=gf,fill='#1f2937',anchor='mm')
xl.watermark(d,W,H)
im.save(str(ROOT / "puzzle-1.png"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',str(ROOT / "puzzle-1.png"),'-t','5','-r','30','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(ROOT / "puzzle-1.mp4")],check=True)
print('answer row',tr+1,'col',tc+1,'count',cnt)
