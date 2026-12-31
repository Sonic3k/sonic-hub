"""python3 bake.py <hours> <spp first> <spp second> <out folder> [--shapes] [--page=2048] [--scale=1]: the garden's shapes and its light at each hour.
The tracer: places/van-bao-507/data/rt (or where GLOW_RT says it was built); the kit and the packer: places/south-bay/data/att. Pictures first: python3 tex.py <out folder>"""
import sys, os, json, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from glowpack import *; import getty, mats, light; from plan import WALK_Y, XC, XW, ZN, ZS, B, COL_H, cz
F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; opt = lambda n, d: type(d)(next((f.split('=')[1] for f in F if f.startswith(f'--{n}=')), d)); hs, a, b, out = A[0].split(','), int(A[1]), int(A[2]), A[3]
LEAFY = ('twig', 'herb', 'grape', 'shoot', 'frond', 'fan', 'mass', 'stand', 'stands', 'standh'); OVER = ('over8', 'over6', 'coffer', 'flower')
def calm(pl, im, V, k=.78):
    """the ceilings are lit by the red floors under them; the eye, and his camera, take most of that red away again: their light keeps its strength and loses most of its colour"""
    m = pl.m; names = list(m['mats']); o = np.isin(m['M'], [i for i, n in enumerate(names) if n in OVER]); grey = lambda q: q * (1 - k) + (q @ np.array([.2126, .7152, .0722]))[..., None] * np.array([1.10, 1.0, .85]) * k; im = im.copy(); V = V.copy(); t = (pl.tri >= 0) & o[np.maximum(pl.tri, 0)]; im[t] = grey(im[t]); v = np.unique(m['T'][o]); V[v] = grey(V[v]); u = v[(m['N'][v][:, 1] < -.5) | (np.abs(m['N'][v][:, 1]) < .5) & (m['P'][v][:, 1] > 4.4) & (np.abs(m['P'][v][:, 0]) > 14.6)]; V[u] *= 1.35; w = t & (m['N'][m['T'][np.maximum(pl.tri, 0)][..., 0]][..., 1] < -.5); im[w] *= 1.35; return im, V            # (what looks down is a third brighter than reckoned: his camera opens its shadows)
def both(pl, V, spp, seed):
    """a leaf or a petal shows what falls on either of its sides: the light of its two faces, even over the leaf"""
    m = pl.m; names = list(m['mats']); k = np.isin(m['M'], [i for i, n in enumerate(names) if n in LEAFY]); v = np.unique(m['T'][k]); v = v[~pl.on[v]]; fn = m['N'][v]; X = m['P'][v]; L, _ = pl.sc.points(X - fn * 2e-3, -fn, spp, 4, seed=seed); V = V.copy(); V[v] = V[v] * .58 + L * .42
    c = np.isin(m['M'], [i for i, n in enumerate(names) if n in LEAFY and mats.M[n].get('alpha') == 'cut']); T = m['T'][c]; q = T.reshape(-1, 6)[:, [0, 1, 2, 5]] if len(T) % 2 == 0 else None
    if q is not None: V[q] = V[q] * .25 + V[q].mean(1, keepdims=True) * .75
    return V
def tidy(im, top):
    """the page in whole steps of its code (glowpack.py): green in its own, red and blue as so many steps from it, so that a picture packed without loss stays small where the colour of the light changes slowly"""
    c = code(im, top) * 255; g = np.round(c[..., 1]); q = np.stack([g + np.round(c[..., 0] - c[..., 1]), g, g + np.round(c[..., 2] - c[..., 1])], -1).clip(0, 255) / 255; return (2 ** (q * RANGE) - 1) / (2 ** RANGE - 1) * top
def walks(C, m):
    """which long walk's red floor a triangle lies in: it shines, and shows the columns, the painted wall and the light between them (0644, 0645): each walk has a picture of its own to shine with"""
    names = list(m['mats']); red = (m['M'] == names.index('redfloor')) & (np.abs(C[:, 1] - WALK_Y) < .06) & (np.abs(C[:, 0]) > XC - .5) & (C[:, 2] > ZN - .2) & (C[:, 2] < ZS + .6); return np.where(red, np.where(C[:, 0] < 0, 1, 2), 0)
walks.names = ['', 'tay', 'dong']; ROOMS = [dict(id='', eye=[0, 1.6, -20.], lo=[-20.5, -.6, -50.], hi=[20.5, 14., 53.])] + [dict(id=n, eye=[s * 16.6, WALK_Y + .95, cz(11) + B / 2], lo=[min(s * XC, s * XW), WALK_Y, ZN - 4.], hi=[max(s * XC, s * XW), WALK_Y + COL_H + .55, ZS + .6], step=[2, B]) for n, s in (('tay', -1), ('dong', 1))]          # (the same bay after bay: engine/glow.js, uStep)
t0 = time.time(); g = getty.made(); m = g.done(); os.makedirs(out, exist_ok=True); base = f'{out}/vuon'; pl = Place(m, mats.M, out, opt('page', 2048), 4096, opt('scale', 1.), zone=walks)
json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids.json', 'w')); print(len(m['solids']), 'solids')
pl.shapes(base + '.glow', ROOMS, dict())
if '--shapes' in F: sys.exit()
for h in hs:
    t = time.time(); q = light.hour(h); pl.scene(q['sun'], q['sky'], light.lamps(m, h), (), .5); im, V = pl.light(a, max(opt('least', 16), a), 5)
    if b: im, V = pl.again(im, V, b, max(24, b // 2))
    im, V = calm(pl, im, V); V = both(pl, V, max(opt('least', 16), (b or a) // 2), 9); k = light.EXPO[h]; top = min(float(np.percentile((im * k)[pl.tri >= 0].max(1), 99.9)) * 1.3, 40.); pl.write(base, h, tidy(im * k, top), V * k, scale=top, lamps=light.GLOW[h], q=100); print(h, round(time.time() - t), 's', 'top %.2f' % top, flush=True)
print('all', round(time.time() - t0), 's')
