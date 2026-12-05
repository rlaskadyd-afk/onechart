from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os, json, math
sys.path.insert(0,str(ROOT / "src"))
from xl import watermark
from PIL import Image, ImageDraw, ImageFont
D=str(ROOT / "quad/")
BGC="#fffdf8"
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(s,b=True): return ImageFont.truetype(FB if b else FR,s)
W,H=2000,2000
data=[x for x in json.load(open(D+"caine_rt.json")) if x['n']>=15 and x['label'] not in ("Gnomeo & Juliet","Kingsman: The Golden Circle")]
short={"The Ipcress File":"The Ipcress File","The Man Who Would Be King":"Man Who Would Be King","A Bridge Too Far":"A Bridge Too Far",
"Hannah and Her Sisters":"Hannah & Her Sisters","Dirty Rotten Scoundrels":"Dirty Rotten Scoundrels","The Muppet Christmas Carol":"Muppet Christmas Carol",
"The Cider House Rules":"Cider House Rules","Austin Powers in Goldmember":"Austin Powers: Goldmember","The Dark Knight Rises":"Dark Knight Rises","The Dark Knight":"The Dark Knight",
"Going in Style":"Going in Style","The Great Escaper":"The Great Escaper","Jaws: The Revenge":"Jaws: The Revenge","Kingsman":"Kingsman","Batman Begins":"Batman Begins","Miss Congeniality":"Miss Congeniality"}
BOLD={"Zulu","Alfie","The Italian Job","Get Carter","The Dark Knight","Jaws: The Revenge","The Swarm","Inception","The Prestige","Interstellar"}
print(len(data))
def era(y): return 0 if y<1980 else 1 if y<2000 else 2 if y<2010 else 3
EC=["#b45309","#7c3aed","#1b62d6","#0d9488"]; EL=["1960s–70s","1980s–90s","2000s","2010s–20s"]
im=Image.new("RGB",(W,H),BGC); d=ImageDraw.Draw(im)
PL,PR,PT,PB=120,1930,330,1800
EXP=2.3
def T(v): return 0.35*v+0.65*100*(v/100.0)**EXP
XMIN,XMAX=-9,121; YMIN,YMAX=-13,103
def px(v): return PL+(T(v)-XMIN)/(XMAX-XMIN)*(PR-PL)
def py(v): return PB-(T(v)-YMIN)/(YMAX-YMIN)*(PB-PT)
CX,CY=px(70),py(70)
# dot grid tint bottom-left quadrant
for x in range(PL+12,int(CX),22):
    for y in range(int(CY)+14,PB,22): d.ellipse([x-1.6,y-1.6,x+1.6,y+1.6],fill="#e9e4d8")
# grid + ticks
for v in (0,10,20,30,40,50,60,70,75,80,85,90,95,100):
    d.line([px(v),PT,px(v),PB],fill="#f1ede2",width=1); d.line([PL,py(v),PR,py(v)],fill="#f1ede2",width=1)
    if v in (0,20,40,60,70,80,90,100):
        t=f"{v}%"; d.text((px(v)-d.textlength(t,font=f(16,False))/2,PB+12),t,font=f(16,False),fill="#a39b8c")
        if v>0: d.text((PL-12-d.textlength(t,font=f(16,False)),py(v)-10),t,font=f(16,False),fill="#a39b8c")
AX="#111111"
d.line([PL,CY,PR-8,CY],fill=AX,width=4); d.line([CX,PB,CX,PT+8],fill=AX,width=4)
def tri(x,y,dx,dy):
    s=16
    if dx: d.polygon([(x,y),(x-dx*s,y-9),(x-dx*s,y+9)],fill=AX)
    else: d.polygon([(x,y),(x-9,y-dy*s),(x+9,y-dy*s)],fill=AX)
tri(PR,CY,1,0); tri(PL-2,CY,-1,0); tri(CX,PT,0,-1); tri(CX,PB+2,0,1)
GRN="#128a43"; RED="#d3302f"
occ=[]
def tb(x,y,t,font):
    w=d.textlength(t,font=font); b=font.getbbox(t); return [x,y+b[1],x+w,y+b[3]]
def rsv(r,p=6): occ.append([r[0]-p,r[1]-p,r[2]+p,r[3]+p])
ef=f(23)
t="← CRITICS SAID NO"; d.text((PL+8,CY+14),t,font=ef,fill=RED); rsv(tb(PL+8,CY+14,t,ef))
t="CRITICS SAID YES →"; x=PR-8-d.textlength(t,font=ef); d.text((x,CY+14),t,font=ef,fill=GRN); rsv(tb(x,CY+14,t,ef))
t="↑ FANS SAID YES"; d.text((CX+16,PT+2),t,font=ef,fill=GRN); rsv(tb(CX+16,PT+2,t,ef))
t="↓ FANS SAID NO"; d.text((CX+16,PB-34),t,font=ef,fill=RED); rsv(tb(CX+16,PB-34,t,ef))
qf=f(25)
for t,x,y,c in [("FAN FAVORITES",PL+14,PT+12,"#8b8576"),("EVERYONE'S CAINE",PR-14,PT+12,"#8b8576"),("WHAT WAS HE THINKING?",PL+14,PB-44,"#8b8576"),("CRITICS' DARLINGS",PR-14,PB-44,"#8b8576")]:
    w=d.textlength(t,font=qf); xx=x if x<CX else x-w
    d.text((xx,y),t,font=qf,fill=c); rsv(tb(xx,y,t,qf))
occ.append([PL,CY-8,PR,CY+8]); occ.append([CX-8,PT,CX+8,PB])
R=8
pts=[(o,px(o['crit']),py(o['aud'])) for o in data]
from collections import Counter
cnt=Counter((o['crit'],o['aud']) for o in data); seen={}
pp=[]
for o,x,y in pts:
    key=(o['crit'],o['aud'])
    if cnt[key]>1:
        i=seen.get(key,0); seen[key]=i+1; x+= (-7 if i==0 else 7)
    pp.append((o,x,y))
pts=pp
for o,x,y in pts: occ.append([x-R-3,y-R-3,x+R+3,y+R+3])
def ov(a,b): return not (a[2]<=b[0] or b[2]<=a[0] or a[3]<=b[1] or b[3]<=a[1])
order=sorted(pts,key=lambda p:-sum(1 for q in pts if q is not p and abs(q[1]-p[1])<170 and abs(q[2]-p[2])<70))
lab={}
for o,x,y in order:
    nm=short.get(o['label'],o['label']); fnt=f(19 if o['label'] in BOLD else 18, True if o['label'] in BOLD else False) if False else f(19)
    w=d.textlength(nm,font=fnt); b=fnt.getbbox(nm); th=b[3]-b[1]; best=None
    for rad in (14,24,36,50,68,90,116,146,180,220,270,330,400):
        for ang in range(0,360,15):
            a=math.radians(ang)
            lx=x+math.cos(a)*(rad+w/2*abs(math.cos(a))); ly=y+math.sin(a)*(rad+th/2*abs(math.sin(a)))
            r=[lx-w/2,ly-th/2,lx+w/2,ly+th/2]
            if r[0]<PL+4 or r[2]>PR-4 or r[1]<PT+4 or r[3]>PB-4: continue
            rr=[r[0]-5,r[1]-4,r[2]+5,r[3]+4]
            if any(ov(rr,q) for q in occ): continue
            # avoid leader line crossing existing label rects (sample)
            bad=False
            if rad>=24:
                for s in range(1,8):
                    sx=x+(lx-x)*s/8; sy=y+(ly-y)*s/8
                    if any(q[0]<sx<q[2] and q[1]<sy<q[3] for q in occ if q[2]-q[0]>40 and q[3]-q[1]<40 and not (abs((q[0]+q[2])/2-x)<1)): bad=True;break
            if not bad and rad>=24:
                for q,qx0,qy0 in pts:
                    if q is o: continue
                    # distance from point to segment (x,y)-(lx,ly)
                    vx,vy=lx-x,ly-y; L=vx*vx+vy*vy
                    tt=max(0,min(1,((qx0-x)*vx+(qy0-y)*vy)/L)) if L else 0
                    dx_=x+vx*tt-qx0; dy_=y+vy*tt-qy0
                    if dx_*dx_+dy_*dy_<11*11: bad=True; break
            if bad: continue
            cost=rad+(abs(ang-0)*0.02)
            if best is None or cost<best[0]: best=(cost,r,rad)
        if best: break
    assert best,("noplace",nm)
    r=best[1]; occ.append([r[0]-5,r[1]-4,r[2]+5,r[3]+4]); lab[o['label']]=(r,best[2],fnt,nm)
for o,x,y in pts:
    r,rad,fnt,nm=lab[o['label']]
    if rad>=24:
        qx=min(max(x,r[0]),r[2]); qy=min(max(y,r[1]),r[3]); d.line([x,y,qx,qy],fill="#a39b8c",width=2)
for o,x,y in pts:
    c=EC[era(o['year'])]
    if o['label'] in ("The Dark Knight","Jaws: The Revenge","Zulu"): d.ellipse([x-16,y-16,x+16,y+16],outline="#111111",width=3)
    d.ellipse([x-R,y-R,x+R,y+R],fill=c,outline="#ffffff",width=2)
for o,x,y in pts:
    r,rad,fnt,nm=lab[o['label']]; b=fnt.getbbox(nm)
    d.text((r[0],r[1]-b[1]),nm,font=fnt,fill="#111111")
# header (NO handle here)
d.text((60,44),"Sir Michael Caine, Critics vs. Fans",font=f(60),fill="#111111")
d.text((62,124),"Rotten Tomatoes Tomatometer (critics) vs. Popcornmeter (audience) for %d of his films, 1964–2023"%len(data),font=f(26,False),fill="#4b5563")
d.text((62,166),"Axes cross at 70%; scale is stretched toward 100% so the crowded top-right stays readable. He died Dec 1, 2026, aged 93.",font=f(22,False),fill="#6b7280")
lx=62; ly=222
for i,n in enumerate(EL):
    d.ellipse([lx,ly+4,lx+18,ly+22],fill=EC[i]); d.text((lx+28,ly),n,font=f(20),fill="#2b3340"); lx+=28+d.textlength(n,font=f(20))+40
d.ellipse([lx-2,ly+1,lx+26,ly+25],outline="#111111",width=3); d.text((lx+38,ly),"Zulu, The Dark Knight, Jaws: The Revenge",font=f(20),fill="#2b3340")
d.text((62,PT-26),"Popcornmeter (audience score)",font=f(16,False),fill="#a39b8c")
d.text((PR-d.textlength("Tomatometer (critics score)",font=f(16,False)),PB+38),"Tomatometer (critics score)",font=f(16,False),fill="#a39b8c")
fn=["Source: Rotten Tomatoes scores for each film page, as of Dec 2, 2026 (films with 15+ critic reviews; Caine's 1964–2023 roles incl. voice and cameo parts).",
    "Spot-checked against Wikipedia's Rotten Tomatoes figures: critic scores within 3 points. Two films with identical scores (90% / 84%) are nudged apart. Death reported by AP, BBC and Deadline, Dec 1, 2026."]
for i,t in enumerate(fn): d.text((48,H-96+i*26),t,font=f(16,False),fill="#8a8175")
watermark(d,W,H,color="#8a8175")
k=52
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out); im.save(D+"cq.png")
