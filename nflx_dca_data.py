from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
import json, datetime as dt
def load():
    d=json.load(open(str(ROOT / "nflx_data/yahoo_daily.json")))['chart']['result'][0]
    off=d['meta']['gmtoffset']
    ds=[dt.datetime.fromtimestamp(t+off,dt.timezone.utc).date() for t in d['timestamp']]
    adj=d['indicators']['adjclose'][0]['adjclose']
    rows=[(a,b) for a,b in zip(ds,adj) if b is not None and a>=dt.date(2016,1,1)]
    first={}
    for a,b in rows:
        first.setdefault((a.year,a.month),(a,b))
    months=sorted(first)
    sim=[];inv=0;sh=0
    for (y,m) in months:
        dd,p=first[(y,m)]
        inv+=15;sh+=15/p
        sim.append(dict(ym=(y,m),date=dd,price=p,invested=inv,shares=sh,value=sh*p))
    last_d,last_p=rows[-1]
    return sim,(last_d,last_p)
if __name__=='__main__':
    sim,(ld,lp)=load()
    print(len(sim),sim[0],sim[-1],ld,lp)
    for s in sim:
        s['pnl']=s['value']-s['invested']
    mn=min(sim,key=lambda s:s['value']/s['invested']);print('min mult',mn)
    mp=min(sim,key=lambda s:s['price']);print('min price',mp)
    pk=max(sim,key=lambda s:s['price']);print('peak price',pk)
    for s in sim:
        if s['ym'][1] in (1,4,7,10) and 2021<=s['ym'][0]<=2022 or s['ym'][0] in(2024,) and s['ym'][1] in (1,6,12): print(s['date'],round(s['price'],2),s['invested'],round(s['value'],2),round(s['value']/s['invested'],3))
    fv=sim[-1]['shares']*lp
    print('final mark',fv,fv-1980,fv/1980,sim[-1]['shares'])
    # first month value > invested after 2022
    for y in (2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026):
        s=[x for x in sim if x['ym']==(y,12)][0];print(y,'Dec',round(s['value']),s['invested'],round(s['value']/s['invested'],2))
