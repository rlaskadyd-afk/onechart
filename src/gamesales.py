from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import sys, os
sys.path.insert(0, str(ROOT / "src"))
import xl
from PIL import Image, ImageDraw
F = xl.F

OUT = str(ROOT / "infographic-63.png")
W, H = 1080, 1720
im = Image.new("RGB", (W, H), "#fffdf8")
d = ImageDraw.Draw(im)

GOLD = "#a8620a"
MC = "#128a43"
GTA = "#1b62d6"
NIN = "#d3302f"
IND = "#7c3aed"
AAA = "#0f766e"
INK = xl.INK

d.text((54, 36), "The Best-Selling Games of All Time", font=F(44), fill=INK)
d.text((54, 96), "Publisher-reported copies, all editions of the same game  ·  late 2026", font=F(20, False), fill=xl.SUB)

# ----- hero: Tetris vs Minecraft -----
y = 136
hw, gap = 470, 16
hx0 = 54

def hero(x, fill, outline, kicker, kcol, name, big, bcol, cap):
    d.rounded_rectangle((x, y, x + hw, y + hh), radius=18, fill=fill, outline=outline, width=2)
    d.text((x + 24, y + 18), kicker, font=F(16, False), fill=kcol, anchor="lt")
    d.text((x + 24, y + 46), name, font=F(34), fill=INK, anchor="lt")
    d.text((x + 24, y + 90), big, font=F(48), fill=bcol, anchor="lt")
    d.text((x + 24, y + 148), cap, font=F(16, False), fill=xl.SUB, anchor="lt")

hh = 184
hero(hx0, "#fff7ed", "#f5c07a",
     "If you count every version", GOLD, "Tetris", "520M", GOLD,
     "as of 2022  ·  first sold in 1988")
hero(hx0 + hw + gap, "#ecfdf5", "#6ee7b7",
     "If you count one title only", MC, "Minecraft", "425M", MC,
     "Sep 2026  ·  full release in 2011")
y += hh + 18

d.text((54, y), "Everything after that, in official copies sold", font=F(20), fill=INK)
# legend
lx = 54 + d.textlength("Everything after that, in official copies sold", font=F(20)) + 22
ly = y + 2
for col, lab in ((GTA, "Take-Two"), (NIN, "Nintendo"), (IND, "Indie"), (AAA, "Other")):
    d.ellipse((lx, ly + 4, lx + 12, ly + 16), fill=col)
    d.text((lx + 16, ly + 1), lab, font=F(15, False), fill=xl.SUB)
    lx += 16 + d.textlength(lab, font=F(15, False)) + 16
y += 34

# table from #3
rows = [
    ("3", "Grand Theft Auto V", "2013", 235, "235M", GTA, "Nov 2026  ·  nearly"),
    ("4", "Red Dead Redemption 2", "2018", 89, "89M", GTA, "Nov 2026  ·  over"),
    ("5", "Wii Sports", "2006", 82.9, "82.9M", NIN, "bundled with the Wii, except in Japan"),
    ("6", "Mario Kart 8 / Deluxe", "2014", 80.46, "80.46M", NIN, "Wii U 8.46M + Deluxe 72.00M, Sep 2026"),
    ("7", "PUBG: Battlegrounds", "2017", 75, "75M", AAA, "paid copies before free-to-play, Jan 2022"),
    ("8", "Terraria", "2011", 70, "70M", IND, "May 2026"),
    ("9", "The Elder Scrolls V: Skyrim", "2011", 65, "65M", AAA, "Jul 2026  ·  over"),
    ("9", "The Witcher 3: Wild Hunt", "2015", 65, "65M", AAA, "Sep 2026  ·  over"),
    ("11", "Super Mario Bros.", "1985", 58, "58M", NIN, "all ports combined"),
    ("11", "Human: Fall Flat", "2016", 58, "58M", IND, "Curve Games, 2026"),
    ("13", "Animal Crossing: New Horizons", "2020", 50.63, "50.63M", NIN, "Sep 2026"),
    ("14", "Stardew Valley", "2016", 50, "50M", IND, "Feb 2026"),
    ("15", "Pokémon Red / Blue / Yellow", "1996", 47.44, "47.44M", NIN, "incl. Yellow and 3DS Virtual Console"),
]

X_RK, X_NM, X_BAR = 54, 104, 500
BAR_W = 390
MAXV = 235.0
RH = 64

d.text((X_RK, y), "#", font=F(15), fill=xl.MUTE)
d.text((X_NM, y), "Game", font=F(15), fill=xl.MUTE)
d.text((X_BAR, y), "Copies sold  (bars scaled to GTA V)", font=F(15), fill=xl.MUTE)
y += 24
d.line((54, y, W - 54, y), fill="#ece7dc", width=2)
y += 4

for i, (rk, nm, yr, val, disp, col, note) in enumerate(rows):
    row_y = y
    if i % 2 == 0:
        d.rectangle((54, row_y, W - 54, row_y + RH), fill="#faf8f3")
    d.text((X_RK + 16, row_y + RH / 2), rk, font=F(20), fill=xl.MUTE, anchor="mm")
    d.text((X_NM, row_y + 8), nm, font=F(21), fill=INK)
    d.text((X_NM, row_y + 36), f"{yr}  ·  {note}", font=F(14, False), fill=xl.MUTE)
    bw = val / MAXV * BAR_W
    by0, by1 = row_y + 18, row_y + 46
    d.rounded_rectangle((X_BAR, by0, X_BAR + BAR_W, by1), radius=7, fill="#efebe3")
    if bw > 6:
        d.rounded_rectangle((X_BAR, by0, X_BAR + bw, by1), radius=7, fill=col)
    d.text((W - 54, row_y + RH / 2), disp, font=F(22), fill=col, anchor="rm")
    y += RH

# GTA VI callout
y += 12
d.rounded_rectangle((54, y, W - 54, y + 88), radius=16, fill="#eff6ff", outline="#93c5fd", width=2)
d.text((74, y + 26), "GTA VI is already on the all-time list", font=F(22), fill=GTA, anchor="lm")
d.text((74, y + 60), "32.5 million copies by the end of launch day, 19 Nov 2026 — already 30th all time.", font=F(17, False), fill=INK, anchor="lm")
y += 106

ny = xl.notes(
    d,
    [
        "Sources: Tetris.com (all versions, 2022); Xbox Wire / GamesRadar+ (Minecraft, Sep 2026);",
        "Take-Two Nov 2026 presentation (GTA V, RDR2) and 19 Nov launch release (GTA VI);",
        "Nintendo IR to 30 Sep 2026 (MK8, Animal Crossing, Wii Sports); Re-Logic (Terraria, May 2026);",
        "Bethesda (Skyrim, Jul 2026); CD Projekt (Witcher 3, Sep 2026); Curve Games (Human: Fall Flat, 2026);",
        "ConcernedApe (Stardew Valley, Feb 2026). PUBG is a paid-copies floor from Jan 2022. All figures are official floors.",
    ],
    y,
    x=54,
    size=14,
    gap=20,
)
H2 = ny + 62
im = im.crop((0, 0, W, H2))
d = ImageDraw.Draw(im)
xl.watermark(d, W, H2, color="#8a8175")
assert not os.path.exists(OUT) or "force" in sys.argv
im.save(OUT)
print("SAVED", OUT, "content_y", y, "H", H2)
