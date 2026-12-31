"""python3 bake.py <hours> <spp first> <spp second> <out folder> [--shapes] [--page=2048] [--scale=1] [--least=24]: the hill's shapes and their light at each hour. Two files: `dai` (the building, the lawns, what stands on them), its light followed ray by ray; `doi` (the slopes, the hills, the town far off), its light reckoned (light.py around).
The tracer: places/van-bao-507/data/rt (or where GLOW_RT says it was built); the kit and the packer: places/south-bay/data/att. Pictures first: python3 tex.py <out folder>; `doi`, `gan` and `xa` come from the survey (EVIDENCE.md)"""
import sys, os, json, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from glowpack import *; import griffith, mats, light
F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; opt = lambda n, d: type(d)(next((f.split('=')[1] for f in F if f.startswith(f'--{n}=')), d)); hs, a, b, out = A[0].split(','), int(A[1]), int(A[2]), A[3]
LEAFY = ('twig', 'oleander', 'flame'); LIFT = np.array([2.3, 1.95, 1.5])                    # (what a leaf shows of the light: dark between its own cards, so lifted, and warmer)
LATER = ('tent', 'tentp', 'tentk', 'tentb')                                                     # what stood there at 13:28 and not yet at 11:54 (1545, 1601): no shade of it in the earlier hour; place.js hides it then
def both(pl, V, spp, seed):
    """a leaf shows what falls on either of its sides"""
    m = pl.m; names = list(m['mats']); k = np.isin(m['M'], [i for i, n in enumerate(names) if n in LEAFY]); v = np.unique(m['T'][k]); v = v[~pl.on[v]]
    if not len(v): return V
    fn = m['N'][v]; X = m['P'][v]; L, _ = pl.sc.points(X - fn * 2e-3, -fn, spp, 4, seed=seed); V = V.copy(); V[v] = (V[v] * .58 + L * .42) * LIFT; c = np.isin(m['M'], [i for i, n in enumerate(names) if n in LEAFY]); T = m['T'][c]; q = T.reshape(-1, 6)[:, [0, 1, 2, 5]] if len(T) % 2 == 0 else None
    if q is not None: V[q] = V[q] * .25 + V[q].mean(1, keepdims=True) * .75
    return V
def tidy(im, top):
    c = code(im, top) * 255; g = np.round(c[..., 1]); q = np.stack([g + np.round(c[..., 0] - c[..., 1]), g, g + np.round(c[..., 2] - c[..., 1])], -1).clip(0, 255) / 255; return (2 ** (q * RANGE) - 1) / (2 ** RANGE - 1) * top
t0 = time.time(); os.makedirs(out, exist_ok=True); only = opt('only', '')
if only != 'dai':
    g, at = griffith.around(); m2 = g.done(); M2 = dict(mats.M)
    for n in ('gan-1', 'gan-2', 'xa-1', 'xa-2', 'xa-3'): M2[n] = dict(M2[n], map=n + '-' + hs[0])            # (the page changes it with the hour: place.js)
    p2 = Place(m2, M2, out, 256, 256); p2.shapes(out + '/doi.glow', [dict(id='', eye=[0, 1.6, 0.], lo=[-1536., -300., -1536.], hi=[1536., 300., 1536.])], dict()); p2.tri = np.full((p2.H, p2.W), -1)
    for h in hs: p2.write(out + '/doi', h, np.zeros((p2.H, p2.W, 3), np.float32), light.around(h, m2, at) * light.EXPO[h], scale=40., ref=1., q=100)
if only == 'doi': sys.exit()
g = griffith.made(); m = g.done(); base = f'{out}/dai'; MD = mats.near(); pl = Place(m, MD, out, opt('page', 2048), 4096, opt('scale', 1.))
json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids.json', 'w')); print(len(m['solids']), 'solids')
pl.shapes(base + '.glow', [dict(id='', eye=[0, 14.5, -12.], lo=[-6000.] * 3, hi=[6000.] * 3)], dict())
if '--shapes' in F: sys.exit()
MD['seam']['gflag'] = SKIP                                                                # (a sheet's corners lie under the seams: they would be dark)
for h in hs:
    for n in LATER: MD[n]['gflag'] = SKIP if h == 'trua' else 0
    t = time.time(); q = light.hour(h); pl.scene(q['sun'], q['sky'], (), (), .5); im, V = pl.light(a, max(opt('least', 16), a), 5)
    if b: im, V = pl.again(im, V, b, max(24, b // 2))
    V = both(pl, V, max(opt('least', 16), (b or a) // 2), 9); k = light.EXPO[h]; top = min(float(np.percentile((im * k)[pl.tri >= 0].max(1), 99.9)) * 1.3, 40.); pl.write(base, h, tidy(im * k, top), V * k, scale=top, q=100); print(h, round(time.time() - t), 's', 'top %.2f' % top, flush=True)
print('all', round(time.time() - t0), 's')
