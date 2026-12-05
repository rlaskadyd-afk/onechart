from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import math
import sys
sys.path.insert(0, str(ROOT / "src"))
from PIL import Image, ImageDraw
import xl

W, H = 900, 506
TARGET_PCT = 91.5

def ease_out_cubic(t):
    return 1 - (1 - t) ** 3

def blend_hex(c1, c2, a):
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * a)
    g = int(g1 + (g2 - g1) * a)
    b = int(b1 + (b2 - b1) * a)
    return f"#{r:02x}{g:02x}{b:02x}"

def draw_coffee(d, cx, cy, phase):
    # Steam waves
    for i, dx in enumerate([-12, 0, 12]):
        pts = []
        for s in range(10):
            sy = cy - 22 - s * 2.8
            sx = cx + dx + math.sin(phase * 2 * math.pi + i * 1.4 + s * 0.55) * 3.2
            pts.append((sx, sy))
        col = "#93c5fd" if i == 1 else "#cbd5e1"
        d.line(pts, fill=col, width=3)
    # Cup body
    d.rounded_rectangle([cx - 24, cy - 14, cx + 24, cy + 28], radius=10, fill="#1b62d6")
    # Cup handle
    d.arc([cx + 16, cy - 6, cx + 36, cy + 16], start=-90, end=90, fill="#1b62d6", width=5)
    # Saucer
    d.rounded_rectangle([cx - 32, cy + 29, cx + 32, cy + 35], radius=3, fill="#94a3b8")

def render_frame(progress_t, phase, settled_alpha):
    im, d = xl.new(W, H)

    # Subtle top accent strip
    d.rectangle([0, 0, W, 8], fill=xl.BLUE)

    # Top date pill
    pill_text = "2026. 12. 01 (화)"
    pf = xl.F(22, True)
    pw = d.textlength(pill_text, font=pf)
    d.rounded_rectangle([48, 36, 48 + pw + 34, 76], radius=20, fill="#ebf2ff")
    d.text((65, 41), pill_text, font=pf, fill=xl.BLUE)

    # Coffee icon top-right
    draw_coffee(d, W - 82, 72, phase)

    # Greeting title & subtitle
    d.text((48, 92), "좋은 아침입니다", font=xl.F(48, True), fill=xl.INK)
    d.text((50, 158), "2026년 마지막 달이 시작됐어요", font=xl.F(23, False), fill=xl.SUB)

    # Main progress card
    cx0, cy0, cx1, cy1 = 48, 212, W - 48, 414
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=20, fill=xl.ROW1, outline=xl.LINE, width=2)

    pct = TARGET_PCT * progress_t
    d.text((cx0 + 32, cy0 + 24), "2026년 진행률", font=xl.F(24, True), fill=xl.SUB)

    pct_str = f"{pct:.1f}%"
    pct_font = xl.F(44, True)
    pct_w = d.textlength(pct_str, font=pct_font)
    d.text((cx1 - 32 - pct_w, cy0 + 12), pct_str, font=pct_font, fill=xl.BLUE)

    # Progress bar
    bx0, by0, bx1, by1 = cx0 + 32, cy0 + 82, cx1 - 32, cy0 + 118
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=18, fill="#e2e8f0")

    bar_w = max(36, int((bx1 - bx0) * (pct / 100.0)))
    if pct > 0.5:
        d.rounded_rectangle([bx0, by0, bx0 + bar_w, by1], radius=18, fill=xl.BLUE)
        # Tip highlight dot
        dot_x = bx0 + bar_w - 18
        dot_y = (by0 + by1) // 2
        d.ellipse([dot_x - 8, dot_y - 8, dot_x + 8, dot_y + 8], fill="#ffffff")

    # 12 month ticks
    seg_w = (bx1 - bx0) / 12.0
    mf = xl.F(15, True)
    for m in range(1, 13):
        mx = bx0 + seg_w * (m - 0.5)
        label = f"{m}월"
        if m == 12:
            col = blend_hex("#94a3b8", xl.RED, settled_alpha)
        elif (m / 12.0) * 100 <= pct + 2:
            col = xl.INK
        else:
            col = "#94a3b8"
        xl.ct(d, mx, by1 + 10, label, mf, col)

    # Bottom stats inside card
    days_done = int(round(334 * progress_t))
    days_left = 365 - days_done
    stat_y = cy1 - 44
    d.text((cx0 + 32, stat_y), f"지나간 날 {days_done}일", font=xl.F(20, False), fill=xl.SUB)
    right_stat = f"남은 날 {days_left}일"
    rs_font = xl.F(21, True)
    rs_w = d.textlength(right_stat, font=rs_font)
    rs_col = blend_hex(xl.SUB, xl.RED, settled_alpha)
    d.text((cx1 - 32 - rs_w, stat_y), right_stat, font=rs_font, fill=rs_col)

    # Bottom footer message + watermark
    footer_col = blend_hex(xl.BG, xl.INK, settled_alpha)
    d.text((50, H - 62), "12월도 파이팅하세요", font=xl.F(24, True), fill=footer_col)

    xl.watermark(d, W, H)
    return im

frames = []
durations = []

# 28 frames animate bar 0 -> 91.5%
N_ANIM = 28
for i in range(N_ANIM):
    t = ease_out_cubic(i / (N_ANIM - 1))
    phase = i / 20.0
    settled = max(0.0, (i - 20) / 7.0)
    frames.append(render_frame(t, phase, min(1.0, settled)))
    durations.append(50)

# 24 frames hold at 91.5% with steam animating
N_HOLD = 24
for i in range(N_HOLD):
    phase = (N_ANIM + i) / 20.0
    frames.append(render_frame(1.0, phase, 1.0))
    durations.append(95)

# Save preview of final settled frame
frames[-1].save(str(ROOT / "src/morning_preview.png"))

# Quantize to crisp palette and save GIF
q_frames = [f.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for f in frames]
out_path = str(ROOT / "morning-2026-12-01.gif")
q_frames[0].save(
    out_path,
    save_all=True,
    append_images=q_frames[1:],
    duration=durations,
    loop=0,
    optimize=True,
)
import os
print(f"Saved {out_path} ({os.path.getsize(out_path):,} bytes, {len(frames)} frames)")
