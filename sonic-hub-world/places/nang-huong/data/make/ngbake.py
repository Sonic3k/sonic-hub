"""python3 ngbake.py <set> <hours> <spp> <out> [--shapes]: one set of what stands out of doors (ngo: the lane; ngsan: the compound; ngct: the towers), lit among the others, weathered, written for the page"""
import sys, os, json, time; sys.path[:0] = ["/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make", "/home/claude/nh/make"]
from ngplan import *; import ngo, ngsan, ngct, ngtau, nglight as NG, grime; from ngmats import M; from glowpack import *; from evenout import evenout; from ngplan import _c, _s
SETS = dict(ngo=ngo.ngo, ngsan=ngsan.ngsan, ngct=ngct.ngct, ngtau=ngtau.ngtau); W0 = dict(ngo=2048, ngsan=2048, ngct=2048, ngtau=1024); SC = dict(ngo=1.6, ngsan=1.5, ngct=1.35, ngtau=1.); DIRT = dict(ngo=.75, ngsan=.6, ngct=.22, ngtau=.16)
LEDGE = dict(ngo=[G0 + y for y in (3.4, 6.7, 10., 13.3)], ngsan=[G0 + y for y in (3.4, 6.7, 10.)], ngct=[G0 + 14.3 + 3.4 * i for i in range(0, 17, 3)], ngtau=[G0 + 10.4]); NAME = dict(ngo='nh-ngo', ngsan='nh-san', ngct='nh-toa', ngtau='nh-tau')
def inside_walls(m, Ms):
    """leaves that stick through a wall or a parapet are drawn as nothing (their four corners in one point; their light stays where it is)"""
    from embreex.rtcore_scene import EmbreeScene; from embreex.mesh_construction import TriangleMesh
    name = lambda q: np.array([n.split('#')[0] for n in q['mats']])[q['M']]; v = np.unique(m['T'][name(m) == 'leaves']); assert len(v) % 4 == 0; q = v.reshape(-1, 4); P = m['P']; sc = EmbreeScene(); TriangleMesh(sc, np.concatenate([x['P'][x['T'][np.isin(name(x), ('stucco', 'ctwall', 'ctcream', 'ctpink', 'ctpale'))]] for x in Ms]).astype(np.float32)); bad = np.zeros(len(q), bool)
    for i, j in ((0, 2), (1, 3), (0, 1), (2, 3)): a, d = P[q[:, i]], P[q[:, j]] - P[q[:, i]]; l = np.linalg.norm(d, axis=1); h = sc.run(a.astype(np.float32), (d / np.maximum(l, 1e-9)[:, None]).astype(np.float32), query='DISTANCE'); bad |= h < l
    P = P.copy(); P[q[bad]] = P[q[bad]].mean(1, keepdims=True); print(int(bad.sum()), 'of', len(q), 'sprays stood in a wall'); m['P'] = P
def eyes(sc, base, h):
    """how far a camera would open at each spot toward the four winds of the region: by the middle of what it sees, never so far that the bright walls go white (van-bao-507/data/make/bake_out.py)"""
    from glow import look; o = {}
    for q, (a, o_) in EYES.items():
        x, z = region(a, o_); e = np.array([x, G0 + (1.05 if q == 'sanh' else .1) + 1.5, z]); r = []
        for w in (0, 90, 180, 270): t = np.radians(w); im, _, _, dep = sc.image(e, look(e, (e[0] + np.sin(t), e[1] + .02, e[2] - np.cos(t))), 60, 96, 64, None, 40, 5); l = np.maximum(im @ [.3, .59, .11], 1e-6) * base; near = np.asarray(dep) < 200; m = near if near.mean() > .15 else np.ones(l.shape, bool); v = np.exp(np.log(l[m]).mean() * .7 + np.log(np.percentile(l[m], 80)) * .3); a1 = (.17 / v) ** .78; a2 = .95 / np.percentile(l[m], 95); r.append(round(float(np.clip((a1 ** -3 + a2 ** -3) ** (-1 / 3), .02, 3.2 if h == 'toi' else 2.4)), 3))
        o[q] = r
    return o
if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if a[:2] != '--']; n, hs, spp, out = A[0], A[1].split(','), int(A[2]), A[3]; t = time.time(); os.makedirs(out, exist_ok=True); Ms = {q: f().done() for q, f in SETS.items()}; m = Ms[n]; pl = Place(m, M, '/home/claude/nh/make/tex', W0[n], 4096, SC[n], None); base = f'{out}/{NAME[n]}'
    if '--shapes' in sys.argv: P0 = m['P']; inside_walls(m, Ms.values()); pl.shapes(base + '.glow'); m['P'] = P0; json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids-{n}.json', 'w'))
    for h in [q for q in hs if q != '-']:
        q = NG.hour(h); L = sum((lampsof(x, NG.LAMPS[h]) for x in Ms.values()), []); pl.scene(q['sun'], q['sky'], L, (), 0, others=[x for k_, x in Ms.items() if k_ != n]); im, V = pl.light(spp, max(24, spp), 5); im = evenout(pl, im, [(('stucco', 'ctwall', 'ctcream', 'ctpink', 'ctpale', 'lobbyw', 'lobbytile'), None, 3., .30), (('stucco', 'lobbyw'), 'down', 3., .30)], 5, 8); (r, c), P_, N_, M_, ok = pl.where(); df = np.asarray(grime.factor(P_, N_, M_, m['mats'], ledges=LEDGE[n], strength=DIRT[n])); dx, dz = P_[:, 0] - FC[0], P_[:, 2] - FC[1]; ins = (dx * _s + dz * _c < -.06) & (dx * _s + dz * _c > -9) & (np.abs(dx * _c - dz * _s) < 18.7) & (P_[:, 1] < G0 + 5); df[ins] = 1; im[r, c] *= df;        # (no weather in the tower's own passages)
        g = NG.EXPO[h] * np.array(NG.WB[h], np.float32); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); ex = dict(eye=eyes(pl.sc, NG.EXPO[h], h)) if n == 'ngsan' else {}; ex and print(ex, flush=True); pl.write(base, h, im * g, V * g, scale=top, lamps=NG.GLOW[h], q=88, extra=ex); print(n, h, round(time.time() - t), 's top %.1f' % top, flush=True)
