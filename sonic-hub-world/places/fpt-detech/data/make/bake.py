"""python3 bake.py <set,…> <hours,…> [spp] [out folder] [again]: a set of rooms and how light falls in it, as files for the page (engine/glow.js reads them)"""
import base, sys, os, json, time, ctypes, numpy as np
from glowpack import *; from glow import look; import skins, lights, after; from plan import *
M = skins.M; W = {'sanh': 2048, 'tren': 2048}                                          # the page's width, else 1024
G_, U_ = (0., H), (UP, UP + U.H)
Z = dict(  # where a thing takes its reflections from, and where the eye is asked how open it is: name, x0, z0, x1, z1, (foot, ceiling), eye
 sanh=[('sanh', -6.7, -4.74, 7.2, 10.6, G_, (0, 1.6, 2.2)), ('phucvu', -15.2, -4.9, -6.7, 4.6, G_, (-8.0, 1.5, 0)), ('cho', -15.2, 4.6, -4.2, 12.95, G_, (-9.8, 1.5, 8.6)), ('hanhlang', -27.55, -7.3, 8.6, -4.9, G_, (-8, 1.5, -6.1)), ('loi', 7.2, 4.3, 22.8, 12.95, G_, (17.5, 1.5, 11.4)), ('phongkinh', 7.2, -4.9, 12.0, 4.3, G_, (9.5, 1.5, 1.6)), ('thang', 22.8, 6.2, 33.95, 12.95, (0., 7.1), (26.2, 1.6, 9.4))],
 phong=[('phong', *(R1.X[0], R1.Z[0], R1.X[1], R1.Z[1]), G_, (-10.6, 1.5, -11.6))], tren=[('dauthang', 22.8, 4.4, 33.95, 12.95, U_, (26.4, UP + 1.5, 8.0)), ('hanhlangtren', -9., 4.4, 8.2, 6.8, U_, (0, UP + 1.5, 5.6)), ('lop225', -1.2, 6.95, 8.05, 12.95, U_, (3.2, UP + 1.5, 10.0))])
Z['lop-2010'] = Z['bao-ve-2012'] = [('lop', R2.X[0], R2.Z[0], R2.X[1], R2.Z[1], G_, (-17.6, 1.5, -10.4))]; Z['cangtin-2009'] = Z['cangtin-2012'] = [('cangtin', 8.2, -.6, 22.65, 12.95, U_, (15.6, UP + 1.5, 6.0))]
after.THRU.clear(); after.THRU.update(blind=(.30, (.95, 1.05, 1.)), blindt=(.22, (.75, 1.1, 1.08)), blindp=(.30, (.98, 1.05, 1.)), blindw=(.45, (1., 1., 1.)), dieff=(.25, (1.05, 1.1, .6)), dracaena=(.2, (.95, 1.1, .55)), zzleaf=(.2, (.95, 1.1, .55)), petal=(.3, (1., 1., .9)))
after.PLAIN = ('cream', 'creamw', 'white2', 'lime', 'dado', 'orange', 'plaster', 'clad', 'greyband', 'ceiltile', 'wainscot')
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
        for h in (0, 90, 180, 270): a = np.radians(h); im, *_ = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 5); l = np.maximum(im @ [.3, .59, .11], 1e-5); q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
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
def bake(name, hours, spp, out, again=False):
    """again: the light as it was followed last time (kept beside the working folder), only finished anew"""
    import see; t = time.time(); k = see.make(name); m = k.done(); os.makedirs(out, exist_ok=True); pl = Place(m, M, base.TEX, W.get(name, 1024), 2048, 1 if name == 'sanh' else 1.3, Zoner(Z[name])); b = f'{out}/{name}'; pl.shapes(b + '.glow', heads(Z[name])); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'{out}/{name}-solids.json', 'w'))
    for h in hours:
        q = lights.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, lights.LAMPS[h]), lights.portals(name), .35); keep = f'{base.OUT}/light-{name}-{h}.npz'
        if again: d = np.load(keep); im, V, pl.tri = d['im'].astype(np.float32), d['V'], d['tri']; assert len(V) == len(m['P']), 'other shapes than the light was followed on'
        else: im, V = pl.light(max(16, spp // 3), max(16, spp // 3), 5); im, V = pl.again(im, whole(m, V), spp, spp, 4); np.savez(keep, im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri)
        print(name, h, finish(name, h, pl, m, im, V, b), round(time.time() - t), 's', flush=True)
if __name__ == '__main__':
    import rooms; S_ = ['sanh', *rooms.SETS]; A = [a for a in sys.argv[1:] if a != 'again']
    [bake(n, A[1].split(','), int(A[2]) if len(A) > 2 else 48, A[3] if len(A) > 3 else base.WORK + '/w', 'again' in sys.argv) for n in (S_ if A[0] == 'all' else A[0].split(','))]
