from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os
sys.path.insert(0, str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F = xl.F

OUT = str(ROOT / "infographic-62.png")
W, H = 1080, 1480
im = Image.new("RGB", (W, H), "#fffdf8")
d = ImageDraw.Draw(im)

SG = "#c2410c"
JP = "#dc2626"
AE = "#0f766e"
KR = "#1d4ed8"
EU = "#4f46e5"
UK = "#1e3a8a"
CA = "#b91c1c"
AU = "#0f766e"
US = "#0f172a"

d.text((54, 40), "The World's Most Powerful Passports", font=F(44), fill=xl.INK)
d.text((54, 102), "Destinations you can enter without a traditional visa first", font=F(23, False), fill=xl.SUB)
d.text((54, 138), "Henley Passport Index  ·  199 passports  ·  227 destinations  ·  24 Nov 2026", font=F(17, False), fill=xl.MUTE)

# ----- tiers -----
# left label band + right content card
y = 180
LX, LW = 54, 196
RX = LX + LW + 14
RW = W - 54 - RX


def band(y, h, c1, c2):
    for k in range(LW):
        t = k / max(LW - 1, 1)
        a = tuple(int(int(c1[i : i + 2], 16) * (1 - t) + int(c2[i : i + 2], 16) * t) for i in (1, 3, 5))
        d.line((LX + k, y, LX + k, y + h), fill=a)


def label(y, h, name, sub):
    d.text((LX + LW / 2, y + h / 2 - (16 if sub else 0)), name, font=F(36), fill=xl.INK, anchor="mm")
    if sub:
        d.text((LX + LW / 2, y + h / 2 + 26), sub, font=F(17, False), fill=xl.SUB, anchor="mm")


# Tier 1 — Singapore
h = 196
band(y, h, "#fde68a", "#fef3c7")
d.rounded_rectangle((RX, y, RX + RW, y + h), radius=16, fill="white", outline="#ece7dc", width=2)
label(y, h, "No. 1", "193 dest.")
cx, cy, r = RX + 118, y + h / 2, 58
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SG)
d.text((cx, cy), "SG", font=F(36), fill="white", anchor="mm")
d.text((cx + r + 28, cy - 28), "Singapore", font=F(40), fill=xl.INK, anchor="lm")
d.text((cx + r + 28, cy + 22), "193", font=F(48), fill=SG, anchor="lm")
d.text((cx + r + 28 + d.textlength("193", font=F(48)) + 14, cy + 28), "destinations", font=F(22, False), fill=xl.SUB, anchor="lm")
y += h + 12

# Tier 2 — podium
h = 220
band(y, h, "#fecaca", "#fee2e2")
d.rounded_rectangle((RX, y, RX + RW, y + h), radius=16, fill="white", outline="#ece7dc", width=2)
label(y, h, "2 – 3", "187–188")
items = [
    ("JP", "Japan", "188", "2nd", JP),
    ("UAE", "UAE", "188", "2nd", AE),
    ("KR", "South Korea", "187", "3rd", KR),
]
cw = RW / 3
for i, (code, nm, val, rk, col) in enumerate(items):
    cx = RX + cw * (i + 0.5)
    r = 40
    cy = y + 22 + r
    if code == "KR":
        d.rounded_rectangle((cx - cw / 2 + 8, y + 10, cx + cw / 2 - 8, y + h - 10), radius=14, fill="#eff6ff", outline="#93c5fd", width=2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.text((cx, cy), code, font=F(20 if len(code)==3 else 24), fill="white", anchor="mm")
    d.text((cx, cy + r + 20), nm, font=F(20), fill=xl.INK, anchor="mm")
    d.text((cx, cy + r + 50), val, font=F(28), fill=col, anchor="mm")
    d.text((cx, cy + r + 78), rk, font=F(16, False), fill=xl.MUTE, anchor="mm")
y += h + 12

# Tier 3 — Europe pack
h = 200
band(y, h, "#c7d2fe", "#e0e7ff")
d.rounded_rectangle((RX, y, RX + RW, y + h), radius=16, fill="white", outline="#ece7dc", width=2)
label(y, h, "4th", "12-way tie")
d.text((RX + 24, y + 18), "All 185 destinations", font=F(20), fill=EU, anchor="lt")
eu = [
    "Belgium", "Denmark", "Finland", "France",
    "Germany", "Ireland", "Italy", "Luxembourg",
    "Netherlands", "Norway", "Spain", "Sweden",
]
# 3 rows x 4 chips
pad_x, pad_t = 18, 52
inner_w = RW - pad_x * 2
cw, ch = inner_w / 4, 42
for i, nm in enumerate(eu):
    rr, cc = divmod(i, 4)
    x0 = RX + pad_x + cc * cw
    y0 = y + pad_t + rr * (ch + 8)
    d.rounded_rectangle((x0 + 4, y0, x0 + cw - 4, y0 + ch), radius=14, fill="#eef2ff")
    d.text((x0 + cw / 2, y0 + ch / 2), nm, font=F(16), fill=EU, anchor="mm")
y += h + 12

# Tier 4 — familiar names
h = 220
band(y, h, "#d1d5db", "#f3f4f6")
d.rounded_rectangle((RX, y, RX + RW, y + h), radius=16, fill="white", outline="#ece7dc", width=2)
label(y, h, "5 – 9", "184–180")
items = [
    ("UK", "United Kingdom", "184", "5th", UK),
    ("CA", "Canada", "183", "6th*", CA),
    ("AU", "Australia", "182", "7th*", AU),
    ("US", "United States", "180", "9th", US),
]
cw = RW / 4
for i, (code, nm, val, rk, col) in enumerate(items):
    cx = RX + cw * (i + 0.5)
    r = 36
    cy = y + 22 + r
    if code == "US":
        d.rounded_rectangle((cx - cw / 2 + 6, y + 10, cx + cw / 2 - 6, y + h - 10), radius=14, fill="#f8fafc", outline="#94a3b8", width=2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.text((cx, cy), code, font=F(20), fill="white", anchor="mm")
    # wrap long names
    # two-line name slot so numbers line up across all four
    parts = nm.split()
    if len(parts) == 1:
        d.text((cx, cy + r + 26), parts[0], font=F(17), fill=xl.INK, anchor="mm")
    else:
        d.text((cx, cy + r + 14), parts[0], font=F(17), fill=xl.INK, anchor="mm")
        d.text((cx, cy + r + 36), " ".join(parts[1:]), font=F(17), fill=xl.INK, anchor="mm")
    d.text((cx, cy + r + 62), val, font=F(24), fill=col, anchor="mm")
    d.text((cx, cy + r + 88), rk, font=F(15, False), fill=xl.MUTE, anchor="mm")
y += h + 14

# Callouts
d.rounded_rectangle((54, y, W - 54, y + 88), radius=16, fill="#eff6ff", outline="#93c5fd", width=2)
d.text((74, y + 26), "South Korea slipped out of a 2nd-place tie", font=F(22), fill=KR, anchor="lm")
d.text((74, y + 58), "Japan and the UAE moved to 188. Korea stayed at 187 and is now alone in 3rd.", font=F(18, False), fill=xl.INK, anchor="lm")
y += 102

d.rounded_rectangle((54, y, W - 54, y + 88), radius=16, fill="#fff7ed", outline="#fdba74", width=2)
d.text((74, y + 26), "The United States is 9th, at 180", font=F(22), fill="#c2410c", anchor="lm")
d.text((74, y + 58), "13 destinations behind Singapore. Vietnam is 85th (50). Afghanistan remains last.", font=F(18, False), fill=xl.INK, anchor="lm")
y += 108

xl.notes(
    d,
    [
        "Source: Henley Passport Index live ranking as of 24 Nov 2026 (IATA Timatic data),",
        "reported by Henley & Partners coverage the same week. Score = visa-free + visa on arrival + eTA;",
        "not the right to live or work. *Canada shares 6th; Australia shares 7th. 199 passports, 227 destinations.",
    ],
    y,
    x=54,
    size=15,
    gap=21,
)
xl.watermark(d, W, H, color="#8a8175")
assert not os.path.exists(OUT) or "force" in sys.argv
im.save(OUT)
print("SAVED", OUT, "content_y", y)
