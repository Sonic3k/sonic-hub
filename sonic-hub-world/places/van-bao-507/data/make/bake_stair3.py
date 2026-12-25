"""python3 bake_stair3.py <hours> <spp> <out folder> [page width] [--shapes] [--second]: the home at staircase 3, its shapes and its light at each hour, as files for the page; --second: once more from the light the first run left (glowpack: again), nearly free of grain"""
import sys, light, stair3 as T; from flatall import *; from glowpack import *; M = T.M
FLAG = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; hs, spp, out = A[0].split(','), int(A[1]), A[2]; W = int(A[3]) if len(A) > 3 else 2048
EX = dict(sang=30., chieu=34., toi=105.); GLOW = dict(sang={}, chieu=dict(tube=5, tubeb=5, tubep=3), toi=dict(tube=6, tubeb=6, tubep=6, win=.9))
ROOMS = [('hall', (2.9, 1.5, -.6)), ('living', (2.0, 1.5, 2.3)), ('back', (1.9, 1.6, 6.5)), ('loggia', (2.2, 1.6, 8.55))]
# where things take their reflections from: each room's own picture, seen from its middle. (The street's plain surroundings, bright as a day outside, laid a white veil on every varnish by day.)
ZONES = [('hall', (2.9, 1.5, -.6), [T.HW, T.HY, T.HN], [T.W, T.H, -.11]), ('living', (1.9, 1.45, 2.35), [0, 0, 0], [T.W, T.H, T.D]), ('back', (1.9, 1.5, 6.3), [0, T.ST, T.P1], [T.W, T.H, T.B1]), ('loggia', (1.9, 1.55, 8.57), [0, T.ST, T.L0], [T.W, T.H, T.L1])]
class Zoner:
    names = [''] + [z[0] for z in ZONES]
    def __call__(s, c, m):
        o = np.digitize(c[:, 2], (-.06, (T.D + T.P1) / 2, (T.B1 + T.L0) / 2)) + 1; o[(c[:, 2] > T.L1 + .25) | (c[:, 0] < -.3) | (c[:, 0] > T.W + .3) | (c[:, 2] < T.HN - .3)] = 0; return o
def eyes(sc, g):
    """how far an eye opens in each room toward the four winds: the flat's own rule (zones.py: apertures)"""
    o = {}
    for n, e in ROOMS:
        q = []
        for a in np.radians((0, 90, 180, 270)): im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
        o[n] = [round(float(np.clip((.17 / (v * g)) ** .72, .22, 7)), 3) for v in q]
    return o
def calm(im, V, im1, V1, T, k=1.35):
    """the second look takes the light written on what a ray meets, also where that was only filled in, under a ball or behind a socket's plate: a line of light ran along such edges. Nothing may be brighter than the first look had it thereabouts"""
    e = .02 * float(np.median(im1[im1.max(2) > 0])); im = np.minimum(im, k * cv2.dilate(im1, np.ones((7, 7), np.uint8)) + e); top = V1.copy()
    for a, b in ((0, 1), (1, 2), (2, 0)): np.maximum.at(top, T[:, a], V1[T[:, b]]); np.maximum.at(top, T[:, b], V1[T[:, a]])
    return im, np.minimum(V, k * top + e)
def once(m):
    """cloth, film and paper are drawn from both sides; where a shape laid them down twice, back to back, the two fought for every pixel: the first one stays"""
    two = np.array([bool(M[n.split('#')[0]].get('two')) for n in m['mats']]); P = np.round(m['P'] * 5000).astype(np.int64); U, k = np.unique(P, axis=0, return_inverse=True); T_ = np.sort(k.ravel()[m['T']], 1); w = np.flatnonzero(two[m['M']]); _, first = np.unique(np.column_stack([T_[w], m['M'][w]]), axis=0, return_index=True); keep = np.ones(len(m['T']), bool); keep[np.setdiff1d(w, w[first])] = False
    n = len(keep)
    for q in list(m):
        if isinstance(m[q], np.ndarray) and len(m[q]) == n and q != 'P': m[q] = m[q][keep]
    print((~keep).sum(), 'faces laid twice'); return m
os.makedirs(out, exist_ok=True); t = time.time(); m = once(T.home3().done()); pl = Place(m, M, '/home/claude/vb/make/tex', W, 4096, 2.0, Zoner()); base = f'{out}/nha'; pl.shapes(base + '.glow', [dict(id=n, eye=list(e), lo=lo, hi=hi) for n, e, lo, hi in ZONES]); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open('/home/claude/vb/out/solids-nha.json', 'w'))
if '--shapes' in FLAG: sys.exit()
for h in hs:
    q = light.hour(h); pl.scene(None if h != 'sang' else q['sun'], q['sky'] * (.22 if h == 'toi' else 1), lampsof(m, T.LAMPS[h]), T.portals(), .3); 
    if '--second' in FLAG: z = np.load(f'/home/claude/vb/out/light-nha-{h}.npz'); pl.tri = z['tri']; im, V = calm(*pl.again(z['im'].astype(np.float32), z['V'], spp, max(48, spp // 2)), z['im'].astype(np.float32), z['V'], m['T'])
    else: im, V = pl.light(spp, max(32, spp // 2), 7)
    np.savez(f'/home/claude/vb/out/light-nha-{h}' + ('-2' if '--second' in FLAG else '') + '.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri); g = EX[h]
    top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=(e := eyes(pl.sc, g)))); print(h, round(time.time() - t), 's', e, flush=True)
