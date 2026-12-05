from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import os
from PIL import Image, ImageDraw

OUT_DIR = str(ROOT / "branding")
os.makedirs(OUT_DIR, exist_ok=True)

# Render at 2x (1600x1600) and downsample to 800x800 with LANCZOS for crisp anti-aliasing
S = 1600
FINAL = 800

def save_final(im, name):
    out = os.path.join(OUT_DIR, name)
    im.resize((FINAL, FINAL), Image.Resampling.LANCZOS).save(out, "PNG")
    print("Saved:", out)

# --- Avatar A: Deep Navy 2D Quadrant Scatter Mark ---
im = Image.new("RGB", (S, S), "#0F172A")
d = ImageDraw.Draw(im)

# Subtle quadrant dot grid in bottom-right quadrant (inside circular safe zone)
for gx in range(840, 1260, 48):
    for gy in range(840, 1260, 48):
        if (gx - 800)**2 + (gy - 800)**2 < 520**2:
            d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill="#334155")

# Crisp X and Y axes
cx, cy = 800, 800
span = 450
lw = 24
d.line([(cx - span, cy), (cx + span, cy)], fill="#F8FAFC", width=lw)
d.line([(cx, cy - span), (cx, cy + span)], fill="#F8FAFC", width=lw)

# Arrowheads
arr = 36
# Top
d.polygon([(cx, cy - span - 30), (cx - arr, cy - span + 26), (cx + arr, cy - span + 26)], fill="#F8FAFC")
# Right
d.polygon([(cx + span + 30, cy), (cx + span - 26, cy - arr), (cx + span - 26, cy + arr)], fill="#F8FAFC")
# Left
d.polygon([(cx - span - 30, cy), (cx - span + 26, cy - arr), (cx - span + 26, cy + arr)], fill="#F8FAFC")
# Bottom
d.polygon([(cx, cy + span + 30), (cx - arr, cy + span - 26), (cx + arr, cy + span - 26)], fill="#F8FAFC")

# Data dots (bold, high contrast, readable at 32px)
dots = [
    (560, 560, 62, "#38BDF8"),   # Top-left sky blue
    (660, 670, 36, "#94A3B8"),   # Top-left secondary
    (1030, 540, 74, "#10B981"),  # Top-right emerald hero
    (930, 660, 40, "#34D399"),   # Top-right secondary
    (580, 1020, 48, "#FBBF24"),  # Bottom-left amber
    (1040, 1030, 58, "#F43F5E"), # Bottom-right coral/red
]
for x, y, r, col in dots:
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

# Highlight outer ring around hero dot (top-right emerald)
hx, hy, hr = 1030, 540, 104
d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], outline="#FFFFFF", width=16)

save_final(im, "onechart-avatar-a.png")


# --- Avatar B: Crisp White Editorial Rising Bars + Trend Line ---
im = Image.new("RGB", (S, S), "#FFFFFF")
d = ImageDraw.Draw(im)

# Subtle light circular halo/frame inside
# Baseline
base_y = 1130
bar_w = 150
gap = 68
total_w = 4 * bar_w + 3 * gap
start_x = (S - total_w) // 2

bars = [
    (250, "#CBD5E1"),
    (410, "#60A5FA"),
    (560, "#2563EB"),
    (730, "#0F172A"),
]

top_centers = []
for i, (h, col) in enumerate(bars):
    x0 = start_x + i * (bar_w + gap)
    y0 = base_y - h
    x1 = x0 + bar_w
    y1 = base_y
    d.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=col)
    top_centers.append(((x0 + x1) // 2, y0 - 70))

# Crisp baseline
d.rounded_rectangle([start_x - 40, base_y + 24, start_x + total_w + 40, base_y + 46], radius=11, fill="#0F172A")

# Accent coral dot floating over tallest bar
tx, ty = top_centers[-1]
r = 56
d.ellipse([tx - r, ty - r, tx + r, ty + r], fill="#EF4444")

save_final(im, "onechart-avatar-b.png")


# --- Avatar C: Matte Black 3x3 Editorial Heatmap Grid ---
im = Image.new("RGB", (S, S), "#111827")
d = ImageDraw.Draw(im)

cell = 230
g = 42
grid_w = 3 * cell + 2 * g
gx0 = (S - grid_w) // 2
gy0 = (S - grid_w) // 2

palette = [
    ["#1E293B", "#1D4ED8", "#38BDF8"],
    ["#2563EB", "#10B981", "#34D399"],
    ["#334155", "#F59E0B", "#EF4444"],
]

for r_idx in range(3):
    for c_idx in range(3):
        x0 = gx0 + c_idx * (cell + g)
        y0 = gy0 + r_idx * (cell + g)
        d.rounded_rectangle([x0, y0, x0 + cell, y0 + cell], radius=44, fill=palette[r_idx][c_idx])

# Subtle white highlight dot in top-right bright cell to anchor eye
cx0 = gx0 + 2 * (cell + g) + cell // 2
cy0 = gy0 + 0 * (cell + g) + cell // 2
d.ellipse([cx0 - 34, cy0 - 34, cx0 + 34, cy0 + 34], fill="#FFFFFF")

save_final(im, "onechart-avatar-c.png")
