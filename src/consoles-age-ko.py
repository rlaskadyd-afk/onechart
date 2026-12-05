from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
_FONTS = _Path(_os.environ.get('ONECHART_FONTS', str(_Path.home() / '.fonts' / 'pret')))
# Korean variant of consoles-age (infographic-116). Does not touch the English HTML or #116.
import os, subprocess, sys

W, H = 1080, 1350
SRC = str(ROOT / "src")
HTML = os.path.join(SRC, "consoles-age-ko.html")
OUT_DEFAULT = str(ROOT / "infographic-127.png")

FONT = ""
for weight, fn in (
    (100, "Pretendard-Thin.otf"),
    (200, "Pretendard-ExtraLight.otf"),
    (300, "Pretendard-Light.otf"),
    (400, "Pretendard-Regular.otf"),
    (500, "Pretendard-Medium.otf"),
    (600, "Pretendard-SemiBold.otf"),
    (700, "Pretendard-Bold.otf"),
    (800, "Pretendard-ExtraBold.otf"),
    (900, "Pretendard-Black.otf"),
):
    FONT += (
        f"@font-face{{font-family:Pretendard;src:url('{(_FONTS / fn).as_uri()}') "
        f"format('opentype');font-weight:{weight};font-style:normal;font-display:block}}"
    )
FONT += (
    "@font-face{font-family:Oswald;src:url('file:///usr/share/fonts/truetype/sand-box/google/Oswald/"
    "Oswald-VariableFont_wght.ttf') format('truetype');font-weight:200 700;font-style:normal;font-display:block}"
)

css = FONT + r"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#F6F3EC;font-family:Pretendard,'Noto Sans CJK KR',sans-serif;color:#1C1C22;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.wrap{padding:44px 52px 0 52px}
.kick{font-size:17px;letter-spacing:.4px;color:#E60012;font-weight:700}
h1{font-size:48px;white-space:nowrap;line-height:1.08;font-weight:800;margin-top:6px;letter-spacing:-1.2px}
.sub{font-size:18px;color:#55555F;margin-top:10px;line-height:1.4;word-break:keep-all}
.sub b{color:#1C1C22}
.chips{display:flex;gap:12px;margin-top:14px}
.chip{flex:1;background:#fff;border-radius:12px;padding:11px 13px;border:1px solid #E4DFD3}
.chip .v{font-family:Oswald,Pretendard,sans-serif;font-size:30px;font-weight:700;line-height:1}
.chip .t{font-size:13px;color:#55555F;margin-top:4px;line-height:1.35;word-break:keep-all;overflow-wrap:break-word}
.head{display:grid;grid-template-columns:74px 330px 1fr 92px;font-size:12.5px;letter-spacing:.2px;color:#8B8778;font-weight:700;margin-top:16px;padding:0 4px 4px;border-bottom:2px solid #1C1C22}
.head div:last-child{text-align:center}
.era{display:flex;justify-content:space-between;align-items:baseline;margin-top:5px;padding:2px 4px 1px;border-bottom:1px solid #D9D3C4}
.en{font-size:15.5px;font-weight:700;letter-spacing:-.2px;color:#1C1C22}
.er{font-size:12.5px;color:#8B8778;font-weight:600}
.row{display:grid;grid-template-columns:74px 330px 1fr 92px;align-items:center;height:27.5px;padding:0 4px}
.row:nth-child(even){background:rgba(255,255,255,.55)}
.yr{font-family:Oswald,Pretendard,sans-serif;font-size:17px;color:#55555F;font-weight:500}
.nm{font-size:16px;font-weight:600;display:flex;align-items:center;white-space:nowrap}
.dot{width:10px;height:10px;border-radius:50%;margin-right:9px;flex:none}
.ty{font-size:11px;font-weight:600;color:#8B8778;margin-left:8px;letter-spacing:0}
.barw{position:relative;height:16px;display:flex;align-items:center;padding-right:8px}
.bar{height:15px;border-radius:3px;opacity:.9}
.ul{font-family:Oswald,Pretendard,sans-serif;font-size:16px;font-weight:600;margin-left:8px;white-space:nowrap}
.crown,.crown2{font-size:11px;font-weight:800;letter-spacing:0;margin-left:8px;padding:2px 6px;border-radius:4px;white-space:nowrap}
.crown{background:#1C1C22;color:#F6F3EC}
.crown2{background:#FBE3E5;color:#B5000F}
.age{text-align:center}
.age b{display:inline-block;min-width:44px;font-family:Oswald,Pretendard,sans-serif;font-size:17px;font-weight:700;background:#1C1C22;color:#F6F3EC;border-radius:14px;padding:0 8px;line-height:23px}
.foot{position:absolute;left:52px;right:52px;bottom:22px;font-size:11.6px;color:#7A766A;line-height:1.45;word-break:keep-all}
.legend{display:flex;gap:16px;font-size:13px;font-weight:600;color:#3A3A44;margin-bottom:6px;align-items:center;flex-wrap:nowrap}
.legend span{display:flex;align-items:center;white-space:nowrap}
.legend i{width:10px;height:10px;border-radius:50%;display:inline-block;margin-right:6px}
.wm{position:absolute;right:22px;bottom:8px;font-size:12.6px;color:#A7A293;font-weight:500}
"""

def row(year, color, name, typ, width, units, age, extra=""):
    return (
        f'<div class="row"><div class="yr">{year}</div>'
        f'<div class="nm"><span class="dot" style="background:{color}"></span>{name}'
        f'<span class="ty">{typ}</span></div>'
        f'<div class="barw"><div class="bar" style="width:{width};background:{color}"></div>'
        f'<span class="ul">{units}</span>{extra}</div>'
        f'<div class="age"><b>{age}</b></div></div>'
    )

N, S, M, A = "#E60012", "#2F5FD0", "#178A2E", "#8A6FB8"
HME, HHD, HYB = "가정용", "휴대용", "하이브리드"

rows = "".join([
    '<div class="era"><span class="en">카트리지에 후후</span><span class="er">1977–1989</span></div>',
    row(1977, A, "아타리 2600", HME, "13.50%", "30M", 57),
    row(1983, N, "NES / 패미컴", HME, "27.86%", "61.91M", 51),
    row(1988, A, "세가 메가드라이브", HME, "13.84%", "30.75M", 46),
    row(1989, N, "게임보이 &amp; 게임보이 컬러", HHD, "53.41%", "118.69M", 45),
    '<div class="era"><span class="en">16비트 전쟁과 메모리 카드</span><span class="er">1990–1999</span></div>',
    row(1990, N, "슈퍼 닌텐도 / 슈퍼 패미컴", HME, "22.10%", "49.10M", 44),
    row(1994, S, "플레이스테이션", HME, "46.08%", "102.4M+", 40),
    row(1994, A, "세가 새턴", HME, "4.17%", "9.26M", 40),
    row(1996, N, "닌텐도 64", HME, "14.82%", "32.93M", 38),
    row(1998, A, "드림캐스트", HME, "4.11%", "9.13M", 36),
    '<div class="era"><span class="en">1억 6천만 대의 시대</span><span class="er">2000–2009</span></div>',
    row(2000, S, "플레이스테이션 2", HME, "72.00%", "160M+", 34, '<span class="crown">역대 1위</span>'),
    row(2001, N, "게임보이 어드밴스", HHD, "36.68%", "81.51M", 33),
    row(2001, N, "게임큐브", HME, "9.78%", "21.74M", 33),
    row(2001, M, "Xbox", HME, "10.80%", "24M", 33),
    row(2004, N, "닌텐도 DS", HHD, "69.31%", "154.02M", 30),
    row(2004, S, "PSP", HHD, "34.38%", "76.4M+", 30),
    row(2005, M, "Xbox 360", HME, "37.80%", "84M", 29),
    row(2006, N, "Wii", HME, "45.73%", "101.63M", 28),
    row(2006, S, "플레이스테이션 3", HME, "39.33%", "87.4M+", 28),
    '<div class="era"><span class="en">터치스크린과 하이브리드</span><span class="er">2010–2019</span></div>',
    row(2011, N, "닌텐도 3DS", HHD, "34.17%", "75.94M", 23),
    row(2012, N, "Wii U", HME, "6.11%", "13.56M", 22),
    row(2013, S, "플레이스테이션 4", HME, "52.65%", "117M+", 21),
    row(2013, M, "Xbox One", HME, "26.10%", "~58M*", 21),
    row(2017, N, "닌텐도 스위치", HYB, "70.74%", "157.20M", 17, '<span class="crown2">1위와 280만 대 차</span>'),
    '<div class="era"><span class="en">지금 로딩 중</span><span class="er">2020–현재</span></div>',
    row(2020, S, "플레이스테이션 5", HME, "45.00%", "100M+", 14),
    row(2025, N, "닌텐도 스위치 2", HYB, "11.86%", "26.35M", 9),
])

body = f"""
<div class="wrap">
<div class="kick">게임 나이 체크 · 게임기 25종 · 1977–2025</div>
<h1>첫 게임기만 봐도 나이가 나온다</h1>
<div class="sub">주요 게임기를 출시 연도순으로, 누적 판매량과 함께 정리했다. <b>당신의 나이</b> = 출시 해에 8살에 처음 샀다면, 지금 몇 살인지.</div>
<div class="chips">
<div class="chip"><div class="v" style="color:#2F5FD0">160M+</div><div class="t">출시 26년이 지난 지금도 PS2는<br>역대 최다 판매 게임기다.</div></div>
<div class="chip"><div class="v" style="color:#E60012">157.20M</div><div class="t">스위치는 왕좌까지 280만 대 부족.<br>아직 팔리고 있다.</div></div>
<div class="chip"><div class="v" style="color:#2F5FD0">100M+</div><div class="t">PS5는 2026년 11월 10일,<br>6주년을 앞두고 1억 대를 넘겼다.</div></div>
<div class="chip"><div class="v" style="color:#E60012">26.35M</div><div class="t">스위치 2의 출시 16개월 성적.<br>출시 때 산 아이는 이제 9살.</div></div>
</div>
<div class="head"><div>출시</div><div>게임기</div><div>누적 판매량 (막대 = PS2 1.6억 대비)</div><div>당신의 나이</div></div>
{rows}
</div>
<div class="foot">
<div class="legend"><span><i style="background:#E60012"></i>닌텐도</span><span><i style="background:#2F5FD0"></i>소니</span><span><i style="background:#178A2E"></i>마이크로소프트</span><span><i style="background:#8A6FB8"></i>세가 / 아타리</span><span style="font-weight:500;color:#7A766A">출시 = 전 세계 최초 출시일 (패미컴, 메가드라이브, 슈퍼 패미컴은 일본).</span></div>
판매량은 제조사 발표 출하량이다. 닌텐도는 2026년 9월 30일 기준. 소니의 ‘이상’ 수치(PSP 76.4M+는 2012년 3월, 소니의 마지막 공식 집계). *Xbox One 약 58M은 2023년 마이크로소프트 브라질 슬라이드 수치이며, 마이크로소프트는 Series X/S 판매량을 공개하지 않는다. 나이는 출시 해에 8살에 샀다고 가정한 값이다.<br>
출처: Nintendo IR (Dedicated Video Game Sales Units), Sony Interactive Business Data &amp; Sales, Gematsu, GameSpot, Wikipedia (List of best-selling game consoles), GamepadTest.
</div>
<div class="wm">@n3wyork_kim</div>
"""

html = "<!doctype html><html lang='ko'><head><meta charset='utf-8'><style>" + css + "</style></head><body>" + body + "</body></html>"
open(HTML, "w", encoding="utf-8").write(html)

out = sys.argv[1] if len(sys.argv) > 1 else OUT_DEFAULT
if os.path.abspath(out) == str(ROOT / "infographic-116.png"):
    raise SystemExit("refusing to overwrite the English original #116")
subprocess.run(
    [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--window-size={W},{H}",
        "--virtual-time-budget=4000",
        f"--screenshot={out}",
        "file://" + HTML,
    ],
    check=True,
    capture_output=True,
)
print(out)
