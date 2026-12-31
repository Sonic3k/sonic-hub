"""What grows in the park: two rows of tall fan palms and two date palms, the old fig behind the library's gable, the New Zealand trees bent by the wind, the pruned tree he looked at the sun through, the young tree on its stakes, the one in the iron grate, flax and hedges.
A crown is hung where the survey of 2016 saw leaves (crowns.json, thinned); limbs reach for it from the trunk (places/getty-villa/data/trees.py grow); its boughs are the streets' own pictures (places/south-bay/data/woods.py)."""
import os, sys, json, math, importlib.util, numpy as np
from scipy.interpolate import PchipInterpolator as Pchip
import plan as P
from plan import Y
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('woods', os.path.join(HERE, '../../south-bay/data/woods.py')); W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W); TR = W.TR; unit = W.unit; G = 2.39996
CROWNS = json.load(open(os.path.join(HERE, 'crowns.json')))
CELL = {}                                                                                     # (a cell of the tufts' sheet goes by its own name; every other is one of the streets' boughs)
def card(g, M, ex, ey, hw, H, cell, col, fold=.24, sag=.05, mat='bough', N=None, flip=None):
    """boughs: middles M, each across ex and up ey (unit), hw half as wide, H as tall as wide; six corners each, bent at the middle"""
    n = len(M); nn = np.cross(ex, ey); V, U = [], []; flip = np.zeros(n, bool) if flip is None else flip; hw = np.broadcast_to(hw, (n,))
    for u, v in ((-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)): V.append(M + ex * (u * hw)[:, None] + ey * (v * hw * H)[:, None] - nn * (abs(u) * hw * fold)[:, None] - np.array([0, 1, 0]) * ((v > 0) * hw * H * sag)[:, None]); U.append((where if cell in TUFT else W.uv)(CELL.get(cell, cell), np.where(flip, .5 - u / 2, .5 + u / 2), np.full(n, .5 + v / 2)))
    mat = 'tuft' if cell in TUFT and mat == 'bough' else mat; V = np.stack(V, 1).reshape(-1, 3); U = np.stack(U, 1).reshape(-1, 2); N = np.repeat(nn if N is None else N, 6, 0); T = (np.arange(n)[:, None, None] * 6 + np.array([[0, 1, 4], [0, 4, 3], [1, 2, 5], [1, 5, 4]])[None]).reshape(-1, 3); g.add(V, N, U, T, mat); g.K[-1] = g.K[-1] * np.repeat(col, 6, 0)
TUFT = dict(meto=(0, 0), fig=(1, 0), broad=(0, 1), dark=(1, 1))
def where(cell, u, v): c, r = TUFT[cell]; p = .004; return np.stack([(c + p + np.asarray(u) * (1 - 2 * p)) / 2, 1 - (r + p + (1 - np.asarray(v)) * (1 - 2 * p)) / 2], -1)
KIND = dict(meto=dict(cell='meto', half=.44, tint=(.95, .97, .95), bark=(.50, .46, .41), stems=4, r0=.17), broad=dict(cell='broad', half=.46, tint=(.90, .92, .70), bark=(.36, .29, .22), stems=1, r0=.20), dark=dict(cell='dark', half=.54, tint=(.95, 1., .95), bark=(.34, .28, .23), stems=2, r0=.20), coni=dict(cell='needle', half=.72, tint=(.80, .84, .80), bark=(.38, .28, .21), stems=1, r0=.24),
            coral=dict(cell='broad', half=.50, tint=(1.0, 1.0, .85), bark=(.52, .47, .40), stems=2, r0=.20, thin=.6), fig=dict(cell='fig', half=.86, tint=(1., 1., .95), bark=(.46, .40, .34), stems=0, r0=.5))
def tube(pts, n=9, seg=3):
    """a limb: points (x, y, z, radius), rounded between → corners, facings, places on the bark's picture (up along the limb), triangles"""
    Q = np.array(pts, float); t = np.arange(len(Q)); T = np.linspace(0, len(Q) - 1, (len(Q) - 1) * seg + 1); q = Pchip(t, Q)(T) if len(Q) > 2 and seg > 1 else Q; d = unit(np.gradient(q[:, :3], axis=0)); u = unit(np.cross(d[0], [1., .1, 0] if abs(d[0][1]) > .7 else [0, 1., 0])); V, N, U = [], [], []; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q[:, :3], axis=0), axis=1))]); an = np.arange(n + 1) / n * 2 * math.pi; round_ = max(1, round(6.28 * Q[0, 3] / .9)); of = float(abs(Q[0, 0] * 7.3 + Q[0, 2] * 3.1) % 1)
    for j in range(len(q)): u = unit(u - d[j] * (u @ d[j])); w = np.cross(d[j], u); e = np.cos(an)[:, None] * u + np.sin(an)[:, None] * w; V.append(q[j, :3] + e * q[j, 3]); N.append(e); U.append(np.stack([an / 6.2832 * round_ + of, np.full(n + 1, s[j] / .9)], 1))
    k = n + 1; T_ = np.array([t_ for j in range(len(q) - 1) for m in range(n) for t_ in ([j * k + m, j * k + m + 1, (j + 1) * k + m + 1], [j * k + m, (j + 1) * k + m + 1, (j + 1) * k + m])]); V, N, U = map(np.concatenate, (V, N, U)); f = np.cross(V[T_[0][1]] - V[T_[0][0]], V[T_[0][2]] - V[T_[0][0]]) @ N[T_[0][0]]; return V, N, U, T_ if f > 0 else T_[:, ::-1]
def wood(g, P_, par, rad, least, bark, mat='bark2', sides=(8, 5, 3)):
    """a grown skeleton's limbs: from the foot the thickest all the way, then each that leaves it; what is thinner than `least` is the leaves' own twigs. bark: its colour on the pale picture of bark"""
    n = len(P_); kids = [[] for _ in range(n)]; [kids[p].append(i) for i, p in enumerate(par) if p >= 0]; todo = [(0, -1)]; A = []; at = 0
    while todo:
        i, frm = todo.pop(); L = [frm] if frm >= 0 else []; L.append(i)
        while kids[L[-1]]:
            K = sorted(kids[L[-1]], key=lambda k: -rad[k]); todo += [(k, L[-1]) for k in K[1:] if rad[k] >= least]
            if rad[K[0]] < least * .55: break
            L.append(K[0])
        if len(L) < 3: continue
        Q = P_[L]; R = np.array(rad)[L].copy(); R[0] = min(R[0], R[1] * 1.25) if frm >= 0 else R[0]; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); w = max(3, min(8, int(s[-1] / .42) + 2)); keep = np.unique(np.searchsorted(s, np.linspace(0, s[-1], w)).clip(0, len(Q) - 1)); Q, R = Q[keep], R[keep]
        if len(Q) < 2: continue
        v, nn, u, t = tube(np.column_stack([Q, R]), sides[0] if R[0] > .05 else sides[1] if R[0] > .02 else sides[2], 2 if R[0] > .07 else 1); A.append((v, nn, u, t + at)); at += len(v)
    if A: g.add(*[np.concatenate([a[i] for a in A]) for i in range(4)], mat); g.K[-1] = g.K[-1] * np.minimum(1, np.array(bark) * 1.45)
def crown(g, r, c, k=None, near=True, stems=None):
    """a tree from the survey: its leaves where they were, its limbs grown towards them"""
    k = KIND[k or c['kind']]; A = np.array(c['p'], float) / 10; x, z = c['x'], c['z']; y0 = Y(x, z); A = A[A[:, 1] > y0 + 1.0]
    if len(A) < 6: return
    A = A + r.normal(0, .12, A.shape); mid = A.mean(0); top = A[:, 1].max(); ny = max(1.0, (A[:, 1].min() - y0) * .75)
    # more leaves than the laser's few points where a crown is thin of them
    want = int((19 if near else 9) * c['R'] ** 2 * k.get('thin', 1.) / (k['half'] / .62) ** 2); want = min(want, 2600 if near else 760)
    if len(A) < want: B = A[r.integers(0, len(A), want - len(A))] + r.normal(0, .42, (want - len(A), 3)) * [1, .55, 1]; M = np.concatenate([A, B])
    else: M = A[r.permutation(len(A))[:want]]
    if near: q = r.random(len(M)) < .34; c_ = np.array([mid[0], (top + A[:, 1].min()) / 2 - .2, mid[2]]); M = np.where(q[:, None], c_ + (M - c_) * (.45 + .42 * r.random((len(M), 1))), M)                 # (the laser saw the crown's outside; it is not hollow)
    n = len(M); R = np.array([max(1.5, c['R']), max(1.2, (top - A[:, 1].min()) / 2 + .4), max(1.5, c['R'])]); C = np.array([mid[0], (top + A[:, 1].min()) / 2 - .3, mid[2]]); out = unit((M - C) / R ** 1.5 + [0, .10, 0]); hw = k['half'] * (.78 + .44 * r.random(n)) * (1 if near else 1.5); ey = unit(out * .6 + np.array([0, .25, 0]) + r.normal(0, .42, M.shape)); face = unit(out + r.normal(0, .55, M.shape) + [0, .3, 0]); ex = unit(np.cross(ey, face)); N = unit(out * .9 + [0, .30, 0] + r.normal(0, .12, M.shape))
    col = np.array(k['tint']) * (.90 + .20 * r.random(n))[:, None] * (1 + r.normal(0, .025, (n, 3))); card(g, M, ex, ey, hw, 1., k['cell'], col, N=N, flip=r.random(n) < .5)
    if k['stems'] == 0: return
    S = stems or [(x + .32 * math.cos(a) * (k['stems'] > 1), z + .32 * math.sin(a) * (k['stems'] > 1), a) for a in (np.arange(k['stems']) * 2 * math.pi / k['stems'] + r.random() * 6)]
    share = np.argmin([np.hypot(A[:, 0] - x - (c['R'] * .5 * math.cos(s[2]) if len(S) > 1 else 0), A[:, 2] - z - (c['R'] * .5 * math.sin(s[2]) if len(S) > 1 else 0)) for s in S], 0)
    for i, (sx, sz, a) in enumerate(S):
        q = A[share == i] if len(S) > 1 else A
        if len(q) < 4: continue
        t = np.linspace(0, 1, max(4, int(ny / .22))); w = (.35 + .4 * r.random()) * (len(S) > 1); T0 = np.stack([sx + np.cos(a) * w * ny * t ** 1.4 + .05 * np.sin(3 * t + i), y0 - .35 + (ny + .25) * t, sz + np.sin(a) * w * ny * t ** 1.4 + .05 * np.cos(2.4 * t + i)], 1); s = .22 + .02 * c['R']
        O, par = TR.grow(r, T0 / s, q[r.permutation(len(q))[:140]] / s, 1.0, 60., 1.6, up=.04, wob=.16, most=160); rad = TR.thick(O, par, k['r0'] * (c['R'] / 4.) ** .8 / math.sqrt(len(S)) * 1.25 / s, .02 / s, 2.3); wood(g, O * s, par, rad * s, .036 if near else .085, k['bark'], sides=(8, 5, 3) if near else (6, 4, 3))
def fan(g, r, x, z, top, i):
    """a tall fan palm: a slim trunk, wide at its foot, that leans a little and comes upright; its head as the streets' own"""
    y = Y(x, z); a, b = r.random() * 6.283, r.random() * 6.283; e = .35 + .5 * r.random(); t = np.linspace(0, 1, 13); H = top - 1.1; X = x + e * (np.sin(t * 2.2) * .8 - t * .5) * math.cos(a) + .10 * np.sin(t * 6 + b); Z = z + e * (np.sin(t * 2.2) * .8 - t * .5) * math.sin(a) + .10 * np.cos(t * 5 + b); X -= X[0] - x; Z -= Z[0] - z; rad = np.interp(t, [0, .015, .05, .12, .3, .7, 1], [.41, .345, .285, .245, .205, .165, .15]) * (.92 + .16 * r.random()); Yv = y - .15 + (H + .15) * t; k = 12; an = np.arange(k + 1) / k * 2 * math.pi; ex = np.stack([np.cos(an), np.zeros(k + 1), np.sin(an)], 1); V = np.concatenate([[px, py, pz] + ex * q for px, py, pz, q in zip(X, Yv, Z, rad)]); U = np.concatenate([np.stack([an / 6.2832 * 2, np.full(k + 1, py / 1.6)], 1) for py in Yv]); T = [t_ for j in range(12) for m in range(k) for t_ in ([j * (k + 1) + m, (j + 1) * (k + 1) + m, j * (k + 1) + m + 1], [j * (k + 1) + m + 1, (j + 1) * (k + 1) + m, (j + 1) * (k + 1) + m + 1])]
    g.add(V, np.tile(ex, (13, 1)), U, T, 'trunk'); g.K[-1] = g.K[-1] * np.repeat(np.interp(t, [0, .06, .5, 1], [.80, 1.0, 1.0, .82]), k + 1)[:, None] * (.92 + .16 * r.random()); head(g, r, np.array([X[-1], Yv[-1] + .1, Z[-1]]), .92 + .16 * r.random())
def head(g, r, c, q):
    """a fan palm's head as he saw it from below: some thirty fans, each on a stalk of its own, sky between them; the oldest hang dead against the trunk (IMG_7877)"""
    n = 34; f = (np.arange(n) + .5) / n; el = 1.42 - 2.05 * f ** .95 + r.normal(0, .08, n); az = np.arange(n) * G + r.normal(0, .16, n); d = np.stack([np.cos(az) * np.cos(el), np.sin(el), np.sin(az) * np.cos(el)], 1); L = q * (1.02 + .28 * r.random(n)) * np.interp(f, [0, .2, .8, 1], [.85, 1.0, 1.05, .9]); hw = q * .60 * (.86 + .28 * r.random(n)); droop = .10 + .30 * f; tip = d * L[:, None] - np.array([0, 1, 0]) * (droop * L * .35)[:, None]; ey = unit(d - np.array([0, 1, 0]) * (droop * .9)[:, None]); up = unit(np.array([0, 1., 0]) * .8 + d * .25 + r.normal(0, .30, (n, 3))); ex = unit(np.cross(ey, up)); lit = (.72 + .34 * r.random(n)) * np.interp(f, [0, .5, 1], [1.06, 1., .80])
    card(g, c + tip + ey * (hw * .92)[:, None], ex, ey, hw, 1., 'fan', np.array([.96, 1., .62]) * lit[:, None], fold=.34, sag=.10, mat='frond', N=unit(np.cross(ex, ey) * .5 + d * .5 + [0, .45, 0]))
    for i in range(n): s = ex[i] * .016; a, b = c + d[i] * .10, c + tip[i] + ey[i] * hw[i] * .12; m = (a + b) / 2 + [0, .06 * L[i], 0]; V = [a - s, a + s, m - s, m + s, b - s, b + s]; g.add(V, [up[i]] * 6, np.zeros((6, 2)), [[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4]], 'strap'); g.K[-1] = g.K[-1] * np.array([.13, .15, .05]) * lit[i]
    m = 15; az = np.arange(m) * G * 1.7 + r.random() * 6; o = np.stack([np.cos(az), np.zeros(m), np.sin(az)], 1); hw = q * .46 * (.8 + .4 * r.random(m)); ey = unit(o * (.20 + .32 * r.random(m))[:, None] - [0, 1., 0]); M = c + o * (.22 + .16 * r.random(m))[:, None] - np.array([0, 1, 0]) * (.35 + .85 * r.random(m))[:, None] * q + ey * (hw * .5)[:, None]; card(g, M, unit(np.cross(ey, o)), ey, hw, 1.05, 'dead', np.array([.82, .74, .62]) * (.65 + .5 * r.random(m))[:, None], fold=.30, mat='frond', N=unit(o + [0, .3, 0]))
def farpalm(g, r, x, z, top, i):
    """a fan palm beyond the park, by the survey: seen from sixty metres and more"""
    y = Y(x, z) if -70 < x < 100 and -60 < z < 150 else top - 21.; e, a = .8 * r.random(), r.random() * 6.283; H = top - 1.2; k = 6; an = np.arange(k + 1) / k * 2 * math.pi; ex = np.stack([np.cos(an), np.zeros(k + 1), np.sin(an)], 1); t = np.linspace(0, 1, 5); X, Z = x - e * math.cos(a) * (1 - t) ** 2, z - e * math.sin(a) * (1 - t) ** 2; Yv = y - .5 + (H - y + .5) * t; rad = np.interp(t, [0, .05, .3, 1], [.38, .27, .21, .16])
    V = np.concatenate([[p, q, w] + ex * c for p, q, w, c in zip(X, Yv, Z, rad)]); g.add(V, np.tile(ex, (5, 1)), np.concatenate([np.stack([an / 6.2832 * 2, np.full(k + 1, q / 1.6)], 1) for q in Yv]), [q for j in range(4) for m in range(k) for q in ([j * 7 + m, (j + 1) * 7 + m, j * 7 + m + 1], [j * 7 + m + 1, (j + 1) * 7 + m, (j + 1) * 7 + m + 1])], 'trunk', lm=0); g.K[-1] = g.K[-1] * .9
    n = 26; f = np.arange(n) / (n - 1); el = 1.35 - 2.35 * f; az = np.arange(n) * G + r.normal(0, .2, n); d = np.stack([np.cos(az) * np.cos(el), np.sin(el), np.sin(az) * np.cos(el)], 1); ey = d; ex = unit(np.cross(ey, unit(np.array([0, 1., 0]) + r.normal(0, .35, (n, 3))))); hw = 1.0 * (.85 + .3 * r.random(n)); M = np.array([x, H, z]) + d * hw[:, None] * 1.05
    for cell, q in (('fan', f < .82), ('dead', f >= .82)): card(g, M[q], ex[q], ey[q], hw[q], 1., cell, np.tile([.85, .92, .80] if cell == 'fan' else [.8, .75, .7], (q.sum(), 1)) * (.8 + .3 * r.random((q.sum(), 1))), mat='frond', N=unit(d[q] + [0, .5, 0]))
def cypress(g, r, x, z, R, low, top, k=1.):
    """a Monterey cypress in the sea wind: limbs that go out level and turn up, dark sprays lying on them in floors with air between (IMG_7875, left of the library)"""
    y = Y(x, z); H = top; pipe(g, [(x, y - .2, z, .42 * k), (x + .1, y + 1.2, z, .32 * k), (x + .2, low + .4, z + .1, .27 * k), (x + .1, (low + H) / 2, z, .17 * k), (x + .3, H - .5, z + .1, .04)], 'bark2', 9, tint=(.62, .52, .45)); n = int(40 * k ** .5 * (H - low) / 7); M, E, S = [], [], []
    for i in range(n):
        f = (i + r.random()) / n; a = i * G + r.normal(0, .25); h_ = low + (H - low) * f; L = R * (np.interp(f, [0, .18, .55, .85, 1], [.72, 1.0, .82, .42, .14])) * (.72 + .42 * r.random()); up = .10 + .35 * f + r.normal(0, .06); t = np.linspace(0, 1, 6); o = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)]); Q = np.array([x + .15, h_, z + .05]) + o * (L * t)[:, None] + np.array([0, 1, 0]) * (L * (up * t + .16 * t ** 2.4) - .10 * L * np.sin(t * 3.1))[:, None]; pipe(g, [(*q, w) for q, w in zip(Q, np.linspace(.085 * k, .018, 6))], 'bark2', 5, 1, tint=(.55, .47, .40))
        for j in range(int(5.6 * L * k ** -.3) + 3): u = .28 + .74 * r.random() ** .8; c = Q[0] + (Q[-1] - Q[0]) * u + s * r.normal(0, .30 * L * (.35 + .5 * math.sin(3.1 * min(1, u)))) + [0, .16 * L * u ** 2.4 + r.normal(.08, .10), 0]; M.append(c); E.append(unit(o * (1 - .2 * r.random()) + s * r.normal(0, .55) + [0, .22 + r.normal(0, .12), 0])); S.append(.62 * (.8 + .5 * r.random()))
    M, E, S = np.array(M), np.array(E), np.array(S); m = len(M); nn = unit(np.array([0, 1., 0]) + r.normal(0, .28, (m, 3))); ex = unit(np.cross(E, nn)); mid = np.array([x, (low + H) / 2, z]); shade = np.clip(np.hypot(M[:, 0] - x, M[:, 2] - z) / R, .2, 1); card(g, M, ex, E, S, .95, 'scale', np.array([.50, .58, .46]) * (.62 + .42 * shade)[:, None] * (.88 + .24 * r.random((m, 1))), fold=.12, N=unit(unit(M - mid) * .5 + [0, .75, 0] + r.normal(0, .1, (m, 3))), flip=r.random(m) < .5)
def silver(g, r2):
    """the bare tree north of his table: a crown the wind has laid inland, by 2021 pale bare limbs and a few leaves at their ends (the left of IMG_7873…7875; its crown by the survey)"""
    A = np.array(json.load(open(os.path.join(HERE, 'winds.json')))['silver'], float); x, z = -32.2, 41.0; y = Y(x, z); pipe(g, [(x - .3, y - .3, z, .42), (x, y + .5, z, .31), (x + .8, y + 1.7, z + .05, .27), (x + 2.0, y + 2.7, z + .05, .25), (x + 3.6, y + 3.5, z + .1, .21)], 'bark2', 12, tint=(1.52, 1.55, 1.58))
    for (dx, dy, dz, w), t, sel in (((3.6, 3.5, .1, .19), 0, A[:, 2] > 41.6), ((2.0, 2.7, .05, .19), 1, A[:, 2] <= 41.6)):
        q = A[sel]; s = .21; e = np.array([x + dx, y + dy, z + dz]); d = unit(q.mean(0) - e); T0 = np.array([e, e + d * .5, e + d * 1.0]); B = np.concatenate([q, q[r2.integers(0, len(q), 330)] + r2.normal(0, .7, (330, 3)) * [1, .6, 1]]); O, par = TR.grow(r2, T0 / s, B / s, 1.0, 60., 1.5, up=-.02, wob=.24, most=520); rad = TR.thick(O, par, w / s, .007 / s, 2.35); wood(g, O * s, par, rad * s, .0068, (.56, .54, .51), sides=(8, 5, 3))
    k = A[(A[:, 0] > -18.6)]; k = np.concatenate([k + r2.normal(0, .35, k.shape) for _ in range(2)]); n = len(k); out = unit(k - [-20, 5.5, 41.5]); ey = unit(out + r2.normal(0, .4, k.shape) + [0, .3, 0]); ex = unit(np.cross(ey, unit(out + r2.normal(0, .6, k.shape) + [0, .4, 0]))); card(g, k, ex, ey, .36 * (.8 + .4 * r2.random(n)), 1., 'broad', np.tile([.80, .82, .62], (n, 1)) * (.85 + .3 * r2.random((n, 1))), N=unit(out + [0, .5, 0]))
def date(g, r, x, z, top, i):
    """a date palm: a thick trunk in old leaf-feet, a ball of them under a broad head of feathers (IMG_7867)"""
    y = Y(x, z); H = top - 2.6; prof = [(.62, -.1), (.50, .25), (.43, 1.0), (.40, H * .55), (.42, H - 1.5), (.62, H - 1.0), (.88, H - .35), (.80, H + .1), (.35, H + .45)]
    with g.at(x, y, z): g.lathe(prof, 'datebark', 16)
    m = W.Mesh(); n = 64
    for j in range(n):
        f = j / (n - 1); el = 1.35 - 1.95 * f ** .85; az = j * G + r.normal(0, .1); L_ = 3.7 * (.86 + .2 * r.random()) * (1 - .10 * (f > .9)); rows = 8; d = np.array([math.cos(az), 0, math.sin(az)]); s = np.array([-math.sin(az), 0, math.cos(az)]); t = np.linspace(0, 1, rows); e = el - (1.05 + .3 * r.random()) * t ** 1.5; q = np.stack([np.concatenate([[0], np.cumsum(np.cos((e[1:] + e[:-1]) / 2) * np.diff(t))]), np.concatenate([[0], np.cumsum(np.sin((e[1:] + e[:-1]) / 2) * np.diff(t))])], 1) * L_; roll = r.normal(0, .3); V, N, U = [], [], []
        for k in range(rows):
            c = np.array([x, y + H + .15 - .25 * f, z]) + d * (q[k, 0] + .2) + [0, q[k, 1], 0]; up = np.array([-d[0] * math.sin(e[k]), math.cos(e[k]), -d[2] * math.sin(e[k])]); a, b = s * math.cos(roll) + up * math.sin(roll), up * math.cos(roll) - s * math.sin(roll)
            for u in (-1, 0, 1): V.append(c + a * u * .72 - b * abs(u) * .72 * .55); N.append(b * .8 + [0, .5, 0] + d * .25); U.append((.5 + u / 2, t[k]))
        U = np.array(U); T = [t_ for k in range(rows - 1) for u in range(2) for t_ in ([k * 3 + u, k * 3 + u + 1, k * 3 + u + 4], [k * 3 + u, k * 3 + u + 4, k * 3 + u + 3])]; m.add(V, N, W.uv('plume', U[:, 0], U[:, 1]), np.tile((.72 + .32 * (1 - f)) * np.array([.98, 1., .70]), (len(V), 1)), np.zeros(len(V)), T)
    p, n_, u, c, s, t_ = m.done(); g.add(p, n_, u, t_, 'frond'); g.K[-1] = g.K[-1] * c
BARK = np.array([.52, .475, .43])                                                               # the bark's picture is pale; this makes it the grey-brown of the fig and the pruned tree
def pipe(g, pts, mat='bark2', n=9, seg=3, tint=None):
    """a limb by hand; tint: beside the common grey-brown"""
    g.add(*tube(pts, n, seg), mat); g.K[-1] = g.K[-1] * np.minimum(1, BARK * (1 if tint is None else np.array(tint)))
LIMBS = dict(                                                                             # the pruned tree, limb by limb: along the lines of IMG_7876, as high at each place as the survey has its leaning crown
 trunk=[(-29.8, -0.65, 61.29, 0.81), (-29.8, -0.24, 61.29, 0.52), (-29.81, 0.57, 61.25, 0.40), (-29.82, 1.4, 61.19, 0.35), (-29.83, 2.14, 61.13, 0.41), (-29.84, 2.56, 61.03, 0.52)],
 left=[(-29.84, 2.51, 61.06, 0.38), (-29.75, 2.59, 61.64, 0.34), (-29.63, 2.76, 62.38, 0.32), (-29.54, 2.84, 62.95, 0.33), (-27.79, 2.92, 62.83, 0.31), (-26.86, 3.26, 62.82, 0.28), (-26.05, 3.62, 62.63, 0.22), (-25.21, 4.0, 62.29, 0.20), (-24.5, 4.37, 62.19, 0.18), (-23.93, 4.67, 62.13, 0.20), (-23.53, 4.89, 62.26, 0.20), (-23.16, 5.1, 62.47, 0.19), (-22.83, 5.29, 62.66, 0.18), (-22.48, 5.47, 62.85, 0.18), (-22.22, 5.62, 63.02, 0.17), (-21.95, 5.76, 63.13, 0.15)],
 right=[(-29.82, 1.95, 61.1, 0.36), (-29.85, 2.56, 60.95, 0.43), (-29.93, 2.76, 60.47, 0.39), (-27.48, 3.03, 60.1, 0.27), (-26.52, 3.4, 59.98, 0.28), (-25.8, 3.74, 59.7, 0.30), (-25.04, 4.07, 59.6, 0.28), (-24.33, 4.47, 59.64, 0.26), (-23.64, 4.84, 59.7, 0.27), (-23.01, 5.2, 59.78, 0.24), (-22.45, 5.49, 59.85, 0.24), (-22.02, 5.72, 59.88, 0.20)],
 mid=[(-25.85, 3.71, 60.02, 0.15), (-25.14, 4.03, 59.97, 0.12), (-24.53, 4.35, 60.09, 0.14), (-24.01, 4.64, 60.41, 0.14), (-23.6, 4.86, 60.72, 0.13), (-23.22, 5.06, 60.87, 0.12), (-22.85, 5.28, 60.87, 0.13), (-22.55, 5.44, 60.91, 0.13), (-22.27, 5.6, 61.01, 0.11)],
 stub1=[(-26.88, 3.24, 62.82, 0.18), (-27.1, 3.16, 63.38, 0.23), (-27.14, 3.15, 63.5, 0.23)],
 stub2=[(-29.8, 1.7, 61.25, 0.17), (-29.74, 1.91, 61.68, 0.18)],
 stub3=[(-29.68, 2.83, 62.06, 0.16), (-29.69, 3.05, 62.04, 0.15)],
 stub4=[(-29.82, 2.67, 61.2, 0.11), (-29.81, 3.0, 61.24, 0.10)],
 stub5=[(-25.76, 3.76, 62.56, 0.10), (-25.78, 3.74, 62.81, 0.11)],
 stub6=[(-24.87, 4.17, 62.37, 0.07), (-24.9, 4.15, 62.54, 0.08)])
def pruned(g, r):
    """the tree he took the sun through: a short trunk, three thick arms sawn off and grown again, that lean inland over his head; its crown a few boughs and bare twigs"""
    for k, q in LIMBS.items():
        n = 14 if k in ('trunk', 'left', 'right') else 9; pipe(g, q, 'bark2', n)
        if k != 'trunk': a, b = np.array(q[-1][:3]), np.array(q[-2][:3]); d = unit(a - b); g.cyl(a - d * .004, a + d * .012, q[-1][3] * (.92 if k[:4] == 'stub' else .985), 'sawn', n=14)
    for i in range(9): a = i * .7 + .2; y = Y(-29.8, 61.3); pipe(g, [(-29.8 + .28 * math.cos(a), y + .55, 61.29 + .28 * math.sin(a), .16), (-29.8 + .62 * math.cos(a), y + .10, 61.29 + .62 * math.sin(a), .15), (-29.8 + (1.0 + .5 * r.random()) * math.cos(a), y - .08, 61.29 + (1.0 + .5 * r.random()) * math.sin(a), .06)], 'bark2', 7)
    r2 = np.random.default_rng(8); A = np.array(json.load(open(os.path.join(HERE, 'winds.json')))['pruned'], float); A = A[(A[:, 0] > -22.6) & (A[:, 0] < -10.0) & (A[:, 1] > 6.3)]; A = np.concatenate([A, A[r2.integers(0, len(A), 60)] + r2.normal(0, .5, (60, 3)) * [1, .5, 1]])                 # (where the survey had its crown)
    N3 = ('left', 'right', 'mid'); own = np.argmin([np.hypot(A[:, 2] - LIMBS[n][-1][2], (A[:, 0] - LIMBS[n][-1][0]) * .3) for n in N3], 0)
    for i, (n, w) in enumerate(zip(N3, (.085, .10, .07))):
        x, y, z, _ = LIMBS[n][-1]; T0 = np.stack([x + np.linspace(0, .6, 5), y + np.linspace(0, .30, 5), np.full(5, z)], 1); q = A[own == i]; q = np.concatenate([q, q[r2.integers(0, len(q), 160)] + r2.normal(0, .6, (160, 3)) * [1, .6, 1]]) if len(q) else q; s = .20
        if len(q) < 6: continue
        O, par = TR.grow(r2, T0 / s, q / s, 1.0, 60., 1.5, up=.02, wob=.26, most=330); rad = TR.thick(O, par, w / s, .006 / s, 2.4); wood(g, O * s, par, rad * s, .0058, (.50, .46, .42), sides=(8, 5, 3))
def limbs(g, r, at, L, crown_, w1=.055, mat='bark2', bark=(.52, .47, .42), s=.26, most=150, least=.012, tint=None):
    """L: the big limbs, each [(dx, up, dz, radius) …] from the tree's foot `at`; from their ends twigs grow to the crown's points nearest them"""
    x, z = at; y = Y(x, z); ends = []
    for q in L: Q = [(x + a, y + b, z + c, w) for a, b, c, w in q]; pipe(g, Q, mat, 11 if q[0][3] > .15 else 8, tint=tint); ends.append(Q[-1])
    E_ = np.array(ends); own = np.argmin(((crown_[:, None] - E_[None, :, :3]) ** 2).sum(2), 1)
    for i, (a, b, c, w) in enumerate(ends):
        q = crown_[own == i]
        if len(q) < 5: continue
        q = q[r.permutation(len(q))[:170]]; e = np.array([a, b, c]); d = unit(e - np.array([x + L[i][-2][0], y + L[i][-2][1], z + L[i][-2][2]])); T0 = np.array([e - d * .1, e + d * .15, e + d * .4]); O, par = TR.grow(r, T0 / s, q / s, 1.0, 60., 1.5, up=.03, wob=.20, most=most); wood(g, O * s, par, TR.thick(O, par, max(w, w1) / s, .009 / s, 2.3) * s, least, bark, sides=(7, 5, 3))
def poh(g, r):
    """the New Zealand tree by the table, laid inland by the wind: a foot that parts at once into a dozen pale limbs, over them one long dome of grey-green tufts, a red flower here and there (limb by limb along IMG_7875; how far it reaches: 7873, 7875; the survey had it a metre lower)"""
    at = (-3.95, 39.55); x, z = at; y = Y(x, z)
    L = [[(0, -.2, 0, .46), (0, .25, 0, .37), (-.05, .7, 0, .33), (-.08, 1.15, .02, .26), (-.12, 1.6, .0, .16)],
         [(-.15, 1.0, -.1, .15), (-.52, 1.9, -.45, .12), (-.85, 2.6, -.7, .10), (-1.3, 3.35, -.95, .085), (-1.64, 3.9, -1.2, .075), (-1.85, 4.5, -1.4, .06), (-2.15, 5.2, -1.6, .045)], [(-.12, 1.2, .1, .14), (-.2, 2.4, .5, .11), (-.32, 3.2, .7, .095), (-.46, 3.8, .85, .08), (-.86, 4.3, 1.0, .07), (-1.16, 4.8, 1.2, .06), (-1.4, 5.6, 1.4, .045)],
         [(-.1, 1.5, 0, .16), (0, 2.4, -.2, .13), (.14, 3.2, -.35, .11), (.44, 3.9, -.6, .09), (.74, 4.6, -.8, .07), (.95, 5.3, -1.0, .05)], [(.2, 3.35, -.4, .08), (-.16, 4.1, -.2, .07), (-.26, 5.0, 0, .055), (-.2, 5.8, .2, .04)], [(.04, 2.4, .1, .12), (.44, 3.0, .6, .10), (.84, 3.8, 1.1, .08), (1.05, 4.8, 1.5, .06), (1.4, 5.6, 1.8, .045)],
         [(.1, 1.6, -.1, .16), (.62, 2.2, -.5, .13), (1.13, 2.6, -.9, .12), (1.72, 3.1, -1.4, .10), (2.1, 3.6, -1.7, .09), (2.3, 4.1, -1.9, .08), (2.7, 4.8, -2.1, .065), (3.1, 5.6, -2.3, .045)], [(1.4, 2.72, .1, .11), (2.0, 2.85, .3, .10), (2.6, 3.3, .6, .09), (3.2, 4.0, .9, .08), (3.6, 4.6, 1.1, .07), (4.2, 5.2, 1.3, .055), (4.8, 6.0, 1.5, .04)],
         [(.1, .55, 0, .24), (.82, 1.45, 0, .20), (1.42, 2.1, 0, .185), (2.2, 2.5, 0, .17), (3.0, 3.1, -.1, .15), (3.8, 3.5, -.2, .13), (4.4, 3.9, -.3, .11), (4.7, 4.5, -.4, .095), (5.1, 5.0, -.5, .08), (5.6, 5.3, -.6, .065), (5.9, 5.9, -.7, .045)], [(2.5, 2.8, .1, .12), (3.4, 3.9, .9, .10), (3.9, 4.5, 1.3, .085), (4.6, 5.3, 1.7, .065), (5.1, 6.6, 2.1, .045)], [(.2, .3, .15, .17), (1.2, 1.25, .5, .14), (2.0, 2.0, .5, .13), (2.5, 2.45, .3, .11)]]
    m = 74; a = np.arange(m) * G; u = (np.arange(m) + .5) / m; ct = 1 - 1.34 * u; st = np.sqrt(np.maximum(0, 1 - ct * ct)); D = np.stack([np.cos(a) * st, ct, np.sin(a) * st], 1) + r.normal(0, .06, (m, 3)); mid = np.array([x + 2.05, y + 6.0, z - .1]); C = mid + D * [4.45, 2.45, 3.85] * (.86 + .20 * r.random((m, 1))); C[:, 1] = np.maximum(C[:, 1], y + 4.9 + .7 * r.random(m)); own = r.integers(0, m, 1750); rr = (.62 + .42 * r.random(m))[own]; e = unit(r.normal(0, 1, (1750, 3)) + unit(C[own] - mid) * .55 + [0, .35, 0]); M = C[own] + e * (rr * (.55 + .45 * r.random(1750)))[:, None] * [1, .72, 1]; q = np.concatenate([np.ones(1750), np.full(420, .5)]); i_ = r.normal(0, .42, (420, 3)) * [4.2, 1.5, 3.6] + mid + [0, .2, 0]; i_[:, 1] = np.maximum(i_[:, 1], y + 5.0); M = np.concatenate([M, i_]); e = np.concatenate([e, unit(i_ - mid)]); n = len(M); out = unit(e * .75 + unit((M - mid + [0, 1.2, 0]) / [4.95, 3.2, 4.3]) * .6); ey = unit(out * .7 + r.normal(0, .42, M.shape) + [0, .35, 0]); ex = unit(np.cross(ey, unit(out + r.normal(0, .5, M.shape) + [0, .25, 0]))); lit = np.clip(.62 + .50 * e[:, 1], .30, 1.05) * np.where(q < 1, .5, 1.); card(g, M, ex, ey, .33 * (.78 + .5 * r.random(n)), 1., 'meto', np.array([.98, 1., .86]) * lit[:, None] * (.86 + .28 * r.random((n, 1))) * (1 + r.normal(0, .02, (n, 3))), N=unit(out * .8 + [0, .35, 0] + r.normal(0, .14, M.shape)), flip=r.random(n) < .5)
    limbs(g, r, at, L, M[r.permutation(n)[:900]], bark=(.52, .47, .43), tint=(1.40, 1.36, 1.32))
    for i in range(7): a_ = i * .9 + .3; pipe(g, [(x + .22 * math.cos(a_), y + .40, z + .22 * math.sin(a_), .12), (x + .50 * math.cos(a_), y + .08, z + .50 * math.sin(a_), .11), (x + .85 * math.cos(a_), y - .08, z + .85 * math.sin(a_), .05)], 'bark2', 6, tint=(1.40, 1.36, 1.32))
def knot(g, r):
    """the small twisted tree inside the fence, before the old fig: a short thick trunk that forks low, broad green leaves in bunches at the ends (IMG_7875)"""
    at = (-6.4, 20.5); x, z = at; y = Y(x, z)
    L = [[(0, -.2, 0, .52), (0, .3, 0, .37), (0, 1.2, 0, .32), (.08, 2.0, 0, .32)], [(.05, 1.8, 0, .26), (.7, 2.4, .1, .24), (1.4, 2.95, .2, .21), (2.0, 3.4, .3, .19), (2.4, 3.75, .3, .17), (3.1, 4.15, .4, .13), (4.0, 4.4, .5, .08)], [(0, 1.9, 0, .20), (.25, 2.7, -.2, .17), (.5, 3.15, -.4, .15), (1.0, 3.4, -.6, .135), (1.7, 3.42, -.8, .125), (2.1, 3.7, -.9, .10), (2.3, 4.2, -1.0, .08), (2.6, 5.0, -1.1, .05)], [(-.1, 1.7, 0, .09), (-.7, 1.9, .3, .07), (-1.05, 2.4, .5, .055), (-1.6, 2.7, .7, .04)], [(.2, 2.6, -.1, .08), (0.0, 3.2, .4, .06), (-.1, 3.8, .7, .05), (-.5, 4.3, .9, .035)], [(1.0, 3.4, -.5, .06), (.8, 4.2, -.2, .045), (1.0, 5.0, 0, .03)]]
    C = np.array([(.7, 6.2), (0, 5.7), (1.0, 5.5), (1.7, 5.9), (2.1, 6.4), (2.9, 5.9), (1.2, 5.0), (2.1, 4.7), (2.6, 5.2), (2.9, 4.4), (-.7, 4.2), (-.3, 4.0), (-1.9, 4.2), (-2.5, 4.2), (-1.2, 2.8), (-.7, 2.8), (1.2, 2.9), (-1.5, 3.5), (3.6, 4.9), (4.2, 4.6), (.4, 4.6), (3.3, 6.2), (1.5, 6.6), (4.0, 5.5)]); P_ = []
    for a, b in C: dz = r.normal(0, .9); P_ += [(x + a + r.normal(0, .22), y + b + r.normal(0, .18), z + dz + r.normal(0, .22)) for _ in range(9)]
    M = np.array(P_); n = len(M); out = unit(M - [x + 1, y + 3.6, z]); ey = unit(out * .6 + r.normal(0, .45, M.shape) + [0, .4, 0]); ex = unit(np.cross(ey, unit(out + r.normal(0, .5, M.shape)))); card(g, M, ex, ey, .36 * (.8 + .5 * r.random(n)), 1., 'broad', np.array([.80, .92, .74]) * (.8 + .35 * r.random((n, 1))), N=unit(out + [0, .4, 0]), flip=r.random(n) < .5); limbs(g, r, at, L, M, bark=(.50, .44, .38), s=.22, tint=(1.05, 1., .95))
def figtree(g, r):
    """the old fig behind the gable: a trunk of five joined stems on roots like walls, three great arms (IMG_7873, 7875), over them a crown thirty metres wide as the survey has it"""
    z = 5.2; y = Y(-7.6, 5.2)
    pipe(g, [(-9.0, y - .9, z, 1.25), (-9.5, 1.5, z, .92), (-10.4, 4.1, z + .1, .72), (-11.75, 6.5, z + .3, .66), (-13.0, 8.4, z + .7, .60), (-14.6, 9.6, z + 1.2, .56), (-16.2, 11.0, z + 2.0, .50), (-18.8, 13.4, z + 3.2, .42), (-21.6, 15.4, z + 4.5, .32), (-23.6, 17.0, z + 5.4, .2)], 'bark2', 16)
    pipe(g, [(-13.2, 8.5, z + .7, .40), (-14.2, 10.6, z - .6, .36), (-15.2, 13.0, z - 2., .30), (-16.6, 16.0, z - 3.4, .22)], 'bark2', 11); pipe(g, [(-8.8, 1.0, z - .2, .80), (-9.1, 2.6, z - .2, .52), (-9.35, 5.4, z - .3, .44), (-9.8, 8.8, z - .4, .40), (-10.3, 11.5, z - .3, .36), (-10.0, 13.8, z + .2, .32), (-9.4, 17.0, z + .8, .24)], 'bark2', 13)
    pipe(g, [(-6.6, y - .9, z, 1.75), (-7.0, 1.6, z, 1.42), (-7.2, 3.6, z, 1.08), (-7.3, 5.2, z, .90), (-6.85, 8.0, z + .2, .80), (-6.35, 10.6, z + .5, .74), (-5.9, 13.4, z + 1., .62), (-5.6, 16.4, z + 1.4, .48), (-5.2, 19.0, z + 1.8, .30)], 'bark2', 18); pipe(g, [(-7.1, 5.0, z, .75), (-6.0, 6.7, z + .3, .56), (-4.5, 7.9, z + 1.0, .48), (-2.9, 9.0, z + 1.8, .42), (-1.8, 10.7, z + 2.4, .36), (-1.3, 12.8, z + 3.0, .30), (.6, 15.4, z + 3.4, .22), (3.0, 17.2, z + 3.2, .15)], 'bark2', 12)
    for a, l in ((2.9, 6.4), (3.5, 5.2), (2.35, 5.6), (1.75, 6.6), (1.1, 6.0), (.5, 7.2), (-.05, 5.4), (-.7, 4.2), (4.2, 3.6), (1.4, 5.0), (2.05, 6.2), (.1, 6.3)):           # roots: ridges that run out from it, knee high at the trunk
        x0, z0 = -7.9 + 1.6 * math.cos(a), z + 1.0 * math.sin(a); L_ = l * (.85 + .3 * r.random()); t = np.linspace(0, 1, 6); b = a + r.normal(0, .25) * t; X = x0 + np.cos(b) * L_ * t; Z = z0 + np.sin(b) * L_ * t; pipe(g, [(X[i], Y(X[i], Z[i]) + (.95 * (1 - t[i]) ** 2.2 - .02 - .10 * t[i]), Z[i], .42 * (1 - t[i]) ** 1.1 + .07) for i in range(6)], 'bark2', 8)
    c = next(q for q in CROWNS if q['id'] == 'fig'); k = KIND['fig']; A = np.array(c['p'], float) / 10; ctr = np.array([-7., 12., 7.5]); R = np.array([17., 11., 16.]); A = A[A[:, 1] > 7.0]; M = np.concatenate([A, A[r.integers(0, len(A), 1700)] + r.normal(0, .85, (1700, 3))]); n = len(M); out = unit((M - ctr) / R ** 1.2 + [0, .15, 0]); ey = unit(out * .5 + r.normal(0, .45, M.shape) + [0, .15, 0]); ex = unit(np.cross(ey, unit(out + r.normal(0, .5, M.shape) + [0, .4, 0]))); col = np.array(k['tint']) * (.86 + .24 * r.random((n, 1))) * (1 + r.normal(0, .03, (n, 3))); card(g, M, ex, ey, .86 * (.8 + .45 * r.random(n)), 1., 'fig', col, N=unit(out + [0, .3, 0] + r.normal(0, .12, M.shape)), flip=r.random(n) < .5)
    ends = [(-23.6, 17.0, z + 5.4, .2), (-16.6, 16.0, z - 3.4, .22), (-9.4, 17.0, z + .8, .24), (-5.2, 19.0, z + 1.8, .30), (3.0, 17.2, z + 3.2, .15), (-1.3, 12.8, z + 3.0, .24), (-14.6, 9.6, z + 1.2, .3)]; E_ = np.array(ends); own = np.argmin(((A[:, None] - E_[None, :, :3]) ** 2).sum(2), 1)
    for i, (x, yy, zz, w) in enumerate(ends):
        q = A[own == i]
        if len(q) < 8: continue
        T0 = np.array([[x, yy, zz], [x + .1, yy + .4, zz], [x, yy + .8, zz + .1]]); O, par = TR.grow(r, T0, q[r.permutation(len(q))[:150]], 1.0, 60., 1.4, up=.0, wob=.2, most=90); rad = TR.thick(O, par, w, .02, 2.3); wood(g, O, par, rad, .055, (.44, .39, .33), sides=(7, 5, 3))
def young(g, r):
    """a bare young tree between two stakes, a ring of earth round it (IMG_7870)"""
    x, z = -16.1, 85.45; y = Y(x, z); r2 = np.random.default_rng(5); A = []; at = 0; todo = [(np.array([x, y - .05, z]), unit(np.array([.01, 1, .02])), .052, 3.55, 0)]
    while todo:
        p, d, w, l, k = todo.pop(); m = max(3, int(l / .22) + 1) if k < 2 else 3; Q = [np.append(p, w)]; q, e = p.copy(), d.copy()
        for i in range(1, m + 1):
            e = unit(e + r2.normal(0, .07 + .03 * k, 3) + [0, .10 * (k > 0), 0]); q = q + e * l / m; f = i / m; Q.append(np.append(q, max(.0022, w * (1 - .86 * f)))); lo = .36 if k == 0 else .12
            if k < 3 and f > lo:
                for _ in range(2 if k == 0 else 1 + (r2.random() < .55)): az = r2.random() * 6.283; s = unit(np.cross(e, [math.cos(az), .2, math.sin(az)])); v = unit(e * .72 + s * (.80 - .10 * k)); todo.append((q.copy(), v, max(.0030, Q[-1][3] * (.62 if k else .50)), l * (1 - f * .55) * ((.40, .52, .52)[k]) * (.7 + .5 * r2.random()), k + 1))
        v, nn, u, t = tube(np.array(Q), 6 if k == 0 else 4 if k == 1 else 3, 1); A.append((v, nn, u, t + at)); at += len(v)
    g.add(*[np.concatenate([q[i] for q in A]) for i in range(4)], 'bark2'); g.K[-1] = g.K[-1] * np.array([.30, .26, .22])
    for dx, dz, t in ((-.24, .23, .05), (.13, -.24, -.07)): g.cyl((x + dx, y - .2, z + dz), (x + dx + t * .4, y + 2.05, z + dz + t), .028, 'stake', n=7); g.tube([(x + dx, y + 1.42, z + dz), (x, y + 1.44, z)], .008, 'black', 4)
def grate(g, r):
    """the wind-turned tree in the paved corner: a pale crooked trunk through an iron grate, a head of thick leaves that streams inland (IMG_7869)"""
    x, z = -15.1, 104.9; y = Y(x, z); pipe(g, [(x, y - .05, z, .125), (x + .02, y + .9, z, .105), (x + .06, y + 1.55, z + .02, .10), (x + .05, y + 2.0, z, .115), (x + .02, y + 2.35, z, .12)], 'bark2', 10)
    A = [[(x + .02, y + 2.2, z, .10), (x - .55, y + 2.75, z + .15, .075), (x - .75, y + 3.35, z + .25, .055), (x - .5, y + 4.1, z + .3, .03)], [(x + .04, y + 2.3, z, .10), (x + .25, y + 3.0, z - .05, .08), (x + .8, y + 3.7, z - .15, .06), (x + 1.5, y + 4.4, z - .25, .035)], [(x, y + 2.35, z, .09), (x + .1, y + 3.1, z + .2, .07), (x + .15, y + 4.2, z + .35, .05), (x + .3, y + 5.0, z + .3, .03)], [(x + .03, y + 1.95, z, .06), (x + .5, y + 2.15, z - .45, .045), (x + .85, y + 2.5, z - .7, .035), (x + 1.35, y + 2.55, z - .95, .018)], [(x - .02, y + 1.5, z, .055), (x - .3, y + 1.8, z - .1, .05), (x - .35, y + 2.2, z - .16, .04), (x - .15, y + 2.5, z - .2, .03)]]
    [pipe(g, a, 'bark2', 8) for a in A]; r2 = np.random.default_rng(14); H = [((x - .6, y + 4.1, z + .3), .55), ((x - .1, y + 4.5, z + .2), .50), ((x + 1.2, y + 4.4, z - .2), .55), ((x + 1.6, y + 4.7, z - .1), .42), ((x + .4, y + 4.95, z + .3), .58), ((x + .8, y + 4.0, z - .1), .45), ((x + 1.35, y + 2.6, z - .9), .24), ((x + 1.0, y + 2.75, z - .8), .20), ((x - .8, y + 3.4, z + .3), .40), ((x - 1.0, y + 3.8, z + .1), .34), ((x + 1.95, y + 3.95, z - .2), .38), ((x + 2.2, y + 3.7, z - .3), .26), ((x + .2, y + 3.9, z + .4), .38)]
    for c, q in H:
        n = int(230 * q * q + 16); d = unit(r2.normal(0, 1, (n, 3))); M = np.array(c) + d * q * (.35 + .65 * r2.random((n, 1)) ** .5) * [1.1, .8, 1.]; ey = unit(d + [.35, .25, 0] + r2.normal(0, .35, d.shape)); ex = unit(np.cross(ey, unit(d + r2.normal(0, .6, d.shape) + [0, .2, 0]))); card(g, M, ex, ey, .19 * (.8 + .4 * r2.random(n)), 1., 'fig', np.tile([.80, .90, .78], (n, 1)) * (.9 + .2 * r2.random((n, 1))), N=unit(d + [0, .3, 0]))
    with g.at(x, y + .052, z, ry=36): g.picture((-.92, 0, .92), (.92, 0, .92), (.92, 0, -.92), (-.92, 0, -.92), 'grate', lm=14)
    for a_, b_, q in ((-14.22, 104.22, .19), (-14.57, 101.76, .36)): yy = Y(a_, b_) + (.055 if q < .3 else .030); g.picture((a_ - q, yy, b_ + q * .8), (a_ + q, yy, b_ + q * .8), (a_ + q, yy, b_ - q * .8), (a_ - q, yy, b_ - q * .8), 'lid', lm=0)
def flax(g, r, x, z, n=46, H=1.45, dark=True):
    """New Zealand flax: a sheaf of straps, bronze ones and green"""
    y = Y(x, z)
    for i in range(n):
        a = r.random() * 6.283; e = .25 + .95 * r.random(); h_ = H * (.65 + .45 * r.random()); o = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)]); t = np.linspace(0, 1, 5); P_ = [np.array([x, y, z]) + o * (.10 + e * h_ * .55 * q ** 1.7) + [0, h_ * (q - .22 * e * q ** 3), 0] for q in t]; w = .034 * (1 - t ** 3) + .004; V = np.concatenate([[p - s * k, p + s * k] for p, k in zip(P_, w)]); nn = unit(np.array([0, .6, 0]) + o * -.3 + r.normal(0, .1, 3)); T = [q for j in range(4) for q in ([2 * j, 2 * j + 1, 2 * j + 3], [2 * j, 2 * j + 3, 2 * j + 2])]; g.add(V, np.tile(nn, (10, 1)), np.zeros((10, 2)), T, 'strap'); c = np.array([.20, .085, .07]) if dark and r.random() < .78 else np.array([.14, .20, .06]); g.K[-1] = g.K[-1] * (c * (.7 + .6 * r.random()))[None] * np.repeat(.55 + .45 * t, 2)[:, None]
def mound(g, r, x, z, R, H, tint=(1., 1., 1.), cell='small'):
    """a low bush"""
    y = Y(x, z); n = int(26 * R * R + 12); a, q = r.random(n) * 6.283, r.random(n) ** .5; d = np.stack([q * np.cos(a), np.sqrt(np.maximum(0, 1 - q * q)), q * np.sin(a)], 1); M = np.array([x, y, z]) + d * [R, H, R] * .86; ey = unit(d + r.normal(0, .35, d.shape) + [0, .4, 0]); ex = unit(np.cross(ey, unit(d + r.normal(0, .5, d.shape)))); card(g, M, ex, ey, .30 * (.8 + .5 * r.random(n)), 1., cell, np.array(tint) * (.88 + .24 * r.random((n, 1))), N=unit(d + [0, .3, 0]))
GONE = {'fig', 's5', 'po', 'w1', 'w2', 'nw1', 'p4', 'p5', 'p8', 'p9', 'p10'}                                              # built by hand, or gone by 2021, or palms (p…)
AS = {'m1': dict(k='dark', grow=1.35, up=1.5), 'm2': dict(k='dark', grow=1.5, up=2.2), 'm4': dict(k='dark', grow=1., up=.9), 'n9': dict(k='dark'), 'n13': dict(k='dark'), 'c1': dict(k='broad')}         # grown since the survey (IMG_7877)
def build(g):
    r = np.random.default_rng(21)
    for i, p in enumerate(P.FARPALM): farpalm(g, r, *p, i)
    cypress(g, r, -27.6, 18.3, 5.1, 2.8, 8.0); cypress(g, r, -35.0, 8.7, 3.5, 1.2, 5.6, .75); cypress(g, r, -40.3, -54.8, 5.2, 1.0, 9.8, .9); silver(g, np.random.default_rng(31)); poh(g, np.random.default_rng(41)); knot(g, np.random.default_rng(43))
    for i, p in enumerate(P.FAN): fan(g, r, *p, i)
    for i, p in enumerate(P.DATE): date(g, r, *p, i)
    for c in CROWNS:
        if c['id'] in GONE: continue
        q = AS.get(c['id'], {}); c = {**c, 'kind': q.get('k', c['kind'])}
        if 'grow' in q: A = np.array(c['p'], float); m = A.mean(0); A = (A - m) * [q['grow'], 1.15, q['grow']] + m + [0, q['up'] * 10, 0]; c = {**c, 'p': A.tolist(), 'R': c['R'] * q['grow'], 'top': c['top'] + q['up']}
        far = c['z'] > 104 or c['x'] > 66 or c['z'] < -20
        crown(g, r, c, near=not far)
    figtree(g, r); pruned(g, r); young(g, r); grate(g, r)
    for dx, dz, k in ((-.5, .9, 1), (.6, 1.4, 0), (1.5, .5, 1), (-1.0, .2, 0), (.4, -.8, 1), (1.7, 1.6, 0)): flax(g, r, 8.2 + dx, 30.6 + dz, dark=bool(k))          # round the lamp where the walks meet (IMG_7873)
    for x, z, R, H in ((7.0, 29.8, .55, .45), (9.6, 31.8, .6, .5), (7.4, 32.4, .5, .4)): mound(g, r, x, z, R, H, (.9, 1., .8))
    for x in np.arange(-23.5, -14, 1.5): mound(g, r, x + r.normal(0, .2), -.9 + r.normal(0, .15), .62, .75 + .3 * r.random(), (.85, .95, .8), 'glossy')                         # by the library's low windows
    for x, z in [(2.2 + r.normal(0, .15), t) for t in np.arange(-29, -20, 1.1)] + [(1.6 + r.normal(0, .15), t) for t in np.arange(-8.5, -1, 1.1)]: mound(g, r, x, z, .7, 1.2, (.8, .9, .78))
