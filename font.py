"""font.py -- hand-drawn vector stroke font (slab-serif style), pure stdlib.

Written fresh in this recorded session for news-image-20261206.
Glyphs are polylines in a 1000-unit em box (baseline y=0, cap 700,
x-height 500, descender -220). Curves come from the arc() helper, so
no glyph is a bitmap: every size renders crisply from the same data.
Stroke width is a render parameter (regular vs bold), so one outline
set serves all weights. Glyph bitmaps are cached per (char, size,
bold) and blitted with alpha.
"""
import math

EM = 1000


def L(x0, y0, x1, y1):
    return [(float(x0), float(y0)), (float(x1), float(y1))]


def A(cx, cy, rx, ry, a0, a1, n=12):
    pts = []
    steps = max(3, n)
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return pts


def C(cx, cy, r):
    return A(cx, cy, r, r, 0, 360, 16)


def S(x, y, w=55):
    """Slab-serif tick centred on (x, y)."""
    return [(x - w, float(y)), (x + w, float(y))]


# Each glyph: (advance, [stroke, ...]); a stroke is a polyline.
GLYPHS = {}

# ---------------- UPPERCASE ----------------
GLYPHS['A'] = (720, [L(60, 0, 360, 700), L(660, 0, 360, 700),
                     L(215, 280, 505, 280), S(60, 0), S(660, 0)])
GLYPHS['B'] = (660, [L(120, 0, 120, 700), S(120, 0), S(120, 700),
                     A(400, 530, 260, 170, -90, 90),
                     A(410, 170, 250, 170, -90, 90),
                     L(120, 350, 400, 350)])
GLYPHS['C'] = (680, [A(360, 350, 300, 350, 45, 315)])
GLYPHS['D'] = (700, [L(120, 0, 120, 700), S(120, 0), S(120, 700),
                     A(120, 350, 380, 350, -90, 90)])
GLYPHS['E'] = (620, [L(150, 0, 150, 700), S(150, 0), S(150, 700),
                     L(150, 700, 560, 700), L(150, 350, 500, 350),
                     L(150, 0, 540, 0)])
GLYPHS['F'] = (600, [L(150, 0, 150, 700), S(150, 0), S(150, 700),
                     L(150, 700, 560, 700), L(150, 350, 480, 350)])
GLYPHS['G'] = (700, [A(360, 350, 300, 350, 45, 315),
                     L(400, 330, 660, 330), L(660, 330, 660, 120)])
GLYPHS['H'] = (720, [L(120, 0, 120, 700), L(600, 0, 600, 700),
                     L(120, 350, 600, 350),
                     S(120, 0), S(120, 700), S(600, 0), S(600, 700)])
GLYPHS['I'] = (320, [L(160, 0, 160, 700), S(160, 0), S(160, 700)])
GLYPHS['J'] = (600, [L(420, 700, 420, 140), A(270, 140, 150, 140, 180, 360),
                     L(240, 700, 600, 700)])
GLYPHS['K'] = (680, [L(120, 0, 120, 700), S(120, 0), S(120, 700),
                     L(600, 700, 150, 300), L(300, 380, 620, 0)])
GLYPHS['L'] = (580, [L(150, 0, 150, 700), S(150, 0), S(150, 700),
                     L(150, 0, 540, 0)])
GLYPHS['M'] = (760, [L(80, 0, 80, 700), L(80, 700, 380, 140),
                     L(380, 140, 680, 700), L(680, 700, 680, 0),
                     S(80, 0), S(680, 0)])
GLYPHS['N'] = (720, [L(80, 0, 80, 700), L(80, 700, 640, 0),
                     L(640, 0, 640, 700), S(80, 0), S(640, 0)])
GLYPHS['O'] = (740, [A(370, 350, 300, 350, 0, 360, 20)])
GLYPHS['P'] = (640, [L(120, 0, 120, 700), S(120, 0), S(120, 700),
                     A(400, 520, 240, 180, -90, 90), L(120, 700, 400, 700)])
GLYPHS['Q'] = (760, [A(370, 350, 300, 350, 0, 360, 20),
                     L(520, 180, 690, 0)])
GLYPHS['R'] = (680, [L(120, 0, 120, 700), S(120, 0), S(120, 700),
                     A(400, 520, 240, 180, -90, 90), L(120, 700, 400, 700),
                     L(400, 340, 650, 0)])
GLYPHS['S'] = (680, [[(620, 560), (520, 660), (360, 700), (180, 660),
                     (80, 560), (120, 450), (360, 350), (600, 250),
                     (640, 140), (520, 40), (360, 0), (180, 40), (80, 140)]])
GLYPHS['T'] = (680, [L(60, 700, 620, 700), L(340, 700, 340, 0), S(340, 0)])
GLYPHS['U'] = (720, [L(120, 700, 120, 180), A(360, 180, 240, 180, 180, 360),
                     L(600, 180, 600, 700), S(120, 700), S(600, 700)])
GLYPHS['V'] = (700, [L(80, 700, 350, 0), L(620, 700, 350, 0),
                     S(80, 700), S(620, 700)])
GLYPHS['W'] = (940, [L(60, 700, 180, 0), L(180, 0, 470, 520),
                     L(470, 520, 760, 0), L(760, 0, 880, 700),
                     S(60, 700), S(880, 700)])
GLYPHS['X'] = (680, [L(100, 0, 580, 700), L(580, 0, 100, 700)])
GLYPHS['Y'] = (680, [L(80, 700, 340, 320), L(600, 700, 340, 320),
                     L(340, 320, 340, 0), S(340, 0)])
GLYPHS['Z'] = (660, [L(120, 700, 580, 700), L(580, 700, 120, 0),
                     L(120, 0, 580, 0)])

# ---------------- LOWERCASE ----------------
GLYPHS['a'] = (600, [C(320, 250, 200), L(520, 0, 520, 700),
                     A(320, 600, 200, 110, 0, 180)])
GLYPHS['b'] = (600, [L(140, 0, 140, 700), A(340, 250, 200, 250, -90, 90),
                     L(140, 500, 340, 500)])
GLYPHS['c'] = (560, [A(340, 250, 210, 250, 50, 310)])
GLYPHS['d'] = (600, [A(300, 250, 200, 250, 90, 270), L(500, 0, 500, 700),
                     L(500, 500, 300, 500)])
GLYPHS['e'] = (580, [A(330, 250, 210, 250, 25, 335), L(140, 280, 520, 280)])
GLYPHS['f'] = (500, [L(340, 0, 340, 700), A(340, 700, 140, 140, 0, 180),
                     L(180, 520, 480, 520)])
GLYPHS['g'] = (600, [C(320, 250, 200), L(520, 250, 520, -220),
                     A(350, -220, 170, 120, 180, 360)])
GLYPHS['h'] = (600, [L(140, 0, 140, 700), A(340, 250, 200, 250, 0, 180),
                     L(540, 0, 540, 250)])
GLYPHS['i'] = (340, [L(300, 0, 300, 500), C(300, 620, 48)])
GLYPHS['j'] = (420, [L(340, 0, 340, 500), C(340, 620, 48),
                     A(290, -120, 110, 120, 180, 360)])
GLYPHS['k'] = (580, [L(140, 0, 140, 700), L(560, 500, 160, 220),
                     L(300, 300, 540, 0)])
GLYPHS['l'] = (300, [L(300, 0, 300, 700)])
GLYPHS['m'] = (900, [L(120, 0, 120, 500), A(300, 250, 180, 250, 0, 180),
                     L(480, 0, 480, 250), A(660, 250, 180, 250, 0, 180),
                     L(840, 0, 840, 250)])
GLYPHS['n'] = (580, [L(140, 0, 140, 500), A(320, 250, 180, 250, 0, 180),
                     L(500, 0, 500, 250)])
GLYPHS['o'] = (580, [C(300, 250, 210)])
GLYPHS['p'] = (600, [L(140, -220, 140, 500), A(340, 250, 200, 250, -90, 90),
                     L(140, 500, 340, 500)])
GLYPHS['q'] = (600, [A(280, 250, 200, 250, 90, 270), L(480, -220, 480, 500),
                     L(480, 500, 280, 500)])
GLYPHS['r'] = (480, [L(140, 0, 140, 500), A(330, 400, 130, 120, 0, 120)])
GLYPHS['s'] = (560, [[(465, 322), (401, 356), (300, 370), (186, 356),
                     (123, 322), (148, 284), (300, 250), (452, 216),
                     (477, 178), (401, 144), (300, 130), (186, 144),
                     (123, 178)]])
GLYPHS['t'] = (480, [L(320, -60, 320, 620), A(320, 620, 120, 100, 0, 180),
                     L(180, 380, 460, 380)])
GLYPHS['u'] = (580, [L(140, 500, 140, 120), A(320, 120, 180, 120, 180, 360),
                     L(500, 120, 500, 500)])
GLYPHS['v'] = (560, [L(100, 500, 300, 0), L(500, 500, 300, 0)])
GLYPHS['w'] = (820, [L(60, 500, 160, 0), L(160, 0, 410, 360),
                     L(410, 360, 660, 0), L(660, 0, 760, 500)])
GLYPHS['x'] = (560, [L(120, 0, 480, 500), L(480, 0, 120, 500)])
GLYPHS['y'] = (560, [L(100, 500, 300, 0), L(500, 500, 300, 0),
                     L(300, 0, 180, -220)])
GLYPHS['z'] = (540, [L(120, 500, 480, 500), L(480, 500, 120, 0),
                     L(120, 0, 480, 0)])

# ---------------- DIGITS ----------------
GLYPHS['0'] = (680, [A(350, 350, 280, 350, 0, 360, 20)])
GLYPHS['1'] = (620, [L(430, 0, 430, 700), L(190, 560, 430, 700),
                     L(250, 0, 610, 0)])
GLYPHS['2'] = (660, [A(350, 520, 260, 180, 20, 200),
                     L(610, 340, 180, 0), L(180, 0, 620, 0)])
GLYPHS['3'] = (660, [A(360, 520, 260, 180, -90, 90),
                     A(360, 180, 280, 180, -90, 90)])
GLYPHS['4'] = (660, [L(480, 700, 120, 140), L(120, 140, 600, 140),
                     L(480, 700, 480, 0)])
GLYPHS['5'] = (660, [L(170, 700, 580, 700), L(170, 700, 170, 400),
                     A(370, 200, 270, 200, -90, 90), L(180, 380, 370, 380)])
GLYPHS['6'] = (660, [A(350, 230, 260, 230, 0, 360, 16),
                     A(350, 480, 260, 220, 100, 300)])
GLYPHS['7'] = (620, [L(160, 700, 600, 700), L(600, 700, 280, 0)])
GLYPHS['8'] = (660, [A(350, 520, 240, 180, 0, 360, 14),
                     A(350, 180, 260, 180, 0, 360, 14)])
GLYPHS['9'] = (660, [A(350, 470, 260, 230, 0, 360, 16),
                     A(350, 220, 260, 220, -80, 100)])

# ---------------- PUNCTUATION ----------------
GLYPHS[' '] = (300, [])
GLYPHS['.'] = (360, [C(300, 40, 55)])
GLYPHS[','] = (360, [C(300, 40, 55), L(300, 0, 220, -160)])
GLYPHS[':'] = (360, [C(300, 520, 55), C(300, 180, 55)])
GLYPHS[';'] = (360, [C(300, 520, 55), C(300, 180, 55), L(300, 140, 220, -40)])
GLYPHS['!'] = (360, [L(300, 240, 300, 700), C(300, 60, 50)])
GLYPHS['?'] = (560, [A(320, 540, 220, 170, 10, 290), L(320, 360, 320, 240),
                     C(320, 60, 62)])
GLYPHS["'"] = (360, [L(320, 700, 260, 520)])
GLYPHS['\u2018'] = (360, [L(260, 700, 320, 520)])
GLYPHS['\u2019'] = (360, [L(320, 700, 260, 520)])
GLYPHS['"'] = (520, [L(240, 700, 180, 520), L(440, 700, 380, 520)])
GLYPHS['\u201c'] = (520, [L(180, 700, 240, 520), L(380, 700, 440, 520)])
GLYPHS['\u201d'] = (520, [L(240, 700, 180, 520), L(440, 700, 380, 520)])
GLYPHS['-'] = (620, [L(120, 350, 560, 350)])
GLYPHS['\u2013'] = (680, [L(80, 350, 600, 350)])
GLYPHS['\u2014'] = (700, [L(40, 350, 660, 350)])
GLYPHS['/'] = (560, [L(180, 0, 520, 700)])
GLYPHS['('] = (420, [A(420, 350, 220, 350, 90, 270)])
GLYPHS[')'] = (420, [A(120, 350, 220, 350, -90, 90)])
GLYPHS['&'] = (700, [C(320, 180, 190), L(500, 350, 180, 700),
                     A(320, 520, 200, 180, 200, 340)])
GLYPHS['%'] = (720, [C(200, 520, 130), C(500, 180, 130),
                     L(140, 0, 580, 700)])
GLYPHS['$'] = (640, [[(620, 560), (520, 660), (360, 700), (180, 660),
                     (80, 560), (120, 450), (360, 350), (600, 250),
                     (640, 140), (520, 40), (360, 0), (180, 40), (80, 140)],
                     L(350, 760, 350, -60)])
GLYPHS['#'] = (680, [L(260, 0, 300, 700), L(440, 0, 480, 700),
                     L(120, 480, 580, 480), L(120, 240, 580, 240)])
GLYPHS['@'] = (760, [A(380, 350, 300, 300, 0, 360, 20),
                     A(380, 350, 150, 150, 90, 450),
                     L(530, 350, 530, 80)])
GLYPHS['*'] = (640, [L(320, 620, 320, 280), L(170, 540, 470, 360),
                     L(470, 540, 170, 360)])
GLYPHS['+'] = (700, [L(120, 350, 580, 350), L(350, 80, 350, 620)])
GLYPHS['='] = (680, [L(120, 280, 560, 280), L(120, 420, 560, 420)])
GLYPHS['<'] = (620, [L(560, 120, 160, 350), L(160, 350, 560, 580)])
GLYPHS['>'] = (620, [L(120, 120, 520, 350), L(520, 350, 120, 580)])
GLYPHS['['] = (400, [L(340, 700, 180, 700), L(340, 700, 340, 0),
                     L(340, 0, 180, 0)])
GLYPHS[']'] = (400, [L(60, 700, 220, 700), L(220, 700, 220, 0),
                     L(220, 0, 60, 0)])
GLYPHS['^'] = (620, [L(120, 220, 350, 620), L(580, 220, 350, 620)])
GLYPHS['_'] = (700, [L(80, 0, 620, 0)])
GLYPHS['`'] = (340, [L(300, 700, 220, 540)])
GLYPHS['\u00b7'] = (380, [C(300, 350, 55)])
GLYPHS['\u00d7'] = (640, [L(180, 220, 520, 480), L(520, 220, 180, 480)])
GLYPHS['\u00b0'] = (420, [C(300, 620, 95)])
GLYPHS['\u2026'] = (700, [C(160, 40, 58), C(350, 40, 58), C(540, 40, 58)])
GLYPHS['|'] = (280, [L(140, 0, 140, 700)])
GLYPHS['~'] = (640, [A(200, 350, 150, 100, 200, 340),
                     A(460, 350, 150, 100, 20, 160)])


def _fallback(char):
    """Hollow box for any glyph not drawn above."""
    return (560, [L(120, 0, 120, 700), L(120, 700, 480, 700),
                  L(480, 700, 480, 0), L(480, 0, 120, 0)])


_CACHE = {}


def _render_glyph(char, size, bold):
    """Render one glyph to an alpha bitmap at 2x supersampling.

    Returns (w, h, off_x, off_y, alpha_bytes). off_x/off_y are the
    bitmap origin relative to the pen position (baseline y=0).
    off_y is negative (bitmap top sits above the baseline).
    A 2 px pad is kept on all four sides (standard point 32).
    """
    adv, strokes = GLYPHS.get(char) or _fallback(char)
    scale = size / float(EM)
    # stroke width in output px; floor keeps tiny sizes legible
    wd = size * (0.115 if bold else 0.075)
    wd = max(wd, 1.6 if bold else 1.1)
    ss = 2  # supersample factor
    # bounding box in font units, padded by stroke width + margin
    pad = wd / scale + 60
    xs, ys = [], []
    for st in strokes:
        for (x, y) in st:
            xs.append(x)
            ys.append(y)
    if not xs:
        return (0, 0, 0, 0, b"")
    x0 = min(xs) - pad
    x1 = max(xs) + pad
    y0 = min(ys) - pad
    y1 = max(ys) + pad
    bw = int(math.ceil((x1 - x0) * scale))
    bh = int(math.ceil((y1 - y0) * scale))
    bw = max(1, bw)
    bh = max(1, bh)
    # hi-res mask (1 bit per pixel, supersampled)
    hw, hh = bw * ss, bh * ss
    mask = bytearray(hw * hh)
    hwd = wd * ss  # stroke width is already in output pixels
    for st in strokes:
        for i in range(len(st) - 1):
            ax = (st[i][0] - x0) * scale * ss
            ay = (y1 - st[i][1]) * scale * ss
            bx = (st[i + 1][0] - x0) * scale * ss
            by = (y1 - st[i + 1][1]) * scale * ss
            _thick_line(mask, hw, hh, ax, ay, bx, by, hwd)
    # downsample 2x2 -> alpha
    alpha = bytearray(bw * bh)
    for j in range(bh):
        for i in range(bw):
            s = (mask[(2 * j) * hw + 2 * i] + mask[(2 * j) * hw + 2 * i + 1]
                 + mask[(2 * j + 1) * hw + 2 * i]
                 + mask[(2 * j + 1) * hw + 2 * i + 1])
            alpha[j * bw + i] = s * 255 // 4
    off_x = int(math.floor(x0 * scale))
    off_y = -int(math.ceil(y1 * scale))
    return (bw, bh, off_x, off_y, bytes(alpha))


def _thick_line(mask, w, h, x0, y0, x1, y1, wd):
    """Draw a thick line into a 1-bit mask (bytearray)."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    if ln < 0.01:
        _disc(mask, w, h, x0, y0, wd / 2.0)
        return
    nx, ny = -dy / ln * wd / 2.0, dx / ln * wd / 2.0
    _poly(mask, w, h, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny),
                       (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
    _disc(mask, w, h, x0, y0, wd / 2.0)
    _disc(mask, w, h, x1, y1, wd / 2.0)


def _disc(mask, w, h, cx, cy, r):
    r = int(math.ceil(r))
    if r <= 0:
        return
    cx, cy = int(round(cx)), int(round(cy))
    for dy in range(-r, r + 1):
        dx = int(math.sqrt(max(0, r * r - dy * dy)))
        y = cy + dy
        if 0 <= y < h:
            x0 = max(0, cx - dx)
            x1 = min(w - 1, cx + dx)
            base = y * w
            for x in range(x0, x1 + 1):
                mask[base + x] = 1


def _poly(mask, w, h, pts):
    ys = [p[1] for p in pts]
    y0 = max(0, int(math.ceil(min(ys))))
    y1 = min(h - 1, int(math.floor(max(ys))))
    n = len(pts)
    for y in range(y0, y1 + 1):
        xs = []
        for i in range(n):
            x0, y0p = pts[i]
            x1, y1p = pts[(i + 1) % n]
            if (y0p <= y < y1p) or (y1p <= y < y0p):
                t = (y + 0.5 - y0p) / (y1p - y0p)
                xs.append(x0 + t * (x1 - x0))
        if len(xs) < 2:
            continue
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            xa = max(0, int(math.ceil(xs[k])))
            xb = min(w - 1, int(math.floor(xs[k + 1])))
            base = y * w
            for x in range(xa, xb + 1):
                mask[base + x] = 1


def glyph_bitmap(char, size, bold=False):
    key = (char, size, bold)
    g = _CACHE.get(key)
    if g is None:
        g = _render_glyph(char, size, bold)
        _CACHE[key] = g
    return g


def _track(size, tracking):
    """Extra letter-spacing for tiny sizes (keeps small text legible)."""
    return tracking + (0.45 if size <= 11 else 0.0)


def advance_of(char, size, bold=False):
    adv, _ = GLYPHS.get(char) or _fallback(char)
    return adv * size / float(EM)


def text_width(text, size, bold=False, tracking=0.0):
    tr = _track(size, tracking)
    w = 0.0
    for ch in text:
        w += advance_of(ch, size, bold) + tr
    return w - tr if text else 0.0


def draw_text(canvas, x, y_baseline, text, size, color, bold=False,
              tracking=0.0):
    """Draw text with baseline at y_baseline; returns width drawn."""
    tr = _track(size, tracking)
    pen = float(x)
    for ch in text:
        bw, bh, ox, oy, alpha = glyph_bitmap(ch, size, bold)
        if bw and bh:
            canvas.blit_alpha(alpha, bw, bh, int(round(pen)) + ox,
                              int(round(y_baseline)) + oy, color)
        pen += advance_of(ch, size, bold) + tr
    return pen - x - tr if text else 0.0


def wrap_text(text, size, maxw, bold=False, tracking=0.0):
    """Greedy word wrap; returns list of lines (may be empty strings)."""
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for wd in words:
            trial = wd if not cur else cur + " " + wd
            if text_width(trial, size, bold, tracking) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        lines.append(cur)
    return lines


def fit_line(text, size, maxw, bold=False, tracking=0.0):
    """One line, truncated with an ellipsis when it does not fit."""
    if text_width(text, size, bold, tracking) <= maxw:
        return text
    ell = "\u2026"
    ew = text_width(ell, size, bold, tracking)
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if text_width(text[:mid], size, bold, tracking) + ew <= maxw:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo] + ell
