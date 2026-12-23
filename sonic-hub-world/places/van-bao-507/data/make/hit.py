"""python3 hit.py VIEW:t x y …: what the model has under a pixel of a frame"""
import sys; sys.path.insert(0, '/home/claude/vb/sfm'); import numpy as np, around as A, yar2; A.Y2 = yar2.Y2; from quarter import *; import block32 as B, outside
k = quarter(); B.exterior(k); outside.westbalcony(k, '2013'); B.gallery(k, 5); B.stair(k, 5); B.dress5(k); [B.gallery(k, n) for n in (4, 3)]; B.stair(k, 4); m = k.done(); P, T = m['P'], m['T']; a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; e1, e2 = b - a, c - a
n, t = sys.argv[1].split(':'); v = getattr(A, n); q = list(map(float, sys.argv[2:]))
for x, y in zip(q[::2], q[1::2]):
    o, d = v.ray(float(t), x, y); h = np.cross(d, e2); det = (e1 * h).sum(1); s = o - a; u = (s * h).sum(1) / det; w = np.cross(s, e1); vv = (w @ d) / det; z = (e2 * w).sum(1) / det; ok = (u >= 0) & (vv >= 0) & (u + vv <= 1) & (z > .03); i = np.where(ok)[0]; i = i[np.argsort(z[i])][:3]; print((x, y), [(m['mats'][m['M'][j]], round(float(z[j]), 2), (o + d * z[j]).round(2).tolist()) for j in i], 'cam', np.round(o, 2))
