from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[2])))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))

import json,sys,subprocess,re,html as H
OUT=sys.argv[1]; LANG=sys.argv[2]; TODAY=sys.argv[3] if len(sys.argv)>3 else ''
M=json.load(open(str(ROOT / "src/che-liv/matches.json")))
if TODAY:
    hg,ag=map(int,TODAY.split('-'))
    M.append({'season':'2026–27','date':'5 December 2026','home':'CHE','hg':hg,'ag':ag,'hs':'','as':'','iso':'2026-12-05','r':'C' if hg>ag else 'L' if ag>hg else 'D'})
C,D,L=[sum(1 for m in M if m['r']==k) for k in 'CDL']
N=len(M)
gc=sum(m['hg'] if m['home']=='CHE' else m['ag'] for m in M); gl=sum(m['ag'] if m['home']=='CHE' else m['hg'] for m in M)
path=[];d=0
for m in M:
    d+= 1 if m['r']=='L' else -1 if m['r']=='C' else 0; path.append(d)
sb=[m for m in M if m['home']=='CHE']; an=[m for m in M if m['home']=='LIV']
sbC=sum(m['r']=='C' for m in sb); sbD=sum(m['r']=='D' for m in sb); sbL=sum(m['r']=='L' for m in sb)
anL=sum(m['r']=='L' for m in an); anD=sum(m['r']=='D' for m in an); anC=sum(m['r']=='C' for m in an)
away=sbL+anC
JA=LANG=='ja'
T={
'kick':('チェルシー vs リバプール · プレミアリーグ全%d試合（1992–2026）'%N) if JA else ('CHELSEA vs LIVERPOOL · EVERY PREMIER LEAGUE MEETING, 1992–2026 (%d GAMES)'%N),
'h1':('34年、%d試合。<br>なのに差は<em>たった%d勝</em>。'%(N,abs(L-C))) if JA else ('34 Years. %d Games.<br>Separated by <em>%d Win%s</em>.'%(N,abs(L-C),'' if abs(L-C)==1 else 's')),
'sub':('通算成績はリバプール%d勝・引き分け%d・チェルシー%d勝。勝利数の差は34年間で一度も4を超えたことがない。'%(L,D,C)) if JA else ('Liverpool %d wins, %d draws, Chelsea %d wins. In 34 years the gap has never been bigger than 4, and the lead has changed hands 4 times.'%(L,D,C)),
}
def k(v,t,col='#1C1C22'): return f"<div class='k'><div class='v' style='color:{col}'>{v}</div><div class='t'>{t}</div></div>"
kp=''.join([
 k(L,'リバプールの勝利' if JA else 'Liverpool wins','#C8102E'),
 k(D,'引き分け（うち0–0が5試合）' if JA else 'draws (5 of them 0–0)','#6B6B75'),
 k(C,'チェルシーの勝利' if JA else 'Chelsea wins','#034694'),
 k(f"{gl}–{gc}",'総得点（リバプール–チェルシー）' if JA else 'total goals, Liverpool–Chelsea'),
 k(f"{away} / {N}",'アウェー側の勝利はわずか%d%%'%round(away*100/N) if JA else 'won by the away team (%d%%)'%round(away*100/N)),
])
def tile(m,venue):
    if m is None: return "<div class='mt none'></div>"
    if m.get('pending'): return f"<div class='mt pend'><span class='vn'>{venue}</span><span class='sc'>{'本日' if JA else 'TODAY'}</span></div>"
    cls={'C':'c','L':'l','D':'d'}[m['r']]
    h='CHE' if m['home']=='CHE' else 'LIV'; a='LIV' if h=='CHE' else 'CHE'
    star=' new' if m['iso']=='2026-12-05' else ''
    return f"<div class='mt {cls}{star}'><span class='vn'>{venue}</span><span class='sc'><small>{h}</small> {m['hg']}–{m['ag']} <small>{a}</small></span></div>"
seasons=[]
for y in range(1992,2027):
    s=f"{y}–{str(y+1)[2:]}"
    def f(lst):
        for m in lst:
            if m['season'].replace('-','–').startswith(str(y)): return m
        return None
    a=f(sb); b=f(an)
    if y==2026 and a is None: a={'pending':1}
    seasons.append((s,a,b))
cards=''
for s,a,b in seasons:
    cards+=f"<div class='card'><div class='sn'>{s}</div>{tile(a,'SB')}{tile(b,'ANF') if b else ('<div class=\"mt none\"><span class=\"vn\">ANF</span><span class=\"sc tbd\">'+('2027年5月' if JA else 'May 2027')+'</span></div>' if s=='2026–27' else '')}</div>"
# running tally svg
Wc,Hc=1120,290; x0,x1=40,Wc-20; yz=Hc/2-6; sc=30
pts=[(x0,yz)]+[(x0+(i+1)*(x1-x0)/N, yz-p*sc) for i,p in enumerate(path)]
poly=' '.join(f"{x:.1f},{y:.1f}" for x,y in pts)
area_l=f"M{x0},{yz} "+' '.join(f"L{x:.1f},{min(y,yz):.1f}" for x,y in pts)+f" L{x1},{yz} Z"
area_c=f"M{x0},{yz} "+' '.join(f"L{x:.1f},{max(y,yz):.1f}" for x,y in pts)+f" L{x1},{yz} Z"
grid=''.join(f"<line x1='{x0}' x2='{x1}' y1='{yz-g*sc}' y2='{yz-g*sc}' stroke='#E4DED2' stroke-width='1'/><text x='{x0-8}' y='{yz-g*sc+4}' text-anchor='end' font-size='11' fill='#8A8A92'>{abs(g)}</text>" for g in range(-4,5) if g)
yrs=''
seen=set()
for i,m in enumerate(M):
    yy=int(m['iso'][:4])
    if yy%4==0 and yy not in seen:
        seen.add(yy); x=x0+(i+1)*(x1-x0)/N; yrs+=f"<line x1='{x:.0f}' x2='{x:.0f}' y1='{Hc-24}' y2='{Hc-18}' stroke='#B5B0A6'/><text x='{x:.0f}' y='{Hc-5}' text-anchor='middle' font-size='11.5' fill='#8A8A92'>{yy}</text>"
def ann(i,txt,dy,anchor='middle'):
    x,y=pts[i]; return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='4' fill='#1C1C22'/><text x='{x:.1f}' y='{y+dy:.1f}' text-anchor='{anchor}' font-size='12.5' font-weight='700' fill='#1C1C22'>{txt}</text>"
iL=max(range(N),key=lambda i:path[i])+1; iC=min(range(N),key=lambda i:path[i])+1
top=[i+1 for i,p in enumerate(path) if p==max(path)]; bot=[i+1 for i,p in enumerate(path) if p==min(path)]
anns=''.join(f"<circle cx='{pts[i][0]:.1f}' cy='{pts[i][1]:.1f}' r='4' fill='#C8102E'/>" for i in top)+''.join(f"<circle cx='{pts[i][0]:.1f}' cy='{pts[i][1]:.1f}' r='4' fill='#034694'/>" for i in bot)
yt=', '.join(M[i-1]['iso'][:4] for i in top); yb=', '.join(M[i-1]['iso'][:4] for i in bot)
anns+=f"<text x='{pts[top[0]][0]+10:.1f}' y='{pts[top[0]][1]-8:.1f}' font-size='12.5' font-weight='700' fill='#C8102E'>{'リバプール最大 +%d（%s）'%(max(path),yt) if JA else 'Liverpool max +%d (%s)'%(max(path),yt)}</text>"
anns+=f"<text x='{pts[bot[0]][0]+10:.1f}' y='{pts[bot[0]][1]+4:.1f}' text-anchor='start' font-size='12.5' font-weight='700' fill='#034694'>{'チェルシー最大 +%d（%s）'%(-min(path),yb) if JA else 'Chelsea max +%d (%s)'%(-min(path),yb)}</text>"
svg=f"<svg width='{Wc}' height='{Hc}' viewBox='0 0 {Wc} {Hc}' font-family='Pret'><path d='{area_l}' fill='#C8102E22'/><path d='{area_c}' fill='#03469422'/>{grid}<line x1='{x0}' x2='{x1}' y1='{yz}' y2='{yz}' stroke='#9A9AA2' stroke-width='1.2'/><polyline points='{poly}' fill='none' stroke='#1C1C22' stroke-width='2.4' stroke-linejoin='round'/>{anns}{yrs}<text x='{pts[31][0]:.0f}' y='22' text-anchor='middle' font-size='12.5' font-weight='800' fill='#C8102E'>{'↑ リバプールが勝ち越し' if JA else '↑ LIVERPOOL AHEAD'}</text><text x='{pts[60][0]:.0f}' y='{yz+4*sc-4}' text-anchor='middle' font-size='12.5' font-weight='800' fill='#034694'>{'↓ チェルシーが勝ち越し' if JA else '↓ CHELSEA AHEAD'}</text></svg>"
lastL=[m for m in sb if m['r']=='L'][-1]
fact=[
 (('スタンフォード・ブリッジ' if JA else 'At Stamford Bridge'), (f"チェルシー {sbC}勝 {sbD}分 {sbL}敗。リバプールの最後の勝利は2020年9月20日（マネ2得点、0–2）。" if JA else f"Chelsea {sbC}W {sbD}D {sbL}L. Liverpool's last win there: Sep 20, 2020 (Mané x2, 0–2).")),
 (('アンフィールド' if JA else 'At Anfield'), (f"リバプール {anL}勝 {anD}分 {anC}敗。1992–98年はリバプールがホーム6連勝。" if JA else f"Liverpool {anL}W {anD}D {anC}L. Liverpool won the first 6 at home, 1992–98.")),
 (('最大スコア' if JA else 'Wildest games'), ('リバプール 5–1（1996年）、5–3（2020年）、チェルシーはアンフィールドで4–1（2005年）、ホームで4–0（2001年）。' if JA else 'Liverpool 5–1 (1996) and 5–3 (2020); Chelsea 4–1 at Anfield (2005) and 4–0 at home (2001).')),
]
facts=''.join(f"<div class='fc'><h4>{a}</h4><p>{b}</p></div>" for a,b in fact)
FONT_JA="@font-face{font-family:Pret;src:local('Noto Sans CJK JP');font-weight:400 900}" if JA else ''
css=f"""
@font-face{{font-family:Oswald;src:url('file:///usr/share/fonts/truetype/sand-box/google/Oswald/Oswald-VariableFont_wght.ttf');font-weight:200 700}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Regular.otf').as_uri()}');font-weight:400}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-SemiBold.otf').as_uri()}');font-weight:600}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Bold.otf').as_uri()}');font-weight:700}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-ExtraBold.otf').as_uri()}');font-weight:800}}
@font-face{{font-family:Pret;src:url('{(_FONTS / 'Pretendard-Black.otf').as_uri()}');font-weight:900}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:1350px;background:#F6F3EC;font-family:{'"Noto Sans CJK JP",' if JA else ''}Pret,sans-serif;color:#1C1C22;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.wrap{{padding:36px 40px 0}}
.kick{{font-size:14px;letter-spacing:{'0.5' if JA else '1.8'}px;color:#C8102E;font-weight:800}}
h1{{font-size:{'50' if JA else '54'}px;line-height:1.08;font-weight:900;letter-spacing:{'-0.5' if JA else '-1.4'}px;margin-top:6px}}
h1 em{{font-style:normal;color:#034694}}
.sub{{font-size:17px;color:#4A4A55;margin-top:10px;line-height:1.45}}
.kp{{display:flex;gap:10px;margin-top:16px}}
.k{{flex:1;background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:9px 13px}}
.k .v{{font-family:Oswald;font-size:30px;font-weight:700;line-height:1.05}}
.k .t{{font-size:{'12' if JA else '12.5'}px;white-space:nowrap;color:#55555F;line-height:1.3;margin-top:3px}}
.leg{{display:flex;gap:16px;margin:16px 0 8px;font-size:13px;font-weight:700;color:#3A3A44;align-items:center}}
.leg i{{display:inline-block;width:13px;height:13px;border-radius:3px;margin-right:6px;vertical-align:-2px}}
.leg .note{{margin-left:auto;font-weight:600;color:#77777F;font-size:12px}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:7px}}
.card{{background:#fff;border:1px solid #E4DED2;border-radius:9px;padding:6px 7px 7px}}
.sn{{font-family:Oswald;font-size:14px;font-weight:600;color:#3A3A44;margin-bottom:4px}}
.mt{{display:flex;align-items:center;justify-content:space-between;border-radius:5px;padding:3px 7px;height:24px;margin-top:3px;font-size:13.5px}}
.mt .vn{{font-size:10px;font-weight:800;opacity:.75;letter-spacing:.5px}}
.mt .sc{{font-family:Oswald;font-weight:600;font-size:15px}} .mt small{{font-size:10.5px;font-weight:500;opacity:.85}}
.mt.c{{background:#034694;color:#fff}} .mt.l{{background:#C8102E;color:#fff}} .mt.d{{background:#DCD8CF;color:#2A2A33}}
.mt.pend{{background:#fff;border:1.5px dashed #1C1C22}} .mt.none{{background:#F1EEE7;color:#8A8A92}} .tbd{{font-size:12px!important}}
.mt.new{{outline:2.5px solid #F2B705;outline-offset:1px}}
.h3{{font-size:19px;font-weight:800;margin:18px 0 2px}} .h3 span{{font-size:13px;font-weight:600;color:#77777F;margin-left:8px}}
.chart{{background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:6px 0 0}}
.facts{{display:flex;gap:10px;margin-top:12px}}
.fc{{flex:1;background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:10px 13px}}
.fc h4{{font-size:14px;font-weight:800;margin-bottom:3px}} .fc p{{font-size:13px;line-height:1.4;color:#3A3A44}}
.src{{position:absolute;left:40px;right:180px;bottom:16px;font-size:11px;color:#8A8A92;line-height:1.4}}
.wm{{position:absolute;right:22px;bottom:14px;font-size:12.6px;color:#A9A49A;font-weight:600}}
"""
src=('出典：Wikipedia「Chelsea F.C.–Liverpool F.C. rivalry」プレミアリーグ全試合結果表、FootballMatchStats（2000/01以降52試合 18–16–18で照合）、Sports Mole（直近20試合）。プレミアリーグのみ（カップ戦除く）。' if JA else 'Sources: Wikipedia, “Chelsea F.C.–Liverpool F.C. rivalry” (every Premier League result); cross-checked with FootballMatchStats (52 meetings since 2000/01: 18–16–18) and Sports Mole (last 20 meetings). Premier League only, cups excluded.')+(' 2026年12月5日の試合を含む。' if JA and TODAY else ' Includes Dec 5, 2026.' if TODAY else '')
leg=(f"<span><i style='background:#C8102E'></i>{'リバプール勝利' if JA else 'Liverpool win'}</span><span><i style='background:#034694'></i>{'チェルシー勝利' if JA else 'Chelsea win'}</span><span><i style='background:#DCD8CF'></i>{'引き分け' if JA else 'Draw'}</span><span class='note'>{'SB＝スタンフォード・ブリッジ（チェルシーのホーム）· ANF＝アンフィールド（リバプールのホーム）' if JA else 'SB = Stamford Bridge (Chelsea home) · ANF = Anfield (Liverpool home)'}</span>")
body=f"""<div class='wrap'><div class='kick'>{T['kick']}</div><h1>{T['h1']}</h1><div class='sub'>{T['sub']}</div>
<div class='kp'>{kp}</div><div class='leg'>{leg}</div><div class='grid'>{cards}</div>
<div class='h3'>{'通算の勝ち越し数の推移' if JA else 'The running score'}<span>{'リバプールの勝利数 − チェルシーの勝利数（試合ごと）' if JA else 'Liverpool wins minus Chelsea wins, after every game'}</span></div>
<div class='chart'>{svg}</div><div class='facts'>{facts}</div></div>
<div class='src'>{src}</div><div class='wm'>@n3wyork_kim</div>"""
html=f"<!doctype html><html lang='{LANG}'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
hp=f'{ROOT}/src/che-liv/card_{LANG}.html'; open(hp,'w',encoding='utf-8').write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,1350","--virtual-time-budget=4000",f"--screenshot={OUT}","file://"+hp],check=True,capture_output=True)
print(OUT,N,C,D,L,gc,gl,away,path[-1])
