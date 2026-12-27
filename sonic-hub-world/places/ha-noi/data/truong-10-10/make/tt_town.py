"""The houses round the school as the tracer needs them: plain boxes over the map's outlines, lower in his years than later; the lane and the ground between them"""
import sys, math, numpy as np
C = '/home/claude/work/sonic-hub/sonic-hub-world/places/ha-noi'; sys.path.insert(0, C + '/data/city/make')
import unpack as U, tt
LIFT = .13      # (the yard over the roadway)
X0, Z0, T = tt.PLACE; c, s = math.cos(math.radians(T)), math.sin(math.radians(T))
def loc(x, z): x, z = np.asarray(x, float) - X0, np.asarray(z, float) - Z0; return x * c - z * s, x * s + z * c
def reg(u, v): u, v = np.asarray(u, float), np.asarray(v, float); return X0 + u * c + v * s, Z0 - u * s + v * c
RING = [(-31.7, -41.2), (75.7, -41.2), (75.7, 8.05), (-31.7, 8.05)]
def inring(u, v, r=RING):
    k = False
    for (a, b), (d, e) in zip(r, r[1:] + r[:1]):
        if (b > v) != (e > v) and u < a + (v - b) / (e - b) * (d - a): k = not k
    return k
def houses(far=45):
    o = []; box = (X0 - 140, Z0 - 140, X0 + 140, Z0 + 140)
    for f in U.files(C + '/world/city', box):
        for (i, j), t in U.read(f).items():
            for q, h in zip(t['hp'], t['hh'] if 'hh' in t else [600] * len(t['hp'])):
                p = np.asarray(q, float) / 100 + [i * 200., j * 200.]; u, v = loc(p[:, 0], p[:, 1]); m = (u.mean(), v.mean())
                if -32 - far < m[0] < 76 + far and -42 - far < m[1] < 8 + far and not inring(*m): o.append((np.stack([u, v], 1), float(np.mean(h)) / 100 if np.ndim(h) else float(h) / 100))
    return o
COL = ('mt#c9bfa6', 'mt#b9b3a4', 'mt#d6cdb4', 'mt#bfae8c', 'mt#c7c9c4', 'mt#a99f8c')
def town(k, tall=1.):
    g = np.random.default_rng(8)
    for p, h in houses():
        h = max(3.2, min(18., 10. * h * tall)); k.extrude([tuple(q) for q in p], 0, h, COL[int(g.integers(len(COL)))], 0)
    for x0, z0, x1, z1 in ((-150, -160, -31.7, 130), (75.7, -160, 200, 130), (-31.7, -160, 75.7, -41.2), (-31.7, 8.05, 75.7, 130)): k.quad((x0, -.13, z1), (x1, -.13, z1), (x1, -.13, z0), (x0, -.13, z0), 'mt#8f8a80', lm=0)
