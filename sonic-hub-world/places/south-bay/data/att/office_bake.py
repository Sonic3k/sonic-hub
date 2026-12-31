"""python3 office_bake.py <hours> <spp first> <spp second> <out folder> [--shapes] [--again] [--page=2048]: the office's shapes and its light in two looks (the tracer: places/van-bao-507/data/rt, or where GLOW_RT says it was built; the packer: places/phan-dinh-phung/data/make/glowpack.py; the kit: places/van-bao-507/data/make/kit.py)"""
import sys, os, json, time; HERE = os.path.dirname(os.path.abspath(__file__)); RT = os.environ.get('GLOW_RT') or os.path.join(HERE, '../../../van-bao-507/data/rt'); sys.path[:0] = [HERE, RT]
import numpy as np; from glowpack import *; import office as O, office_mats, office_light as OL
F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; hs, a, b, out = A[0].split(','), int(A[1]), int(A[2]), A[3]; W = int(next((f.split('=')[1] for f in F if f[:7] == '--page='), 2048)); X, Y, Z = O.AT
class Zone:
    """the parts of the floor whose polished ground mirrors what stands round it: [name, x0, z0, x1, z1, the eye it is seen from]"""
    BOX = [('tay', 0, 8.45, 13.4, 24.6, (4.9, 1.5, 19.0)), ('bac', 13.4, 6.4, 44.0, 12.02, (24.0, 1.5, 7.6)), ('nam', 13.4, 18.4, 44.0, 24.6, (28.6, 1.5, 23.9)), ('dong', 44.0, 6.4, O.L_, 24.6, (45.6, 1.5, 12.0)), ('sanh', 23.1, 12.4, 25.55, 16.4, (24.2, 1.5, 14.4))]
    names = [''] + [q[0] for q in BOX]
    def __call__(s, c, m):
        z = np.zeros(len(c), int); x, y, w = c[:, 0] - X, c[:, 1] - Y, c[:, 2] - Z
        for i, (n, x0, z0, x1, z1, e) in enumerate(s.BOX): z[(x >= x0) & (x < x1) & (w >= z0) & (w < z1) & (y < 2.0)] = i + 1
        N = [n for n, i in sorted(m['mats'].items(), key=lambda q: q[1])] if isinstance(m['mats'], dict) else list(m['mats']); at = lambda *q: np.isin(m['M'], [i for i, n in enumerate(N) if n in q])
        z[~at('polished')] = 0; k = at('metal', 'duct', 'foil'); z[k] = np.where(x < 13.4, 1, np.where(x > 44.0, 4, np.where((x > 23.05) & (x < 25.6) & (w > 12.4) & (w < 16.45), 5, np.where(w < 12.2, 2, 3))))[k]; return z            # (and bright metal, wherever it is, the part it is nearest to)
    heads = [dict(id=n, eye=[round(e[0] + X, 3), round(e[1] + Y, 3), round(e[2] + Z, 3)], lo=[X + max(x0, 0), Y, Z + z0], hi=[X + x1, Y + O.SLAB, Z + z1]) for n, x0, z0, x1, z1, e in BOX]
THRU = dict(shade=(.50, (1., .93, .80)), cloth=(.38, (1., 1., 1.)))
def through(pl, im, V):
    """cloth and paper before the glass show the light that falls on their other side (after van-bao-507/data/make/after.py)"""
    from scipy.spatial import cKDTree
    names = pl.m['mats']; names = [n for n, i in sorted(names.items(), key=lambda q: q[1])] if isinstance(names, dict) else list(names); (r, c), X_, N, mi, ok = pl.where(); im, V = im.copy(), V.copy(); T = pl.m['T']; off = ~pl.on
    for i, n in enumerate(names):
        if n not in THRU: continue
        t, tint = THRU[n]; tint = np.array(tint, np.float32)
        def pairs(P, Q, L):
            A_ = np.c_[P, Q * .03]; d, j = cKDTree(A_).query(np.c_[P, -Q * .03], k=min(4, len(P)), workers=2); d, j = d.reshape(len(P), -1), j.reshape(len(P), -1); w = np.where(d < .06, 1 / (d + .002), 0); s = w.sum(1); return (L[j] * w[..., None]).sum(1) / np.maximum(s, 1e-9)[:, None], s > 0
        k = np.flatnonzero(mi == i)
        if len(k): a = im[r[k], c[k]]; q, w = pairs(X_[k], N[k], a); im[r[k][w], c[k][w]] = (1 - t) * a[w] + t * tint * q[w]
        v = np.unique(T[pl.m['M'] == i]); v = v[off[v]]
        if len(v): a = V[v]; q, w = pairs(pl.m['P'][v], pl.m['N'][v], a); V[v[w]] = (1 - t) * a[w] + t * tint * q[w]
    return im, V
def calm(pl, im, r=5, n=8):
    """the colour of the light evened out over half a metre or so within each surface, its strength left as it is: few paths make patches of pink and green on a grey wall"""
    ch = pl.m['C'][pl.m['T'][:, 0]]; id_ = np.where(pl.tri >= 0, ch[np.maximum(pl.tri, 0)], -9).astype(np.int32); y = im @ np.array([.3, .59, .11], np.float32); a = np.zeros_like(im); w = np.zeros_like(y)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy > r * r + 1: continue
            y0, y1, x0, x1 = max(0, dy), im.shape[0] + min(0, dy), max(0, dx), im.shape[1] + min(0, dx); A = (slice(y0, y1), slice(x0, x1)); B = (slice(y0 - dy, y1 - dy), slice(x0 - dx, x1 - dx))
            k = (id_[A] == id_[B]) & (id_[A] >= 0); a[A] += im[B] * k[..., None]; w[A] += y[B] * k
    ok = (w > 1e-9) & (pl.tri >= 0); o = im.copy(); o[ok] = a[ok] * (y[ok] / w[ok])[:, None]; return calm(pl, o, r, n - 1) if n > 1 else o
def plain(pl, im, V):
    """what lights this floor lies between the sky's blue and the lamps' amber: green or pink beside that line is the tracer's own guesswork and is taken down to a fifth, but for the lobby's violet and what it falls on"""
    (r, c), X_, *_ = pl.where(); o = np.array([X, Y, Z]); away = lambda Q: np.clip(np.maximum(abs(Q[:, 0] - o[0] - 24.3) - 3.6, abs(Q[:, 2] - o[2] - 12.6) - 6.4), 0, 1.5) / 1.5
    def tame(L, w):
        L = np.maximum(L, 1e-6); y = L @ np.array([.3, .59, .11]); a, b = np.log(L[:, 0] / L[:, 1]), np.log(L[:, 2] / L[:, 1]); g, t = -(a + b) / 2, (b - a) / 2; g = .05 + (g - .05) * (1 - .8 * w); a, b = np.exp(-g - t), np.exp(-g + t); G = y / (.3 * a + .59 + .11 * b)
        return np.stack([G * a, G, G * b], 1).astype(np.float32)
    im, V = im.copy(), V.copy(); im[r, c] = tame(im[r, c], away(X_)); k = V.max(1) > 0; V[k] = tame(V[k], away(pl.m['P'][k])); return im, V
def tidy(im, top):
    """the page in whole steps of its code (glowpack.py): green in its own, red and blue as so many steps from it, so that a picture packed without loss stays small where the colour of the light changes slowly"""
    c = code(im, top) * 255; g = np.round(c[..., 1]); q = np.stack([g + np.round(c[..., 0] - c[..., 1]), g, g + np.round(c[..., 2] - c[..., 1])], -1).clip(0, 255) / 255; return (2 ** (q * RANGE) - 1) / (2 ** RANGE - 1) * top
def put_page(pl, h, im, V): k = OL.EXPO[h]; top = min(float(np.percentile((im * k)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, tidy(im * k, top), V * k, scale=top, lamps=OL.GLOW[h], q=100)      # (without loss: a lossy picture smears one surface's colour into its neighbours' in the page)
t = time.time(); g = O.made(); m = g.done(); os.makedirs(out, exist_ok=True); base = f'{out}/office'; pl = Place(m, office_mats.M, os.path.join(HERE, '../../world/office'), W, 4096, 1, Zone())
json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids.json', 'w')); print(len(m['solids']), 'solids')
pl.shapes(base + '.glow', Zone.heads, dict())
if '--shapes' in F: sys.exit()
for h in hs:
    if '--again' in F and not hasattr(pl, 'tri'): q = OL.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, OL.lamps(h)), OL.portals(), .6); pl.light(1, 1, 1, clean=False)      # (which texel is whose)
    if '--again' in F: r = np.load(f'{out}/raw-{h}.npz'); im, V = plain(pl, calm(pl, r['im'].astype(np.float32)), r['V'].astype(np.float32)); put_page(pl, h, im, V); continue      # (the light as it was found, written once more)
    t = time.time(); q = OL.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, OL.lamps(h)), OL.portals(), .6); im, V = pl.light(a, max(24, a), 7)
    if b: im, V = pl.again(im, V, b, max(32, b // 2))
    im, V = through(pl, im, V)
    np.savez(f'{out}/raw-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float16)); im, V = plain(pl, calm(pl, im), V); put_page(pl, h, im, V); print(h, round(time.time() - t), 's', flush=True)
