from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, math; sys.path.insert(0,str(ROOT / "src"))
from xl import *
rows=[
("Claude Fable 5.2","Max","Anthropic",65,26.54,40.9,211.90,"1M"),
("GPT-6.2 Astra","Max","OpenAI",62,4.00,16.4,186.94,"1M"),
("Gemini 4 Neon","xHigh","Google",62,6.44,23.3,66.55,"1M"),
("Gemini 4 Carbon","High","Google",60,7.76,33.8,73.08,"1M"),
("Claude Opus 5.5","Max","Anthropic",59,10.04,24.9,362.09,"1M"),
("GPT-6.2 Sol","Max","OpenAI",57,1.01,10.3,101.49,"1M"),
("Claude Sonnet 5.5","Max","Anthropic",55,10.02,31.0,262.61,"1M"),
("Gemini 4 Hydrogen","xHigh","Google",54,3.16,14.7,42.66,"1M"),
("GPT-6.1 Terra","Max","OpenAI",51,0.96,15.0,169.78,"1M"),
("Gemini 4 Argon","High","Google",51,7.06,24.6,39.44,"1M"),
("Kimi K3.1 Pro","","Moonshot",47,3.68,33.4,141.89,"1M"),
("Muse Wonder","Max","Meta",44,6.95,21.5,32.03,"1M"),
("Qwen4 Max","","Alibaba",43,3.27,21.5,75.24,"984K"),
("Claude Haiku 5.5","Max","Anthropic",37,0.41,15.1,198.44,"1M"),
("Muse Ember","Max","Meta",36,0.14,3.9,5.92,"1M"),
("Grok 4.7","xHigh","xAI",35,7.77,22.9,45.36,"500K"),
("Tencent Hy4","","Tencent",35,1.03,12.9,94.41,"1M"),
("DeepSeek V4.1 Flash","Max","DeepSeek",32,0.60,13.2,42.33,"1M"),
("GLM-5.3","Max","Zhipu",32,5.01,25.3,66.98,"1M"),
]
text={"Gemini 4 Carbon":(1,1527),"Gemini 4 Argon":(2,1520),"Gemini 4 Neon":(3,1512),"Muse Wonder":(4,1512),"Claude Opus 5.5":(5,1507),"Claude Fable 5.2":(8,1502)}
web={"Claude Fable 5.2":(1,1822),"Claude Opus 5.5":(2,1820),"Claude Sonnet 5.5":(3,1773),"Gemini 4 Carbon":(4,1769),"Gemini 4 Neon":(5,1765),"GPT-6.2 Astra":(7,1761),"GPT-6.2 Sol":(8,1755),"Qwen4 Max":(9,1752),"Gemini 4 Hydrogen":(14,1701)}
vis={"Claude Fable 5.2":(2,1302),"Claude Opus 5.5":(11,1292)}
CO={"Anthropic":"#c2410c","OpenAI":"#111827","Google":"#1b62d6","Meta":"#0866ff","Moonshot":"#6d28d9","Alibaba":"#ea580c","xAI":"#374151","Tencent":"#0ea5e9","DeepSeek":"#4f46e5","Zhipu":"#0f766e"}
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
G=(209,242,220); Y=(254,243,199); Rr=(254,215,215)
def heat(t):  # t 0 good -> 1 bad
    t=max(0,min(1,t))
    return lerp(G,Y,t*2) if t<.5 else lerp(Y,Rr,(t-.5)*2)
W=1920
cols=[("#",60),("모델",330),("회사",150),("지능지수",270),("작업당 비용",160),("작업 시간",140),("첫 답까지",150),("컨텍스트",120),("텍스트",150),("웹 코딩",150),("비전",150)]
x0=40; xs=[x0]
for _,w in cols: xs.append(xs[-1]+w)
RH=62; top=250
H=top+110+RH*len(rows)+560
im,d=new(W,H)
header(d,"AI 모델 성적표 · 지금 진짜 1등은?","2026년 11월 말 · Artificial Analysis 지능지수 상위 19개 × LMArena 투표 순위표 3종")
d.text((48,170),"초록 = 좋음, 빨강 = 나쁨 (열마다 따로 비교) · 아레나 칸은 순위표 TOP15 안에 든 모델만 표시",font=F(24,False),fill=SUB)
# group header
gy=top-10
d.rounded_rectangle([xs[3],gy,xs[8]-6,gy+40],radius=10,fill="#eef2ff")
ct(d,(xs[3]+xs[8])/2,gy+6,"Artificial Analysis 측정",F(22),BLUE)
d.rounded_rectangle([xs[8]+6,gy,xs[11],gy+40],radius=10,fill="#fff7ed")
ct(d,(xs[8]+xs[11])/2,gy+6,"LMArena 사용자 투표 (순위 · 점수)",F(22),ORANGE)
hy=gy+48
d.rectangle([x0,hy,xs[-1],hy+56],fill=HEAD)
for i,(n,w) in enumerate(cols):
    if i==1: d.text((xs[1]+14,hy+12),n,font=F(24),fill=INK)
    else: ct(d,xs[i]+w/2,hy+12,n,F(24),INK)
y=hy+56
lc=lambda v: math.log10(v)
cmin,cmax=lc(0.14),lc(26.54)
for r,(nm,tag,co,idx,cost,tm,tt,ctx) in enumerate(rows):
    d.rectangle([x0,y,xs[-1],y+RH],fill=ROW1 if r%2==0 else ROW2)
    rank=r+1
    ct(d,xs[0]+30,y+15,str(rank),F(26),GOLD if rank<=3 else MUTE)
    d.text((xs[1]+14,y+14),nm,font=F(26),fill=INK)
    if tag:
        tw=d.textlength(nm,font=F(26)); d.text((xs[1]+20+tw,y+21),tag,font=F(18,False),fill=MUTE)
    c=CO[co]; d.ellipse([xs[2]+12,y+25,xs[2]+24,y+37],fill=c); d.text((xs[2]+32,y+17),co,font=F(21),fill=c)
    # index bar
    bx0=xs[3]+12; bx1=xs[4]-60
    d.rounded_rectangle([bx0,y+18,bx1,y+RH-18],radius=8,fill="#e5e7eb")
    t=idx/65; col=lerp((147,197,253),(29,78,216),(idx-30)/35 if idx>30 else 0)
    d.rounded_rectangle([bx0,y+18,bx0+(bx1-bx0)*t,y+RH-18],radius=8,fill=col)
    d.text((bx1+10,y+13),str(idx),font=F(28),fill=INK)
    def cell(i,txt,tv):
        d.rounded_rectangle([xs[i]+8,y+8,xs[i+1]-8,y+RH-8],radius=8,fill=heat(tv))
        ct(d,(xs[i]+xs[i+1])/2,y+15,txt,F(24),INK)
    cell(4,"$"+(f"{cost:.2f}"),(lc(cost)-cmin)/(cmax-cmin))
    cell(5,f"{tm:.1f}분",(tm-3.9)/(40.9-3.9))
    cell(6,f"{tt:.0f}초",(tt-5.92)/(362.09-5.92))
    ct(d,(xs[7]+xs[8])/2,y+15,ctx,F(24,False),INK if ctx=="1M" else RED)
    for i,dd in ((8,text),(9,web),(10,vis)):
        cx=(xs[i]+xs[i+1])/2
        if nm in dd:
            rk,sc=dd[nm]
            bc=GOLD if rk==1 else (ORANGE if rk<=5 else "#9ca3af")
            d.rounded_rectangle([xs[i]+10,y+14,xs[i]+58,y+RH-14],radius=8,fill=bc)
            ct(d,xs[i]+34,y+17,f"{rk}",F(22),"#ffffff")
            d.text((xs[i]+68,y+16),f"{sc:,}",font=F(23),fill=INK)
        else:
            ct(d,cx,y+12,"·",F(28,False),"#c4c9d2")
    y+=RH
d.line([x0,y,xs[-1],y],fill=LINE,width=2)
# Korean models section
y+=50
d.text((48,y),"그럼 한국 모델은? (같은 지능지수 기준)",font=F(34),fill=INK)
y+=64
kr=[("Claude Fable 5.2 (1위, 참고)","Anthropic",65,"#9ca3af"),("Solar Pro 4","업스테이지",14,"#c2410c"),("Mi:dm K 3.0 Pro","KT",11,"#d3302f"),("A.X-K2","SK텔레콤",9,"#ea580c"),("K-EXAONE 2.0","LG AI연구원",8,"#a50034")]
lx=48; bx0=680; bx1=1700
for i,(n,c,v,col) in enumerate(kr):
    d.rectangle([40,y,W-40,y+58],fill=ROW1 if i%2==0 else ROW2)
    d.text((lx+16,y+12),n,font=F(25),fill=INK)
    d.text((lx+420,y+15),c,font=F(21,False),fill=SUB)
    d.rounded_rectangle([bx0,y+16,bx1,y+42],radius=8,fill="#eef0f3")
    d.rounded_rectangle([bx0,y+16,bx0+(bx1-bx0)*v/65,y+42],radius=8,fill=col)
    d.text((bx0+(bx1-bx0)*v/65+14,y+10),str(v),font=F(28),fill=INK)
    y+=58
y+=34
y=notes(d,[
 "지능지수·작업당 비용·작업 시간·첫 답까지(첫 답 토큰 시간)·컨텍스트: Artificial Analysis LLM 리더보드 (11/30 확인). 모델명 옆 작은 글씨는 측정한 추론 설정",
 "아레나: LMArena Text(11/22) · WebDev(11/23) · Vision(11/25) 순위표. 배지 숫자 = 순위, 옆 숫자 = 점수. 아레나는 같은 모델 이름의 최고 순위 설정 기준",
 "출처: artificialanalysis.ai, lmarena.ai",
],y,size=19,gap=30)
watermark(d,W,H)
import os
n=1
while os.path.exists(f"{ROOT}/infographic-{n}.png"): n+=1
p=f"{ROOT}/infographic-{n}.png"; im.save(p); print(p, W, H, y)
