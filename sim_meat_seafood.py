#!/usr/bin/env python3
from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
"""Meat vs. Seafood (1990 -> 2024) | onechart editorial data animation. Run: python3 -I sim_meat_seafood.py [--preview t1 t2 ...]"""
import json, math, os, sys, subprocess, wave, multiprocessing as mp
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = str(ROOT); DD = BASE + '/meat-seafood-data'
OUT = BASE + '/video-meat-seafood.mp4'; WAV = DD + '/meat_seafood_audio.wav'
W, H, FPS, SS = 720, 1280, 60, 2
T_TL0, T_TL1, T_ST0, T_ST1, T_END = 4.0, 20.4, 21.0, 46.0, 52.0

# ---------------------------------------------------------------- data
D = json.load(open(DD + '/processed.json')); R = D['countries']; YEARS = D['years']; NY = len(YEARS); N = len(R)
Y_START, Y_LAST = YEARS[0], YEARS[-1]
LG = np.array([r['meat'] for r in R]); TF = np.array([r['fish'] for r in R]); POP = np.array([r['pop'] for r in R])  # LG=meat kg, TF=seafood kg
ISO3 = [r['iso3'] for r in R]; ISO2 = [r['iso2'].lower() for r in R]; NAME = [r['name'] for r in R]; IDX = {c: i for i, c in enumerate(ISO3)}
import csv as _csv
def _world(f, col):
    for r in _csv.DictReader(open(DD + '/' + f)):
        if r['Entity'] == 'World' and int(r['Year']) == Y_LAST: return float(r[col])
RICH = _world('meat-supply-per-person.csv', 'Per capita consumption of meat'); REPL = _world('fish-and-seafood-consumption-per-capita.csv', 'Fish and seafood supply per person')

def interp(arr, u):
    i = min(max(int(math.floor(u)), 0), NY - 2); t = u - i
    p0 = arr[:, max(i - 1, 0)]; p1 = arr[:, i]; p2 = arr[:, i + 1]; p3 = arr[:, min(i + 2, NY - 1)]
    return 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)

def quad_of(lg, tf):  # 0 TL ocean lovers, 1 TR surf&turf, 2 BL plant-powered, 3 BR pure carnivores
    rich = lg >= RICH; hi = tf >= REPL
    return np.where(hi, np.where(rich, 1, 0), np.where(rich, 3, 2))
Q_NAMES = ['Ocean lovers', 'Surf & turf', 'Plant-powered', 'Pure carnivores']
Q_TINT = [(216, 236, 233), (247, 232, 205), (226, 236, 213), (246, 222, 211)]
Q_INK = [(14, 112, 118), (170, 101, 18), (72, 122, 52), (184, 70, 43)]
Q0 = np.bincount(quad_of(LG[:, 0], TF[:, 0]), minlength=4); Q1 = np.bincount(quad_of(LG[:, -1], TF[:, -1]), minlength=4)

# ---------------------------------------------------------------- layout (1x units)
BG = (250, 246, 238); INK = (43, 33, 27); INK2 = (84, 70, 60); MUTED = (138, 124, 110); CORAL = (14, 122, 130); STEAK = (192, 84, 52); HALO = (251, 248, 241); LINE = (222, 212, 196)
PX0, PY0, PX1, PY1 = 72, 178, 692, 958; PW, PH = PX1 - PX0, PY1 - PY0
LX0, LX1 = 0.0, math.sqrt(172.0); YT0, YT1 = 0.0, math.sqrt(104.0)
def bxy(lg, tf): return (np.sqrt(np.maximum(np.asarray(lg, dtype=float), 0)) - LX0) / (LX1 - LX0) * PW, (YT1 - np.sqrt(np.maximum(np.asarray(tf, dtype=float), 0))) / (YT1 - YT0) * PH
def scr(bx, by, cam):
    cx, cy, s = cam
    return PX0 + PW / 2 + (bx - cx) * s, PY0 + PH / 2 + (by - cy) * s
CAM0 = (PW / 2, PH / 2, 1.0)

# ---------------------------------------------------------------- fonts
FI = '/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf'
FS = '/usr/share/fonts/truetype/sand-box/custom/Source Serif Pro/SourceSerifPro-Bold.ttf'
_fc = {}
def font(kind, size, wt=700):
    size = int(round(size * SS)); k = (kind, size, wt)
    if k not in _fc:
        if kind == 'i':
            f = ImageFont.truetype(FI, size); f.set_variation_by_axes([min(32, max(14, size / SS)), wt])
        else: f = ImageFont.truetype(FS, size)
        _fc[k] = f
    return _fc[k]
def fit(text, kind, maxw, size, wt=700):
    while size > 9 and font(kind, size, wt).getlength(text) > maxw * SS: size -= 0.5
    return font(kind, size, wt)
def clip01(x): return max(0.0, min(1.0, x))
def lerp(a, b, t): return a + (b - a) * t
def ease(k): k = clip01(k); return 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2
def eout(k): k = clip01(k); return 1 - (1 - k) ** 3
def ramp(t, a, b): return clip01((t - a) / (b - a)) if b > a else float(t >= a)
def S(v): return v * SS
def SI(v): return max(1, int(round(v * SS)))
def txt(d, xy, s, f, fill, anchor='la', alpha=255, stroke=0, sfill=BG):
    alpha = int(max(0, min(255, alpha)))
    if alpha <= 1: return
    x, y = S(xy[0]), S(xy[1]); sw = int(stroke * SS)
    if alpha >= 254:
        if sw: d.text((x, y), s, font=f, fill=tuple(fill[:3]), anchor=anchor, stroke_width=sw, stroke_fill=tuple(sfill[:3]))
        else: d.text((x, y), s, font=f, fill=tuple(fill[:3]), anchor=anchor)
        return
    img = d._target
    l, t_, r_, b_ = d.textbbox((x, y), s, font=f, anchor=anchor, stroke_width=sw)
    l, t_ = int(math.floor(l)) - 2, int(math.floor(t_)) - 2; r_, b_ = int(math.ceil(r_)) + 2, int(math.ceil(b_)) + 2
    if r_ <= l or b_ <= t_: return
    sc = alpha / 255.0
    if sw:
        m = Image.new('L', (r_ - l, b_ - t_), 0); ImageDraw.Draw(m).text((x - l, y - t_), s, font=f, fill=255, anchor=anchor, stroke_width=sw, stroke_fill=255)
        img.paste(tuple(sfill[:3]), (l, t_), m.point(lambda p: int(p * sc)))
    m = Image.new('L', (r_ - l, b_ - t_), 0); ImageDraw.Draw(m).text((x - l, y - t_), s, font=f, fill=255, anchor=anchor)
    img.paste(tuple(fill[:3]), (l, t_), m.point(lambda p: int(p * sc)))
def mkdraw(img):
    d = ImageDraw.Draw(img, 'RGBA'); d._target = img; return d
def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle([S(box[0]), S(box[1]), S(box[2]), S(box[3])], radius=S(rad), fill=fill, outline=outline, width=int(width * SS))
def dashed(d, p0, p1, col, w, dash=7, gap=5):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0)
    if L < 1e-6: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L; s = 0.0
    while s < L:
        e = min(L, s + dash); d.line([S(x0 + ux * s), S(y0 + uy * s), S(x0 + ux * e), S(y0 + uy * e)], fill=col, width=int(w * SS)); s = e + gap
from decimal import Decimal, ROUND_HALF_UP
def f2(x): return str(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))
def fmt_k(v): return '$' + str(Decimal(repr(float(v) / 1000)).quantize(Decimal('0.1'), ROUND_HALF_UP)) + 'k'

# ---------------------------------------------------------------- sprites
_flag_src = {}
def flag_img(i):
    if i not in _flag_src:
        im = Image.open(f'{DD}/flags/{ISO2[i]}.png').convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, im); w, h = im.size; m = min(w, h)
        _flag_src[i] = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m))
    return _flag_src[i]
_spr = {}
def sprite(i, r2, ring=None):
    """r2 = radius in supersampled px (int)."""
    key = (i, r2, ring)
    if key in _spr: return _spr[key]
    k = 3; pad = max(4, int(r2 * 0.35)) + 3; Dm = 2 * r2 + 2 * pad; B = Dm * k; c = B / 2
    img = Image.new('RGBA', (B, B), (0, 0, 0, 0))
    sh = Image.new('L', (B, B), 0); ImageDraw.Draw(sh).ellipse([c - r2 * k, c - r2 * k + 1.6 * k, c + r2 * k, c + r2 * k + 1.6 * k], fill=80)
    sh = sh.filter(ImageFilter.GaussianBlur(2.2 * k)); img.paste((30, 30, 40, 255), (0, 0), sh)
    dr = ImageDraw.Draw(img)
    rr = r2 * k
    if ring: dr.ellipse([c - rr - 3.2 * k * SS / 2, c - rr - 3.2 * k * SS / 2, c + rr + 3.2 * k * SS / 2, c + rr + 3.2 * k * SS / 2], fill=ring + (255,))
    dr.ellipse([c - rr, c - rr, c + rr, c + rr], fill=(255, 255, 255, 255))
    bw = max(1.6, r2 * 0.13) * k; fr = int(rr - bw)
    if fr > 2:
        fl = flag_img(i).resize((2 * fr, 2 * fr), Image.LANCZOS); mk = Image.new('L', (2 * fr, 2 * fr), 0)
        ImageDraw.Draw(mk).ellipse([0, 0, 2 * fr - 1, 2 * fr - 1], fill=255)
        img.paste(fl, (int(c - fr), int(c - fr)), mk)
    img = img.resize((Dm, Dm), Image.LANCZOS)
    if len(_spr) > 20000: _spr.clear()
    _spr[key] = img; return img
def paste(dst, spr, cx, cy):
    w, h = spr.size; x = int(round(cx - w / 2)); y = int(round(cy - h / 2)); W2, H2 = dst.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W2), min(y + h, H2)
    if x1 <= x0 or y1 <= y0: return
    sp = spr if (x0 == x and y0 == y and x1 == x + w and y1 == y + h) else spr.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    if dst.mode == 'RGBA': dst.alpha_composite(sp, (x0, y0))
    else: dst.paste(sp, (x0, y0), sp)
BASE_R = 4.6 + 9.4 * np.clip((np.log10(POP) - 5.6) / (9.16 - 5.6), 0, 1)

# ---------------------------------------------------------------- stories
FEAT = ['ISL', 'JPN', 'KOR', 'CHN', 'USA', 'ARG', 'IND']
def v(c, y): i = IDX[c]; return R[i]['meat'][y - Y_START], R[i]['fish'][y - Y_START]
def f1(x): return str(Decimal(repr(float(x))).quantize(Decimal('0.1'), ROUND_HALF_UP))
def rank(c, k):
    return 1 + sum(1 for r in R if r[k][-1] > R[IDX[c]][k][-1])
assert rank('ISL', 'fish') == 1 and rank('USA', 'meat') == 1
_j0, _j1 = v('JPN', Y_START), v('JPN', Y_LAST); _k1 = v('KOR', Y_LAST); _c0, _c1 = v('CHN', Y_START), v('CHN', Y_LAST)
assert _k1[0] > _j1[0] and _k1[1] > _j1[1]
assert int(quad_of(_c0[0], _c0[1])) == 2 and int(quad_of(_c1[0], _c1[1])) == 1 and int(quad_of(*v('KOR', Y_START))) == 0
_mn = R[IDX['MNG']]['fish'][-1]; assert _mn < v('ARG', Y_LAST)[1]
STORIES = [
    dict(iso='ISL', head="The world's biggest seafood eaters", note=f'{f1(v("ISL", Y_LAST)[1])} kg of seafood per person a year, #1 of all {N} countries'),
    dict(iso='JPN', head='The sushi nation now eats less fish', note=f'Seafood down {round((1 - _j1[1] / _j0[1]) * 100)}% since {Y_START}, while meat went up {round((_j1[0] / _j0[0] - 1) * 100)}%'),
    dict(iso='KOR', head='Swam straight into Surf & turf', note=f'Now ahead of Japan on both: {f1(_k1[0])} vs {f1(_j1[0])} kg meat, {f1(_k1[1])} vs {f1(_j1[1])} kg seafood'),
    dict(iso='CHN', head='Jumped two zones in one generation', note=f'From Plant-powered to Surf & turf: meat x{_c1[0] / _c0[0]:.1f}, seafood x{_c1[1] / _c0[1]:.1f}'),
    dict(iso='USA', head='#1 meat eater on the chart', note=f'{f1(v("USA", Y_LAST)[0])} kg a person, about {v("USA", Y_LAST)[0] / RICH:.1f}x the world average of {f1(RICH)} kg'),
    dict(iso='ARG', head='Steak country, barely any fish', note=f'{f1(v("ARG", Y_LAST)[0])} kg of meat, {f1(v("ARG", Y_LAST)[1])} kg of seafood. Mongolia: just {f1(_mn)} kg of seafood'),
    dict(iso='IND', head='The Plant-powered giant', note=f'{f1(v("IND", Y_LAST)[0])} kg of meat a year, about 1/{round(v("USA", Y_LAST)[0] / v("IND", Y_LAST)[0])} of what the US eats'),
]
NS = len(STORIES); SEG = (T_ST1 - T_ST0) / NS; CW, CH = PW - 24, 196
for k, st in enumerate(STORIES):
    i = IDX[st['iso']]; st['i'] = i; st['t0'] = T_ST0 + k * SEG; st['t1'] = st['t0'] + SEG
    bx, by = bxy(LG[i], TF[i]); st['bx'], st['by'] = bx, by
    st['top'] = by[-1] > PH * 0.5  # card on top when country is in lower half
    x0, x1, y0, y1 = bx.min() - 40, bx.max() + 40, by.min() - 34, by.max() + 34
    if st['top']: ry0, ry1 = CH + 34, PH - 22
    else: ry0, ry1 = 22, PH - CH - 34
    rx0, rx1 = 24, PW - 24
    s = min((rx1 - rx0) / (x1 - x0), (ry1 - ry0) / (y1 - y0)); s = max(1.5, min(2.8, s))
    cx = (x0 + x1) / 2 - ((rx0 + rx1) / 2 - PW / 2) / s; cy = (y0 + y1) / 2 - ((ry0 + ry1) / 2 - PH / 2) / s
    mx, my = 0.0, 0.0
    cx = min(max(cx, PW / (2 * s) - mx), PW - PW / (2 * s) + mx); cy = min(max(cy, PH / (2 * s) - my), PH - PH / (2 * s) + my)
    st['cam'] = (cx, cy, s); st['q'] = int(quad_of(LG[i, -1], TF[i, -1]))
    st['vals'] = (R[i]['meat'][0], R[i]['meat'][-1], R[i]['fish'][0], R[i]['fish'][-1])
CAM_KEYS = [(T_ST0 - 0.001, CAM0)] + [(st['t0'] + 1.05, st['cam']) for st in STORIES] + [(T_ST1 + 1.2, CAM0)]
MOVE_STARTS = [st['t0'] for st in STORIES] + [T_ST1]
def cam_at(t):
    if t <= T_ST0: return CAM0
    if t >= T_ST1 + 1.2: return CAM0
    # segment k: move from previous cam starting at MOVE_STARTS[k] to CAM_KEYS[k+1]
    k = max(j for j in range(len(MOVE_STARTS)) if MOVE_STARTS[j] <= t)
    a = CAM_KEYS[k][1]; b = CAM_KEYS[k + 1][1]; t0 = MOVE_STARTS[k]; t1 = CAM_KEYS[k + 1][0]
    e = ease((t - t0) / (t1 - t0))
    ls = lerp(math.log(a[2]), math.log(b[2]), e)
    # zoom-aware path: interpolate centre, slight zoom dip on long pans
    dist = math.hypot(b[0] - a[0], b[1] - a[1]); dip = min(0.35, dist / 900) * math.sin(math.pi * e)
    return (lerp(a[0], b[0], e), lerp(a[1], b[1], e), math.exp(ls - dip))
def story_at(t):
    for st in STORIES:
        if st['t0'] <= t < st['t1']: return st
    return None
def focus_amt(t):
    if t < T_ST0 or t > T_ST1 + 1.2: return 0.0
    return ramp(t, T_ST0, T_ST0 + 0.9) * (1 - ramp(t, T_ST1, T_ST1 + 0.9))
def year_u(t):
    if t < T_TL0: return 0.0
    if t >= T_TL1: return float(NY - 1)
    k = (t - T_TL0) / (T_TL1 - T_TL0); e = 0.5 - 0.5 * math.cos(math.pi * k)
    return (0.4 * k + 0.6 * e) * (NY - 1)

# ---------------------------------------------------------------- static-ish pieces
def card_image(st):
    key = ('card', st['iso'])
    if key in _spr: return _spr[key]
    pad = 18; Wc, Hc = S(CW + 2 * pad), S(CH + 2 * pad)
    img = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0))
    sh = Image.new('L', (Wc, Hc), 0); ImageDraw.Draw(sh).rounded_rectangle([S(pad), S(pad + 4), S(pad + CW), S(pad + CH + 4)], radius=S(18), fill=60)
    sh = sh.filter(ImageFilter.GaussianBlur(S(9))); img.paste((20, 24, 39, 255), (0, 0), sh)
    d = mkdraw(img); ox, oy = pad, pad
    def T(xy, *a, **k): txt(d, (xy[0] + ox, xy[1] + oy), *a, **k)
    rrect(d, (ox, oy, ox + CW, oy + CH), 18, fill=(255, 253, 249, 255), outline=LINE + (255,), width=1)
    q = st['q']; i = st['i']
    fs = sprite(i, int(S(19))); img.alpha_composite(fs, (int(S(ox + 18 + 19) - fs.size[0] / 2), int(S(oy + 16 + 19) - fs.size[1] / 2)))
    T((66, 35), NAME[i], font('i', 22, 800), INK, 'lm')
    cf = font('i', 12.5, 700); cwid = cf.getlength(Q_NAMES[q]) / SS + 22
    rrect(d, (ox + CW - 16 - cwid, oy + 22, ox + CW - 16, oy + 48), 13, fill=Q_TINT[q] + (255,))
    T((CW - 16 - cwid / 2, 35), Q_NAMES[q], cf, Q_INK[q], 'mm')
    T((18, 64), st['head'], fit(st['head'], 's', CW - 36, 27), INK, 'la')
    t0, t1, g0, g1 = st['vals']
    for cx_, lab, a_, b_ in ((18, f'Meat, kg per person, {Y_START} → {Y_LAST}', f1(t0), f1(t1)),
                              (318, f'Seafood, kg per person, {Y_START} → {Y_LAST}', f1(g0), f1(g1))):
        T((cx_, 108), lab, font('i', 12, 600), MUTED, 'la')
        fa = font('i', 27, 800); T((cx_, 126), a_, fa, (178, 166, 150), 'la'); wa = fa.getlength(a_) / SS
        T((cx_ + wa + 8, 126), '→', font('i', 22, 600), (178, 166, 150), 'la')
        T((cx_ + wa + 36, 126), b_, fa, STEAK if cx_ == 18 else CORAL, 'la')
    d.line([S(ox + 18), S(oy + 166), S(ox + CW - 18), S(oy + 166)], fill=LINE + (255,), width=SI(1))
    T((18, 180), st['note'], fit(st['note'], 'i', CW - 36, 13.5, 500), INK2, 'lm')
    _spr[key] = (img, pad); return _spr[key]

def paste_alpha(dst, img, x, y, a):
    if a <= 0.003: return
    if a < 0.997:
        img = img.copy(); al = img.getchannel('A').point(lambda p: int(p * a)); img.putalpha(al)
    paste(dst, img, x + img.size[0] / 2, y + img.size[1] / 2)

# ---------------------------------------------------------------- frame
def render(t):
    img = Image.new('RGB', (S(W), S(H)), BG); d = mkdraw(img)
    cam = cam_at(t); fa = focus_amt(t); st = story_at(t); u = year_u(t)
    lg = interp(LG, u); tf = interp(TF, u)
    outro = ramp(t, T_ST1 + 0.7, T_ST1 + 1.4)
    # ---- plot layer
    pl = Image.new('RGB', (S(PW), S(PH)), BG); pd = mkdraw(pl)
    def P(x, y): return x - PX0, y - PY0  # screen -> plot-local (1x)
    bxr, byr = bxy(RICH, REPL); sxr, syr = scr(bxr, byr, cam); lx, ly = P(sxr, syr)
    # domain edges
    dx0, dy0 = P(*scr(0, 0, cam)); dx1, dy1 = P(*scr(PW, PH, cam))
    quads = [(dx0, dy0, lx, ly), (lx, dy0, dx1, ly), (dx0, ly, lx, dy1), (lx, ly, dx1, dy1)]
    for q, (a, b, c, e) in enumerate(quads):
        if c > a and e > b: pd.rectangle([S(a), S(b), S(c), S(e)], fill=Q_TINT[q] + (165,))
    # grid
    s = cam[2]
    yt = [5, 10, 20, 40, 60, 80, 100] if s < 1.7 else [2, 5, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    for yv in yt:
        yy = P(0, scr(0, bxy(0, yv)[1], cam)[1])[1]
        if 0 <= yy <= PH: pd.line([S(max(0, dx0)), S(yy), S(min(PW, dx1)), S(yy)], fill=INK + (20,), width=SI(1))
    xt = [10, 25, 50, 75, 100, 125, 150] + ([5, 35, 60, 90, 110, 140] if s >= 1.7 else [])
    for xv in xt:
        xx = P(scr(bxy(xv, 0)[0], 0, cam)[0], 0)[0]
        if 0 <= xx <= PW: pd.line([S(xx), S(max(0, dy0)), S(xx), S(min(PH, dy1))], fill=INK + (20,), width=SI(1))
    # big year (behind bubbles)
    yr = YEARS[int(math.floor(u + 1e-6))]; ya = 255 * (1 - fa)
    if ya > 2: txt(pd, (PW / 2, PH * 0.47), str(yr), font('i', 150, 800), INK, 'mm', alpha=ya * 0.07)
    # dividers
    pulse = 0.0 if t > 4.3 else ramp(t, 1.9, 2.3) * (1 - ramp(t, 3.9, 4.3))
    if 0 <= lx <= PW: dashed(pd, (lx, max(0, dy0)), (lx, min(PH, dy1)), STEAK + (200,), 2.0, 8, 6)
    if 0 <= ly <= PH:
        if pulse > 0: pd.line([S(max(0, dx0)), S(ly), S(min(PW, dx1)), S(ly)], fill=CORAL + (int(60 * pulse),), width=SI(10))
        dashed(pd, (max(0, dx0), ly), (min(PW, dx1), ly), CORAL + (235,), 2.2 + 1.2 * pulse, 9, 6)
    # quadrant labels (intro reveal)
    qf = font('i', 15, 800); QBOX = []
    for q, (a, b, c, e) in enumerate(quads):
        a, b, c, e = max(a, 0), max(b, 0), min(c, PW), min(e, PH)
        if c - a < 140 or e - b < 40: continue
        rv = eout(ramp(t, 0.10 + 0.22 * q, 0.50 + 0.22 * q)); al = 255 * rv * (1 - 0.85 * fa)
        qw = qf.getlength(Q_NAMES[q]) / SS
        QBOX.append((a + 4, b + 4, a + qw + 16, b + 30) if q == 0 else (c - qw - 16, b + 4, c - 4, b + 30) if q == 1 else (a + 4, e - 30, a + qw + 16, e - 4) if q == 2 else (c - qw - 16, e - 30, c - 4, e - 4))
        if al < 3: continue
        dy = (1 - rv) * 8
        if q == 0: txt(pd, (a + 10, b + 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'la', al)
        if q == 1: txt(pd, (c - 10, b + 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'ra', al)
        if q == 2: txt(pd, (a + 10, e - 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'ld', al)
        if q == 3: txt(pd, (c - 10, e - 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'rd', al)
    # ---- bubbles
    bx, by = bxy(lg, tf); sx, sy = scr(bx, by, cam); sx, sy = sx - PX0, sy - PY0
    rscale = cam[2] ** 0.55
    fi = st['i'] if st is not None else -1
    order = np.argsort(-BASE_R)
    feat_idx = [IDX[c] for c in FEAT]
    occupied = []  # label boxes (plot-local 1x)
    drawn = []
    for i in order:
        if i == fi: continue
        r = BASE_R[i] * rscale
        if sx[i] < -r - 6 or sx[i] > PW + r + 6 or sy[i] < -r - 6 or sy[i] > PH + r + 6: continue
        paste(pl, sprite(i, int(round(S(r)))), S(sx[i]), S(sy[i])); drawn.append(i)
    # labels
    zoomed = cam[2] > 1.25
    occupied += [(sx[i] - BASE_R[i] * rscale, sy[i] - BASE_R[i] * rscale, sx[i] + BASE_R[i] * rscale, sy[i] + BASE_R[i] * rscale) for i in feat_idx + ([fi] if fi >= 0 else [])]
    occupied += QBOX
    if 0 <= ly <= PH: occupied.append((min(PW, dx1) - 175, ly - 24, min(PW, dx1), ly - 3))
    if 0 <= lx <= PW and fa < 0.99: occupied.append((lx - 75, max(0, dy0) + 28, lx + 75, max(0, dy0) + 52))
    if outro > 0: occupied.append((PW / 2 - 250, 50, PW / 2 + 250, 150))
    FOC = None
    if st is not None:
        i = fi; r = BASE_R[i] * rscale * 1.35; f_ = font('i', 15, 800); tw = f_.getlength(NAME[i]) / SS
        lyx = sy[i] + r + 8; lxx = min(max(sx[i], tw / 2 + 14), PW - tw / 2 - 14)
        if st['top'] and lyx + 24 > PH - 6: lyx = sy[i] - r - 32
        if not st['top'] and lyx + 24 > PH - 12 - CH - 6: lyx = sy[i] - r - 32
        FOC = (r, lxx, lyx, tw)
        occupied.append((lxx - tw / 2 - 10, lyx - 2, lxx + tw / 2 + 10, lyx + 26)); occupied.append((sx[i] - r - 8, sy[i] - r - 8, sx[i] + r + 8, sy[i] + r + 8))
        tx0, ty0 = scr(st['bx'][0], st['by'][0], cam); tx0, ty0 = tx0 - PX0, ty0 - PY0
        occupied.append((tx0 - 18, ty0 - 24, tx0 + 18, ty0 + 4))
    if st is not None or fa > 0:
        cy0 = 12 if (st and st['top']) else PH - 12 - CH
        occupied.append((0, cy0 - 6, PW, cy0 + CH + 6))
    bub_boxes = [(sx[j] - BASE_R[j] * rscale, sy[j] - BASE_R[j] * rscale, sx[j] + BASE_R[j] * rscale, sy[j] + BASE_R[j] * rscale) for j in drawn]
    def try_label(i, f, col, al, halo=True, avoid=False):
        r = BASE_R[i] * rscale; tw = f.getlength(NAME[i]) / SS; th = f.size / SS
        for (ax, ay, anc) in ((sx[i] + r + 4, sy[i], 'lm'), (sx[i] - r - 4, sy[i], 'rm'), (sx[i], sy[i] - r - 3, 'md'), (sx[i], sy[i] + r + 3, 'ma')):
            if anc == 'lm': box = (ax, ay - th / 2, ax + tw, ay + th / 2)
            elif anc == 'rm': box = (ax - tw, ay - th / 2, ax, ay + th / 2)
            elif anc == 'md': box = (ax - tw / 2, ay - th, ax + tw / 2, ay)
            else: box = (ax - tw / 2, ay, ax + tw / 2, ay + th)
            if box[0] < 4 or box[2] > PW - 4 or box[1] < 4 or box[3] > PH - 4: continue
            box = (box[0] - 3, box[1] - 1.5, box[2] + 3, box[3] + 1.5)
            if any(not (box[2] < o[0] or box[0] > o[2] or box[3] < o[1] or box[1] > o[3]) for o in occupied): continue
            if avoid and any(j != i and not (box[2] < o[0] or box[0] > o[2] or box[3] < o[1] or box[1] > o[3]) for j, o in zip(drawn, bub_boxes)): continue
            occupied.append(box); txt(pd, (ax, ay), NAME[i], f, col, anc, al, stroke=2.2 if halo else 0, sfill=HALO); return True
        return False
    for i in feat_idx:
        if i != fi: try_label(i, font('i', 12.5, 800), INK, 255)
    if zoomed:
        others = sorted([i for i in drawn if i not in feat_idx], key=lambda j: -POP[j])
        za = 255 * clip01((cam[2] - 1.25) / 0.3)
        for i in others: try_label(i, font('i', 11, 600), INK2, za, avoid=True)
    elif t < T_ST0:
        for i in sorted([i for i in drawn if POP[i] > 1e8 and i not in feat_idx], key=lambda j: -POP[j]):
            try_label(i, font('i', 11, 600), INK2, 230, avoid=True)
    # small divider tags
    if 0 <= ly <= PH:
        tg = f'World avg seafood: {round(REPL)} kg'; tf_ = font('i', 11.5, 700); xr = min(PW, dx1) - 10
        tw = tf_.getlength(tg) / SS
        rrect(pd, (xr - tw - 12, ly - 22, xr, ly - 5), 8, fill=(255, 253, 249, 225))
        txt(pd, (xr - 6, ly - 13.5), tg, tf_, CORAL, 'rm')
    if 0 <= lx <= PW and fa < 0.99 and outro < 0.01:
        tg = f'World avg meat: {round(RICH)} kg'; tf_ = font('i', 11, 700); tw = tf_.getlength(tg) / SS; yy = max(0, dy0) + 40
        rrect(pd, (lx - tw / 2 - 7, yy - 9, lx + tw / 2 + 7, yy + 9), 8, fill=(255, 253, 249, int(225 * (1 - fa))))
        txt(pd, (lx, yy), tg, tf_, STEAK, 'mm', 255 * (1 - fa))
    # dim + focus
    if fa > 0: pd.rectangle([0, 0, S(PW), S(PH)], fill=BG + (int(120 * fa),))
    if st is not None:
        i = fi; tr = clip01((t - st['t0'] - 0.55) / 1.0); tr = eout(tr)
        tx, ty = scr(st['bx'], st['by'], cam); tx, ty = tx - PX0, ty - PY0
        npts = 1 + tr * (NY - 1); kk = int(npts)
        pts = [(tx[j], ty[j]) for j in range(min(kk, NY))]
        if kk < NY and tr > 0: fr_ = npts - kk; pts.append((lerp(tx[kk - 1], tx[kk], fr_), lerp(ty[kk - 1], ty[kk], fr_)))
        qc = Q_INK[st['q']]
        if tr > 0:
            for a_, b_ in zip(pts[:-1], pts[1:]):
                d0 = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
                if d0 > 0.1: pd.line([S(a_[0]), S(a_[1]), S(b_[0]), S(b_[1])], fill=qc + (200,), width=SI(2.4))
            for j in range(0, min(kk, NY), 5):
                pd.ellipse([S(tx[j] - 2.6), S(ty[j] - 2.6), S(tx[j] + 2.6), S(ty[j] + 2.6)], fill=(255, 255, 255, 255), outline=qc + (255,), width=SI(1.4))
            txt(pd, (tx[0], ty[0] - 9), str(Y_START), font('i', 11.5, 800), qc, 'md', 255 * clip01(tr * 4), stroke=2.2, sfill=HALO)
        r = BASE_R[i] * rscale * 1.35
        pulse2 = 0.5 + 0.5 * math.sin((t - st['t0']) * 5)
        pd.ellipse([S(sx[i] - r - 6 - 3 * pulse2), S(sy[i] - r - 6 - 3 * pulse2), S(sx[i] + r + 6 + 3 * pulse2), S(sy[i] + r + 6 + 3 * pulse2)], fill=qc + (40,))
        paste(pl, sprite(i, int(round(S(r))), ring=qc), S(sx[i]), S(sy[i]))
        f = font('i', 15, 800); nm = NAME[i]; _, lxx, lyx, tw = FOC
        rrect(pd, (lxx - tw / 2 - 9, lyx, lxx + tw / 2 + 9, lyx + 24), 12, fill=INK + (235,))
        txt(pd, (lxx, lyx + 12), nm, f, (255, 255, 255), 'mm')
    # outro banner
    if outro > 0:
        oa = eout(ramp(t, T_ST1 + 1.0, T_ST1 + 1.6)); yb = 64 + (1 - oa) * 14
        bf = font('s', 33); bt = 'Where does your country land?'; bw = bf.getlength(bt) / SS
        rrect(pd, (PW / 2 - bw / 2 - 24, yb - 6, PW / 2 + bw / 2 + 24, yb + 76), 22, fill=(255, 253, 249, int(242 * oa)), outline=LINE + (int(255 * oa),), width=1)
        txt(pd, (PW / 2, yb + 22), bt, bf, INK, 'mm', 255 * oa)
        txt(pd, (PW / 2, yb + 54), f'Find your flag. Every dot is a real country in {Y_LAST}.', font('i', 13.5, 600), MUTED, 'mm', 255 * oa)
    # frame plot
    pd.rectangle([0, 0, S(PW) - 1, S(PH) - 1], outline=LINE + (255,), width=SI(1))
    img.paste(pl, (int(S(PX0)), int(S(PY0))))
    # cards (screen space, inside plot)
    for stc in STORIES:
        a_in = eout(ramp(t, stc['t0'] + 0.85, stc['t0'] + 1.25)); a_out = 1 - ramp(t, stc['t1'] - 0.32, stc['t1'] - 0.05)
        a = a_in * a_out
        if a <= 0.003: continue
        cimg, pad = card_image(stc); cy0 = PY0 + 12 if stc['top'] else PY1 - 12 - CH
        dy = (1 - a_in) * (-12 if stc['top'] else 12)
        paste_alpha(img, cimg, S(PX0 + 12 - pad), S(cy0 - pad + dy), a)
    # ---- axes (outside plot)
    tf8 = font('i', 12, 600)
    for yv in yt:
        yy = scr(0, bxy(0, yv)[1], cam)[1]
        if PY0 + 6 <= yy <= PY1 - 6: txt(d, (PX0 - 9, yy), f'{int(yv)}', tf8, INK2, 'rm')
    lastx = -99
    for xv in sorted(xt):
        xx = scr(bxy(xv, 0)[0], 0, cam)[0]
        if PX0 + 14 <= xx <= PX1 - 14 and xx - lastx > 30:
            txt(d, (xx, PY1 + 14), f'{xv}', tf8, INK2, 'mm'); lastx = xx
    txt(d, (PX0 - 54, PY0 - 14), '↑ Seafood, kg per person a year', font('i', 12.5, 700), CORAL, 'lm')
    txt(d, (PX1, PY1 + 33), 'Meat, kg per person a year (square-root scale) →', font('i', 12.5, 700), STEAK, 'rm')
    # ---- header
    txt(d, (36, 70), 'Meat vs. Seafood', font('s', 50), INK, 'ls')
    st_ = f'Who eats what across {N} countries ({Y_START} → {Y_LAST})'; txt(d, (36, 104), st_, fit(st_, 'i', W - 72, 19, 600), INK2, 'ls')
    txt(d, (36, 130), 'Each bubble is a country. Right = more meat. Up = more seafood.', font('i', 15, 500), MUTED, 'ls')
    # ---- intro replacement callout
    if pulse > 0:
        lyS = syr; cf = font('i', 13.5, 700); ct = f'Dashed lines = {Y_LAST} world averages: {round(RICH)} kg meat, {round(REPL)} kg seafood'
        tw = cf.getlength(ct) / SS; pa = eout(pulse); xL = PX0 + PW / 2 - tw / 2 - 12
        rrect(d, (xL, lyS + 10, xL + tw + 24, lyS + 38), 14, fill=INK + (int(235 * pa),))
        txt(d, (xL + 12 + tw / 2, lyS + 24), ct, cf, (255, 255, 255), 'mm', 255 * pa)
    # ---- slider
    sy0 = 1020; x0s, x1s = PX0 + 20, PX1 - 20
    d.rounded_rectangle([S(x0s), S(sy0 - 2), S(x1s), S(sy0 + 2)], radius=S(2), fill=LINE + (255,))
    kx = lerp(x0s, x1s, u / (NY - 1))
    d.rounded_rectangle([S(x0s), S(sy0 - 2), S(kx), S(sy0 + 2)], radius=S(2), fill=INK + (255,))
    for yv in (1990, 2000, 2010, 2020, Y_LAST):
        xx = lerp(x0s, x1s, (yv - Y_START) / (NY - 1))
        if abs(xx - kx) > 34: txt(d, (xx, sy0 + 17), str(yv), font('i', 11, 600), MUTED, 'mm')
    rrect(d, (kx - 30, sy0 - 13, kx + 30, sy0 + 13), 13, fill=INK + (255,))
    txt(d, (kx, sy0), str(yr), font('i', 15, 800), (255, 255, 255), 'mm')
    # ---- tally
    qn = np.bincount(quad_of(lg, tf), minlength=4)
    txt(d, (36, 1062), 'Countries in each zone' if outro < 0.5 else f'Countries in each zone, {Y_START} → {Y_LAST}', font('i', 12.5, 700), MUTED, 'lm')
    cw = (W - 72 - 3 * 8) / 4
    for q in range(4):
        x0c = 36 + q * (cw + 8); y0c, y1c = 1074, 1218
        hl = (st is not None and st['q'] == q) * fa
        rrect(d, (x0c, y0c, x0c + cw, y1c), 14, fill=Q_TINT[q] + (255,), outline=Q_INK[q] + (int(255 * hl),) if hl > 0.01 else None, width=2)
        txt(d, (x0c + 12, y0c + 20), Q_NAMES[q], fit(Q_NAMES[q], 'i', cw - 20, 13, 800), Q_INK[q], 'lm')
        if outro < 0.5:
            txt(d, (x0c + 12, y0c + 66), str(int(qn[q])), font('i', 44, 800), INK, 'lm')
            dlt = int(qn[q]) - int(Q0[q])
            if u > 0.3: txt(d, (x0c + 12, y0c + 104), (f'+{dlt}' if dlt > 0 else str(dlt)) + f' since {Y_START}', font('i', 12, 700), INK2, 'lm')
        else:
            oa = eout(ramp(t, T_ST1 + 0.9, T_ST1 + 1.5))
            f1 = font('i', 26, 800); a0 = str(int(Q0[q])); w0 = f1.getlength(a0) / SS
            txt(d, (x0c + 12, y0c + 66), a0, f1, (178, 166, 150), 'lm', 255 * oa)
            txt(d, (x0c + 16 + w0, y0c + 66), '→', font('i', 20, 600), (178, 166, 150), 'lm', 255 * oa)
            txt(d, (x0c + 42 + w0, y0c + 66), str(int(Q1[q])), font('i', 34, 800), Q_INK[q], 'lm', 255 * oa)
            txt(d, (x0c + 12, y0c + 104), f'{Y_START} → {Y_LAST}', font('i', 12, 700), INK2, 'lm', 255 * oa)
        frac = qn[q] / N
        d.rounded_rectangle([S(x0c + 12), S(y1c - 22), S(x0c + cw - 12), S(y1c - 16)], radius=S(3), fill=(255, 253, 249, 210))
        d.rounded_rectangle([S(x0c + 12), S(y1c - 22), S(x0c + 12 + (cw - 24) * frac), S(y1c - 16)], radius=S(3), fill=Q_INK[q] + (255,))
    # ---- footer
    txt(d, (36, H - 38), f'Source: FAO Food Balances via Our World in Data, {Y_START}–{Y_LAST}. {N} countries.', font('i', 10.5, 500), MUTED, 'ls')
    txt(d, (36, H - 23), 'Food supply per person (kg/yr), before household waste. FAO method update in 2010.', font('i', 10.5, 500), MUTED, 'ls')
    # watermark: 70% of the 18px used in sim_wealth_babies.py = 12.6px, drawn at 2x for crisp edges
    wf = ImageFont.truetype(FI, WM_PX * SS); wf.set_variation_by_axes([14, 500])
    d.text((S(W - 20), S(H - 23)), '@n3wyork_kim', font=wf, fill=WM_COL, anchor='rs')
    out = img.reduce(SS).convert('RGB')
    return out

WM_PX = 18 * 0.70; WM_COL = (176, 163, 147)
def render_frame(f): return render(f / FPS).tobytes()

# ---------------------------------------------------------------- audio
def synth():
    SR = 44100; n = int(T_END * SR) + SR; L = np.zeros(n); Rr = np.zeros(n)
    def add(t0, sig, gain=1.0, pan=0.0):
        i0 = int(t0 * SR); m = min(len(sig), n - i0)
        if m <= 0: return
        L[i0:i0 + m] += sig[:m] * gain * math.sqrt(0.5 * (1 - pan)); Rr[i0:i0 + m] += sig[:m] * gain * math.sqrt(0.5 * (1 + pan))
    def tt(dur): return np.arange(int(dur * SR)) / SR
    def marimba(fr, dur=0.5):
        x = tt(dur); env = np.exp(-x * 9) * (1 - np.exp(-x * 600))
        return env * (np.sin(2 * np.pi * fr * x) + 0.35 * np.sin(2 * np.pi * fr * 4 * x) * np.exp(-x * 30) + 0.15 * np.sin(2 * np.pi * fr * 10 * x) * np.exp(-x * 60))
    def tick(dur=0.06):
        x = tt(dur); rng = np.random.default_rng(1); nz = rng.standard_normal(len(x))
        return np.convolve(nz, np.ones(6) / 6, 'same') * np.exp(-x * 120) * 0.6 + np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 160) * 0.4
    def bell(fr, dur=2.2):
        x = tt(dur); env = np.exp(-x * 2.2) * (1 - np.exp(-x * 300))
        return env * (np.sin(2 * np.pi * fr * x) + 0.4 * np.sin(2 * np.pi * fr * 2.01 * x) * np.exp(-x * 2) + 0.18 * np.sin(2 * np.pi * fr * 3.0 * x) * np.exp(-x * 4))
    def whoosh(dur=0.9, seed=0):
        x = tt(dur); rng = np.random.default_rng(seed); nz = rng.standard_normal(len(x))
        out = np.zeros_like(nz); a = 0.0; y = 0.0
        cut = 0.02 + 0.18 * np.sin(np.pi * x / dur) ** 2
        for k in range(len(nz)): y += cut[k] * (nz[k] - y); out[k] = y
        return out * np.sin(np.pi * x / dur) ** 1.5 * 1.4
    def pop(fr=880, dur=0.18):
        x = tt(dur); f = fr * (1 + 0.6 * np.exp(-x * 40))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 26) * (1 - np.exp(-x * 900))
    # soft pad
    x = tt(T_END); pad = np.zeros_like(x)
    for fr, g in ((110, 1.0), (164.81, 0.7), (220, 0.5), (277.18, 0.35), (329.63, 0.25)):
        pad += g * np.sin(2 * np.pi * fr * x + 0.3 * np.sin(2 * np.pi * 0.13 * x)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * x + fr))
    pad *= np.clip(x / 2.5, 0, 1) * np.clip((T_END - x) / 2.5, 0, 1)
    add(0, pad, 0.012)
    # intro: quadrant reveals + replacement line
    for q, fr in enumerate((523.25, 659.25, 783.99, 1046.5)): add(0.10 + 0.22 * q, marimba(fr, 0.6), 0.18, -0.4 + 0.27 * q)
    add(1.70, bell(392, 1.6), 0.12); add(1.70, pop(520, 0.2), 0.10)
    # timeline: one soft marimba per year, pitch follows median fertility
    scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33, 659.25, 783.99, 880.0]
    prev = 0
    for f in range(int(T_TL0 * FPS), int(T_TL1 * FPS) + 2):
        uu = year_u(f / FPS); yi = int(math.floor(uu + 1e-6))
        if yi > prev:
            prev = yi; med = float(np.median(LG[:, yi])); kk = int(np.clip((med - 24) / (48 - 24) * 9, 0, 9))
            acc = YEARS[yi] % 10 == 0 or YEARS[yi] == Y_LAST
            add(f / FPS, marimba(scale[kk], 0.45), 0.11 if not acc else 0.17, 0.25 * math.sin(yi))
            add(f / FPS, tick(), 0.05)
            if acc: add(f / FPS, bell(scale[kk] / 2, 1.2), 0.05)
    # stories: whoosh on camera move, pop on card
    for k, st in enumerate(STORIES):
        add(st['t0'], whoosh(1.0, k), 0.20, 0.3 * (-1) ** k)
        add(st['t0'] + 0.85, pop(740 + 60 * k, 0.2), 0.16, 0.0)
        add(st['t0'] + 0.86, marimba(scale[min(9, 3 + k)], 0.6), 0.08)
    add(T_ST1, whoosh(1.2, 9), 0.22)
    for j, fr in enumerate((261.63, 329.63, 392.0, 523.25)): add(T_ST1 + 1.0 + j * 0.09, bell(fr, 3.0), 0.16, -0.3 + 0.2 * j)
    mix_ = np.stack([L, Rr], 1)[:int(T_END * SR)]
    fade = np.clip((T_END - np.arange(len(mix_)) / SR) / 0.6, 0, 1); mix_ *= fade[:, None]
    mix_ = mix_ / np.abs(mix_).max() * 10 ** (-4 / 20)
    with wave.open(WAV, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix_ * 32767).astype('<i2').tobytes())
    print('audio peak dBFS %.2f' % (20 * math.log10(np.abs(mix_).max())))

def report():
    out = {'countries': N, 'years': [Y_START, Y_LAST], 'world_avg_meat_kg': RICH, 'world_avg_seafood_kg': REPL, 'quad_1990': dict(zip(Q_NAMES, map(int, Q0))), 'quad_last': dict(zip(Q_NAMES, map(int, Q1))), 'stories': []}
    for st in STORIES:
        m0, m1, f0, f1_ = st['vals']
        out['stories'].append({'iso': st['iso'], 'name': NAME[st['i']], 'head': st['head'], 'note': st['note'], 'quadrant_1990': Q_NAMES[int(quad_of(m0, f0))], 'quadrant_last': Q_NAMES[st['q']],
                               'meat_1990': m0, 'meat_last': m1, 'seafood_1990': f0, 'seafood_last': f1_, 'card_top': bool(st['top'])})
    json.dump(out, open(DD + '/verification.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False)[:4000])

if __name__ == '__main__':
    if '--preview' in sys.argv:
        for a in sys.argv[sys.argv.index('--preview') + 1:]:
            render(float(a)).save(f'/tmp/msp_{a}.png'); print('saved', a)
        sys.exit()
    report(); synth()
    total = int(round(T_END * FPS))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', WAV, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
           '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(8) as pool:
        for i, b in enumerate(pool.imap(render_frame, range(total), chunksize=6)):
            p.stdin.write(b)
            if i % 300 == 0: print('frame', i, '/', total, flush=True)
    p.stdin.close(); p.wait(); print('done', OUT)
