"""python3 whatngo.py x,z,heading[,pitch] px,py …: which piece of the model stands at a spot (px, py in a 960 × 600 picture) of a walker's view (seengo.py): its maker, material, place"""
import sys; from seealley import *
ks = [('ngo', N.ngo()), ('out', B.outside_all(2013))]; R_ = []
for nm, k in ks:
    m = k.done(); T = m['P'][m['T']]; tags = [t[0] for t in k.tags]; nt = np.concatenate([np.full(n, i) for i, (_, n) in enumerate(k.tags)]) if k.tags else None; R_.append((nm, m, T, tags, nt, list(m['mats'])))
view = None
for a in sys.argv[1:]:
    v = [float(q) for q in a.split(',')]
    if len(v) > 2: view = v + [0] * (4 - len(v)); print(a); continue
    x, z, h, p = view[:4]; r, t = np.radians(h), np.radians(p); d0 = np.array([np.sin(r) * np.cos(t), np.sin(t), -np.cos(r) * np.cos(t)]); s = np.array([np.cos(r), 0, np.sin(r)]); up = np.cross(d0, s); up = up if up[1] > 0 else -up; F = 480 / np.tan(np.radians(36)); d = d0 * F + s * (v[0] - 480) + up * (300 - v[1]); d /= np.linalg.norm(d); o = np.array([x, G + 1.6, z]); hits = []
    for nm, m, T, tags, nt, names in R_:
        A, U, V = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; q = np.cross(d, V); det = (U * q).sum(1); s_ = o - A
        with np.errstate(all='ignore'): u = (s_ * q).sum(1) / det; w = np.cross(s_, U); vv = (w @ d) / det; tt = (V * w).sum(1) / det
        ok = (abs(det) > 1e-12) & (u >= 0) & (vv >= 0) & (u + vv <= 1) & (tt > .05); hits += [(tt[j], nm, tags[nt[j]] if nt is not None else '', names[m['M'][j]], np.round(o + d * tt[j], 2).tolist()) for j in np.flatnonzero(ok)]
    print('  ', a, [(round(float(h_[0]), 1),) + h_[1:] for h_ in sorted(hits, key=lambda q: q[0])[:3]])
