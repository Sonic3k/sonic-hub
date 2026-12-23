"""python3 probe.py <set> <hour> x,y,z[,nx,ny,nz] …: the light written down nearest a point (the page's own numbers)"""
import sys, numpy as np, cv2, refit
D = {'far': 'hn', 'home': 'hn', 'xe': 'hn', 'fifth': 'hn2', 'lower': 'hn2'}; import os; W3 = lambda n, h: 'w3' if os.path.exists(f'/home/claude/vb/out/w3/{n}-{h}.glow') else D.get(n, 'w2')
def at(name, hour, pts):
    d = '/home/claude/vb/out/' + D.get(name, 'w2') + '/'; h, b = refit.load(d + name + '.glow'); d = '/home/claude/vb/out/' + W3(name, hour) + '/'; hv, bv = refit.load(f'{d}{name}-{hour}.glow'); s = hv['scale'] / (2 ** 16 - 1); pg = cv2.imread(f'{d}{name}-{hour}.webp')[:, :, ::-1]; H, W = pg.shape[:2]; n = h['nv']; a = refit.unstep(bv, 0, np.uint8, n, 3); a[:, 0] += a[:, 1]; a[:, 2] += a[:, 1]; out = []
    for p in pts:
        q0, nn = np.array(p[:3]), (np.array(p[3:6]) if len(p) > 3 else None); best = (1e9,)
        for q in h['meshes']:
            lo, hi = np.array(q['box'][:3]), np.array(q['box'][3:])
            if ((q0 < lo - .1) | (q0 > hi + .1)).any() or q['node'] >= 0: continue
            P = refit.points(b, q); I = refit.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3); A, B, C = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]; g = np.cross(B - A, C - A); l = np.linalg.norm(g, axis=1); g = g / np.maximum(l, 1e-12)[:, None]
            dist = np.abs(((q0 - A) * g).sum(1)); r = q0 - ((q0 - A) * g).sum(1)[:, None] * g; e = lambda u, v: (np.cross(v - u, r - u) * g).sum(1) >= -1e-6 * 1; ok = e(A, B) & e(B, C) & e(C, A) & (dist < .08)
            if nn is not None: ok &= (g @ nn) > .5
            for k in np.where(ok)[0]:
                if dist[k] < best[0]: best = (dist[k], q, k, r[k], (A[k], B[k], C[k]), I[k])
        if best[0] > 1: out.append(None); continue
        _, q, k, r, (A, B, C), I = best; T = np.stack([B - A, C - A], 1); uv = np.linalg.lstsq(T, r - A, rcond=None)[0]; w = np.array([1 - uv.sum(), *uv]); L = refit.arr(b, q, 'l', np.uint16, 2)[I] / 65535.
        if L[:, 0].max() > .9999: c = w @ a[q['v0'] + I]
        else: x = w @ L; c = pg[min(H - 1, int(x[1] * H)), min(W - 1, int(x[0] * W))]
        out.append((h['mats'][q['mat']]['id'], q.get('zone', ''), ((2. ** (c / 255. * 16) - 1) * s).round(4)))
    return out, hv
if __name__ == '__main__':
    P = [[float(v) for v in a.split(',')] for a in sys.argv[3:]]; o, hv = at(sys.argv[1], sys.argv[2], P); print('refs', hv.get('refs'), 'ref', hv.get('ref'), 'scale', hv['scale'])
    for p, r in zip(P, o): print(p, r)
