import subprocess,os
W,H=1080,1560
OUT=os.path.abspath(os.path.join(os.path.dirname(__file__),"../../infographic-136.png"))
# show columns
SH=[("KGMA","11/7–8 · 고척","#7c3aed"),("MMA","11/14–15 · 고척","#16a34a"),("MAMA","11/20–21 · 오사카","#db2777"),("AAA","12/5 · 가오슝 (1일차)","#ea580c")]
# rows: name, kind, cells per show (list of strings), highlight
R=[
("BTS","가수",[[],["올해의 아티스트","올해의 앨범 ‘ARIRANG’"],["올해의 가수","올해의 앨범 ‘ARIRANG’"],[]]),
("RIIZE 라이즈","가수",[["그랜드 퍼포머"],[],[],["올해의 무대"]]),
("ATEEZ 에이티즈","가수",[["그랜드 레코드"],[],[],["올해의 앨범"]]),
("ITZY 있지","가수",[["그랜드 아너스 초이스"],[],[],["뮤직 아이콘"]]),
("CORTIS 코르티스","가수",[[],["올해의 레코드"],["올해의 노래 ‘REDRED’"],[]]),
("Young K (DAY6)","가수",[["그랜드 아티스트"],[],[],[]]),
("TREASURE","가수",[["그랜드 송"],[],[],[]]),
("RESCENE 리센느","가수",[["그랜드 아너스 초이스"],[],[],[]]),
("KiiiKiii 키키","가수",[["그랜드 아너스 초이스"],[],[],[]]),
("AND2BLE 앤더블","가수",[["그랜드 아너스 초이스"],[],[],[]]),
("IVE 아이브","가수",[[],["베스트송 ‘BANG BANG’"],[],[]]),
("aespa 에스파","가수",[[],["글로벌 K-아티스트"],[],[]]),
("ENHYPEN 엔하이픈","가수",[[],[],["올해의 팬스 초이스"],[]]),
("고윤정","배우",[[],[],[],["올해의 여자배우 (OTT)"]]),
("김선호","배우",[[],[],[],["올해의 남자배우 (OTT)"]]),
]
tot=sum(len(c) for r in R for cs in r[2] for c in [cs])
assert tot==22,tot
def cell(items,col,hl):
    if not items: return '<td class="e"><span class="dot"></span></td>'
    s="".join(f'<div class="chip" style="background:{col}1a;border-color:{col}66;color:{col}">{t}</div>' for t in items)
    return f'<td>{s}</td>'
rows=""
for name,kind,cells in R:
    n=sum(len(c) for c in cells)
    hl=name.startswith("RIIZE")
    pips="".join('<i></i>' for _ in range(n))
    rows+=f'<tr class="{"hl" if hl else ""}"><th><div class="nm">{name}</div><div class="kd">{kind}</div></th>'+"".join(cell(c,SH[i][2],hl) for i,c in enumerate(cells))+f'<td class="ct"><b>{n}</b><div class="pips">{pips}</div></td></tr>'
heads="".join(f'<th class="sh"><div class="sn" style="color:{c}">{n}</div><div class="sd">{d}</div><div class="sc">대상 {k}개</div></th>' for (n,d,c),k in zip(SH,[8,5,4,5]))
stage=[("2020","MONSTA X",""),("2021","aespa",""),("2022","임영웅",""),("2023","Stray Kids",""),("2024","NCT 127",""),("2025","ATEEZ",""),("2026","RIIZE","now")]
st="".join(f'<div class="st {c}"><div class="sy">{y}</div><div class="sw">{w}</div></div>' for y,w,c in stage)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;background:#f7f5f0;font-family:Pretendard,'Noto Sans CJK KR',sans-serif;color:#1c1917;padding:44px 46px 0;position:relative}}
.kick{{font-size:17px;font-weight:700;letter-spacing:.5px;color:#ea580c}}
h1{{font-size:50px;font-weight:900;line-height:1.12;letter-spacing:-1.5px;margin-top:8px}}
h1 em{{font-style:normal;color:#ea580c}}
.sub{{font-size:19px;color:#57534e;margin-top:12px;font-weight:500}}
.kpis{{display:flex;gap:12px;margin-top:20px}}
.k{{flex:1;background:#fff;border:1px solid #e7e5e4;border-radius:14px;padding:12px 16px}}
.k b{{display:block;font-size:30px;font-weight:900;letter-spacing:-1px}}
.k span{{font-size:14.5px;color:#57534e;font-weight:600;line-height:1.3;display:block;margin-top:2px}}
table{{width:100%;border-collapse:separate;border-spacing:0;margin-top:20px;background:#fff;border:1px solid #e7e5e4;border-radius:16px;overflow:hidden}}
th,td{{text-align:left;vertical-align:middle;border-bottom:1px solid #f0eeea;padding:7px 8px}}
tr:last-child th,tr:last-child td{{border-bottom:none}}
thead th{{background:#fafaf9;padding:11px 8px}}
.sn{{font-size:21px;font-weight:900}} .sd{{font-size:12.5px;color:#78716c;font-weight:600;margin-top:1px}} .sc{{font-size:12.5px;color:#44403c;font-weight:800;margin-top:2px}}
tbody th{{width:196px;padding-left:16px}}
.nm{{font-size:17px;font-weight:800;letter-spacing:-.3px}} .kd{{font-size:11.5px;color:#a8a29e;font-weight:600}}
.chip{{display:block;border:1px solid;border-radius:8px;padding:4px 8px;font-size:13.5px;font-weight:700;margin:2px 0;white-space:nowrap}}
td.e{{text-align:center}} .dot{{display:inline-block;width:5px;height:5px;border-radius:50%;background:#e7e5e4}}
td.ct{{width:84px;text-align:center}} td.ct b{{font-size:24px;font-weight:900}}
.pips{{display:flex;gap:3px;justify-content:center;margin-top:2px}} .pips i{{width:9px;height:9px;border-radius:2px;background:#1c1917}}
tr.hl th,tr.hl td{{background:#fff4ec}} tr.hl .nm{{color:#ea580c}} tr.hl .pips i{{background:#ea580c}}
thead th.cth{{text-align:center;font-size:14px;color:#44403c;font-weight:800}}
.box{{margin-top:18px;background:#1c1917;color:#fafaf9;border-radius:16px;padding:18px 22px}}
.bt{{font-size:21px;font-weight:900;letter-spacing:-.5px}} .bt em{{font-style:normal;color:#fb923c}}
.bs{{font-size:14.5px;color:#d6d3d1;margin-top:5px;font-weight:500;line-height:1.45}}
.line{{display:flex;gap:8px;margin-top:14px}}
.st{{flex:1;border:1px solid #44403c;border-radius:10px;padding:8px 6px;text-align:center}}
.st.now{{background:#ea580c;border-color:#ea580c}}
.sy{{font-size:13px;color:#a8a29e;font-weight:700}} .st.now .sy{{color:#ffedd5}}
.sw{{font-size:16px;font-weight:800;margin-top:2px;white-space:nowrap}}
.foot{{position:absolute;left:46px;right:46px;bottom:20px;font-size:12px;color:#8a8580;line-height:1.5}}
.wm{{position:absolute;right:20px;bottom:6px;font-size:12.6px;color:#b5b0aa;font-weight:600}}
</style></head><body>
<div class="kick">2026 연말 시상식 대상 현황판 · 12/5 AAA 1일차까지</div>
<h1>대상 22개 중 4개가 BTS.<br><em>라이즈</em>는 KGMA·AAA 대상 2개</h1>
<div class="sub">KGMA·MMA·MAMA·AAA, 4개 시상식 대상 수상자 전부 한 장에</div>
<div class="kpis">
<div class="k"><b>22개</b><span>4개 시상식에서 나온<br>대상 (공동수상 팀별 집계)</span></div>
<div class="k"><b>15팀·명</b><span>대상 받은 가수 13팀<br>+ 배우 2명</span></div>
<div class="k"><b>5팀</b><span>2개 이상: BTS 4 ·<br>RIIZE·ATEEZ·ITZY·CORTIS 2</span></div>
<div class="k"><b>12/6</b><span>AAA 2일차, 올해의 가수·<br>노래·퍼포먼스 대상 남음</span></div>
</div>
<table><thead><tr><th style="padding-left:16px;font-size:14px;color:#44403c;font-weight:800">수상자</th>{heads}<th class="cth">합계</th></tr></thead><tbody>{rows}</tbody></table>
<div class="box">
<div class="bt">라이즈, AAA 대상 <em>2년 연속</em> · 작년 ‘올해의 퍼포먼스’ → 올해 ‘올해의 무대’</div>
<div class="bs">AAA ‘올해의 무대(Stage of the Year)’ 역대 수상자. 첫 주인공은 2020년 몬스타엑스, 몬스타엑스는 오늘 ‘베스트 K팝 레코드’ 수상.<br>라이즈는 오늘 리스너스 초이스, 원빈 ‘아시아 셀러브리티’까지, 이날 AAA 수상 무대에만 3번 올랐다.</div>
<div class="line">{st}</div>
</div>
<div class="foot">Sources: KGMA 이데일리/일간스포츠(11/9), kpopping · MMA Wikipedia ‘2026 Melon Music Awards’, KPOP Daily · MAMA 연합뉴스(11/21), Billboard · AAA 2026 asiaartistawards.com(스타뉴스, 12/5), TVBS · 역대 AAA 대상 Wikipedia ‘Asia Artist Awards’. 대상(Grand Prize)만 집계, 공동 수상은 팀별 1개, 배우 부문 포함. 12/5 23시 KST 기준.</div>
<div class="wm">@n3wyork_kim</div>
</body></html>'''
hp=os.path.abspath(os.path.join(os.path.dirname(__file__),"card_ko.html"))
open(hp,"w").write(html)
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2",f"--window-size={W},{H}","--virtual-time-budget=4000",f"--screenshot={OUT}","file://"+hp],check=True,capture_output=True)
print(OUT)
