"""The dark red car that stood before the east house on 19/3/2005 (two photographs of that morning, half of it behind a tree): a small off-roader of about 2000, grey below and round its wheels, 4.4 m long. No maker's lines, no badge. Across x, its front along +z"""
from kit import *; import numpy as np, math
from things_out import ell
YA, RA, LIP, AX = .345, .425, .055, (1.30, -1.32)                         # its wheels' middles: how high, the arch round them, the grey rim of that arch, where along it
def out(k, P, mat, way):
    """a skin through rows of points, its face on the side that looks the given way"""
    P = np.asarray(P, float); n = np.cross(P[:-1, 1:] - P[:-1, :-1], P[1:, :-1] - P[:-1, :-1]).reshape(-1, 3).sum(0); k.net(P if n @ np.asarray(way, float) > 0 else P[:, ::-1], mat, lm=0)
def outline():
    """half of it seen from above, from the middle of its front round by its side to the middle of its back: x, z. Close together where the arches are"""
    e = lambda z: .885 * (1 - ((max(0, z - 1.66) / .56) if z > 0 else (max(0, -z - 1.93) / .28)) ** 2.5) ** (1 / 2.2); Z = [2.195, 2.17, 2.12, 2.04, 1.94, 1.84]; Z += [AX[0] + RA * math.cos(t) for t in np.linspace(.0, math.pi, 9)] + [.62, .20, -.26, -.62]; Z += [AX[1] + RA * math.cos(t) for t in np.linspace(.0, math.pi, 9)] + [-1.86, -1.98, -2.06, -2.13, -2.18]
    return np.array([(0., 2.215)] + [(e(z), z) for z in Z] + [(0., -2.205)])
def suv(k, col='#6d1022'):
    red, grey, blk, gl = 'gl' + col, 'pl#3d3f43', 'mt#141416', 'gl#10181b'; O = outline(); d = np.gradient(O, axis=0); N = np.stack([-d[:, 1], d[:, 0]], 1); N = N / np.linalg.norm(N, axis=1)[:, None]; N *= np.sign((N * O).sum(1))[:, None]; N[0], N[-1] = (0, 1), (0, -1)
    arch = lambda z, r: max([YA + math.sqrt(max(0, r * r - (z - a) ** 2)) if abs(z - a) < r else 0 for a in AX]); inn = lambda y: float(np.interp(y, (.28, .40, .56, .84, .96, 1.07), (.055, .012, 0, .004, .018, .050)))
    top = lambda z: float(np.interp(z, (-2.2, -.4, .95, 1.6, 2.0, 2.12, 2.22), (1.075, 1.05, 1.045, .995, .925, .89, .85))); mid = lambda z: float(np.interp(abs(z), (0, 1.74, 1.86, 2.3), (.60, .60, .69, .69)))
    at = lambda i, y, o=0.: (O[i] + N[i] * (o - inn(y)) * (1 if 0 < i < len(O) - 1 else (0, 1)))      # a point of its skin: which place of the outline, how high, how far proud
    for s in (-1, 1):
        G, R = [], []
        for i, (x, z) in enumerate(O):
            lo = max(.29, arch(z, RA)); g = max(mid(z), arch(z, RA + LIP)); t = top(z)
            G.append([(s * p[0], y, p[1]) for y, o in ((lo, .004), (lo + (g - lo) * .4, .016), (g - .006, .016), (g, .004)) for p in (at(i, y, o),)]); R.append([(s * p[0], y, p[1]) for y in np.linspace(g, t, 5) for p in (at(i, y),)])
        for q, m in ((G, grey), (R, red)): out(k, q, m, (s, .1, 0))
        # its side above that: painted, with the panes and their black rims a finger's breadth before it
        side = lambda z0, z1, t, o=0.: (s * (.800 - .165 * t - .05 * min(1, max(0, -(z0 + (z1 - z0) * t) - (1.90 - .07 * t)) / .13) + o), 1.050 + .575 * t, z0 + (z1 - z0) * t); out(k, [[side(a, b, t) for a, b in ((1.00, .24), (.40, .0), (-.26, -.26), (-1.18, -1.12), (-1.90, -1.83), (-2.06, -1.95))] for t in (0, .5, 1)], red, (s, .3, 0))
        for a0, a1, b0, b1 in ((.84, .22, -.20, -.20), (-.32, -.32, -1.12, -1.06), (-1.24, -1.18, -1.87, -1.80)):
            for m, e, o in ((blk, .0, .007), (gl, .028, .015)): p = [side(a0 - e * 1.4, a1 - e * 1.4, .07 + e, o), side(b0 + e, b1 + e, .07 + e, o), side(b0 + e, b1 + e, .92 - e, o), side(a0 - e * 1.4, a1 - e * 1.4, .92 - e, o)]; p = np.array(p); k.quad(*(p if np.cross(p[1] - p[0], p[3] - p[0])[0] * s > 0 else p[::-1]), m, lm=0)
        # the doors' edges, their handles, the mirror, the lamps at both ends
        for zz in (.70, -.26, -1.10):
            Y = np.linspace(max(.62, arch(zz, RA + LIP) + .01), 1.045, 4); w = lambda y, q, o: (s * (.885 - inn(y) + o), y, zz + q); out(k, [[w(y, q, .0025) for q in (-.004, .004)] for y in Y], blk, (s, 0, 0))
        for zz in (-.14, -1.00): k.box(s * .887 - .012, .905, zz - .075, s * .887 + .012, .935, zz + .075, 'pl#3a1015', r=.006, lm=0)
        ell(k, (s * .965, 1.10, .80), (.085, .070, .055), 'pl#b9bdc1', 10, 6); k.box(s * .88 - .05, 1.045, .775, s * .88 + .05, 1.075, .825, blk, lm=0)
        J = [i for i, (x, z) in enumerate(O) if z > 1.90 and x > .36]; out(k, [[(s * p[0], y, p[1]) for y in (.728, .79, .852) for p in (at(i, y, .006),)] for i in J], 'gl#a3adb0', (s, 0, 1)); J = [i for i, (x, z) in enumerate(O) if z < -1.95 and x > .55]; out(k, [[(s * p[0], y, p[1]) for y in (.76, .90, 1.03) for p in (at(i, y, .006),)] for i in J], 'gl#7c1012', (s, 0, -1))
        for a in AX:                                                    # tyre, rim, five holes in it
            with k.at(s * .775, YA, a, rz=-90 * s):
                k.lathe([(.24, -.10), (.310, -.102), (YA, -.066), (YA, .066), (.310, .102), (.232, .098)], 'mt#18191b', 18); k.lathe([(.234, .100), (.222, .064), (.055, .082), (1e-3, .084)], 'me#a6aaae', 18, sharp=(1,)); b = np.linspace(0, 2 * np.pi, 7)[:-1]
                for j in range(5): t = j / 5 * 2 * np.pi; c = np.array([[.138 * math.cos(t) + .036 * math.cos(q), .0752 - .0039 * math.cos(q - t), .138 * math.sin(t) + .036 * math.sin(q)] for q in b]); k.add(c, np.tile([0, 1., 0], (6, 1)), np.zeros((6, 2)), [[0, i + 1, i] for i in range(1, 5)], blk)
    # bonnet, roof, the panes before and behind
    I = [i for i, (x, z) in enumerate(O) if z > .60]; U = np.linspace(-1, 1, 7); rows = [(.86, .99, 1.052)] + [(at(i, top(O[i][1]))[0], at(i, top(O[i][1]))[1], top(O[i][1])) for i in I[::-1] if O[i][1] > .9]
    out(k, [[(u * x, y + .040 * (1 - u * u) * min(1, x / .5), z) for u in U] for x, z, y in rows], red, (0, 1, 0))
    edge = lambda z: .635 - .05 * min(1, max(0, -z - 1.83) / .12); out(k, [[(u * edge(z), 1.625 + (h + .038) * (1 - abs(u) ** 5), z) for u in (-1, -.93, -.75, -.35, 0, .35, .75, .93, 1)] for z, h in ((.24, 0), (.04, .022), (-.5, .040), (-1.1, .036), (-1.83, .010), (-1.95, 0))], red, (0, 1, 0))
    for z0, z1, bow, f in ((1.00, .24, .07, 1), (-2.06, -1.95, -.03, -1)):      # one skin: painted round its edge, glass within
        us, ts = (-1, -.93, -.5, 0, .5, .93, 1), (0, .07, .5, .93, 1); P = np.array([[(u * ((.800 if f > 0 else .750) - (.165 if f > 0 else .165) * t), 1.050 + .575 * t + .038 * (1 - abs(u) ** 5) * t, z0 + (z1 - z0) * t + bow * (1 - u * u)) for u in us] for t in ts])
        for r in range(4):
            for c in range(6): out(k, P[r:r + 2, c:c + 2], gl if r in (1, 2) and 0 < c < 5 else red, (0, .3, f))
    # grille, number plates, what is dark beneath it
    out(k, [[(x, y, 2.212 - .10 * abs(x) ** 2.4 * 2 + .004) for x in np.linspace(-.29, .29, 5)] for y in (.725, .835)], blk, (0, 0, 1)); k.box(-.29, .770, 2.200, .29, .792, 2.222, red, lm=0); k.box(-.235, .47, 2.215, .235, .58, 2.236, 'mt#e4e3dc', lm=0); k.box(-.235, .74, -2.232, .235, .85, -2.205, 'mt#e4e3dc', lm=0)
    k.box(-.66, .22, -2.0, .66, .62, 2.0, 'dark', lm=0); k.box(-.62, .60, -1.80, .62, .84, 1.80, 'dark', skip='yY', lm=0); k.solid((-.90, 0, -2.2), (.90, 1.7, 2.2))
if __name__ == '__main__':
    k = Kit(seed=3); suv(k); m = k.done(); print(len(m['T']), 'triangles')
