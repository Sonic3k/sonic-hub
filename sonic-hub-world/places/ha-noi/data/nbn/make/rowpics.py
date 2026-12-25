"""pictures for the last stretch of the lane and for the yard as it was before its tiles, drawn here (nothing is cut out of a photograph): python3 rowpics.py"""
import numpy as np, cv2, math, cairocffi as C
from pics import fbm, grain, save, normal, hx
from dinhpics import curve
def rgb(c): v = hx(c); v = v / 255 if v.max() > 1.5 else v; return tuple(float(q) for q in v)
def leaf_(c, x, y, a, l, w, tone):
    """a cast leaf, its foot at (x, y), pointing toward a: dark edge, lit back"""
    for k, q in ((1.18, '33342e'), (1.0, tone), (.55, 'c9c8ba')):
        c.save(); c.translate(x, y); c.rotate(a); c.scale(1, .55 if k == .55 else 1); c.move_to(0, 0); c.curve_to(l * .25, -w * k, l * .75, -w * k * .8, l * (1.04 if k > 1 else 1), 0); c.curve_to(l * .7, w * k * .55, l * .3, w * k * .7, 0, 0); c.set_source_rgba(*rgb(q), 1 if k >= 1 else .55); c.fill(); c.restore()
def garland(c, P, n, l, w, g):
    """a stem through the points with leaves to both sides"""
    Q = np.array(curve(P, 24)); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for wd, q in ((8, '2f302b'), (5.5, '7d7c70'), (2, 'bdbbad')): c.set_line_width(wd); c.move_to(*Q[0]); [c.line_to(*p) for p in Q[1:]]; c.set_source_rgb(*rgb(q)); c.stroke()
    for i in range(n): k = int((i + .5) / n * (len(Q) - 2)); d = Q[k + 1] - Q[k]; a = math.atan2(d[1], d[0]); s = 1 if i % 2 else -1; leaf_(c, *Q[k], a + s * g.uniform(.6, 1.1), l * g.uniform(.8, 1.25), w * g.uniform(.8, 1.2), g.choice(['8b8a7e', '9a998c', '7b7a6e']))
def cuaxanh():
    """a leaf of the green steel door: bars in two arched panels, garlands and corners of cast leaves, a square flower in the band between; 0.548 x 2.62 m"""
    W, H = 256, 1216; s = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(s); g = np.random.default_rng(5); f, d, b = '2d5f57', '14302b', '7f9c92'; m = 26
    c.set_source_rgb(*rgb(f)); c.paint()
    for y0, y1, U in ((34, 566, 1), (676, 1178, 0)):
        c.rectangle(m, y0, W - 2 * m, y1 - y0); c.set_source_rgb(*rgb(d)); c.fill()
        for i in range(12): x = m + 6 + i * (W - 2 * m - 12) / 11.; [(c.set_line_width(wd), c.move_to(x + o, y0), c.line_to(x + o, y1), c.set_source_rgb(*rgb(q)), c.stroke()) for wd, o, q in ((8, 0, '3c6d63'), (4, -1, b))]
        for x, sx in ((m, 1), (W - m, -1)):                                      # the corners: a slanting piece of the frame with leaves on it
            for y, sy in ((y0, 1), (y1, -1)):
                c.move_to(x, y); c.line_to(x + sx * 46, y); c.curve_to(x + sx * 22, y + sy * 10, x + sx * 8, y + sy * 34, x, y + sy * 66); c.close_path(); c.set_source_rgb(*rgb('29574f')); c.fill()
                for t, l, w in ((.15, 24, 8), (.45, 22, 8), (.75, 22, 7), (.95, 16, 6)): px, py = x + sx * (40 * (1 - t) + 2), y + sy * (6 + 52 * t); leaf_(c, px, py, math.atan2(sy * .9, -sx * .35) + g.uniform(-.5, .5) + (0 if t > .4 else sx * .8), l, w, g.choice(['8b8a7e', '96958a']))
        q = W / 2
        if U: y = 330; [garland(c, [(q + e * 78, y - 76), (q + e * 66, y - 40), (q + e * 74, y), (q + e * 60, y + 36), (q + e * 22, y + 66), (q, y + 60)], 9, 25, 9, g) for e in (-1, 1)]; [leaf_(c, q + e * 78, y - 72, -math.pi / 2 - e * .9, 24, 9, '9a998c') for e in (-1, 1)]
        else: y = 850; [garland(c, [(q + e * 80, y - 60), (q + e * 66, y - 16), (q + e * 44, y + 32), (q + e * 16, y + 74), (q, y + 92)], 9, 26, 10, g) for e in (-1, 1)]; [leaf_(c, q + e * 78, y - 58, -math.pi / 2 - e * .3, 26, 9, '9a998c') for e in (-1, 1)]
    c.rectangle(m, 590, W - 2 * m, 62); c.set_source_rgb(*rgb('0d1b18')); c.fill(); c.rectangle(W / 2 - 34, 588, 68, 66); c.set_line_width(4); c.set_source_rgb(*rgb('8f8e82')); c.stroke()
    for e in (-1, 1):                                                          # two scrolls back to back with a bud above and below, as the iron in it is bent
        P = [(W / 2 + e * (4 + 20 * abs(math.sin(q)) ** .8), 621 - 26 * math.cos(q)) for q in np.linspace(0, math.pi, 15)]; Q = [(W / 2 + e * (17 + 7 * math.cos(q)), 621 + s_ * (13 + 7 * math.sin(q))) for s_ in (1, -1) for q in np.linspace(0, 5, 10)]
        for L in (P, Q[:10], Q[10:]): c.move_to(*L[0]); [c.line_to(*p) for p in L[1:]]; c.set_line_width(3.4); c.set_source_rgb(*rgb('a5a497')); c.stroke()
    c.arc(W / 2, 621, 5, 0, 7); c.set_source_rgb(*rgb('b4b3a6')); c.fill(); leaf_(c, W / 2, 612, -math.pi / 2, 17, 5, '9a998c'); leaf_(c, W / 2, 630, math.pi / 2, 17, 5, '9a998c')
    for y in (150, 578): c.rectangle(W - 12, y, 12, 34); c.set_source_rgb(*rgb('10201d')); c.fill()
    for x, q in ((2, '1b3d37'), (W - 2, '1b3d37')): c.set_line_width(4); c.move_to(x, 0); c.line_to(x, H); c.set_source_rgb(*rgb(q)); c.stroke()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, 2::-1].astype(np.float32); h = cv2.GaussianBlur(a.mean(-1), (0, 0), 1.); a = a * (.88 + .24 * fbm(H, H, 9, 71)[:, :W, None]) + grain(H, H, 5, 3)[:, :W, None]; save('cuaxanh', a, 84); normal('cuaxanh_n', h / 255., 3.)
def dado():
    """rose marble in slabs of 25 x 40 cm, clouded, thin yellow joints; 0.5 x 0.8 m"""
    W, H = 320, 512; S = 512; f, f2, f3 = fbm(S, S, 7, 81)[:, :W], fbm(S, S, 22, 82)[:, :W], fbm(S, S, 60, 83)[:, :W]; y, x = np.mgrid[0:H, 0:W] + .5
    k = np.clip((f * .5 + f2 * .5 - .44) / .2, 0, 1)[..., None]; a = hx('b9798c')[None, None] * (1 - k) + hx('dbabb8') * k; a = a * (.86 + .28 * f3[..., None]); v = np.clip(1 - np.abs(f2 - .52) / .008, 0, 1)[..., None] * .5; a = a * (1 - v) + hx('efd6c8') * v
    d = np.minimum(np.minimum(x % (W / 2), W / 2 - x % (W / 2)), np.minimum(y % (H / 2), H / 2 - y % (H / 2))); m = np.clip((d - .8) / 1.2, 0, 1)[..., None]; save('dado', a * m + hx('d9c09a') * (1 - m) + grain(S, S, 4, 5)[:, :W, None], 84)
def nenngo():
    """the lane's floor along its last stretch, 20.48 x 5.76 m, once and for all of it: grey cement worn smooth, the drain down its middle under slabs of 94 cm with two holes each to lift them by, damp along the
    south side with a pale rim, dust, tyre marks, cracks. Where the joints and the damp lie was read off a plan made of three of his pictures laid flat; drawn anew"""
    s = 125; X0, Z0 = 26.95, -1.25; W, H = 2560, 720; N = 2560; F = lambda c, q: fbm(N, N, c, q)[:H, :W]; x, z = np.meshgrid(X0 + (np.arange(W) + .5) / s, Z0 + (np.arange(H) + .5) / s); f1, f2, f3, f4 = F(5, 91), F(24, 92), F(90, 93), F(12, 94)
    q = np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32); B = lambda sx, sy: (lambda v: v / v.std())(cv2.GaussianBlur(q, (0, 0), sx, sigmaY=sy)); g1, g2, g3 = B(.9, .9), B(2.4, 2.0), B(26, 2.2)      # (grit, pits, streaks along the way)
    a = hx('97918a')[None, None] * (.80 + .22 * f1 + .18 * f2 + .18 * f3 + .045 * g1 + .040 * g2 + .028 * g3)[..., None]; pit = np.clip((-g2 - 1.95) / .9, 0, 1) * .34; a = a * (1 - pit[..., None])
    def mix(m, c, t): nonlocal_[0] = nonlocal_[0] * (1 - (m * t)[..., None]) + hx(c) * (m * t)[..., None]
    nonlocal_ = [a]; sm = lambda q, lo, hi: np.clip((q - lo) / (hi - lo), 0, 1)
    # damp along the south side, its edge wandering; the dried rim is pale
    e = 3.10 + .9 * (f4 - .5) * 2 * .7 + .5 * (f2 - .5) * 2 + .30 * (f3 - .5) * 2 + .05 * g3 + .9 * np.clip((29.9 - x) / 2.2, 0, 1) ** 1.6 + .30 * np.clip(x - 34.4, 0, 9) ** .8; wet = sm(z - e, 0, .22) * (.72 + .5 * f3); mix(np.clip(wet, 0, 1), '6d675f', .62); rim = np.exp(-((z - e + .08) / .13) ** 2) * sm(f2 * .6 + f3 * .4, .44, .60); mix(rim, 'cfcac3', .62); mix(sm(f3, .60, .70) * sm(z, 2.2, 3.2), 'c4beb5', .35)
    mix(sm(f1 * .4 + f2 * .3 + f3 * .3, .50, .60) * (1 - wet * .8), 'b4aea6', .50); mix(sm(f4 * .4 + f2 * .35 + f3 * .25, .53, .60), '7f7971', .38)
    for c, w, q in ((1.12, .16, .30), (2.62, .20, .26)): mix(np.exp(-((z - c - .10 * (f1 - .5) * 2) / w) ** 2) * (.5 + .5 * f3), 'aeb0b2', q)         # (where wheels run it is polished)
    zn = np.where(x < 39.2, -.22, np.maximum(-1.18, -.82 - (x - 39.2) * .09))
    for z_, d in ((zn, 1), (4.34, -1)): mix(np.exp(-np.maximum(0, (z - z_) * d) / .13) * (.45 + .8 * f2), '5a544c', .60)
    a = nonlocal_[0]; im = np.clip(a, 0, 255).astype(np.uint8); sf = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(sf); c.scale(s, s); c.translate(-X0, -Z0); g = np.random.default_rng(7)
    def ln(P, w, q, al): c.set_line_width(w); c.set_line_join(C.LINE_JOIN_ROUND); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(*rgb(q), al); c.stroke()
    def rough(p, q, n, d): t = np.linspace(0, 1, n); p, q = np.array(p), np.array(q); u = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)); return [tuple(p + (q - p) * v + u * g.normal(0, d)) for v in t]
    for i in range(24): xx = 27.26 + .945 * i; v = g.uniform(-.5, .5); c.rectangle(xx, 1.53, .945, .50); c.set_source_rgba(*rgb('d0cac0' if v > 0 else '5a544c'), abs(v) * .30); c.fill()
    # the drain: two long joints, the slabs' cross joints (some open, dark), holes a hand's width either side of each
    for zz, al in ((1.525, .42), (2.035, .60)): [ln(rough((xx, zz), (min(xx + 1.3, 47.4), zz), 9, .006), g.uniform(.008, .018), '4a453e', al * g.uniform(.5, 1.2)) for xx in np.arange(27.05, 47.4, 1.3)]; ln(rough((27.05, zz + .014), (47.4, zz + .014), 160, .004), .010, 'c4beb4', .35)
    J = [29.15 + .945 * i for i in range(-2, 20)]
    for i, xx in enumerate(J):
        if xx < 47.3: b = 1 if i in (2, 5, 6, 9, 13) else 0; ln(rough((xx, 1.54), (xx + g.normal(0, .02), 2.02), 7, .006), .026 if b else .011, '2c2823' if b else '4c473f', .85 if b else .55)
        for o in (-.25, .25): h, l = xx + o + g.normal(0, .02), 1.78 + g.normal(0, .025); c.save(); c.translate(h, l); c.rotate(g.uniform(-.5, .5)); c.scale(g.uniform(.028, .042), g.uniform(.014, .022)); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*rgb('2e2a25'), g.uniform(.6, .9)); c.fill()
    # joints of the older cement on the south side, cracks, chips, small litter
    ln(rough((32.82, 2.05), (32.84, 3.6), 12, .010), .012, '55504a', .55); ln(rough((38.3, 2.05), (38.28, 4.3), 14, .010), .012, '55504a', .5); ln(rough((43.1, 2.05), (43.1, 4.2), 14, .010), .012, '55504a', .5)
    for _ in range(26):
        p = np.array([g.uniform(27.3, 47), g.uniform(-.2, 4.2)]); t = g.uniform(0, 6.3); Q = [p.copy()]
        for _ in range(int(g.integers(4, 12))): t += g.normal(0, .5); p = p + .09 * np.array([math.cos(t), math.sin(t)]); Q.append(p.copy())
        ln([tuple(q) for q in Q], g.uniform(.004, .009), '4a453e', g.uniform(.3, .65))
    for _ in range(420): c.arc(g.uniform(27, 47.4), g.uniform(-.4, 4.4), g.uniform(.004, .013), 0, 7); c.set_source_rgba(*rgb(g.choice(['57514a', '6a645c', 'c8c2b8', '3e3a34'])), g.uniform(.35, .8)); c.fill()
    for q, n in (('f0eeea', 13), ('c8482e', 5), ('b99a5a', 9), ('6a4a34', 12)):
        for _ in range(n): c.save(); c.translate(g.uniform(27.3, 47), g.choice([g.uniform(-.15, .7), g.uniform(.7, 4.1)])); c.rotate(g.uniform(0, 6.3)); c.rectangle(0, 0, g.uniform(.02, .07), g.uniform(.008, .028)); c.restore(); c.set_source_rgba(*rgb(q), .9); c.fill()
    o = np.frombuffer(sf.get_data(), np.uint8).reshape(H, sf.get_stride() // 4, 4)[:, :W].astype(np.float32); al = o[..., 3:] / 255; save('nenngo', im * (1 - al) + o[..., 2::-1] + grain(H, W, 9, 3.)[..., None], 72)
def sancu():
    """the yard's floor in the 1990s: pale cement, floated smooth, dusty, a little damp here and there, hair cracks; 6.4 x 6.4 m (the joints between its fields are laid on it as lines). As light as his class pictures show it beside the white posts"""
    N = 1024; f1, f2, f3, f4 = (fbm(N, N, c, q) for c, q in ((3, 51), (9, 52), (34, 53), (120, 54))); q = np.random.default_rng(8).normal(0, 1, (N, N)).astype(np.float32); B = lambda s: (lambda v: v / v.std())(cv2.GaussianBlur(np.pad(q, 16, mode='wrap'), (0, 0), s)[16:-16, 16:-16]); g1, g2 = B(.8), B(2.2); sm = lambda q, lo, hi: np.clip((q - lo) / (hi - lo), 0, 1)
    a = hx('b4ab9b')[None, None] * (.84 + .14 * f1 + .10 * f2 + .08 * f3 + .030 * g1 + .022 * g2)[..., None]
    def mix(a, m, c, t): return a * (1 - (m * t)[..., None]) + hx(c) * (m * t)[..., None]
    a = mix(a, sm(f2 * .6 + f3 * .4, .54, .66), 'cdc5b6', .55); a = mix(a, sm(f1 * .5 + f2 * .3 + f3 * .2, .56, .66), '8f8676', .42); a = mix(a, sm(f4 * .5 + f2 * .5, .60, .70), '7d7466', .30); a = mix(a, np.clip((-g2 - 2.) / .8, 0, 1), '6e665a', .55)
    s = C.ImageSurface(C.FORMAT_ARGB32, N, N); c = C.Context(s); g = np.random.default_rng(12); c.set_line_cap(C.LINE_CAP_ROUND)
    for _ in range(9):
        p = g.uniform(0, N, 2); t = g.uniform(0, 6.3); P = [p.copy()]
        for _ in range(int(g.integers(10, 30))): t += g.normal(0, .35); p = p + 13 * np.array([math.cos(t), math.sin(t)]); P.append(p.copy())
        for dx in (-N, 0, N):
            for dy in (-N, 0, N): c.move_to(P[0][0] + dx, P[0][1] + dy); [c.line_to(x + dx, y + dy) for x, y in P[1:]]; c.set_line_width(1.5); c.set_source_rgba(*rgb('5a5348'), .55); c.stroke()
    for _ in range(260): c.arc(*g.uniform(0, N, 2), g.uniform(.6, 1.8), 0, 7); c.set_source_rgba(*rgb(g.choice(['6a6256', '857c6e', 'd8d2c6'])), .7); c.fill()
    o = np.frombuffer(s.get_data(), np.uint8).reshape(N, s.get_stride() // 4, 4)[:, :N].astype(np.float32); al = o[..., 3:] / 255; save('sancu', a * (1 - al) + o[..., 2::-1], 76)
def stripes(name, P, H=64, seed=61, q=84):
    """a woven cloth of upright stripes: P = [(width in cm, colour), …], 4 px a cm"""
    W = int(round(sum(w for w, _ in P) * 4)); a = np.zeros((H, W, 3), np.float32); x = 0.
    for w, c in P: a[:, int(round(x * 4)):int(round((x + w) * 4))] = hx(c); x += w
    a = cv2.GaussianBlur(np.concatenate([a[:, -8:], a, a[:, :8]], 1), (3, 1), .6)[:, 8:-8]; y, x = np.mgrid[0:H, 0:W]; save(name, a * (.96 + .03 * ((x + y) % 2) + .05 * (fbm(256, 256, 9, seed)[:H, :W] if W <= 256 else fbm(512, 512, 9, seed)[:H, :W]))[..., None], q)
def batsoc(): stripes('batsoc', [(9.5, '3f8fd6'), (8.5, 'eceef0'), (9.5, 'ea9a98'), (8.5, 'eceef0')])                       # the striped sheet over the stall: blue, white, pink, white
def xanhsoc(): stripes('xanhsoc', [(15, '5b87c8'), (15, 'ebe5d6')], seed=63)                                       # the cloth over the way beside the café: blue, white
def socnau(): stripes('socnau', [(10, '594840'), (5, 'dcd4ca'), (13, '77645a'), (7, 'c4743a'), (10, '6a574c'), (5, 'dcd4ca'), (5, '3e322b'), (9, 'a39184')], seed=62)      # the snack bar's brown curtain
def cocngo():
    """a post at the mouth of the lane: limewash over grey plaster, come off in patches, a foot black with soot and splashes; 0.5 x 2.24 m"""
    W, H = 256, 1147; f = [fbm(1152, 1152, c, s_)[:H, :W] for c, s_ in ((5, 71), (18, 72), (60, 73))]; y = np.linspace(1, 0, H)[:, None] * 2.24; mix = lambda a, m, c, t: a * (1 - (m * t)[..., None]) + hx(c) * (m * t)[..., None]
    a = hx('e6e1d6')[None, None] * (.93 + .07 * f[0] + .05 * f[2])[..., None]; g = np.random.default_rng(9); st = cv2.GaussianBlur(np.repeat(g.normal(0, 1, (1, W)), H, 0).astype(np.float32), (0, 0), 2.); st = st / st.std() * (.4 + .6 * f[0]); a = mix(a, np.clip((st - .7) / 1.2, 0, 1), 'b9b1a2', .55)
    p = np.clip((f[1] * .65 + f[2] * .35 + .10 * np.clip(1.15 - y, 0, 1) - .640) / .03, 0, 1); a = mix(a, p, 'aaa296', .68); e = np.clip(p - cv2.erode(p.astype(np.float32), np.ones((3, 3))), 0, 1); a = mix(a, e, '857e73', .4)
    a = mix(a, np.clip((f[1] * .5 + f[0] * .5 - .55) / .1, 0, 1), 'c9b9a4', .35); k = np.clip((.52 - y + .30 * (f[1] - .5) + .22 * (f[0] - .5)) / .30, 0, 1); a = mix(a, k, '565049', .66); a = mix(a, np.clip((.10 - y) / .10, 0, 1), '6e675d', .7); a = mix(a, np.clip((y - 2.10) / .14, 0, 1), '9d968a', .5); save('cocngo', a, 80)
def tuongcu():
    """the long wall of the old house by the lane: limewash gone grey, dark runs of rain, patches off down to the cement, their edges in shadow, pits; 4 x 4 m, goes on over its edges"""
    N = 1024; f = [fbm(N, N, c, s_) for c, s_ in ((3, 81), (7, 82), (22, 83), (70, 84), (200, 85))]; q = lambda a: (a - a.min()) / (a.max() - a.min()); mix = lambda a, m, c, t: a * (1 - (m * t)[..., None]) + hx(c) * (m * t)[..., None]; sm = lambda q, lo, hi: np.clip((q - lo) / (hi - lo), 0, 1); g = np.random.default_rng(31)
    a = hx('dcd9d1')[None, None] * (.90 + .08 * f[1] + .05 * f[2] + .05 * f[4])[..., None]
    def runs(sx, L, seed):                                                       # upright runs: noise drawn out down the wall, thicker here and there
        n = np.random.default_rng(seed).normal(0, 1, (N, N)).astype(np.float32); n = np.pad(n, ((L, L), (32, 32)), mode='wrap'); n = cv2.blur(cv2.GaussianBlur(n, (0, 0), sx), (1, L)); n = n[L:-L, 32:-32]; return n / n.std()
    r1, r2, r3 = runs(3.2, 260, 91), runs(9., 340, 92), runs(26., 200, 93)
    a = mix(a, sm(f[0] * .6 + f[1] * .4, .47, .66), 'aeaaa1', .70); a = mix(a, sm(r3 * .45 + f[0] * 3.2 - 1.6, .1, 1.5), '8f8b83', .55); a = mix(a, sm(r2 * .8 + f[1] * 3.4 - 1.7, .5, 2.2), '6f6b63', .50); a = mix(a, sm(r1 * .8 + f[1] * 3.6 - 1.8, .9, 2.6), '5d5952', .34); a = mix(a, sm(f[2] * .6 + f[3] * .4, .56, .68), 'e9e6df', .50); a = mix(a, sm(f[1] * .3 + f[2] * .7, .58, .72), 'b09c84', .30)
    p = f[1] * .50 + f[2] * .36 + f[3] * .14; k = sm(p, np.quantile(p, .925), np.quantile(p, .940)); c_ = hx('aba395')[None, None] * (.78 + .22 * f[3] + .20 * f[4])[..., None]; a = a * (1 - (k * .72)[..., None]) + c_ * (k * .72)[..., None]
    d = np.roll(k, (3, 2), (0, 1)); a = mix(a, np.clip(d - k, 0, 1), 'f2efe8', .35); a = mix(a, np.clip(k - np.roll(k, (3, 1), (0, 1)), 0, 1), '5f5a52', .45)
    s = C.ImageSurface(C.FORMAT_ARGB32, N, N); c = C.Context(s); c.set_line_cap(C.LINE_CAP_ROUND)
    for _ in range(120): x, y, r = g.uniform(0, N), g.uniform(0, N), g.choice([1.2, 1.8, 2.6, 4.5], p=[.5, .3, .15, .05]); [(c.arc(x + dx, y + dy, r, 0, 7), c.set_source_rgba(*rgb('3f3b35'), .8), c.fill()) for dx in (-N, 0, N) for dy in (-N, 0, N)]
    for _ in range(7):
        P = [g.uniform(0, N, 2)]; t = g.uniform(1.2, 1.9)
        for _ in range(int(g.integers(12, 34))): t += g.normal(0, .3); P.append(P[-1] + 12 * np.array([math.cos(t), math.sin(t)]))
        for dx in (-N, 0, N):
            for dy in (-N, 0, N): c.move_to(P[0][0] + dx, P[0][1] + dy); [c.line_to(u + dx, v + dy) for u, v in P[1:]]; c.set_line_width(1.6); c.set_source_rgba(*rgb('55504a'), .7); c.stroke()
    o = np.frombuffer(s.get_data(), np.uint8).reshape(N, s.get_stride() // 4, 4)[:, :N].astype(np.float32); al = o[..., 3:] / 255; save('tuongcu', a * (1 - al) + o[..., 2::-1], 74)
if __name__ == '__main__': cuaxanh(); dado(); nenngo(); sancu(); batsoc(); xanhsoc(); socnau(); cocngo(); tuongcu()
