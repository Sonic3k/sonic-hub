"""python3 pics_set.py [name …] : what the carved set of the long room wears and the pictures by it, drawn after the family's photographs (never cut from them): the long-life sign in the backs, the plush mats, the cushions, the picture of cranes that hung
over the sofa about 2000. The brushes are those of pics.py"""
import sys; from pics import *; from pics_more import spiral
rs = lambda n: np.random.default_rng(n)
def fret():
    """the long-life sign, carved clean through: a ring cut across by a long flat frame, in each half of it a stepped figure with arrow points, leaves in the corners. Laid flat from a photograph of 2009 and drawn after it: 24.5 x 26.3 cm"""
    W, H = 1000, 1020; m = np.zeros((H, W), np.uint8); w = 46; cx, cy = 500, 507; R = 392
    half = np.zeros_like(m); cv2.circle(half, (cx, cy), R, 255, w, cv2.LINE_AA); half[368:] = 0; half[:, 468:532] = 0; L = lambda *p, t=w, im=half: [cv2.line(im, p[i], p[i + 1], 255, t, cv2.LINE_AA) for i in range(len(p) - 1)]
    L((132, 368), (868, 368)); L((444, 104), (444, 272)); L((556, 104), (556, 272)); L((444, 194), (556, 194), t=34); L((444, 272), (330, 272)); L((556, 272), (670, 272)); L((360, 272), (360, 368), t=40); L((640, 272), (640, 368), t=40)
    [cv2.fillPoly(half, [np.array([(cx + s * (x - cx), y) for x, y in ((272, 298), (352, 218), (358, 298))])], 255, cv2.LINE_AA) for s in (1, -1)]
    lower = np.zeros_like(m); k = 2 * cy - (H - 1); lower = cv2.warpAffine(cv2.flip(half, 0), np.float32([[1, 0, 0], [0, 1, k]]), (W, H)); m = np.maximum(half, lower)
    mid = np.zeros_like(m); cv2.rectangle(mid, (104, 453), (896, 561), 255, w); L((310, 368), (310, 453), t=40, im=mid); L((688, 368), (688, 453), t=40, im=mid); L((310, 561), (310, 646), t=40, im=mid); L((688, 561), (688, 646), t=40, im=mid); m = np.maximum(m, mid)
    leaf = np.array([(60, 60), (250, 80), (222, 130), (192, 168), (216, 188), (190, 218), (150, 206), (118, 246), (78, 268)]); [cv2.fillPoly(m, [np.array([(x if sx > 0 else W - x, y if sy > 0 else H - y) for x, y in leaf], np.int32)], 255, cv2.LINE_AA) for sx in (1, -1) for sy in (1, -1)]
    cv2.rectangle(m, (0, 0), (W - 1, H - 1), 255, 164); S = 392; m = cv2.resize(m, (S, int(S * H / W)), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; b = cv2.GaussianBlur(m, (0, 0), 2.2); gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3); v = np.clip(.62 + (gx + gy) * 1.25, .16, 1.5)
    a = np.zeros((*m.shape, 4), np.uint8); a[..., :3] = np.clip(v[..., None] * np.array([156, 160, 176], np.float32), 0, 255).astype(np.uint8); a[..., 3] = (m * 255).astype(np.uint8); save('fret', a, 92)
def plush(name, rim, rim2, ground, seed, rose, leafs, fringe):
    """a seat's mat of plush: a broad rim, a paler field with a scalloped edge, a bunch of roses in it"""
    S = 512; r = rs(seed); s, c = surf(S, S); c.set_source_rgb(*hx(rim)); c.paint(); n = 9; a0 = S * fringe
    P = []; side = S - 2 * a0
    for q in range(4):
        for i in range(n):
            t = (i + .5) / n; u = a0 + side * t; P.append([(u, a0), (S - a0, u), (S - u, S - a0), (a0, S - u)][q])
    c.set_source_rgb(*hx(ground)); [(c.arc(x, y, side / n * .56, 0, 6.3), c.fill()) for x, y in P]; c.rectangle(a0, a0, side, side); c.fill()
    for i, (x, y, q, col) in enumerate([(.50, .50, .092, rose[0]), (.385, .455, .066, rose[1]), (.62, .46, .068, rose[1]), (.44, .615, .058, rose[2]), (.585, .60, .062, rose[0]), (.50, .375, .052, rose[2])]):
        for j in range(5): a = j * 2.4 + i; c.set_source_rgba(*hx(leafs[j % len(leafs)]), .8); c.save(); c.translate(S * (x + .10 * np.cos(a)), S * (y + .095 * np.sin(a))); c.rotate(a); c.scale(1, .42); c.arc(0, 0, S * .058, 0, 6.3); c.restore(); c.fill()
    for i, (x, y, q, col) in enumerate([(.50, .50, .092, rose[0]), (.385, .455, .066, rose[1]), (.62, .46, .068, rose[1]), (.44, .615, .058, rose[2]), (.585, .60, .062, rose[0]), (.50, .375, .052, rose[2])]):
        for k, f in ((1., .85), (.74, 1.12), (.48, .92), (.24, 1.2)): c.set_source_rgb(*[min(1, v * f) for v in hx(col)]); c.arc(S * x + r.normal(0, 2), S * y + r.normal(0, 2), S * q * k, 0, 6.3); c.fill()
    [(c.set_source_rgba(*hx(leafs[i % len(leafs)]), .55), c.arc(S * (.5 + .29 * np.cos(i * .785 + .4)), S * (.5 + .29 * np.sin(i * .785 + .4)), S * .020, 0, 6.3), c.fill()) for i in range(8)]
    a = cv2.GaussianBlur(arr(s), (0, 0), 1.6).astype(np.float32); g = cv2.resize(r.normal(0, 1, (S // 3, S // 3)).astype(np.float32), (S, S), interpolation=cv2.INTER_CUBIC) * .6 + r.normal(0, 1, (S, S)).astype(np.float32) * .5; a = a * (1 + .085 * g[..., None]); save(name, a.clip(0, 255).astype(np.uint8), 82)
def damask():
    """the cushions of 2008: big squares of cream and wine red damask under gold scrolls, a band of gold cords between"""
    S = 512; r = rs(511); s, c = surf(S, S); B = [('#d9c598', '#8d6b34'), ('#5b2026', '#c0903f'), ('#cfae66', '#7c5326')]; g = [[0, 1, 0], [2, 0, 1], [1, 2, 0]]; q = S / 3; c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        for j in range(3):
            a, b = B[g[i][j]]; c.set_source_rgb(*hx(a)); c.rectangle(j * q, i * q, q + 1, q + 1); c.fill(); c.save(); c.rectangle(j * q, i * q, q, q); c.clip(); c.set_source_rgba(*hx(b), .72); c.set_line_width(4.6)
            for m in range(5):
                x, y, t, d = (j + r.uniform(.1, .9)) * q, (i + r.uniform(.1, .9)) * q, r.uniform(0, 6.3), r.choice([-1, 1]); c.new_path()
                for u in np.linspace(0, 1, 30): p = t + d * u * 7.4; f = q * (.36 * (1 - u) + .03); (c.move_to if u == 0 else c.line_to)(x + np.cos(p) * f, y + np.sin(p) * f)
                c.stroke(); [(c.arc(x + np.cos(t + d * v) * q * .34, y + np.sin(t + d * v) * q * .34, q * .045, 0, 6.3), c.fill()) for v in (.4, .9)]
            c.restore()
    for i in (1, 2): [(c.set_source_rgba(*hx(('#b98d3e', '#6b3a22')[k % 2]), .9), c.rectangle(0, i * q - 9 + k * 4.5, S, 3.2), c.fill()) for k in range(4)]
    save('damask', grain(arr(s), 7, 1.4, 512), 82)
def cranes():
    """over the sofa about 2000: a gold ground, dark boughs of pine from the top, two cranes on the wing, dark hills below"""
    W, H = 768, 520; r = rs(521); y, x = np.mgrid[0:H, 0:W].astype(np.float32); n = cloud(768, 60, 522)[:H]; a = np.zeros((H, W, 3), np.float32); t = y / H; a[:] = np.array([48, 152, 206], np.float32); a += (n * 9)[..., None] + (cloud(768, 5, 523)[:H] * 4)[..., None]; a += np.array([2, 20, 26]) * np.exp(-((x - W * .42) ** 2 / (W * .32) ** 2 + (y - H * .42) ** 2 / (H * .30) ** 2))[..., None]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); ink = hx('#2e2316'); X = np.linspace(0, W, 60); rise = lambda q: H * (.86 - .08 * np.sin(q / W * 3.1 + .2) - .05 * np.sin(q / W * 9.) - .02 * np.sin(q / W * 23.))
    c.set_source_rgba(*ink, .96); c.move_to(0, H); [c.line_to(v, rise(v)) for v in X]; c.line_to(W, H); c.fill()
    def tuft(px, py, q, al=.95):
        c.set_source_rgba(*ink, al); c.set_line_width(1.5); [(c.move_to(px, py), c.line_to(px + np.cos(v) * q * r.uniform(.7, 1.1), py - abs(np.sin(v)) * q * .62 * r.uniform(.6, 1.1) + 2), c.stroke()) for v in np.linspace(-.25, np.pi + .25, 22)]; c.save(); c.translate(px, py); c.scale(1, .30); c.arc(0, 0, q * .8, 0, 6.3); c.restore(); c.fill()
    for v in X[::3]: tuft(v + r.normal(0, 7), rise(v) - r.uniform(-4, 16), r.uniform(20, 36))
    for P, w in (([(W * 1.02, H * .10), (W * .82, H * .16), (W * .66, H * .08), (W * .52, H * .14)], 11), ([(W * .99, H * .34), (W * .86, H * .30), (W * .74, H * .36), (W * .64, H * .33)], 8), ([(W * .30, -8), (W * .36, H * .10), (W * .46, H * .13), (W * .54, H * .10)], 7), ([(W * .10, -8), (W * .06, H * .16), (W * .14, H * .20)], 6)):
        c.set_source_rgba(*ink, .96); c.set_line_width(w); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
        for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]): [tuft(x0 + (x1 - x0) * u + r.normal(0, 9), y0 + (y1 - y0) * u + r.normal(0, 7), r.uniform(22, 38)) for u in np.linspace(.1, 1, 5)]
    for px, py, q, k, f in ((W * .30, H * .44, 1., -.24, 1), (W * .47, H * .62, .82, .16, 1)):
        c.save(); c.translate(px, py); c.rotate(k); c.scale(q * f, q); c.set_source_rgb(*hx('#e8e2d0')); c.move_to(-62, 8); c.curve_to(-30, -14, 16, -14, 44, 0); c.curve_to(16, 15, -30, 18, -62, 8); c.fill(); c.set_line_width(7); c.move_to(38, 0); c.curve_to(62, -4, 74, -20, 96, -18); c.stroke(); c.set_source_rgb(*hx('#3a3630')); c.set_line_width(3); c.move_to(94, -18); c.line_to(116, -13); c.stroke(); c.move_to(-58, 9); c.line_to(-108, 22); c.stroke(); c.set_source_rgb(*hx('#a8332a')); c.arc(95, -20, 4, 0, 6.3); c.fill()
        for g in (-1, 1): c.set_source_rgb(*hx('#ece6d6')); c.move_to(20, -4); c.curve_to(6, g * 40, -20, g * 66, -52, g * 84); c.curve_to(-58, g * 56, -44, g * 24, -24, 2); c.fill(); c.set_source_rgba(*hx('#38342c'), .9); [(c.set_line_width(4), c.move_to(-50 + i * 6, g * (80 - i * 7)), c.line_to(-66 + i * 5, g * (66 - i * 8)), c.stroke()) for i in range(6)]
        c.restore()
    o = arr(s, True).astype(np.float32); al = o[..., 3:] / 255; a = a * (1 - al) + o[..., :3] * al; save('cranes', cv2.GaussianBlur(a.clip(0, 255).astype(np.uint8), (0, 0), .7), 84)
def stains():
    """where the damp came through before the works of 2009: soft clouds of ochre and grey-green on the paint, their edges a darker line"""
    W, H = 512, 1024; n = cloud(1024, 90, 531)[:, :W] + cloud(1024, 26, 532)[:, :W] * .55 + cloud(1024, 8, 533)[:, :W] * .25; x = np.linspace(0, 1, W)[None, :]; m = np.clip((n + .75 - 2.3 * x) * 1.5, 0, 1); e = np.clip(1 - np.abs(m - .30) * 6, 0, 1); al = np.clip(m * .42 + e * .20, 0, .62) * np.clip((1 - x) * 3, 0, 1); rgb = np.full((H, W, 3), (96, 146, 168), np.float32); rgb = rgb * (1 - .28 * e[..., None]) + cloud(1024, 5, 534)[:, :W, None] * 9
    a = np.zeros((H, W, 4), np.uint8); a[..., :3] = rgb.clip(0, 255).astype(np.uint8); a[..., 3] = (al * 255).astype(np.uint8); save('stains', a, 84)
def gardengrade():
    """the great garden picture brought nearer to the print on the wall: its leaves a deeper, cooler green, the wood at its right end dark, the sky pale"""
    import os; f = os.path.join(OUT, 'garden.webp'); keep = '/tmp/garden_first.webp'
    if not os.path.exists(keep): open(keep, 'wb').write(open(f, 'rb').read())
    a = cv2.imread(keep); h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); H, W = a.shape[:2]; y, x = np.mgrid[0:H, 0:W].astype(np.float32); y /= H; x /= W; g = np.clip(1 - np.abs(h[..., 0] - 42) / 26, 0, 1) * np.clip((h[..., 1] - 50) / 60, 0, 1); up = np.clip((.60 - y) / .05, 0, 1); k = g * (.35 + .65 * up); h[..., 0] += k * 16; h[..., 1] *= 1 - .34 * k; h[..., 2] *= 1 - .12 * k * up - .10 * k
    dark = np.clip((x - .66) / .16, 0, 1) * up; h[..., 2] *= 1 - .40 * dark; h[..., 1] *= 1 - .20 * dark; o = cv2.cvtColor(np.clip(h, 0, [179, 255, 255]).astype(np.uint8), cv2.COLOR_HSV2BGR); cv2.imwrite(f, o, [cv2.IMWRITE_WEBP_QUALITY, 82])
def calpark():
    """a wall calendar of 1996, drawn by hand: a road that bends through a park in autumn, four small pictures of houses under it, three months without a name, a blue foot"""
    W, H = 512, 740; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); g = np.random.default_rng(96); R = lambda x, y, w, h, q, a=1.: (c.set_source_rgba(*hx(q), a), c.rectangle(x, y, w, h), c.fill())
    R(0, 0, W, H, '#f1f0ec'); R(14, 14, W - 28, 330, '#5d6f66'); c.save(); c.rectangle(14, 14, W - 28, 330); c.clip(); R(14, 14, W - 28, 110, '#a9b4b0')
    for i in range(520):
        x = g.uniform(0, W); y = g.uniform(30, 250); w = (x / W); q = ('#2f4a33', '#3d5a3a', '#274030', '#52683f')[i % 4] if g.random() > .25 + .65 * max(0, w - .45) else ('#b4522a', '#c8702e', '#8f3a22', '#d08a3a')[i % 4]; c.set_source_rgba(*hx(q), .75); c.arc(x, y + 30 * math.sin(x * .02), g.uniform(6, 26), 0, 7); c.fill()
    for x in (60, 118, 372, 430, 476): c.set_source_rgb(*hx('#2a2620')); c.set_line_width(g.uniform(5, 10)); c.move_to(x, 90); c.line_to(x + g.uniform(-8, 8), 262); c.stroke()
    c.set_source_rgb(*hx('#6d8a4c')); c.move_to(0, 262); c.curve_to(150, 236, 340, 240, W, 270); c.line_to(W, 360); c.line_to(0, 360); c.fill(); c.set_source_rgb(*hx('#8f918e')); c.move_to(70, 350); c.curve_to(170, 300, 330, 290, 300, 250); c.line_to(322, 250); c.curve_to(400, 300, 330, 320, 330, 350); c.fill(); c.restore()
    for i in range(4):
        x = 14 + i * 121.5; R(x, 350, 117, 92, ('#7f9aa8', '#93a59c', '#86a0b2', '#98a890')[i]); R(x, 414, 117, 28, '#5f7a44'); R(x + 24, 378, 70, 44, ('#d9b48a', '#c9a27a', '#e0c8a4', '#b98a6a')[i]); c.set_source_rgb(*hx(('#7a3a2a', '#5a4a44', '#8a4a34', '#4a4644')[i])); c.move_to(x + 16, 380); c.line_to(x + 59, 356); c.line_to(x + 102, 380); c.fill(); [R(x + 32 + j * 20, 392, 10, 13, '#3a4650') for j in range(3)]
    for m in range(3):
        x = 34 + m * 156; R(x, 474, 40, 7, ('#2f5fa0', '#2f5fa0', '#b8322a')[m]); [R(x + d * 18, 494 + w * 21, 9, 8, '#b8322a' if d == 6 else '#5a6470', .75) for w in range(6) for d in range(7) if 0 <= w * 7 + d - (m * 3) % 7 < 30]
    R(150, 454, 210, 6, '#2f5fa0', .8); R(0, H - 26, W, 12, '#7fb4d6'); save('calpark', arr(s), 84)
ALL = dict(fret=fret, matred=lambda: plush('matred', '#7a1420', '#93202c', '#e9e2cf', 503, ('#c9566a', '#d98a94', '#b9404e'), ('#6f8a4a', '#5a7440', '#93a35c'), .13), matgreen=lambda: plush('matgreen', '#a9c4a4', '#bcd2b4', '#e2dcc6', 505, ('#b06a5c', '#c98f7c', '#9a5648'), ('#7f8f5c', '#97a274', '#6d7f4c'), .11), damask=damask, cranes=cranes, stains=stains, calpark=calpark, gardengrade=gardengrade)
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]
