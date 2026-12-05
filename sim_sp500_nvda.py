#!/usr/bin/env python3
from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parent)))
"""onechart: S&P 500 vs NVIDIA, $10,000 over 10 years -- 2D physics/data simulation (9:16, 60fps).
Run:  python3 -I sim_sp500_nvda.py [--preview]
Data: Yahoo Finance chart API, daily split- & dividend-adjusted closes (NVDA, SPY=S&P 500 total return, ^GSPC price index for cross-check).
Window: close 2016-12-02 -> close 2026-12-02, $10,000 lump sum.
"""
import sys, os, json, math, random, wave, subprocess, datetime, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
import multiprocessing as mp

OUT_DIR = str(ROOT)
DATA_DIR = OUT_DIR + '/sim-data'
OUT_MP4 = OUT_DIR + '/video-sp500-nvda.mp4'
WAV = OUT_DIR + '/sim_sp500_nvda_audio.wav'
W, H, FPS = 720, 1280, 60
# 0–4s title intro, then the split-screen arena starting at 2016 Q4.
INTRO_T = 4.0          # title card (global)
HOLD_T = 0.70          # equal-start beat inside the arena (both at $10,000 / 1.0x)
LAND_T = 0.58          # both balls land and launch first bounce (arena-local)
MAIN_DUR = 36.5        # 10-year playback length (arena-local)
MAIN_END = HOLD_T + MAIN_DUR   # 37.2 arena-local
END_CARD = 3.5
ARENA_END = INTRO_T + MAIN_END  # 41.2 global, end-card start
END_T = ARENA_END + END_CARD    # 44.7
XFADE = 0.35                   # intro → arena crossfade
SR = 44100
START, END = '2016-12-02', '2026-12-02'

# ---------------------------------------------------------------- data
def fetch(sym):
    fn = f'{DATA_DIR}/daily_{sym}.json'
    if not os.path.exists(fn):
        p1 = int(datetime.datetime(2015, 12, 1).timestamp()); p2 = int(datetime.datetime(2026, 12, 4).timestamp())
        url = f'https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&period1={p1}&period2={p2}&events=div%7Csplit'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        os.makedirs(DATA_DIR, exist_ok=True)
        open(fn, 'wb').write(urllib.request.urlopen(req).read())
    j = json.load(open(fn))['chart']['result'][0]
    off = j['meta']['gmtoffset']
    ds = [datetime.datetime.fromtimestamp(t + off, datetime.timezone.utc).strftime('%Y-%m-%d') for t in j['timestamp']]
    return ds, np.array(j['indicators']['adjclose'][0]['adjclose'], float)

dn, an = fetch('NVDA'); ds_, as_ = fetch('SPY')
assert dn == ds_
i0 = dn.index(START); i1 = dn.index(END)
DATES = dn[i0:i1 + 1]
VN = 10000 * an[i0:i1 + 1] / an[i0]      # NVDA lump sum
VS = 10000 * as_[i0:i1 + 1] / as_[i0]    # S&P 500 (SPY total return) lump sum
NDAYS = len(DATES)
VALS = [VS, VN]                           # side 0 = S&P (left), 1 = NVDA (right)
PEAK_I = int(VN.argmax()); PEAK_V = VN[PEAK_I]; PEAK_D = DATES[PEAK_I]
def money(v): return f'${v:,.0f}'
def short_money(v):
    v = abs(v)
    if v >= 1e6: return f'${v/1e6:.1f}M'
    if v >= 1e5: return f'${v/1e3:.0f}K'
    if v >= 1e4: return f'${v/1e3:.0f}K' if v >= 2e4 else f'${v/1e3:.1f}K'
    if v >= 1e3: return f'${v/1e3:.1f}K'
    return f'${v:.0f}'
def quarter(i):
    y, m = int(DATES[i][:4]), int(DATES[i][5:7]); return f'{y} Q{(m-1)//3+1}'

# ---------------------------------------------------------------- layout / palette
BG = (11, 15, 23); GRID = (20, 27, 40)
BLUE = (59, 130, 246); GREEN = (34, 197, 94); NVG = (118, 185, 0); RED = (239, 68, 68); GOLD = (251, 191, 36)
COLS = [BLUE, GREEN]; NAMES = ['S&P 500', 'NVIDIA']
ARX = [(20, 350), (370, 700)]; ART, ARB = 225, 1050; FLOOR = 1040
BASE_UP, DEC = 120.0, 322.0
SLABS = [15e3, 25e3, 50e3, 100e3, 200e3, 350e3, 500e3, 1e6]
SLAB_H = 36
def pos_up(v): return BASE_UP + DEC * math.log10(max(v, 1e4) / 1e4)
G = 12000.0

FI = '/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf'
FD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_fc = {}
def font(kind, size, wt=800):
    k = (kind, size, wt)
    if k not in _fc:
        if kind == 'i':
            f = ImageFont.truetype(FI, size); f.set_variation_by_axes([min(32, max(14, size)), wt])
        else:
            f = ImageFont.truetype(FD, size)
        _fc[k] = f
    return _fc[k]
def fit(text, kind, maxw, size, wt=800):
    while size > 10 and font(kind, size, wt).getlength(text) > maxw: size -= 1
    return font(kind, size, wt)

def clip01(x): return max(0.0, min(1.0, x))
def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))

# ---------------------------------------------------------------- time warp (main-local seconds -> fractional day index)
# Hold the clock at day 0 for HOLD_T, then play the original 36.5s warp.
_raw_kp = [(0, '2016-12-02'), (4.0, '2018-09-28'), (6.0, '2019-01-02'), (9.0, '2021-11-29'), (15.8, '2022-10-14'),
           (17.5, '2022-12-30'), (24.5, '2023-12-29'), (29.5, '2024-12-31'), (31.8, '2025-12-31'), (33.5, '2026-05-11'),
           (34.9, '2026-10-06'), (35.8, '2026-11-20'), (36.5, '2026-12-02')]
KP = [(0, '2016-12-02'), (HOLD_T, '2016-12-02')] + [(HOLD_T + t, d) for t, d in _raw_kp[1:]]
def _idx(d): return next(i for i, x in enumerate(DATES) if x >= d)
NMAIN = int(round(MAIN_END * FPS))
_t = np.arange(NMAIN) / FPS
IDX = np.interp(_t, [k[0] for k in KP], [_idx(k[1]) for k in KP])
def _smooth(a, w):
    pad = np.concatenate([np.full(w, a[0]), a, np.full(w, a[-1])]); k = np.ones(w) / w
    return np.convolve(pad, k, 'same')[w:-w]
IDX = _smooth(_smooth(IDX, 16), 16)
IDX[_t < HOLD_T] = 0.0
IDX[-1] = NDAYS - 1
IDX = np.minimum.accumulate(IDX[::-1])[::-1]
IDX = np.maximum.accumulate(IDX)
IDX[_t < HOLD_T] = 0.0
def interp_series(arr, idx):
    i = int(math.floor(idx)); i = max(0, min(NDAYS - 2, i)); fr = idx - i
    return arr[i] * (1 - fr) + arr[i + 1] * fr
RUNMAX = [np.maximum.accumulate(v) for v in VALS]
DD = [1 - v / m for v, m in zip(VALS, RUNMAX)]
def ret_n(v, n): 
    out = np.zeros(NDAYS)
    for i in range(NDAYS): out[i] = v[i] / v[max(0, i - n)] - 1
    return out
R21 = [ret_n(v, 21) for v in VALS]; R60 = [ret_n(v, 60) for v in VALS]

# ---------------------------------------------------------------- physics precompute
class Side: pass
def simulate(side):
    S = Side(); rng = random.Random(100 + side)
    vals = VALS[side]; sub = 4; dt = 1.0 / (FPS * sub)
    S.x = np.zeros(NMAIN); S.y = np.zeros(NMAIN); S.r = np.zeros(NMAIN); S.vy = np.zeros(NMAIN)
    S.val = np.zeros(NMAIN); S.dd = np.zeros(NMAIN); S.red = np.zeros(NMAIN); S.mom = np.zeros(NMAIN)
    S.floor = []; S.wall = []; S.shatter = []; S.popups = []; S.warn = np.zeros(NMAIN, bool); S.broken = {}
    r_of = lambda dd: 26.0 * (1 - 0.42 * min(dd, 0.66) / 0.66)
    width = 318.0
    # Symmetric equal-start: both balls drop from the same height, centered, vx=0 until first bounce.
    start_y = 136.0
    r0 = r_of(0)
    g_intro = 2.0 * (start_y - r0) / (LAND_T ** 2)
    x = width / 2; spd = 150 + 30 * side; vx = 0.0
    y = start_y; vy = 0.0
    lastv = 10000.0; lastfv = 10000.0; lastpop = -1.0; launched = False
    intact = list(range(len(SLABS)))
    def _bounce(tl, v, r, x, last_vx):
        apex = pos_up(v) + 3.0
        rise = max(apex - 2 * r, 30)
        ta = tl + math.sqrt(2 * rise / G)
        v2 = interp_series(vals, float(np.interp(ta * FPS, np.arange(NMAIN), IDX)))
        rise = max(pos_up(v2) + 3.0 - 2 * r, 30)
        vy = math.sqrt(2 * G * rise)
        vx = math.copysign(spd * (0.8 + 0.4 * rng.random()), last_vx if last_vx else (spd if side == 0 else -spd))
        return vy, vx, rise
    for f in range(NMAIN):
        for s in range(sub):
            tl = (f + s / sub) / FPS
            fi = IDX[f] if s == 0 else lerp(IDX[f], IDX[min(f + 1, NMAIN - 1)], s / sub)
            v = interp_series(vals, fi); dd = interp_series(DD[side], fi); r = r_of(dd)
            if tl < LAND_T:
                y = start_y - 0.5 * g_intro * tl * tl
                vy = -g_intro * tl
                x = width / 2
                vx = 0.0
            elif not launched:
                y = r
                vy, vx, rise = _bounce(tl, v, r, x, 0.0)
                S.floor.append((tl, v, rise, 0.0)); lastfv = v
                launched = True
            else:
                y += vy * dt - 0.5 * G * dt * dt; vy -= G * dt; x += vx * dt
                if x < r: x = r; vx = abs(vx); S.wall.append((tl, v, y))
                if x > width - r: x = width - r; vx = -abs(vx); S.wall.append((tl, v, y))
                if y <= r and vy < 0:
                    y = r
                    vy, vx, rise = _bounce(tl, v, r, x, vx)
                    S.floor.append((tl, v, rise, (v - lastfv) / max(lastfv, 1))); lastfv = v
                    delta = v - lastv
                    if abs(delta) / max(lastv, 1) >= 0.006 and tl - lastpop > 0.45:
                        S.popups.append((tl, x, y, delta, len(S.popups) % 2)); lastpop = tl; lastv = v
                if intact:
                    i = intact[0]; bottom = pos_up(SLABS[i])
                    if y + r >= bottom - 0.5 and vy > 0:
                        intact.pop(0); S.broken[i] = tl; S.shatter.append((tl, i, x, y + r))
        S.x[f] = x; S.y[f] = y; S.vy[f] = vy
        fi = IDX[f]; S.val[f] = interp_series(vals, fi); S.dd[f] = interp_series(DD[side], fi)
        S.r[f] = r_of(S.dd[f])
        S.red[f] = clip01(-interp_series(R21[side], fi) / 0.18)
        S.mom[f] = clip01(interp_series(R60[side], fi) / 0.5)
        S.warn[f] = (S.dd[f] >= 0.35) if side == 1 else (S.dd[f] >= 0.20 and S.red[f] > 0.25)
    S.red = _smooth(S.red, 12); S.mom = _smooth(S.mom, 30)
    return S
SIM = [simulate(0), simulate(1)]
SHAKE = []  # (t, amp)
for sd in (0, 1):
    for (tl, i, x, y) in SIM[sd].shatter: SHAKE.append((tl, 3 + 1.6 * i if sd == 1 else 2.5 + 0.8 * i))

# ---------------------------------------------------------------- sprites
_sp = {}
def ball_sprite(r, col):
    k = ('b', round(r * 2) / 2, col)
    if k in _sp: return _sp[k]
    rr = k[1]; n = int(rr) + 4; s = 2 * n
    yy, xx = np.mgrid[0:s, 0:s] + 0.5 - n
    dist = np.hypot(xx, yy); a = np.clip(rr + 0.5 - dist, 0, 1)
    hd = np.hypot(xx + 0.32 * rr, yy + 0.38 * rr) / rr; sh = np.clip(1.05 - 0.6 * hd, 0, 1)
    spec = np.clip(1 - np.hypot(xx + 0.38 * rr, yy + 0.44 * rr) / (0.42 * rr), 0, 1) ** 1.5
    c = np.array(col, float)[None, None, :] * (0.70 + 0.55 * sh[..., None]) + 255 * 0.55 * spec[..., None]
    arr = np.zeros((s, s, 4), np.uint8); arr[..., :3] = np.clip(c, 0, 255); arr[..., 3] = (a * 255).astype(np.uint8)
    _sp[k] = Image.fromarray(arr, 'RGBA'); return _sp[k]
def glow_sprite(rad, col, strength):
    k = ('g', int(rad // 4) * 4, col, round(strength, 2))
    if k in _sp: return _sp[k]
    n = k[1]; s = 2 * n
    yy, xx = np.mgrid[0:s, 0:s] + 0.5 - n; d = np.hypot(xx, yy) / n
    a = np.clip(1 - d, 0, 1) ** 2.4 * strength * 255
    arr = np.zeros((s, s, 4), np.uint8); arr[..., 0], arr[..., 1], arr[..., 2] = col; arr[..., 3] = a.astype(np.uint8)
    _sp[k] = Image.fromarray(arr, 'RGBA'); return _sp[k]
def paste(img, spr, cx, cy):
    x = int(round(cx - spr.width / 2)); y = int(round(cy - spr.height / 2))
    sx0, sy0 = max(0, -x), max(0, -y); sx1, sy1 = min(spr.width, W - x), min(spr.height, H - y)
    if sx1 <= sx0 or sy1 <= sy0: return
    c = spr.crop((sx0, sy0, sx1, sy1)); img.paste(c, (x + sx0, y + sy0), c)

def text(d, xy, s, f, fill, anchor='mm', alpha=255, shadow=0):
    if shadow:
        d.text((xy[0] + shadow, xy[1] + shadow), s, font=f, fill=(0, 0, 0, int(alpha * 0.6)), anchor=anchor)
    d.text(xy, s, font=f, fill=tuple(fill[:3]) + (int(alpha),), anchor=anchor)

def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)

# ---------------------------------------------------------------- static layers
def make_grid_bg():
    im = Image.new('RGBA', (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=GRID + (255,), width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=GRID + (255,), width=1)
    # soft vignette
    yy, xx = np.mgrid[0:H, 0:W]; v = np.hypot((xx - W / 2) / (W * 0.75), (yy - H / 2) / (H * 0.7))
    a = (np.clip(v - 0.35, 0, 1) ** 1.6 * 200).astype(np.uint8)
    vg = np.zeros((H, W, 4), np.uint8); vg[..., 0], vg[..., 1], vg[..., 2] = 5, 7, 12; vg[..., 3] = a
    im.alpha_composite(Image.fromarray(vg, 'RGBA')); return im.convert('RGB')
def make_main_bg():
    im = make_grid_bg(); d = ImageDraw.Draw(im, 'RGBA')
    text(d, (W // 2, 40), '$10,000 INVESTED (2016 \u2192 2026)', fit('$10,000 INVESTED (2016 \u2192 2026)', 'i', 660, 31, 800), (226, 232, 240))
    for s in (0, 1):
        x0, x1 = ARX[s]; c = COLS[s]
        rrect(d, (x0, ART, x1, ARB), 18, fill=(12, 18, 29, 235), outline=c + (70,), width=2)
        text(d, ((x0 + x1) // 2, 196), NAMES[s], font('i', 32, 800), c)
        d.line([(x0 + 10, FLOOR + 3), (x1 - 10, FLOOR + 3)], fill=c + (90,), width=2)
    return im
MAIN_BG = None; END_BG = None; INTRO_BG = None

def slab_sprite(side, i):
    k = ('s', side, i)
    if k in _sp: return _sp[k]
    gold = SLABS[i] >= 1e6; c = GOLD if gold else COLS[side]
    w = 310; sp = Image.new('RGB', (w, SLAB_H), mix((14, 20, 32), c, 0.24)); d = ImageDraw.Draw(sp, 'RGBA')
    rrect(d, (0, 0, w - 1, SLAB_H - 1), 8, outline=mix((14, 20, 32), c, 0.82), width=2)
    d.rectangle((6, 4, w - 7, 7), fill=c + (50,))
    lab = '$1M' if gold else short_money(SLABS[i]).replace('.0', '')
    text(d, (16, SLAB_H // 2 + 1), lab, font('i', 23, 800), (255, 255, 255) if not gold else (255, 240, 200), anchor='lm')
    mk = Image.new('L', (w, SLAB_H), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, SLAB_H - 1), 8, fill=255); sp.putalpha(mk)
    _sp[k] = sp; return sp

# ---------------------------------------------------------------- particles (deterministic from event seed)
def draw_burst(img, d, cx, cy, age, seed, col, big=1.0, nshard=14, nspark=46):
    if age < 0: return
    rng = random.Random(seed)
    if age < 0.12:  # shock ring
        rr = 20 + age * 900 * big; a = int(200 * (1 - age / 0.12))
        d.ellipse((cx - rr, cy - rr * 0.5, cx + rr, cy + rr * 0.5), outline=(255, 255, 255, a), width=3)
    for _ in range(nspark):
        ang = rng.uniform(0, 2 * math.pi); sp = rng.uniform(180, 900) * big; life = rng.uniform(0.35, 0.9)
        if age > life: continue
        px = cx + math.cos(ang) * sp * age * 0.9; py = cy + math.sin(ang) * sp * age * 0.9 + 0.5 * 900 * age * age
        a = int(255 * (1 - age / life)); rad = rng.uniform(1.5, 3.6)
        cc = rng.choice([col, (255, 255, 255), GOLD])
        d.ellipse((px - rad * 2, py - rad * 2, px + rad * 2, py + rad * 2), fill=cc + (a // 5,))
        d.ellipse((px - rad, py - rad, px + rad, py + rad), fill=cc + (a,))
    for _ in range(nshard):
        ox = rng.uniform(-150, 150); vx = ox * 2.2 + rng.uniform(-120, 120); vy = rng.uniform(-620, -80); life = 1.0
        if age > life: continue
        px = cx + ox * 0.3 + vx * age; py = cy + vy * age + 0.5 * 1900 * age * age
        ang = rng.uniform(0, 6.28) + age * rng.uniform(-9, 9); wd = rng.uniform(8, 20); ht = rng.uniform(5, 11)
        ca, sa = math.cos(ang), math.sin(ang)
        pts = [(px + ca * dx - sa * dy, py + sa * dx + ca * dy) for dx, dy in ((-wd, -ht), (wd, -ht * 0.6), (wd * 0.7, ht), (-wd, ht * 0.8))]
        a = int(255 * (1 - age / life) ** 0.7)
        d.polygon(pts, fill=mix((14, 20, 32), col, 0.55) + (a,), outline=col + (a,))

def popup_draw(d, px, py, s, col, size, age, life=0.95, rise=80):
    if age < 0 or age > life: return
    k = age / life; sz = int(size * (1 + 0.35 * max(0, 1 - age / 0.09)))
    a = int(255 * (1 - k ** 2.2)); y = py - rise * (1 - (1 - k) ** 2)
    f = font('i', sz, 900)
    text(d, (px, y), s, f, col, alpha=a, shadow=2)

# ---------------------------------------------------------------- frames
def render_main(fm):
    img = MAIN_BG.copy(); d = ImageDraw.Draw(img, 'RGBA'); tm = fm / FPS; idx = IDX[fm]; di = min(NDAYS - 1, int(idx))
    # clock
    text(d, (W // 2, 108), quarter(di), font('d', 78), (255, 255, 255))
    frac = idx / (NDAYS - 1)
    d.rounded_rectangle((20, 158, 700, 162), 2, fill=(30, 41, 59, 255))
    d.rounded_rectangle((20, 158, 20 + 680 * frac, 162), 2, fill=(148, 163, 184, 255))
    for y in range(2017, 2027):
        xx = 20 + 680 * (_idx(f'{y}-01-02') / (NDAYS - 1)); d.line([(xx, 156), (xx, 164)], fill=(100, 116, 139, 255), width=1)
    flash = 0.0
    for s in (0, 1):
        S = SIM[s]; c = COLS[s]; x0, x1 = ARX[s]; ox = x0 + 6
        warn_red = (max(S.red[fm], 0.5) if S.warn[fm] else 0)
        if warn_red > 0:
            pulse = 0.5 + 0.5 * math.sin(tm * 14)
            rrect(d, (x0, ART, x1, ARB), 18, outline=RED + (int(80 + 150 * warn_red * pulse),), width=4)
            rrect(d, (x0, ART, x1, ARB), 18, fill=RED + (int(18 * warn_red * (0.4 + pulse)),))
        # slabs
        nxt = None
        for i, sl in enumerate(SLABS):
            bt = S.broken.get(i)
            if bt is not None and tm >= bt: continue
            if nxt is None: nxt = i
            top = FLOOR - pos_up(sl) - SLAB_H
            _sl = slab_sprite(s, i); img.paste(_sl, (x0 + 10, int(top)), _sl)
            if i == nxt:
                prox = clip01((S.y[fm] + S.r[fm] + 0.0) / pos_up(sl))
                a = int(40 + 130 * prox ** 3 * (0.6 + 0.4 * math.sin(tm * 12)))
                rrect(d, (x0 + 8, top - 2, x0 + 322, top + SLAB_H + 1), 9, outline=(255, 255, 255, a), width=2)
        # shatters (drawn on an arena-sized layer so particles never leave the arena)
        lay = Image.new('RGBA', (x1 - x0, ARB - ART), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay, 'RGBA'); lo = (x0, ART)
        for (te, i, bx, by) in S.shatter:
            age = tm - te
            if 0 <= age < 1.1:
                col = GOLD if SLABS[i] >= 1e6 else c
                draw_burst(lay, ld, ox + bx - lo[0], FLOOR - by - lo[1], age, 5000 * s + i, col, big=1.0 + 0.12 * i, nshard=12 + i, nspark=34 + 5 * i)
                if age < 0.9:
                    popup_draw(ld, 165, FLOOR - pos_up(SLABS[i]) - SLAB_H / 2 - lo[1], ('$1M' if SLABS[i] >= 1e6 else short_money(SLABS[i])) + '!', GOLD if SLABS[i] >= 1e6 else (255, 255, 255), 36 + 3 * i, age, life=0.75, rise=12)
                if age < 0.09: flash = max(flash, (1 - age / 0.09) * (0.10 + 0.012 * i) * (1 if s == 1 else 0.6))
        # ball trail / glow
        bx_, by_, r_ = ox + S.x[fm], FLOOR - S.y[fm], S.r[fm]
        mom = S.mom[fm]; red = S.red[fm]
        col = mix(c, RED, clip01(red * 1.3)) if (s == 1 or red > 0.5) else c
        ntr = int(6 + 30 * mom + 8 * min(1, abs(S.vy[fm]) / 2000))
        for k in range(ntr, 0, -1):
            for sb in (0.0, 0.25, 0.5, 0.75):
                kk = k - sb; ff = max(0, int(math.floor(fm - kk))); fr = (fm - kk) - ff
                f2 = min(NMAIN - 1, ff + 1)
                tx = lerp(S.x[ff], S.x[f2], fr); ty = lerp(S.y[ff], S.y[f2], fr)
                q = kk / ntr; rad = max(1.5, r_ * (1 - q) * 0.85); a = int(44 * (1 - q) ** 1.2 * (0.7 + 0.9 * mom)); rad *= 0.8
                d.ellipse((ox + tx - rad, FLOOR - ty - rad, ox + tx + rad, FLOOR - ty + rad), fill=col + (a,))
        gl = glow_sprite(r_ * (3.0 + 2.4 * mom), col, 0.75 + 0.2 * mom); paste(img, gl, bx_, by_)
        paste(img, ball_sprite(r_, col), bx_, by_)
        # warning pill
        if S.warn[fm]:
            pulse = 0.55 + 0.45 * math.sin(tm * 14)
            lab = f"{'NVDA' if s == 1 else 'S&P'} \u2212{S.dd[fm]*100:.0f}%"
            rrect(d, (x0 + 35, 284, x1 - 35, 332), 14, fill=(30, 8, 10, 215), outline=RED + (int(120 + 135 * pulse),), width=3)
            text(d, ((x0 + x1) // 2, 309), lab, font('d', 30), RED, alpha=int(200 + 55 * pulse))
        # popups
        for (te, px, py, delta, par) in S.popups:
            age = tm - te
            if 0 <= age <= 0.95:
                pos = delta >= 0; mag = abs(delta) / max(S.val[fm], 1)
                size = int(20 + 22 * clip01(math.log10(abs(delta) + 1) / 5.2))
                s_txt = ('+' if pos else '\u2212') + short_money(delta)
                pcol = (74, 222, 128) if pos else (248, 113, 113)
                px_ = min(max(ox + px, x0 + 190), x1 - 100); popup_draw(ld, px_ - lo[0], FLOOR - py - r_ - 40 - 34 * par - lo[1], s_txt, pcol, size, age)
        img.paste(lay, lo, lay)
        # HUD
        cx = (x0 + x1) // 2; v = S.val[fm]
        text(d, (cx, 1088), money(v), fit(money(v), 'd', 320, 48), (255, 255, 255))
        mult = f'{v/10000:.1f}x' if v < 1e5 else f'{v/10000:.0f}x'
        rrect(d, (cx - 72, 1120, cx + 72, 1170), 25, fill=mix((14, 20, 32), c, 0.28) + (255,), outline=c + (200,), width=2)
        text(d, (cx, 1146), mult, font('d', 34), c if s == 0 else (74, 222, 128))
        pf = clip01(math.log10(max(v, 1e4) / 1e4) / 2.0)
        bx0, bx1 = x0 + 15, x1 - 15
        rrect(d, (bx0, 1192, bx1, 1204), 6, fill=(30, 41, 59, 255))
        if pf > 0.01: rrect(d, (bx0, 1192, bx0 + (bx1 - bx0) * pf, 1204), 6, fill=c + (255,))
        for sl in SLABS: xx = bx0 + (bx1 - bx0) * math.log10(sl / 1e4) / 2.0; d.line([(xx, 1190), (xx, 1206)], fill=(11, 15, 23, 200), width=2)
        dd = S.dd[fm]
        if dd >= 0.10: tline, tcol = f'\u25BC \u2212{dd*100:.0f}% from peak', RED
        elif dd < 0.02: tline, tcol = '\u25B2 ALL-TIME HIGH', (74, 222, 128) if s == 1 else (96, 165, 250)
        else: tline, tcol = f'\u2212{dd*100:.0f}% from peak', (148, 163, 184)
        text(d, (cx, 1222), tline, font('d', 20), tcol)
    if flash > 0:
        img.paste((255, 255, 255), (0, 0, W, H), Image.new('L', (W, H), int(255 * min(flash, 0.35))))
    # shake
    amp = 0.0
    for (te, a) in SHAKE:
        age = tm - te
        if 0 <= age < 0.4: amp = max(amp, a * math.exp(-age / 0.11))
    if amp > 0.3:
        rr = random.Random(fm * 7919); dx = int(rr.uniform(-amp, amp)); dy = int(rr.uniform(-amp, amp))
        img = ImageChops.offset(img, dx, dy)
    return img

def render_end(fe):
    img = END_BG.copy(); d = ImageDraw.Draw(img, 'RGBA'); t = fe / FPS; cx = W // 2
    def ease(k): k = clip01(k); return 1 - (1 - k) ** 3
    text(d, (cx, 120), 'SAME $10,000  \u00B7  SAME 10 YEARS', fit('SAME $10,000  \u00B7  SAME 10 YEARS', 'i', 640, 34, 900), (226, 232, 240), alpha=int(255 * ease(t / 0.2)))
    text(d, (cx, 168), 'Dec 2, 2016  \u2192  Dec 2, 2026', font('i', 26, 600), (148, 163, 184), alpha=int(255 * ease(t / 0.2)))
    rows = [(0, 'S&P 500', VS[-1], 235), (1, 'NVIDIA', VN[-1], 530)]
    for (s, nm, v, y0), t0 in zip(rows, (0.0, 0.3)):
        k = ease((t - t0) / 0.35)
        if k <= 0: continue
        off = int((1 - k) * 60); a = int(255 * k); c = COLS[s]; h_ = 250
        rrect(d, (30, y0 + off, 690, y0 + h_ + off), 24, fill=mix((14, 20, 32), c, 0.14) + (a,), outline=c + (int(220 * k),), width=3)
        text(d, (60, y0 + 42 + off), nm, font('i', 38, 900), c if s == 0 else (74, 222, 128), anchor='lm', alpha=a)
        mult = f'{v/10000:.1f}x'
        text(d, (660, y0 + 48 + off), mult, font('d', 66), c if s == 0 else (74, 222, 128), anchor='rm', alpha=a)
        left = '$10,000 \u2192 ' + money(v)
        text(d, (60, y0 + 150 + off), left, fit(left, 'd', 600, 58), (255, 255, 255), anchor='lm', alpha=a)
        sub = 'dividends reinvested (SPY)' if s == 0 else f'peak {money(PEAK_V)} on {datetime.date.fromisoformat(PEAK_D).strftime("%b %-d, %Y")}'
        text(d, (60, y0 + 215 + off), sub, font('i', 24, 600), (148, 163, 184), anchor='lm', alpha=a)
    k = ease((t - 0.9) / 0.4)
    if k > 0:
        a = int(255 * k); off = int((1 - k) * 30)
        text(d, (cx, 860 + off), "The hardest part of 70x compounding", fit("The hardest part of 70x compounding", 'i', 660, 40, 800), (226, 232, 240), alpha=a)
        text(d, (cx, 912 + off), "isn't picking the winner.", font('i', 40, 800), (226, 232, 240), alpha=a)
    k = ease((t - 1.6) / 0.4)
    if k > 0:
        a = int(255 * k); off = int((1 - k) * 30)
        text(d, (cx, 1010 + off), "It's surviving 2022.", fit("It's surviving 2022.", 'i', 660, 66, 900), (74, 222, 128), alpha=a, shadow=2)
        text(d, (cx, 1075 + off), 'NVDA fell 66% peak-to-trough that year (\u221256% in late 2018)', fit('NVDA fell 66% peak-to-trough that year (\u221256% in late 2018)', 'i', 640, 22, 600), (248, 113, 113), alpha=a)
    text(d, (24, 1222), 'Source: Yahoo Finance, split & dividend-adjusted close', font('i', 14, 500), (107, 114, 128), anchor='ls', alpha=179)
    text(d, (24, 1241), 'NVDA vs SPY (S&P 500 total return) \u00B7 $10,000 lump sum', font('i', 14, 500), (107, 114, 128), anchor='ls', alpha=179)
    return img

def shift_rgb(img, dy, fill=BG):
    out = Image.new('RGB', (W, H), fill)
    src = img.convert('RGB')
    if dy == 0:
        return src
    if dy > 0 and dy < H:
        out.paste(src.crop((0, 0, W, H - dy)), (0, dy))
    elif dy < 0 and -dy < H:
        out.paste(src.crop((0, -dy, W, H)), (0, 0))
    return out

def render_intro(fi):
    t = fi / FPS
    img = INTRO_BG.copy()
    d = ImageDraw.Draw(img, 'RGBA')
    cx = W // 2
    def ease(k):
        k = clip01(k)
        return 1 - (1 - k) ** 3
    def fade_slide(t0, dur, dy0=18):
        k = ease((t - t0) / dur)
        return k, int((1 - k) * dy0), int(255 * k)

    # eyebrow pill
    k, dy, a = fade_slide(0.00, 0.40, 12)
    if k > 0:
        lab = '10-YEAR SIMULATION  \u00B7  REAL DAILY DATA'
        fnt = font('i', 16, 650)
        tw = fnt.getlength(lab)
        pw, ph = tw + 48, 42
        x0, y0 = cx - pw / 2, 250 + dy - ph / 2
        rrect(d, (x0, y0, x0 + pw, y0 + ph), 21, fill=(18, 24, 36, a), outline=(71, 85, 105, a), width=1)
        text(d, (cx, 250 + dy), lab, fnt, (148, 163, 184), alpha=a)

    # huge title
    k, dy, a = fade_slide(0.12, 0.50, 24)
    if k > 0:
        # soft split glow behind the title (blue left, green right)
        if a > 40:
            gl = a / 255
            paste(img, glow_sprite(160, BLUE, 0.28 * gl), cx - 110, 430 + dy)
            paste(img, glow_sprite(160, GREEN, 0.28 * gl), cx + 110, 430 + dy)
        text(d, (cx, 418 + dy), '$10,000', font('i', 96, 900), (255, 255, 255), alpha=a, shadow=3)
        text(d, (cx, 534 + dy), 'in 2016', font('i', 62, 800), (226, 232, 240), alpha=a)

    # VS badges
    k, dy, a = fade_slide(0.40, 0.50, 18)
    if k > 0:
        by = 700 + dy
        text(d, (cx, by), 'VS', font('i', 28, 800), (148, 163, 184), alpha=a)
        specs = ((cx - 196, 0, 'S&P 500', BLUE), (cx + 196, 1, 'NVIDIA', GREEN))
        for bcx, side, name, col in specs:
            bw, bh = 252, 90
            x0, y0 = bcx - bw / 2, by - bh / 2
            rrect(d, (x0, y0, x0 + bw, y0 + bh), 22,
                  fill=mix((14, 20, 32), col, 0.16) + (a,), outline=col + (int(210 * k),), width=2)
            paste(img, glow_sprite(46, col, 0.55 * (a / 255)), x0 + 40, by)
            paste(img, ball_sprite(16, col), x0 + 40, by)
            text(d, (x0 + 70, by), name, font('i', 30, 800), col if side == 0 else (74, 222, 128),
                 anchor='lm', alpha=a)

    # what this video shows
    k, dy, a = fade_slide(0.72, 0.45, 14)
    if k > 0:
        line1 = 'Same $10,000 lump sum. Dec 2016 \u2192 Dec 2026.'
        line2 = 'Every bounce breaks a wealth milestone \u2014 crashes included.'
        text(d, (cx, 860 + dy), line1, fit(line1, 'i', 640, 26, 700), (226, 232, 240), alpha=a)
        text(d, (cx, 912 + dy), line2, fit(line2, 'i', 660, 23, 600), (148, 163, 184), alpha=a)

    # subtle progress bar — fills across the intro, completes as the crossfade starts
    pb = clip01(t / (INTRO_T - XFADE))
    bar_a = int(200 * (1 - ease((t - (INTRO_T - XFADE)) / XFADE))) if t > INTRO_T - XFADE else 200
    if bar_a > 0:
        x0, x1, y0, y1 = 180, 540, 1184, 1194
        rrect(d, (x0, y0, x1, y1), 5, fill=(30, 41, 59, bar_a))
        if pb > 0.01:
            # left half leans blue, right half leans green as it fills
            mid = x0 + (x1 - x0) * pb
            rrect(d, (x0, y0, mid, y1), 5, fill=(148, 163, 184, bar_a))

    # Stagger the fade so title type is gone before the arena appears — no overlapping text.
    # Intro content fades 3.50–3.76s; arena slides/fades in 3.72–4.00s.
    intro_out = clip01((t - (INTRO_T - 0.50)) / 0.26)
    if intro_out > 0:
        e_out = intro_out * intro_out * (3 - 2 * intro_out)
        faded = Image.new('RGB', (W, H), BG)
        img = Image.blend(img.convert('RGB'), faded, e_out)
        img = shift_rgb(img, -int(28 * e_out))
    if t >= INTRO_T - 0.28:
        k = clip01((t - (INTRO_T - 0.28)) / 0.28)
        e = k * k * (3 - 2 * k)
        arena = shift_rgb(render_main(0), int(32 * (1 - e)))
        img = Image.blend(img.convert('RGB'), arena, e)
    return img

def render_frame(f):
    t = f / FPS
    if t < INTRO_T:
        img = render_intro(f)
    elif t < ARENA_END:
        img = render_main(f - int(round(INTRO_T * FPS)))
    else:
        img = render_end(f - int(round(ARENA_END * FPS)))
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W - 20, H - 24), '@n3wyork_kim', font=font('i', 18, 500), fill=(107, 114, 128, 179), anchor='rs')
    return img.convert('RGB').tobytes()

def init_worker():
    global MAIN_BG, END_BG, INTRO_BG
    MAIN_BG = make_main_bg(); END_BG = make_grid_bg(); INTRO_BG = make_grid_bg()
init_worker()

# ---------------------------------------------------------------- audio
def synth():
    n = int((END_T + 0.5) * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
    def add(t0, sig, gain=1.0, pan=0.0):
        i = int(t0 * SR)
        if i < 0 or i >= n: return
        m = min(len(sig), n - i); gl = math.cos((pan + 1) * math.pi / 4); gr = math.sin((pan + 1) * math.pi / 4)
        L[i:i + m] += sig[:m] * gain * gl; R[i:i + m] += sig[:m] * gain * gr
    def tt(dur): return np.arange(int(dur * SR)) / SR
    def marimba(f, dur=0.45, bright=1.0):
        t = tt(dur); e = np.exp(-t / 0.11)
        s = np.sin(2 * np.pi * f * t) + 0.38 * bright * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / 0.04) + 0.12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.02)
        return s * e * np.minimum(1, t / 0.002)
    def thud(dur=0.35):
        t = tt(dur); f = 38 + 55 * np.exp(-t / 0.05); ph = 2 * np.pi * np.cumsum(f) / SR
        return np.sin(ph) * np.exp(-t / 0.12) + 0.25 * np.sin(2 * ph) * np.exp(-t / 0.04)
    def bell(f, dur=1.4):
        t = tt(dur); s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.35) + 0.3 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.15)
        return s * np.exp(-t / 0.55) * np.minimum(1, t / 0.003)
    def shatter(i, big=1.0, dur=1.3):
        t = tt(dur); nz = rng.standard_normal(len(t)); hp = np.diff(nz, prepend=0); hp = np.diff(hp, prepend=0)
        s = 0.55 * hp * np.exp(-t / 0.16) / 2
        base = 392.0 * 2 ** (i / 12 * 1.5)
        for k, ratio in enumerate((1, 1.2599, 1.4983, 1.8877, 2.0, 2.52)):
            fr = base * ratio; s += 0.22 * np.sin(2 * np.pi * fr * t) * np.exp(-t / (0.5 - 0.04 * k)) * np.minimum(1, t / 0.002)
        for fr in (3520, 4698, 5920): s += 0.07 * np.sin(2 * np.pi * fr * t) * np.exp(-t / 0.2)
        sub = np.sin(2 * np.pi * (46 + 3 * i) * t * (1 + 0.5 * np.exp(-t / 0.08))) * np.exp(-t / 0.55) * 0.9
        return (s + sub) * big
    pent = [0, 2, 4, 7, 9]
    def note_freq(v, side):
        k = int(clip01(math.log10(max(v, 1e4) / 1e4) / 2.05) * 13)
        semis = pent[k % 5] + 12 * (k // 5)
        return 261.63 * 2 ** (semis / 12) * (1.0 if side == 1 else 0.5)
    # title-card swell at 0.15s, then every arena event is shifted by +INTRO_T
    def pad_chord(dur=2.8):
        tt_ = tt(dur)
        env = np.minimum(1.0, tt_ / 0.50) ** 1.2 * np.exp(-tt_ / 1.55) * np.minimum(1.0, (dur - tt_) / 0.45)
        sig = np.zeros_like(tt_)
        for fr, g in ((130.81, 0.22), (196.00, 0.12), (261.63, 0.42), (329.63, 0.30), (392.00, 0.24), (523.25, 0.10)):
            sig += g * np.sin(2 * np.pi * fr * tt_) * (1 + 0.015 * np.sin(2 * np.pi * 0.35 * tt_))
        return sig * env
    add(0.15, pad_chord(2.8), 0.26)
    add(0.15, bell(523.25, 2.4), 0.14)
    add(0.30, bell(659.25, 2.1), 0.09)
    add(0.46, bell(783.99, 1.9), 0.07)
    off = INTRO_T
    for s in (0, 1):
        S = SIM[s]; pan = -0.35 if s == 0 else 0.35
        for (tl, v, rise_, dr) in S.floor:
            vol = 0.18 + 0.30 * clip01(rise_ / 400) + (0.08 if s == 1 else 0)
            if dr < -0.025 and s == 1: add(off + tl, thud(0.3), 0.55 * min(1, abs(dr) / 0.06 + 0.4), pan); add(off + tl, marimba(note_freq(v, s) * 0.5, 0.3), vol * 0.7, pan)
            else: add(off + tl, marimba(note_freq(v, s), 0.4, 1.0 if s == 1 else 0.6), vol, pan)
        for (tl, v, yy) in S.wall: add(off + tl, marimba(note_freq(v, s) * 2, 0.12, 0.3), 0.07, pan)
        for (tl, i, x, y) in S.shatter: add(off + tl, shatter(i, 0.55 + 0.06 * i if s == 1 else 0.45 + 0.04 * i), 0.8, pan * 0.5)
        prev = False
        for f in range(NMAIN):
            if S.warn[f] and not prev: add(off + f / FPS, thud(0.5), 0.8, pan); add(off + f / FPS, bell(110, 0.9), 0.12, pan)
            prev = S.warn[f]
    # end card chime
    for k, fr in enumerate((523.25, 659.25, 783.99, 1046.5)): add(ARENA_END + 0.12 * k, bell(fr, 1.8), 0.28)
    add(ARENA_END, shatter(2, 0.5, 1.2), 0.5)
    mix_ = np.stack([L, R], 1); mix_ = np.tanh(mix_ * 1.4)
    mix_ = mix_ / np.abs(mix_).max() * (10 ** (-5.5 / 20))
    pcm = (mix_ * 32767).astype('<i2')
    with wave.open(WAV, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('audio peak dBFS', 20 * math.log10(np.abs(mix_).max()))

# ---------------------------------------------------------------- main
if __name__ == '__main__':
    total = int(round(END_T * FPS))
    if '--preview' in sys.argv:
        for name, tsec in (('intro', 1.5), ('xfade', 3.8), ('arena', 4.2), ('end', 44.0)):
            f = min(int(round(tsec * FPS)), int(round(END_T * FPS)) - 1)
            b = render_frame(f); Image.frombytes('RGB', (W, H), b).save(f'/tmp/sim_v3_{name}.png')
        sys.exit()
    synth()
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', WAV, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
           '-c:a', 'aac', '-ar', '44100', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT_MP4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(8) as pool:
        for i, b in enumerate(pool.imap(render_frame, range(total), chunksize=4)):
            p.stdin.write(b)
            if i % 300 == 0: print('frame', i, '/', total, flush=True)
    p.stdin.close(); p.wait(); print('done', OUT_MP4)
