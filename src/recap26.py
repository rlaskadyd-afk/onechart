from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1800; H=1900
im,d=new(W,H)
header(d,"2026 Recap Season Tracker","Who's live, who's coming, who counts you · status as of Dec 1, 2026")
NG="#12934a"; AM="#b45309"; GY="#6b7280"
def wrap(text,f,maxw):
    lines=[];cur=""
    for tok in text.split(" "):
        t=(cur+" "+tok) if cur else tok
        if d.textlength(t,font=f)<=maxw: cur=t; continue
        if cur: lines.append(cur)
        cur=tok
    if cur: lines.append(cur)
    return lines
# glance chips
chips=[("3","LIVE NOW","YouTube · Apple Music · Xbox",NG,"#e8f7ee"),
       ("1","DROPS SOON","Spotify Wrapped",AM,"#fdf3e2"),
       ("1","IN DECEMBER","PlayStation Wrap-Up (date TBA)",BLUE,"#e8f0fc"),
       ("2","NOT ANNOUNCED","Steam Replay · Nintendo",GY,"#f1f2f4")]
cw=(1704-3*20)/4; y=196
for i,(n,t,s,c,bg) in enumerate(chips):
    x=48+i*(cw+20)
    d.rounded_rectangle([x,y,x+cw,y+104],radius=16,fill=bg,outline=c,width=3)
    d.text((x+22,y+10),n,font=F(60),fill=c)
    d.text((x+88,y+16),t,font=F(24),fill=c)
    d.text((x+88,y+54),s,font=F(19,False),fill=INK)
y+=104+30
# columns
cols=[("Recap",220),("2026 status",220),("2025 edition",150),("What it counts",290),("Who gets one",344),("Share card",96),("All-time view",96),("AI-made bit",96),("Interactive",96),("Fan rank",96)]
x0=48; xs=[]; xx=x0
for n,w in cols: xs.append(xx); xx+=w
d.rectangle([x0,y,x0+1704,y+60],fill=HEAD)
for (n,w),x in zip(cols,xs):
    ls=wrap(n,F(18),w-8)
    for j,l in enumerate(ls):
        if w<=100: ct(d,x+w/2,y+(8 if len(ls)>1 else 18)+j*24,l,F(18),INK)
        else: d.text((x+14,y+18),l,font=F(21),fill=INK)
y+=60
Y,N="y","n"
rows=[
("YouTube Recap",("LIVE","Dec 1 · ~1 month",NG,"#e8f7ee"),"Dec 2, 2025",
 "Jan–Nov 2026 watch history: long videos + Shorts on phone, PC and TV, plus downloads",
 "Age 13+, watch history on, 189 regions, 17 languages incl. Korean and Japanese",
 [Y,N,Y,Y,N],RED),
("Apple Music Replay '26",("LIVE","Nov 30",NG,"#e8f7ee"),"Dec 2, 2025",
 "Plays + time listened in Apple Music; monthly Replay, year-end reel and All Time",
 "Apple Music subscribers; no minimum published, you get a notice once you've played enough",
 [Y,Y,N,N,Y],"#fa2d48"),
("Xbox Playback",("LIVE","Nov 12 – Dec 31",NG,"#e8f7ee"),"Was 'Year in Review'",
 "Lifetime Xbox history: first game, total time, most-played game, longest streak",
 "15 countries; 1+ Gamerscore, 1 achievement and 1 minute of play",
 [Y,Y,N,N,N],"#107c10"),
("Spotify Wrapped",("DROPS SOON","Spotify teaser, Nov 30",AM,"#fdf3e2"),"Dec 3, 2025",
 "Jan to mid-Nov listening: minutes, songs, artists, podcasts, audiobooks",
 "30 songs (30+ sec each) and 5 artists; Free and Premium",
 [Y,N,Y,Y,Y],"#1db954"),
("PlayStation Wrap-Up",("IN DECEMBER","Exact date TBA",BLUE,"#e8f0fc"),"Dec 9, 2025 – Jan 8",
 "Hours, top games, genres and trophy milestones on PS4 / PS5",
 "2025 rule: adult account, 10+ hrs on PS4 / PS5, data-sharing consent on",
 [Y,N,N,N,N],"#003791"),
("Steam Replay",("NOT ANNOUNCED","No date yet",GY,"#f1f2f4"),"Dec 16, 2025",
 "2025: online playtime Jan 1 – Dec 14; games only, offline play excluded",
 "Steam login; private games stay hidden; share link or profile showcase",
 [Y,N,N,N,N],"#1b2838"),
("Nintendo Switch Year in Review",("NOT OUT YET","2025 edition is latest",GY,"#f1f2f4"),"Jan 13, 2026",
 "Games played on Switch and Switch 2, with a view of your whole history",
 "Switch / Switch 2 players; pick your favorite game of the year",
 [Y,Y,N,N,N],"#e60012"),
]
rh=[]
for r in rows:
    fL=F(20,False); mx=max(len(wrap(r[3],fL,cols[3][1]-24)),len(wrap(r[4],fL,cols[4][1]-24)))
    rh.append(max(112,mx*27+26))
for ri,r in enumerate(rows):
    h=rh[ri]
    if ri%2==0: d.rectangle([x0,y,x0+1704,y+h],fill="#f6f8fb")
    d.line([x0,y+h,x0+1704,y+h],fill=LINE,width=1)
    name,(st,sub,sc,sbg),y25,cnt,who,chk,col=r
    d.rounded_rectangle([x0+8,y+12,x0+16,y+h-12],radius=4,fill=col)
    nl=wrap(name,F(24),cols[0][1]-40)
    for j,l in enumerate(nl): d.text((x0+28,y+(h-len(nl)*30)/2+j*30),l,font=F(24),fill=INK)
    # status pill
    px=xs[1]+12; pw=cols[1][1]-24
    d.rounded_rectangle([px,y+h/2-38,px+pw,y+h/2-6],radius=16,fill=sbg,outline=sc,width=2)
    ct(d,px+pw/2,y+h/2-34,st,F(19),sc)
    sl=wrap(sub,F(17,False),pw)
    for j,l in enumerate(sl): ct(d,px+pw/2,y+h/2+2+j*22,l,F(17,False),SUB)
    yl=wrap(y25,F(20),cols[2][1]-20)
    for j,l in enumerate(yl): d.text((xs[2]+12,y+(h-len(yl)*27)/2+j*27),l,font=F(20),fill=INK)
    for k,(t,xk) in enumerate(((cnt,3),(who,4))):
        ls=wrap(t,F(20,False),cols[xk][1]-24)
        for j,l in enumerate(ls): d.text((xs[xk]+12,y+(h-len(ls)*27)/2+j*27),l,font=F(20,False),fill=INK)
    for k,v in enumerate(chk):
        cx=xs[5+k]+cols[5+k][1]/2; cy=y+h/2
        if v==Y:
            d.ellipse([cx-17,cy-17,cx+17,cy+17],fill="#e8f7ee",outline=NG,width=2)
            d.line([cx-8,cy+1,cx-2,cy+8,cx+9,cy-7],fill=NG,width=4,joint="curve")
        else:
            d.line([cx-8,cy,cx+8,cy],fill="#c3c8d1",width=3)
    y+=h
y+=18
d.text((48,y),"Check = stated on the platform's official page. Dash = not stated, not claimed. Dates are launch days; recaps run for weeks.",font=F(19,False),fill=SUB)
y+=44
nt=["Sources (checked Dec 1, 2026): YouTube Help, 'Find & share your YouTube Recap' (2026) and YouTube Blog (Dec 2, 2025); Apple Newsroom (Nov 30, 2026), Apple Support, TechCrunch (Dec 2, 2025);",
"Xbox Wire (Nov 12, 2026); Spotify Newsroom (Dec 3, 2025) and Spotify's Nov 30, 2026 'drops soon' post via TechRadar; PlayStation.Blog (Dec 9, 2025) and playstation.com; Neowin / @Steam (Dec 16, 2025); Nintendo and Nintendo Life (Jan 2026)."]
nn=[]
for t in nt: nn+=wrap(t,F(17,False),1704)
for i,t in enumerate(nn): d.text((48,y+i*25),t,font=F(17,False),fill=GY)
Hh=int(y+len(nn)*25+80)
im=im.crop((0,0,W,Hh)); d=ImageDraw.Draw(im); watermark(d,W,Hh)
k=44
while os.path.exists(f"{ROOT}/infographic-{k}.png"): k+=1
out=f"{ROOT}/infographic-{k}.png"; assert not os.path.exists(out)
im.save(out); print(out,im.size); im.save(str(ROOT / "quad/rv1.png"))
