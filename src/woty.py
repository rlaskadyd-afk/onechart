from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys; sys.path.insert(0,str(ROOT / "src"))
from xl import *
W=1640; H=1710
im,d=new(W,H)
header(d,"Every Word of the Year, 2015–2026","5 big English dictionaries · 12 years · as of Dec 1, 2026")
TH={"AI":("#6d28d9","#efe8fd","AI & machines"),
    "NET":("#be185d","#fde7f1","Internet & slang"),
    "SOC":("#1d4ed8","#e7eefc","Society & truth"),
    "HEALTH":("#0f766e","#e2f5f2","Pandemic & health"),
    "ECO":("#4d7c0f","#eef6e2","Climate & planet"),
    "NONE":("#6b7280","#f1f2f4","No pick / pending")}
cols=["Oxford","Collins","Cambridge","Merriam-Webster","Dictionary.com"]
data={
2026:[("slopaganda","AI"),("mogging","NET"),("human","AI"),("due mid-Dec","NONE"),("maxxing","NET")],
2025:[("rage bait","NET"),("vibe coding","AI"),("parasocial","NET"),("slop","AI"),("6-7","NET")],
2024:[("brain rot","NET"),("brat","NET"),("manifest","NET"),("polarization","SOC"),("demure","NET")],
2023:[("rizz","NET"),("AI","AI"),("hallucinate","AI"),("authentic","SOC"),("hallucinate","AI")],
2022:[("goblin mode","NET"),("permacrisis","SOC"),("homer","NET"),("gaslighting","SOC"),("woman","SOC")],
2021:[("vax","HEALTH"),("NFT","NET"),("perseverance","HEALTH"),("vaccine","HEALTH"),("allyship","SOC")],
2020:[("no single word","NONE"),("lockdown","HEALTH"),("quarantine","HEALTH"),("pandemic","HEALTH"),("pandemic","HEALTH")],
2019:[("climate emergency","ECO"),("climate strike","ECO"),("upcycling","ECO"),("they","SOC"),("existential","SOC")],
2018:[("toxic","SOC"),("single-use","ECO"),("nomophobia","NET"),("justice","SOC"),("misinformation","SOC")],
2017:[("youthquake","SOC"),("fake news","SOC"),("populism","SOC"),("feminism","SOC"),("complicit","SOC")],
2016:[("post-truth","SOC"),("Brexit","SOC"),("paranoid","SOC"),("surreal","SOC"),("xenophobia","SOC")],
2015:[("Tears of Joy emoji","NET"),("binge-watch","NET"),("austerity","SOC"),("-ism","SOC"),("identity","SOC")],
}
# legend
y=168; x=60
for k in ["AI","NET","SOC","HEALTH","ECO","NONE"]:
    c,bg,lab=TH[k]; f=F(20)
    w=d.textlength(lab,font=f)+56
    d.rounded_rectangle([x,y,x+w,y+40],radius=20,fill=bg)
    d.ellipse([x+14,y+13,x+28,y+27],fill=c)
    d.text((x+38,y+7),lab,font=f,fill=c); x+=w+14
# table
x0=40; yw=120; cw=270; aw=90
y=236
d.rounded_rectangle([x0,y,x0+yw+5*cw+aw,y+58],radius=12,fill=HEAD)
ct(d,x0+yw/2,y+15,"Year",F(22),INK)
for i,n in enumerate(cols): ct(d,x0+yw+i*cw+cw/2,y+15,n,F(22),INK)
ct(d,x0+yw+5*cw+aw/2,y+15,"AI",F(22),TH["AI"][0])
y+=68; rh=94
aicount=0
for r,yr in enumerate(sorted(data,reverse=True)):
    if r%2==0: d.rectangle([x0,y,x0+yw+5*cw+aw,y+rh],fill="#fafbfd")
    ct(d,x0+yw/2,y+rh/2-20,str(yr),F(32),INK if yr!=2026 else RED)
    nai=0
    for i,(wd,k) in enumerate(data[yr]):
        c,bg,_=TH[k]
        cx0=x0+yw+i*cw+10; cx1=cx0+cw-20; cy0=y+12; cy1=y+rh-12
        if wd=="due mid-Dec":
            d.rounded_rectangle([cx0,cy0,cx1,cy1],radius=16,fill="#ffffff",outline="#b8bec8",width=2)
            ct(d,(cx0+cx1)/2,cy0+19,"not announced yet",F(20,False),MUTE); 
        else:
            d.rounded_rectangle([cx0,cy0,cx1,cy1],radius=16,fill=bg)
            s=30
            while d.textlength(wd,font=F(s))>cw-44: s-=1
            ct(d,(cx0+cx1)/2,(cy0+cy1)/2-s*0.72,wd,F(s),c if k!="NONE" else MUTE)
        if k=="AI": nai+=1
    aicount+=nai
    ax=x0+yw+5*cw+aw/2
    if nai:
        for j in range(nai):
            dx=ax-(nai-1)*13+j*26
            d.ellipse([dx-10,y+rh/2-10,dx+10,y+rh/2+10],fill=TH["AI"][0])
    else:
        ct(d,ax,y+rh/2-14,"–",F(22,False),"#c5cad3")
    d.line([x0,y+rh,x0+yw+5*cw+aw,y+rh],fill="#eceff4",width=1)
    y+=rh
# insight strip
y+=26
d.rounded_rectangle([40,y,W-40,y+108],radius=18,fill="#f7f4fe",outline=TH["AI"][0],width=3)
d.text((70,y+16),f"{aicount} AI picks since 2023 — zero before that.",font=F(34),fill=TH["AI"][0])
d.text((70,y+62),"2016–17 was all about truth & society. 2020–21 was the pandemic. Now it's AI vs. Gen Z slang.",font=F(22,False),fill=INK)
y+=108+24
notes(d,["Sources: Oxford University Press, Collins, Cambridge University Press & Assessment, Merriam-Webster, Dictionary.com official announcements;",
         "cross-checked with Wikipedia 'Word of the year' + AP/Time 2026 coverage. Merriam-Webster 2026 pick not yet announced (Dec 1, 2026). Theme colors are our grouping."],y,x=48,size=17,gap=26,color=MUTE)
watermark(d,W,H)
im.save(sys.argv[1]); print(aicount, y)

