from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[2])))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))

import json,re,collections,subprocess,sys,os
OUT=sys.argv[1]
W0=json.load(open(str(ROOT / "src/heisman-qb/winners.json")))
def grp(p):
    p=p.split('/')[0]
    return 'QB' if p=='QB' else 'RB' if p in('HB','RB','FB') else 'REC' if p in('End','WR') else 'DEF'
for w in W0:
    w['g']=grp(w['pos']); w['school']=re.sub(r'\s*\(\d+\)','',w['school']).strip()
    n=re.sub(r'[\*†‡]','',w['name']).replace('“Doc” ','').replace('"Doc" ','').strip(); w['full']=n
    parts=n.split(); suf=parts[-1] in('II','III','Jr.')
    w['last']=' '.join(parts[-2:]) if suf else parts[-1]
cnt=collections.Counter(w['last'] for w in W0)
for w in W0:
    if cnt[w['last']]>1: w['last']=w['full'].split()[0][0]+'. '+w['last']
BY={int(w['year']):w for w in W0}
COL={'QB':('#1F4FD8','#E8EEFD','QB'),'RB':('#D97A00','#FDF1E1','RB'),'REC':('#0E9488','#E1F5F2','WR'),'DEF':('#7C3AED','#F0E9FD','DB')}
def posl(w):
    p=w['pos']
    return {'HB':'HB','RB':'RB','FB':'FB','QB':'QB','End':'END','WR':'WR','CB':'CB'}.get(p.split('/')[0],p.split('/')[0]) + ('+' if '/' in p else '')
Wd,H=1200,1500
rows=''
for d in range(1930,2030,10):
    s=[BY[y] for y in range(d,d+10) if y in BY]; c=collections.Counter(w['g'] for w in s)
    bar=''.join(f"<i style='flex:{c[g]};background:{COL[g][0]}'></i>" for g in('QB','RB','REC','DEF') if c[g])
    lab=f"<div class='dl'><b>{d}s</b><span>QB {c['QB']} of {len(s)}</span><div class='mb'>{bar}</div></div>"
    tiles=''
    for y in range(d,d+10):
        if y in BY:
            w=BY[y]; fg,bg,_=COL[w['g']]
            hl=' hl' if y in(2015,) else ''
            tiles+=f"<div class='tl{hl}' style='background:{bg};border-color:{fg}33'><div class='tr'><span class='y'>{y}</span><span class='p' style='background:{fg}'>{posl(w)}</span></div><div class='n'>{w['last']}</div><div class='s'>{w['school']}</div></div>"
        elif y==2026:
            tiles+="<div class='tl ghost'><div class='tr'><span class='y'>2026</span><span class='p' style='background:#1C1C22'>?</span></div><div class='n' style='font-size:11.5px'>WR J. Smith</div><div class='s'>vs. QB Dampier</div></div>"
        else:
            tiles+="<div class='tl empty'></div>"
    rows+=f"<div class='row'>{lab}{tiles}</div>"
def era(lo,hi):
    s=[w for w in W0 if lo<=int(w['year'])<=hi]; c=collections.Counter(w['g'] for w in s); return s,c
s1,c1=era(1935,1999); s2,c2=era(2000,2025)
def ebar(s,c,label):
    segs=''.join(f"<div style='flex:{c[g]};background:{COL[g][0]}'>{c[g] if c[g]>=3 else ''}</div>" for g in('QB','RB','REC','DEF') if c[g])
    return f"<div class='er'><div class='el'>{label}<span>{len(s)} winners</span></div><div class='eb'>{segs}</div></div>"
css=f"""
@font-face{{font-family:Oswald;src:url('file:///usr/share/fonts/truetype/sand-box/google/Oswald/Oswald-VariableFont_wght.ttf');font-weight:200 700}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Regular.otf').as_uri()}');font-weight:400}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-SemiBold.otf').as_uri()}');font-weight:600}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Bold.otf').as_uri()}');font-weight:700}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-ExtraBold.otf').as_uri()}');font-weight:800}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Black.otf').as_uri()}');font-weight:900}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{Wd}px;height:{H}px;background:#F6F3EC;font-family:Pret,sans-serif;color:#1C1C22;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.wrap{{padding:38px 40px 0}}
.kick{{font-size:14.5px;letter-spacing:1.8px;color:#1F4FD8;font-weight:800}}
h1{{font-size:47px;line-height:1.06;font-weight:900;letter-spacing:-1.3px;margin-top:6px}}
h1 em{{font-style:normal;color:#D97A00}} h1 b{{color:#1F4FD8}}
.sub{{font-size:17px;color:#4A4A55;margin-top:10px;line-height:1.42}}
.kp{{display:flex;gap:12px;margin-top:16px}}
.k{{flex:1;background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:10px 14px}}
.k .v{{font-family:Oswald;font-size:30px;font-weight:700;line-height:1.05}}
.k .t{{font-size:12.5px;color:#55555F;line-height:1.3;margin-top:3px}}
.leg{{display:flex;gap:18px;margin:16px 0 8px;font-size:13px;font-weight:700;color:#3A3A44;align-items:center}}
.leg i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.leg .note{{margin-left:auto;font-weight:600;color:#77777F;font-size:12px}}
.row{{display:flex;gap:5px;margin-bottom:5px}}
.dl{{width:96px;flex:none;display:flex;flex-direction:column;justify-content:center;padding-right:6px}}
.dl b{{font-family:Oswald;font-size:19px;font-weight:700;line-height:1}} .dl span{{font-size:11px;color:#66666F;font-weight:700;margin-top:3px}}
.mb{{display:flex;height:5px;border-radius:3px;overflow:hidden;margin-top:4px;width:84px;gap:1px}}
.tl{{flex:1;height:86px;border:1.5px solid;border-radius:8px;padding:5px 6px;min-width:0}}
.tl.empty{{border:1.5px dashed #DDD6C8;background:transparent}}
.tl.ghost{{border:2px dashed #1C1C22;background:#fff}}
.tr{{display:flex;justify-content:space-between;align-items:center}}
.y{{font-family:Oswald;font-size:13px;font-weight:600;color:#55555F}}
.p{{font-size:9.5px;font-weight:800;color:#fff;border-radius:4px;padding:1px 4px;letter-spacing:.3px}}
.n{{font-size:15px;font-weight:800;margin-top:10px;white-space:nowrap;overflow:hidden;letter-spacing:-.2px}}
.s{{font-size:11.5px;color:#5A5A64;white-space:nowrap;overflow:hidden;margin-top:1px}}
.bot{{display:flex;gap:14px;margin-top:14px}}
.card{{background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:13px 16px}}
.card h3{{font-size:15px;font-weight:800;margin-bottom:9px}}
.er{{display:flex;align-items:center;gap:10px;margin-bottom:8px}}
.el{{width:92px;font-family:Oswald;font-size:17px;font-weight:700;line-height:1.05}} .el span{{display:block;font-family:Pret;font-size:11px;color:#66666F;font-weight:600}}
.eb{{flex:1;display:flex;height:30px;border-radius:6px;overflow:hidden;gap:2px}}
.eb div{{color:#fff;font-family:Oswald;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center}}
.tw li{{font-size:13.5px;line-height:1.42;margin-left:16px;margin-bottom:4px;color:#2A2A33}}
.src{{position:absolute;left:40px;right:180px;bottom:22px;font-size:11px;color:#8A8578;line-height:1.45}}
.wm{{position:absolute;right:40px;bottom:22px;font-size:12.6px;color:#A8A294;font-weight:600}}
"""
body=f"""<div class='wrap'>
<div class='kick'>THE HEISMAN TROPHY · ALL 91 WINNERS, 1935–2025</div>
<h1>The Heisman Used to Be a <em>Running Back</em> Award.<br>Now It's a <b>Quarterback</b> Award.</h1>
<div class='sub'>Running backs won 41 of the first 65 Heismans. Since 2000, quarterbacks have won 21 of 26, and no running back has won since 2015.</div>
<div class='kp'>
<div class='k'><div class='v' style='color:#D97A00'>41 of 65</div><div class='t'>won by running backs (HB/RB/FB), 1935–1999</div></div>
<div class='k'><div class='v' style='color:#1F4FD8'>21 of 26</div><div class='t'>won by quarterbacks since 2000 (81%)</div></div>
<div class='k'><div class='v' style='color:#1F4FD8'>9 of 10</div><div class='t'>QB winners in the 2010s, the most of any decade</div></div>
<div class='k'><div class='v'>10 yrs</div><div class='t'>since the last RB winner (Derrick Henry, Alabama, 2015)</div></div>
</div>
<div class='leg'><span><i style='background:#1F4FD8'></i>Quarterback</span><span><i style='background:#D97A00'></i>Running back (HB/RB/FB)</span><span><i style='background:#0E9488'></i>Receiver (End/WR)</span><span><i style='background:#7C3AED'></i>Defensive back</span><span class='note'>“+” = also listed at a 2nd position</span></div>
{rows}
<div class='bot'>
<div class='card' style='flex:1.1'><h3>Same trophy, two different eras</h3>
{ebar(s1,c1,'1935–1999')}{ebar(s2,c2,'2000–2025')}
<div style='font-size:12px;color:#66666F;margin-top:2px'>Blue = QB · orange = RB · teal = receiver · purple = DB</div></div>
<div class='card tw' style='flex:1'><h3>The 2026 twist (ceremony Saturday, Dec 12)</h3><ul>
<li>A win for Ohio State WR <b>Jeremiah Smith</b> would be only the 7th for a receiver or end (8th counting two-way CB/WR Travis Hunter), and give Ohio State its 8th, tying USC for the most.</li>
<li>A win for QB <b>Devon Dampier</b> would be Utah's first Heisman ever.</li></ul></div>
</div></div>
<div class='src'>Positions as listed by Wikipedia's “List of Heisman Trophy winners”; winners cross-checked with Heisman.com Winners Archive. Archie Griffin (Ohio State) won twice (1974–75). Reggie Bush's 2005 trophy was reinstated in 2024. 2026: finalists named Dec 7, presentation Dec 12 (RallyFuel, FreshCalendars); Maxwell Award finalists Smith & Dampier per ESPN Press Room, Nov 24, 2026.</div>
<div class='wm'>@n3wyork_kim</div>"""
html=f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
hp=str(ROOT / "src/heisman-qb/card_en.html"); open(hp,'w',encoding='utf-8').write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={Wd},{H}","--virtual-time-budget=4000",f"--screenshot={OUT}","file://"+hp],check=True,capture_output=True)
print(OUT, collections.Counter(w['g'] for w in W0))
