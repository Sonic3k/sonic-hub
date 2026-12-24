"""python3 what.py <W|E> z0,z1 x,y …: which piece of the model stands at a spot of a street sheet (seesides.py): its maker, material, place"""
import sys, json; from seesides import *
side = sys.argv[1]; z0, z1 = [float(v) for v in sys.argv[2].split(',')]; f = W_ if side == 'W' else E_; J = json.load(open('/home/claude/ways/chainvb.json'))['2017']; cams = [(v[0] - 2.25, v[1] + .45) for v in J.values() if v[2].startswith('2017') and (v[0] > 19 or v[1] < -60)]
k = B.outside_all(2013); m = k.done(); T = m['P'][m['T']]; tags = [t[0] for t in k.tags]; nt = np.concatenate([np.full(n, i) for i, (_, n) in enumerate(k.tags)]); names = list(m['mats'])
P0, P1 = np.array([f(z0), z0]), np.array([f(z1), z1]); e = (P1 - P0) / np.linalg.norm(P1 - P0); n = np.array([-e[1], e[0]]); Tt = np.array([(np.array(c) - P0) @ e for c in cams])
for a in sys.argv[3:]:
    x, y = [float(v) for v in a.split(',')]; c = cams[int(np.argmin(abs(Tt - x)))]; o = np.array([c[0], G + 2.72, c[1]]); q = P0 + e * x; p = np.array([q[0], G + y + .22, q[1]]); d = p - o; d /= np.linalg.norm(d)
    A, U, V = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; h = np.cross(d, V); det = (U * h).sum(1); s = o - A; u = (s * h).sum(1) / det; w = np.cross(s, U); v = (w @ d) / det; t = (V * w).sum(1) / det; ok = (abs(det) > 1e-12) & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .05); i = np.flatnonzero(ok); i = i[np.argsort(t[i])][:3]
    print(a, [(tags[nt[j]], names[m['M'][j]], np.round(o + d * t[j], 2).tolist()) for j in i])
