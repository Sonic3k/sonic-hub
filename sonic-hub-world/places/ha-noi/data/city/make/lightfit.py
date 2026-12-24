"""python3 lightfit.py : the city's quick light (engine/city/work.js: lighter) laid beside the light that was traced for the estate, at the same spots of its street, fronts and roofs: what the quick one has to be multiplied by"""
import sys; sys.path.insert(0, '/home/claude/hn/make'); sys.path.insert(0, '/home/claude/vb/make')
import numpy as np, refit
src = open('/home/claude/hn/make/groundlight.py').read().replace('np.clip(1 - l[:, 1], 0, 1)', 'np.clip(l[:, 1], 0, 1)'); ns = {'__name__': 'x'}; exec(src, ns)
G = -13.4; M = 150; CS = 2; X0, Z0 = -160., -160.; N = 200
def raster():
    h, b = refit.load('/home/claude/vb/out/fin/far.glow'); g = np.zeros((N, N), np.float32)
    for q in h['meshes']:
        if h['mats'][q['mat']]['id'] in ('leaves', 'frond', 'asphalt', 'cl', 'me', 'railnet', 'chrome', 'mt'): continue
        P = refit.points(b, q); T = refit.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(int); t = P[T]; A = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; n = np.clip((A / .5).astype(int), 1, 4000); r = np.random.default_rng(1); i = np.repeat(np.arange(len(T)), n); a, c = np.sqrt(r.random(len(i))), r.random(len(i)); p = t[i, 0] * (1 - a)[:, None] + t[i, 1] * (a * (1 - c))[:, None] + t[i, 2] * (a * c)[:, None]
        u, v = ((p[:, 0] - X0) / CS).astype(int), ((p[:, 2] - Z0) / CS).astype(int); m = (u >= 0) & (v >= 0) & (u < N) & (v < N); np.maximum.at(g, (v[m], u[m]), p[m, 1] - G)
    g[g < 2.2] = 0; return g
STEPS = [2.5, 4, 6, 9, 13, 18, 25, 34, 46, 62, 84, 112, 146]; DIRS = [(np.cos((k + .5) / 12 * 2 * np.pi), np.sin((k + .5) / 12 * 2 * np.pi)) for k in range(12)]
def quick(g, P, Nn, sun):
    x, y, z = P[:, 0], P[:, 1] - G, P[:, 2]; up = Nn[:, 1] > .7; at = lambda a, b: (lambda c, r: np.where((c < 0) | (r < 0) | (c >= N) | (r >= N), 0, g[np.clip(r, 0, N - 1), np.clip(c, 0, N - 1)]))(np.floor((a - X0) / CS).astype(int), np.floor((b - Z0) / CS).astype(int)); hn = np.hypot(Nn[:, 0], Nn[:, 2]) + 1e-9; nx, nz = Nn[:, 0] / hn, Nn[:, 2] / hn; s = np.zeros(len(P)); w = np.zeros(len(P)); T = []
    for dx, dz in DIRS:
        c = np.where(up, 1, dx * nx + dz * nz); t = np.zeros(len(P))
        for d in STEPS: t = np.maximum(t, (at(x + dx * d, z + dz * d) - y) / d)
        sn = t / np.sqrt(1 + t * t); ok = c > .02; s += np.where(ok, np.where(up, 1 - sn * sn, c * (1 - sn)), 0); w += np.where(ok, np.where(up, 1, c), 0); T.append(sn)
    o = s / np.maximum(w, 1e-9); sx, sy, sz = sun; hl = np.hypot(sx, sz); v = np.where(up, sy, sx * nx + sz * nz); q = sy / hl; e = np.ones(len(P)); d = 2.
    while d < 150: h = at(x + sx / hl * d, z + sz / hl * d) - (y + q * d); e = np.minimum(e, np.clip(1 - h / 1.5, 0, 1)); d += 2 if d < 30 else 5
    return o, np.maximum(0, v) * e, np.array(T)
H = dict(sang=dict(g=22, up=(.322, .495, .747), n=(.275, .336, .409), e=(.283, .342, .413), s=(.18, .26, .36), w=(.18, .26, .36), sun=((.625, .53, -.573), (5.2, 4.6, 3.6))), chieu=dict(g=34, up=(.491, .554, .716), n=(.263, .293, .356), e=(.154, .206, .296), s=(.326, .342, .389), w=(.801, .714, .642), sun=((-.991, .098, .095), (3.3, 2.6, 1.75))))
if __name__ == '__main__':
    g = raster(); lum = np.array([.3, .59, .11]); rng = np.random.default_rng(3)
    for hour, q in H.items():
        P, Nn, V, Mt = ns['strewn'](hour, 2.); lu = V @ lum; keep = (P[:, 0] > -40) & (P[:, 0] < 50) & (P[:, 2] > -75) & (P[:, 2] < 75) & ~np.isin(Mt, ['leaves', 'frond', 'bark']) & (P[:, 1] > G - .1)
        o, su, T = quick(g, P[keep] + Nn[keep] * [.9, .1, .9], Nn[keep], q['sun'][0]); L = lu[keep]; n = Nn[keep]; p = P[keep]; mt = Mt[keep]; sky = np.where(n[:, 1] > .7, np.dot(q['up'], lum), np.where(abs(n[:, 0]) > abs(n[:, 2]), np.where(n[:, 0] > 0, np.dot(q['e'], lum), np.dot(q['w'], lum)), np.where(n[:, 2] > 0, np.dot(q['s'], lum), np.dot(q['n'], lum)))) * q['g']; S = np.dot(q['sun'][1], lum) * q['g']
        print(hour, 'sun squarely', round(S, 1), 'samples', len(L))
        for nm, m in (('street, up', (n[:, 1] > .9) & np.isin(mt, ['asphalt', 'hexpave', 'pave', 'concrete']) & (p[:, 1] < G + .5) & (p[:, 0] > 14)), ('roofs, up', (n[:, 1] > .9) & (p[:, 1] > G + 9)), ('fronts W', (n[:, 0] < -.9) & (p[:, 0] > 22)), ('fronts E', (n[:, 0] > .9)), ('fronts N', n[:, 2] < -.9), ('fronts S', n[:, 2] > .9)):
            sh = m & (su < .02); b = np.digitize(o[sh], [.1, .2, .3, .4, .5, .6, .7, .8, .9]); print('  %-11s' % nm, 'in shade: openness → traced / open sky', ' '.join(f'{(k + .5) / 10:.2f}:{np.median(L[sh][b == k] / sky[sh][b == k]):.2f}({(b == k).sum()})' for k in range(10) if (b == k).sum() > 12)); li = m & (su > .3); print('  %-11s' % '', 'in the sun:', li.sum(), 'traced - sky part, over the sun', np.round(np.percentile((L[li] - sky[li] * o[li]) / (S * su[li]), [25, 50, 75]), 2) if li.sum() > 10 else '')
