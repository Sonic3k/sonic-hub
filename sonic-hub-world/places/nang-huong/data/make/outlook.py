"""python3 outlook.py spots | python3 outlook.py lay <pictures> <hours> <out> <name>: what is seen from the flat's windows. Three spots just outside it (the street's end, the two sides); outlook.mjs takes the city's
picture from each, and how far everything in it is; here they are laid on one page and hung on a shape that lies as far off as the things do, so that the view shifts as he walks along the balcony.
Written like any set of the flat (engine/glow.js): the picture is the light on a white thing. Each spot answers for the part of the world that is seen from its side alone."""
import sys, json, math, os; sys.path[:0] = ['/home/claude/nh/make', '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make', '/home/claude/nh/rt']
import numpy as np, cv2; from ngplan import *
EYE = dict(nw=(-2.3, 1.45, 4.3), ne=(2.6, 1.45, -4.75), sw=(2.2, 1.45, 13.1))         # in the flat's metres
FACES = dict(nw=('-x', '-z', '+z', '+y', '-y'), ne=('-z', '-x', '+x', '+y', '-y'), sw=('+z', '-x', '+x', '+y', '-y'))
HIDE = dict(nw=['nh-toa'], ne=[], sw=[])                                               # (the tower's own end with its balconies: the flat has them itself)
AX = {'+x': (1, 0, 0), '-x': (-1, 0, 0), '+z': (0, 0, 1), '-z': (0, 0, -1), '+y': (0, 1, 0), '-y': (0, -1, 0)}
R3 = np.array([[_c := math.cos(math.radians(RY)), 0, _s := math.sin(math.radians(RY))], [0, 1, 0], [-_s, 0, _c]])   # the flat's axes → the region's
def up_of(f): return {'+y': (1, 0, 0), '-y': (1, 0, 0)}.get(f, (0, 1, 0))
def toreg(p): a, o = flat2yard(p[0], p[2]); x, z = region(a, o); return [round(x, 4), round(G0 + FLOOR + p[1], 4), round(z, 4)]
W, H = 4096, 2000; NW_H = 1000
# strip: its rectangle on the page, the headings it spans (0: -z, 90: +x), its heights in degrees against rows (row shares, pitches)
STRIP = dict(nw=((0, 0, 4096, 1000), 177., 363.), ne=((0, 1000, 2048, 1000), -76., 93.), sw=((2048, 1000, 2048, 1000), 87., 256.)); VP = ((0, .10, .86, 1.), (82., 24., -46., -84.))   # (rows from the top)
pitch = lambda v: np.interp(v, *VP); row = lambda p: np.interp(-np.asarray(p, float), [-q for q in VP[1]], VP[0])
def dirs(h, p): h, p = np.radians(h), np.radians(p); return np.stack([np.sin(h) * np.cos(p), np.sin(p), -np.cos(h) * np.cos(p)], -1)
def basis(f): d = np.array(AX[f], float); u = np.array(up_of(f), float); r = np.cross(d, u); r /= np.linalg.norm(r); return r, np.cross(r, d), d
def pick(name, D, get, inter=cv2.INTER_LINEAR):
    """the pictures of a cube looked up along directions"""
    best = np.full(D.shape[:2], -1.); out = None
    for i, f in enumerate(FACES[name]):
        r, u, d = basis(f); z = D @ d; k = z > np.maximum(best, .30); im = get(i); n = im.shape[0]; zz = np.maximum(z, 1e-6); x = (D @ r / zz * .5 + .5) * n - .5; y = (.5 - D @ u / zz * .5) * n - .5; k &= (np.abs(D @ r) <= zz * 1.0005) & (np.abs(D @ u) <= zz * 1.0005); s = cv2.remap(im, x.astype(np.float32), y.astype(np.float32), inter, borderMode=cv2.BORDER_REPLICATE); s = s if s.ndim == 3 else s[..., None]
        out = np.zeros((*D.shape[:2], s.shape[2]), np.float32) if out is None else out; out[k] = s[k]; best = np.where(k, z, best)
    return out
TOP = dict(sang=160., chieu=200., toi=24.)
def taken(d, name, i, h):
    """a picture outlook.mjs wrote: rows from the bottom up, the light as a page of it is written"""
    a = np.fromfile(f'{d}/{name}-{i}-{h}.rgb', np.uint8); n = int(round((len(a) / 3) ** .5)); a = a.reshape(n, n, 3)[::-1].astype(np.float32) / 255; return (np.exp2(a * 16) - 1) / 65535 * TOP[h]
GAIN = dict(sang=40 / 22. / np.array([1.17, .975, .82]), chieu=46 / 34., toi=26 / 60.)      # (the flat's light is written at 40, 46, 26 times what it is, the city's at 22, 34, 60, and the city's morning has its white balanced in the baking)
STREET = (((637.3, 5400.), (600., 5478.), (541.7, 5600.), (446.1, 5800.), (408.5, 5878.6), (350.5, 6000.), (320.3, 6063.), (257.8, 6200.), (173.6, 6400.)), 8.8, 1), (((672., 5400.), (576.4, 5600.), (480.8, 5800.), (448.8, 5860.5), (412.8, 5938.6), (379.2, 6012.5), (308.3, 6160.8), (207.5, 6400.)), 7.1, -1)   # Nguyễn Trãi's two roadways (the region's metres, off the map), half their width, and the side the lamps stand on: both between the two, as in his pictures
def lamps(step=33., far=2600.):
    """the heads of the street's lamps in the flat's metres; past what the map gives here the street runs straight on"""
    o = []
    for P, half, side in STREET:
        P = np.array(P); a, b = P[0] - P[1], P[-1] - P[-2]; P = np.concatenate([[P[0] + a / np.linalg.norm(a) * far], P, [P[-1] + b / np.linalg.norm(b) * far]]); d = np.diff(P, axis=0); l = np.hypot(*d.T); s = np.concatenate([[0], np.cumsum(l)])
        for q in np.arange(step * (.5 if side > 0 else 1.), s[-1], step): i = min(np.searchsorted(s, q) - 1, len(d) - 1); u = d[i] / l[i]; x, z = P[i] + u * (q - s[i]) + np.array([-u[1], u[0]]) * -side * (half - 1.2); x, z = x - FC[0], z - FC[1]; o.append((x * _co - z * _si + 25.63, 9.2 - FLOOR, x * _si + z * _co + 15.72))
    return np.array(o)
_co, _si = math.cos(math.radians(RY)), math.sin(math.radians(RY)); smooth = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
def night(name, a, D, h0, h1, seed=7):
    """nine in the evening as his own pictures from this balcony have it (14/7/2014): a sky all but black over a town of lights. The city draws that hour as a late dusk, to be driven through; what only the sky lights there is put
    out here, what a lamp lights stays, and the lamps themselves are set: the street's, one by one where nothing hides them, and those of the town as far as one sees"""
    dep = pick(name, D, lambda i: _depth(sys.argv[2], name, i), cv2.INTER_NEAREST)[..., 0]; sky = dep > 5e4; L = a @ [.3, .59, .11]; hh, w = L.shape; warm = smooth(1.15, 1.7, a[..., 0] / (a[..., 2] + 1e-4)); far = smooth(350, 900, dep)
    lit = np.where(sky, 0, smooth(.085 + .08 * far, .17 + .13 * far, L * (1 + .35 * warm * (1 - far)))); k = np.where(sky, .17, .15 + 1.6 * lit)[..., None]; tint = 1 + (np.array([1.08, .92, .58]) - 1) * (lit * warm)[..., None]; out = a * k * np.where(sky[..., None], np.array([1.22, .94, .60]), tint)
    r = np.random.default_rng(seed); px = (w - 3) / abs(h1 - h0); tall = (hh - 3) * (VP[0][2] - VP[0][1]) / (VP[1][1] - VP[1][2]) / px; put = lambda x, y, sx, col: spot(out, x, y, sx, max(.45, sx * tall), col)      # (a degree is not as many rows as columns on the page)
    clump = cv2.resize(r.normal(size=(5, 90)).astype(np.float32), (w, hh), interpolation=cv2.INTER_CUBIC); W = np.where(sky | (dep < 230), 0, np.clip(dep / 1000, .12, 1.3) ** 1.6 * np.exp(1.1 * clump)); W[hh - 8:] = 0; q = np.cumsum(W.ravel()); n = int(2300 * abs(h1 - h0) / 186); at = np.searchsorted(q, r.random(n) * q[-1])
    KIND = np.array([(1., .60, .17), (1., .84, .58), (.84, .95, 1.), (.30, .52, 1.), (1., .16, .10), (.25, 1., .55)]); kd = r.choice(6, n, p=[.58, .13, .22, .03, .025, .015])
    for i, c in zip(at, kd): put(i % w, i // w, r.uniform(.55, .95), KIND[c] * min(6., .55 * math.exp(r.normal() * .9)))
    # what the street's lamps throw on the road, the trees and the fronts that look at them
    from scipy.spatial import cKDTree
    G = lamps(); near = (dep < 1300) & ~sky; X = np.array(EYE[name]) + D[near] * dep[near][:, None]; Nn = pick(name, D, lambda i: _normal(sys.argv[2], name, i), cv2.INTER_NEAREST)[near]; dd, j = cKDTree(G).query(X, k=5); l = G[j] - X[:, None]; e = (np.clip((l * Nn[:, None]).sum(2) / dd, 0, 1) + .06) / (dd * dd + 3) * smooth(48, 30, dd); leaf = a[near][:, 1] / (a[near][:, [0, 2]].sum(1) + 1e-5) > .60; out[near] += np.where(leaf, np.clip(L[near] / .024, .10, 2.6) * .62 * (.12 + .88 * smooth(5.5, -1.5, X[:, 1] - G[0, 1])), np.clip(L[near] / .08, .25, 2.2))[:, None] * e.sum(1)[:, None] * 34 * np.where(leaf[:, None], [.82, .86, .10], [1., .72, .19])
    E = np.array(EYE[name]); V = lamps() - E; R = np.linalg.norm(V, axis=1); H = np.degrees(np.arctan2(V[:, 0], -V[:, 2])); m = 0
    for v, d, h in zip(V, R, H):
        h = h0 + (h - h0) % 360; x = (h - h0) * px + 1; y = float(np.interp(-math.degrees(math.asin(v[1] / d)), -np.degrees(np.arcsin(np.clip(D[:, 0, 1], -1, 1))), np.arange(hh)))
        if not (2 < x < w - 3 and 2 < y < hh - 3) or dep[max(0, int(y) - 1):int(y) + 2, max(0, int(x) - 1):int(x) + 2].max() < d * .96: continue
        s = max(.75, 13. / d * px); m += 1; put(x, y, s, np.array([1., .68, .26]) * 7 * min(1., (s / .75) ** .5)); put(x, y, 2.6 * s + 2.5, np.array([1., .60, .18]) * .42); put(x, y, 7 * s + 9, np.array([1., .58, .16]) * .05)
    print(name, 'lamps of the street seen', m, 'lights of the town', n); return out
def spot(im, x, y, sx, sy, col):
    """a round light laid on a picture whose rows and columns are not the same step"""
    h, w = im.shape[:2]; k, l = int(math.ceil(3.2 * sx)) + 1, int(math.ceil(3.2 * sy)) + 1; x0, x1, y0, y1 = max(0, int(x) - k), min(w, int(x) + k + 1), max(0, int(y) - l), min(h, int(y) + l + 1)
    if x1 > x0 and y1 > y0: X, Y = np.meshgrid((np.arange(x0, x1) - x) / sx, (np.arange(y0, y1) - y) / sy); im[y0:y1, x0:x1] += (np.exp(-(X * X + Y * Y) / 2)[..., None] * col).astype(im.dtype)
def mesh(dirn):
    P, L, T = [], [], []; n0 = 0
    for name, ((x0, y0, w, h), h0, h1) in STRIP.items():
        step = .75 if name == 'nw' else 1.05; hs = np.linspace(h0, h1, int((h1 - h0) / step) + 1); ps = np.concatenate([np.linspace(80, 26, 10)[:-1], np.arange(26, -46, -step), np.linspace(-46, -83, 16)]); Dp = dirs(*np.meshgrid(hs, ps)); 
        dep = pick(name, Dp, lambda i: _depth(dirn, name, i), cv2.INTER_NEAREST)[..., 0]                  # (along the picture's own axis: planar; made radial there)
        r = np.where(dep > 2600, 2600., np.maximum(dep, 1.2)); X = np.array(EYE[name]) + Dp * r[..., None]; u = (hs - h0) / (h1 - h0) * (w - 3) + x0 + 1.5; v = row(ps) * (h - 3) + y0 + 1.5; U, V = np.meshgrid(u, v); m, n = X.shape[:2]; a = np.arange(m * n).reshape(m, n); q = np.stack([a[:-1, :-1], a[1:, :-1], a[1:, 1:], a[:-1, 1:]], -1).reshape(-1, 4); t = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); c = X.reshape(-1, 3)[t].mean(1)
        g = np.maximum(0, .035 * (np.linalg.norm(c - [0, 1.5, 4], axis=1) - 25)); keep = {'nw': c[:, 0] < -.4 + g, 'ne': (c[:, 0] >= -.4 - g) & (c[:, 2] < -4.3), 'sw': (c[:, 0] >= -.4 - g) & (c[:, 2] > 12.75)}[name]          # (far off the parts lie a little over one another: no crack between them)
        t = t[keep]; P.append(X.reshape(-1, 3)); L.append(np.stack([U.ravel() / W, V.ravel() / H], 1)); T.append(t + n0); n0 += m * n; print(name, m, 'by', n, 'kept', len(t))
    P, L, T = np.concatenate(P), np.concatenate(L), np.concatenate(T); vs, inv = np.unique(T.ravel(), return_inverse=True); return P[vs], L[vs], inv.reshape(-1, 3)
def _depth(d, name, i):
    a = np.fromfile(f'{d}/{name}-{i}.depth', np.float32); n = int(round(len(a) ** .5)); a = a.reshape(n, n)[::-1].copy(); g = (np.arange(n) + .5) / n * 2 - 1; x, y = np.meshgrid(g, g); return np.minimum(a * np.sqrt(1 + x * x + y * y), 1e5)
def _normal(d, name, i):
    """which way things look, off how far they are"""
    z = _depth(d, name, i); n = z.shape[0]; r, u, f = basis(FACES[name][i]); g = (np.arange(n) + .5) / n * 2 - 1; x, y = np.meshgrid(g, -g); q = x[..., None] * r + y[..., None] * u + f; q /= np.linalg.norm(q, axis=2, keepdims=True); X = q * np.minimum(z, 5e3)[..., None]
    N = np.cross(np.gradient(X, axis=1), np.gradient(X, axis=0)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; return (N * -np.sign((N * q).sum(2, keepdims=True))).astype(np.float32)
if __name__ == '__main__':
    if sys.argv[1] == 'spots':
        o = {n: dict(eye=toreg(EYE[n]), hide=HIDE[n], faces=[[[round(float(v), 5) for v in R3 @ np.array(AX[f], float)], [round(float(v), 5) for v in R3 @ np.array(up_of(f), float)]] for f in FACES[n]]) for n in EYE}; json.dump(o, open('/home/claude/nh/make/outlook.json', 'w'), indent=1); print(o['nw'])
    else:
        from glowpack import put, code, steps, lighter
        d, hs, out, me = sys.argv[2], sys.argv[3].split(','), sys.argv[4], sys.argv[5]
        if os.path.exists(f'{d}/nw-0.depth'):
            P, L, T = mesh(d); lo, hi = P.min(0), P.max(0); u16 = lambda a, l, h: np.round((a - l) / np.maximum(h - l, 1e-9) * 65535).clip(0, 65535).astype(np.uint16)
            meshes, A = [], []; far = np.linalg.norm(P[T].mean(1) - [0, 1.5, 4], axis=1); cuts = [0, 90, 420, 1e9]; v0 = 0; ref = lambda a: (A.append(a), f'@{len(A) - 1}')[1]    # (near, middle, far: each with its own box, so that sixteen bits are fine enough)
            for a, b in zip(cuts[:-1], cuts[1:]):
                t = T[(far >= a) & (far < b)]; vs, inv = np.unique(t.ravel(), return_inverse=True); p = P[vs]; lo, hi = p.min(0), p.max(0); q = dict(mat=0, node=-1, zone='', nv=len(vs), ni=int(t.size), v0=v0, box=[round(float(x), 4) for x in (*lo, *hi)], uvb=[0, 0, 1, 1], z=''); N = np.zeros((len(vs), 4), np.int8); N[:, 1] = 127
                for k, arr in (('p', u16(p, lo, hi)), ('n', N), ('u', np.zeros((len(vs), 2), np.uint16)), ('l', np.round(L[vs] * 65535).clip(0, 65500).astype(np.uint16)), ('i', inv.astype(np.uint32 if len(vs) > 65535 else np.uint16))): s, y = lighter(arr); q[k] = ref(s); q['z'] += k if y else ''
                meshes.append(q); v0 += len(vs)
            n = put(f'{out}/{me}.glow', dict(mats=[dict(id='ngoai', color=[1, 1, 1], rough=1., two=True)], meshes=meshes, nodes=[], zones=[], nv=v0), A); json.dump(v0, open(f'{out}/{me}.nv', 'w')); print(me, n, v0, 'corners', len(T), 'faces')
        nv = json.load(open(f'{out}/{me}.nv'))
        for h in hs:
            if not os.path.exists(f'{d}/nw-0-{h}.rgb'): continue
            page = np.zeros((H, W, 3), np.float32)
            for name, ((x0, y0, w, hh), h0, h1) in STRIP.items(): hd = h0 + (np.arange(w) + .5 - 1.5) / (w - 3) * (h1 - h0); p = pitch((np.arange(hh) + .5 - 1.5) / (hh - 3)); D = dirs(*np.meshgrid(hd, p)); im = pick(name, D, lambda i: taken(d, name, i, h)); page[y0:y0 + hh, x0:x0 + w] = night(name, im, D, h0, h1) if h == 'toi' else im
            lt = page * GAIN[h]; top = float(lt.max() if h == 'toi' else min(np.percentile(lt.max(2), 99.95) * 1.2, 160.)); f = f'{out}/{me}-{h}.webp'; cv2.imwrite(f, np.round(code(lt, top) * 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 80]); put(f'{out}/{me}-{h}.glow', dict(scale=top, ref=1., refs={}, lamps={}, steps=False, nv=nv), [np.zeros((nv, 3), np.uint8)]); print(h, 'top %.2f' % top, 'median', np.median(lt, (0, 1)).round(3), os.path.getsize(f) // 1000, 'kB')
