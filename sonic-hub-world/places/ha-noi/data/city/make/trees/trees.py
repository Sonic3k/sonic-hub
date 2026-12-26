"""python3 trees.py [kinds] → out/trees.json, trees.bin (the shapes), trees.webp (each from the side: its colours, cut out), trees-side.webp (the same: which way its light comes in); trees-leaves.webp is foliage.py's.
The city's trees, two or three of each kind, as they stand in June:
0 xà cừ 1 sấu 2 bàng 3 bằng lăng (purple in June) 4 phượng (red in June) 5 hoa sữa 6 sao đen 7 liễu 8 lộc vừng 9 cau vua 10 muồng, keo 11 đa, bồ đề 12 bàng lá nhỏ, newly planted, on its three stakes 13 cọ 14 tùng bách tán 15 muỗm, xoài 16 a slender crooked one (nhãn, vải, young sấu) 17 đại 18 cau
19 xà cừ that grew up in a row, four metres from the next (Kim Mã's lawn, 4/2017): a trunk of forty to seventy centimetres, bare to the third floor, a narrow crown
20 sấu a hundred years old, as they stand at both kerbs of Phan Đình Phùng (1/2017, 6/2022): a stout, knotted foot, three or four long crooked limbs thrown up and out over the roadway, and only above the second floor the leaves, in clouds with sky between them
(0 to 14: the numbers data/city/make/drawn.py and the squares know them by)"""
import sys, os, json, gzip, struct, time, math, numpy as np, cv2, numba as nb; from PIL import Image
from shape import Tree, boughs, shade, path, unit, lin, ROUGH, SMOOTH, SPRAY, MASS, CELL, TAU
KINDS, PXM, SIDE, COUNT = 21, 23, (2048, 2048), {0: 3, 1: 3, 3: 3, 4: 3, 17: 1, 18: 1, 19: 3, 20: 4}          # (COUNT: how many of a kind, where it is not two: more of those that stand in rows)
# the barks (barks.py → world/city/trees-bark.webp, sixteen of them, four a row): which of them a kind wears, and what its wood was tinted before it had one: that tint gives way to the bark's own colour, dulled by the street's dust; the page lays the bark's grain over it
BARK = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 1, 10, 4, 9, 0, 1); WAS = '#a09a90 #908880 #8d8070 #c2ab8c #a59a8a #a39a8a #928a80 #8d7f6c #9a8c78 #c9c2b2 #9b8b76 #857a6b #8a8172 #857a66 #6f655b #827a70 #8a8278 #a89d8d #a9a58d #a09a90 #908880'.split()
def greys():
    im = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../world/city/trees-bark.webp')).convert('RGB')).astype(np.float32) / 255; c = np.where(im <= .04045, im / 12.92, ((im + .055) / 1.055) ** 2.4); s = im.shape[0] // 4; return [c[q // 4 * s + 8:(q // 4 + 1) * s - 8, q % 4 * s + 8:(q % 4 + 1) * s - 8].reshape(-1, 3).mean(0) for q in range(16)]
def dome(g, c, r, h, n, f=.62, low=-.42, wild=.16, flat=.78, big=1.):
    """n lumps over a crown: [(middle, radii)…]. f: how far out their middles lie; low: how far down the crown they go"""
    i = np.arange(n) + .5; y = 1 - (1 - low) * i / n; a = i * 2.39996 + g.uniform(0, TAU); q = np.sqrt(np.maximum(0, 1 - y * y)); d = np.stack([np.cos(a) * q, y, np.sin(a) * q], 1); d += g.normal(0, wild, (n, 3)); k = np.array([r, h, r]); s = math.sqrt(4 * math.pi * f * f * (1 - low) / 2 / n) * .80 * big; o = []
    for v in d: u = g.uniform(.80, 1.22); o.append((np.asarray(c) + v * f * k, np.array([r * s * u, h * s * u * flat * (r / h) ** .35, r * s * u])))
    return o
def crown(t, c, r, h, n, size, kind, tint, top, r0, bark, m=4, under=.22, cards=24, f=.62, low=-.42, wild=.16, flat=.78, big=1., core=.74, wob=.05, rise=.5, sides=(7, 5), bloom=None, tilt=(.3, 1.2), leader=None, lay=ROUGH):
    g = t.g; L = dome(g, c, r, h, n, f, low, wild, flat, big); wood = lin(bark)
    if leader is not None:                                            # one stem up through it, boughs off it on every side
        P = path([top - [0, .4, 0], (top + leader) / 2 + g.normal(0, .12, 3), leader], 8, .05, g); R = np.linspace(r0, r0 * .16, 8); t.tube(P, R, sides[0], lay, wood)
        for q, _ in L:
            y = q[1] - np.hypot(*(q - c)[[0, 2]]) * .45; j = int(np.clip(np.searchsorted(P[:, 1], y), 1, 6)); s = P[j]; d = q - s; l = np.linalg.norm(d); k = max(3, int(l / .9) + 1); t.tube(path([s, s + d * [.55, .42, .55] + g.normal(0, .06 * l, 3), q], k), np.linspace(min(R[j] * .6, .03 + .03 * l), .02, k), sides[1], lay, wood, fine=True)
    else: boughs(t, top, r0, L, m, lay, wood, wob, rise, sides)
    mid = np.asarray(c, float) - [0, h * .15, 0]
    for q, e in L: t.lump(q, e, cards, size, kind, tint, mid, -.35 if q[1] > c[1] - h * .2 else -.75, core, tilt=tilt, under=under)
    if bloom:                                                         # (flowers: on the crown's top and outside)
        col, k, z = bloom; P = np.concatenate([q + unit(g.normal(0, 1, (k, 3)) * [1, .8, 1] + [0, .75, 0] + unit(q - mid) * .7) * e * 1.06 for q, e in L]); t.sprays(P, unit(P - mid), z, 'blossom', col, mid, (.2, 1.), .10, .03)
    return L
def frond(t, base, a, L, rise, drop, w, tint, n=6, V=.42):
    """a palm's leaf, as a strip folded along its rib: up and out, and over"""
    s = np.linspace(0, 1, n + 1); out = np.array([math.cos(a), 0, math.sin(a)]); x = L * (s - .18 * s ** 2.2); y = L * (rise * s - drop * s ** 2.1); P = base + out * x[:, None] + np.array([0, 1, 0]) * y[:, None]; side = np.array([-math.sin(a), 0, math.cos(a)]); d = unit(np.gradient(P, axis=0)); up = unit(np.cross(side, d)); up = np.where(up[:, 1:2] < 0, -up, up); k = np.sin(np.clip(s * .92 + .06, 0, 1) * math.pi) ** .5
    for sg in (-1, 1): E = P + side * sg * w * k[:, None] * math.cos(V) - up * w * k[:, None] * math.sin(V); X = np.concatenate([P, E]); N = np.concatenate([up, unit(up + side * sg * .6)]); U = np.concatenate([np.stack([s * .5, np.full(n + 1, .625)], 1), np.stack([s * .5, .625 + sg * .125 * np.ones(n + 1)], 1)]); q = np.arange(n); T = np.concatenate([np.stack([q, q + 1, q + n + 1], 1), np.stack([q + 1, q + n + 2, q + n + 1], 1)]); t.bits.append(((P + E) / 2, .5 * L * w * .7)); t.add(X, N, U, lin(tint) * t.g.uniform(.85, 1.15), SPRAY, T)
def make(kind, v):
    t = Tree(kind * 100 + v + 7); g = t.g; lean = lambda s: np.array([g.normal(0, s), 0, g.normal(0, s)])
    def stem(h, r, bark, lay, off=.25, bend=.12, **q): top = np.array([0, h, 0.]) + lean(off); return t.trunk([(0, 0, 0), top * [.25, .38, .25] + lean(bend), top * [.62, .72, .62] + lean(bend), top], r, lay, lin(bark), **q)
    if kind == 19: top, r = stem(6.6 + v * .75, .235, '#a09a90', ROUGH, .45, .16, n=10, foot=1.7, roots=4, lobe=.10, end=.80, rough=.015); crown(t, top + lean(.5) + [0, 5.2, 0], 4.5, 6.3, 16, 1.6, 'fine', '#d2dfba', top, r, '#a09a90', 4 + v % 2, cards=30, low=-.70, wild=.24, rise=.75, core=.66)
    elif kind == 20:                                                 # (a sấu of a century: no two alike, so there are four)
        top, r = stem((3.6, 4.5, 3.1, 5.2)[v], (.36, .33, .40, .32)[v], '#908880', ROUGH, .55, .22, n=12, foot=2.35, roots=6, lobe=.21, end=.84, rough=.03, wob=.04); c = top + lean(1.1) + [0, (7.9, 7.7, 7.5, 7.4)[v], 0]
        L = dome(g, c, (7.5, 7.1, 7.9, 6.7)[v], 4.7, 29, .72, -.40, .25, .60, .76); boughs(t, top, r, L, (4, 4, 5, 3)[v], ROUGH, lin('#908880'), .13, .62, (7, 4), taper=.26, first=.78, dip=.38, fork=(.6, 2.4)); mid = c - [0, 1.2, 0]
        for q, e in L: t.lump(q, e, 22, 1.46, 'fine', '#e0e8ae', mid, -.30 if q[1] > c[1] else -.60, .52, tilt=(.25, 1.15), under=.24, ball=(6, 2))
    elif kind == 0: top, r = stem(4.9 + (v % 3) * .45, .43, '#a09a90', ROUGH, .45, .10, n=12, foot=1.9, roots=4, lobe=.13, end=.86, rough=.015); crown(t, top + lean(.7) + [0, 5.3, 0], 7.3, 6.4, 18, 1.75, 'fine', '#d2dfba', top, r, '#a09a90', 4, cards=36, low=-.62, wild=.20, rise=.55)
    elif kind == 1: top, r = stem(3.7 + v * .4, .29, '#908880', ROUGH, .35, .10, n=11, foot=1.75, roots=4, lobe=.12); crown(t, top + lean(.5) + [0, 4.3, 0], 3.95, 5.1, 14, 1.35, 'fine', '#c6d5b0', top, r, '#908880', 4, cards=37, low=-.64, wild=.24, rise=.6)
    elif kind == 2:                                                  # storeys of level boughs, big leaves lying open to the sky
        c = lin('#8d8070'); h = 9.6; P = path([(0, 0, 0), lean(.10) + [0, 3.4, 0], lean(.14) + [0, 6.6, 0], lean(.18) + [0, h, 0]], 12); top, r = t.trunk(P, .19, ROUGH, c, n=9, foot=1.6, roots=3, lobe=.08, end=.30); mid = np.array([0, 5.5, 0.])
        for j, (y, R) in enumerate(((3.3, 3.3), (4.8, 3.6), (6.3, 3.1), (7.8, 2.4), (9.1, 1.4))):
            m = (6, 6, 5, 4, 3)[j]
            for i in range(m):
                a = i / m * TAU + j * .5 + g.uniform(-.25, .25); q = R * g.uniform(.82, 1.08); s = np.array([np.interp(y - .3, P[:, 1], P[:, 0]), y - .3, np.interp(y - .3, P[:, 1], P[:, 2])]); e = np.array([math.cos(a) * q, y + .28 + g.normal(0, .14), math.sin(a) * q]); t.tube(path([s, s + (e - s) * [.5, .75, .5], e], 5, .05, g), np.linspace(.062, .02, 5), 5, ROUGH, c)
                for f, z in ((.92, 1.), (.52, .82)):
                    if j > 2 and f < .6: continue
                    o = s + (e - s) * [f, 1, f] + [0, .10, 0]; t.lump(o + lean(.15), np.array([.98, .34, .98]) * z * (1 if j < 3 else .85), 9, 1.6, 'broad', '#dfe3c4', mid, -.1, .70, tilt=(.05, .75), under=.15, ball=(6, 1))
    elif kind == 3: top, r = stem(1.9 + v * .25, .095, '#c2ab8c', SMOOTH, .14, .06, n=8, foot=1.45, lobe=.10, rough=.03); crown(t, top + [0, 2.35, 0], 2.25, 2.35, 9, 1.12, 'broad', '#d8dfc4', top, r, '#c2ab8c', 4, cards=25, under=.40, rise=.8, sides=(5, 4), bloom=('#c795d4', 14, .50), core=.60, lay=SMOOTH)
    elif kind == 4: top, r = stem(2.7 + v * .3, .21, '#a59a8a', SMOOTH, .35, .12, n=9, foot=1.7, lobe=.12); crown(t, top + [0, 3.1, 0], 5.9, 2.5, 15, 1.35, 'fine', '#e2e8bc', top, r, '#a59a8a', 5, cards=22, f=.68, low=-.12, flat=.62, core=.66, wild=.2, rise=.75, bloom=('#ff3a1c', 13, .80), lay=SMOOTH, tilt=(.15, 1.0))
    elif kind == 5: top, r = stem(3.3 + v * .5, .19, '#a39a8a', ROUGH, .16, .06, n=9, foot=1.5, lobe=.10, end=.86); crown(t, top + [0, 4.6, 0], 3.1, 4.8, 15, 1.4, 'long', '#ced7c0', top, r, '#a39a8a', cards=20, low=-.72, leader=top + [.1, 8.2, 0], sides=(7, 4))
    elif kind == 6: top, r = stem(8.2 + v * .8, .31, '#928a80', ROUGH, .30, .08, n=11, foot=1.45, lobe=.07, end=.80); crown(t, top + [0, 5.2, 0], 3.7, 5.4, 15, 1.7, 'heart', '#c5cdb4', top, r, '#928a80', cards=22, low=-.62, leader=top + [.1, 9.2, .1], sides=(8, 4))
    elif kind == 7:                                                  # a willow: curtains round a leaning trunk
        top, r = stem(3.1, .19, '#8d7f6c', ROUGH, .45, .16, n=9, foot=1.6, lobe=.12, rough=.03); c = top + [0, 2.6, 0]; L = dome(g, c, 2.5, 1.7, 8, .6, .05); boughs(t, top, r, L, 4, ROUGH, lin('#8d7f6c'), .06, .8, (6, 4))
        for q, e in L: t.lump(q, e * [1, .8, 1], 9, 1.1, 'strand', '#e6ebbe', c, .1, .62)
        for i in range(74):
            a = g.uniform(0, TAU); q = 2.9 * math.sqrt(g.uniform(.12, 1.)); y1 = c[1] + 1.35 - .30 * q ** 1.6 + g.normal(0, .42); n = int(np.clip(g.uniform(1.2, 1.4 + q * 1.35), 1, 5)); d = np.array([math.cos(a), 0, math.sin(a)])
            for j in range(n):
                y = y1 - j * 1.02 - .5
                if y > .9: t.sprays([c * [1, 0, 1] + d * (q + .05 * j) + [0, y, 0]], [d + [0, .15, 0]], 1.18, 'strand', '#e6ebbe', c - [0, 1, 0], (.0, .5), .12, .08, up=(0, -1, 0))
    elif kind == 8:                                                  # lộc vừng: two or three crooked stems from one foot
        tops = [t.trunk([(math.cos(i * 2.2 + v) * .10, 0, math.sin(i * 2.2 + v) * .10), np.array([math.cos(i * 2.2 + v) * .42, 1.0, math.sin(i * 2.2 + v) * .42]) + lean(.12), np.array([math.cos(i * 2.2 + v) * .62, 2.1, math.sin(i * 2.2 + v) * .62]) + lean(.16)], (.17, .13, .10)[i], ROUGH, lin('#9a8c78'), n=8, foot=1.6, lobe=.14, rough=.05, wob=.05) for i in range(2 + v)]; c = np.array([0, 4.5, 0.]); L = dome(g, c, 2.95, 2.1, 11, .62, -.25)
        for i, (top, r) in enumerate(tops): Q = [q for q in L if np.argmin([np.linalg.norm((q[0] - w[0])[[0, 2]]) for w in tops]) == i]; Q and boughs(t, top, r, Q, 2, ROUGH, lin('#9a8c78'), .08, .6, (6, 4))
        for q, e in L: t.lump(q, e, 25, 1.35, 'broad', '#d4dcbc', c, -.4, .72, under=.36)
        P = np.concatenate([q + unit(g.normal(0, 1, (3, 3)) * [1, .3, 1]) * e * [.9, 0, .9] - [0, e[1] * .95, 0] for q, e in L]); t.sprays(P, unit(P - c) * [1, 0, 1], .62, 'strand', np.array([.42, .040, .05]) * 3, c, (0, .3), .1, 0, up=(0, -1, 0))
    elif kind == 9:                                                  # a royal palm: a pale column, a green neck, the fronds
        h = 7.4 + v * .6; P = path([(0, 0, 0), (.05, h * .5, .03), (.08, h, .02)], 10); R = np.interp(P[:, 1], [0, .5, h * .45, h], [.27, .20, .215, .13]); t.tube(P, R, 11, SMOOTH, lin('#c9c2b2')); q = P[-1]; t.tube(path([q - [0, .05, 0], q + [0, .6, 0], q + [0, 1.25, 0]], 5), [.135, .16, .15, .11, .05], 9, SMOOTH, lin('#8fae5a'))
        for i in range(16): u = i / 15; frond(t, q + [0, 1.05, 0], i * 2.39996, 3.0 * g.uniform(.9, 1.06), 1.15 - 1.25 * u, .80 + .18 * u, .46, '#d6dfbe')
    elif kind == 10: top, r = stem(3.0 + v * .4, .15, '#9b8b76', ROUGH, .35, .12, n=8, foot=1.5, lobe=.10); crown(t, top + lean(.4) + [0, 2.8, 0], 4.0, 3.0, 13, 1.4, 'fine', '#e4e8c0', top, r, '#9b8b76', 4, cards=22, f=.66, low=-.38, flat=.66, core=.60, wild=.22, rise=.7)
    elif kind == 11:                                                 # a banyan: a bundle of stems grown into one, roots hanging from the boughs
        top, r = stem(2.9 + v * .5, .66, '#857a6b', SMOOTH, .30, .10, n=14, foot=1.8, roots=5, lobe=.24, end=.92, rough=.05); c = top + [0, 6.0, 0]; L = crown(t, c - [0, .9, 0], 8.1, 6.4, 20, 2.05, 'heart', '#ced7bc', top, r, '#857a6b', 6, cards=27, low=-.55, wild=.20, rise=.4, wob=.06, lay=SMOOTH, sides=(8, 5))
        for i in range(7): a = i * .9 + g.uniform(0, .5); q = g.uniform(.55, .85); t.tube(path([(math.cos(a) * q * 1.35, 0, math.sin(a) * q * 1.35), (math.cos(a) * q, 1.3, math.sin(a) * q), (math.cos(a) * q * .62, top[1] + .2, math.sin(a) * q * .62), (math.cos(a) * q * 1.5, top[1] + 2.6, math.sin(a) * q * 1.5)], 7, .04, g), g.uniform(.05, .13) * np.array([1.5, 1, .9, .85, .85, .9, 1]), 5, SMOOTH, lin('#8a7d6c'))
        for i in range(14): a = g.uniform(0, TAU); q = g.uniform(1.4, 4.8); y = 5.4 + q * .35; t.tube(path([(math.cos(a) * q, y + .6, math.sin(a) * q), (math.cos(a) * q * 1.02, y - 1.2, math.sin(a) * q * 1.02), (math.cos(a) * q, y - g.uniform(1.6, 3.6), math.sin(a) * q)], 4, .05, g), [.026, .020, .016, .008], 3, SMOOTH, lin('#7d6f5e'))
    elif kind == 15: top, r = stem(2.3 + v * .5, .40, '#827a70', ROUGH, .30, .12, n=12, foot=1.7, roots=5, lobe=.15, end=.92, rough=.03, wob=.025); crown(t, top + lean(.7) + [0, 4.3, 0], 5.7, 5.0, 17, 1.5, 'long', '#c0cbb4', top, r, '#827a70', 5, cards=34, low=-.60, wild=.22, rise=.35, wob=.09, sides=(8, 5))
    elif kind == 16: top, r = stem(3.3 + v * .5, .165, '#8a8278', ROUGH, 1.0, .42, n=9, foot=1.7, roots=3, lobe=.14, rough=.05, wob=.06); crown(t, top + lean(.5) + [0, 2.7, 0], 3.0, 3.0, 12, 1.2, 'fine', '#bccaa6', top, r, '#8a8278', 3, cards=28, under=.30, low=-.50, wild=.26, rise=.45, wob=.11, sides=(6, 4))
    elif kind == 17:                                                 # frangipani: thick bare arms that part in twos and threes, a tuft at each end
        top, r = stem(1.05, .15, '#a89d8d', SMOOTH, .10, .10, n=8, foot=1.4, lobe=.08, rough=.05); c = lin('#a89d8d'); heart = np.array([0, 2.6, 0.]); tips = []
        def arm(p, d, r, l, k):
            q = p + unit(d) * l; m = p + unit(d * [1.15, .7, 1.15]) * l * .5; t.tube(path([p, m, q], 3), [r, r * .80, r * .84], 6 if k < 1 else 5 if k < 2 else 4, SMOOTH, c)
            if k == 3 or (k == 2 and g.random() < .25): tips.append((q, d)); return
            a = g.uniform(0, TAU); m = 3 if g.random() < .45 else 2
            for i in range(m): w = a + i / m * TAU + g.uniform(-.3, .3); arm(q, unit(d * .75 + np.array([math.cos(w) * .75, .42, math.sin(w) * .75])), r * .74, l * g.uniform(.74, .95), k + 1)
        a = g.uniform(0, TAU)
        for i in range(3): w = a + i / 3 * TAU; arm(top - [0, .06, 0], unit(np.array([math.cos(w) * .8, .85, math.sin(w) * .8])), r * .74, g.uniform(.75, .95), 0)
        P = np.array([q for q, _ in tips]); D = unit(np.array([d for _, d in tips]) + [0, .7, 0])
        for z, w in ((.80, .15), (.66, .5)): t.sprays(P + D * .10, D, z, 'long', '#dbe2c6', heart, (0, w), .12, .10)
        j = g.random(len(P)) < .4; t.sprays(P[j] + D[j] * .17, D[j], .30, 'blossom', '#f3efe0', heart, (0, .5), .05, .02)
    elif kind == 12:                                                 # a bàng of the small-leaved sort, a year or two in the ground: a thin stem, level tiers with much air between them, three stakes tied to it
        h = 7.6; c = lin('#8a8172'); P = path([(0, 0, 0), lean(.05) + [0, h * .5, 0], lean(.10) + [0, h * .98, 0]], 9); t.trunk(P, .060, SMOOTH, c, n=6, foot=1.3, roots=3, lobe=.04, end=.30); mid = np.array([0, 4., 0.]); a0 = g.uniform(0, TAU)
        for j, (y, R) in enumerate(((3.3, 1.45), (4.4, 1.32), (5.4, 1.10), (6.3, .84), (7.1, .56))):
            m = (6, 6, 5, 5, 4)[j]
            for i in range(m):
                a = a0 + j * .8 + i / m * TAU + g.uniform(-.2, .2); q = R * g.uniform(.78, 1.08); d = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([np.interp(y, P[:, 1], P[:, 0]), y, np.interp(y, P[:, 1], P[:, 2])]); e = s + d * q + [0, q * .16, 0]; t.tube(path([s, s + (e - s) * [.5, .3, .5], e], 3), [.018, .012, .006], 3, SMOOTH, c, fine=j > 2)
                for f in ((.45, .78, 1.02) if j < 3 else (.55, 1.)): t.sprays([s + (e - s) * f + [0, .05, 0]], [d * .25 + [0, 1, 0]], .72 if j < 3 else .58, 'broad', '#dcebb8', mid, (0, .30), .12, .05)
        for i in range(3): a = a0 + i / 3 * TAU; d = np.array([math.cos(a), 0, math.sin(a)]); t.tube(np.array([d * .95, d * .50 + [0, .98, 0], d * .08 + [0, 1.95, 0]]), [.034, .032, .028], 4, SMOOTH, lin('#c4a87c'))
    elif kind == 13:                                                 # a fan palm: a rough stem with the stumps of old stalks under its head, leaves like fans whose folds part toward their tips and hang there
        h = (4.7, 5.9)[v]; top = np.array([g.normal(0, .12), h - 1.25, g.normal(0, .12)]); c = lin('#857a66'); t.tube(path([(0, 0, 0), top * .5 + [g.normal(0, .05), 0, 0], top], 8), np.interp(np.arange(8), [0, 1, 7], [.18, .14, .125]), 8, ROUGH, c)
        for i in range(10): a = i * 2.39996; q = np.array([math.cos(a), 0, math.sin(a)]); y = -.95 + i * .085; t.tube([top + [0, y, 0] + q * .08, top + [0, y + .26, 0] + q * .21], [.036, .018], 3, SMOOTH, lin('#7d6a4c'))
        n = 30
        for i in range(n):
            f = i / (n - 1); a = i * 2.39996 + g.normal(0, .12); el = 1.38 - 1.95 * f ** 1.12 + g.normal(0, .07); d = np.array([math.cos(el) * math.cos(a), math.sin(el), math.cos(el) * math.sin(a)]); L = g.uniform(.95, 1.25) * (.82 if f < .12 else 1); p0 = top + [0, -.12 - .35 * f, 0]; p1 = p0 + d * L - [0, .10 * math.cos(el) * L, 0]; t.tube([p0, (p0 + p1) / 2 + [0, .05, 0], p1], [.014, .012, .010], 3, SMOOTH, lin('#8f9a5a'), fine=True)
            ax = unit(d - [0, .42 * math.cos(el) + .10, 0]); sd = unit(np.cross(ax, [0, 1., 0]) + 1e-6); up = unit(np.cross(sd, ax)); up = up if up[1] > 0 else -up; R = g.uniform(.74, .94) * (.78 if f < .12 else 1); m = 11; span = 2.05 if f > .12 else 1.1; old = f > .9 and g.random() < .6; col = lin('#c9b27c' if old else '#a2cf62') * g.uniform(.72, 1.12) * .62; t.bits.append((np.array([p1 + ax * R * .5]), R * R * .8))
            for s in range(m):
                th = -span + 2 * span * (s + .5) / m; e = ax * math.cos(th) + sd * math.sin(th); w = math.tan(span / m) * 1.10; cr = np.cross(up, e); fold = up * (.10 if s % 2 else -.10); drop = np.array([0, -1., 0]) * R * (.30 + .22 * f) * (.75 + .25 * abs(math.sin(th))); X = []; U = []
                for q, wd in ((0., .22), (.52, 1.), (1., .40)): o = p1 + e * R * q + drop * max(0., q - .42) ** 1.6 * 1.7 + fold * R * .10 * q; hw = max(.010, R * .5 * w) * wd; X += [o - cr * hw, o + cr * hw]; U += [(.78 + .10 * q, .60 + .05 * (s % 3)), (.78 + .10 * q, .62 + .05 * (s % 3))]
                t.add(np.array(X), np.tile(unit(up + .9 * e * (.15 + .3 * f) + fold * 2), (6, 1)), U, col, SPRAY, [[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4]])
    elif kind == 14:                                                 # the pine of tiers that stands in yards: a stem like a mast, five or six level boughs to a tier, each a flat feather that turns up at its end; air between them
        h = (11.6, 9.2)[v]; c = lin('#6f655b'); P = path([(0, 0, 0), lean(.05) + [0, h * .5, 0], lean(.10) + [0, h * .985, 0]], 10); t.trunk(P, (.120, .100)[v], ROUGH, c, n=8, foot=1.4, lobe=.05, end=.14); y = (1.9, 1.5)[v]; a = g.uniform(0, TAU); n = 0
        while y < h * .965:
            u = y / h; R = (2.15, 1.75)[v] * (1 - u) ** .72 * (.80 + .20 * min(1, (u - .1) / .14)) + .14; m = 6 if u < .7 else 5; s = np.array([np.interp(y, P[:, 1], P[:, 0]), y, np.interp(y, P[:, 1], P[:, 2])])
            for i in range(m): w = a + n * .5 + i / m * TAU + g.normal(0, .07); L = R * g.uniform(.84, 1.08); frond(t, s, w, L * 1.18, -.10, -.22, L * .30 + .05, '#8fae92', 3 if L > .8 else 2, .10)
            y += (.80 - .34 * u) * g.uniform(.9, 1.1); n += 1
    else:                                                            # an areca: a thin ringed pole
        h = 6.6 + v * .9; P = path([(0, 0, 0), lean(.10) + [0, h * .5, 0], lean(.16) + [0, h, 0]], 9); t.tube(P, np.interp(P[:, 1], [0, .3, h], [.095, .070, .055]), 7, SMOOTH, lin('#a9a58d')); q = P[-1]; t.tube(path([q, q + [0, .45, 0], q + [0, .9, 0]], 4), [.06, .078, .07, .035], 7, SMOOTH, lin('#86a653'))
        for i in range(9): u = i / 8; frond(t, q + [0, .78, 0], i * 2.39996, 1.55 * g.uniform(.9, 1.08), 1.25 - 1.2 * u, .85 + .15 * u, .34, '#d2dcba', 5)
    return t
# ── from the side
@nb.njit(fastmath=True, cache=True)
def draw(X, U, K, C, V, T, A, W, H, sx, x0, y1, cut, tile):
    """triangles seen from +z, level: z-buffer, the sheet's own holes. A: the sheet, already as coarse as it will be seen"""
    Z = np.full((H, W), -1e9, np.float32); O = np.zeros((H, W, 8), np.float32); AH, AW = A.shape[0], A.shape[1]
    for t in range(len(T)):
        a, b, c = T[t]; ax, ay = (X[a, 0] - x0) * sx, (y1 - X[a, 1]) * sx; bx, by = (X[b, 0] - x0) * sx, (y1 - X[b, 1]) * sx; cx, cy = (X[c, 0] - x0) * sx, (y1 - X[c, 1]) * sx; d = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if abs(d) < 1e-6: continue
        i0, i1 = max(0, int(min(ax, bx, cx) - .5)), min(W - 1, int(max(ax, bx, cx) + .5)); j0, j1 = max(0, int(min(ay, by, cy) - .5)), min(H - 1, int(max(ay, by, cy) + .5)); k = K[a]
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                px, py = i + .5, j + .5; w1 = ((px - ax) * (cy - ay) - (py - ay) * (cx - ax)) / d; w2 = ((bx - ax) * (py - ay) - (by - ay) * (px - ax)) / d; w0 = 1 - w1 - w2
                if w0 < 0 or w1 < 0 or w2 < 0: continue
                z = w0 * X[a, 2] + w1 * X[b, 2] + w2 * X[c, 2]
                if z <= Z[j, i]: continue
                if k == 4: x = w0 * X[a, 0] + w1 * X[b, 0] + w2 * X[c, 0]; y = w0 * X[a, 1] + w1 * X[b, 1] + w2 * X[c, 1]; u = .25 + .25 * ((x / tile) % 1.); v = .75 + .25 * ((-y / tile) % 1.)
                else:
                    u = w0 * U[a, 0] + w1 * U[b, 0] + w2 * U[c, 0]; v = w0 * U[a, 1] + w1 * U[b, 1] + w2 * U[c, 1]
                    if k != 1: u = (.5 if k == 0 else .75) + .25 * (u % 1.); v = .5 + .5 * ((-v) % 1.)
                q, r = min(AW - 1, int(u * AW)), min(AH - 1, int(v * AH))
                if A[r, q, 3] < cut: continue
                Z[j, i] = z
                for e in range(3): O[j, i, e] = A[r, q, e] * (w0 * C[a, e] + w1 * C[b, e] + w2 * C[c, e])
                for e in range(3): O[j, i, 3 + e] = w0 * V[a, 1 + e] + w1 * V[b, 1 + e] + w2 * V[c, 1 + e]
                O[j, i, 6] = w0 * V[a, 0] + w1 * V[b, 0] + w2 * V[c, 0]; O[j, i, 7] = 1.
    return O
def side(m, V, A, ss=3, PXM=PXM):
    """→ (colours, the way the light comes, how much of each point is covered), metres wide, height of its foot"""
    X = m['P']; R = float(np.abs(X[:, 0]).max()) * 1.01; h = float(X[:, 1].max()) * 1.005; W, H = int(math.ceil(2 * R * PXM)), int(math.ceil((h + .15) * PXM)); O = draw(X.astype(np.float32), m['U'].astype(np.float32), m['K'], m['C'].astype(np.float32), V.astype(np.float32), m['T'], A, W * ss, H * ss, float(PXM * ss), -W / 2 / PXM, H / PXM - .15, .34, 1.5); O = cv2.resize(O, (W, H), interpolation=cv2.INTER_AREA) if ss > 1 else O; a = O[..., 7:]; q = np.where(a > .01, O[..., :7] / np.maximum(a, .01), 0); return q[..., :3], q[..., 3:7], a[..., 0], W / PXM, -.15
def grow(rgb, a, ks=(5, 15, 41)):
    m = (a > .02).astype(np.float32); o = np.where(m[..., None] > 0, rgb, 0).astype(np.float32); done = m.copy()
    for k in ks: w = cv2.GaussianBlur(m, (0, 0), k / 3); q = cv2.GaussianBlur(rgb.astype(np.float32) * m[..., None], (0, 0), k / 3) / np.maximum(w, 1e-4)[..., None]; f = (done < .5) & (w > 1e-3); o[f] = q[f]; done[f] = 1
    return o
def pack(sizes, W, H, gap=6):
    """shelves, the tallest first, each on the first shelf that still has room at its end → where each stands"""
    at = [None] * len(sizes); S = []                                  # (a shelf: where it begins, how tall it is, how much of it is taken)
    for i in sorted(range(len(sizes)), key=lambda i: -sizes[i][1]):
        w, h = sizes[i][0] + gap, sizes[i][1] + gap; s = next((s for s in S if s[2] + w <= W and h <= s[1]), None)
        if s is None: s = [S[-1][0] + S[-1][1] if S else 0, h, 0]; S.append(s)
        at[i] = (s[2] + gap // 2, s[0] + gap // 2); s[2] += w
    assert S[-1][0] + S[-1][1] <= H, ('the sheet is too small', S[-1][0] + S[-1][1]); return at
enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055)
def sheet4():
    """the sheet of leaves four times coarser, in light, not in what the eye sees"""
    im = np.asarray(Image.open('out/trees-leaves.png')).astype(np.float32) / 255; c = np.where(im[..., :3] <= .04045, im[..., :3] / 12.92, ((im[..., :3] + .055) / 1.055) ** 2.4) * im[..., 3:]; q = np.dstack([cv2.resize(c, (512, 512), interpolation=cv2.INTER_AREA), cv2.resize(im[..., 3], (512, 512), interpolation=cv2.INTER_AREA)]); q[..., :3] /= np.maximum(q[..., 3:], .02); return q.astype(np.float32)
def main():
    t0 = time.time(); only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(KINDS); A = sheet4(); grey = greys(); own_ = [grey[b] * .30 + grey[b].mean() * .06 if k in (3, 4, 5, 9, 11, 12, 13, 17, 18) else grey[b] * .16 + grey[b].mean() * .08 for k, b in enumerate(BARK)]      # (under their own crowns wood is dark: his pictures of Kim Mã, 11/2010, have a khaya's at a seventh of the asphalt's light, a pale kind's at a quarter)
    mean = [(A[256:, a:a + 128, :3] * 1.).reshape(-1, 3).mean(0) for a in (256, 384)]; B = dict(pos=[], nor=[], uv=[], col=[], vis=[], idx=[], mid=[], lay=[], hue=[], see=[]); info, pics, fit = [], [], []; vb = ib = cb = 0
    for kd in only:
        for v in range(COUNT.get(kd, 2)):
            t = make(kd, v); m = t.done(); w = np.isin(m['K'], (ROUGH, SMOOTH)) & (np.abs(m['C'] - lin(WAS[kd])).max(1) < 1e-6); m['C'][w] = own_[kd]; sky, V = shade(t, m); K, P = m['K'], m['P']; c0 = np.concatenate([n0 + 4 * np.arange(len(p)) for n0, p, *_ in t.cards]) if t.cards else np.zeros(0, int); q = c0[:, None] + np.arange(4); sky[q] = sky[q].mean(1, keepdims=True); V[q] = V[q].mean(1, keepdims=True)      # (a card of leaves has one light)
            o = np.argsort(np.where(np.isin(m['T'][:, 0] , q), 1, 0), kind='stable'); T = m['T'][o]; top = float(P[:, 1].max()); R = float(np.percentile(np.hypot(P[:, 0], P[:, 2]), 99)); fit.append(np.c_[np.ones(len(V)), V[:, 0], V[:, 2], np.linalg.norm(V[:, 1:], axis=1), sky][K != MASS]); C1 = m['C'].copy(); [C1.__setitem__(m['K'] == k, C1[m['K'] == k] / q) for k, q in ((ROUGH, mean[0]), (SMOOTH, mean[1]))]; c3, bv, al, w, y0 = side(dict(m, T=T, C=C1), V, A, PXM=20 if kd == 20 else PXM);      # (from the side the sheet's own two barks give the grain)
            pics.append((c3, bv, al))
            # what is written down (corners of a triangle each as the step from the one before: they pack to nothing): wood, the dark insides and palms corner by corner; of a card its middle, two half sides, the way it faces the light, its cell (and 16: turned over), its colour, its light. The page makes four corners of it (engine/city/trees.js: grown). at: first corner, corners, first index, indices, and how many of those are left when the boughs inside the crown are left out
            root = lambda c, k: (np.round(np.concatenate([np.sqrt(np.clip(c, 0, 1)), np.sqrt(np.clip(k, 0, 1))[:, None]], 1) * 85).clip(0, 85) * 3).astype(np.uint8); let = lambda V: (np.round(np.concatenate([V[:, 1:] * 80, V[:, :1] * 100], 1) / 4).clip(-31, 31) * 4).astype(np.int8); own = np.ones(len(P), bool); own[q] = False; at = np.cumsum(own) - 1; S = T[own[T[:, 0]]]; thin = np.zeros(len(P), bool); [thin.__setitem__(slice(a, b), True) for a, b in t.fine]; S = S[np.argsort(thin[S[:, 0]], kind='stable')]; big = int((~thin[S[:, 0]]).sum()) * 3
            B['pos'].append((np.round(P[own] * 250) * 4).clip(-32767, 32767).astype(np.int16)); B['nor'].append(np.concatenate([np.round(m['N'][own] * 127 / 4).clip(-31, 31) * 4, K[own][:, None]], 1).astype(np.int8)); B['uv'].append(np.round(m['U'][own] * 2048).clip(-32768, 32767).astype(np.int16)); B['col'].append(root(m['C'][own], sky[own])); B['vis'].append(let(V[own])); B['idx'].append(at[S].ravel()); C_ = [np.concatenate([c[k] for c in t.cards]) for k in range(1, 7)] if t.cards else [np.zeros((0, 3))] * 4 + [np.zeros(0), np.zeros((0, 3))]
            B['mid'].append(np.round(C_[0] * 1000).astype(np.int16)); B['lay'].append(np.concatenate([np.round(C_[1] * 90), np.round(C_[2] * 90), np.round(C_[3] * 127 / 4) * 4, C_[4][:, None]], 1).clip(-127, 127).astype(np.int8)); B['hue'].append(root(C_[5], sky[c0])); B['see'].append(let(V[c0])); n = int(own.sum())
            info.append(dict(k=kd, h=round(top, 2), r=round(R, 2), at=[vb, n, ib, int(S.size), big], cards=[cb, len(c0)], w=round(w, 3), y0=y0)); vb += n; ib += S.size; cb += len(c0); print(kd, v, 'h %.1f r %.1f' % (top, R), len(T), 'triangles', len(P), 'corners,', len(c0), 'cards', 'sky %.2f' % sky[K == SPRAY].mean(), round(time.time() - t0, 1), 's', flush=True)
    F = np.concatenate(fit); w_ = np.linalg.lstsq(F[:, :4], F[:, 4], rcond=None)[0]; print('sky =', np.round(w_, 3), 'off by', round(float(np.abs(F[:, :4] @ w_ - F[:, 4]).mean()), 3))
    W, H = SIDE; at = pack([p[2].shape[::-1] for p in pics], W, H); S = np.zeros((H, W, 4), np.float32); L = np.zeros((H, W, 4), np.float32); L[...] = [0, .2, .4, .4]
    for (x, y), (c, b, a), i in zip(at, pics, info): h, w = a.shape; S[y:y + h, x:x + w, :3] = c; S[y:y + h, x:x + w, 3] = a; L[y:y + h, x:x + w] = np.where(a[..., None] > .02, b, L[y:y + h, x:x + w]); i['pic'] = [x, y, w, h]
    rgb = grow(S[..., :3], S[..., 3]); lt = grow(L, S[..., 3]); im = (np.dstack([enc(np.clip(rgb, 0, 1)), np.clip(S[..., 3], 0, 1)]) * 255 + .5).astype(np.uint8); Image.fromarray(im).save('out/trees.webp', quality=72, method=6, exact=True, alpha_quality=60); lt2 = cv2.resize(np.clip(lt * [.4, .4, .4, .7] + [.5, .5, .5, .2], 0, 1).astype(np.float32), (W // 2, H // 2), interpolation=cv2.INTER_AREA); Image.fromarray((lt2 * 255 + .5).astype(np.uint8)).save('out/trees-side.webp', quality=76, method=6, exact=True, alpha_quality=50)
    B = {k: np.concatenate(v) for k, v in B.items()}; B['idx'] = np.diff(B['idx'], prepend=0).astype(np.int16); b = bytearray(); at_ = {}
    for k, a in B.items(): b.extend(b'\0' * (-len(b) % 4)); at_[k] = [len(b), int(a.size)]; b.extend(np.ascontiguousarray(a).tobytes())
    j = json.dumps(dict(at=at_), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open('out/trees.bin', 'wb').write(gzip.compress(b'HNK1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); json.dump(dict(size=[W, H], sky=[round(float(x), 3) for x in w_], barks=[[b, *(round(float(x), 4) for x in grey[b])] for b in BARK], trees=info), open('out/trees.json', 'w'), separators=(',', ':')); np.save('/tmp/side_a.npy', S); np.save('/tmp/side_b.npy', lt); print({f: os.path.getsize('out/' + f) // 1000 for f in ('trees.webp', 'trees-side.webp', 'trees.bin', 'trees-leaves.webp')}, 'kB', round(time.time() - t0), 's')
if __name__ == '__main__': main()
