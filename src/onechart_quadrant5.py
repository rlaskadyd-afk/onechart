from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = str(ROOT / "branding")
os.makedirs(OUT_DIR, exist_ok=True)
S = 1600
FINAL = 800
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def draw_quadrant_avatar(
    filename,
    bg,
    axis_col,
    grid_col,
    dots,
    hero_ring_col,
    hero_label=None,
    hero_label_col="#FFFFFF",
    tick_marks=False,
    axis_width=24,
    span=455,
):
    im = Image.new("RGB", (S, S), bg)
    d = ImageDraw.Draw(im)
    cx, cy = S // 2, S // 2

    # Bottom-right subtle dot grid inside circular safe zone
    for gx in range(cx + 42, cx + span + 10, 48):
        for gy in range(cy + 42, cy + span + 10, 48):
            if (gx - cx) ** 2 + (gy - cy) ** 2 < (span + 55) ** 2:
                d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=grid_col)

    # Axes
    d.line([(cx - span, cy), (cx + span, cy)], fill=axis_col, width=axis_width)
    d.line([(cx, cy - span), (cx, cy + span)], fill=axis_col, width=axis_width)

    # Optional subtle tick marks
    if tick_marks:
        for offset in (-260, -130, 130, 260):
            d.line([(cx + offset, cy - 18), (cx + offset, cy + 18)], fill=axis_col, width=10)
            d.line([(cx - 18, cy + offset), (cx + 18, cy + offset)], fill=axis_col, width=10)

    # Arrowheads
    arr = 36
    tip = 30
    d.polygon([(cx, cy - span - tip), (cx - arr, cy - span + 26), (cx + arr, cy - span + 26)], fill=axis_col)
    d.polygon([(cx + span + tip, cy), (cx + span - 26, cy - arr), (cx + span - 26, cy + arr)], fill=axis_col)
    d.polygon([(cx - span - tip, cy), (cx - span + 26, cy - arr), (cx - span + 26, cy + arr)], fill=axis_col)
    d.polygon([(cx, cy + span + tip), (cx - arr, cy + span - 26), (cx + arr, cy + span - 26)], fill=axis_col)

    # Dots: (x, y, r, color, is_hero)
    for x, y, r, col, is_hero in dots:
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        if is_hero:
            hr = r + 32
            d.ellipse([x - hr, y - hr, x + hr, y + hr], outline=hero_ring_col, width=16)
            if hero_label:
                f = ImageFont.truetype(FONT_BOLD, int(r * 1.15))
                bbox = d.textbbox((0, 0), hero_label, font=f)
                tw = bbox[2] - bbox[0]
                th = bbox[3] - bbox[1]
                d.text((x - tw / 2 - bbox[0], y - th / 2 - bbox[1]), hero_label, font=f, fill=hero_label_col)

    out = os.path.join(OUT_DIR, filename)
    im.resize((FINAL, FINAL), Image.Resampling.LANCZOS).save(out, "PNG")
    print("Saved:", out)

# Q1: Crisp White Editorial
draw_quadrant_avatar(
    "onechart-q1.png",
    bg="#FFFFFF",
    axis_col="#111827",
    grid_col="#CBD5E1",
    dots=[
        (555, 560, 62, "#2563EB", False),
        (665, 675, 36, "#94A3B8", False),
        (1035, 540, 74, "#10B981", True),
        (925, 665, 38, "#6EE7B7", False),
        (580, 1020, 48, "#F59E0B", False),
        (1035, 1025, 58, "#EF4444", False),
    ],
    hero_ring_col="#111827",
)

# Q2: Pure Black High-Contrast Neon
draw_quadrant_avatar(
    "onechart-q2.png",
    bg="#05070B",
    axis_col="#FFFFFF",
    grid_col="#27272A",
    dots=[
        (555, 555, 60, "#38BDF8", False),
        (670, 665, 34, "#64748B", False),
        (1040, 535, 76, "#22C55E", True),
        (925, 670, 38, "#4ADE80", False),
        (585, 1025, 48, "#FACC15", False),
        (1040, 1030, 58, "#FB7185", False),
    ],
    hero_ring_col="#FFFFFF",
)

# Q3: Warm Cream Editorial (College Degrees / Magazine Vibe)
draw_quadrant_avatar(
    "onechart-q3.png",
    bg="#F6F3EC",
    axis_col="#1C1917",
    grid_col="#D6D3CD",
    dots=[
        (560, 565, 60, "#2563EB", False),
        (665, 675, 34, "#A8A29E", False),
        (1035, 545, 74, "#0F766E", True),
        (930, 670, 38, "#5EEAD4", False),
        (585, 1015, 48, "#D97706", False),
        (1030, 1020, 58, "#DC2626", False),
    ],
    hero_ring_col="#1C1917",
    tick_marks=True,
)

# Q4: Vibrant Royal Blue Brand Mark
draw_quadrant_avatar(
    "onechart-q4.png",
    bg="#1D4ED8",
    axis_col="#FFFFFF",
    grid_col="#60A5FA",
    dots=[
        (560, 560, 58, "#93C5FD", False),
        (665, 675, 34, "#BFDBFE", False),
        (1035, 540, 74, "#FACC15", True),
        (925, 665, 38, "#FDE047", False),
        (585, 1020, 48, "#34D399", False),
        (1035, 1025, 58, "#FB7185", False),
    ],
    hero_ring_col="#FFFFFF",
)

# Q5: Deep Navy + '1' Monogram Hero Dot (Custom OneChart Brand Mark)
draw_quadrant_avatar(
    "onechart-q5.png",
    bg="#0F172A",
    axis_col="#F8FAFC",
    grid_col="#334155",
    dots=[
        (555, 565, 58, "#38BDF8", False),
        (665, 680, 34, "#64748B", False),
        (1040, 535, 86, "#10B981", True),
        (920, 680, 36, "#34D399", False),
        (585, 1020, 48, "#FBBF24", False),
        (1035, 1025, 58, "#F43F5E", False),
    ],
    hero_ring_col="#FFFFFF",
    hero_label="1",
    hero_label_col="#FFFFFF",
    tick_marks=True,
)
