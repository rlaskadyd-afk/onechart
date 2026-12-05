from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os, csv, json, math
sys.path.insert(0,str(ROOT / "src"))
from xl import watermark
from PIL import Image, ImageDraw, ImageFont
D=str(ROOT / "quad/")
BGC="#FFFFFF"
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(s,b=True): return ImageFont.truetype(FB if b else FR,s)
W,H=1800,1820
# data
hrs={r['REF_AREA']:float(r['OBS_VALUE']) for r in csv.DictReader(open(D+'hours.csv')) if r['TIME_PERIOD']=='2024'}
wb={x['countryiso3code']:x['value'] for x in json.load(open(D+'wb.json'))[1] if x['date']=='2024' and x['value']}
imf=json.load(open(D+'imf.json'))['values']['PPPPC']
names={'KOR':'South Korea','USA':'USA','GBR':'UK','SVK':'Slovakia','CZE':'Czechia','CRI':'Costa Rica','NZL':'New Zealand','LUX':'Luxembourg'}
import csv as _c
full={r['REF_AREA']:r['Reference area'] for r in _c.DictReader(open(D+'hours.csv'))}
reg={}
for c in "AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ITA LVA LTU LUX MLT NLD NOR POL PRT ROU SVK SVN ESP SWE CHE GBR".split(): reg[c]='Europe'
for c in "CAN USA MEX CHL COL CRI PER".split(): reg[c]='Americas'
for c in "AUS NZL JPN KOR".split(): reg[c]='Asia-Pacific'
reg['ISR']='Middle East'
RC={'Europe':"#1b62d6",'Americas':"#e07b00",'Asia-Pacific':"#7c3aed",'Middle East':"#0d9488"}
items=[]
DROP={'SVN','LTU','LVA','EST','BGR','SVK','MLT','CYP'}
for c in hrs:
    if c=='OECD' or c in DROP: continue
    assert c in wb and c in reg and c in imf and '2024' in imf[c]
    assert abs(wb[c]-imf[c]['2024'])/imf[c]['2024']<0.10, c
    items.append((c,names.get(c,full[c]),hrs[c],wb[c]))
print(len(items))
im=Image.new("RGB",(W,H),BGC); d=ImageDraw.Draw(im)
# plot frame
PL,PR,PT,PB=130,1730,290,1590
XMIN,XMAX=1230,2380; YMIN,YMAX=16000,180000
CX_V,CY_V=1709,60000
def px(h): return PL+(h-XMIN)/(XMAX-XMIN)*(PR-PL)
def py(g): return PB-(math.log(g/YMIN)/math.log(YMAX/YMIN))*(PB-PT)
cx,cy=px(CX_V),py(CY_V)
# tint dot-grid bottom-right quadrant
for x in range(int(cx)+14,PR,22):
    for y in range(int(cy)+14,PB,22):
        d.ellipse([x-1.6,y-1.6,x+1.6,y+1.6],fill="#e1e3e8")
# grid + ticks
for h in range(1300,2400,100):
    x=px(h); d.line([x,PT,x,PB],fill="#eef0f3",width=1)
    t=f"{h:,}"; d.text((x-d.textlength(t,font=f(17,False))/2,PB+10),t,font=f(17,False),fill="#9aa1ad")
for g in (20000,30000,40000,60000,80000,100000,150000):
    y=py(g); d.line([PL,y,PR,y],fill="#eef0f3",width=1)
    t=f"${g//1000}k"; d.text((PL-12-d.textlength(t,font=f(17,False)),y-10),t,font=f(17,False),fill="#9aa1ad")
d.text((PR-d.textlength("hours / worker / year",font=f(16,False)),PB+34),"hours / worker / year",font=f(16,False),fill="#9aa1ad")
d.text((PL-100,PT-14),"GDP per capita, PPP (log scale)",font=f(16,False),fill="#9aa1ad")
# axes
AX="#111111"
d.line([PL,cy,PR-6,cy],fill=AX,width=4); d.line([cx,PB,cx,PT+6],fill=AX,width=4)
def arrow(x,y,dx,dy):
    s=16; 
    if dx: d.polygon([(x,y),(x-dx*s,y-9),(x-dx*s,y+9)],fill=AX)
    else: d.polygon([(x,y),(x-9,y-dy*s),(x+9,y-dy*s)],fill=AX)
arrow(PR,cy,1,0); arrow(PL-2,cy,-1,0); arrow(cx,PT,0,-1); arrow(cx,PB+2,0,1)
GRN="#128a43"; RED="#d3302f"
occupied=[]  # rects
def rect_of_text(x,y,t,font):
    w=d.textlength(t,font=font); b=font.getbbox(t); return [x,y+b[1],x+w,y+b[3]]
def reserve(r,pad=6): occupied.append([r[0]-pad,r[1]-pad,r[2]+pad,r[3]+pad])
# end labels
ef=f(24)
t="← FEWER HOURS"; d.text((PL+8,cy+14),t,font=ef,fill=GRN); reserve(rect_of_text(PL+8,cy+14,t,ef))
t="MORE HOURS →"; x=PR-8-d.textlength(t,font=ef); d.text((x,cy+14),t,font=ef,fill=RED); reserve(rect_of_text(x,cy+14,t,ef))
t="↑ RICHER"; d.text((cx+16,PT+2),t,font=ef,fill=GRN); reserve(rect_of_text(cx+16,PT+2,t,ef))
t="↓ POORER"; d.text((cx+16,PB-34),t,font=ef,fill=RED); reserve(rect_of_text(cx+16,PB-34,t,ef))
# quadrant labels
qf=f(26)
qs=[("RICH & RESTED",PL+14,PT+10,"#7a8a80"),("RICH & GRINDING",PR-14,PT+10,"#8a7a7a"),("POORER & RESTED",PL+14,PB-44,"#7a8a80"),("POORER & COOKED",PR-14,PB-44,"#8a7a7a")]
for t,x,y,c in qs:
    w=d.textlength(t,font=qf)
    xx=x if x<cx else x-w
    d.text((xx,y),t,font=qf,fill=c); reserve(rect_of_text(xx,y,t,qf))
# axis reserve
occupied.append([PL,cy-8,PR,cy+8]); occupied.append([cx-8,PT,cx+8,PB])
occupied.append([cx-8+16,cy+10,cx+300,cy+52]) if False else None
# dots
R=9
pts=[(c,n,px(h),py(g)) for c,n,h,g in items]
for c,n,x,y in pts: occupied.append([x-R-3,y-R-3,x+R+3,y+R+3])
def ov(a,b): return not (a[2]<=b[0] or b[2]<=a[0] or a[3]<=b[1] or b[3]<=a[1])
placed=[]
order=sorted(pts,key=lambda p:-sum(1 for q in pts if q is not p and abs(q[2]-p[2])<150 and abs(q[3]-p[3])<60))
lab={}
for c,n,x,y in order:
    bold = c in ('KOR','USA','JPN')
    fnt=f(23 if bold else 21)
    w=d.textlength(n,font=fnt); b=fnt.getbbox(n); th=b[3]-b[1]
    best=None
    for rad in (14,22,34,48,66,88,114,142):
        for ang in range(0,360,15):
            a=math.radians(ang)
            ax_=x+math.cos(a)*(rad+ (w/2 if abs(math.cos(a))>0.3 else 0))* (1 if True else 0)
            # anchor label center
            lx=x+math.cos(a)*(rad+w/2*abs(math.cos(a))); ly=y+math.sin(a)*(rad+th/2*abs(math.sin(a)))
            r=[lx-w/2,ly-th/2,lx+w/2,ly+th/2]
            if r[0]<PL+4 or r[2]>PR-4 or r[1]<PT+4 or r[3]>PB-4: continue
            rr=[r[0]-5,r[1]-4,r[2]+5,r[3]+4]
            if any(ov(rr,o) for o in occupied): continue
            # leader crossing other labels not checked; cost
            cost=rad+abs(ang-0)*0.01
            if best is None or cost<best[0]: best=(cost,r,rad)
        if best: break
    assert best,("no place",n)
    r=best[1]; occupied.append([r[0]-5,r[1]-4,r[2]+5,r[3]+4]); lab[c]=(r,best[2],fnt,n)
# draw leaders then dots then labels
for c,n,x,y in pts:
    r,rad,fnt,nm=lab[c]
    if rad>=22:
        # leader to nearest point on rect
        qx=min(max(x,r[0]),r[2]); qy=min(max(y,r[1]),r[3])
        d.line([x,y,qx,qy],fill="#9aa1ad",width=2)
for c,n,x,y in pts:
    col=RC[reg[c]]
    if c=='KOR':
        d.ellipse([x-17,y-17,x+17,y+17],outline="#111111",width=4)
    d.ellipse([x-R,y-R,x+R,y+R],fill=col,outline="#ffffff",width=2)
for c,n,x,y in pts:
    r,rad,fnt,nm=lab[c]
    b=fnt.getbbox(nm)
    d.text((r[0],r[1]-b[1]),nm,font=fnt,fill="#111111" if c in('KOR','USA','JPN') else "#2b3340")
# OECD avg note
# header
d.text((60,44),"Work Less, Earn More?",font=f(64),fill="#111111")
d.text((62,128),"Hours worked per worker vs. GDP per capita (PPP), 35 OECD & partner countries, 2024",font=f(26,False),fill="#4b5563")
d.text((62,168),"Axes cross at the OECD average (1,709 hrs/yr) and $60k per person.",font=f(22,False),fill="#6b7280")
hw=d.textlength("@n3wyork_kim",font=f(28)); d.text((W-60-hw,56),"@n3wyork_kim",font=f(28),fill="#6b7280")
# legend
lx=62; ly=222
for k,v in RC.items():
    d.ellipse([lx,ly+4,lx+18,ly+22],fill=v); d.text((lx+28,ly),k,font=f(20),fill="#2b3340"); lx+=28+d.textlength(k,font=f(20))+40
d.ellipse([lx-2,ly+1,lx+26,ly+25],outline="#111111",width=3); d.text((lx+38,ly),"South Korea",font=f(20),fill="#2b3340")
# footnote
fn=["Sources: OECD, Average annual hours actually worked per worker, 2024 (sdmx.oecd.org); World Bank WDI, GDP per capita PPP",
    "(current int'l $), 2024, updated Nov 2026, cross-checked with IMF World Economic Outlook PPP per capita (2024): all within 9%.",
    "35 of the 43 OECD-reported countries shown (8 small ones dropped for legibility). Data as of Dec 1, 2026."]
for i,t in enumerate(fn): d.text((48,H-118+i*27),t,font=f(17,False),fill="#6b7280")
watermark(d,W,H)
k=40
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out); im.save(D+"prev.png")
