from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[2])))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))
import os, sys, subprocess
from collections import defaultdict, Counter
from data import F
from chips import LABELS

lang = sys.argv[1]; OUT = sys.argv[2]
W, H = 1200, 1500
Y0, Y1 = 1985, 2026
NOW = 2026

ORDER = ["mario","kart","zelda","poke","smash","ac","ff","dq","sf","re","mh","gta","tekken"]
GRP = {"mario":"nin","kart":"nin","zelda":"nin","poke":"nin","smash":"nin","ac":"nin","ff":"sqx","dq":"sqx","sf":"cap","re":"cap","mh":"cap","gta":"rock","tekken":"bn"}
COL = {"nin":("#E4002B","#FCE6E8","#B0001F","#F3B9C0"),"sqx":("#1E8A4C","#E2F4E9","#146B38","#B5DFC6"),
       "cap":("#1F5FBF","#E4EEFC","#164A98","#B7CFF2"),"rock":("#D98200","#FFF0D2","#8F5600","#F2D190"),
       "bn":("#7440B0","#EFE5F9","#59308A","#D3BEEB")}

T = {
 "en": dict(kick="GAMER AGE DECODER", h1="Which Games Were Out When You Turned 12?",
   sub="<b>156 main-series games from 13 big franchises</b>, by release year. Find the year you turned 12, count what you played, then reply with your score.",
   how=["1  Find the year you turned 12","2  Count the chips you've played","3  Reply with your score"],
   k1v="156", k1t="games · 13 franchises · 1985–2026",
   k2v="5.2 vs 3.3", k2t="avg. games out per year, 2001–09 vs every other year in this set",
   k3v="7", k3t="most in one year: 2001, 2002, 2004, 2008, 2009 (now age 37, 36, 34, 30, 29)",
   yr="Year out", age="Age now", cnt="Games",
   names=dict(mario="Super Mario",kart="Mario Kart",zelda="Zelda",poke="Pokémon",smash="Smash Bros.",ac="Animal Crossing",ff="Final Fantasy",dq="Dragon Quest",sf="Street Fighter",re="Resident Evil",mh="Monster Hunter",gta="GTA",tekken="Tekken"),
   gen=dict(x="GEN X",m="MILLENNIALS",z="GEN Z",a="ALPHA"),
   cap_series="series total", cap_top="top game",
   tops=dict(mario="series (all Mario)",kart="MK8 Deluxe",zelda="Breath of the Wild",poke="series",smash="Ultimate",ac="New Horizons",ff="series",dq="series",sf="series",re="series",mh="series",gta="series",tekken="series"),
   lg_series="Bold number = series total", lg_top="Outlined = best-selling single game",
   foot="Age = 12 + (2026 − year), approximate. Chips = first release (usually Japan); numbered/main-series entries, plus remakes Wikipedia lists as main (RE, Zelda). Units in millions: publisher counts, Nintendo/Capcom 9/30/2026, Square Enix Sep–Oct 2026, Take-Two Nov 2026 (GTA ~480M, before GTA VI's launch sales), Pokémon Co. 3/31/2026, Bandai Namco FACT BOOK 2025, Mario via Wikipedia franchise list. Zelda, Smash, AC, Kart: Nintendo-reported Switch sales.",
   src="Sources: Wikipedia series + game pages; Nintendo IR; Capcom IR; Square Enix; Take-Two; The Pokémon Company; Bandai Namco; Pew Research (generation cut-offs by birth year).",
   font="Pretendard,'Noto Sans CJK KR',sans-serif", lc="en"),
 "ko": dict(kick="게임 나이 해독기", h1="열두 살 때 어떤 게임이 나왔을까?",
   sub="<b>대표 시리즈 13개, 156개 게임</b>을 출시 연도별로 모았다. 내가 열두 살이던 해를 찾아 해본 게임을 세어 보고, 점수를 댓글로 남겨 보자.",
   how=["1  내가 열두 살이던 해 찾기","2  해본 게임 칩 세기","3  점수를 댓글로"],
   k1v="156", k1t="개 게임 · 13개 시리즈 · 1985–2026",
   k2v="5.2 vs 3.3", k2t="연평균 출시 수, 2001–09년 vs 이 표의 나머지 해",
   k3v="7", k3t="한 해 최다: 2001·2002·2004·2008·2009년 (지금 37·36·34·30·29세)",
   yr="출시 연도", age="지금 나이", cnt="출시 수",
   names=dict(mario="슈퍼 마리오",kart="마리오 카트",zelda="젤다의 전설",poke="포켓몬스터",smash="스매시 브라더스",ac="동물의 숲",ff="파이널 판타지",dq="드래곤 퀘스트",sf="스트리트 파이터",re="바이오하자드",mh="몬스터 헌터",gta="GTA",tekken="철권"),
   gen=dict(x="X세대",m="밀레니얼",z="Z세대",a="알파"),
   cap_series="시리즈 합계", cap_top="최다 판매작",
   tops=dict(mario="시리즈(마리오 전체)",kart="MK8 디럭스",zelda="브레스 오브 더 와일드",poke="시리즈",smash="얼티밋",ac="뉴 호라이즌즈",ff="시리즈",dq="시리즈",sf="시리즈",re="시리즈",mh="시리즈",gta="시리즈",tekken="시리즈"),
   lg_series="굵은 숫자 = 시리즈 누적 판매량", lg_top="테두리 숫자 = 가장 많이 팔린 단일 게임",
   foot="나이 = 12 + (2026 − 출시 연도), 대략치. 칩은 최초 출시(대개 일본) 기준이며 번호 시리즈·본편 위주, 위키백과가 본편으로 분류한 리메이크(바이오하자드·젤다)는 포함. 판매량은 퍼블리셔 발표 기준(단위: 백만): 닌텐도·캡콤 2026.9.30, 스퀘어 에닉스 2026.9~10, 테이크투 2026.11(GTA 약 480M, GTA VI 출시 판매 반영 전), 포켓몬 컴퍼니 2026.3.31, 반다이 남코 FACT BOOK 2025, 마리오는 위키백과 프랜차이즈 목록. 젤다·스매시·동물의 숲·마리오 카트는 닌텐도 발표 스위치 판매량.",
   src="출처: 위키백과 시리즈·게임 문서, Nintendo IR, Capcom IR, Square Enix, Take-Two, The Pokémon Company, Bandai Namco, Pew Research(세대 구분: 출생 연도).",
   font="Pretendard,'Noto Sans CJK KR',sans-serif", lc="ko"),
 "ja": dict(kick="ゲーム年齢デコーダー", h1="12歳のとき、どのゲームが出ていた？",
   sub="<b>人気シリーズ13本・156タイトル</b>を発売年順にまとめました。12歳だった年を探して、遊んだゲームを数え、スコアをリプライで教えてください。",
   how=["1  12歳だった年を探す","2  遊んだチップを数える","3  スコアをリプライ"],
   k1v="156", k1t="タイトル · 13シリーズ · 1985–2026",
   k2v="5.2 vs 3.3", k2t="年平均の発売数: 2001–09年 vs この表のそれ以外の年",
   k3v="7", k3t="1年で最多: 2001・2002・2004・2008・2009年 (今の年齢 37・36・34・30・29歳)",
   yr="発売年", age="今の年齢", cnt="本数",
   names=dict(mario="スーパー<br>マリオ",kart="マリオ<br>カート",zelda="ゼルダの<br>伝説",poke="ポケモン",smash="スマブラ",ac="どうぶつの<br>森",ff="ファイナル<br>ファンタジー",dq="ドラゴン<br>クエスト",sf="ストリート<br>ファイター",re="バイオ<br>ハザード",mh="モンスター<br>ハンター",gta="GTA",tekken="鉄拳"),
   gen=dict(x="X世代",m="ミレニアル",z="Z世代",a="α世代"),
   cap_series="シリーズ累計", cap_top="最多販売作",
   tops=dict(mario="シリーズ(マリオ全体)",kart="MK8 デラックス",zelda="ブレス オブ ザ ワイルド",poke="シリーズ",smash="スペシャル",ac="あつまれ",ff="シリーズ",dq="シリーズ",sf="シリーズ",re="シリーズ",mh="シリーズ",gta="シリーズ",tekken="シリーズ"),
   lg_series="太字 = シリーズ累計販売数", lg_top="枠線 = 最も売れた単品タイトル",
   foot="年齢 = 12 + (2026 − 発売年) の概算。チップは初出(多くは日本)の発売年で、番号付き・本編中心。Wikipediaが本編扱いのリメイク(バイオ・ゼルダ)も含む。販売数(単位: 百万)はパブリッシャー発表: 任天堂・カプコン 2026年9月30日、スクウェア・エニックス 2026年9〜10月、テイクツー 2026年11月(GTA 約480M、GTA VI 発売分は未反映)、ポケモン社 2026年3月31日、バンダイナムコ FACT BOOK 2025、マリオはWikipediaのフランチャイズ一覧。ゼルダ・スマブラ・どうぶつの森・マリカは任天堂発表のSwitch販売数。",
   src="出典: Wikipedia(各シリーズ・各タイトル), 任天堂IR, カプコンIR, スクウェア・エニックス, テイクツー, ポケモン社, バンダイナムコ, Pew Research(世代区分: 生まれ年)。",
   font="'Noto Sans CJK JP',Pretendard,sans-serif", lc="ja"),
}[lang]

# --- data prep
by = defaultdict(lambda: defaultdict(list))   # year -> col -> [labels]
for k in ORDER:
    for (y,_,_), lab in zip(F[k], LABELS[k]):
        by[y][k].append(lab)
cnt = {y: sum(len(v) for v in by[y].values()) for y in range(Y0,Y1+1)}
tot = sum(cnt.values()); assert tot==156, tot
in_ = [cnt[y] for y in range(2001,2010)]; out_ = [cnt[y] for y in range(Y0,Y1+1) if not 2001<=y<=2009]
a1, a2 = sum(in_)/len(in_), sum(out_)/len(out_)
assert f"{a1:.1f}"=="5.2" and f"{a2:.1f}"=="3.3", (a1,a2)
peak = [y for y in cnt if cnt[y]==max(cnt.values())]; assert peak==[2001,2002,2004,2008,2009], peak
low = [y for y in cnt if cnt[y]==1]; assert low==[1985,1989,1993,2003], low
assert [NOW-y+12 for y in peak]==[37,36,34,30,29]

def gen_of(y):
    b = y-12
    return "x" if b<=1980 else "m" if b<=1996 else "z" if b<=2012 else "a"

ROW1, ROW2, GAP = 23, 41, 1
rows=[]; top=0
for y in range(Y0,Y1+1):
    h = ROW2 if any(len(v)>1 for v in by[y].values()) else ROW1
    rows.append((y,h,top)); top += h+GAP
BODY_H = top

# --- fonts
FONT=""
for w,fn in ((400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold"),(900,"Black")):
    FONT += f"@font-face{{font-family:Pretendard;src:url('{(_FONTS / ('Pretendard-' + fn + '.otf')).as_uri()}') format('opentype');font-weight:{w};font-display:block}}"
FONT += "@font-face{font-family:Oswald;src:url('file:///usr/share/fonts/truetype/sand-box/google/Oswald/Oswald-VariableFont_wght.ttf') format('truetype');font-weight:200 700;font-display:block}"

HDRF = 11 if lang=='en' else 10
LEFT=[22,42,38]; RIGHT=[60]
GRID = f"{LEFT[0]}px {LEFT[1]}px {LEFT[2]}px repeat(13,minmax(0,1fr)) {RIGHT[0]}px"

css = FONT + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;background:#F6F3EC;font-family:{T['font']};color:#1C1C22;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.wrap{{padding:30px 36px 0 36px}}
.kick{{font-size:15px;letter-spacing:1.6px;color:#E4002B;font-weight:800}}
h1{{font-size:44px;line-height:1.08;font-weight:900;margin-top:4px;letter-spacing:-1.2px;white-space:nowrap}}
.sub{{font-size:16.5px;color:#4A4A55;margin-top:7px;line-height:1.42;word-break:keep-all;max-width:1090px}}
.sub b{{color:#1C1C22}}
.top{{display:flex;gap:10px;margin-top:10px;align-items:stretch}}
.kp{{background:#fff;border:1px solid #E4DFD3;border-radius:10px;padding:7px 11px;display:flex;align-items:center;gap:10px}}
.kp .v{{font-family:Oswald,Pretendard,sans-serif;font-size:27px;font-weight:700;line-height:1;white-space:nowrap}}
.kp .t{{font-size:11.5px;color:#55555F;line-height:1.25;word-break:keep-all}}
.how{{margin-left:auto;background:#1C1C22;color:#fff;border-radius:10px;padding:8px 14px;display:flex;flex-direction:column;justify-content:center;gap:2px;font-size:13px;font-weight:700;white-space:nowrap}}
.how div span{{color:#FFB800;margin-right:4px}}
.grid{{display:grid;grid-template-columns:{GRID};column-gap:2px;align-items:stretch}}
.hdr{{margin-top:10px}}
.hdr .c{{overflow-wrap:anywhere;font-size:{HDRF}px;font-weight:800;color:#fff;text-align:center;padding:4px 1px 3px;border-radius:5px 5px 0 0;line-height:1.1;display:flex;align-items:center;justify-content:center;min-height:30px;word-break:{'keep-all' if lang!='ja' else 'break-all'}}}
.hdr .l{{font-size:9px;font-weight:700;color:#77777F;text-align:center;line-height:1.1;display:flex;align-items:flex-end;justify-content:center;padding-bottom:3px}}
.body{{position:relative;height:{BODY_H}px;margin-top:0}}
.row{{position:absolute;left:0;right:0}}
.row.alt{{background:rgba(255,255,255,.55)}}
.row.pk{{background:#FFF1CC}}
.yr{{font-family:Oswald,Pretendard,sans-serif;font-size:13px;font-weight:600;text-align:center;display:flex;align-items:center;justify-content:center}}
.age{{font-family:Oswald,Pretendard,sans-serif;font-size:14px;font-weight:700;text-align:center;display:flex;align-items:center;justify-content:center;color:#1C1C22}}
.cell{{display:flex;flex-direction:column;justify-content:center;gap:2px;padding:1px 0}}
.chip{{height:19px;line-height:18px;font-size:10px;font-weight:700;text-align:center;border-radius:4px;border:1px solid;white-space:nowrap;overflow:hidden;text-overflow:clip;letter-spacing:-.1px}}
.cn{{display:flex;align-items:center;gap:4px;padding-left:4px}}
.cn .bar{{height:8px;border-radius:3px;background:#B8B2A3}}
.cn .n{{font-family:Oswald,Pretendard,sans-serif;font-size:12px;font-weight:700;color:#55555F}}
.row.pk .cn .bar{{background:#E4A100}} .row.pk .cn .n{{color:#8F5600;font-size:14px}}
.gen{{z-index:3;position:absolute;left:0;width:{LEFT[0]}px;border-radius:4px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.gen span{{writing-mode:vertical-rl;{'transform:rotate(180deg);letter-spacing:1.4px;' if lang=='en' else 'text-orientation:upright;letter-spacing:0px;'}font-size:9.5px;font-weight:800;color:#fff;white-space:nowrap}}
.pkflag{{position:absolute;right:{RIGHT[0]+2}px;}}
.ft{{margin-top:6px}}
.ft .big{{font-family:Oswald,Pretendard,sans-serif;font-size:19px;font-weight:700;text-align:center;line-height:1;padding:5px 0 1px;border-radius:6px;}}
.ft .cap{{font-size:8.5px;text-align:center;color:#55555F;line-height:1.15;padding:0 1px 3px;word-break:keep-all;font-weight:600}}
.ft .lab{{font-size:9px;font-weight:700;color:#55555F;display:flex;align-items:center;line-height:1.1;text-align:center;justify-content:center}}
.legend{{display:flex;gap:16px;align-items:center;font-size:11px;color:#55555F;margin-top:5px;font-weight:600}}
.dot{{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:4px;vertical-align:-1px}}
.src{{font-size:{9.5 if lang!='en' else 10}px;color:#77777F;line-height:1.35;margin-top:5px;word-break:keep-all}}
.wm{{position:absolute;right:20px;bottom:10px;font-size:12.6px;color:#A8A399;font-weight:500}}
"""

def chip(g, lab):
    base, bg, fg, bd = COL[g]
    return f"<div class='chip' style='background:{bg};color:{fg};border-color:{bd}'>{lab}</div>"

rows_html=[]
# generation bands
band=[]; start=None; cur=None
for (y,h,t) in rows:
    g=gen_of(y)
    if g!=cur:
        if cur is not None: band.append((cur,start,t-GAP))
        cur=g; start=t
band.append((cur,start,top-GAP))
GC={"x":"#6E6A5E","m":"#3D6FD1","z":"#8A4FD0","a":"#E4538A"}
for g,s,e in band:
    rows_html.append(f"<div class='gen' style='top:{s}px;height:{e-s}px;background:{GC[g]}'><span>{T['gen'][g]}</span></div>")
for i,(y,h,t) in enumerate(rows):
    cls = "row" + (" pk" if y in peak else (" alt" if i%2==0 else ""))
    cells=""
    for k in ORDER:
        labs = by[y].get(k,[])
        cells += "<div class='cell'>" + "".join(chip(GRP[k],l) for l in labs) + "</div>"
    n=cnt[y]
    cells += f"<div class='cn'><div class='bar' style='width:{n*5}px'></div><div class='n'>{n}</div></div>"
    rows_html.append(f"<div class='{cls} grid' style='top:{t}px;height:{h}px;grid-template-columns:{GRID}'><div></div><div class='yr'>{y}</div><div class='age'>{NOW-y+12}</div>{cells}</div>")

hdr = "<div class='hdr grid'><div></div><div class='l'>"+T['yr']+"</div><div class='l'>"+T['age']+"</div>"
for k in ORDER:
    hdr += f"<div class='c' style='background:{COL[GRP[k]][0]}'>{T['names'][k]}</div>"
hdr += "<div class='l'>"+T['cnt']+"</div></div>"

BIG = dict(mario=("908M",0),kart=("72.0M",1),zelda=("34.3M",1),poke=("515M",0),smash=("38.5M",1),ac=("50.6M",1),ff=("215M",0),dq=("100M",0),sf=("60M",0),re=("218M",0),mh=("132M",0),gta=("~480M",0),tekken=("61M",0))
ft = "<div class='ft grid'><div></div><div class='lab' style='grid-column:2 / span 2'>"+T['cap_series']+"<br>/ "+T['cap_top']+"</div>"
for k in ORDER:
    v,top_=BIG[k]; base,bg,fg,bd=COL[GRP[k]]
    st = f"background:{base};color:#fff" if not top_ else f"background:#fff;color:{fg};border:1.5px solid {base}"
    ft += f"<div><div class='big' style='{st}'>{v}</div><div class='cap'>{T['tops'][k]}</div></div>"
ft += "<div></div></div>"

leg = "<div class='legend'>" + "".join(f"<span><i class='dot' style='background:{COL[g][0]}'></i>{n}</span>" for g,n in (("nin","Nintendo"),("cap","Capcom"),("sqx","Square Enix"),("bn","Bandai Namco"),("rock","Rockstar"))) + f"<span>{T['lg_series']}</span><span>{T['lg_top']}</span></div>"

body = f"""<div class='wrap'>
<div class='kick'>{T['kick']}</div><h1>{T['h1']}</h1>
<div class='sub'>{T['sub']}</div>
<div class='top'>
 <div class='kp'><div class='v'>{T['k1v']}</div><div class='t' style='white-space:nowrap'>{T['k1t']}</div></div>
 <div class='kp'><div class='v' style='color:#B07400'>{T['k2v']}</div><div class='t' style='max-width:250px'>{T['k2t']}</div></div>
 <div class='kp'><div class='v' style='color:#B07400'>{T['k3v']}</div><div class='t' style='max-width:230px'>{T['k3t']}</div></div>
 <div class='how'>{''.join(f"<div><span>{s[0]}</span>{s[3:]}</div>" for s in T['how'])}</div>
</div>
{hdr}
<div class='body'>{''.join(rows_html)}</div>
{ft}
{leg}
<div class='src'>{T['foot']}<br>{T['src']}</div>
</div>
<div class='wm'>@n3wyork_kim</div>"""
html = f"<!doctype html><html lang='{T['lc']}'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
hp = f"/workspace/gamerbio/card_{lang}.html"; open(hp,"w",encoding="utf-8").write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000",f"--screenshot={OUT}","file://"+hp],check=True,capture_output=True)
print(OUT, "body_h", BODY_H)
