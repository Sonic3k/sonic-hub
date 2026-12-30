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
    """where the damp came through before the works of 2009, as it stood in the corner behind the garden on 19/10/2004 (0.62 m across from the corner, 0.55 to 3.00 m up): a cloud of green ochre a hand or so wide down from the ceiling, its lip flaking pale, and a chip of plaster showing beside it; under 1.80 m people stood before it"""
    W, H = 512, 1024; X, Y = np.meshgrid((np.arange(W) + .5) / W * .62, 3.0 - (np.arange(H) + .5) / H * 2.45); X, Y = X.astype(np.float32), Y.astype(np.float32); n = lambda sx, k: cv2.resize(cloud(1024, sx, k), (W, H), interpolation=cv2.INTER_AREA)
    E = np.array([(3.0, .07), (2.93, .10), (2.85, .09), (2.74, .065), (2.65, .10), (2.60, .175), (2.52, .180), (2.45, .135), (2.375, .12), (2.30, .11), (2.25, .10), (2.19, .078), (2.08, .085), (2.01, .13), (1.95, .145), (1.90, .13), (1.82, .085), (1.74, .045), (1.66, .0), (.5, -.08)])[::-1]; edge = np.interp(Y, E[:, 0], E[:, 1]).astype(np.float32)
    d = edge - X + n(16, 531) * .012 + n(5, 532) * .008 + n(2, 533) * .004; m = np.clip(d / .030, 0, 1); m = m * m * (3 - 2 * m); m = m * (.72 + .20 * n(22, 534).clip(-1.2, 1.2) + .12 * n(6, 535).clip(-1.2, 1.2)).clip(.25, 1.1)
    lip = np.exp(-((d + .012) / .011) ** 2) * (n(7, 536) > -.2) * (Y > 1.78); lip = cv2.GaussianBlur(lip.astype(np.float32), (0, 0), 1.0) * np.clip((edge - .02) / .05, 0, 1); chip = np.zeros((H, W), np.float32)
    P = np.array([(.155, 2.225), (.170, 2.245), (.203, 2.215), (.240, 2.185), (.263, 2.125), (.236, 2.080), (.205, 2.110), (.184, 2.095), (.171, 2.060), (.167, 2.090), (.182, 2.135), (.171, 2.170)]); cv2.fillPoly(chip, [np.stack([P[:, 0] / .62 * W, (3.0 - P[:, 1]) / 2.45 * H], 1).round().astype(np.int32)], 1.); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); chip = cv2.GaussianBlur(cv2.remap(chip, xx + n(6, 541) * 4 + n(2, 542) * 1.6, yy + n(6, 543) * 3 + n(2, 544) * 1.2, cv2.INTER_LINEAR), (0, 0), 1.3) * (.86 + .14 * n(5, 545)).clip(.5, 1.1)
    c = lambda r, g, b: np.array([b, g, r], np.float32); al = m * .52; rgb = np.ones((H, W, 3), np.float32) * c(152, 138, 84) + n(4, 537)[..., None] * 7
    for a_, col in ((lip * .42, c(236, 226, 200)), (chip * .62, c(140, 126, 106))): t = (a_ / np.maximum(al + a_ - al * a_, 1e-4))[..., None]; rgb = rgb * (1 - t) + col * t; al = al + a_ - al * a_
    a = np.zeros((H, W, 4), np.uint8); a[..., :3] = rgb.clip(0, 255).astype(np.uint8); a[..., 3] = (al.clip(0, 1) * 255).astype(np.uint8); save('stains', a, 86)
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
ALL = dict(fret=fret, damask=damask, cranes=cranes, stains=stains, calpark=calpark)
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]
