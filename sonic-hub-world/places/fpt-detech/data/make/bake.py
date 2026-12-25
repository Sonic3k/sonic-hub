"""python3 bake.py <set,…> <hours,…> [spp] [out folder] [again [x0,z0,x1,z1;…]]: a set of rooms and how light falls in it, as files for the page (engine/glow.js reads them)"""
import base, sys, os, json, time, ctypes, cv2, numpy as np
from glowpack import *; from glow import look; import skins, lights, after; from plan import *
M = skins.M; W = {'sanh': 2048, 'tren': 2048, 'cangtin-2009': 2048, 'cangtin-2012': 2048}                                          # the page's width, else 1024
G_, U_ = (0., H), (UP, UP + U.H)
Z = dict(  # where a thing takes its reflections from, and where the eye is asked how open it is: name, x0, z0, x1, z1, (foot, ceiling), eye
 sanh=[('sanh', -6.7, -4.74, 7.2, 10.6, G_, (0, 1.6, 2.2)), ('phucvu', -15.2, -4.9, -6.7, 4.6, G_, (-8.0, 1.5, 0)), ('cho', -15.2, 4.6, -4.2, 12.95, G_, (-9.8, 1.5, 8.6)), ('hanhlang', X0, -7.3, 9.5, -4.9, G_, (-8, 1.5, -6.1)), ('loibac', 9.5, -20.96, 14.2, -4.9, G_, (13, 1.5, -12.6)), ('cuakinh', 8.5, -23.66, 14.2, -20.96, G_, (10.6, 1.5, -22.3)),
  ('phongkinh', 7.2, -4.9, 12.0, 3.85, G_, (9.5, 1.5, 1.6)), ('loidong', 7.2, 3.85, 27.8, 5.86, G_, (16.5, 1.5, 4.85)), ('banlamviec', 4.2, 5.86, 12.0, 12.95, G_, (8.6, 1.5, 9.4)), ('thang', -2.85, -26.7, 11.65, -16.6, (0., 9.2), (5.6, 1.6, -21.4))],
 phong=[('phong', *(R1.X[0], R1.Z[0], R1.X[1], R1.Z[1]), G_, (-10.6, 1.5, -11.6))],
 tren=[('dauthang', T.XS[2], -26.0, 8.2, -17.75, U_, (5.0, UP + 1.5, -20.8)), ('loitren', 3.8, -35.7, 5.4, -26.0, U_, (4.6, UP + 1.5, -29.5)), ('hanhlangtren', X0, 3.2, 4.6, 5.6, U_, (-4.5, UP + 1.5, 4.4)), ('hanhlangdong', 9.86, 3.6, X1, 5.9, U_, (17.0, UP + 1.5, 4.75)), ('lop225', *U.A, U_, (-1.3, UP + 1.5, 10.0))])
Z['lop-2010'] = Z['bao-ve-2012'] = [('lop', R2.X[0], R2.Z[0], R2.X[1], R2.Z[1], G_, (-17.6, 1.5, -10.4))]; Z['cangtin-2009'] = Z['cangtin-2012'] = [('cangtin', 2.2, -4.7, 12.0, 12.95, U_, (6.8, UP + 1.5, .9)), ('cangtinbac', -1.3, -17.75, 9.86, -4.7, U_, (6.3, UP + 1.5, -9.8)), ('goc', 8.2, -27.3, 14.4, -11.0, U_, (11.8, UP + 1.5, -17.4))]
after.THRU.clear(); after.THRU.update(blind=(.30, (.95, 1.05, 1.)), blindt=(.22, (.75, 1.1, 1.08)), blindp=(.30, (.98, 1.05, 1.)), blindw=(.45, (1., 1., 1.)), dieff=(.25, (1.05, 1.1, .6)), dieffb=(.18, (.95, 1.1, .55)), lilyleaf=(.18, (.95, 1.1, .55)), dracaena=(.2, (.95, 1.1, .55)), zzleaf=(.2, (.95, 1.1, .55)), petal=(.3, (1., 1., .9)))
after.PLAIN = ('cream', 'creamw', 'white2', 'lime', 'dado', 'orange', 'plaster', 'clad', 'greyband', 'ceiltile', 'wainscot', 'paletile', 'rose', 'darkboard')
class Zoner:
    def __init__(s, z): s.z = z; s.names = [''] + [q[0] for q in z]
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, z0, x1, z1, (y0, y1), e) in enumerate(s.z): o[(c[:, 0] >= x0 - .06) & (c[:, 0] < x1 + .06) & (c[:, 2] >= z0 - .06) & (c[:, 2] < z1 + .06) & (o == 0)] = i + 1
        dull = np.array([M[n].get('rough', .6) > .5 and not M[n].get('metal') for n in m['mats']]); o[dull[m['M']]] = 0; return o
def heads(z): return [dict(id=n, eye=list(e), lo=[x0, y0, z0], hi=[x1, y1, z1]) for n, x0, z0, x1, z1, (y0, y1), e in z]
def apertures(sc, z, g):
    o = {}
    for n, x0, z0, x1, z1, y, e in z:
        q = []
        for h in (0, 90, 180, 270): a = np.radians(h); im, *_ = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 5); l = np.maximum(im @ [.3, .59, .11], 1e-5); l = l[np.isfinite(l)]; q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
        o[n] = [round(float(np.clip((.27 / (v * g)) ** .72, .3, 6)), 3) for v in q]
    return o
def whole(m, V):
    """a corner or two in ten thousand come back as no number (a ray along a face): they take what the others of their triangles have"""
    bad = ~np.isfinite(V).all(1)
    if bad.any():
        T = m['T']; V = V.copy()
        for i in np.flatnonzero(bad): q = np.unique(T[(T == i).any(1)]); q = q[~bad[q]]; V[i] = V[q].mean(0) if len(q) else np.nanmedian(V, 0)
        print(f'  {bad.sum()} corners mended', flush=True)
    return V
def finish(name, h, pl, m, im, V, b):
    """what is worked on the light once it has been followed, and the files of an hour"""
    V = whole(m, V); g = lights.EXPO[h]; ap = apertures(pl.sc, Z[name], g); im, V = after.through(pl, im, V); im = after.even(pl, im); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(b, h, im * g, V * g, scale=top, q=100, lamps=lights.GLOW[h], extra=dict(eye=ap)); return ap
def part(pl, m, im, V, boxes, spp=1200):
    """what stands in these boxes (x0, z0, x1, z1) followed anew, all else as it was: for a lamp that was moved. Each spot takes the mean of the near ones that face the same way, so one caught inside something takes theirs"""
    from scipy.spatial import cKDTree; ins = lambda X: np.any([(X[:, 0] > a) & (X[:, 2] > b) & (X[:, 0] < c) & (X[:, 2] < d) for a, b, c, d in boxes], 0); im, V = im.copy(), V.copy()
    def lit(X, N, n): L, b = pl.sc.points(X, N, n, 5); g = (b < .35) & np.isfinite(L).all(1); q = np.c_[X, N * 2]; d, j = cKDTree(q[g]).query(q, k=min(12, int(g.sum()))); e = np.exp(-(d / np.maximum(.05, d[:, :1] * 1.5)) ** 2)[..., None]; return (L[g][j] * e).sum(1) / e.sum(1)
    (r, c), X, N, mi, _ = pl.where(); w = ins(X); r, c = r[w], c[w]; im[r, c] = lit(X[w] + N[w] * 6e-4, N[w], spp); on = pl.tri >= 0; k = np.zeros(on.shape, np.uint8); k[r, c] = 1; k = (cv2.dilate(k, np.ones((9, 9), np.uint8)) > 0) & ~on; im[k] = fill(im, on, 4)[k]       # (and the seams round them)
    i = np.flatnonzero(~pl.on & ins(m['P'])); T = m['T']; q = np.zeros((len(m['P']), 3)); n = np.zeros(len(q)); [(np.add.at(q, T[:, j], m['P'][T].mean(1)), np.add.at(n, T[:, j], 1)) for j in range(3)]; P = m['P'][i]; V[i] = lit(P + (q[i] / np.maximum(n[i], 1)[:, None] - P) * .06 + m['N'][i] * 6e-4, m['N'][i], spp // 2); print(f'  followed anew: {len(r)} points of the page, {len(i)} corners', flush=True); return im, V
def bake(name, hours, spp, out, again=False, boxes=()):
    """again: the light as it was followed last time (kept beside the working folder), only finished anew; with boxes: what stands in them followed anew too"""
    import see; t = time.time(); k = see.make(name); m = k.done(); os.makedirs(out, exist_ok=True); pl = Place(m, M, base.TEX, W.get(name, 1024), 2048, 1 if name == 'sanh' else 1.3, Zoner(Z[name])); b = f'{out}/{name}'; pl.shapes(b + '.glow', heads(Z[name])); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'{out}/{name}-solids.json', 'w'))
    for h in hours:
        q = lights.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, lights.LAMPS[h]), lights.portals(name), .35); keep = f'{base.OUT}/light-{name}-{h}.npz'
        if again: d = np.load(keep); im, V, pl.tri = d['im'].astype(np.float32), d['V'], d['tri']; assert len(V) == len(m['P']), 'other shapes than the light was followed on'
        if again and boxes: im, V = part(pl, m, im, whole(m, V), boxes); np.savez(keep, im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri)
        if not again: im, V = pl.light(max(16, spp // 3), max(16, spp // 3), 5); im, V = pl.again(im, whole(m, V), spp, spp, 4); np.savez(keep, im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri)
        print(name, h, finish(name, h, pl, m, im, V, b), round(time.time() - t), 's', flush=True)
if __name__ == '__main__':
    import rooms; S_ = ['sanh', *rooms.SETS]; A = sys.argv[1:]; J = A.index('again') if 'again' in A else len(A); B = [tuple(map(float, b.split(','))) for b in ' '.join(A[J + 1:]).split(';') if b.strip()]; g_ = J < len(A); A = A[:J]
    [bake(n, A[1].split(','), int(A[2]) if len(A) > 2 else 48, A[3] if len(A) > 3 else base.WORK + '/w', g_, B) for n in (S_ if A[0] == 'all' else A[0].split(','))]
