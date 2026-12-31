"""python3 bake.py <hours> <spp first> <spp second> <out folder> [--shapes] [--page=2048] [--scale=1] [--least=24] [--only=vuon|quanh]: the park's shapes and their light at each hour. Two files: `vuon` (the park and what stands in it), its light followed ray by ray; `quanh` (what lies round it, around.py), its light reckoned (light.py reckoned).
The tracer: places/van-bao-507/data/rt (or where GLOW_RT says it was built); the kit and the packer: places/south-bay/data/att. Pictures first: python3 tex.py <out folder>"""
import sys, os, json, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from glowpack import *; from kit import Kit; import veterans, around, mats, light
F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; opt = lambda n, d: type(d)(next((f.split('=')[1] for f in F if f.startswith(f'--{n}=')), d)); hs, a, b, out = A[0].split(','), int(A[1]), int(A[2]), A[3]
LEAFY = ('bough', 'tuft'); LIFT = dict(chieu=np.array([1.75, 1.75, 1.5]), lan=np.array([1.7, 1.7, 1.5]))             # (what a leaf shows of the light: dark between its own cards, so lifted)
def both(pl, V, spp, seed, lift):
    """a leaf shows what falls on either of its sides; a spray of six corners is evened out"""
    m = pl.m; names = list(m['mats']); k = np.isin(m['M'], [i for i, n in enumerate(names) if n in LEAFY]); T = m['T'][k]; v = np.unique(T); v = v[~pl.on[v]]
    if not len(v): return V
    fn = m['N'][v]; X = m['P'][v]; L, _ = pl.sc.points(X - fn * 2e-3, -fn, spp, 4, seed=seed); V = V.copy(); V[v] = (V[v] * .6 + L * .4) * lift; q = T.reshape(-1, 12); q = np.stack([np.unique(r) for r in q]) if len(T) % 4 == 0 else None
    if q is not None and q.shape[1] == 6: V[q] = V[q] * .3 + V[q].mean(1, keepdims=True) * .7
    return V
def tidy(im, top):
    c = code(im, top) * 255; g = np.round(c[..., 1]); q = np.stack([g + np.round(c[..., 0] - c[..., 1]), g, g + np.round(c[..., 2] - c[..., 1])], -1).clip(0, 255) / 255; return (2 ** (q * RANGE) - 1) / (2 ** RANGE - 1) * top
t0 = time.time(); os.makedirs(out, exist_ok=True); only = opt('only', '')
if only != 'vuon':
    g = Kit(lm=0); at = around.build(g); m2 = g.done(); p2 = Place(m2, mats.M, out, 256, 256); p2.shapes(out + '/quanh.glow', [dict(id='', eye=[0, 1.6, 40.], lo=[-3500., -60., -3500.], hi=[3500., 90., 3500.])], dict()); p2.tri = np.full((p2.H, p2.W), -1); leaf = np.zeros(len(m2['P']), bool); leaf[at['leaf'][0]:at['leaf'][1]] = True
    for h in hs: p2.write(out + '/quanh', h, np.zeros((p2.H, p2.W, 3), np.float32), light.reckoned(h, m2['P'], m2['N'], leaf), scale=12., ref=1., q=100)
if only == 'quanh': sys.exit()
g = veterans.made(); m = g.done(); base = f'{out}/vuon'; pl = Place(m, mats.M, out, opt('page', 2048), 4096, opt('scale', 1.))
json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids.json', 'w')); print(len(m['solids']), 'solids')
pl.shapes(base + '.glow', [dict(id='', eye=[-8, 1.7, 60.], lo=[-3500., -60., -3500.], hi=[3500., 90., 3500.])], dict())
if '--shapes' in F: sys.exit()
for h in hs:
    t = time.time(); q = light.hour(h); pl.scene(q['sun'], q['sky'], (), (), .5); im, V = pl.light(a, max(opt('least', 16), a), 5)
    if b: im, V = pl.again(im, V, b, max(24, b // 2))
    V = both(pl, V, max(opt('least', 16), (b or a) // 2), 9, light.LIFT[h] if hasattr(light, 'LIFT') else LIFT[h]); top = min(float(np.percentile(im[pl.tri >= 0].max(1), 99.9)) * 1.3, 40.); pl.write(base, h, tidy(im, top), V, scale=top, q=100); print(h, round(time.time() - t), 's', 'top %.2f' % top, flush=True)
print('all', round(time.time() - t0), 's')
