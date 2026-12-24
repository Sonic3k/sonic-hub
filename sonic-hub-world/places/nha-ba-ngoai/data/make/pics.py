"""python3 pics.py [folder] : what the surfaces of phố Cầu Gỗ wear that no other place has: tiles, the garden on the wall, lace, ironwork, frets. All drawn here, none cut from a photograph"""
import sys, os, math, numpy as np, cv2, cairocffi as cairo
OUT = sys.argv[1] if len(sys.argv) > 1 and '/' in sys.argv[1] else os.environ.get('TEX', '/home/claude/vb/make/tex'); os.makedirs(OUT, exist_ok=True); rng = np.random.default_rng(13)
hx = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4))
def surf(w, h, bg=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    if bg: c.set_source_rgb(*hx(bg)); c.paint()
    return s, c
def arr(s, alpha=False):
    s.flush(); w, h = s.get_width(), s.get_height(); a = np.ndarray((h, w, 4), np.uint8, bytearray(s.get_data())).copy()
    if not alpha: return a[..., :3]
    k = a[..., 3:].astype(np.float32); rgb = np.where(k > 0, a[..., :3] * 255. / np.maximum(k, 1), 0); solid = cv2.dilate((rgb * (k > 60)).astype(np.uint8), np.ones((9, 9), np.uint8)); rgb = np.where(k > 60, rgb, solid); return np.dstack([rgb.clip(0, 255).astype(np.uint8), a[..., 3]])
def save(name, a, q=86): cv2.imwrite(f'{OUT}/{name}.webp', a, [cv2.IMWRITE_WEBP_QUALITY, q])
def soft(g, s): m = min(int(s * 4) + 2, min(g.shape) - 1); return cv2.GaussianBlur(np.pad(g, m, mode='wrap'), (0, 0), s)[m:-m, m:-m]
def grain(a, k=5, s=1.2, seed=1):
    g = soft(np.random.default_rng(seed).normal(0, 1, a.shape[:2]).astype(np.float32), s); g = g / g.std() * k; return (a.astype(np.float32) + g[..., None]).clip(0, 255).astype(np.uint8)
def cloud(n, s, seed): g = soft(np.random.default_rng(seed).normal(0, 1, (n, n)).astype(np.float32), s); return g / g.std()
def tiles(name, n, S, cols, joint, seed, mott=6, jw=2, spread=5):
    """plain cement tiles, n x n of them on S pixels"""
    S = S // n * n; a = np.zeros((S, S, 3), np.float32); r = np.random.default_rng(seed); q = S // n; J = np.zeros((S, S), np.float32)
    for i in range(n):
        for j in range(n): a[i * q:(i + 1) * q, j * q:(j + 1) * q] = np.array(hx(cols[r.integers(len(cols))]))[::-1] * 255 + r.normal(0, spread)
    for i in range(n): cv2.line(J, (0, i * q), (S, i * q), 1, jw, cv2.LINE_AA); cv2.line(J, (i * q, 0), (i * q, S), 1, jw, cv2.LINE_AA)
    a += (cloud(S, S / 26, seed) * mott + cloud(S, 2.4, seed + 1) * mott * .5)[..., None]; a = a * (1 - J[..., None]) + np.array(hx(joint))[::-1] * 255 * J[..., None]; save(name, a.clip(0, 255).astype(np.uint8))
def figured(name, bg, dark, pale, mid, seed):
    """the old patterned cement tile: four make a ring of leaves round a star; one picture is two by two"""
    S = 512; s, c = surf(S, S, bg); q = S / 2
    def leafy(x, y, a, L, w, col):
        c.save(); c.translate(x, y); c.rotate(a); c.move_to(0, 0); c.curve_to(L * .3, -w, L * .75, -w * .8, L, 0); c.curve_to(L * .75, w * .8, L * .3, w, 0, 0); c.set_source_rgb(*hx(col)); c.fill(); c.restore()
    for ox in (0, S):
        for oy in (0, S):                                                                # a medallion at every corner of the picture
            c.set_line_width(q * .10); c.set_source_rgb(*hx(dark)); c.arc(ox, oy, q * .72, 0, 7); c.stroke(); c.set_line_width(q * .025); c.set_source_rgb(*hx(pale)); c.arc(ox, oy, q * .80, 0, 7); c.stroke(); c.arc(ox, oy, q * .63, 0, 7); c.stroke()
            for k in range(16): a = k * math.pi / 8; leafy(ox + math.cos(a) * q * .2, oy + math.sin(a) * q * .2, a, q * (.40 if k % 2 else .34), q * .055, mid if k % 2 else dark)
            c.set_source_rgb(*hx(pale)); c.arc(ox, oy, q * .17, 0, 7); c.fill(); c.set_source_rgb(*hx(dark)); c.arc(ox, oy, q * .10, 0, 7); c.fill(); c.set_source_rgb(*hx(pale)); c.arc(ox, oy, q * .045, 0, 7); c.fill()
    for k in range(8): a = k * math.pi / 4; leafy(q + math.cos(a) * q * .05, q + math.sin(a) * q * .05, a, q * (.30 if k % 2 else .36), q * .07, dark if k % 2 else mid)
    c.set_source_rgb(*hx(pale)); c.arc(q, q, q * .06, 0, 7); c.fill()
    for (x, y) in ((q, 0), (0, q), (q, S), (S, q)):
        for k in range(4): a = math.pi / 4 + k * math.pi / 2; leafy(x, y, a, q * .26, q * .05, dark)
        c.set_source_rgb(*hx(pale)); c.arc(x, y, q * .05, 0, 7); c.fill()
    c.set_line_width(1.5); c.set_source_rgba(.2, .2, .18, .55); [(c.move_to(v, 0), c.line_to(v, S), c.stroke(), c.move_to(0, v), c.line_to(S, v), c.stroke()) for v in (q, .5)]
    a = arr(s).astype(np.float32); a = a * (1 + .05 * cloud(S, 14, seed)[..., None]) + cloud(S, 1.6, seed + 1)[..., None] * 4; w = np.clip(cloud(S, 30, seed + 2) * .10 + .06, 0, .3)[..., None]; a = a * (1 - w) + np.array([150, 160, 160.]) * w; save(name, a.clip(0, 255).astype(np.uint8))
def garden():
    """the photograph wall: tall trunks against a pale wood, a lawn in the sun, beds of tulips in rows"""
    W, H = 1472, 1016; s, c = surf(W, H, '#c9d6a0'); r = np.random.default_rng(3); y0 = 430
    g = cairo.LinearGradient(0, 0, 0, y0 + 40); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#8fae62'), (.45, '#c3d29a'), (.8, '#e3e6bf'), (1, '#9fb56a'))]; c.set_source(g); c.rectangle(0, 0, W, y0 + 60); c.fill()
    for i in range(150):                                                                 # the far wood: thin grey stems in a haze
        x = r.uniform(0, W); w = r.uniform(1.5, 6); d = r.random(); c.set_source_rgba(.32 + .3 * d, .36 + .28 * d, .26 + .24 * d, .85 - .3 * d); c.set_line_width(w * (1.2 - d * .6)); c.move_to(x, y0 + 6 - 14 * d); c.line_to(x + r.normal(0, 14), -10); c.stroke()
    for i in range(5200):                                                                # leaves against the light
        x, y = r.uniform(0, W), abs(r.normal(0, 1)) * 190 - 20; t = r.random(); q = np.array([.35, .5, .16]) * (1 - t) + np.array([.78, .86, .42]) * t; c.set_source_rgba(*q, .5); c.arc(x, y, r.uniform(3, 11), 0, 7); c.fill()
    for i in range(1500): x, y = r.uniform(0, W), y0 + r.normal(-10, 12); t = r.random(); c.set_source_rgba(*(np.array([.2, .34, .12]) * (1 - t) + np.array([.42, .56, .2]) * t), .8); c.arc(x, y, r.uniform(4, 13), 0, 7); c.fill()
    g = cairo.LinearGradient(0, y0, 0, H); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#7ea044'), (.18, '#5f9a35'), (.5, '#3f7f2a'), (.78, '#6a9a34'), (1, '#8a9f3c'))]; c.set_source(g); c.rectangle(0, y0, W, H); c.fill()
    for i in range(46): y = y0 + (H - y0) * r.random() ** 1.3; c.set_source_rgba(.12, .28, .08, .16); c.save(); c.translate(r.uniform(0, W), y); c.scale(1, .14); c.arc(0, 0, r.uniform(60, 260), 0, 7); c.restore(); c.fill()        # shade of the trees on it
    def bed(cx, cy, rx, ry, cols, n, sz):
        P = r.normal(0, .45, (n * 3, 2)); P = P[(P ** 2).sum(1) < 1][:n]; P = P[np.argsort(P[:, 1])]; c.set_source_rgba(.16, .34, .1, .95); c.save(); c.translate(cx, cy + sz); c.scale(rx, ry); c.arc(0, 0, 1.03, 0, 7); c.restore(); c.fill()
        for u, v in P:
            q = np.array(hx(cols[r.integers(len(cols))])) * r.uniform(.78, 1.12); x, y = cx + u * rx, cy + v * ry; k = sz * (.75 + .35 * (v + 1)); c.set_source_rgba(.22, .42, .12, .9); c.set_line_width(k * .3); c.move_to(x, y); c.line_to(x + k * .1, y + k * 1.7); c.stroke(); c.set_source_rgb(*np.clip(q, 0, 1)); c.save(); c.translate(x, y); c.scale(k * .62, k); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    bed(980, 452, 420, 11, ['#d2452a', '#e8642e'], 1300, 4); bed(300, 470, 330, 10, ['#d8432c', '#e2572f', '#b93426'], 900, 4); bed(1220, 505, 300, 17, ['#e5702b', '#f09a3a', '#d9531f'], 1300, 6); bed(640, 520, 260, 13, ['#4a55a8', '#6a6fc0', '#3a4a92'], 900, 5)
    bed(120, 545, 210, 15, ['#5a62b4', '#4550a0', '#d86aa0'], 700, 6); bed(790, 592, 330, 27, ['#f0c62e', '#f6da55', '#e8b41e'], 1500, 8); bed(1240, 610, 330, 30, ['#e65f3a', '#f08a52', '#d8432c'], 1700, 8)
    bed(420, 690, 420, 62, ['#f0a8bd', '#e98aa8', '#f7cfd8', '#d96a92'], 2600, 12); bed(960, 720, 330, 52, ['#f3b7c6', '#eb93ae', '#f8dbe0'], 1900, 12); bed(120, 800, 230, 52, ['#e87a9c', '#f2a7bd', '#d85a86'], 1100, 14)
    for i in range(2600): x, y = r.uniform(0, W), y0 + 40 + (H - y0 - 40) * r.random(); t = r.random(); c.set_source_rgba(*(np.array([.2, .42, .1]) * (1 - t) + np.array([.62, .74, .26]) * t), .22); c.set_line_width(1.2); c.move_to(x, y); c.line_to(x + r.normal(0, 3), y - r.uniform(3, 10)); c.stroke()
    for x, w, lean in ((70, 46, 10), (228, 34, -8), (505, 26, 6), (742, 62, -14), (905, 40, 12), (1130, 54, 16), (1330, 74, -20), (1420, 30, 6)):                                            # the great trunks
        yb = y0 + 14 + w * 1.6
        g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#2c2a1c'), (.35, '#4a4430'), (.8, '#6d6547'), (1, '#8a825c'))]; c.set_source(g)
        c.move_to(x - w * .75, yb); c.curve_to(x - w * .45, yb - 60, x - w * .42, 200, x - w * .36 + lean, -10); c.line_to(x + w * .36 + lean, -10); c.curve_to(x + w * .42, 200, x + w * .45, yb - 60, x + w * .8, yb); c.close_path(); c.fill()
        for i in range(3): a = r.uniform(-1, 1); c.set_source_rgba(.22, .2, .13, .95); c.set_line_width(w * .22); c.move_to(x + lean * .6, 120 + i * 40); c.curve_to(x + a * 60, 70, x + a * 130, 40, x + a * 190, -20); c.stroke()
    a = arr(s); hi = cv2.GaussianBlur(a, (0, 0), 1.1); a = cv2.addWeighted(hi, .8, cv2.GaussianBlur(a, (0, 0), 14), .2, 0); a = grain(a, 3, 1., 5); f = np.zeros((H, W), np.float32)
    for i in range(1, 4): f[:, W * i // 4 - 1:W * i // 4 + 1] = .16
    f[H // 2 - 1:H // 2 + 1] = .14; a = (a * (1 - f[..., None]) + 40 * f[..., None]).astype(np.uint8); save('garden', a, 84)      # (hung in eight sheets: their joints)
def scroll(name, w, h, col, draw, lw):
    s, c = surf(w, h); c.set_source_rgb(*hx(col)); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); draw(c, w, h); a = arr(s, True); save(name, a, 90)
def curl(c, x, y, r, a0, turns, s=1):
    n = int(26 * turns); P = [(x + math.cos(a0 + s * t * 2 * math.pi) * r * (1 - .80 * t / turns), y + math.sin(a0 + s * t * 2 * math.pi) * r * (1 - .80 * t / turns)) for t in np.linspace(0, turns, n)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
def doorscroll(c, w, h):                                                                 # the iron before a door's glass: a stem, pairs of curls, rings
    m = w / 2; c.move_to(m, 0); c.line_to(m, h); c.stroke(); c.rectangle(4, 4, w - 8, h - 8); c.stroke()
    for y in (h * .16, h * .5, h * .84):
        for s in (-1, 1): curl(c, m + s * w * .19, y - h * .045, w * .19, math.pi if s > 0 else 0, 1.35, s); curl(c, m + s * w * .19, y + h * .045, w * .19, math.pi if s > 0 else 0, 1.35, -s)
        c.arc(m, y, w * .07, 0, 7); c.stroke()
    for y in (h * .33, h * .67): c.move_to(m, y - h * .06); c.line_to(m + w * .26, y); c.line_to(m, y + h * .06); c.line_to(m - w * .26, y); c.close_path(); c.stroke()
def transom(c, w, h):
    c.rectangle(4, 4, w - 8, h - 8); c.stroke(); m = w / 2; c.arc(m, h * .5, h * .16, 0, 7); c.stroke()
    for s in (-1, 1): curl(c, m + s * w * .27, h * .5, h * .33, math.pi if s > 0 else 0, 1.5, s); c.move_to(m + s * h * .16, h * .5); c.line_to(m + s * w * .27 - s * h * .33, h * .5); c.stroke(); c.move_to(m + s * w * .27, h * .17); c.line_to(m + s * w * .27, 4); c.stroke(); c.move_to(m + s * w * .27, h * .83); c.line_to(m + s * w * .27, h - 4); c.stroke()
def balus(c, w, h):
    for x in (w * .06, w * .5, w * .94): c.move_to(x, 0); c.line_to(x, h); c.stroke()
    for m in (w * .28, w * .72):
        for y in (h * .24, h * .76):
            for s in (-1, 1): curl(c, m + s * w * .09, y, w * .085, math.pi if s > 0 else 0, 1.4, s)
        c.arc(m, h * .5, w * .08, 0, 7); c.stroke()
def grille(c, w, h):                                                                     # the white grille of the kitchen's window: squares, and in some a rounded one
    n, m = 6, 5; a, b = w / n, h / m
    for i in range(n + 1): c.move_to(i * a, 0); c.line_to(i * a, h); c.stroke()
    for j in range(m + 1): c.move_to(0, j * b); c.line_to(w, j * b); c.stroke()
    for i in range(n):
        for j in range(m):
            if (i + 2 * j) % 3 == 1: q = .2; x, y = i * a, j * b; c.move_to(x + a * q, y + b * q); c.curve_to(x + a * .5, y, x + a * .5, y, x + a * (1 - q), y + b * q); c.curve_to(x + a, y + b * .5, x + a, y + b * .5, x + a * (1 - q), y + b * (1 - q)); c.curve_to(x + a * .5, y + b, x + a * .5, y + b, x + a * q, y + b * (1 - q)); c.curve_to(x, y + b * .5, x, y + b * .5, x + a * q, y + b * q); c.stroke()
def fret(c, w, h):
    """the long-life sign in a ring, cut out of a board: rings, a cross of bars, hooked ends"""
    m = w / 2; c.set_line_cap(cairo.LINE_CAP_BUTT); c.rectangle(5, 5, w - 10, h - 10); c.stroke(); R = w * .36; c.arc(m, h / 2, R, 0, 7); c.stroke(); b = R / 3.4
    for y in (-2, -1, 0, 1, 2): L = math.sqrt(max(0, R * R - (y * b) ** 2)) * (.98 if y in (-2, 2) else .62 if y in (-1, 1) else .98); c.move_to(m - L, h / 2 + y * b); c.line_to(m + L, h / 2 + y * b); c.stroke()
    c.move_to(m, h / 2 - R); c.line_to(m, h / 2 + R); c.stroke()
    for s in (-1, 1): c.move_to(m + s * b * 2, h / 2 - b * 2); c.line_to(m + s * b * 2, h / 2 + b * 2); c.stroke(); c.move_to(m, h / 2 + s * R); c.line_to(m, h / 2 + s * h * .49); c.stroke(); c.move_to(m + s * R, h / 2); c.line_to(m + s * w * .48, h / 2); c.stroke()
    for sx in (-1, 1):
        for sy in (-1, 1): c.move_to(m + sx * w * .48, h / 2 + sy * h * .30); c.line_to(m + sx * w * .33, h / 2 + sy * h * .30); c.line_to(m + sx * w * .33, h / 2 + sy * h * .48); c.stroke()
def altarfret(c, w, h):
    c.set_line_cap(cairo.LINE_CAP_BUTT); n = 4
    for i in range(n):
        x, a = w * i / n, w / n; c.rectangle(x + 3, 3, a - 6, h - 6); c.stroke(); m = x + a / 2; c.arc(m, h * .5, a * .26, 0, 7); c.stroke(); curl(c, m, h * .5, a * .2, 0, 1.6)
        for sx in (-1, 1):
            for sy in (-1, 1): curl(c, m + sx * a * .3, h * .5 + sy * h * .32, a * .15, 0 if sx < 0 else math.pi, 1.3, sx * sy); c.move_to(m + sx * a * .5, h * .5 + sy * h * .12); c.line_to(m + sx * a * .24, h * .5 + sy * h * .12); c.stroke()
def lace():
    S = 768; s, c = surf(S, S, '#f3f4f0'); c.set_source_rgb(*hx('#e3b7bd')); c.arc(S / 2, S / 2, S * .30, 0, 7); c.fill(); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(2)
    for k in range(48):
        a = k * math.pi / 24; c.save(); c.translate(S / 2, S / 2); c.rotate(a); c.move_to(S * .08, 0); c.curve_to(S * .16, -S * .02, S * .24, -S * .02, S * .30, 0); c.curve_to(S * .24, S * .02, S * .16, S * .02, S * .08, 0); c.stroke(); c.arc(S * .27, 0, S * .012, 0, 7); c.fill(); c.restore()
    for R in (.08, .15, .22, .30): c.arc(S / 2, S / 2, S * R, 0, 7); c.stroke()
    c.set_source_rgba(.80, .84, .82, .9); c.set_line_width(1.6); r = np.random.default_rng(8)
    for i in range(60):
        x, y = r.uniform(0, S), r.uniform(0, S)
        if math.hypot(x - S / 2, y - S / 2) < S * .33: continue
        for k in range(6): a = k * math.pi / 3 + i; c.save(); c.translate(x, y); c.rotate(a); c.scale(1, .5); c.arc(S * .022, 0, S * .02, 0, 7); c.restore(); c.stroke()
    a = arr(s); save('lace', grain(a, 3, .8, 2), 84)
def seat():
    """the padded runner on the benches: dark red with a cream field of flowers"""
    s, c = surf(768, 384, '#6d1420'); c.set_source_rgb(*hx('#e6dcc6')); c.rectangle(60, 46, 648, 292); c.fill(); r = np.random.default_rng(4)
    for i in range(34):
        x, y = r.uniform(90, 680), r.uniform(74, 312); col = ['#b8394a', '#d9808c', '#7f8f5a', '#c9a24a'][i % 4]
        for k in range(5): a = k * 1.257 + i; c.set_source_rgb(*hx(col)); c.arc(x + math.cos(a) * 13, y + math.sin(a) * 13, 8.5, 0, 7); c.fill()
        c.set_source_rgb(*hx('#f3ead2')); c.arc(x, y, 6, 0, 7); c.fill()
    save('seatrun', grain(arr(s), 9, 1.2, 3))
def patch():
    s, c = surf(512, 512, '#8a6a3c'); r = np.random.default_rng(6)
    for i in range(4):
        for j in range(4):
            q = ['#d9c08a', '#5a2f1c', '#b98f4e', '#efe0b8'][(i + j * 3) % 4]; c.set_source_rgb(*hx(q)); c.rectangle(i * 128 + 3, j * 128 + 3, 122, 122); c.fill()
            for k in range(7): c.set_source_rgba(*hx(['#5a2f1c', '#e9d49c'][(i + j) % 2]), .55); c.arc(i * 128 + r.uniform(16, 112), j * 128 + r.uniform(16, 112), r.uniform(5, 13), 0, 7); c.fill()
    save('patch', grain(arr(s), 8, 1.4, 7))
def bedcloth():
    s, c = surf(768, 768, '#e9e2cc'); r = np.random.default_rng(9)
    for i in range(30):
        x, y = r.uniform(0, 768), r.uniform(0, 768); col = ['#e6a04a', '#d9743a', '#efc46a', '#c9b58a'][i % 4]
        for ox in (-768, 0, 768):
            for oy in (-768, 0, 768):
                for k in range(6): a = k * 1.047 + i; c.set_source_rgba(*hx(col), .9); c.arc(x + ox + math.cos(a) * 34, y + oy + math.sin(a) * 34, 25, 0, 7); c.fill()
                c.set_source_rgb(*hx('#8f7f4a')); c.arc(x + ox, y + oy, 14, 0, 7); c.fill()
    save('bedcloth', grain(arr(s), 6, 1.2, 9))
def sheet(name, W, H, f, q=86): s, c = surf(W, H, '#f4f2ea'); f(c, W, H); save(name, grain(arr(s), 2.5, .8, 4), q)
def calendar(c, W, H):
    g = cairo.LinearGradient(0, 0, 0, H * .55); g.add_color_stop_rgb(0, *hx('#7fb2d8')); g.add_color_stop_rgb(1, *hx('#dce9ea')); c.set_source(g); c.rectangle(12, 12, W - 24, H * .55); c.fill(); r = np.random.default_rng(2)
    for i in range(9): c.set_source_rgb(*hx(['#5f8f4a', '#3f7a3a', '#8aa85a'][i % 3])); c.arc(r.uniform(0, W), H * .55 + 20, r.uniform(40, 90), math.pi, 0); c.fill()
    for i in range(26): c.set_source_rgb(*hx(['#d9486a', '#f0b0c0', '#e8d25a'][i % 3])); c.arc(r.uniform(20, W - 20), H * (.40 + .13 * r.random()), r.uniform(5, 12), 0, 7); c.fill()
    c.set_source_rgb(*hx('#f4f2ea')); c.rectangle(0, H * .56, W, H); c.fill()
    for j in range(5):
        for i in range(7): c.set_source_rgb(*hx('#c23a34' if i == 6 else '#3a4a6a')); c.rectangle(W * (.08 + .125 * i), H * (.64 + .066 * j), W * .055, H * .028); c.fill()
def certs(c, W, H):
    c.set_source_rgb(*hx('#f3e6c0')); c.paint(); c.set_line_width(16); c.set_source_rgb(*hx('#c9a13a')); c.rectangle(26, 26, W - 52, H - 52); c.stroke(); c.set_source_rgb(*hx('#c2342c')); c.arc(W / 2, H * .24, H * .10, 0, 7); c.fill(); c.set_source_rgb(*hx('#e9c24a')); c.arc(W / 2, H * .24, H * .055, 0, 7); c.fill()
    c.set_source_rgb(*hx('#b03a30')); c.rectangle(W * .24, H * .42, W * .52, H * .06); c.fill(); c.set_source_rgb(*hx('#55504a')); [(c.rectangle(W * .2, H * (.55 + .07 * j), W * (.6 if j < 3 else .36), H * .018), c.fill()) for j in range(4)]
def collage(c, W, H):
    c.set_source_rgb(*hx('#e6dfce')); c.paint(); r = np.random.default_rng(5)
    for i in range(6):
        for j in range(3):
            x, y, a, b = 16 + i * (W - 26) / 6, 16 + j * (H - 26) / 3, (W - 26) / 6 - 8, (H - 26) / 3 - 8; g = cairo.LinearGradient(x, y, x, y + b); u, v = [('#7a8a94', '#4a4038'), ('#b9a07a', '#5a3a30'), ('#5f7a5a', '#2f3a34'), ('#c4b8a0', '#6a4a44')][r.integers(4)]; g.add_color_stop_rgb(0, *hx(u)); g.add_color_stop_rgb(1, *hx(v)); c.set_source(g); c.rectangle(x, y, a, b); c.fill()
            for k in range(int(r.integers(2, 5))): c.set_source_rgb(*hx(['#d8b89a', '#c9a586'][k % 2])); px = x + a * r.uniform(.2, .8); c.arc(px, y + b * .45, b * .10, 0, 7); c.fill(); c.set_source_rgb(*hx(['#e8e6e0', '#9a3a34', '#3a4a6a', '#6a7a4a'][r.integers(4)])); c.rectangle(px - b * .13, y + b * .56, b * .26, b * .4); c.fill()
def picture(c, W, H):                                                                    # the framed picture over the sofa: a river in evening light
    g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#3a4a4a'), (.4, '#c98a3a'), (.55, '#e8b85a'), (.6, '#4a4a34'), (1, '#1f2a22'))]; c.set_source(g); c.paint(); r = np.random.default_rng(1)
    for i in range(16): c.set_source_rgba(.08, .1, .07, .9); c.arc(r.uniform(0, W), H * .58, r.uniform(20, 70), math.pi, 0); c.fill()
    for i in range(60): c.set_source_rgba(.95, .75, .35, .35); c.rectangle(r.uniform(W * .2, W * .8), H * r.uniform(.62, .95), r.uniform(20, 90), 2.5); c.fill()
def desktop(c, W, H):
    """the machine of 1999: a card game open on a blue-green desk"""
    c.set_source_rgb(*hx('#0a7f80')); c.paint(); c.set_source_rgb(*hx('#c0c0c0')); c.rectangle(0, H - 30, W, 30); c.fill(); c.set_source_rgb(*hx('#e6e6e6')); c.rectangle(0, H - 30, W, 2); c.fill(); c.rectangle(4, H - 26, 62, 22); c.fill()
    for j in range(5): c.set_source_rgb(*hx(['#e9e2b0', '#d0d4d8', '#f0f0f0', '#9fb6d8', '#e0c070'][j])); c.rectangle(18, 16 + j * 62, 30, 26); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(12, 48 + j * 62, 42, 5); c.fill()
    x, y, w, h = 110, 34, 500, 380; c.set_source_rgb(*hx('#c0c0c0')); c.rectangle(x - 4, y - 24, w + 8, h + 46); c.fill(); c.set_source_rgb(*hx('#000082')); c.rectangle(x, y - 20, w, 18); c.fill(); c.set_source_rgb(*hx('#0b7a33')); c.rectangle(x, y + 18, w, h); c.fill()
    r = np.random.default_rng(3)
    def card(a, b, up):
        c.set_source_rgb(*((1, 1, 1) if up else hx('#24418f'))); c.rectangle(a, b, 52, 70); c.fill(); c.set_source_rgb(0, 0, 0); c.set_line_width(1); c.rectangle(a, b, 52, 70); c.stroke()
        if up: c.set_source_rgb(*hx('#c41f1f' if r.random() < .5 else '#101010')); c.rectangle(a + 5, b + 5, 7, 10); c.fill(); c.arc(a + 26, b + 38, 9, 0, 7); c.fill()
    card(x + 14, y + 30, False); card(x + 80, y + 30, True); [card(x + 214 + i * 66, y + 30, i < 2) for i in range(4)]
    for i in range(7): [card(x + 14 + i * 66, y + 120 + j * (7 if j < i else 7), j == i) for j in range(i + 1)]
def pearl():
    s, c = surf(512, 512, '#0c0b0c'); r = np.random.default_rng(7)
    for i in range(120): c.set_source_rgba(*hx(['#cfd8d2', '#a9b8b4', '#e6dcd0'][i % 3]), .75); c.save(); c.translate(r.uniform(0, 512), r.uniform(0, 512)); c.rotate(r.uniform(0, 3.1)); c.scale(1, .45); c.arc(0, 0, r.uniform(2, 6), 0, 7); c.restore(); c.fill()
    save('pearl', arr(s))
def plaster():
    """old limewash: stains that ran, patches where it came away"""
    S = 1024; a = np.full((S, S, 3), 236, np.float32); a += (cloud(S, 60, 1) * 5 + cloud(S, 9, 2) * 2.4 + cloud(S, 1.4, 3) * 1.6)[..., None]; w = np.clip(cloud(S, 30, 4) * .5 + cloud(S, 11, 14) * .5 - .55, 0, 1)[..., None]; a = a * (1 - w * .22) + np.array([176, 192, 198.]) * w * .22; k = np.random.default_rng(2)
    for i in range(11): x = k.integers(0, S); L = k.integers(90, 420); y = k.integers(0, S); cv2.line(a, (int(x), int(y)), (int(x + k.normal(0, 6)), int(y + L)), (214, 221, 224), int(k.integers(1, 4)), cv2.LINE_AA)
    save('limewash', cv2.GaussianBlur(a, (0, 0), .8).clip(0, 255).astype(np.uint8), 84)
def flaking():
    """the foot of a damp wall: its paint gone in patches, grey under it (a strip 2.4 m wide, 1.2 m high)"""
    W, H = 1024, 512; n = cloud(1024, 16, 21)[:H] + cloud(1024, 5, 22)[:H] * .45; y = np.linspace(0, 1, H)[:, None]; m = n + (y - .42) * 5.2 > 1.1; m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2); rgb = np.full((H, W, 3), (150, 158, 163), np.float32) + (cloud(1024, 5, 23)[:H] * 9)[..., None]; save('flaking', np.dstack([rgb.clip(0, 255).astype(np.uint8), (np.clip(m * 1.3 - .1, 0, 1) * 255).astype(np.uint8)]), 86)
if __name__ == '__main__':
    tiles('cementgrey', 5, 1024, ['#7c807b', '#787c77', '#81857f', '#767a75'], '#5c605b', 1, 5, 2, 2); tiles('creamtile40', 3, 1024, ['#dcdad0', '#d9d7cd', '#dedcd3'], '#b5b0a4', 5, 1.6, 2, 1.2); tiles('whitewall', 6, 1024, ['#eceeec', '#eaecea'], '#c9ccca', 6, .8, 2, .6)
    figured('fig_green', '#8f9c8c', '#44554c', '#d3d6c8', '#a9b09c', 3); figured('fig_brown', '#b49a62', '#5a4428', '#dfd2a6', '#8f7440', 4); garden(); lace(); seat(); patch(); bedcloth(); pearl(); plaster(); flaking()
    scroll('doorscroll', 256, 560, '#e9e9e2', doorscroll, 6); scroll('transom', 384, 256, '#e9e9e2', transom, 6); scroll('balus', 512, 512, '#ece6cf', balus, 9); scroll('balusdark', 512, 512, '#6f7a74', balus, 9); scroll('grille', 768, 640, '#eceae4', grille, 9); scroll('fret', 256, 256, '#ffffff', fret, 13); scroll('altarfret', 768, 256, '#ffffff', altarfret, 10)
    sheet('calendar_a', 360, 540, calendar); sheet('cert', 512, 360, certs); sheet('collage', 960, 480, collage); sheet('river', 640, 400, picture); sheet('win98', 640, 480, desktop, 92); print(sorted(f for f in os.listdir(OUT) if os.path.getmtime(f'{OUT}/{f}') > __import__('time').time() - 60))
