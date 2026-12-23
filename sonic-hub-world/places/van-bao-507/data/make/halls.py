"""The halls of the third and the second floor as the film went through them (3110: 165-176 s, 188-216 s): what stands on their walls was measured in models made of those stretches alone (sfm/hallmap.py), hung on the lattice of the cement tiles (make/hall3.py); heights from each hall's floor. Along the gallery between the last two uprights places are brought from the film's 3.50 m to the 3.30 the stair is drawn with"""
import cairocffi as cairo, cv2
from quarter import *; import tex
_w = lambda m, t=2.02, n='lime_n', nk=.55, **k: dict(map=m, nmap=n, color='#ffffff', tile=t if isinstance(t, list) else [t, t], rough=.9, nk=nk, **k)
M.update(hall3cem=_w('hall3cem', 2.02, 'oldcement_n', .35), hall2cem=_w('hall2cem', 2.02, 'oldcement_n', .35)); M.update(brick=dict(map='brick', nmap='lime_n', color='#ffffff', tile=[.86, .54], rough=.9, nk=.4))
NZ = -15.4                                                                         # the halls' north wall on the fourth, the third and the second: behind the strip of tiles that belongs to the north wing's gallery
squeeze = lambda z: -13.02 + (z + 13.02) * .943
def bricks():
    """thin bricks laid by hand, as the third floor's counter is faced with them"""
    W, H = 860, 540; g = np.random.default_rng(6); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(.76, .70, .64); c.paint(); h, w = 67.5, 215
    for j in range(8):
        for i in range(-1, 5):
            x = i * w + (j % 2) * w / 2; q = g.normal(0, .035); r = (.735 + q, .55 + q * .8 + g.normal(0, .01), .465 + q * .7)
            for dx in (0, W): c.set_source_rgb(*r); c.rectangle(x + 5 + g.normal(0, .8) - dx, j * h + 5 + g.normal(0, .8), w - 10, h - 10); c.fill()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[..., :3][..., ::-1].astype(np.float32); f = cv2.resize(tex.fbm(1024, 1024, 9, 9, 61, 5), (W, H)); a = cv2.GaussianBlur(a, (0, 0), 1.4) * (.86 + .28 * f[..., None]); tex.save('brick', a, 84)
def tiles(k, x0, z0, x1, z1, y, mat, o=(.168, -4.004), lm=None):
    """a floor of the patterned cement tiles, one of its stars at o"""
    skin(k, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(x - o[0], z - o[1]) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], ((x0 + x1) / 2, y + 9, (z0 + z1) / 2), mat, lm)
def lattice(k, w, h, c, back=None, n=22, rows=(.12, .62, 1.12, 1.62), step=.25, d=.012, depth=.08):
    """a gate of upright bars drawn out along their crossing links, in the plane z 0 from x 0"""
    if back: k.quad((0, 0, -depth), (w, 0, -depth), (w, h, -depth), (0, h, -depth), back, lm=12)
    s = w / (n - 1); [k.box(i * s - .007, 0, -.006, i * s + .007, h, .006, 'pl' + c, lm=0) for i in range(n)]
    for y0 in rows:
        for i in range(n - 1):
            for a, b in ((0, 1), (1, 0)): p, q = np.array([i * s, y0 + a * step]), np.array([(i + 1) * s, y0 + b * step]); e = (q - p) / np.linalg.norm(q - p); m = np.array([-e[1], e[0]]) * d / 2; k.quad((*(p - m), .009), (*(q - m), .009), (*(q + m), .009), (*(p + m), .009), 'pl' + c, lm=0, two=True)
    k.box(-.03, h, -.03, w + .03, h + .05, .03, 'pl' + c, lm=0)
def paned(k, w, h, c='#e4e0d2', glass='gl#1d2224', leaves=2, rows=4):
    """an old window of small panes, the uppermost row under little arches, in the plane z 0 from x 0"""
    m = 'pl' + c; k.quad((0, 0, -.05), (w, 0, -.05), (w, h, -.05), (0, h, -.05), glass, lm=10)
    for q in ((-.07, -.05, 0, h + .07), (w, -.05, w + .07, h + .07), (0, -.05, w, .0), (0, h, w, h + .07)): k.box(q[0], q[1], -.03, q[2], q[3], .035, m, r=.004, lm=0)
    k.box(-.10, h + .07, -.02, w + .10, h + .10, .07, m, r=.004, lm=0); k.box(-.09, -.085, -.02, w + .09, -.05, .07, m, r=.004, lm=0); lw = w / leaves
    for i in range(leaves):
        a, b = i * lw + .004, (i + 1) * lw - .004; t = .055
        for q in ((a, 0, a + t, h), (b - t, 0, b, h), (a + t, 0, b - t, .085), (a + t, h - .06, b - t, h)): k.box(q[0], q[1], -.02, q[2], q[3], .022, m, r=.003, lm=0)
        x = (a + b) / 2; k.box(x - .012, .085, -.03, x + .012, h - .06, .012, m, lm=0); ys = np.linspace(.085, h - .06, rows + 1); [k.box(a + t, v - .011, -.03, b - t, v + .011, .012, m, lm=0) for v in ys[1:-1]]
        for x0, x1 in ((a + t, x - .012), (x + .012, b - t)):       # the arch of the top row: its two corners filled
            r = (x1 - x0) / 2; A = [np.pi * j / 10 for j in range(6)]; y1 = h - .06; yc = y1 - r * .45
            for sg, xe in ((-1, x0), (1, x1)): k.polygon if 0 else None; P = [(xe, y1, .010)] + [((x0 + x1) / 2 + sg * r * np.cos(t_), yc + r * .45 * np.sin(t_), .010) for t_ in A]; skin(k, P, None, ((x0 + x1) / 2, y1, 9), m, lm=0)
def shutter(k, w, h, c, th=.035):
    """one leaf of louvred shutters, in two fields, its back on z 0"""
    m = 'pl' + c; k.quad((.05, .06, th * .5), (w - .05, .06, th * .5), (w - .05, h - .06, th * .5), (.05, h - .06, th * .5), 'louv' + c, lm=40)
    for q in ((0, 0, .06, h), (w - .06, 0, w, h), (.06, 0, w - .06, .075), (.06, h - .07, w - .06, h), (.06, h * .5 - .035, w - .06, h * .5 + .035)): k.box(q[0], q[1], 0, q[2], q[3], th, m, r=.003, lm=0)
def ochredoor(k, w, h, c='#d9b06a'):
    """the second floor's door by the stair: a sheet of iron below with a slot in it, above it a grille with a cloth behind"""
    m = 'pl' + c; k.box(-.05, 0, -.03, 0, h + .05, .03, m, lm=0); k.box(w, 0, -.03, w + .05, h + .05, .03, m, lm=0); k.box(0, h, -.03, w, h + .05, .03, m, lm=0); k.box(0, .03, -.012, w, .93, .012, m, lm=26); k.box(.0, .93, -.012, w, .97, .012, m, lm=0); k.box(0, 1.10, -.012, w, 1.17, .012, m, lm=0); k.box(0, .97, -.012, .16, 1.10, .012, m, lm=0); k.quad((.16, .97, -.03), (w, .97, -.03), (w, 1.10, -.03), (.16, 1.10, -.03), 'gl#17120e', lm=0)
    for i in range(3): x = .27 + i * (w - .33) / 3; k.tube([(x + .07 * np.cos(a), 1.035 + .035 * np.sin(a), 0) for a in np.linspace(0, 2 * np.pi, 13)], .006, m, n=4, caps=False)
    k.quad((0, 1.17, -.03), (w, 1.17, -.03), (w, h, -.03), (0, h, -.03), 'cl#7d5f40', lm=16)
    for x in np.linspace(.04, w - .04, 9): k.box(x - .006, 1.17, -.006, x + .006, h, .008, m, lm=0)
    for y in (1.40, 1.72, 1.98): k.box(0, y, -.004, w, y + .014, .010, m, lm=0)
def sheetgate(k, w, h, c='#c3c8c6'):
    """207's: two leaves of ribbed sheet iron, crossed below, a barred light over them"""
    m = 'pl' + c; t = h - .22; k.box(-.05, 0, -.03, 0, h, .03, m, lm=0); k.box(w, 0, -.03, w + .05, h, .03, m, lm=0); [k.box(0, v, -.02, w, v + .03, .02, m, lm=0) for v in (t, h - .11, h - .03)]; k.box(w / 2 - .02, t, -.02, w / 2 + .02, h, .02, m, lm=0)
    for a, b in ((.01, w / 2 - .008), (w / 2 + .008, w - .01)):
        k.box(a, .03, -.012, b, t - .01, .0, m, lm=26); [k.box(*q, m, lm=0) for q in ((a, .03, 0, a + .04, t - .01, .022), (b - .04, .03, 0, b, t - .01, .022), (a + .04, .03, 0, b - .04, .07, .022), (a + .04, t - .05, 0, b - .04, t - .01, .022), (a + .04, .80, 0, b - .04, .84, .022))]; [(k.box(a + .04, v, .0, b - .04, v + .030, .020, m, lm=0), k.quad((a + .04, v - .022, .0015), (b - .04, v - .022, .0015), (b - .04, v, .0015), (a + .04, v, .0015), 'pl#767c7a', lm=0)) for v in np.arange(.96, t - .1, .125)]
        for p, q in (((a + .05, .78), (b - .05, .08)), ((a + .05, .42), (b - .05, .42))): p, q = np.array(p), np.array(q); e = (q - p) / np.linalg.norm(q - p); n = np.array([-e[1], e[0]]) * .014; k.quad((*(p - n), .016), (*(q - n), .016), (*(q + n), .016), (*(p + n), .016), m, lm=0, two=True); k.quad((*(p - n * 1.9), .003), (*(q - n * 1.9), .003), (*(q - n * .6), .003), (*(p - n * .6), .003), 'pl#767c7a', lm=0, two=True)
def basket(k, c, bag=None):
    """a wire basket before the handlebar of a bicycle that stands along x"""
    m = 'mt' + c; x0, x1, z, y0, y1 = .43, .69, .155, .71, .93; q = lambda a, b, c_, d, e, f: k.box(a, b, c_, d, e, f, m, lm=0); w = .0025
    for v in (y0, y0 + .07, y0 + .14, y1):
        r = .0045 if v == y1 else w; [q(x0, v - r, s * z - r, x1, v + r, s * z + r) for s in (-1, 1)]; [q(x - r, v - r, -z, x + r, v + r, z) for x in (x0, x1)]
    [q(x - w, y0, s * z - w, x + w, y1, s * z + w) for x in np.linspace(x0, x1, 6) for s in (-1, 1)]; [q(x - w, y0, v - w, x + w, y1, v + w) for x in (x0, x1) for v in np.linspace(-z, z, 7)[1:-1]]; [q(x0, y0 - w, v - w, x1, y0 + w, v + w) for v in np.linspace(-z, z, 6)[1:-1]]
    if bag: sack(k, (x0 + x1) / 2, y0 + .01, 0, .118, .115, .140, bag, 5)
def leaflet(k, x, y, z0, z1, h, seed=1):
    """a leaflet pasted on a wall that looks west: grey bars for its print, nothing to read"""
    g = np.random.default_rng(seed); s = np.sign(z1 - z0); k.quad((x - .0025, y, z0), (x - .0025, y, z1), (x - .0025, y + h, z1), (x - .0025, y + h, z0), 'pa#e4e6e8', lm=0); w = abs(z1 - z0)
    for v, d, n, c in ((.88, .05, 9, '#8f9296'), (.66, .15, 6, '#6f7276'), (.50, .035, 14, '#9a9da1'), (.42, .035, 14, '#9a9da1'), (.34, .035, 14, '#9a9da1'), (.10, .17, 7, '#63666a')):
        a = .08
        while a < .90: b = min(.93, a + g.uniform(.6, 1.3) * .85 / n); k.quad((x - .0045, y + v * h, z0 + s * a * w), (x - .0045, y + v * h, z0 + s * b * w), (x - .0045, y + (v + d) * h, z0 + s * b * w), (x - .0045, y + (v + d) * h, z0 + s * a * w), 'pa' + c, lm=0); a = b + .022
def ladder(k, L=2.55, w=.36, c='#4b3a32'):
    """leaning: two rails and its rungs, up y from z 0"""
    for x in (0, w): k.box(x - .02, 0, -.032, x + .02, L, .032, 'pine' + c, r=.004, lm=14)
    [k.cyl((.02, v, 0), (w - .02, v, 0), .013, 'mt' + c, n=6) for v in np.arange(.28, L - .1, .30)]
def sack(k, x, y, z, a, b, c, col, seed=1):
    """a full sack, tied at the top, by no means round"""
    g = np.random.default_rng(seed); n, m = 16, 9; R = []
    for i in range(m):
        t = i / (m - 1); v = -np.cos(t * np.pi); r = np.sin(t * np.pi) ** .72; R.append([(x + a * r * np.cos(q) * (1 + .06 * np.sin(3 * q + seed) + g.normal(0, .02)), y + b * (1 + v), z + c * r * np.sin(q) * (1 + .06 * np.cos(2 * q + seed) + g.normal(0, .02))) for q in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    P = np.array(R); P[..., 1] += b * .10 * np.sin(5 * np.arctan2(P[..., 2] - z, P[..., 0] - x) + seed) * (np.linspace(0, 1, m)[:, None] ** 2); P[..., 0] += a * .16 * np.sin(np.linspace(0, 2.6, m))[:, None] * (1 if seed % 2 else -1); P = np.concatenate([P, P[:, :1]], 1); N = nrm((P - [x, y + b, z]) / np.array([a, b, c]) ** 2); q = np.cross(P[m // 2, 1] - P[m // 2, 0], P[m // 2 + 1, 0] - P[m // 2, 0]) @ N[m // 2, 0]; k.ring(P, N, col, closed=False, lm=0, flip=q > 0)
nrm = lambda a: np.asarray(a, float) / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
def hall3(k, y, top, B):
    """the third floor: a black sheet-iron door in the bay behind the pier, a dark louvred window, a cream lattice gate set back in the wall; a counter faced with brick where the others have a parapet; mustard paint on the west wall"""
    w_, XI, XO, XW, FX, FO, P4 = B.wall, B.XI, B.XO, B.XW, B.FX, B.FO, B.P4; NB = NZ - .15; XB = -4.95; ZB = -13.65; white, pink = 'limefresh#f8faff', 'limefresh#f0ddd2'; T = 'gt3'; o = (-.655, -14.383)
    tiles(k, XB, NZ, XO, -13.72, y + .001, T, o); tiles(k, XO, NZ, 9, B.C4 - .02, y + .001, T, o); B.up(k, -1.63, NB, 9, NZ, y + .001, 'oldcement'); B.up(k, XB, ZB - .07, FO, ZB, y + .001, 'oldcement')
    # the north wall, thicker before the first flat; black door and window in it, the gate where it steps back
    w_(k, 'z', NZ, XB, -1.63, y, top, 1, white, [(-4.81, y, -4.0, y + 2.08), (-3.64, y + .60, -2.56, y + 2.12)]); w_(k, 'x', -1.63, NB, NZ, y, top, 1, pink); w_(k, 'z', NB, -1.63, 9, y, top, 1, pink, [(-1.34, y, -.02, y + 2.32), (1.9, y + .85, 3.0, y + 2.2), (4.6, y + .85, 5.6, y + 2.2)])
    blk = 'pl#151b1c'; k.box(-4.81, y, NZ - .05, -4.0, y + 2.08, NZ - .02, blk, lm=26); [k.box(*q, blk, lm=0) for q in ((-4.81, y, NZ - .03, -4.76, y + 2.08, NZ + .012), (-4.05, y, NZ - .03, -4.0, y + 2.08, NZ + .012), (-4.76, y + 2.02, NZ - .03, -4.05, y + 2.08, NZ + .012), (-4.76, y + 1.02, NZ - .03, -4.05, y + 1.05, NZ - .008), (-4.42, y, NZ - .03, -4.40, y + 1.02, NZ - .012))]; k.box(-4.27, y + 1.06, NZ - .025, -4.12, y + 1.20, NZ - .015, 'gl#050607', lm=0)
    with k.at(-3.64, y + .60, NZ - .01): B.louvre(k, 1.08, 1.52, 'pl#38201e', 2, 'pl#1d1514')
    k.quad((-1.34, y, NB - .12), (-.02, y, NB - .12), (-.02, y + 2.32, NB - .12), (-1.34, y + 2.32, NB - .12), 'mahd#6a2c26', lm=12)
    with k.at(-1.33, y, NB - .015): lattice(k, 1.30, 2.24, '#cfc4ab', None, 17, (.10, .62, 1.30, 1.86), .28)
    for x, c, w in ((1.9, '#4a2a28', 1.1), (4.6, '#1f2a24', 1.0)):
        with k.at(x, y + .85, NB): B.louvre(k, w, 1.35, 'pl' + c, 2, 'pl' + c)
    # west: the opening over its parapet, the pier in two paints, behind it the bay with the black door
    dado, up_ = 'limefresh#e2d58a', 'limewhite#8f857c'; a, b = -12.95, ZB; w_(k, 'x', FX, b, a, y, y + .95, 1, dado); w_(k, 'x', FX, b, a, y + .95, top, 1, up_); w_(k, 'z', ZB, XB, FX, y, top, -1, 'limewhite#cdc6cc', (), 14); w_(k, 'x', XB, NZ, ZB, y, top, 1, 'limewhite#cfc9d0', (), 14); w_(k, 'x', XB - .02, NZ, ZB, y - .18, y, -1, 'greywash', (), 8)
    B.dn(k, XB, NZ, FO, ZB, top, 'limewhite', 14); [k.cyl((FX + .05, y + .95, z), (FX + .05, top, z), .042, 'pl#e4e4e0', n=12, lm=16) for z in (-13.50, -13.60)]; k.box(FX, y + .935, -13.65, FX + .10, y + .955, -13.44, 'pl#d9d6cc', lm=0)
    with k.at(-3.66, y, -13.12, ry=4, s=.80): B.burner(k, ('#2f2724', '#3a302c', '#40342f'))
    with k.at(-3.63, y, -13.62): k.lathe([(.12, 0), (.15, .02), (.20, .17), (.225, .20), (.20, .205), (.16, .12), (1e-3, .09)], 'mt#54332b', 18)
    # the upright at the hall's corner: brick up to the counter; the counter with what is kept on it and under it
    k.box(XO + .015, y, P4[0] - .01, XI + .035, y + .985, P4[0] + .032, 'brick', skip='yz', lm=30); k.box(XI, y + .69, -13.50, XW, y + .985, -12.985, 'brick', skip='xXY', lm=30); B.up(k, XI, -13.50, XW, -12.985, y + .987, 'oldcement'); k.box(1.42, y, -13.45, XW, y + .69, -12.985, 'brick', skip='yYXz', lm=24); w_(k, 'z', -13.45, XI, 1.42, y, y + .69, 1, 'brick'); w_(k, 'z', -13.52, XI, XW, y, y + .985, -1, 'limewhite', (), 14); k.box(.18, y + .30, -13.45, .52, y + .62, -13.44, 'greywash#7f8a8a', lm=0)
    h0, h1 = y + 1.0, top - .26
    for i in range(-10, 10):
        for sg in (1, -1):
            x0 = .80 + i * .19; p = [(x0 + sg * (v - h0) * .62, v) for v in (h0, h1)]; (xa, ya), (xb, yb) = p; t = lambda x: (x - xa) / (xb - xa); s0, s1 = sorted((t(XI + .01), t(XW - .02))); s0, s1 = max(s0, 0), min(s1, 1)
            if s1 - s0 > .02: q = lambda s: np.array([xa + (xb - xa) * s, ya + (yb - ya) * s]); u, v = q(s0), q(s1); e = nrm(v - u); n = np.array([-e[1], e[0]]) * .011; z = -13.47 + sg * .006; k.quad((*(u - n), z), (*(v - n), z), (*(v + n), z), (*(u + n), z), 'mt#191a1b', lm=0, two=True)
    [k.box(*q, 'mt#191a1b', lm=0) for q in ((XI, h0 - .015, -13.49, XW, h0 + .015, -13.45), (XI, h1 - .03, -13.49, XW, h1, -13.45))]
    sack(k, .27, y + .985, -13.27, .27, .20, .17, 'cl#c9cbc6', 3); sack(k, .93, y + .985, -13.26, .17, .11, .14, 'cl#a9aca6', 5); sack(k, 1.20, y + .985, -13.30, .13, .10, .12, 'cl#8d8f88', 7); sack(k, 1.42, y + .985, -13.24, .15, .11, .13, 'cl#b59a4a', 9)
    g = np.random.default_rng(12)
    for i in range(7): k.box(.0 + .01 * g.random(), y + i * .045, -13.25, .17 + .015 * g.random(), y + i * .045 + .04, -13.02 - .02 * g.random(), ('terracotta#8a4a3a', 'limewhite#cfc0a6')[i > 3], lm=0)
    with k.at(.36, y, -13.10, rx=-9): k.box(0, 0, 0, .33, .36, .03, 'mt#6d3229', r=.004, lm=16); k.box(0, .16, .03, .33, .175, .034, 'mt#54231d', lm=0)
    for i in range(5): k.box(.36 + .02 * g.random(), y + .37 + i * .03, -13.28, .62 + .02 * g.random(), y + .395 + i * .03, -13.10, 'limewhite#c9c4b6', lm=0)
    sack(k, .26, y, -13.10, .075, .15, .07, 'cl#a59b8c', 11); sack(k, .84, y, -13.12, .10, .24, .09, 'cl#7f776c', 13); sack(k, 1.16, y, -13.16, .17, .20, .13, 'cl#a8957a', 15); sack(k, 1.17, y + .32, -13.14, .10, .09, .08, 'mt#8f877b', 17)
    for (x0, y0, z0, x1, y1, z1), w, c in (((1.32, .52, -13.05, 1.60, .05, squeeze(-11.55)), .05, 'pine#8a6a45'), ((1.36, .40, -13.0, 1.56, .04, squeeze(-11.75)), .045, 'mah#5a2f28'), ((1.47, .66, -13.1, 1.63, .06, squeeze(-11.35)), .04, 'pine#77593c'), ((1.40, .28, -13.0, 1.50, .03, squeeze(-11.95)), .04, 'mah#4f2a24')):
        p, q = np.array([x0, y + y0, z0]), np.array([x1, y + y1, z1]); e = nrm(q - p); s_ = nrm(np.cross(e, [0, 1., 0])); u = np.cross(s_, e)
        for m, r in ((s_, u), (-s_, u), (u, s_), (-u, s_)): skin(k, [p + m * w / 2 - r * w / 2, q + m * w / 2 - r * w / 2, q + m * w / 2 + r * w / 2, p + m * w / 2 + r * w / 2], None, (p + q) / 2 + m * 9, c, lm=0)
    k.solid((XI, y, -13.5), (XW, y + 1., -12.98)); k.solid((-3.9, y, -14.), (-3.42, y + .6, -12.95)); k.solid((XB, y, NB), (FX, y + 2, ZB)) if 0 else None
def hall2(k, y, top, B):
    """the second floor: a blue wall with a white window of small panes, a greenish one with its shutters thrown open, the wide lattice gate in the west, mint along the gallery"""
    w_, XI, XO, XW, FX, FO, P4 = B.wall, B.XI, B.XO, B.XW, B.FX, B.FO, B.P4; blue, cream = 'limefresh#ceedff', 'limefresh#f2f9e2'; T = 'gt3'; o = (-.697, -14.259)
    tiles(k, FX, NZ, XO, -13.66, y + .001, T, o); tiles(k, XO, NZ, 9, -13.36, y + .001, T, o)
    w_(k, 'z', NZ, FX, -1.95, y, top, 1, blue, [(-3.28, y + .86, -2.28, y + 2.29)]); k.box(-1.95, y, NZ, -1.64, top, NZ + .03, blue, skip='yYz', lm=20); w_(k, 'z', NZ, -1.64, 9, y, top, 1, cream, [(-1.31, y + .87, -.77, y + 2.285), (1.9, y + .85, 3.0, y + 2.2), (4.6, y + .85, 5.6, y + 2.2)])
    k.box(FX, y, NZ, -1.95, y + .105, NZ + .02, 'limewhite#8f98a3', skip='yz', lm=16); k.box(-1.95, y, NZ + .02, -1.64, y + .105, NZ + .05, 'limewhite#8f98a3', skip='yz', lm=16); k.cyl((-1.605, y, NZ + .03), (-1.605, top, NZ + .03), .022, 'pl#3b4147', n=10, lm=14)
    with k.at(-3.28, y + .86, NZ): paned(k, 1.0, 1.43)
    k.box(-3.67, y + 1.965, NZ, -3.515, y + 2.07, NZ + .008, 'pl#26304a', lm=0); [k.box(*q, 'pl#8f97a6', lm=0) for q in ((-3.662, y + 1.972, NZ + .008, -3.523, y + 1.976, NZ + .0095), (-3.662, y + 2.059, NZ + .008, -3.523, y + 2.063, NZ + .0095))]
    c = '#cfc9a8'
    with k.at(-1.31, y + .87, NZ):
        w, h = .54, 1.415; k.quad((0, 0, -.10), (w, 0, -.10), (w, h, -.10), (0, h, -.10), 'gl#4a6894', lm=12); k.quad((.24, .50, -.095), (.50, .50, -.095), (.50, .92, -.095), (.24, .92, -.095), 'gl#b9cbe6', lm=0); [k.box(*q, 'pl' + c, r=.004, lm=0) for q in ((-.05, -.05, -.10, 0, h + .05, .03), (w, -.05, -.10, w + .05, h + .05, .03), (0, -.05, -.10, w, 0, .03), (0, h, -.10, w, h + .05, .03))]; [k.box(x - .005, 0, -.06, x + .005, h, -.05, 'pl#8f8a72', lm=0) for x in np.linspace(.09, w - .09, 4)]; [k.box(0, v, -.06, w, v + .009, -.05, 'pl#8f8a72', lm=0) for v in np.arange(.14, h, .20)]
    for x in (-1.85, -.755):
        with k.at(x, y + .845, NZ + .052): shutter(k, .525 if x < -1 else .565, 1.45, c)
    k.box(-1.50, y + 2.395, NZ, .02, y + 2.505, NZ + .30, 'limewhite#d9d9cc', r=.008, skip='z', lm=20)
    for x, c_, w in ((1.9, '#d6d0a4', 1.1), (4.6, '#1f2a24', 1.0)):
        with k.at(x, y + .85, NZ): B.louvre(k, w, 1.35, 'pl' + c_, 2, 'pl' + c_)
    # west: the opening, a grey-blue pier, the lattice gate up to the north wall, sheet iron over it; the cage of white bars beyond the opening
    a, b = -12.86, -13.42; pier = 'limewhite#9fadbb'; w_(k, 'x', FX, b, a, y, top, 1, pier); w_(k, 'x', FX, NZ, b, y + 2.44, top, 1, 'limewhite#8b9bae'); w_(k, 'x', FX - .16, NZ, b, y, y + 2.44, 1, 'gl#2b2622', (), 12)
    with k.at(FX + .03, y, b - .01, ry=90): lattice(k, NZ * -1 + b - .03, 2.38, '#8f8474', None, 27, (.10, .55, 1.0, 1.45, 1.9), .30)
    x = FO - .42; B.grid_(k, x, -13.3, -11.7, y + .72, y + 2.5, .12, .13, 'pl#e6e8e4', .014); B.grid_(k, -13.3, x, FO, y + .72, y + 2.5, .14, .13, 'pl#e6e8e4', .014, 'x'); B.grid_(k, -11.7, x, FO, y + .72, y + 2.5, .14, .13, 'pl#e6e8e4', .014, 'x'); k.box(x, y + .62, -13.3, FO, y + .70, -11.68, 'greywash', lm=8); plants.bush(k, x + .02, -13.2, FO - .02, -11.8, y + .70, .55, 70, 'broad', .30, 733); [k.box(x + .1, y + .70, z, x + .32, y + .84, z + .3, 'mt#8a5a44', lm=0) for z in (-13.1, -12.6, -12.1)]
    k.quad((FO - .05, y + .955, -11.55), (FO - .05, y + .955, -10.95), (FX + .03, y + .965, -10.95), (FX + .03, y + .965, -11.55), 'cl#a3262e', lm=0, two=True); k.quad((FO - .06, y + .95, -11.55), (FO - .06, y + .95, -10.95), (FO - .09, y + .55, -10.97), (FO - .09, y + .57, -11.52), 'cl#a3262e', lm=0, two=True)
    # the board on the upright, the low wall beside it with a table top and a pane leaning there; the washing beyond
    k.box(XO - .018, y + 1.50, -13.40, XO - .002, y + 2.25, -13.05, 'mah#4a3630', lm=0); k.quad((XO - .0195, y + 1.73, -13.36), (XO - .0195, y + 1.73, -13.17), (XO - .0195, y + 2.03, -13.17), (XO - .0195, y + 2.03, -13.36), 'pa#c9cbc8', lm=0)
    k.box(XI, y, -13.40, XW, y + .91, -13.25, 'limewhite#e0dac0', skip='xXy', r=.006, lm=30)
    a_ = np.linspace(-.62, np.pi + .62, 34); Q = [(.36 + .27 * np.cos(q), y + .163 + .27 * np.sin(q)) for q in a_]; zt = lambda v: -13.235 + .17 * (1 - (v - y) / .45); skin(k, [(u, v, zt(v)) for u, v in Q], None, (.36, y + .2, 9), 'pl#c9c4ac', lm=30); [skin(k, [(u0, v0, zt(v0)), (u1, v1, zt(v1)), (u1, v1, zt(v1) - .02), (u0, v0, zt(v0) - .02)], None, (.36 + (u0 - .36) * 9, y + .163 + (v0 - y - .163) * 9, -13.), 'pine#8a6a45', lm=0) for (u0, v0), (u1, v1) in zip(Q[:-1], Q[1:])]      # (a table's top, leaning, its foot behind the stick)
    k.box(.03, y + .0, -13.249, .84, y + .435, -13.243, 'gl#7d957c', lm=0); k.cyl((-.03, y + .014, -12.90), (.70, y + .014, -12.86), .012, 'pl#a8a860', n=8)
    cl = lambda x0, x1, y0, y1, z, c_: k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'cl' + c_, lm=0, two=True); wire(k, (XI, y + 2.02, -13.95), (XW + .3, y + 2.05, -13.95), .05, .004); cl(.50, .70, y + 1.22, y + 1.98, -13.94, '#17171a'); cl(.72, .92, y + 1.30, y + 1.98, -13.95, '#17171a'); cl(.50, .92, y + 1.80, y + 2.0, -13.945, '#1b1b1e'); cl(1.0, 1.42, y + 1.2, y + 1.97, -13.96, '#403d42'); cl(1.46, 1.60, y + 1.4, y + 1.97, -13.95, '#6a5a60')
    k.solid((XI, y, -13.42), (XW, y + 1., -13.0)); k.solid((FX - .2, y, NZ), (FX + .08, y + 2, b))
def south2(k, y, top, B):
    """the second floor's gallery to the south (3110: 201-208 s): bicycles and a ladder along the closed side of the stair, boxes and corrugated sheets before the slots, 207's gate of sheet iron"""
    XI, XW = B.XI, B.XW
    with k.at(.29, y, -9.14, ry=-88): B.bicycle(k, '#a8414c', '#1c1c1e', .33, 1.); basket(k, '#b4b6b8', 'cl#2c56b4')
    with k.at(.50, y, -7.03, ry=-90): B.bicycle(k, '#33514a', '#17171a', .33, 1.); basket(k, '#3a3d3e')
    a = np.radians(24.3); s_, c_ = np.sin(a), np.cos(a)
    with k.at(m=np.array([[0, .02, 1., XI + .035], [c_, s_, 0, y + .02], [-s_, c_, 0, -9.62], [0, 0, 0, 1.]])): ladder(k, 3.28, .33)      # (against the closed side of the stair, up along its slope)
    k.box(XI + .02, y, -8.12, .33, y + .64, -7.56, 'pl#c3c6c2', r=.012, lm=10); k.box(XI + .05, y + .64, -8.02, .20, y + .73, -7.72, 'pa#8a6a50', lm=0); sack(k, .20, y + .63, -7.98, .10, .07, .09, 'cl#2c56b4', 9)
    k.box(XI + .02, y, -7.46, XI + .36, y + .44, -6.56, 'cl#4a4a4c', r=.01, lm=8); [k.box(XI + .02 + i * .092, y + .445 + .012 * (i % 2), -7.55 + .05 * i, XI + .094 + i * .092, y + .472 + .012 * (i % 2), -6.50 + .03 * i, 'pine#8d6a48', lm=0) for i in range(4)]
    k.box(XI + .02, y, -6.30, XI + .05, y + 1.95, -6.13, 'pine#3a2c26', lm=0); k.box(XI + .02, y, -6.10, XI + .045, y + 1.7, -6.02, 'pine#5a443a', lm=0)
    k.solid((XI, y, -10.0), (.62, y + 1.05, -6.45)); k.solid((XI, y, -6.2), (.50, y + 1.45, -4.35))
    g = np.random.default_rng(21)
    for x0, x1, y0, y1, z0, z1, c in ((.02, .46, 0, .42, -6.15, -5.6, 'pa#d8cfb8'), (.02, .42, 0, .62, -5.55, -5.05, 'pa#c9b08c'), (.02, .46, .43, .76, -6.12, -5.62, 'pa#dcd9cf'), (.03, .42, .63, .98, -5.52, -5.08, 'pl#a9b9cc'), (.04, .40, .99, 1.42, -5.50, -5.10, 'pa#b5713f'), (.02, .44, 0, .55, -4.95, -4.4, 'pl#e6e6e0'), (.02, .40, .56, .95, -4.92, -4.5, 'pa#c98f58')): k.box(x0, y + y0, z0, x1, y + y1, z1, c, r=.006, lm=10)
    for i in range(24): z = -5.95 + i * .09; k.quad((XI + .03, y + 1.45, z), (XI + .06 - .03 * 0, y + 1.45, z + .045), (XI + .06, top - .24, z + .045), (XI + .03, top - .24, z), 'pl#d9bfb0', lm=0, two=True); k.quad((XI + .06, y + 1.45, z + .045), (XI + .03, y + 1.45, z + .09), (XI + .03, top - .24, z + .09), (XI + .06, top - .24, z + .045), 'pl#d9bfb0', lm=0, two=True)
    k.cyl((XI + .10, y, -6.33), (XI + .10, top, -6.33), .055, 'pl#2b2a2c', n=14, lm=16); [k.cyl((XI + .16 + .05 * i, y, -6.40 + .03 * i), (XI + .10 + .03 * i, y + 1.7 - .2 * i, -6.44), .014, 'mt#5a3a34', n=6) for i in range(3)]
    for z0, z1, y0, y1 in ((-5.95, -5.45, 1.10, 1.78), (-5.10, -4.82, 1.95, 2.36)): k.box(XW - .012, y + y0 - .04, z0 - .04, XW, y + y1 + .04, z1 + .04, 'pl#6f7a82', lm=0); k.quad((XW - .014, y + y0, z0), (XW - .014, y + y0, z1), (XW - .014, y + y1, z1), (XW - .014, y + y1, z0), 'gl#14181b', lm=0); [k.box(XW - .024, y + y0, z, XW - .014, y + y1, z + .01, 'pl#6f7a82', lm=0) for z in np.linspace(z0 + .08, z1 - .09, 4)]
    k.box(XW - .012, y + 1.95, -7.80, XW, y + 2.34, -7.42, 'gl#17120f', lm=0); k.box(XW - .018, y, -6.99, XW, top, -6.95, 'mint#5f9a86', lm=0)
if __name__ == '__main__': bricks()
