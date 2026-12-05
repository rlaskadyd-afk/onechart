from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))

import sys; sys.path.insert(0,str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw, ImageFont
IB="/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
def FI(s,w=700):
    f=ImageFont.truetype(IB,s)
    try: f.set_variation_by_axes([min(32,max(14,s)),w])
    except Exception:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
data=[("KPop Demon Hunters","KDH",325.1,"FILM",True),
("Squid Game S1","SG1",265.2,"KOREAN SHOW",True),
("Wednesday S1","W1",252.1,"SHOW",False),
("Red Notice","RN",230.9,"FILM",False),
("Squid Game S2","SG2",192.6,"KOREAN SHOW",True),
("Carry-On","CO",172.1,"FILM",False),
("Don't Look Up","DLU",171.4,"FILM",False),
("The Adam Project","TAP",157.6,"FILM",False),
("Bird Box","BB",157.4,"FILM",False),
("Back in Action","BIA",147.2,"FILM",False),
("Squid Game S3","SG3",145.8,"KOREAN SHOW",True),
("Swapped","SW",144.9,"FILM",False),
("Leave the World Behind","LWB",143.4,"FILM",False),
("Adolescence","ADO",142.6,"SHOW",False),
("Stranger Things 4","ST4",140.7,"SHOW",False),
("War Machine","WM",139.9,"FILM",False)]
assert [x[2] for x in data]==sorted([x[2] for x in data],reverse=True)
COL={"FILM":("#2563eb","#dbeafe"),"SHOW":("#7c3aed","#ede9fe"),"KOREAN SHOW":("#dc2626","#fee2e2")}
W=1080
bands=[("No. 1","300M+ views",[0],1,("#fde68a","#fef3c7"),300),
("2–5","190M+",[1,2,3,4],4,("#fbcfe8","#fce7f3"),250),
("6–10","147M+",[5,6,7,8,9],5,("#bfdbfe","#e0f2fe"),230),
("11–16","139.9M+",[10,11,12,13,14,15],6,("#bbf7d0","#ecfdf5"),215)]
top=200; gap=14
H=top+sum(b[5]+gap for b in bands)+190
img=Image.new("RGB",(W,H),"#fffdf8"); d=ImageDraw.Draw(img)
d.text((48,40),"Netflix's Most-Watched Titles Ever",font=FI(50,800),fill=xl.INK)
d.text((48,104),"@n3wyork_kim",font=FI(22,700),fill="#dc2626")
d.text((48+d.textlength("@n3wyork_kim",font=FI(22,700))+16,106),"Top 16 across all shows & films · views in first 91 days",font=FI(20,500),fill=xl.SUB)
# legend
lx=48; ly=148
for k,lab in [("FILM","Film"),("SHOW","English show"),("KOREAN SHOW","Korean show")]:
    d.ellipse([lx,ly+3,lx+18,ly+21],fill=COL[k][0]); d.text((lx+26,ly),lab,font=FI(18,600),fill=xl.SUB); lx+=d.textlength(lab,font=FI(18,600))+60
d.ellipse([lx,ly+1,lx+22,ly+23],outline="#dc2626",width=3); d.text((lx+30,ly),"K-story (4 of 16)",font=FI(18,600),fill="#dc2626")
LX0,LX1=40,250; RX0,RX1=262,1040
y=top
def fit(t,f,w):
    if d.textlength(t,font=f)<=w: return [t]
    ws=t.split(); a=""
    for i,wd in enumerate(ws):
        if d.textlength((a+" "+wd).strip(),font=f)>w: return [a," ".join(ws[i:])]
        a=(a+" "+wd).strip()
    return [t]
for name,thr,idx,n,(c1,c2),bh in bands:
    # gradient band
    g=Image.new("RGB",(LX1-LX0,bh)); gd=ImageDraw.Draw(g)
    for i in range(LX1-LX0):
        t=i/(LX1-LX0)
        a=tuple(int(int(c1[j:j+2],16)*(1-t)+int(c2[j:j+2],16)*t) for j in (1,3,5))
        gd.line([(i,0),(i,bh)],fill=a)
    mk=Image.new("L",(LX1-LX0,bh),0); ImageDraw.Draw(mk).rounded_rectangle([0,0,LX1-LX0-1,bh-1],18,fill=255)
    img.paste(g,(LX0,y),mk)
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rounded_rectangle([LX0,y,LX1,y+bh],18,fill=255)
    band=img.copy(); img.paste("#fffdf8",(0,0,W,H)) if False else None
    d.rounded_rectangle([RX0,y,RX1,y+bh],18,fill="#ffffff",outline="#ece7dc",width=2)
    fn=FI(40 if name!="No. 1" else 44,800)
    xl.ct(d,(LX0+LX1)//2,y+bh//2-34,name,fn,xl.INK)
    xl.ct(d,(LX0+LX1)//2,y+bh//2+22,thr,FI(18,600),"#57534e")
    cw=(RX1-RX0)/n
    for k,i in enumerate(idx):
        nm,ab,v,typ,ks=data[i]
        cx=int(RX0+cw*(k+.5))
        if n==1:
            r=92; cy=y+bh//2; cx=RX0+150
        else:
            r={4:52,5:47,6:43}[n]; cy=y+22+r
        fc,bc=COL[typ]
        if ks: d.ellipse([cx-r-7,cy-r-7,cx+r+7,cy+r+7],outline="#dc2626",width=4)
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=bc,outline=fc,width=4)
        fs=int(r*(0.62 if len(ab)<=2 else 0.5))
        xl.ct(d,cx,cy-fs*0.62,ab,FI(fs,800),fc)
        # rank chip
        rk=f"#{i+1}"; f=FI(18 if n>1 else 24,800); tw=d.textlength(rk,font=f)
        d.rounded_rectangle([cx+r*0.45,cy-r-4,cx+r*0.45+tw+16,cy-r+(24 if n>1 else 32)],12,fill=xl.INK)
        d.text((cx+r*0.45+8,cy-r-2),rk,font=f,fill="#ffffff")
        if n==1:
            tx=RX0+290
            d.text((tx,y+60),nm,font=FI(44,800),fill=xl.INK)
            d.text((tx,y+122),f"{v:.1f}M views",font=FI(56,800),fill="#dc2626")
            d.text((tx,y+200),"Animated film · Netflix's #1 title of all time",font=FI(20,500),fill=xl.SUB)
            d.text((tx,y+230),"Beat Squid Game S1 (265.2M) by 59.9M",font=FI(20,600),fill="#57534e")
        else:
            fz={4:20,5:18,6:16}[n]
            ln=fit(nm,FI(fz,700),cw-10); ty=cy+r+12
            for l in ln: xl.ct(d,cx,ty,l,FI(fz,700),xl.INK); ty+=fz+5
            xl.ct(d,cx,y+bh-(fz+16),f"{v:.1f}M",FI(fz+2,800),fc)
    y+=bh+gap
xl.notes(d,["Views = hours viewed ÷ runtime, counted over each title's first 91 days. Combines Netflix's four all-time Top 10 lists;",
"cut at 139.9M (the lowest film on the list) so no unlisted title can rank above #16. Data as of Dec 1, 2026.",
"Sources: Netflix Tudum 'Most Popular' (Films, TV, Non-English TV, Non-English Films); GamesRadar+/What's on Netflix."],y+14,x=48,size=16,gap=26)
xl.watermark(d,W,H)
import os
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
out=str(ROOT / "infographic-43.png"); img.save(out); print(out,W,H)
