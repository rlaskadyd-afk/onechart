from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))

import json, sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
import numpy as np
lang = sys.argv[1]; out = sys.argv[2]
D = json.load(open(str(ROOT / "lebron_age_data.json")))
if lang=="en":
    FB = fm.FontProperties(fname="/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf")
    FR = fm.FontProperties(fname=str(_FONTS / "Pretendard-Regular.otf"))
    FS = fm.FontProperties(fname=str(_FONTS / "Pretendard-Bold.otf"))
else:
    FB = fm.FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc") if __import__("os").path.exists("/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc") else fm.FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
    FR = fm.FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
    FS = fm.FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
T = {
 "en": dict(kicker="NBA  ·  POINTS PER GAME BY SEASON AGE",
   h1="LeBron at 42 = Kareem at 41", h2="+ Vince Carter at 42. Combined.",
   sub="Seven of the longest-running scorers ever. Everyone else's line falls off a cliff. His barely bends.",
   chips=[("24th","NBA season. Vince Carter played 22."),("17.5","PPG at season age 42"),("30.3","PPG at 37, his 2nd-best ever")],
   names=dict(LeBron="LeBron",Jordan="Jordan",Kareem="Kareem",Kobe="Kobe",Malone="Malone",Dirk="Dirk",Carter="Vince Carter"),
   xl="Season age", yl="Points per game",
   c37="30.3 at 37:\nhis 2nd-highest\nseason ever", cnow="17.5 now\n(17 games)",
   eq1="17.5", eq2="=", eq3="10.1", eq4="+", eq5="7.4",
   eqs=("LeBron, 42","Kareem, 41\n(final season)","Vince, 42"),
   zone="THE 40+ CLUB", ft="FINAL SEASON", still="still going",
   note="Season age = age on Feb 1 of that season (Basketball-Reference). 2026-27 through 17 games, as of Dec 4, 2026; it will move.",
   src="Sources: Basketball-Reference player pages, ESPN (LeBron 2026-27: 17.5 PPG), Wikipedia career statistics tables."),
 "ja": dict(kicker="NBA  ·  年齢別の1試合平均得点",
   h1="42歳のレブロン ＝ 41歳のカリーム",  h2="＋ 42歳のヴィンス・カーター。合計で。",
   sub="歴代屈指の“長寿スコアラー”7人。みんな晩年に急落するのに、レブロンだけほぼ落ちない。",
   chips=[("24年目","NBAでのシーズン数（カーターは22）"),("17.5","42歳シーズンの平均得点"),("30.3","37歳の平均、自身2番目")],
   names=dict(LeBron="レブロン",Jordan="ジョーダン",Kareem="カリーム",Kobe="コービー",Malone="マローン",Dirk="ダーク",Carter="カーター"),
   xl="シーズン年齢", yl="1試合平均得点",
   c37="37歳で30.3：\nキャリア2番目の\n高さ", cnow="現在17.5\n（17試合）",
   eq1="17.5", eq2="=", eq3="10.1", eq4="+", eq5="7.4",
   eqs=("レブロン 42歳","カリーム 41歳\n（最終シーズン）","カーター 42歳"),
   zone="40歳以上クラブ", ft="最終シーズン", still="現役続行中",
   note="シーズン年齢＝そのシーズンの2月1日時点の年齢（Basketball-Reference基準）。2026-27は17試合終了時点（2026年12月4日）で、今後変動します。",
   src="出典：Basketball-Reference選手ページ、ESPN（レブロン2026-27：平均17.5点）、Wikipedia通算成績表"),
}[lang]
BG="#F6F3EE"; INK="#16181D"; MUT="#7A7F87"; ACC="#E8590C"
COL=dict(Jordan="#C8102E",Kobe="#6B46C1",Kareem="#C9A227",Malone="#0E7C86",Dirk="#2F6FB5",Carter="#3E8E41")
fig = plt.figure(figsize=(10.8,13.5), dpi=200, facecolor=BG)
def tx(x,y,s,f,size,c=INK,**k): fig.text(x,y,s,fontproperties=f,fontsize=size,color=c,**k)
tx(0.06,0.957,T["kicker"],FS,12.5,ACC)
tx(0.06,0.912,T["h1"],FB,31 if lang=="en" else 29)
tx(0.06,0.872,T["h2"],FB,31 if lang=="en" else 29,ACC)
tx(0.06,0.842,T["sub"],FR,13.2 if lang=="en" else 12.6,"#444A52")
# chips
for i,(big,small) in enumerate(T["chips"]):
    x=0.06+i*0.302
    fig.patches.append(FancyBboxPatch((x,0.765),0.28,0.06,boxstyle="round,pad=0.004,rounding_size=0.012",transform=fig.transFigure,fc="white",ec="#E3DED6",lw=1))
    tx(x+0.018,0.788,big,FB,21 if lang=="en" else 19,ACC if i!=0 else INK, va="baseline")
    tx(x+0.018,0.772,small,FR,10.6,"#555B63")
ax = fig.add_axes([0.085,0.30,0.80,0.44], facecolor=BG)
ax.axvspan(39.5,43.6,color="#EDE6DA",zorder=0)
ax.text(41.55,36.6,T["zone"],fontproperties=FS,fontsize=10.5,color="#9A8F7E",ha="center")
ends={}
for k in ["Jordan","Kobe","Kareem","Malone","Dirk","Carter","LeBron"]:
    d={int(a):v for a,v in D[k].items()}
    ages=np.arange(min(d),max(d)+1); ys=[d.get(a,np.nan) for a in ages]
    if k=="LeBron":
        ax.plot(ages,ys,color=ACC,lw=4.2,zorder=6,solid_capstyle="round")
        ax.scatter([42],[d[42]],s=90,color=ACC,zorder=7,edgecolor="white",lw=1.8)
    else:
        ax.plot(ages,ys,color=COL[k],lw=1.9,alpha=0.78,zorder=3)
        ax.scatter([max(d)],[d[max(d)]],s=30,color=COL[k],zorder=4)
    ends[k]=(max(d),d[max(d)])
# end labels (manual offsets to avoid overlap)
off=dict(Jordan=(0.25,0.6),Kobe=(-0.2,-2.6),Kareem=(0.3,-0.6),Malone=(0.3,2.2),Dirk=(-0.15,-2.6),Carter=(-0.6,-2.4))
for k,(dx,dy) in off.items():
    a,v=ends[k]; ha="left" if dx>0 else ("center")
    ax.text(a+dx,v+dy,f"{T['names'][k]} {v:.1f}",fontproperties=FS,fontsize=10.5,color=COL[k],ha=ha,zorder=8)
ax.annotate(T["c37"],xy=(37,30.3),xytext=(31.6,35.2),fontproperties=FS,fontsize=10.8,color=INK,
    arrowprops=dict(arrowstyle="-",color=INK,lw=1),va="top",zorder=9)
ax.annotate(T["cnow"],xy=(42,17.5),xytext=(42.15,23.6),fontproperties=FS,fontsize=11,color=ACC,ha="center",
    arrowprops=dict(arrowstyle="-",color=ACC,lw=1.2),zorder=9)
ax.text(19.0,31.6,T["names"]["LeBron"],fontproperties=FB,fontsize=15,color=ACC)
ax.set_xlim(17.6,43.6); ax.set_ylim(0,38)
ax.set_xticks(range(18,44,2)); ax.set_yticks(range(0,40,5))
for t in ax.get_xticklabels()+ax.get_yticklabels(): t.set_fontproperties(FR); t.set_fontsize(10.5); t.set_color(MUT)
ax.grid(axis="y",color="#DDD7CC",lw=0.8); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xlabel(T["xl"],fontproperties=FS,fontsize=11,color=MUT,labelpad=6)
ax.set_ylabel(T["yl"],fontproperties=FS,fontsize=11,color=MUT,labelpad=6)
# equation strip
fig.patches.append(FancyBboxPatch((0.06,0.155),0.88,0.085,boxstyle="round,pad=0.004,rounding_size=0.014",transform=fig.transFigure,fc=INK,ec="none"))
xs=[0.13,0.29,0.43,0.59,0.73]; vals=[T["eq1"],T["eq2"],T["eq3"],T["eq4"],T["eq5"]]
cols=[ACC,"#9AA0A8",COL["Kareem"],"#9AA0A8","#6FBF73"]
for x,v,c in zip(xs,vals,cols): tx(x,0.198,v,FB,30,c,ha="center",va="center")
for x,lab in zip([0.13,0.43,0.73],T["eqs"]): tx(x,0.168,lab,FR,10,"#C9CDD3",ha="center",va="center",linespacing=1.0)
tx(0.88,0.198,"PPG",FS,12,"#9AA0A8",ha="center",va="center")
# final season row
tx(0.06,0.125,T["ft"],FS,11,MUT)
order=[("Jordan",39,20.0),("Kobe",37,17.6),("Malone",40,13.2),("Kareem",41,10.1),("Dirk",40,7.3),("Carter",43,5.0)]
for i,(k,a,v) in enumerate(order):
    x=0.06+i*0.147
    tx(x,0.098,T["names"][k],FS,10.6,COL[k])
    tx(x,0.074,f"{v:.1f}",FB,15,INK)
    tx(x+0.062,0.076,(f"@ {a}" if lang=="en" else f"{a}歳"),FR,10,MUT)
tx(0.06,0.044,T["note"],FR,8.6 if lang=="en" else 8.2,MUT)
tx(0.06,0.026,T["src"],FR,8.6 if lang=="en" else 8.2,MUT)
tx(0.94,0.010,"@n3wyork_kim",FR,12.6/2*1.0+0.0 if False else 9.0,"#A9A49B",ha="right")
fig.savefig(out,dpi=200,facecolor=BG)
print("ok",out)
