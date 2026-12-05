from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import re,sys
sys.path.append(str(ROOT / "src"))
import xl
from xl import F, INK, SUB, MUTE, LINE
sys.path.append(str(ROOT / "research/brk"))
from collections import defaultdict
def agg(p):
    x=open(p).read(); x=re.sub(r'<(/?)\w+:',r'<\1',x)
    v=defaultdict(float); s=defaultdict(float)
    for t in re.findall(r'<infoTable>(.*?)</infoTable>',x,re.S):
        g=lambda k: re.search(rf'<{k}>(.*?)</{k}>',t,re.S).group(1).strip()
        k=g('cusip')[:6]; v[k]+=float(g('value')); s[k]+=float(re.search(r'<sshPrnamt>(.*?)</sshPrnamt>',t).group(1))
    return v,s
v3,s3=agg(str(ROOT / "research/brk/q3.xml")); v2,s2=agg(str(ROOT / "research/brk/q2.xml"))
tot=sum(v3.values())
META={'037833':('AAPL','Apple','#111827'),'025816':('AXP','American Express','#1f6fb5'),'02079K':('GOOGL','Alphabet','#4285f4'),
'191216':('KO','Coca-Cola','#e41e2b'),'060505':('BAC','Bank of America','#c8102e'),'166764':('CVX','Chevron','#0054a4'),
'674599':('OXY','Occidental','#d0312d'),'615369':('MCO','Moody\'s','#00539b'),'H1467J':('CB','Chubb','#1d1d1b'),
'500754':('KHC','Kraft Heinz','#2a4d9b'),'247361':('DAL','Delta Air Lines','#9b1631'),'23918K':('DVA','DaVita','#e57200'),
'829933':('SIRI','SiriusXM','#0000eb'),'526057':('LEN','Lennar','#0f3c78'),'501044':('KR','Kroger','#21409a'),
'92343E':('VRSN','VeriSign','#2a7de1'),'530909':('LL','Liberty Live','#5b6770'),'02005N':('ALLY','Ally Financial','#650360'),
'650111':('NYT','NY Times','#222222'),'T19377':('BSp','Bending Spoons','#7c3aed')}
rank=sorted(v3,key=lambda k:-v3[k])[:20]
assert all(k in META for k in rank), [k for k in rank if k not in META]
def chg(k):
    p=s2.get(k,0)
    if not p: return ('NEW','#1b62d6')
    c=100*(s3[k]-p)/p
    if abs(c)<0.05: return ('held','#9ca3af')
    return ((f'+{c:.0f}% shares' if c>0 else f'{c:.0f}% shares'), '#128a43' if c>0 else '#d3302f')
top5=sum(v3[k] for k in rank[:5])/tot*100
print('tot',tot,'top5',top5,'n',len(v3))
W,H=1080,1350
im,d=xl.new(W,H)
d.rectangle((0,0,W,H),fill='#fffdf8')
d.text((48,34),"What Buffett's Berkshire owns right now",font=F(46),fill=INK)
d.text((50,98),"Top 20 US stock holdings by value, as of Sep 30, 2026 (latest 13F filing)",font=F(22,False),fill=SUB)
d.text((50,132),f"${tot/1e9:.0f}B across {len(v3)} stocks   ·   top 5 = {top5:.0f}% of it",font=F(22),fill='#a8620a')
bands=[("No. 1",f"${v3[rank[0]]/1e9:.0f}B",rank[0:1],210,('#fde68a','#fef3c7')),
       ("2 – 5","$24B+",rank[1:5],215,('#fbcfe8','#fdf2f8')),
       ("6 – 10","$7B+",rank[5:10],215,('#bfdbfe','#eff6ff')),
       ("11 – 20","$0.6B+",rank[10:20],390,('#bbf7d0','#f0fdf4'))]
y=180; LX=48; LW=190; RX=LX+LW+16; RW=W-48-RX
for lab,th,ks,hh,(c0,c1) in bands:
    # gradient band on left
    for i in range(LW):
        t=i/LW; a=tuple(int(int(c0[j:j+2],16)*(1-t)+int(c1[j:j+2],16)*t) for j in (1,3,5))
        d.line((LX+i,y,LX+i,y+hh-10),fill=a)
    d.rectangle((LX,y,LX+LW,y+hh-10),outline='#e5e7eb',width=1)
    d.text((LX+22,y+(hh-10)/2-34),lab,font=F(36),fill=INK)
    d.text((LX+24,y+(hh-10)/2+14),th,font=F(20,False),fill=SUB)
    d.rounded_rectangle((RX,y,RX+RW,y+hh-10),radius=16,fill='white',outline='#e5e7eb',width=1)
    per=5; rows=[ks[i:i+per] for i in range(0,len(ks),per)]
    rh=(hh-10)/len(rows)
    for ri,row in enumerate(rows):
        cw=RW/len(row) if len(ks)>1 else RW
        for ci,k in enumerate(row):
            tk,nm,col=META[k]; r_=rank.index(k)+1
            cx=RX+cw*(ci+.5); cy=y+ri*rh
            big=len(ks)==1
            R=56 if big else 36
            ccy=cy+(18+R if not big else rh/2-20)
            if big: cx=RX+150
            d.ellipse((cx-R,ccy-R,cx+R,ccy+R),fill=col)
            tf=F(30 if big else (22 if len(tk)<=3 else 17))
            w=d.textlength(tk,font=tf); d.text((cx-w/2,ccy-tf.size*0.62),tk,font=tf,fill='white')
            cl,cc=chg(k)
            val=f"${v3[k]/1e9:.1f}B · {100*v3[k]/tot:.1f}%"
            if big:
                tx=cx+R+30
                d.text((tx,ccy-62),f"#1  {nm}",font=F(34),fill=INK)
                d.text((tx,ccy-14),val,font=F(28),fill='#a8620a')
                d.text((tx,ccy+30),f"{cl}  ·  {int(s3[k]/1e6)}M shares, a quarter of the portfolio",font=F(19,False),fill=cc if cl!='held' else SUB)
            else:
                ty=ccy+R+8
                xl.ct(d,cx,ty,f"#{r_} {nm}",F(16 if len(nm)<14 else 14),INK)
                xl.ct(d,cx,ty+24,val,F(15),'#a8620a')
                xl.ct(d,cx,ty+46,cl,F(14,False),cc)
    y+=hh
fy=y+8
xl.notes(d,["Value = market value at quarter end. Share change vs. Jun 30, 2026. 13F covers US-listed stocks only",
 "(not Berkshire's Japanese trading-house stakes or wholly owned businesses).",
 "Source: SEC EDGAR, Berkshire Hathaway Form 13F-HR filed Nov 16, 2026 and Aug 14, 2026."],fy,size=16,gap=26,color=MUTE)
xl.watermark(d,W,H)
im.save(sys.argv[1]); print('saved',sys.argv[1], 'end y',fy+78)
