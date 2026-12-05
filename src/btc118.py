from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import subprocess,sys
sys.path.insert(0,'.')
from data import out,P,tc,tv
notes={
"Strategy":"Paid $64.3B in total. BTC must rally +66% to break even.",
"Metaplanet":"Avg ¥15.56M a coin. Now says it may sell up to 15%.",
"SpaceX":"$661M cost revealed in its IPO filing. Still ahead.",
"Coinbase":"The exchange's own stack: $1.26B in, now in the red.",
"Tesla":"Sold ~75% in 2022. The 11,509 it kept are still green.",
"Block":"Jack Dorsey's slow stack. One of only 3 above water.",
"GD Culture Group":"Paid $116.7K a coin. Tied for deepest red.",
"Boyaa Interactive":"HK-listed card-game maker. Added 152 in Sep at ~$75.9K.",
"OranjeBTC":"LatAm's biggest corporate stack. Cost ~$101-103K.",
"Capital B":"France's BTC treasury: €87,746 avg vs €41,881 now.",
"The Smarter Web Co.":"Even its £49,991 dip-buy on Nov 17 is now red.",
"DDC Enterprise":"A food brand with 2,899 BTC on the balance sheet.",
"Microcloud Hologram":"A hologram company. The loss is not an illusion.",
"Nexon":"The MapleStory maker's $100M bet from 2021.",
"ZOOZ Power":"Israeli flywheel maker paid $116.5K. Tied for worst.",
"Ming Shing Group":"HK construction contractor, $89,250 avg.",
"Aker":"Norway's Aker: the red row closest to breakeven.",
"Méliuz":"Brazil's cashback app. No cashback on this one.",
}
def fm(c,ccy):
    if ccy=='JPY': return f"¥{c/1e6:.2f}M"
    if ccy=='EUR': return f"€{c:,.0f}"
    if ccy=='GBP': return f"£{c:,.0f}"
    if c>=1000: return f"${c/1000:.1f}K" if c%1000 else f"${c/1000:.0f}K"
def pnl(v):
    s='+' if v>=0 else '−'
    v=abs(v)
    return f"{s}${v/1e9:.2f}B" if v>=1e9 else f"{s}${v/1e6:.0f}M"
LO,HI=-70,40
BW=372
def x(p): return (p-LO)/(HI-LO)*BW
x0=x(0)
rows_html=[]
for i,(n,cc,t,b,c,ccy,cusd,pct) in enumerate(out,1):
    p=pct*100; up=p>=0
    col='#1E9E5A' if up else '#D93A3A'
    left=x0 if up else x(p); w=abs(x(p)-x0)
    lbl=f"{'+' if up else '−'}{abs(p):.0f}%"
    pl=pnl(b*(P['USD']-cusd))
    lab_style=f"right:{BW-x0+8}px;text-align:right" if up else f"left:{x0+8}px"
    usd = f"<span class='eq'>≈${cusd/1000:.1f}K</span>" if ccy!='USD' else ''
    if n=='OranjeBTC': cost="~$102K"
    else: cost=fm(c,ccy)
    hold=f"{b:,}" if n!='Boyaa Interactive' else f"≈{b:,}"
    rows_html.append(f"""<div class="row{' hero' if i==1 else ''}">
<div class="rk">{i}</div>
<div class="co"><div class="nm">{n}<span class="cc">{cc}</span><span class="tk">{t}</span></div><div class="nt">{notes[n]}</div></div>
<div class="num">{hold}</div>
<div class="num cost">{cost}{usd}</div>
<div class="bars"><div class="bar" style="left:{left:.1f}px;width:{w:.1f}px;background:{col}"></div>
<div class="pl" style="{lab_style}"><b style="color:{col}">{lbl}</b> <span>{pl}</span></div></div>
</div>""")
ticks=''.join(f'<div class="tick" style="left:{x(v):.1f}px">{("+" if v>0 else ("−" if v<0 else ""))}{abs(v)}%</div>' for v in (-60,-40,-20,0,20,40))
grid=''.join(f'<div class="gl" style="left:{x(v):.1f}px"></div>' for v in (-60,-40,-20,20,40))
under=sum(r[7]<0 for r in out)
html=f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#F6F3EC;font-family:'Inter',sans-serif;color:#1C1C22;position:relative;overflow:hidden}}
.wrap{{padding:40px 46px 0 46px}}
.kick{{font-family:'Oswald',sans-serif;font-size:18px;letter-spacing:2.6px;color:#F7931A;font-weight:600}}
h1{{font-family:'Oswald',sans-serif;font-size:54px;line-height:1.0;font-weight:700;margin-top:6px;letter-spacing:-.4px;text-transform:uppercase}}
h1 em{{font-style:normal;color:#D93A3A}}
.sub{{font-size:18px;color:#55555F;margin-top:10px;line-height:1.35}}
.sub b{{color:#1C1C22}}
.chips{{display:flex;gap:12px;margin-top:14px}}
.chip{{flex:1;background:#fff;border-radius:12px;padding:10px 14px;border:1px solid #E4DFD3}}
.chip .v{{font-family:'Oswald',sans-serif;font-size:30px;font-weight:700;line-height:1}}
.chip .t{{font-size:13px;color:#55555F;margin-top:4px;line-height:1.25}}
.grid{{display:grid;grid-template-columns:26px 352px 86px 104px {BW}px;column-gap:12px;align-items:center}}
.head{{font-size:11.5px;letter-spacing:1.3px;color:#8B8778;font-weight:700;margin-top:16px;padding:0 0 5px;border-bottom:2px solid #1C1C22;text-transform:uppercase}}
.head .r{{text-align:right}}
.axis{{position:relative;height:16px}}
.tick{{position:absolute;transform:translateX(-50%);font-size:11px;color:#8B8778;font-weight:600;letter-spacing:0}}
.tbl{{position:relative}}
.row{{display:grid;grid-template-columns:26px 352px 86px 104px {BW}px;column-gap:12px;align-items:center;height:44.5px;border-bottom:1px solid #E2DCCF}}
.row.hero{{background:#FFF4F2}}
.rk{{font-family:'Oswald',sans-serif;font-size:16px;color:#8B8778;text-align:right}}
.nm{{font-size:16.5px;font-weight:700;display:flex;align-items:center;white-space:nowrap;line-height:1.1}}
.cc{{font-size:10.5px;font-weight:700;color:#fff;background:#4A4A55;border-radius:3px;padding:1px 4px;margin-left:7px;letter-spacing:.4px}}
.tk{{font-size:10.5px;font-weight:600;color:#8B8778;margin-left:6px;letter-spacing:.5px}}
.nt{{font-size:12.2px;color:#6A665B;margin-top:2px;white-space:nowrap}}
.num{{font-family:'Oswald',sans-serif;font-size:17px;text-align:right;font-weight:500;white-space:nowrap}}
.cost{{line-height:1.05}}
.eq{{display:block;font-family:'Inter',sans-serif;font-size:10.5px;color:#8B8778;font-weight:600}}
.bars{{position:relative;height:44.5px}}
.bar{{position:absolute;top:12px;height:20px;border-radius:3px}}
.pl{{position:absolute;top:12px;line-height:20px;font-size:12px;color:#6A665B;white-space:nowrap;font-weight:600}}
.pl b{{font-family:'Oswald',sans-serif;font-size:16px;font-weight:700}}
.zero{{position:absolute;top:0;bottom:0;width:2px;background:#1C1C22}}
.gl{{position:absolute;top:0;bottom:0;width:1px;background:#E2DCCF}}
.overlay{{position:absolute;top:0;bottom:0;left:{26+352+86+104+48}px;width:{BW}px;pointer-events:none}}
.be{{position:absolute;top:-19px;transform:translateX(-50%);font-size:10.5px;font-weight:800;letter-spacing:1px;color:#1C1C22;background:#F6F3EC;padding:0 4px;white-space:nowrap}}
.legend{{display:flex;gap:18px;font-size:12.5px;font-weight:600;color:#3A3A44;margin-top:9px;align-items:center}}
.legend i{{width:12px;height:12px;border-radius:2px;display:inline-block;margin-right:6px;vertical-align:-1px}}
.foot{{position:absolute;left:46px;right:46px;bottom:24px;font-size:11.2px;color:#7A766A;line-height:1.42}}
.foot b{{color:#55555F}}
.wm{{position:absolute;right:20px;bottom:7px;font-size:12.6px;color:#A7A293}}
</style></head><body><div class="wrap">
<div class="kick">BITCOIN TREASURY CHECK · BTC $45,359 · DEC 5, 2026, 00:22 UTC</div>
<h1>At $45K, <em>{under} of the 18</em> biggest<br>Bitcoin treasuries are underwater</h1>
<div class="sub">The 18 largest public BTC holders that disclose what they paid per coin. Only three are still green: <b>two Elon Musk companies and Jack Dorsey's Block.</b></div>
<div class="chips">
<div class="chip"><div class="v" style="color:#D93A3A">{under} / 18</div><div class="t">below their average cost at $45,359</div></div>
<div class="chip"><div class="v" style="color:#D93A3A">−${(tc-tv)/1e9:.1f}B</div><div class="t">combined paper loss: {sum(r[3] for r in out)/1000:.0f}K BTC that cost ${tc/1e9:.1f}B</div></div>
<div class="chip"><div class="v">+66%</div><div class="t">rally Strategy needs to get back to its $75,424 average</div></div>
</div>
<div class="grid head"><div>#</div><div>Company · country · ticker</div><div class="r">BTC held</div><div class="r">Avg cost</div><div class="axis">{ticks}</div></div>
<div class="tbl">
<div class="overlay">{grid}<div class="zero" style="left:{x0-1:.1f}px"></div></div>
{''.join(rows_html)}
</div>
<div class="legend"><span><i style="background:#1E9E5A"></i>Above water (price > avg cost)</span><span><i style="background:#D93A3A"></i>Underwater</span><span><i style="background:#1C1C22;width:3px"></i>Breakeven (0%)</span><span style="color:#8B8778">Label: gain/loss % · paper P&amp;L in USD</span></div>
</div>
<div class="foot"><b>Not shown:</b> Twenty One (43,935 BTC), Strive (43,452) and Bitcoin Standard Treasury (30,021) don't disclose a company-wide cost basis; Bullish, Galaxy, Trump Media, Gemini and BitGo have conflicting or unverified data; miners (MARA, Hut 8, CleanSpark, American Bitcoin, Riot) are excluded because mined coins have no purchase price.
<b>Method:</b> gain/loss = BTC price in the company's reporting currency ÷ disclosed average cost − 1 (Metaplanet ¥, Capital B €, Smarter Web £; ≈USD at CoinGecko cross rates). Excludes fees, taxes and debt. OranjeBTC cost is ~$100.6K–103.2K across trackers (midpoint shown); Boyaa holdings are approximate. Holdings as of each company's latest disclosure.
<b>Sources:</b> CoinGecko BTC price (Coinbase spot $45,345); Strategy 8-K Nov 30; Metaplanet notice Oct 5; SpaceX S-1 &amp; Tesla 10-Q via Electrek; Capital B (Nov 10) &amp; Smarter Web (Nov 17) releases; bitcointreasuries.net; CoinGecko Treasuries; CorpStacking; OneSafe.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>"""
open('chart.html','w').write(html)
o=sys.argv[1] if len(sys.argv)>1 else 'draft.png'
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1080,1350","--virtual-time-budget=3000",f"--screenshot={o}",(ROOT / "work-btc-treasury/chart.html").as_uri()],check=True,capture_output=True)
print('ok',o)
