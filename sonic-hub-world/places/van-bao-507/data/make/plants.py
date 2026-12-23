"""trees, bushes, vines, palms: trunks as tubes, leaves as cards that wear a picture of a spray of leaves (tex/leaves.webp: four kinds side by side)"""
import numpy as np, cv2, os
from kit import *
KIND = dict(broad=(0, 0), fine=(1, 0), long=(0, 1), vine=(1, 1))
def draw():
    r = np.random.default_rng(4); S = 512; A = np.zeros((2 * S, 2 * S, 4), np.uint8)
    def leaf(im, x, y, a, L, w, c, f=.5):
        t = np.linspace(0, 1, 14); prof = np.sin(np.pi * t ** f) * w; ax = np.array([np.cos(a), np.sin(a)]); n = np.array([-ax[1], ax[0]]); up = [np.array([x, y]) + ax * L * q + n * p for q, p in zip(t, prof)]; dn = [np.array([x, y]) + ax * L * q - n * p for q, p in zip(t, prof)][::-1]
        cv2.fillPoly(im, [np.round(np.array(up + dn) * 16).astype(np.int32)], (*[int(v) for v in c], 255), cv2.LINE_8, 4); cv2.line(im, tuple(np.round(np.array([x, y]) * 16).astype(int)), tuple(np.round((np.array([x, y]) + ax * L * .93) * 16).astype(int)), (*[int(min(255, v * 1.25 + 8)) for v in c], 255), 1, cv2.LINE_8, 4)
    # each picture is a branch's end: twigs that run out unevenly from one side, leaves set along them, so that a card has no outline of its own
    for (i, j), tw, n, L, w, cols, f in (((0, 0), 14, 16, (52, 88), .25, ('46602a', '547134', '36491f', '66823c', '7c9246'), .7), ((1, 0), 26, 34, (20, 36), .27, ('46602a', '567338', '384c20', '6b8a42', '7f9a4e'), .7), ((0, 1), 12, 14, (84, 140), .11, ('34481f', '425b28', '283817', '557034', '7f8842'), .55), ((1, 1), 19, 26, (25, 45), .42, ('425c28', '527132', '34491e', '69843a', '86a04c'), .75)):
        im = np.zeros((S, S, 4), np.uint8); im[..., :3] = [int(cols[0][k:k + 2], 16) for k in (0, 2, 4)]; Q = []
        for q in range(tw):
            a0 = q / tw * 2 * np.pi + r.normal(0, .25); l0 = S * r.uniform(.26, .47); bend = r.normal(0, .7); p = np.array([S / 2, S / 2]) + r.normal(0, S * .05, 2); path = [p]
            for t in np.linspace(0, 1, 9)[1:]: p = p + np.array([np.cos(a0 + bend * t), np.sin(a0 + bend * t)]) * l0 / 8; path.append(p)
            path = np.array(path); [cv2.line(im, tuple(np.round(u * 16).astype(int)), tuple(np.round(v * 16).astype(int)), (74, 66, 44, 255), 2, cv2.LINE_8, 4) for u, v in zip(path[:-1], path[1:])]
            for t in np.sort(r.random(n)) ** .8: c_ = np.array([np.interp(t * 8, range(9), path[:, d]) for d in (0, 1)]); Q.append((c_, a0 + bend * t + r.choice((-1, 1)) * r.uniform(.35, 1.15), r.uniform(*L) * (1.05 - .35 * t)))
        r.shuffle(Q)
        for c_, a, l in Q: col = cols[r.integers(len(cols))]; c = np.array([int(col[k:k + 2], 16) for k in (0, 2, 4)]) * r.uniform(.78, 1.18); e = c_ + np.array([np.cos(a), np.sin(a)]) * l; (leaf(im, c_[0], c_[1], a, l, l * w, np.clip(c, 0, 250), f) if 3 < min(e) and max(e) < S - 3 else None)
        A[j * S:(j + 1) * S, i * S:(i + 1) * S] = im
    a = A[..., 3]; m = cv2.erode(a, np.ones((2, 2), np.uint8)); rgb = A[..., :3].copy(); bl = cv2.blur(rgb, (31, 31)); rgb[a == 0] = bl[a == 0]; cv2.imwrite('tex/leaves.webp', np.dstack([rgb[..., ::-1], a]), [cv2.IMWRITE_WEBP_QUALITY, 82])
    # a palm's frond, lying along x
    W, H = 512, 256; im = np.zeros((H, W, 4), np.uint8); im[..., :3] = (74, 100, 44)
    cv2.line(im, (0, H // 2), (W - 12, H // 2), (110, 120, 62, 255), 7, cv2.LINE_AA)
    for t in np.linspace(.03, .985, 58):
        for s in (-1, 1): L = (118 * np.sin(np.pi * min(1, t * .92 + .12)) ** .55 + 6) * r.uniform(.86, 1.05); a = np.radians(58 - 26 * t) * s; c = np.array([74, 100, 44]) * r.uniform(.75, 1.25); leaf(im, t * (W - 14), H / 2, a, L, 5.2, np.clip(c, 0, 250), .5)
    cv2.imwrite('tex/frond.webp', np.dstack([im[..., 2::-1], im[..., 3]]), [cv2.IMWRITE_WEBP_QUALITY, 82])
MATS = dict(leaves=dict(map='leaves', color='#f4f4ec', tile=[1, 1], clamp=True, rough=.62, two=True, alpha='cut', thin=.35, sway=[.035, .012, .03, 1.]), frond=dict(map='frond', color='#ffffff', tile=[1, 1], clamp=True, rough=.55, two=True, alpha='cut', thin=.3, sway=[.05, .04, .05, .7]), bark=dict(map='concrete', nmap='concrete_n', color='#6d5f4e', tile=[.7, .7], rough=.95, nk=1.2))
def cards(k, P, N, size, kind, rng, tint='#ffffff', drop=.25):
    size = size * .80; m_ = len(P); e = rng.integers(0, m_, int(m_ * .45)); P = np.concatenate([P, np.asarray(P)[e] + rng.normal(0, size * .35, (len(e), 3))]); N = np.concatenate([N, np.asarray(N)[e]])
    """sprays of leaves at P facing about N"""
    u0, v0 = np.array(KIND[kind]) * .5; pts, nn, uv, T, i = [], [], [], [], 0
    for p, n in zip(P, N):
        s = size * rng.uniform(.75, 1.25); n = nrm(n + rng.normal(0, .45, 3)); a = nrm(np.cross(n, rng.normal(0, 1, 3))); b = np.cross(n, a); q = rng.integers(4)
        for j, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): c = p + (a * x + b * y) * s / 2 - n * drop * s * (abs(x) * .5); pts.append(c); nn.append(n); jj = (j + q) % 4; uv.append((u0 + .004 + .492 * (jj in (1, 2)), 1 - v0 - .496 + .492 * (jj in (2, 3))))
        T += [[i, i + 1, i + 2], [i, i + 2, i + 3]]; i += 4
    k.add(np.array(pts), np.array(nn), np.array(uv), T, 'leaves' + tint if tint != '#ffffff' else 'leaves')
    V = np.array([[l * (1 + .8 * h), l * (1 + .35 * h), l * (1 - .6 * h)] for l, h in ((.72, 0), (.82, .06), (.88, -.05), (.94, .02), (1., .1), (1., -.03), (1.08, .05), (1.14, .14), (1.2, .02), (1.3, .1), (1.4, .16), (.78, .12))]); k.K[-1] = np.clip(k.K[-1] * np.repeat(V[rng.integers(0, len(V), len(P))], 4, 0), 0, 1.6)      # no two neighbours of quite the same green
def blob(rng, n, c, r, fill=.35):
    """points over a lumpy ball, some inside"""
    d = nrm(rng.normal(0, 1, (n, 3))); d[:, 1] = np.abs(d[:, 1]) * .9 - .25; d = nrm(d); f = np.where(rng.random(n) < fill, rng.uniform(.35, .85, n), rng.uniform(.85, 1.05, n)); return np.array(c) + d * f[:, None] * np.array(r), d
def stem(k, pts, r, mat='bark', n=8, m=7):
    """a trunk through these points, in rings close enough to take the light as it changes up its height"""
    P = np.array(pts, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, t[-1], m); k.tube([tuple(np.interp(v, t, P[:, i]) for i in range(3)) for v in q], r, mat, n=n)
def tree(k, x, z, y0, h, r, n=260, kind='broad', size=1.1, seed=1, trunk=.14, lean=(0, 0), lumps=6, tint='#ffffff', bare=.45):
    rng = np.random.default_rng(seed); top = np.array([x + lean[0], y0 + h * bare, z + lean[1]]); stem(k, [(x, y0 + .01, z), (x + lean[0] * .4, y0 + h * bare * .5, z + lean[1] * .5), tuple(top)], trunk); P, N = [], []
    for i in range(lumps):
        a = i / lumps * 2 * np.pi + rng.uniform(0, .8); q = r * rng.uniform(.3, .62) * (i > 0); c = top + np.array([np.cos(a) * q, h * (1 - bare) * rng.uniform(.25, .62), np.sin(a) * q]); k.tube([tuple(top - [0, .2, 0]), tuple(top + (c - top) * .5 + rng.normal(0, .12, 3)), tuple(c)], trunk * .45, 'bark', n=5); p, d = blob(rng, n // lumps, c, (r * .56, h * (1 - bare) * .42, r * .56)); P.append(p); N.append(d)
    cards(k, np.concatenate(P), np.concatenate(N), size, kind, rng, tint)
def bush(k, x0, z0, x1, z1, y0, h, n, kind='fine', size=.8, seed=2, tint='#ffffff', round_=1.):
    rng = np.random.default_rng(seed); u, v = rng.random(n), rng.random(n); w = np.sin(np.pi * u) ** (.35 * round_) * np.sin(np.pi * v) ** (.35 * round_); lump = .75 + .25 * np.sin(u * 17 + seed) * np.sin(v * 9 + seed * 2); y = y0 + h * w * lump * np.where(rng.random(n) < .7, 1, rng.uniform(.4, 1, n)); P = np.stack([x0 + (x1 - x0) * u, y, z0 + (z1 - z0) * v], 1); N = nrm(np.stack([(u - .5) * 1.4, np.full(n, .8), (v - .5) * 1.4], 1)); cards(k, P, N, size, kind, rng, tint)
def hang(k, a, b, y0, y1, n, out, kind='vine', size=.55, seed=3, tint='#ffffff'):
    """a curtain of creeper between two points (x, z), from y0 up to y1, standing `out` off its wall"""
    rng = np.random.default_rng(seed); a, b = np.array(a, float), np.array(b, float); t = rng.random(n); y = y0 + (y1 - y0) * (1 - rng.random(n) ** 1.4 * (.55 + .45 * np.sin(t * 13 + seed) ** 2)); d = b - a; nn = np.array([d[1], 0, -d[0]]) / np.hypot(*d); nn = nn * np.sign(nn @ np.array([out[0], 0, out[1]])); P = np.stack([a[0] + d[0] * t, y, a[1] + d[1] * t], 1) + nn * rng.uniform(.05, .35, (n, 1)); cards(k, P, np.tile(nn + [0, .3, 0], (n, 1)), size, kind, rng, tint)
def palm(k, x, z, y0, h, n=13, L=1.9, seed=5, lean=(.2, .1), r=.075):
    """an areca: a ringed stem, a green neck, a crown of fronds"""
    rng = np.random.default_rng(seed); top = np.array([x + lean[0], y0 + h, z + lean[1]]); stem(k, [(x, y0 + .01, z), (x + lean[0] * .35, y0 + h * .5, z + lean[1] * .35), tuple(top)], r); k.tube([tuple(top), tuple(top + [0, .55, 0])], r * 1.15, 'mt#6f8a4a', n=8); top = top + [0, .5, 0]
    for i in range(n):
        a = i * 2.4 + rng.uniform(-.2, .2); up = rng.uniform(-.15, 1.0); d = np.array([np.cos(a), 0, np.sin(a)]); P, N, U, T = [], [], [], []; side = np.cross(d, [0, 1., 0]); m = 5
        for j in range(m + 1): t = j / m; c = top + d * L * t * (1 - .12 * t) + np.array([0, up * L * t * .75 - 1.05 * L * t * t * .62, 0]); w = L * .24; P += [c - side * w + [0, -.10 * L * np.sin(np.pi * t), 0], c + side * w + [0, -.10 * L * np.sin(np.pi * t), 0]]; N += [nrm(np.array([0, 1., 0]) + d * .3)] * 2; U += [(t, 0), (t, 1)]
        for j in range(m): q = 2 * j; T += [[q, q + 1, q + 3], [q, q + 3, q + 2]]
        k.add(P, N, U, T, 'frond')
if __name__ == '__main__': draw(); print({f: os.path.getsize(f'tex/{f}.webp') // 1000 for f in ('leaves', 'frond')})
