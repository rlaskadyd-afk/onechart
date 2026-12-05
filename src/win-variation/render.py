from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[2])))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))
import json,subprocess,sys
from datetime import date
LANG=sys.argv[1]; OUT=sys.argv[2]
# date, race_en, race_ja, grade, fin, fav, margin(sec; negative = won by), winner_en, winner_ja
R=[
("2010-08-01","Debut (maiden)","新馬戦","MDN",1,1,-0.5,"",""),
("2010-09-19","Nojigiku Stakes","野路菊S","OP",1,2,-0.4,"",""),
("2010-12-25","Radio Nikkei Hai","ラジオNIKKEI杯","G3",4,3,0.1,"Danon Ballade","ダノンバラード"),
("2011-02-06","Kisaragi Sho","きさらぎ賞","G3",4,1,0.4,"Tosen Ra","トーセンラー"),
("2011-03-06","Yayoi Sho","弥生賞","G2",7,6,0.3,"Sadamu Patek","サダムパテック"),
("2011-04-30","Aoba Sho","青葉賞","G2",1,6,-0.1,"",""),
("2011-05-29","Japanese Derby","日本ダービー","G1",2,10,0.3,"Orfevre","オルフェーヴル"),
("2011-09-25","Kobe Shimbun Hai","神戸新聞杯","G2",2,2,0.4,"Orfevre","オルフェーヴル"),
("2011-10-23","Kikuka Sho","菊花賞","G1",2,2,0.4,"Orfevre","オルフェーヴル"),
("2011-11-27","Japan Cup","ジャパンカップ","G1",5,7,0.5,"Buena Vista","ブエナビスタ"),
("2012-02-12","Kyoto Kinen","京都記念","G2",6,2,1.0,"Trailblazer","トレイルブレイザー"),
("2012-03-24","Nikkei Sho","日経賞","G2",2,2,0.6,"Neko Punch","ネコパンチ"),
("2012-04-29","Tenno Sho (Spring)","天皇賞（春）","G1",3,2,1.0,"Beat Black","ビートブラック"),
("2012-06-24","Takarazuka Kinen","宝塚記念","G1",4,3,0.8,"Orfevre","オルフェーヴル"),
("2013-11-30","Kinko Sho","金鯱賞","G2",3,8,0.5,"Curren Mirotic","カレンミロティック"),
("2013-12-22","Arima Kinen","有馬記念","G1",2,4,1.3,"Orfevre","オルフェーヴル"),
("2014-03-29","Nikkei Sho","日経賞","G2",1,1,-0.3,"",""),
("2014-05-04","Tenno Sho (Spring)","天皇賞（春）","G1",2,3,0.0,"Fenomeno","フェノーメノ"),
("2014-06-29","Takarazuka Kinen","宝塚記念","G1",7,2,0.9,"Gold Ship","ゴールドシップ"),
("2014-12-06","Kinko Sho","金鯱賞","G2",15,3,2.1,"Last Impact","ラストインパクト"),
("2014-12-28","Arima Kinen","有馬記念","G1",12,10,0.6,"Gentildonna","ジェンティルドンナ"),
("2015-03-28","Nikkei Sho","日経賞","G2",2,5,0.3,"Admire Deus","アドマイヤデウス"),
("2015-05-03","Tenno Sho (Spring)","天皇賞（春）","G1",12,6,1.1,"Gold Ship","ゴールドシップ"),
]
# self-checks against netkeiba / Wikipedia summary
fins=[r[4] for r in R]
assert len(R)==23 and fins.count(1)==4 and fins.count(2)==7 and fins.count(3)==2
g1=[r for r in R if r[3]=='G1']; assert len(g1)==10 and not any(r[4]==1 for r in g1) and sum(r[4]==2 for r in g1)==4
assert sum(r[7]=='Orfevre' and r[4]==2 for r in R)==4
assert (date(2014,3,29)-date(2011,4,30)).days==1064
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
EN=dict(
 font="Pret,sans-serif", lang="en",
 kick="WIN VARIATION (2008–2026) · EVERY RACE OF HIS CAREER",
 h1="7 Runner-Up Finishes.<br><em>4 of Them</em> Behind the Same Horse.",
 sub="The real racehorse behind the <i>Umamusume</i> character died on Dec 5, 2026, at 18. He ran 23 races, won 4, never won a G1, and kept running into <b>Orfevre</b>, the 2011 Triple Crown winner.",
 k=[("23: 4-7-2","starts: wins, 2nds, 3rds. More silver than gold"),("0 for 10","in G1 races: four 2nds and one 3rd"),("1,064 days","between wins: Aoba Sho 2011 → Nikkei Sho 2014"),("¥580M","career earnings (about ¥579.9M)")],
 leg=[("Won","#C9971A"),("2nd","#7D8796"),("3rd","#A9653B"),("4th or worse","#CFC8BA")], orf="Beaten by Orfevre",
 age="Age {a}", season="'{y}", fav="{n} fav.", won="won by {m}s", by="{m}s behind", dead="dead heat margin", orftag="ORFEVRE",
 h2h="Win Variation vs. Orfevre: 6 meetings, Orfevre leads 5–1", h2hsub="Seconds behind Orfevre at the finish (each race's result)",
 hrow=[("Derby '11","0.3s","2nd vs. 1st · beat 3rd place by 7 lengths"),("Kobe Shimbun Hai '11","0.4s","2nd vs. 1st"),("Kikuka Sho '11","0.4s","2nd vs. 1st · 2½ lengths, Triple Crown sealed"),("Takarazuka Kinen '12","0.8s","4th vs. 1st"),("Arima Kinen '13","1.3s","2nd vs. 1st · 8 lengths, Orfevre's final race")],
 hwin=("Tenno Sho (Spring) '12","The only time he finished ahead: WV 3rd, Orfevre 11th. Neither won."),
 c1t="So close, so often", c1=["<b>0.0s</b>: lost the 2014 Tenno Sho (Spring) to Fenomeno with an identical recorded time.","<b>10th favorite</b> in the 2011 Derby and still finished 2nd.","His only graded-stakes wins: Aoba Sho (2011) and Nikkei Sho (2014), both G2."],
 c2t="After the track", c2=["Retired May 2015 after a tendon tear; stood at stud in Aomori from 2016.","First JRA winner by one of his foals: Mar 7, 2020.","Died Dec 5, 2026, after a herniated cervical disc, per Spring Farm."],
 src="Sources: netkeiba (en.netkeiba.com, race record 23-4-7-2, prize money) and JBIS-Search race form via Wikipedia (EN/JA: ウインバリアシオン); JRA race results; Orfevre via Wikipedia/Racing Post. Margins are JRA times in seconds behind the winner. Death: Spring Farm's Takuya Sasaki on X, Dec 5, 2026; Anime Corner. Earnings: netkeiba sum ¥579.94M, Wikipedia ¥579.95M.",
)
JA=dict(
 font="'Noto Sans CJK JP',sans-serif", lang="ja",
 kick="ウインバリアシオン（2008〜2026）・全23戦の記録",
 h1="2着が7回。<br>そのうち<em>4回</em>は同じ馬に負けた。",
 sub="『ウマ娘』のモチーフとなった競走馬が、2026年12月5日に18歳で死去。23戦4勝、G1は未勝利。何度も立ちはだかったのは、2011年の三冠馬<b>オルフェーヴル</b>だった。",
 k=[("23戦4-7-2","戦績（1着-2着-3着）。勝利より2着が多い"),("G1 0勝/10戦","G1では2着4回・3着1回"),("1,064日","勝利の間隔：青葉賞(2011)→日経賞(2014)"),("約5.8億円","獲得賞金（約5億7,994万円）")],
 leg=[("1着","#C9971A"),("2着","#7D8796"),("3着","#A9653B"),("4着以下","#CFC8BA")], orf="オルフェーヴルに敗戦",
 age="{a}歳", season="'{y}", fav="{n}番人気", won="{m}秒差で勝利", by="勝ち馬と{m}秒差", dead="", orftag="オルフェ",
 h2h="ウインバリアシオン vs オルフェーヴル：対戦6回、オルフェの5勝1敗", h2hsub="ゴール時のオルフェーヴルとのタイム差（秒）",
 hrow=[("日本ダービー'11","0.3秒","2着 vs 1着・3着には7馬身差"),("神戸新聞杯'11","0.4秒","2着 vs 1着"),("菊花賞'11","0.4秒","2着 vs 1着・2馬身半、三冠達成"),("宝塚記念'12","0.8秒","4着 vs 1着"),("有馬記念'13","1.3秒","2着 vs 1着・8馬身差、オルフェの引退レース")],
 hwin=("天皇賞（春）'12","唯一の先着：バリアシオン3着、オルフェ11着。どちらも勝てず。"),
 c1t="あと一歩、何度も", c1=["<b>0.0秒差</b>：2014年天皇賞（春）、フェノーメノと同タイムで2着。","2011年ダービーは<b>10番人気</b>から2着に好走。","重賞勝ちは青葉賞（2011）と日経賞（2014）の2つ（どちらもG2）だけ。"],
 c2t="引退後", c2=["2015年5月、屈腱の部分断裂で引退。2016年から青森で種牡馬に。","産駒のJRA初勝利は2020年3月7日。","2026年12月5日、頸椎ヘルニアにより死去（スプリングファーム発表）。"],
 src="出典：netkeiba（en.netkeiba.com、戦績23-4-7-2・賞金）、JBIS-Searchの競走成績（Wikipedia 日本語版/英語版経由）、JRA競走成績、オルフェーヴル（Wikipedia/Racing Post）。着差はJRA公式タイムでの勝ち馬との秒差。訃報：スプリングファーム 佐々木拓也氏のX投稿（2026年12月5日）、Anime Corner。賞金：netkeiba合計 5億7,994万円、Wikipedia 5億7,995万円。",
)
T=EN if LANG=='en' else JA
COL={1:'#C9971A',2:'#7D8796',3:'#A9653B'}
TXT={1:'#C9971A',2:'#7D8796',3:'#A9653B'}
def mlabel(m):
    if T['lang']=='ja': return f"{m:.1f}"
    return f"{m:.1f}"
seasons={}
for r in R: seasons.setdefault(r[0][:4],[]).append(r)
rows=''
for y,rs in seasons.items():
    a=int(y)-2008
    tiles=''
    for r in rs:
        d=date.fromisoformat(r[0]); fin=r[4]; c=COL.get(fin,'#CFC8BA'); tc=TXT.get(fin,'#ADA597'); orf=r[7]=='Orfevre'
        race=r[1] if T['lang']=='en' else r[2]
        if T['lang']=='en':
            ds=f"{MON[d.month-1]} {d.day}"; ord_={1:'1st',2:'2nd',3:'3rd'}.get(fin,f"{fin}th")
        else:
            ds=f"{d.month}/{d.day}"; ord_=f"{fin}着"
        if r[6]<0: res=T['won'].format(m=f"{-r[6]:.1f}")
        else:
            w=r[7] if T['lang']=='en' else r[8]
            res=("Won by " if False else "")+f"<b>{w}</b>"
        fav=T['fav'].format(n=(f"{r[5]}{'st' if r[5]==1 else 'nd' if r[5]==2 else 'rd' if r[5]==3 else 'th'}" if T['lang']=='en' else r[5]))
        if r[6]>=0: fav=(f"+{r[6]:.1f}s" if T['lang']=='en' else f"{r[6]:.1f}秒差")+" · "+fav
        gcls='g1' if r[3]=='G1' else ''
        tag=f"<span class='otag'>{T['orftag']}</span>" if orf else ''
        tiles+=f"<div class='tl{' orf' if orf else ''}' style='--c:{c};--tc:{tc}'><div class='tt'><span class='d'>{ds}</span><span class='gr {gcls}'>{r[3]}</span></div><div class='rn'>{race}</div><div class='fn'>{ord_}{tag}</div><div class='rs'>{res}</div><div class='fv'>{fav}</div></div>"
    rows+=f"<div class='row'><div class='yl'><b>{y}</b><span>{T['age'].format(a=a)}</span></div><div class='tiles'>{tiles}</div></div>"
mx=1.75
hr=''
for nm,v,note in T['hrow']:
    s=float(v.replace('s','').replace('秒',''))
    hr+=f"<div class='hr'><div class='hn'>{nm}</div><div class='hb'><i style='width:{s/mx*100:.1f}%'></i><span>{v}</span></div><div class='hx'>{note}</div></div>"
hr+=f"<div class='hr win'><div class='hn'>{T['hwin'][0]}</div><div class='hx2'>★ {T['hwin'][1]}</div></div>"
kp=''.join(f"<div class='k'><div class='v'>{v}</div><div class='t'>{t}</div></div>" for v,t in T['k'])
leg=''.join(f"<span><i style='background:{c}'></i>{n}</span>" for n,c in T['leg'])+f"<span><i style='background:#fff;border:2.5px solid #D6283A'></i>{T['orf']}</span>"
c1=''.join(f"<li>{x}</li>" for x in T['c1']); c2=''.join(f"<li>{x}</li>" for x in T['c2'])
W,H=1200,1500
FONT=''.join(f"@font-face{{font-family:Pret;src:url('{(_FONTS / ('Pretendard-'+n+'.otf')).as_uri()}');font-weight:{w}}}" for n,w in [('Regular',400),('Medium',500),('SemiBold',600),('Bold',700),('ExtraBold',800),('Black',900)])
FONT+="@font-face{font-family:Oswald;src:url('file:///usr/share/fonts/truetype/sand-box/google/Oswald/Oswald-VariableFont_wght.ttf');font-weight:200 700}"
css=FONT+f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;background:#F6F3EC;font-family:{T['font']};color:#1C1C22;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.wrap{{padding:34px 40px 0}}
.kick{{font-size:14.5px;letter-spacing:1.6px;color:#D6283A;font-weight:800}}
h1{{font-size:46px;line-height:1.08;font-weight:900;letter-spacing:-1.2px;margin-top:6px}}
h1 em{{font-style:normal;color:#D6283A}}
.sub{{font-size:17px;color:#4A4A55;margin-top:10px;line-height:1.45;max-width:1110px}}
.sub b{{color:#D6283A}}
.kp{{display:flex;gap:12px;margin-top:16px}}
.k{{flex:1;background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:10px 14px}}
.k .v{{font-family:Oswald,{T['font']};font-size:29px;font-weight:700;line-height:1.1;white-space:nowrap}}
.k .t{{font-size:13px;color:#55555F;margin-top:3px;line-height:1.3}}
.leg{{display:flex;gap:18px;margin:16px 0 8px;font-size:13.5px;color:#44444E;align-items:center;font-weight:600}}
.leg i{{display:inline-block;width:15px;height:15px;border-radius:4px;margin-right:6px;vertical-align:-2px}}
.row{{display:flex;gap:10px;margin-bottom:8px}}
.yl{{width:66px;flex:none;padding-top:8px}}
.yl b{{font-family:Oswald;font-size:24px;font-weight:700;display:block;line-height:1}}
.yl span{{font-size:12.5px;color:#77777F;font-weight:600}}
.tiles{{display:flex;gap:8px;flex:1}}
.tl{{width:141px;height:116px;background:#fff;border:1px solid #E4DED2;border-top:6px solid var(--c);border-radius:10px;padding:6px 9px;position:relative}}
.tl.orf{{border:2.5px solid #D6283A;border-top:6px solid var(--c);background:#FFF6F6}}
.tt{{display:flex;justify-content:space-between;align-items:center}}
.d{{font-size:11.5px;color:#77777F;font-weight:600}}
.gr{{font-size:10.5px;font-weight:800;background:#ECE7DC;color:#55555F;border-radius:4px;padding:1px 5px}}
.gr.g1{{background:#1C1C22;color:#fff}}
.rn{{font-size:13px;font-weight:700;line-height:1.15;margin-top:3px;height:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.fn{{font-family:Oswald,{T['font']};font-size:27px;font-weight:700;color:var(--tc);line-height:1.15;display:flex;align-items:center;gap:6px}}
.otag{{font-family:{T['font']};font-size:9.5px;font-weight:800;color:#fff;background:#D6283A;border-radius:3px;padding:1px 4px;letter-spacing:.5px}}
.rs{{font-size:11.5px;color:#44444E;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.rs b{{font-weight:700}}
.fv{{font-size:10.5px;color:#8A8A92;margin-top:1px}}
.bot{{display:flex;gap:14px;margin-top:8px}}
.card{{background:#fff;border:1px solid #E4DED2;border-radius:12px;padding:13px 16px}}
.card h3{{font-size:17.5px;font-weight:800;line-height:1.2}}
.card .hs{{font-size:12px;color:#77777F;margin:2px 0 8px}}
.hr{{display:flex;align-items:center;gap:10px;margin-bottom:8px}}
.hn{{width:150px;flex:none;font-size:12.5px;font-weight:700}}
.hb{{width:200px;flex:none;height:18px;background:#F3EEE6;border-radius:4px;position:relative}}
.hb i{{position:absolute;left:0;top:0;bottom:0;background:#D6283A;border-radius:4px}}
.hb span{{position:absolute;right:6px;top:0;font-size:12px;font-weight:800;line-height:18px}}
.hx{{font-size:11.5px;color:#55555F;line-height:1.25}}
.hr.win{{background:#FFF8E6;border-radius:6px;padding:5px 6px;margin-top:4px}}
.hx2{{font-size:12px;color:#7A5A00;font-weight:700;line-height:1.3}}
ul{{padding-left:17px;margin-top:7px}}
li{{font-size:12.5px;line-height:1.38;color:#3A3A44;margin-bottom:4px}}
li b{{color:#D6283A}}
.src{{position:absolute;left:40px;right:170px;bottom:16px;font-size:11px;color:#8C877C;line-height:1.4}}
.wm{{position:absolute;right:28px;bottom:16px;font-size:12.6px;color:#A8A196;font-weight:600}}
"""
body=f"""<div class='wrap'>
<div class='kick'>{T['kick']}</div><h1>{T['h1']}</h1><div class='sub'>{T['sub']}</div>
<div class='kp'>{kp}</div>
<div class='leg'>{leg}</div>
{rows}
<div class='bot'>
<div class='card' style='flex:1.45'><h3>{T['h2h']}</h3><div class='hs'>{T['h2hsub']}</div>{hr}</div>
<div style='flex:1;display:flex;flex-direction:column;gap:10px'>
<div class='card'><h3>{T['c1t']}</h3><ul>{c1}</ul></div>
<div class='card'><h3>{T['c2t']}</h3><ul>{c2}</ul></div></div>
</div></div>
<div class='src'>{T['src']}</div><div class='wm'>@n3wyork_kim</div>"""
html=f"<!doctype html><html lang='{T['lang']}'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
hp=f'{ROOT}/src/win-variation/card_{LANG}.html'; open(hp,'w',encoding='utf-8').write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000",f"--screenshot={OUT}","file://"+hp],check=True,capture_output=True)
print(OUT)
