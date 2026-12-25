"""pictures for the communal house and the yard, drawn here (nothing is cut out of a photograph): python3 dinhpics.py"""
import numpy as np, cv2, math, cairocffi as C
from pics import fbm, grain, save, normal, hx
def vay():
    """old small roof tiles laid like scales, rows half a tile apart, brown-red with moss and soot; 1.2 x 1.2 m"""
    S = 1024; nx, ny = 8, 12; y, x = np.mgrid[0:S, 0:S] + .5; w, h = S / nx, S / ny; A = np.zeros((S, S, 3), np.float32); H = np.zeros((S, S), np.float32); r = np.random.default_rng(3); base = np.array([hx(c) for c in ('9c5a40', 'a8644a', '8a4c38', '7a4638', '94604c', '6c4038')])
    for j in range(ny + 1, -2, -1):                                             # from the ridge down: every row lies over the one above it … drawn so that its rounded foot shows
        y0 = j * h
        for i in range(-1, nx + 1):
            x0 = (i + (j % 2) * .5) * w; g = np.random.default_rng((i % nx) * 131 + (j % ny) * 17); c = base[g.integers(len(base))] * g.uniform(.80, 1.12); jx, jy = g.normal(0, 1.6), g.normal(0, 2.2)
            u, v = (x - x0 - jx) / w, (y - y0 - jy) / h                          # v: 0 the tile's foot is at 1
            foot = 1.0 - .20 * np.abs(2 * u - 1) ** 2.4; m = (u > .015) & (u < .985) & (v > -.45) & (v < foot)
            lit = .70 + .42 * np.clip(v, 0, 1) ** .8 - .35 * np.clip((v - foot + .10) / .10, 0, 1); A[m] = (c[None] * lit[m][:, None]); H[m] = .35 + .65 * np.clip(v[m], 0, 1)
    f, f2, f3 = fbm(S, S, 5, 21), fbm(S, S, 28, 22), fbm(S, S, 11, 23); k = np.clip((f * .6 + f2 * .4 - .50) / .16, 0, 1)[..., None]; A = A * (1 - .55 * k) + hx('4c4a40') * .55 * k * (.7 + .5 * f2[..., None]); q = np.clip((f3 - .60) / .08, 0, 1)[..., None]; A = A * (1 - .4 * q) + hx('8a8672') * .4 * q
    save('vay', A * (.86 + .28 * f2)[..., None] + grain(S, S, 5, 4)[..., None], 80); normal('vay_n', cv2.GaussianBlur(H, (0, 0), 1.2), 2.6)
def fibro():
    """grey corrugated fibro-cement sheets: a wave every 17.7 cm, a sheet's end every 1.2 m, lichen; 1.416 x 1.2 m (the waves run down the picture)"""
    S = 512; y, x = np.mgrid[0:S, 0:S] + .5; p = np.cos(x / S * 8 * 2 * np.pi); f, f2 = fbm(S, S, 6, 31), fbm(S, S, 40, 32); a = hx('9a968a')[None, None] * (.80 + .20 * p + .16 * (f - .5) + .16 * (f2 - .5))[..., None]; k = np.clip((f * .55 + f2 * .45 - .52) / .10, 0, 1)[..., None]; a = a * (1 - .5 * k) + hx('55534a') * .5 * k; e = np.exp(-np.minimum(y, S - y) / 5.)[..., None]; a = a * (1 - .55 * e)
    save('fibro', a + grain(S, S, 6, 3)[..., None], 80); normal('fibro_n', (p * .5 + .5).astype(np.float32), 9.)
def yardtile():
    """the yard's floor from the 2000s on: flat red-brown tiles of 40 cm, their rows set half a tile apart, pale joints; 1.6 x 1.6 m (rows run up the picture)"""
    S = 1024; c = S / 4; y, x = np.mgrid[0:S, 0:S] + .5; i = (x // c).astype(int); yy = (y + (i % 2) * c / 2) % S; j = (yy // c).astype(int); d = np.minimum(np.minimum(x % c, c - x % c), np.minimum(yy % c, c - yy % c)); m = np.clip((d - 2.2) / 2.2, 0, 1); r = np.random.default_rng(8); v = r.uniform(.84, 1.10, (4, 4))[j, i]; h = r.uniform(-7, 7, (4, 4))[j, i]
    f, f2 = fbm(S, S, 6, 41), fbm(S, S, 60, 42); a = hx('a9614a')[None, None] * (v * (.82 + .26 * f) * (.90 + .20 * f2))[..., None]; a[..., 1] += h; a = a * m[..., None] + hx('b3a592') * (.75 + .4 * f2[..., None]) * (1 - m[..., None]); q = np.clip((f - .60) / .12, 0, 1)[..., None]; a = a * (1 - .22 * q) + hx('6a5a50') * .22 * q
    save('yardtile', a + grain(S, S, 7, 3)[..., None], 80); normal('yardtile_n', m + f2 * .25, 1.5)
def alpha(name, W, H, draw, q=84, fringe=(110, 106, 98)):
    s = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(s); draw(c, W, H); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W].astype(np.float32); al = a[..., 3:]; rgb = np.where(al > 0, a[..., 2::-1] * 255 / np.maximum(al, 1), 0); k = (al > 60).astype(np.float32); bl = cv2.blur(rgb * k, (15, 15)) / np.maximum(cv2.blur(k, (15, 15)), 1e-3)[..., None]; rgb = np.where(k > 0, rgb, np.where(cv2.blur(k, (15, 15))[..., None] > 0, bl, np.array(fringe, np.float32))); f = fbm(H, W, 24, 5)[..., None]; rgb = rgb * (.80 + .40 * f)
    save(name, np.dstack([np.clip(rgb, 0, 255), np.where(al > 120, 255, 0)]), q)
def curve(P, n=60):
    """a smooth line through points"""
    P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n // (len(P) - 3) + 2, endpoint=i == len(P) - 3): a, b, c, d = P[i - 1:i + 3]; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
def body(c, L, w, col, edge=None):
    """a tapering body along a line: w its half width at every point"""
    d = np.gradient(L, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; w = np.asarray(w)[:, None]; Q = np.vstack([L + n * w, (L - n * w)[::-1]]); c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; c.close_path(); c.set_source_rgb(*[v / 255 for v in col]); (c.fill_preserve(), c.set_source_rgb(*[v / 255 for v in edge]), c.set_line_width(2.2), c.stroke()) if edge else c.fill(); return n
def dragon(c, W, H, sx=1.):
    """a stucco dragon on a roof's ridge, its head raised to the right, as village masons shape it: a rolling body with tall flames along its back, clouds under it, a mane that streams"""
    g, dk, lt = (142, 138, 126), (74, 72, 66), (184, 178, 160); s = H / 512.; c.scale(s * sx, s); col = lambda q: c.set_source_rgb(*[v / 255 for v in q])
    def flame(a, d, q, l, k, lean=.55):                                          # a lick of flame: from a, out along q, bent back against d
        w = l * .34; tip = a + q * l - d * l * lean; e = a + q * l * .55 + d * l * .10; c.move_to(*(a - d * w)); c.curve_to(*(a - d * w * .9 + q * l * .4), *(e - d * w * 1.1), *tip); c.curve_to(*(tip + d * l * .34 - q * l * .02), *(e + d * w * 1.2), *(a + d * w)); c.close_path(); col(k); c.fill_preserve(); col(dk); c.set_line_width(2.); c.stroke()
    L = curve([(52, 300), (92, 372), (160, 392), (220, 338), (292, 290), (366, 326), (430, 388), (520, 366), (580, 286), (596, 206), (646, 152)], 170); t = np.linspace(0, 1, len(L)); w = np.minimum(3 + 90 * t, 10 + 32 * np.sin(np.pi * np.clip(t * .90 + .07, 0, 1)) ** .8); D = np.gradient(L, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); N = np.stack([D[:, 1], -D[:, 0]], 1); N[N[:, 1] > .35] *= 1
    for x, y, r in ((40, 474, 26), (96, 462, 34), (170, 470, 30), (246, 458, 36), (330, 468, 32), (410, 470, 30), (486, 456, 36), (566, 466, 30), (630, 470, 26)): P = curve([(x - r * 1.5, y + 34), (x - r, y - r * .4), (x + r * .2, y - r), (x + r * .9, y - r * .1), (x + r * .3, y + r * .5), (x - r * .1, y)], 26); body(c, P, np.linspace(13, 4, len(P)), g, dk)
    c.rectangle(0, 494, 690, 18); col(g); c.fill()
    [flame(L[2], np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]) * k, 66, lt if i % 2 else g, .2) for i, (a, k) in enumerate(((.2, -1), (.9, -1), (1.5, -1), (-.5, -1), (2.1, 1)))]                                                                                       # the tail's fan
    [flame(L[i] + N[i] * w[i] * .7, D[i], N[i], 46 + 16 * np.sin(i * .7) + 12 * (i % 14 == 0), lt if (i // 7) % 2 else g) for i in range(10, len(L) - 16, 7)]
    body(c, L, w, g, dk)
    for i in range(6, len(L) - 6, 3): p = L[i]; an = math.atan2(D[i][1], D[i][0]); c.arc(p[0], p[1], w[i] * .72, an + 1.9, an + 4.4); col(dk); c.set_line_width(1.8); c.stroke()
    for i in range(6, len(L) - 6, 5): p = L[i] - N[i] * w[i] * .55; q = L[i] - N[i] * w[i]; c.move_to(*p); c.line_to(*q); col(lt); c.set_line_width(4); c.stroke()
    for (x, y), a in (((190, 372), 2.4), ((320, 306), .9), ((452, 392), 2.2), ((566, 306), .5)):         # the legs, three claws each, a flame at the elbow
        P = curve([(x, y), (x + 40 * np.cos(a), y + 34), (x + 14 * np.cos(a) + 20, y + 76)], 14); flame(np.array([x + 30 * np.cos(a), y + 26.]), np.array([.8, .6]), np.array([np.cos(a), -.5]), 40, lt); body(c, P, np.linspace(17, 9, len(P)), g, dk); [(c.move_to(*P[-1]), c.line_to(P[-1][0] + 24 * np.cos(b), P[-1][1] + 22 * np.sin(b)), c.set_line_width(7), col(dk), c.stroke()) for b in (0., .8, 1.6)]
    c.save(); c.translate(660, 146); c.rotate(-.18)                                 # the head: a mane that streams back, horns, open jaws, whiskers
    for a, l in ((-2.0, 104), (-2.35, 128), (-2.7, 140), (-3.05, 134), (2.85, 118), (2.5, 92)): q = np.array([np.cos(a), np.sin(a)]); P = curve([(-14, -8), tuple(q * l * .5 + [0, -14]), tuple(q * l + [0, 10 * np.sin(a * 3)])], 16); body(c, P, np.linspace(15, 1.5, len(P)), lt, dk)
    c.move_to(-44, 26); c.curve_to(-54, -40, 6, -62, 46, -40); c.curve_to(70, -50, 92, -44, 104, -34); c.curve_to(126, -30, 124, -8, 100, -6); c.line_to(52, 0); c.line_to(104, 22); c.curve_to(100, 44, 62, 44, 34, 36); c.curve_to(8, 52, -30, 50, -44, 26); c.close_path(); col(lt); c.fill_preserve(); col(dk); c.set_line_width(3.5); c.stroke(); c.arc(30, -24, 10, 0, 6.3); col((236, 232, 220)); c.fill_preserve(); col(dk); c.set_line_width(3); c.stroke(); c.arc(32, -24, 4.5, 0, 6.3); col((20, 20, 20)); c.fill()
    [(c.move_to(58 + 11 * i, 0), c.line_to(62 + 11 * i, 9), c.line_to(66 + 11 * i, 0), col((230, 226, 212)), c.fill()) for i in range(4)]
    for P, wd in (([(6, -44), (-6, -84), (18, -116)], 7), ([(24, -46), (20, -88), (48, -112)], 7), ([(98, -34), (136, -52), (150, -20), (176, -30)], 4), ([(96, 24), (130, 40), (150, 14), (170, 24)], 4), ([(40, 38), (52, 70), (34, 92)], 8), ([(20, 42), (22, 78), (2, 96)], 8)): L2 = curve(P, 16); body(c, L2, np.linspace(wd, 1.2, len(L2)), lt if wd > 5 else dk, dk)
    c.restore()
def suncloud(c, W, H):
    """the sun between two dragons: a red disc in a ring of flames, on a cloud"""
    s = H / 512.; c.scale(s, s); o = (W / s / 2, 235); g, dk, lt, red = (150, 146, 134), (80, 78, 72), (190, 184, 168), (178, 44, 36)
    for i in range(18): a = -np.pi / 2 + (i - 8.5) / 18 * 2 * np.pi; r1 = 205 + 26 * (i % 2); p = np.array(o); d = np.array([np.cos(a), np.sin(a)]); e = np.array([-d[1], d[0]]); q = p + d * 118; c.move_to(*(q - e * 24)); c.curve_to(*(q + d * 40 - e * 30), *(p + d * r1 * .9 - e * 4), *(p + d * r1 + e * 16)); c.curve_to(*(p + d * r1 * .8 + e * 18), *(q + d * 26 + e * 22), *(q + e * 24)); c.close_path(); c.set_source_rgb(*[v / 255 for v in (lt if i % 2 else g)]); c.fill_preserve(); c.set_source_rgb(*[v / 255 for v in dk]); c.set_line_width(3); c.stroke()
    for r, col in ((128, dk), (120, lt), (100, red)): c.arc(*o, r, 0, 6.3); c.set_source_rgb(*[v / 255 for v in col]); c.fill()
    for x in (-110, -40, 40, 110): P = curve([(o[0] + x - 60, 500), (o[0] + x - 30, 430), (o[0] + x + 10, 420), (o[0] + x + 30, 455), (o[0] + x + 5, 470)], 20); body(c, P, np.linspace(24, 6, len(P)), g, dk)
    c.rectangle(o[0] - 190, 484, 380, 28); c.set_source_rgb(*[v / 255 for v in g]); c.fill()
def phoenix(c, W, H):
    """the tail that ends a hip: a scroll that turns back on itself, feathers on its outer side, a yellow neck"""
    s = H / 512.; c.scale(s, s); g, dk, lt, ye = (156, 150, 134), (92, 84, 70), (206, 186, 140), (198, 160, 70)
    L = curve([(20, 470), (110, 440), (200, 400), (262, 320), (250, 230), (196, 190), (150, 226), (168, 270)], 90); t = np.linspace(0, 1, len(L)); body(c, L, 34 * (1 - t) ** .6 + 7, g, dk)
    for i in range(6, 70, 6): p = L[i]; d = np.gradient(L, axis=0)[i]; d /= np.linalg.norm(d); q = np.array([d[1], -d[0]]); q = q if (p + q * 10 - [200, 290]) @ (p - [200, 290]) > 0 or i < 20 else q; P = curve([p, p + q * 40 - d * 6, p + q * 74 - d * 42], 12); body(c, P, np.linspace(12, 2, len(P)), lt if i % 12 else (120, 142, 92), dk)
    N = curve([(330, 500), (372, 400), (340, 300), (372, 190), (430, 120), (470, 60), (438, 34)], 70); body(c, N, np.linspace(26, 7, len(N)), ye, (120, 84, 40)); c.move_to(438, 34); c.line_to(398, 44); c.line_to(436, 52); c.close_path(); c.set_source_rgb(.62, .22, .14); c.fill()
def phoenix2(c, W, H):
    """what sits on the shrine's corners, in colours: a golden neck that rises and leans out, its white scales, and a curled tail with green and white flames"""
    s = H / 512.; c.scale(s, s); col = lambda q: c.set_source_rgb(*[v / 255 for v in q]); go, de, dk, gr, wh, rd = (206, 156, 58), (150, 100, 34), (84, 54, 26), (78, 122, 98), (226, 214, 186), (150, 52, 38)
    def flame(p, d, l, k, lean=.5):
        n = np.array([-d[1], d[0]]); w = l * .26; tip = p + d * l - n * l * lean; c.move_to(*(p - n * w)); c.curve_to(*(p - n * w * 1.1 + d * l * .5), *(tip - d * l * .18 - n * w * .2), *tip); c.curve_to(*(tip + n * l * .30 - d * l * .10), *(p + n * w * 1.5 + d * l * .45), *(p + n * w)); c.close_path(); col(k); c.fill_preserve(); col(dk); c.set_line_width(2.4); c.stroke()
    L = curve([(16, 486), (96, 468), (178, 452), (258, 404), (286, 318), (250, 240), (172, 222), (112, 262), (112, 330), (160, 354), (196, 320), (180, 288)], 170); t = np.linspace(0, 1, len(L)); D = np.gradient(L, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); w = 40 * (1 - t) ** .55 + 8
    for i in range(4, 118, 8): n = np.array([D[i][1], -D[i][0]]); q = nrm2(n * .85 + D[i] * -.35); flame(L[i] + n * w[i] * -.55 if False else L[i] + n * -w[i] * .6, -q, 62 + 14 * (i // 8 % 3), (gr, wh, go)[i // 8 % 3], -.45)
    body(c, L, w, go, dk)
    for i in range(6, len(L) - 8, 5): c.arc(L[i][0], L[i][1], w[i] * .66, math.atan2(D[i][1], D[i][0]) + 1.9, math.atan2(D[i][1], D[i][0]) + 4.4); col(de); c.set_line_width(2.6); c.stroke()
    [(c.arc(L[i][0], L[i][1], w[i] * .26, 0, 6.3), col(wh), c.fill()) for i in range(10, len(L) - 20, 12)]
    N = curve([(318, 508), (372, 424), (372, 330), (346, 236), (366, 146), (420, 88), (470, 70), (496, 92)], 110); t = np.linspace(0, 1, len(N)); E = np.gradient(N, axis=0); E /= np.linalg.norm(E, axis=1, keepdims=True); w = 34 * (1 - t) ** .7 + 11; body(c, N, w, go, dk)
    for i in range(5, len(N) - 6, 5): p = N[i]; n = np.array([E[i][1], -E[i][0]]); [(c.arc(*(p + n * w[i] * k), 4.2 * (1 - .45 * t[i]), 0, 6.3), col(wh if (i // 5 + j) % 2 else de), c.fill()) for j, k in enumerate((-.45, .1, .6))]
    c.move_to(478, 58); c.curve_to(500, 52, 512, 74, 508, 96); c.line_to(494, 128); c.line_to(484, 98); c.curve_to(470, 90, 466, 70, 478, 58); c.close_path(); col(go); c.fill_preserve(); col(dk); c.set_line_width(2.6); c.stroke(); [flame(np.array([474., 62.]), nrm2(np.array(d, float)), 34, rd) for d in ((-.2, -1), (-.7, -.8), (.3, -1))]; c.arc(492, 78, 4, 0, 6.3); col((30, 24, 20)); c.fill()
def nrm2(v): return v / (np.linalg.norm(v) + 1e-9)
def beast(c, W, H):
    """the relief in a gate post's box: a beast that leaps and looks back, dark red on white, with the shadow it throws (no alpha)"""
    c.set_source_rgb(.94, .93, .89); c.paint(); s = H / 512.; c.scale(s, s); dk, md, sh = (88, 38, 32), (122, 58, 48), (176, 170, 160)
    def shape(k1, k2):
        P = curve([(150, 300), (196, 250), (262, 244), (322, 276), (356, 250)], 40); body(c, P, 30 + 20 * np.sin(np.linspace(.2, np.pi, len(P))), k1)
        for a, w0, w1 in (([(352, 262), (392, 214), (388, 164), (356, 136)], 30, 20), ([(166, 300), (140, 344), (168, 384), (150, 430)], 27, 9), ([(196, 300), (214, 352), (194, 392), (222, 436)], 25, 9), ([(318, 292), (340, 348), (318, 388), (346, 432)], 24, 9), ([(348, 280), (400, 310), (420, 360), (456, 352)], 23, 9), ([(156, 292), (106, 262), (96, 206), (126, 166), (108, 122)], 17, 8)): L = curve(a, 26); body(c, L, np.linspace(w0, w1, len(L)), k1)
        for x, y in ((150, 432), (224, 438), (348, 434), (458, 350)): [body(c, curve([(x, y), (x + dx, y + 6), (x + dx * 1.6, y + 16)], 8), np.linspace(8, 3, len(curve([(x, y), (x + dx, y + 6), (x + dx * 1.6, y + 16)], 8))), k1) for dx in (-14, 0, 14)]
        L = curve([(372, 160), (330, 128), (284, 132), (256, 158)], 20); body(c, L, np.linspace(34, 15, len(L)), k2)                 # the head, turned back, its jaw open
        L = curve([(330, 160), (300, 176), (272, 186)], 12); body(c, L, np.linspace(14, 7, len(L)), k2)
        for a in ([(364, 122), (380, 88), (362, 56)], [(340, 112), (344, 78), (322, 52)]): L = curve(a, 12); body(c, L, np.linspace(9, 2, len(L)), k1)
        for a in ([(388, 150), (428, 138), (440, 104)], [(398, 178), (440, 178), (462, 150)], [(400, 206), (438, 220), (468, 202)], [(112, 124), (84, 104), (78, 72)], [(108, 124), (120, 92), (104, 60)], [(240, 236), (228, 206), (246, 184)], [(284, 238), (282, 206), (304, 190)]): L = curve(a, 12); body(c, L, np.linspace(12, 2, len(L)), k1)
    c.save(); c.translate(11, 13); shape(sh, sh); c.restore(); shape(dk, md); c.arc(312, 122, 6, 0, 6.3); c.set_source_rgb(.93, .90, .84); c.fill()
def pierced(c, W, H):
    """one square block of a pierced window: a flower of six petals cut through it, small darts in its corners, dark behind"""
    c.set_source_rgb(.90, .89, .85); c.paint(); s = W / 256.; c.scale(s, s); o = 128.; dark = lambda: (c.set_source_rgb(.09, .09, .10), c.fill())
    for i in range(6):
        c.save(); c.translate(o, o); c.rotate(i * math.pi / 3 + math.pi / 6); c.move_to(20, 0); c.curve_to(38, -25, 66, -25, 92, 0); c.curve_to(66, 25, 38, 25, 20, 0); c.close_path(); dark()
        c.rotate(math.pi / 6); c.move_to(62, 0); c.line_to(100, -26); c.curve_to(106, -10, 106, 10, 100, 26); c.close_path(); dark(); c.restore()
    for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)): c.save(); c.translate(o + (x * 2 - 1) * 92, o + (y * 2 - 1) * 92); c.arc(0, 0, 11, 0, 6.3); dark(); c.restore()
    c.set_source_rgb(.90, .89, .85); c.set_line_width(20); c.rectangle(0, 0, 256, 256); c.stroke(); c.set_source_rgb(.70, .68, .63); c.set_line_width(3); c.rectangle(10, 10, 236, 236); c.stroke()
def solid(name, W, H, draw, q=84):
    s = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(s); draw(c, W, H); a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, 2::-1].astype(np.float32); save(name, a * (.86 + .26 * fbm(H, W, 16, 9))[..., None], q)
def scallop(c, W, H):
    """the red board of round tongues that hangs from an eave: four tongues"""
    n = 4; w = W / n
    for i in range(n): c.arc((i + .5) * w, H * .42, w * .49, 0, math.pi); c.line_to(i * w, 0); c.line_to((i + 1) * w, 0); c.close_path(); c.set_source_rgb(.58, .19, .17); c.fill_preserve(); c.set_source_rgb(.38, .12, .11); c.set_line_width(W * .012); c.stroke(); c.arc((i + .5) * w, H * .46, w * .20, 0, 6.3); c.set_source_rgb(.70, .33, .29); c.set_line_width(W * .010); c.stroke()
def bangla(c, W, H):
    """the ends of a bàng tree's twigs, four of them: broad leaves set in a ring, narrow at the stalk, widest near the round tip"""
    r = np.random.default_rng(14); S = W / 2
    for q in range(4):
        cx, cy = (q % 2 + .5) * S, (q // 2 + .5) * S; n = (9, 8, 10, 8)[q]; L = [(i / n * 2 * np.pi + r.normal(0, .16), r.uniform(.36, .47) * S, .0) for i in range(n)] + [((i + .5) / 5 * 2 * np.pi + r.normal(0, .2), r.uniform(.20, .30) * S, 1.) for i in range(5)]
        for a, l, up in L:
            red = q == 3 and r.random() < .16; base = np.array((168, 92, 48) if red else (86, 124, 48) if up < .5 else (132, 162, 74)) * r.uniform(.72, 1.18); w = l * r.uniform(.27, .33); c.save(); c.translate(cx, cy); c.rotate(a); x0 = S * .035
            c.move_to(x0, 0); c.curve_to(x0 + l * .30, -w * .20, x0 + l * .42, -w * 1.02, x0 + l * .74, -w * .98); c.curve_to(x0 + l * .96, -w * .92, x0 + l * 1.04, -w * .30, x0 + l, 0); c.curve_to(x0 + l * 1.04, w * .30, x0 + l * .96, w * .92, x0 + l * .74, w * .98); c.curve_to(x0 + l * .42, w * 1.02, x0 + l * .30, w * .20, x0, 0); c.close_path()
            g = C.LinearGradient(0, -w, 0, w); d, e = np.clip(base * .84, 0, 255) / 255, np.clip(base * 1.16, 0, 255) / 255; g.add_color_stop_rgb(0, *e); g.add_color_stop_rgb(.49, *e); g.add_color_stop_rgb(.51, *d); g.add_color_stop_rgb(1, *d); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.14, .20, .08, .75); c.set_line_width(2.2); c.stroke()
            lt = np.clip(base * 1.45 + 20, 0, 255) / 255; c.set_source_rgba(*lt, .9); c.set_line_width(3.); c.move_to(x0, 0); c.line_to(x0 + l * .95, 0); c.stroke(); c.set_line_width(1.2); c.set_source_rgba(*lt, .55)
            for t in np.linspace(.34, .86, 6): b = w * (.55 + .4 * np.sin(np.pi * min(1, t * 1.05))); [(c.move_to(x0 + l * t, 0), c.curve_to(x0 + l * (t + .05), s_ * b * .4, x0 + l * (t + .09), s_ * b * .7, x0 + l * (t + .11), s_ * b * .92), c.stroke()) for s_ in (-1, 1)]
            c.restore()
        c.arc(cx, cy, S * .035, 0, 6.3); c.set_source_rgb(.42, .44, .22); c.fill()
if __name__ == '__main__':
    alpha('bangla', 1024, 1024, bangla, fringe=(86, 112, 50))
    vay(); fibro(); yardtile(); alpha('rong', 880, 512, dragon); alpha('mattroi', 512, 512, suncloud); alpha('phuong', 512, 512, phoenix); alpha('diem', 256, 96, scallop); solid('lan', 256, 256, beast); solid('hoathong', 256, 256, pierced); alpha('phuong2', 512, 512, phoenix2, fringe=(150, 110, 50))
