"""python3 leafsheet.py : what the streets' trees wear, eight cells of 512 (4 a row) → the makers' tex/trees_leaf.webp (trees.py) and ../kit/trees-leaves.webp (the page).
Each spray grows from the middle of its cell's lower edge to the upper one, as a twig's end does, so that a strip of a few faces that wears it can bend down under its own weight:
0 feather: leaves twice divided (phượng, muồng, keo)   1 pinnate: nine to thirteen small leaves on a stalk (sấu, xà cừ)   2 broad: oval leaves by turns along a twig (bằng lăng, lộc vừng, đa)   3 whorl: long leaves in stars (hoa sữa, bàng, sao đen)
4 feather, another   5 pinnate, another   6 left: flowers, pale, for a colour to be laid over them; right: a willow's strand   7 above: a palm's frond, lying along x; below: bark, its grain up and down"""
import os, math, numpy as np, cv2, cairocffi as cairo
S = 512; TEX = '/home/claude/vb/make/tex/'; OUT = '/home/claude/hn/kit/'; r = np.random.default_rng(12)
def cell(w=S, h=S): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); return s, c
def out(s): a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4).astype(np.float32); al = a[..., 3:] / 255; return np.dstack([np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0), a[..., 3]]).clip(0, 255).astype(np.uint8)
def hx(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def leaf(c, x, y, a, L, w, col, f=.42, rib=.10):
    """an oval leaf from its stalk at x, y: widest at the share f of its length"""
    X = lambda t, s: (x + math.cos(a) * L * t - math.sin(a) * w * s, y + math.sin(a) * L * t + math.cos(a) * w * s); c.move_to(x, y); c.curve_to(*X(f * .45, .62), *X(f * 1.15, .66), *X(1, 0)); c.curve_to(*X(f * 1.15, -.66), *X(f * .45, -.62), x, y); c.set_source_rgba(*np.clip(col, 0, 1), 1); c.fill()
    if rib: c.move_to(x, y); c.line_to(*X(.92, 0)); c.set_source_rgba(*np.clip(col * 1.22 + .03, 0, 1), .75); c.set_line_width(max(.7, w * rib)); c.stroke()
def way(x, y, a, L, bend, n=12):
    P = [(x, y)]
    for t in range(n): b = a + bend * (t + .5) / n; P.append((P[-1][0] + math.cos(b) * L / n, P[-1][1] + math.sin(b) * L / n))
    return np.array(P), lambda t: a + bend * t
def line(c, P, w0, w1, col):
    for i in range(len(P) - 1): c.move_to(*P[i]); c.line_to(*P[i + 1]); c.set_line_width(w0 + (w1 - w0) * i / len(P)); c.set_source_rgba(*col, 1); c.stroke()
on = lambda P, t: np.array([np.interp(t * (len(P) - 1), range(len(P)), P[:, k]) for k in (0, 1)])
GREEN = [hx(h) for h in ('4d672f', '566f33', '425b2a', '647d3b', '3a4f24', '6d8542', '4a6332')]
tone = lambda k=.16: GREEN[r.integers(len(GREEN))] * r.uniform(1 - k, 1 + k)
def feather(n):
    """n leaves from one twig's end, each a stalk with twelve to seventeen pairs of side stalks, every one of them set with small leaves on both sides"""
    s, c = cell(); A = np.linspace(-1.02, 1.02, n) + r.normal(0, .09, n); line(c, np.array([(256, 511), (256, 470)]), 6, 4, hx('5a4c38'))
    for a in A[np.argsort(-np.abs(A))]:
        L = S * (.86 - .22 * abs(a)) * r.uniform(.86, 1.04); P, d = way(256 + 10 * a, 478, -math.pi / 2 + a * .72, L * .92, a * .62 + r.normal(0, .12)); m = int(r.integers(12, 17)); g = tone(.10) * r.uniform(.85, 1.12); line(c, P, 3.2, 1.2, g * [1.1, .95, .7])
        for i in range(m):
            t = .16 + .83 * i / (m - 1); q = on(P, t); l = S * .152 * math.sin(math.pi * min(1, .20 + .74 * t)) ** .7 * r.uniform(.88, 1.08)
            for e in (-1, 1):
                b = d(t) + e * (1.12 - .42 * t) + r.normal(0, .05); g2 = g * r.uniform(.84, 1.18); T, _ = way(q[0], q[1], b, l, -e * .30, 6); line(c, T, 1.2, .7, g2 * .9); k = max(5, int(l / 4.3))
                for j in range(k):
                    u = (j + .6) / k; w = on(T, u); z = 8.6 * math.sin(math.pi * min(1, .28 + .68 * u)) ** .6
                    for f in (-1, 1): leaf(c, w[0], w[1], b + f * 1.06, z, 3.7, g2 * r.uniform(.86, 1.16), .5, 0)
    return out(s)
def pinnate(n, L0=(40, 54), w0=.33, seed=0):
    """a twig with n stalks to the left and the right, each with four to six pairs of leaves and one at its end"""
    s, c = cell(); P, d = way(256, 511, -math.pi / 2 + r.normal(0, .08), 392, r.normal(0, .35)); line(c, P, 7, 2.5, hx('5e5140')); J = []
    for i in range(n): t = .10 + .90 * i / (n - 1); e = 1 if i % 2 else -1; J.append((t, e * (1.05 - .75 * t ** 2) + r.normal(0, .10)))
    for t, e in J:
        q = on(P, t); l = 196 * (1 - .22 * t) * r.uniform(.86, 1.08); T, dd = way(q[0], q[1], d(t) + e, l, -e * .25 + r.normal(0, .25), 8); g = tone(.10); line(c, T, 2.4, 1.2, g * [1.2, 1., .8]); m = int(r.integers(4, 7)); K = []
        for j in range(m):
            u = .26 + .66 * j / (m - 1); K += [(u, f) for f in (-1, 1)]
        for u, f in K: w = on(T, u) + r.normal(0, 1.5, 2); L = r.uniform(*L0) * (1 - .15 * abs(u - .6)); leaf(c, w[0], w[1], dd(u) + f * r.uniform(.72, 1.05), L, L * w0, g * r.uniform(.76, 1.24), .45)
        w = on(T, 1); leaf(c, w[0], w[1], dd(1), L0[1], L0[1] * w0, g * 1.1, .5)
    return out(s)
def broad():
    s, c = cell(); P, d = way(256, 511, -math.pi / 2, 330, .12); line(c, P, 7, 3, hx('6a5a44')); W = [(P, d, 1.)]
    for t, e in ((.12, -.95), (.24, .90), (.45, -.80), (.60, .78)): q = on(P, t); T, dd = way(q[0], q[1], d(t) + e, 235 * (1 - .25 * t), -e * .35); line(c, T, 4, 2, hx('6a5a44')); W.append((T, dd, .92))
    Q = []
    for T, dd, k in W:
        m = 9 if k == 1 else 8
        for j in range(m): t = .22 + .78 * j / (m - 1); Q.append((on(T, t), dd(t) + (1 if j % 2 else -1) * r.uniform(.55, 1.0) * (1.05 - .6 * t), r.uniform(74, 100) * k))
    r.shuffle(Q)
    for q, a, L in Q: leaf(c, q[0], q[1], a, L, L * .44, tone(.18), .46, .055)
    return out(s)
def whorl():
    s, c = cell(); P, d = way(256, 511, -math.pi / 2, 300, .1); line(c, P, 7, 4, hx('75695a')); W = [on(P, 1)]
    for t, e, l in ((.18, -.85, 205), (.30, .82, 215), (.58, -.66, 150)): q = on(P, t); T, dd = way(q[0], q[1], d(t) + e, l, -e * .4); line(c, T, 4.5, 3, hx('75695a')); W.append(on(T, 1))
    for q in W:
        m = int(r.integers(8, 11)); a0 = r.uniform(0, 6.28); g = tone(.08)
        for j in r.permutation(m): a = a0 + j / m * 2 * math.pi + r.normal(0, .10); L = r.uniform(104, 138); leaf(c, q[0], q[1], a, L * (1 if math.sin(a) < .5 else .8), L * .26, g * r.uniform(.74, 1.26), .66, .07)
    return out(s)
def flowers():
    s, c = cell(256, S); P, d = way(128, 511, -math.pi / 2, 400, .1); line(c, P, 4, 2, hx('6b7a48')); Q = []
    for j in range(150): t = r.random() ** .7; q = on(P, .12 + .88 * t); w = 104 * (1 - .72 * t) + 12; Q.append((q[0] + r.normal(0, w * .52), q[1] + r.normal(0, 22), r.uniform(12, 20)))
    for x, y, z in Q:
        if not (z + 2 < x < 254 - z and z + 2 < y < 508 - z): continue
        k = r.uniform(.70, 1.04); a0 = r.uniform(0, 6.28)
        for i in range(5): a = a0 + i * 1.2566; c.arc(x + math.cos(a) * z * .5, y + math.sin(a) * z * .5, z * .48, 0, 6.2832); c.set_source_rgba(k, k * .985, k * .97, 1); c.fill()
        c.arc(x, y, z * .24, 0, 6.2832); c.set_source_rgba(.62 * k, .58 * k, .50 * k, 1); c.fill()
    return out(s)
def strand():
    s, c = cell(256, S)
    for i in range(5):
        P, d = way(128 + (i - 2) * 9, 511, -math.pi / 2 + (i - 2) * .075, 470 * r.uniform(.8, 1.05), r.normal(0, .10)); g = tone(.1) * [1.15, 1.12, .85]; line(c, P, 1.8, .9, g * [1.2, 1, .7])
        for j in range(30): t = .05 + .94 * j / 29; q = on(P, t); leaf(c, q[0], q[1], d(t) + (1 if j % 2 else -1) * r.uniform(.28, .55), r.uniform(44, 62), 7.5, g * r.uniform(.78, 1.25), .4, 0)
    return out(s)
def frond():
    s, c = cell(S, 256); line(c, np.array([(0, 128), (500, 128)]), 7, 2, hx('7d8748'))
    for t in np.linspace(.03, .985, 64):
        for e in (-1, 1): L = (118 * math.sin(math.pi * min(1, t * .92 + .12)) ** .55 + 6) * r.uniform(.84, 1.05); leaf(c, t * 498, 128, math.radians(58 - 26 * t) * e, L, 8.6, hx('4d672e') * r.uniform(.72, 1.28), .4, .12)
    return out(s)
def bark():
    """furrows that run up and part and meet again, plates between them, paler and darker, lichen"""
    H, W = 256, 512; g = np.random.default_rng(5)
    def noise(sx, sy, p=1.):
        f = np.fft.rfft2(g.normal(size=(H, W))); y, x = np.meshgrid(np.fft.fftfreq(H) * H, np.fft.rfftfreq(W) * W, indexing='ij'); k = np.hypot(x / sx, y / sy); f *= np.exp(-k ** 2) * (k > .02); n = np.fft.irfft2(f, (H, W)); return (n - n.mean()) / n.std()
    a = noise(46, 7); b = noise(90, 22); c = noise(9, 5); d = noise(220, 120); fur = np.clip(1 - np.abs(a) * 2.6, 0, 1) ** 1.4; v = .66 + .055 * b + .045 * c + .035 * d - .20 * fur; lich = np.clip(noise(16, 12) - 1.1, 0, 1)[..., None] * .35
    im = v[..., None] * np.array([.92, .98, 1.05]) * (1 - lich) + lich * np.array([.62, .74, .66]); return np.dstack([(im.clip(0, 1) * 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
def main():
    A = np.zeros((2 * S, 4 * S, 4), np.uint8); put = lambda im, x, y: A.__setitem__((slice(y, y + im.shape[0]), slice(x, x + im.shape[1])), im)
    for i, im in enumerate((feather(6), pinnate(15), broad(), whorl(), feather(5), pinnate(13, (48, 62), .38))): put(im, i % 4 * S, i // 4 * S)
    put(flowers(), 2 * S, S); put(strand(), 2 * S + 256, S); put(frond(), 3 * S, S); put(bark(), 3 * S, S + 256)
    a = A[..., 3]; rgb = A[..., :3].copy()                                          # round a leaf its own colour goes on, not black: a small picture of it takes some of what lies beside it
    for k in (5, 21, 81): m = (a > 40).astype(np.float32); bl = cv2.blur(rgb * m[..., None], (k, k)) / np.maximum(cv2.blur(m, (k, k)), 1e-3)[..., None]; hole = (a <= 40) & (cv2.blur(m, (k, k)) > .002); rgb[hole] = bl[hole]; a = np.where(hole, 41, a).astype(np.uint8)
    q = np.dstack([rgb, A[..., 3]]); cv2.imwrite(TEX + 'trees_leaf.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 98]); cv2.imwrite(TEX + 'trees_bark.webp', q[S + 256:, 3 * S:, :3], [cv2.IMWRITE_WEBP_QUALITY, 96])
    cv2.imwrite(OUT + 'trees-leaves.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 72]); print(os.path.getsize(OUT + 'trees-leaves.webp') // 1024, 'KB')
    al = q[..., 3:] / 255.; cv2.imwrite('/tmp/leaf.jpg', (q[..., :3] * al + np.array([240, 232, 224]) * (1 - al)).astype(np.uint8), [1, 88]); print({i: round(float((A[i // 4 * S:(i // 4 + 1) * S, i % 4 * S:(i % 4 + 1) * S, 3] > 127).mean()), 2) for i in range(8)})
if __name__ == '__main__': main()
