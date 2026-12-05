from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import pandas as pd, subprocess, sys
D=str(ROOT / "src/yen_data/")
d=pd.read_csv(D+'eurofxref-hist.csv',index_col=0,parse_dates=True).sort_index()
d=d.dropna(axis=1,how='all').apply(pd.to_numeric,errors='coerce')
u=d.div(d['USD'],axis=0); u['EUR']=1/d['USD']; u=u.drop(columns=['USD'])
u=u.loc['2020-12-01':].dropna(axis=1,how='any')
s5=u.loc['2021-01-04']; sY=u.loc['2025-12-31']; e=u.iloc[-1]; last=u.index[-1]
ch5=(s5/e-1)*100; chY=(sY/e-1)*100
names={'TRY':'Turkish lira','JPY':'Japanese yen','PHP':'Philippine peso','NZD':'New Zealand dollar','IDR':'Indonesian rupiah','INR':'Indian rupee','SEK':'Swedish krona','RON':'Romanian leu','KRW':'Korean won','ZAR':'South African rand','AUD':'Australian dollar','NOK':'Norwegian krone','HUF':'Hungarian forint','THB':'Thai baht','DKK':'Danish krone','EUR':'Euro','CAD':'Canadian dollar','PLN':'Polish zloty','BRL':'Brazilian real','CZK':'Czech koruna','GBP':'British pound','MYR':'Malaysian ringgit','CNY':'Chinese yuan','ILS':'Israeli shekel','HKD':'Hong Kong dollar','ISK':'Icelandic krona','MXN':'Mexican peso','SGD':'Singapore dollar','CHF':'Swiss franc'}
order=ch5.sort_values().index.tolist()
ytd_rank=chY.sort_values(ascending=False)
print('YTD best',ytd_rank.head(3).round(1).to_dict(),'n',len(order))
# sparkline monthly avg JPY
m=u['JPY'].resample('ME').mean()
lo,hi=95,178; SW,SH=470,128
def px(i): return 10+i*(SW-20)/(len(m)-1)
def py(v): return SH-8-(v-lo)/(hi-lo)*(SH-16)
pts=' '.join(f'{px(i):.1f},{py(v):.1f}' for i,v in enumerate(m.values))
area=f'10,{SH-8} '+pts+f' {px(len(m)-1):.1f},{SH-8}'
peak=u['JPY'].loc['2026-07'].max(); pk_i=list(m.index).index(pd.Timestamp('2026-07-31'))
yrs=''.join(f'<text x="{px(list(m.index).index(pd.Timestamp(f"{y}-01-31"))):.1f}" y="{SH+14}" class="yr">{y}</text>' for y in range(2021,2027))
spark=f'''<svg width="{SW}" height="{SH+20}" viewBox="0 0 {SW} {SH+20}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d3302f" stop-opacity=".22"/><stop offset="1" stop-color="#d3302f" stop-opacity="0"/></linearGradient></defs>
<line x1="10" x2="{SW-10}" y1="{py(150):.1f}" y2="{py(150):.1f}" stroke="#e5e7eb" stroke-dasharray="3 4"/>
<text x="12" y="{py(150)-4:.1f}" class="gl">¥150</text>
<line x1="10" x2="{SW-10}" y1="{py(110):.1f}" y2="{py(110):.1f}" stroke="#e5e7eb" stroke-dasharray="3 4"/>
<text x="12" y="{py(110)-4:.1f}" class="gl">¥110</text>
<polygon points="{area}" fill="url(#g)"/><polyline points="{pts}" fill="none" stroke="#d3302f" stroke-width="2.6" stroke-linejoin="round"/>
<circle cx="{px(pk_i):.1f}" cy="{py(m.iloc[pk_i]):.1f}" r="4.5" fill="#d3302f"/>
<text x="{px(pk_i)-8:.1f}" y="{py(m.iloc[pk_i])-10:.1f}" class="pk" text-anchor="end">Jul 2026 high ¥{peak:.1f}</text>
{yrs}</svg>'''
AX0,AX1=-40,10; BW=330
def bx(v): return (max(v,AX0)-AX0)/(AX1-AX0)*BW
zero=bx(0)
rows=''
for i,c in enumerate(order,1):
    v=ch5[c]; y=chY[c]
    cls='jp' if c=='JPY' else ('kr' if c=='KRW' else '')
    col='#d3302f' if c=='JPY' else ('#1b62d6' if c=='KRW' else ('#e7a3a0' if v<0 else '#7cc39a'))
    x0,x1=(bx(v),zero) if v<0 else (zero,bx(v))
    brk=''
    if v<AX0:
        brk=f'<span class="brk" style="left:{x0+4}px">//</span>'
    lab_left = v<0
    labx = (x0-6) if v<0 else (x1+6)
    lab=f'<span class="val {"neg" if v<0 else "pos"}" style="{"right:"+str(BW-labx)+"px" if lab_left else "left:"+str(labx)+"px"}">{v:+.1f}%</span>'
    if v<AX0: lab=f'<span class="val neg" style="left:{x0+22}px;color:#fff;font-weight:800">{v:+.1f}%</span>'
    yc='up' if y>0 else 'dn'
    star=' ★' if c==ytd_rank.index[0] else ''
    rows+=f'''<div class="row {cls}"><span class="rk">{i}</span><span class="cd">{c}</span><span class="nm">{names[c]}</span>
<span class="bar"><span class="z" style="left:{zero}px"></span><span class="b" style="left:{x0}px;width:{x1-x0}px;background:{col}"></span>{brk}{lab}</span>
<span class="ytd {yc}">{y:+.1f}%{star}</span></div>'''
ticks=''.join(f'<span class="tk" style="left:{bx(t)}px">{t:+d}%</span>' if t else f'<span class="tk" style="left:{bx(t)}px">0</span>' for t in range(-40,11,10))
jp5=ch5['JPY']; kr5=ch5['KRW']; krY=chY['KRW']
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1420px;background:#fff;font-family:Inter,"Helvetica Neue",Arial,"Noto Sans",sans-serif;color:#111827;position:relative}}
.h1{{position:absolute;left:56px;top:44px;font-size:46px;font-weight:800;letter-spacing:-1.2px;line-height:1.08;width:980px}}
.h1 em{{font-style:normal;color:#d3302f}}
.sub{{position:absolute;left:58px;top:152px;font-size:20px;color:#4b5563;width:960px;line-height:1.4}}
.hero{{position:absolute;left:56px;top:222px;width:968px;height:176px;border-radius:18px;background:#fbf4f3;display:flex;align-items:center;padding:0 22px 0 30px}}
.hl{{width:440px}}
.k{{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#9b2c2c;text-transform:uppercase}}
.big{{display:flex;align-items:baseline;gap:14px;margin-top:8px}}
.big b{{font-size:60px;font-weight:800;letter-spacing:-2px}}
.big .from{{color:#9ca3af}} .big .to{{color:#d3302f}} .arr{{font-size:34px;color:#9ca3af}}
.cap{{font-size:16px;color:#4b5563;margin-top:6px}}
.yr{{font-size:12px;fill:#6b7280;text-anchor:middle}} .gl{{font-size:11px;fill:#9ca3af}} .pk{{font-size:13px;font-weight:700;fill:#d3302f}}
.colh{{position:absolute;top:422px;left:56px;width:968px;height:40px;font-size:13px;font-weight:700;color:#6b7280;letter-spacing:.8px;text-transform:uppercase}}
.colh span{{position:absolute;top:2px}}
.tks{{position:absolute;left:276px;top:24px;width:330px;height:14px}}
.tk{{position:absolute;transform:translateX(-50%);font-size:11px;font-weight:600;letter-spacing:0;color:#9ca3af;text-transform:none}}
.list{{position:absolute;top:466px;left:56px;width:968px}}
.row{{height:29px;display:flex;align-items:center;position:relative;border-bottom:1px solid #f1f3f6;font-size:16px}}
.row.jp{{background:#fdecea;border-radius:8px;border-bottom-color:transparent;height:33px}}
.row.kr{{background:#e9f0fd;border-radius:8px;border-bottom-color:transparent;height:33px}}
.rk{{width:34px;text-align:right;color:#9ca3af;font-size:13px;font-weight:600;padding-right:10px}}
.cd{{width:52px;font-weight:800;font-size:15px;letter-spacing:.3px}}
.nm{{width:190px;color:#374151}}
.jp .nm,.jp .cd{{color:#b42318;font-weight:800}} .kr .nm,.kr .cd{{color:#1b4fb0;font-weight:800}}
.bar{{position:relative;width:330px;height:100%}}
.z{{position:absolute;top:0;bottom:0;width:1.5px;background:#9ca3af}}
.b{{position:absolute;top:7px;height:15px;border-radius:3px}}
.jp .b,.kr .b{{top:8px;height:17px}}
.brk{{position:absolute;top:2px;font-size:19px;font-weight:900;color:#fff;letter-spacing:-4px}}
.val{{position:absolute;top:5px;font-size:13.5px;font-weight:700;white-space:nowrap}}
.val.neg{{color:#6b7280}} .val.pos{{color:#128a43}}
.jp .val{{color:#b42318;font-weight:800}} .kr .val{{color:#1b4fb0;font-weight:800}}
.ytd{{margin-left:14px;width:86px;text-align:right;font-size:14px;font-weight:700;font-variant-numeric:tabular-nums}}
.ytd.up{{color:#128a43}} .ytd.dn{{color:#9ca3af}}
.kr .ytd{{color:#1b4fb0;font-weight:800}}
.note{{position:absolute;font-size:15px;line-height:1.4;border-radius:12px;padding:12px 15px;width:236px}}
.n1{{background:#fff;border:2px solid #d3302f;color:#7a1d16}}
.n2{{background:#fff;border:2px solid #1b62d6;color:#173d85}}
.note b{{font-weight:800}}
.wm{{position:absolute;right:48px;bottom:30px;font-size:18px;font-weight:600;color:#6b7280}}
.foot{{position:absolute;left:56px;bottom:30px;width:800px;font-size:13px;color:#6b7280;line-height:1.45}}
</style></head><body>
<div class="h1">Since 2021, the yen has lost <em>{abs(jp5):.0f}%</em><br>against the dollar</div>
<div class="sub">Change in value vs the US dollar, Jan 4 2021 → {last:%b} {last.day}, {last.year}, for 29 currencies with daily ECB reference rates. Only the Turkish lira did worse.</div>
<div class="hero"><div class="hl"><div class="k">What $1 buys</div>
<div class="big"><b class="from">¥{s5["JPY"]:.0f}</b><span class="arr">→</span><b class="to">¥{e["JPY"]:.0f}</b></div>
<div class="cap">Jan 2021 → {last:%b} {last.day}, {last.year} &nbsp;·&nbsp; {(e["JPY"]/s5["JPY"]-1)*100:.0f}% more yen per dollar</div></div>
<div>{spark}</div></div>
<div class="colh"><span style="left:0">#</span><span style="left:34px">Currency</span><span style="left:276px">Value vs $ since Jan 2021</span><span style="left:600px;width:90px;text-align:right">2026 YTD</span>
<div class="tks">{ticks}</div></div>
<div class="list">{rows}</div>
<div class="note n2" style="left:788px;top:{466+29*6}px">Korea's won is down {abs(kr5):.0f}% since 2021, but it's the <b>best performer of 2026</b>: {krY:+.1f}% YTD.</div>
<div class="note n1" style="left:788px;top:{466+29*1}px"><b>¥{e["JPY"]:.0f} per dollar</b> is close to July's weakest point (¥{peak:.1f}). For comparison, the euro lost {abs(ch5["EUR"]):.0f}%.</div>
<div class="note" style="left:788px;top:{466+29*24}px;background:#fff;border:2px solid #128a43;color:#0f5132">Only <b>4 of 29</b> gained on the dollar since 2021: the Swiss franc, Singapore dollar, Mexican peso and Icelandic krona.</div>
<div class="foot">Sources: European Central Bank euro reference rates (USD crosses computed), cross-checked with US Federal Reserve H.10 via FRED (to Nov 23, 2026). % = change in each currency's value in US dollars. YTD vs Dec 31, 2025. Lira bar truncated.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
open(str(ROOT / "work-yen/yen5y.html"),'w').write(html)
out=sys.argv[1]
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1080,1420","--virtual-time-budget=3000",f"--screenshot={out}",(ROOT / "work-yen/yen5y.html").as_uri()],check=True,capture_output=True)
from PIL import Image
im=Image.open(out); print(im.size)
