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
def scroll(name, w, h, col, draw, lw):
    s, c = surf(w, h); c.set_source_rgb(*hx(col)); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); draw(c, w, h); a = arr(s, True); save(name, a, 90)
def curl(c, x, y, r, a0, turns, s=1):
    n = int(26 * turns); P = [(x + math.cos(a0 + s * t * 2 * math.pi) * r * (1 - .80 * t / turns), y + math.sin(a0 + s * t * 2 * math.pi) * r * (1 - .80 * t / turns)) for t in np.linspace(0, turns, n)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
def altarfret(c, w, h):
    c.set_line_cap(cairo.LINE_CAP_BUTT); n = 4
    for i in range(n):
        x, a = w * i / n, w / n; c.rectangle(x + 3, 3, a - 6, h - 6); c.stroke(); m = x + a / 2; c.arc(m, h * .5, a * .26, 0, 7); c.stroke(); curl(c, m, h * .5, a * .2, 0, 1.6)
        for sx in (-1, 1):
            for sy in (-1, 1): curl(c, m + sx * a * .3, h * .5 + sy * h * .32, a * .15, 0 if sx < 0 else math.pi, 1.3, sx * sy); c.move_to(m + sx * a * .5, h * .5 + sy * h * .12); c.line_to(m + sx * a * .24, h * .5 + sy * h * .12); c.stroke()
def sheet(name, W, H, f, q=86): s, c = surf(W, H, '#f4f2ea'); f(c, W, H); save(name, grain(arr(s), 2.5, .8, 4), q)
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
    figured('fig_brown', '#b49a62', '#5a4428', '#dfd2a6', '#8f7440', 4); pearl(); plaster(); flaking(); scroll('altarfret', 768, 256, '#ffffff', altarfret, 10); sheet('win98', 640, 480, desktop, 92)
