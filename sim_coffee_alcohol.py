#!/usr/bin/env python3
from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
"""Coffee vs. Alcohol (2010 -> 2024) | onechart editorial data animation. Run: python3 -I sim_coffee_alcohol.py [--preview t1 t2 ...]"""
import json, math, os, sys, subprocess, wave, multiprocessing as mp
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = str(ROOT); DD = BASE + '/coffee-alcohol-data'
OUT = BASE + '/video-coffee-alcohol.mp4'; WAV = DD + '/coffee_alcohol_audio.wav'
W, H, FPS, SS = 720, 1280, 60, 2
T_TL0, T_TL1, T_ST0, SEG = 4.0, 16.0, 16.6, 4.3

# ---------------------------------------------------------------- data
D = json.load(open(DD + '/processed.json')); R = D['countries']; YEARS = D['years']; NY = len(YEARS); N = len(R)
Y_START, Y_LAST = YEARS[0], YEARS[-1]
AL = np.array([r['alcohol'] for r in R]); CF = np.array([r['coffee'] for r in R]); POP = np.array([r['pop2024'] for r in R])
ISO3 = [r['iso3'] for r in R]; ISO2 = [r['iso2'].lower() for r in R]; NAME = [r['name'] for r in R]; IDX = {c: i for i, c in enumerate(ISO3)}
CUP, DRINK = 3.0, 6.0   # 3 kg coffee/yr ~ a cup a day (~7 g roasted per cup); 6 L pure alcohol/yr ~ a standard drink (14 g) a day

def interp(arr, u):
    i = min(max(int(math.floor(u)), 0), NY - 2); t = u - i
    p0 = arr[:, max(i - 1, 0)]; p1 = arr[:, i]; p2 = arr[:, i + 1]; p3 = arr[:, min(i + 2, NY - 1)]
    v = 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)
    return np.maximum(v, 0.0)

def quad_of(al, cf):  # 0 TL wired&sober, 1 TR fuel all day, 2 BL just chilling, 3 BR straight to the bar
    hi = cf >= CUP; boozy = al >= DRINK
    return np.where(hi, np.where(boozy, 1, 0), np.where(boozy, 3, 2))
Q_NAMES = ['Wired & sober', 'Fuel all day, party all night', 'Just chilling', 'Straight to the bar']
Q_WRAP = [['Wired &', 'sober'], ['Fuel all day,', 'party all night'], ['Just', 'chilling'], ['Straight to', 'the bar']]
Q_TINT = [(240, 224, 200), (251, 228, 186), (229, 231, 212), (245, 217, 217)]
Q_INK = [(124, 70, 32), (176, 96, 8), (84, 101, 58), (142, 30, 56)]
Q0 = np.bincount(quad_of(AL[:, 0], CF[:, 0]), minlength=4); Q1 = np.bincount(quad_of(AL[:, -1], CF[:, -1]), minlength=4)

# ---------------------------------------------------------------- layout (1x units)
BG = (247, 240, 228); INK = (43, 28, 19); INK2 = (92, 66, 49); MUTED = (146, 124, 104); ROAST = (111, 66, 34); WINE = (150, 32, 58)
HALO = (250, 244, 234); LIGHT = (184, 166, 148)
PX0, PY0, PX1, PY1 = 72, 178, 692, 958; PW, PH = PX1 - PX0, PY1 - PY0
XA0, XA1, YC0, YC1 = -0.7, 14.3, -0.8, 17.2
def bxy(al, cf): return (np.asarray(al) - XA0) / (XA1 - XA0) * PW, (YC1 - np.asarray(cf)) / (YC1 - YC0) * PH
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
def f1(x): return str(Decimal(repr(float(x))).quantize(Decimal('0.1'), ROUND_HALF_UP))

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
BASE_R = 5.6 + 8.8 * np.clip((np.log10(POP) - 6.3) / (9.16 - 6.3), 0, 1)

# ---------------------------------------------------------------- stories (every number computed from processed.json)
def cf(c, y): return CF[IDX[c], y - Y_START]
def al(c, y): return AL[IDX[c], y - Y_START]
def pct(a, b): return int(round((b - a) / a * 100))
def rank(arr_col, c): return int(np.sum(arr_col > arr_col[IDX[c]])) + 1
gain = CF[:, -1] - CF[:, 0]; assert ISO3[int(np.argmax(gain))] == 'ROU'
FIN_R0, FIN_R1 = rank(CF[:, 0], 'FIN'), rank(CF[:, -1], 'FIN'); CZE_RA = rank(AL[:, -1], 'CZE')
assert all(al('SAU', y) == 0 for y in YEARS)
STORIES = [
    dict(iso='SAU', head='Coffee up {}%, alcohol: zero'.format(pct(cf('SAU', 2010), cf('SAU', 2024))),
         note=f'Recorded alcohol was 0.0 L in every year from {Y_START} to {Y_LAST}'),
    dict(iso='FIN', head='The coffee capital is easing off',
         note=f'#{FIN_R0} for coffee in {Y_START}, #{FIN_R1} in {Y_LAST}. Alcohol per adult down {-pct(al("FIN", 2010), al("FIN", 2024))}%'),
    dict(iso='ROU', head='Coffee tripled. The party kept going',
         note=f'+{f1(gain[IDX["ROU"]])} kg per person, the biggest coffee gain of all {N} countries'),
    dict(iso='CZE', head='Straight to the bar, Czech style',
         note=f'#{CZE_RA} for alcohol of all {N}, while coffee fell {-pct(cf("CZE", 2010), cf("CZE", 2024))}% since {Y_START}'),
    dict(iso='KOR', head=f'Coffee up {pct(cf("KOR", 2010), cf("KOR", 2024))}%, drinking down {-pct(al("KOR", 2010), al("KOR", 2024))}%',
         note=f'Gap to the cup-a-day line shrank from {f1(CUP - cf("KOR", 2010))} kg to {f1(CUP - cf("KOR", 2024))} kg'),
    dict(iso='TUR', head='Famous for coffee, actually just chilling',
         note=f'Only {f1(cf("TUR", 2024))} kg of coffee per person and {f1(al("TUR", 2024))} L of alcohol per adult in {Y_LAST}'),
]
NS = len(STORIES); T_ST1 = T_ST0 + NS * SEG; T_END = T_ST1 + 6.2; CW, CH = PW - 24, 196
for k, st in enumerate(STORIES):
    i = IDX[st['iso']]; st['i'] = i; st['t0'] = T_ST0 + k * SEG; st['t1'] = st['t0'] + SEG
    bx, by = bxy(AL[i], CF[i]); st['bx'], st['by'] = bx, by
    st['top'] = by[-1] > PH * 0.5
    x0, x1, y0, y1 = bx.min() - 46, bx.max() + 46, by.min() - 40, by.max() + 40
    if st['top']: ry0, ry1 = CH + 34, PH - 22
    else: ry0, ry1 = 22, PH - CH - 34
    rx0, rx1 = 24, PW - 24
    s = min((rx1 - rx0) / (x1 - x0), (ry1 - ry0) / (y1 - y0)); s = max(1.6, min(2.8, s))
    cx = (x0 + x1) / 2 - ((rx0 + rx1) / 2 - PW / 2) / s; cy = (y0 + y1) / 2 - ((ry0 + ry1) / 2 - PH / 2) / s
    cx = min(max(cx, PW / (2 * s)), PW - PW / (2 * s)); cy = min(max(cy, PH / (2 * s)), PH - PH / (2 * s))
    st['cam'] = (cx, cy, s); st['q'] = int(quad_of(AL[i, -1], CF[i, -1])); st['q0'] = int(quad_of(AL[i, 0], CF[i, 0]))
    st['vals'] = (CF[i, 0], CF[i, -1], AL[i, 0], AL[i, -1])
FEAT = [st['iso'] for st in STORIES] + ['USA', 'JPN', 'FRA', 'DEU', 'ITA', 'GBR']
CAM_KEYS = [(T_ST0 - 0.001, CAM0)] + [(st['t0'] + 1.05, st['cam']) for st in STORIES] + [(T_ST1 + 1.2, CAM0)]
MOVE_STARTS = [st['t0'] for st in STORIES] + [T_ST1]
def cam_at(t):
    if t <= T_ST0 or t >= T_ST1 + 1.2: return CAM0
    k = max(j for j in range(len(MOVE_STARTS)) if MOVE_STARTS[j] <= t)
    a = CAM_KEYS[k][1]; b = CAM_KEYS[k + 1][1]; t0 = MOVE_STARTS[k]; t1 = CAM_KEYS[k + 1][0]
    e = ease((t - t0) / (t1 - t0)); ls = lerp(math.log(a[2]), math.log(b[2]), e)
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

# ---------------------------------------------------------------- card
def card_image(st):
    key = ('card', st['iso'])
    if key in _spr: return _spr[key]
    pad = 18; Wc, Hc = S(CW + 2 * pad), S(CH + 2 * pad)
    img = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0))
    sh = Image.new('L', (Wc, Hc), 0); ImageDraw.Draw(sh).rounded_rectangle([S(pad), S(pad + 4), S(pad + CW), S(pad + CH + 4)], radius=S(18), fill=60)
    sh = sh.filter(ImageFilter.GaussianBlur(S(9))); img.paste((60, 36, 20, 255), (0, 0), sh)
    d = mkdraw(img); ox, oy = pad, pad
    def T(xy, *a, **k): txt(d, (xy[0] + ox, xy[1] + oy), *a, **k)
    rrect(d, (ox, oy, ox + CW, oy + CH), 18, fill=(255, 252, 246, 255), outline=(228, 214, 196, 255), width=1)
    q = st['q']; i = st['i']
    fs = sprite(i, int(S(19))); img.alpha_composite(fs, (int(S(ox + 18 + 19) - fs.size[0] / 2), int(S(oy + 16 + 19) - fs.size[1] / 2)))
    cf_ = font('i', 12.5, 700); cwid = cf_.getlength(Q_NAMES[q]) / SS + 22
    T((66, 35), NAME[i], fit(NAME[i], 'i', CW - 66 - cwid - 30, 22, 800), INK, 'lm')
    rrect(d, (ox + CW - 16 - cwid, oy + 22, ox + CW - 16, oy + 48), 13, fill=Q_TINT[q] + (255,))
    T((CW - 16 - cwid / 2, 35), Q_NAMES[q], cf_, Q_INK[q], 'mm')
    T((18, 64), st['head'], fit(st['head'], 's', CW - 36, 27), INK, 'la')
    c0, c1, a0, a1 = st['vals']
    for cx_, lab, a_, b_, col in ((18, f'Coffee, kg per person · {Y_START} → {Y_LAST}', f1(c0), f1(c1), ROAST),
                                  (318, f'Alcohol, litres per adult · {Y_START} → {Y_LAST}', f1(a0), f1(a1), WINE)):
        T((cx_, 108), lab, fit(lab, 'i', 270, 12, 600), MUTED, 'la')
        fa = font('i', 27, 800); T((cx_, 126), a_, fa, LIGHT, 'la'); wa = fa.getlength(a_) / SS
        T((cx_ + wa + 8, 126), '→', font('i', 22, 600), LIGHT, 'la')
        T((cx_ + wa + 36, 126), b_, fa, col, 'la')
    d.line([S(ox + 18), S(oy + 166), S(ox + CW - 18), S(oy + 166)], fill=(232, 220, 204, 255), width=SI(1))
    T((18, 180), st['note'], fit(st['note'], 'i', CW - 36, 13.5, 500), INK2, 'lm')
    _spr[key] = (img, pad); return _spr[key]

def paste_alpha(dst, img, x, y, a):
    if a <= 0.003: return
    if a < 0.997:
        img = img.copy(); al_ = img.getchannel('A').point(lambda p: int(p * a)); img.putalpha(al_)
    paste(dst, img, x + img.size[0] / 2, y + img.size[1] / 2)

# ---------------------------------------------------------------- frame
def render(t):
    img = Image.new('RGB', (S(W), S(H)), BG); d = mkdraw(img)
    cam = cam_at(t); fa = focus_amt(t); st = story_at(t); u = year_u(t)
    a_ = interp(AL, u); c_ = interp(CF, u)
    outro = ramp(t, T_ST1 + 0.7, T_ST1 + 1.4)
    pl = Image.new('RGB', (S(PW), S(PH)), BG); pd = mkdraw(pl)
    def P(x, y): return x - PX0, y - PY0
    bxr, byr = bxy(DRINK, CUP); sxr, syr = scr(bxr, byr, cam); lx, ly = P(sxr, syr)
    dx0, dy0 = P(*scr(0, 0, cam)); dx1, dy1 = P(*scr(PW, PH, cam))
    quads = [(dx0, dy0, lx, ly), (lx, dy0, dx1, ly), (dx0, ly, lx, dy1), (lx, ly, dx1, dy1)]
    for q, (a, b, c, e) in enumerate(quads):
        if c > a and e > b: pd.rectangle([S(a), S(b), S(c), S(e)], fill=Q_TINT[q] + (150,))
    s = cam[2]
    yt = list(range(0, 17, 2)) if s < 1.7 else list(range(0, 18))
    for yv in yt:
        yy = P(0, scr(0, bxy(0, yv)[1], cam)[1])[1]
        if 0 <= yy <= PH: pd.line([S(max(0, dx0)), S(yy), S(min(PW, dx1)), S(yy)], fill=INK + (18,), width=SI(1))
    xt = list(range(0, 15, 2)) if s < 1.7 else list(range(0, 15))
    for xv in xt:
        xx = P(scr(bxy(xv, 0)[0], 0, cam)[0], 0)[0]
        if 0 <= xx <= PW: pd.line([S(xx), S(max(0, dy0)), S(xx), S(min(PH, dy1))], fill=INK + (18,), width=SI(1))
    yr = YEARS[int(math.floor(u + 1e-6))]; ya = 255 * (1 - fa)
    if ya > 2: txt(pd, (PW / 2, PH * 0.47), str(yr), font('i', 150, 800), INK, 'mm', alpha=ya * 0.07)
    pulse = 0.0 if t > 4.3 else ramp(t, 1.8, 2.2) * (1 - ramp(t, 3.85, 4.3))
    if 0 <= lx <= PW:
        if pulse > 0: pd.line([S(lx), S(max(0, dy0)), S(lx), S(min(PH, dy1))], fill=WINE + (int(50 * pulse),), width=SI(10))
        dashed(pd, (lx, max(0, dy0)), (lx, min(PH, dy1)), WINE + (210,), 1.8 + 1.0 * pulse, 8, 6)
    if 0 <= ly <= PH:
        if pulse > 0: pd.line([S(max(0, dx0)), S(ly), S(min(PW, dx1)), S(ly)], fill=ROAST + (int(50 * pulse),), width=SI(10))
        dashed(pd, (max(0, dx0), ly), (min(PW, dx1), ly), ROAST + (220,), 1.8 + 1.0 * pulse, 8, 6)
    # quadrant labels: all four in place by ~1.6 s, then held
    qf = font('i', 15, 800); QBOX = []
    for q, (a, b, c, e) in enumerate(quads):
        a, b, c, e = max(a, 0), max(b, 0), min(c, PW), min(e, PH)
        qw = qf.getlength(Q_NAMES[q]) / SS
        if c - a < qw + 24 or e - b < 40: continue
        rv = eout(ramp(t, 0.1 + 0.3 * q, 0.55 + 0.3 * q)); al_ = 255 * rv * (1 - 0.85 * fa)
        QBOX.append((a + 4, b + 4, a + qw + 16, b + 30) if q == 0 else (c - qw - 16, b + 4, c - 4, b + 30) if q == 1 else (a + 4, e - 30, a + qw + 16, e - 4) if q == 2 else (c - qw - 16, e - 30, c - 4, e - 4))
        if al_ < 3: continue
        dy = (1 - rv) * 8
        if q == 0: txt(pd, (a + 10, b + 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'la', al_)
        if q == 1: txt(pd, (c - 10, b + 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'ra', al_)
        if q == 2: txt(pd, (a + 10, e - 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'ld', al_)
        if q == 3: txt(pd, (c - 10, e - 10 + dy), Q_NAMES[q], qf, Q_INK[q], 'rd', al_)
    # ---- bubbles
    bx, by = bxy(a_, c_); sx, sy = scr(bx, by, cam); sx, sy = sx - PX0, sy - PY0
    rscale = cam[2] ** 0.55
    fi = st['i'] if st is not None else -1
    order = np.argsort(-BASE_R); feat_idx = [IDX[c] for c in FEAT]
    occupied = []; drawn = []
    for i in order:
        if i == fi: continue
        r = BASE_R[i] * rscale
        if sx[i] < -r - 6 or sx[i] > PW + r + 6 or sy[i] < -r - 6 or sy[i] > PH + r + 6: continue
        paste(pl, sprite(i, int(round(S(r)))), S(sx[i]), S(sy[i])); drawn.append(i)
    zoomed = cam[2] > 1.25
    occupied += [(sx[i] - BASE_R[i] * rscale, sy[i] - BASE_R[i] * rscale, sx[i] + BASE_R[i] * rscale, sy[i] + BASE_R[i] * rscale) for i in feat_idx + ([fi] if fi >= 0 else [])]
    occupied += QBOX
    TAGS = []
    if 0 <= ly <= PH: TAGS.append(('h', (min(PW, dx1) - 150, ly - 24, min(PW, dx1), ly - 3)))
    if 0 <= lx <= PW and fa < 0.99 and outro < 0.01: TAGS.append(('v', (lx - 66, max(0, dy0) + 31, lx + 66, max(0, dy0) + 49)))
    occupied += [b_ for _, b_ in TAGS]
    if outro > 0: occupied.append((PW / 2 - 250, 50, PW / 2 + 250, 150))
    if t < 4.3:
        _tw = font('i', 13.5, 700).getlength('Dashed lines: about a cup of coffee a day, about a drink a day') / SS
        occupied.append((PW / 2 - _tw / 2 - 14, ly + 20, PW / 2 + _tw / 2 + 14, ly + 52))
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
    def try_label(i, f, col, al_, halo=True, avoid=False):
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
            occupied.append(box); txt(pd, (ax, ay), NAME[i], f, col, anc, al_, stroke=2.2 if halo else 0, sfill=HALO); return True
        return False
    for i in feat_idx:
        if i != fi and i in drawn:
            if not try_label(i, font('i', 12.5, 800), INK, 255, avoid=True): try_label(i, font('i', 12.5, 800), INK, 255)
    if zoomed:
        others = sorted([i for i in drawn if i not in feat_idx], key=lambda j: -POP[j])
        za = 255 * clip01((cam[2] - 1.25) / 0.3)
        for i in others: try_label(i, font('i', 11, 600), INK2, za, avoid=True)
    elif t < T_ST0:
        for i in sorted([i for i in drawn if POP[i] > 4e7 and i not in feat_idx], key=lambda j: -POP[j]):
            try_label(i, font('i', 11, 600), INK2, 230, avoid=True)
    # divider tags
    for kind, box in TAGS:
        if kind == 'h':
            tg = '3 kg ≈ a cup a day'; tf_ = font('i', 11.5, 700); xr = box[2] - 10; tw = tf_.getlength(tg) / SS
            rrect(pd, (xr - tw - 12, ly - 22, xr, ly - 5), 8, fill=(255, 251, 244, 225))
            txt(pd, (xr - 6, ly - 13.5), tg, tf_, ROAST, 'rm')
        else:
            tg = '6 L ≈ a drink a day'; tf_ = font('i', 11.5, 700); tw = tf_.getlength(tg) / SS; yy = (box[1] + box[3]) / 2
            rrect(pd, (lx - tw / 2 - 7, yy - 9, lx + tw / 2 + 7, yy + 9), 8, fill=(255, 251, 244, int(225 * (1 - fa))))
            txt(pd, (lx, yy), tg, tf_, WINE, 'mm', 255 * (1 - fa))
    if fa > 0: pd.rectangle([0, 0, S(PW), S(PH)], fill=BG + (int(120 * fa),))
    if st is not None:
        i = fi; tr = eout(clip01((t - st['t0'] - 0.55) / 1.0))
        tx, ty = scr(st['bx'], st['by'], cam); tx, ty = tx - PX0, ty - PY0
        npts = 1 + tr * (NY - 1); kk = int(npts)
        pts = [(tx[j], ty[j]) for j in range(min(kk, NY))]
        if kk < NY and tr > 0: fr_ = npts - kk; pts.append((lerp(tx[kk - 1], tx[kk], fr_), lerp(ty[kk - 1], ty[kk], fr_)))
        qc = Q_INK[st['q']]
        if tr > 0:
            for p0_, p1_ in zip(pts[:-1], pts[1:]):
                if math.hypot(p1_[0] - p0_[0], p1_[1] - p0_[1]) > 0.1: pd.line([S(p0_[0]), S(p0_[1]), S(p1_[0]), S(p1_[1])], fill=qc + (200,), width=SI(2.4))
            for j in range(0, min(kk, NY), 2):
                pd.ellipse([S(tx[j] - 2.6), S(ty[j] - 2.6), S(tx[j] + 2.6), S(ty[j] + 2.6)], fill=(255, 252, 246, 255), outline=qc + (255,), width=SI(1.4))
            txt(pd, (tx[0], ty[0] - 9), str(Y_START), font('i', 11.5, 800), qc, 'md', 255 * clip01(tr * 4), stroke=2.2, sfill=HALO)
        r = BASE_R[i] * rscale * 1.35
        pulse2 = 0.5 + 0.5 * math.sin((t - st['t0']) * 5)
        pd.ellipse([S(sx[i] - r - 6 - 3 * pulse2), S(sy[i] - r - 6 - 3 * pulse2), S(sx[i] + r + 6 + 3 * pulse2), S(sy[i] + r + 6 + 3 * pulse2)], fill=qc + (40,))
        paste(pl, sprite(i, int(round(S(r))), ring=qc), S(sx[i]), S(sy[i]))
        f = font('i', 15, 800); _, lxx, lyx, tw = FOC
        rrect(pd, (lxx - tw / 2 - 9, lyx, lxx + tw / 2 + 9, lyx + 24), 12, fill=INK + (235,))
        txt(pd, (lxx, lyx + 12), NAME[i], f, (255, 250, 242), 'mm')
    if outro > 0:
        oa = eout(ramp(t, T_ST1 + 1.0, T_ST1 + 1.6)); yb = 64 + (1 - oa) * 14
        bf = font('s', 33); bt = 'Where did your country land?'; bw = bf.getlength(bt) / SS
        rrect(pd, (PW / 2 - bw / 2 - 24, yb - 6, PW / 2 + bw / 2 + 24, yb + 76), 22, fill=(255, 252, 246, int(240 * oa)), outline=(228, 214, 196, int(255 * oa)), width=1)
        txt(pd, (PW / 2, yb + 22), bt, bf, INK, 'mm', 255 * oa)
        txt(pd, (PW / 2, yb + 54), f'Find your flag. Every dot is a real country in {Y_LAST}.', font('i', 13.5, 600), MUTED, 'mm', 255 * oa)
    pd.rectangle([0, 0, S(PW) - 1, S(PH) - 1], outline=(214, 198, 178, 255), width=SI(1))
    img.paste(pl, (int(S(PX0)), int(S(PY0))))
    for stc in STORIES:
        a_in = eout(ramp(t, stc['t0'] + 0.85, stc['t0'] + 1.25)); a_out = 1 - ramp(t, stc['t1'] - 0.32, stc['t1'] - 0.05)
        a = a_in * a_out
        if a <= 0.003: continue
        cimg, pad = card_image(stc); cy0 = PY0 + 12 if stc['top'] else PY1 - 12 - CH
        dy = (1 - a_in) * (-12 if stc['top'] else 12)
        paste_alpha(img, cimg, S(PX0 + 12 - pad), S(cy0 - pad + dy), a)
    # ---- axes
    tf8 = font('i', 12, 600)
    for yv in yt:
        yy = scr(0, bxy(0, yv)[1], cam)[1]
        if PY0 + 6 <= yy <= PY1 - 6: txt(d, (PX0 - 9, yy), str(yv), tf8, INK2, 'rm')
    lastx = -99
    for xv in xt:
        xx = scr(bxy(xv, 0)[0], 0, cam)[0]
        if PX0 + 10 <= xx <= PX1 - 10 and xx - lastx > 30:
            txt(d, (xx, PY1 + 14), str(xv), tf8, INK2, 'mm'); lastx = xx
    txt(d, (PX0 - 54, PY0 - 14), '↑ Coffee, kg per person per year', font('i', 12.5, 700), ROAST, 'lm')
    txt(d, (PX1, PY1 + 33), 'Alcohol, litres of pure alcohol per adult →', font('i', 12.5, 700), WINE, 'rm')
    # ---- header
    txt(d, (36, 70), 'Coffee vs. Alcohol', font('s', 50), INK, 'ls')
    txt(d, (36, 104), f'{N} countries: what fuels the day vs. the night ({Y_START} → {Y_LAST})', fit(f'{N} countries: what fuels the day vs. the night ({Y_START} → {Y_LAST})', 'i', W - 72, 19, 600), INK2, 'ls')
    txt(d, (36, 130), 'Each bubble is a country. Up = more coffee. Right = more alcohol.', font('i', 15, 500), MUTED, 'ls')
    if pulse > 0:
        cf_ = font('i', 13.5, 700); ct = 'Dashed lines: about a cup of coffee a day, about a drink a day'
        tw = cf_.getlength(ct) / SS; pa = eout(pulse); yS = syr + 12; xL = PX0 + PW / 2 - tw / 2 - 12
        rrect(d, (xL, yS + 10, xL + tw + 24, yS + 38), 14, fill=INK + (int(230 * pa),))
        txt(d, (xL + 12 + tw / 2, yS + 24), ct, cf_, (255, 248, 238), 'mm', 255 * pa)
    # ---- slider
    sy0 = 1020; x0s, x1s = PX0 + 20, PX1 - 20
    d.rounded_rectangle([S(x0s), S(sy0 - 2), S(x1s), S(sy0 + 2)], radius=S(2), fill=(228, 214, 196, 255))
    kx = lerp(x0s, x1s, u / (NY - 1))
    d.rounded_rectangle([S(x0s), S(sy0 - 2), S(kx), S(sy0 + 2)], radius=S(2), fill=ROAST + (255,))
    for yv in (2010, 2014, 2018, 2022, Y_LAST):
        xx = lerp(x0s, x1s, (yv - Y_START) / (NY - 1))
        if abs(xx - kx) > 34: txt(d, (xx, sy0 + 17), str(yv), font('i', 11, 600), MUTED, 'mm')
    rrect(d, (kx - 30, sy0 - 13, kx + 30, sy0 + 13), 13, fill=INK + (255,))
    txt(d, (kx, sy0), str(yr), font('i', 15, 800), (255, 250, 242), 'mm')
    # ---- tally
    qn = np.bincount(quad_of(a_, c_), minlength=4)
    txt(d, (36, 1062), 'Countries in each zone' if outro < 0.5 else f'Countries in each zone, {Y_START} → {Y_LAST}', font('i', 12.5, 700), MUTED, 'lm')
    cw = (W - 72 - 3 * 8) / 4
    for q in range(4):
        x0c = 36 + q * (cw + 8); y0c, y1c = 1074, 1218
        hl = (st is not None and st['q'] == q) * fa
        rrect(d, (x0c, y0c, x0c + cw, y1c), 14, fill=Q_TINT[q] + (255,), outline=Q_INK[q] + (int(255 * hl),) if hl > 0.01 else None, width=2)
        for li, ln in enumerate(Q_WRAP[q]): txt(d, (x0c + 12, y0c + 17 + li * 15), ln, fit(ln, 'i', cw - 20, 12.5, 800), Q_INK[q], 'lm')
        if outro < 0.5:
            txt(d, (x0c + 12, y0c + 74), str(int(qn[q])), font('i', 40, 800), INK, 'lm')
            dlt = int(qn[q]) - int(Q0[q])
            if u > 0.3: txt(d, (x0c + 12, y0c + 106), (f'+{dlt}' if dlt > 0 else str(dlt)) + f' since {Y_START}', font('i', 12, 700), INK2, 'lm')
        else:
            oa = eout(ramp(t, T_ST1 + 0.9, T_ST1 + 1.5))
            fb = font('i', 26, 800); s0 = str(int(Q0[q])); w0 = fb.getlength(s0) / SS
            txt(d, (x0c + 12, y0c + 74), s0, fb, LIGHT, 'lm', 255 * oa)
            txt(d, (x0c + 16 + w0, y0c + 74), '→', font('i', 20, 600), LIGHT, 'lm', 255 * oa)
            txt(d, (x0c + 42 + w0, y0c + 74), str(int(Q1[q])), font('i', 34, 800), Q_INK[q], 'lm', 255 * oa)
            txt(d, (x0c + 12, y0c + 106), f'{Y_START} → {Y_LAST}', font('i', 12, 700), INK2, 'lm', 255 * oa)
        frac = qn[q] / N
        d.rounded_rectangle([S(x0c + 12), S(y1c - 22), S(x0c + cw - 12), S(y1c - 16)], radius=S(3), fill=(255, 252, 246, 200))
        d.rounded_rectangle([S(x0c + 12), S(y1c - 22), S(x0c + 12 + (cw - 24) * frac), S(y1c - 16)], radius=S(3), fill=Q_INK[q] + (255,))
    # ---- footer (2 lines, kept clear of the watermark)
    l1 = 'Coffee: FAOSTAT food balance sheets, green-bean kg per person (3-yr avg). Alcohol: WHO, recorded, age 15+.'
    l2 = f'{N} countries with 2M+ people; coffee-growing countries excluded. Lines assume ~7 g coffee/cup, 14 g alcohol/drink.'
    fw = W - 36 - 120
    txt(d, (36, H - 36), l1, fit(l1, 'i', fw, 10.5, 500), MUTED, 'ls')
    txt(d, (36, H - 22), l2, fit(l2, 'i', fw, 10.5, 500), MUTED, 'ls')
    # watermark: static screen-space overlay after downsample (never on the zoomed plot). 70% of 18 px = 12.6 px
    out = img.reduce(SS).convert('RGB')
    d2 = ImageDraw.Draw(out, 'RGBA')
    wf = ImageFont.truetype(FI, 18 * 0.70); wf.set_variation_by_axes([14, 500])
    d2.text((W - 20, H - 22), '@n3wyork_kim', font=wf, fill=(170, 150, 130), anchor='rs')
    return out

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
    # warm pad (F major-ish, cafe feel)
    x = tt(T_END); pad = np.zeros_like(x)
    for fr, g in ((87.31, 1.0), (130.81, 0.7), (174.61, 0.5), (220.0, 0.35), (261.63, 0.25)):
        pad += g * np.sin(2 * np.pi * fr * x + 0.3 * np.sin(2 * np.pi * 0.11 * x)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.06 * x + fr))
    pad *= np.clip(x / 2.5, 0, 1) * np.clip((T_END - x) / 2.5, 0, 1)
    add(0, pad, 0.012)
    for q, fr in enumerate((523.25, 659.25, 783.99, 1046.5)): add(0.1 + 0.3 * q, marimba(fr, 0.6), 0.18, -0.4 + 0.27 * q)
    add(1.85, bell(349.23, 1.6), 0.12); add(1.85, pop(520, 0.2), 0.10)
    scale = [261.63, 293.66, 329.63, 349.23, 392.0, 440.0, 523.25, 587.33, 659.25, 698.46]
    prev = 0; lo, hi = float(np.median(CF, 0).min()), float(np.median(CF, 0).max())
    for f in range(int(T_TL0 * FPS), int(T_TL1 * FPS) + 2):
        uu = year_u(f / FPS); yi = int(math.floor(uu + 1e-6))
        if yi > prev:
            prev = yi; med = float(np.median(CF[:, yi])); kk = int(np.clip((med - lo) / max(1e-6, hi - lo) * 9, 0, 9))
            acc = YEARS[yi] % 5 == 0 or YEARS[yi] == Y_LAST
            add(f / FPS, marimba(scale[kk], 0.45), 0.12 if not acc else 0.17, 0.25 * math.sin(yi))
            add(f / FPS, tick(), 0.05)
            if acc: add(f / FPS, bell(scale[kk] / 2, 1.2), 0.05)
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
    out = {'countries': N, 'years': [Y_START, Y_LAST], 'quad_start': dict(zip(Q_NAMES, map(int, Q0))), 'quad_last': dict(zip(Q_NAMES, map(int, Q1))), 'stories': []}
    for st in STORIES:
        c0, c1, a0, a1 = st['vals']
        out['stories'].append({'iso': st['iso'], 'name': NAME[st['i']], 'head': st['head'], 'note': st['note'], 'quad_start': Q_NAMES[st['q0']], 'quad_last': Q_NAMES[st['q']],
                               'coffee_kg': [round(float(c0), 3), round(float(c1), 3)], 'alcohol_l': [round(float(a0), 3), round(float(a1), 3)], 'cam': [round(c, 1) for c in st['cam']], 'card_top': bool(st['top'])})
    json.dump(out, open(DD + '/verification.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))

if __name__ == '__main__':
    if '--preview' in sys.argv:
        for a in sys.argv[sys.argv.index('--preview') + 1:]:
            render(float(a)).save(f'/tmp/cap_{a}.png'); print('saved', a)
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
