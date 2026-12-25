"""the city's own houses (geo/city.json: the numbers the page draws them from) as plain blocks: for the shade and the colour they give to what is baked, and to see what overlaps"""
import json, numpy as np; from common import *
C = json.load(open('/home/claude/nbn/geo/city.json'))
def inring(R, x, z):
    R = np.asarray(R, float); x, z = np.asarray(x, float), np.asarray(z, float); o = np.zeros(x.shape, bool); j = len(R) - 1
    for i in range(len(R)):
        a, b = R[i], R[j]; c = (a[1] > z) != (b[1] > z); o ^= c & (x < (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1] if b[1] != a[1] else 1e-9) + a[0]); j = i
    return o
def taken(h, rings):
    """work.js: taken()"""
    P = np.array(h['ring'], float); c = P.mean(0); Q = np.vstack([c, (P + c) / 2]); return any(inring(R, Q[:, 0], Q[:, 1]).sum() >= .4 * len(Q) for R in rings)
CUT = None
def houses(x0, z0, x1, z1, rings=(), cut=False):
    """cut: of a house that a plot's edge runs through only what is left of it (cuts.py), as the page draws it"""
    global CUT
    if cut and CUT is None: CUT = {(round(c[0], 1), round(c[1], 1)): c[2] for c in json.load(open('/home/claude/nbn/out/cuts.json'))}
    for h in C['houses']:
        k = (round(float(h['ring'][0][0]), 1), round(float(h['ring'][0][1]), 1))
        if cut and k in CUT:
            q = CUT[k]; P = np.array(q, float).reshape(-1, 2)
            if len(P) and x0 < P.mean(0)[0] < x1 and z0 < P.mean(0)[1] < z1: yield h, P
            continue
        P = np.array(h['ring'], float); c = P.mean(0)
        if x0 < c[0] < x1 and z0 < c[1] < z1 and not taken(h, rings): yield h, P
def shapes(k, x0, z0, x1, z1, rings=(), low=1., seed=1, ground=-.06):
    g = np.random.default_rng(seed)
    for h, P in houses(x0, z0, x1, z1, rings, cut=True):
        H = h['h'] * (low if h['h'] < 40 else 1); a = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))); P = P if a > 0 else P[::-1]; c = 'mt#' + ('d8cdb4', 'c9c2b2', 'cbb48c', 'd6d2c8', 'b9b4a8')[g.integers(5)]
        for i in range(len(P)): p, q = P[i], P[(i + 1) % len(P)]; m = P.mean(0); skin(k, [(p[0], G0, p[1]), (q[0], G0, q[1]), (q[0], G0 + H, q[1]), (p[0], G0 + H, p[1])], None, (p[0] * 2 - m[0], G0, p[1] * 2 - m[1]), c, 0)
        flat(k, P, G0 + H, 'mt#a39c8e', 0)
    k.quad((x0 - 60, G0 + ground, z1 + 60), (x1 + 60, G0 + ground, z1 + 60), (x1 + 60, G0 + ground, z0 - 60), (x0 - 60, G0 + ground, z0 - 60), 'mt#8f8a80', lm=0)      # (ground: deeper where a yard lies lower than the street, or it would lie in the dark under it)
