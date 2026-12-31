"""What grows in the garden: clipped box in rows, balls and barrels, laurels on bare stems, oleanders in their rings, vines over the arbours, date palms, ivy, what lies low in the beds."""
import numpy as np, math
unit = lambda v: np.asarray(v, float) / max(np.linalg.norm(v), 1e-9)
TW = {n: (i / 6, 0, (i + 1) / 6, 1) for i, n in enumerate(('laurel', 'nerium2', 'pome', 'rose', 'nerium', 'head'))}; HB = dict(ivy=(0, 0, .2, 1), silver=(.2, 0, .4, 1), lavender=(.4, 0, .6, 1), strap=(.6, 0, .8, 1), cover=(.8, 0, 1, 1)); BU = [(i / 5, 0, (i + 1) / 5, 1) for i in range(5)]; GR = [(0, 0, .25, 1), (.25, 0, .5, 1), (.5, 0, .75, 1), (.75, 0, 1, 1)]
def card(g, c, a, b, mat, uv, bend=0., out=None):
    """a picture on two triangles about c: a its half width, b its half height (vectors); its light is even. out: which way the bush is open there: a head of leaves is lit as the one round thing it is, light above and dark below, not sheet by sheet"""
    c, a, b = (np.asarray(q, float) for q in (c, a, b)); n = unit(np.cross(a, b)); u0, v0, u1, v1 = uv; k = n * np.linalg.norm(b) * bend
    if out is not None: o = unit(out); n = unit(o * .8 + n * (.2 if n @ o >= 0 else -.2))
    if bend: g.add([c - a - b, c + a - b, c - a + k, c + a + k, c - a + b, c + a + b], [n] * 6, [[u0, v0], [u1, v0], [u0, (v0 + v1) / 2], [u1, (v0 + v1) / 2], [u0, v1], [u1, v1]], [[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4]], mat)
    else: g.add([c - a - b, c + a - b, c + a + b, c - a + b], [n] * 4, [[u0, v0], [u1, v0], [u1, v1], [u0, v1]], [[0, 1, 2], [0, 2, 3]], mat)
def dense(P, step=.45, closed=False):
    """points along a broken line, no further apart than step"""
    P = [np.asarray(p, float) for p in P] + ([np.asarray(P[0], float)] if closed else []); o = [P[0]]
    for a, b in zip(P, P[1:]): n = max(1, int(math.ceil(np.linalg.norm(b - a) / step))); o += [a + (b - a) * (i + 1) / n for i in range(n)]
    return np.array(o)
def hedge(g, r, path, w=.42, h=.42, y=0., closed=False, tips=True, step=.4, lean=.012, lm=9, solid=True, m=('box', 'boxs')):
    """a clipped row of box along a line in the ground: two faces and a top with eased edges, a ragged rim of tips where the shears passed"""
    C = dense(path, step, closed); n = len(C); T = np.gradient(C, axis=0) if not closed else np.roll(C[:-1], -1, 0) - np.roll(C[:-1], 1, 0)
    if closed: T = np.vstack([T, T[:1]])
    # at a corner the line's two sides meet in a mitre
    S = np.diff(C, axis=0); S /= np.linalg.norm(S, axis=1)[:, None]; N = np.zeros_like(C); a = np.stack([-S[:, 1], S[:, 0]], 1); N[1:-1] = a[:-1] + a[1:]; N[0], N[-1] = a[0], a[-1]
    if closed: N[0] = N[-1] = a[0] + a[-1]
    k = np.linalg.norm(N, axis=1)[:, None]; N = N / k; mit = np.ones(n); mit[1:-1] = 1 / np.maximum(.45, (N[1:-1] * a[:-1]).sum(1)); 
    if closed: mit[0] = mit[-1] = 1 / max(.45, float(N[0] @ a[0]))
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]); H = h + .012 * np.sin(s * 2.1 + r.random() * 6) + .008 * np.sin(s * 5.3 + r.random() * 6); q = w / 2; e = .045
    prof = [(-q, 0.), (-q - lean, H - e), (-q + e * .4, H - e * .28), (-q + e * 1.4, H + .004), (0, H + .012), (q - e * 1.4, H + .004), (q - e * .4, H - e * .28), (q + lean, H - e), (q, 0.)]; rows = []
    for a_, b in prof: b = np.broadcast_to(b, (n,)); wob = .007 * np.sin(s * 3.7 + a_ * 40); rows.append(np.stack([C[:, 0] + N[:, 0] * (a_ * mit + wob * np.sign(a_)), y + b, C[:, 1] + N[:, 1] * (a_ * mit + wob * np.sign(a_))], 1))
    P = np.array(rows); nx = np.cross(P[0][1] - P[0][0], P[1][0] - P[0][0]); out = np.array([-N[0][0], 0, -N[0][1]]); ln = np.concatenate([np.zeros((1, n)), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2), 0)], 0); UV = np.stack([np.tile(s, (len(prof), 1)), ln], 2)
    if nx @ out < 0: P = P[:, ::-1]; UV = UV[:, ::-1]
    g.net(P[:3], m[1], lm=lm, uv=UV[:3]); g.net(P[2:7], m[0], lm=lm, uv=UV[2:7]); g.net(P[6:], m[1], lm=lm, uv=UV[6:])
    if not closed:
        for j, z in ((0, -1), (-1, 1)):
            R = np.array([p[j] for p in rows]); m = R.mean(0); d = np.array([S[j][0], 0, S[j][1]]) * z; T3 = [[0, i, i + 1] for i in range(1, len(R) - 1)]; fl = np.cross(R[1] - R[0], R[4] - R[0]) @ d < 0; g.add(R, np.tile(d, (len(R), 1)), np.stack([(R - R[0]) @ np.array([N[j][0], 0, N[j][1]]), R[:, 1] - y], 1), [t[::-1] for t in T3] if fl else T3, 'boxs')
    if tips:
        for z in (-1, 1):
            for off, sk, hh, up in ((q - .012, -.016, .045, .030), (q * .45, .010, .036, .050)):                                                    # (they start on the skin, never under it, and look up: a tip has the light the shorn top has)
                A = np.stack([C[:, 0] + N[:, 0] * z * off * mit, y + H + sk, C[:, 1] + N[:, 1] * z * off * mit], 1); B = A + np.stack([N[:, 0] * z * up, np.full(n, hh), N[:, 1] * z * up], 1); u = s / 1.0 + r.random(); nn = unit(np.stack([N[:, 0] * z * .45, np.full(n, .9), N[:, 1] * z * .45], 1)); i = np.arange(n - 1)
                g.add(np.concatenate([A, B]), np.concatenate([nn, nn]), np.concatenate([np.stack([u, np.full(n, .11)], 1), np.stack([u, np.full(n, .975)], 1)]), np.concatenate([np.stack([i, i + 1, i + n + 1], 1), np.stack([i, i + n + 1, i + n], 1)]), 'boxtip')
    if solid:
        for a_, b in zip(C, C[1:]):                                                                 # (a slanting piece in short boxes, so that none stands out over the path beside it)
            k = max(1, math.ceil(min(abs(b[0] - a_[0]), abs(b[1] - a_[1])) / .14)); m = q * .8 - (.07 if k > 1 else 0); P = [a_ + (b - a_) * i / k for i in range(k + 1)]; [g.solid([min(u[0], v[0]) - m, y, min(u[1], v[1]) - m], [max(u[0], v[0]) + m, y + h, max(u[1], v[1]) + m]) for u, v in zip(P, P[1:])]
def ballof(g, r, x, z, R=.33, h=None, y=0., mat='box', n=22, m=11, ivy=False):
    """a ball of clipped box, or (h given) a barrel with a round head; ivy: grown over with ivy instead"""
    h = h or R * 1.85; t = np.linspace(0, 1, m + 1); prof = []
    e = .55 if ivy else .85                                                                        # (ivy keeps the frame's barrel: a flatter head)
    for q in t: b = q * h; k = h - R * e; prof.append((R * (.90 + .10 * min(1, b / .25)) if b < k else R * max(0., 1 - ((b - k) / (h - k)) ** (2.6 if ivy else 2)) ** .5, b))
    P = np.zeros((m + 1, n, 3)); a = np.arange(n) * 2 * math.pi / n
    for j, (q, b) in enumerate(prof): w = 1 + .022 * np.sin(a * 3 + r.random() * 6) + r.normal(0, .010, n); P[j] = np.stack([x + max(q, .004) * w * np.cos(a), np.full(n, y + b), z - max(q, .004) * w * np.sin(a)], 1)
    P = np.concatenate([P, P[:, :1]], 1); u = np.linspace(0, 2 * math.pi * R, n + 1); v = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.array(prof), axis=0).T))]); g.net(P, 'herbball' if ivy else mat, lm=0, uv=np.stack(np.meshgrid(u, v), 2))
    k = int((64 if not ivy else 175) * (R / .33) ** 1.6 * (h / (2.4 * R) if ivy else 1))
    for i in range(k):
        q = r.random() ** .7; j = min(m - 1, int(q * m)); a_ = r.random() * 6.283; R_, b = prof[j][0] + (prof[j + 1][0] - prof[j][0]) * (q * m - j), h * q; o = np.array([math.cos(a_), 0, -math.sin(a_)]); nn = unit(o * max(.15, 1 - q ** 3) + [0, q ** 2 * 1.3, 0]); c = np.array([x, y, z]) + o * R_ + [0, b, 0]; tx = unit(np.cross([0, 1, 0], nn) + 1e-6); ty = np.cross(nn, tx)
        if ivy: s = min(.125, R * .42) * (.80 + .4 * r.random()); e = r.random() * 6.283; card(g, c + nn * (.006 + .026 * r.random()), (tx * math.cos(e) + ty * math.sin(e)) * s + nn * .016 * r.normal(), (ty * math.cos(e) - tx * math.sin(e)) * s + nn * .016 * r.normal(), 'shoot', BU[4], bend=-.14, out=nn)
        else: s = .055; f = r.random() * .9; e = r.normal(0, .45); A = (tx * math.cos(e) + ty * math.sin(e)) * s; B = nn * .046 + ty * .034; o = c + nn * .003; g.add([o - A, o + A, o + A + B, o - A + B], [nn] * 4, [[f, .11], [f + .10, .11], [f + .10, .975], [f, .975]], [[0, 1, 2], [0, 2, 3]], 'boxtip')
    g.solid([x - R, y, z - R], [x + R, y + h, z + R])
def crown(g, r, c, R, n, size, uv, mat='twig', low=-.55, hollow=.55, up=.35):
    """a clipped or loose head of twigs: cards on an egg, their tips outward"""
    c, R = np.array(c, float), np.array(R, float)
    for i in range(n):
        d = unit(r.normal(0, 1, 3)); 
        if d[1] < low: d[1] = low; d = unit(d)
        q = hollow + (1 - hollow) * r.random() ** .7; p = c + d * R * q; o = unit(d + [0, up, 0] + r.normal(0, .28, 3)); s = size * (.8 + .4 * r.random()); a = unit(np.cross(o, r.normal(0, 1, 3))); card(g, p, a * s * .5, o * s * .5, mat, uv, bend=.12, out=d / R * R.mean() + [0, .30, 0])
def grown(g, r, at, stems, heads, n, half, uv, mat='twig', bark='bark', foot=.055, step=.10, least=.011, up=.05, lift=.25, along=.5, out=.6, loose=.28, tall=1., sides=(9, 6, 4), fill=46, C=None, R=None):
    """a tree or a bush that has grown: its limbs reach for the air it has (trees.py: grow) from its stems on to its heads of leaves ((middle, half its size) …), and n boughs' ends stand evenly among these, each on the limb nearest it; between the heads one sees through. at: where its foot is"""
    from scipy.spatial import cKDTree; import trees as TR
    at = np.array(at, float); A = np.concatenate([TR.egg(r, max(12, int(fill * (np.mean(q) / .3) ** 2)), c, q, top=.15) for c, q in heads]); lo = min(c[1] - q[1] * .9 for c, q in heads); A = A[A[:, 1] > lo]; P0, par0 = [], []
    for S in stems:
        S = dense(S, step); k = len(P0)
        for i, p in enumerate(S): P0.append(p); par0.append(-1 if (k == 0 and i == 0) else 0 if i == 0 else k + i - 1)
    P, par = TR.grow(r, P0, A[r.random(len(A)) < .5], step, 9., step * 1.35, up=up, wob=.14, most=120, par=par0); rad = TR.thick(P, par, foot, .004, 2.3); kids = [[] for _ in P]; [kids[p].append(i) for i, p in enumerate(par) if p >= 0]; todo = [(0, -1)]
    while todo:                                                                                       # the wood: the thickest way on from every fork, then each that leaves it
        i, frm = todo.pop(); L = [frm, i] if frm >= 0 else [i]
        while kids[L[-1]]:
            K = sorted(kids[L[-1]], key=lambda k: -rad[k]); todo += [(k, L[-1]) for k in K[1:] if rad[k] >= least]
            if rad[K[0]] < least * .5: break
            L.append(K[0])
        if len(L) < 3: continue
        q = rad[L]; q[0] = min(q[0], q[1] * 1.2) if frm >= 0 else q[0] * 1.25; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[L], axis=0), axis=1))]); k = np.unique(np.searchsorted(s, np.linspace(0, s[-1], max(3, min(12, int(s[-1] / .22) + 2)))).clip(0, len(L) - 1)); len(k) > 1 and g.tube(P[L][k] + at, [float(v) for v in q[k]], bark, n=sides[0] if q[0] > .035 else sides[1] if q[0] > .016 else sides[2], caps=False)
    M = A[r.permutation(len(A))[:n]].copy()
    for _ in range(6): i = cKDTree(M).query(A)[1]; c = np.zeros_like(M); w = np.zeros(len(M)); np.add.at(c, i, A); np.add.at(w, i, 1); k = w > 0; M[k] = c[k] / w[k][:, None]
    W = cKDTree(P); d, i = W.query(M); C = np.mean([c for c, _ in heads], 0) if C is None else np.array(C, float); near = cKDTree([c for c, _ in heads]); hc = np.array([c for c, _ in heads]); hr = np.array([q for _, q in heads]); j = near.query(M)[1]
    for m, w, k in zip(M, P[i], j):
        o = unit(m - C + 1e-6); hw = half * (.8 + .45 * r.random()); ey = unit(unit(m - w + 1e-6) * along + o * out + [0, lift, 0] + r.normal(0, loose, 3)); f = unit(o + r.normal(0, .6, 3) + [0, .25, 0]); ex = unit(np.cross(ey, f)); nc = unit((m - hc[k]) / hr[k]); card(g, m + at, ex * hw, ey * hw * tall, mat, uv if not isinstance(uv, list) else uv[int(r.integers(len(uv)))], bend=.12, out=nc * .5 + o * .5 + [0, .30, 0])
    return P + at, rad
def heads_on(r, n, C, R, size, lo=-.6, flat=.8, inner=.2):
    """n heads of leaves over a crown, from its top down"""
    O = []
    for i in range(n): y = 1 - (i + .5) / n * (1 - lo); q = math.sqrt(max(0, 1 - y * y)); a = i * 2.39996 + r.normal(0, .3); s = size * (.70 + .60 * r.random()); k = (.84 + .14 * r.random()) if r.random() > inner else .42 + .2 * r.random(); O.append((np.array([C[0] + math.cos(a) * q * max(.05, R[0] - s) * k, C[1] + y * max(.05, R[1] - s * flat) * k, C[2] + math.sin(a) * q * max(.05, R[2] - s) * k]), np.array([s, s * flat, s])))
    return O
def laurel(g, r, x, z, h=3.15, R=(1.12, .86, 1.12), y=0., stem=1.62, n=250):
    """a bay laurel on a bare grey stem, its head a flattened ball"""
    b = r.normal(0, .035, 4); S = [[0, -.02, 0], [b[0], stem * .35, b[1]], [b[2], stem * .75, b[3]], [b[2] * 1.2, stem, b[3] * 1.2]]; c = np.array([b[2], h - R[1], b[3]])
    grown(g, r, (x, y, z), [S], heads_on(r, 26 if n > 150 else 14, c, R, .34, lo=-.72), int(n * .92), .205, TW['laurel'], foot=.066, up=.10, lift=.20); g.solid([x - .09, y, z - .09], [x + .09, y + 2, z + .09])
def dome(g, r, x, z, R=(1.50, 1.80, 1.68), low=1.15):
    """a clipped tree like half a ball on a short crooked trunk, a bright green (0610, 0646)"""
    for a, q in ((.5, .42), (2.7, .55), (4.4, .36)): o = np.array([math.cos(a), 0, math.sin(a)]); g.tube([[x + o[0] * .05, -.02, z + o[2] * .05], [x + o[0] * .10, .55, z + o[2] * .12], [x + o[0] * R[0] * q * .6, low + .15, z + o[2] * R[2] * q * .6], [x + o[0] * R[0] * q, low + R[1] * .55, z + o[2] * R[2] * q]], [.125, .095, .070, .020], 'barkd', n=8, caps=False)
    crown(g, r, (x, low, z), R, 520, .42, TW['nerium'], low=.02, hollow=.74, up=.30); crown(g, r, (x, low, z), R, 110, .40, TW['laurel'], low=.02, hollow=.55, up=.30); g.solid([x - .15, 0, z - .15], [x + .15, 2, z + .15])
def oleander(g, r, x, z, R=.75, h=1.25, y=0., n=150, uv='oleander', ring=True):
    """a bush of many stems out of one foot, its heads in flower; it stands in a ring of clay"""
    if ring:
        with g.at(x, y, z): g.lathe([(.31, -.02), (.31, .10), (.285, .125), (.25, .10), (.24, .03)], 'terracotta', 24, 0); g.disc(.245, .05, 'soil', 20)
    if uv == 'oleander':                                                                          # (many straight shoots out of one foot, dark long leaves all up them, open between: 0577 to 0580, 0608)
        S, H = [], []
        for i in range(13):
            a = i * 2.39996 + r.normal(0, .2); q = math.sqrt((i + .5) / 13) * .86; o = np.array([math.cos(a), 0, math.sin(a)]); e = o * R * q + [0, h * (.74 - .26 * q ** 2 + .07 * r.normal()), 0]; S.append([o * .05, o * R * q * .40 + [0, h * .34, 0], e * [.86, .80, .86]]); H.append((e, np.array([.30, .36, .30]) * R / .5 * .74))
            i % 3 == 0 and H.append((o * R * q * .62 + [0, h * .34, 0], np.array([.24, .22, .24]) * R / .5 * .8))
        with g.tinted(.60, .66, .62): grown(g, r, (x, y, z), S, H, n, .150, [TW['nerium'], TW['nerium2']], bark='barkd', foot=.020, step=.07, least=.006, up=.35, lift=.85, along=.75, out=.35, loose=.22, tall=1.35, sides=(6, 4, 3), fill=60, C=(0, h * .30, 0))
    else:
        for i in range(16): a = i * 2.4; o = np.array([math.cos(a), 0, math.sin(a)]); q = .25 + .7 * r.random(); g.tube([[x + o[0] * .06, y, z + o[2] * .06], [x + o[0] * R * q * .45, y + h * .4, z + o[2] * R * q * .45], [x + o[0] * R * q * .9, y + h * .75, z + o[2] * R * q * .9]], [.014, .010, .005], 'barkd', n=4, caps=False)
        for i in range(n): a = r.random() * 6.283; q = r.random() ** .55; o = np.array([math.cos(a), 0, math.sin(a)]); b = .30 + .62 * r.random() * (1 - .45 * q ** 2); p = np.array([x, y + h * b, z]) + o * R * q; d = unit(o * (.25 + .8 * q) + [0, 1., 0] + r.normal(0, .16, 3)); s = .44 * (.8 + .4 * r.random()); k = unit(np.cross(d, r.normal(0, 1, 3))); card(g, p + d * s * .3, k * s * .5, d * s * .5, 'twig', TW[uv if uv != 'oleander' else 'nerium' if i % 2 else 'nerium2'], bend=.10, out=o * q + [0, .25 + 1.2 * (b - .30), 0])
    if uv == 'oleander':                                                                          # (its heads of flowers stand at the shoots' ends, out of the leaves, each by itself: 0579, 0608)
        for e, q in H:
            if e[1] < h * .36: continue
            for i in range(8):
                d = unit(unit(e * [1, 0, 1] + 1e-6) * (.25 + .55 * r.random()) + [0, 1., 0] + r.normal(0, .42, 3)); p = np.array([x, y, z]) + e + d * q * .98; s = .185 * (.8 + .4 * r.random()); w = unit(np.cross([0, 1, 0], d) + r.normal(0, .12, 3)); u = np.cross(d, w); card(g, p, w * s * .5, u * s * .5, 'twig', TW['head'], bend=.18, out=d + [0, .5, 0])
    g.solid([x - R * .6, y, z - R * .6], [x + R * .6, y + h, z + R * .6])
def pomegranate(g, r, x, z, h=2.5, R=(1.35, .85, 1.35), y=0., n=260, thick=1.):
    """an old pomegranate: a few crooked stems, a loose light green head, some fruit"""
    k = 1. if thick < 1.5 else 1.75; S = []                                                         # (several stems out of one foot, none of them straight, limbs that part from them, a wide head of loose tufts with air between, fruit all over it: 0579, 0596, 0597, 0602)
    for i, (a, q) in enumerate(((.5, .60), (2.5, .50), (4.4, .64)) if thick >= 1.5 else ((.4, .5), (1.9, .62), (3.3, .5), (4.9, .6))):
        o = np.array([math.cos(a), 0, math.sin(a)]); w = np.array([-o[2], 0, o[0]]); b0 = r.random() * 6.3; S.append([np.array([0, -.02, 0]) + o * .10 * k * min(1, t * 6) + o * R[0] * q * .62 * t ** 1.3 + w * .11 * k * math.sin(b0 + t * 5.2) * min(1, t * 3) + [0, h * .46 * t, 0] for t in np.linspace(0, 1, 6)])
    H = heads_on(r, 34 if thick >= 1.5 else 18, (0, h - R[1], 0), R, .22 * R[0], lo=-.62, flat=.72, inner=.12); P, rad = grown(g, r, (x, y, z), S, H, int(n * (.62 if thick >= 1.5 else .85)), .215, TW['pome'], bark='barkp', foot=.060 * k, step=.12, least=.010, up=.02, lift=.45, along=.6, out=.45, loose=.34, fill=40)
    for i in r.integers(0, len(H), 46 if thick >= 1.5 else 14): c, q = H[i]; g.ball(*(np.array([x, y, z]) + c + unit(r.normal(0, 1, 3) * (1, .7, 1) - [0, .3, 0]) * q * .95), .045, 'fruit', 8, 6)
    g.solid([x - .35, y, z - .35], [x + .35, y + 1.5, z + .35])
def tuft(g, r, x, z, kind, R=.35, h=.45, y=0., n=7):
    """a low plant: cards that cross at its foot"""
    for i in range(n): a = i * math.pi / n + r.normal(0, .15); o = np.array([math.cos(a), 0, math.sin(a)]); s = .85 + .3 * r.random(); t = np.array([-o[2], 0, o[0]]) * r.normal(0, .16) * h; card(g, [x + r.normal(0, .04), y + h * s / 2 - .02, z + r.normal(0, .04)], o * R * s, np.array([0, h * s / 2, 0]) + t, 'herb', HB[kind])
def fanpalm(g, r, x, z, s):
    """a clump of fan palms: six bare stems that lean apart, a head of stiff fans on each, the lowest hanging (0617-0619, 0632, 0635)"""
    for dx, dz, h, lx, lz in ((-.9, -.5, 4.45, -.35, -.2), (-.3, .6, 3.9, .1, .5), (.5, -.3, 3.3, .45, -.25), (1.2, .5, 3.7, .7, .35), (2.0, -.2, 2.7, .8, -.2), (-1.3, .5, 2.3, -.6, .4)):
        a = np.array([x + s * dx, 0, z + dz]); b = a + [s * lx, h, lz]; m = (a + b) / 2 + [-s * lx * .22, 0, -lz * .22]; g.tube([list(a), list(a * .55 + m * .45), list(m), list(m * .45 + b * .55), list(b)], [.13, .11, .10, .10, .12], 'trunk', n=8, caps=False)
        for i in range(38):
            f = (i + .5) / 38; e = math.radians(82 - 128 * f ** 1.1 + r.normal(0, 5)); q = i * 2.39996 + r.normal(0, .1); o = np.array([math.cos(q), 0, -math.sin(q)]); d = o * math.cos(e) + np.array([0, math.sin(e), 0]); L = .50 + .30 * r.random(); R = (.50 + .13 * r.random()); t = np.array([o[2], 0, -o[0]]); c = b + d * L; g.tube([list(b), list(c)], [.012, .008], 'stalk', n=3, caps=False)
            u = unit(d - np.array([0, .30 + .25 * f, 0])); k = R / 236 * 512; t = unit(t + np.cross(u, t) * r.normal(0, .28)); card(g, c + u * k * .227, t * k / 2, u * k / 2, 'fan', (0, 0, 1, 1), bend=.16)
        g.solid([a[0] - .14, 0, a[2] - .14], [a[0] + .14, 2, a[2] + .14])
def cover(g, r, poly, kind='cover', n=60, y=.03, s=.17, h=.13, drift=0):
    """a low carpet of leaves over a piece of a bed; drift: in so many patches of its own, bare ground between them"""
    P = np.array(poly, float); lo, hi = P.min(0), P.max(0); k = 0; t = 0; D = [(q, .35 + .75 * r.random()) for q in lo + (hi - lo) * r.random((drift * 3, 2)) if inside(P, q)][:drift]
    while k < n and t < n * 30:
        t += 1; q = lo + (hi - lo) * r.random(2)
        if D: o, R = D[t % len(D)]; a = r.random() * 6.283; q = o + R * r.random() ** .7 * np.array([math.cos(a) * 1.3, math.sin(a) * .8])
        if not inside(P, q): continue
        k += 1; a = r.random() * 6.283; e = np.array([math.cos(a), r.normal(0, .25), math.sin(a)]); f = np.array([-math.sin(a), r.normal(.12, .25), math.cos(a)]); card(g, [q[0], y + h * r.random(), q[1]], e * s * (.8 + .5 * r.random()), f * s * (.8 + .5 * r.random()), 'herb', HB[kind])
def inside(P, q):
    x, z = q; c = False; j = len(P) - 1
    for i in range(len(P)):
        if (P[i][1] > z) != (P[j][1] > z) and x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]: c = not c
        j = i
    return c
def palm(g, r, x, z, h=4.6, thick=.36, n=88, L=3.1, y=0., old=None):
    """a date palm: a trunk in the stubs of its old fronds, a head of long arching fronds"""
    ys = np.linspace(0, 1, 7); rad = np.array([thick * 1.28, thick * 1.08, thick, thick * .98, thick, thick * 1.10, thick * 1.05]); t = np.linspace(0, 2 * math.pi, 15); P = np.array([[[x + rr * math.cos(a), y + h * q, z - rr * math.sin(a)] for a in t] for q, rr in zip(ys, rad)]); uv = np.array([[[1.6 * k / 14 * 1, h * q] for k in range(15)] for q in ys]); g.net(P, 'trunk', uv=uv, lm=0); top = np.array([x, y + h, z])
    for i in range(int(26 * h)): a = i * 2.39996; q = (i + .5) / (26 * h); rr = np.interp(q, ys, rad); o = np.array([math.cos(a), 0, -math.sin(a)]); s = np.array([-o[2], 0, o[0]]); c = np.array([x, y + h * q, z]) + o * rr * .96; e = .10; b = c + o * .085 + [0, .16, 0]; g.add([c - s * e, c + s * e, b + s * e * .55, b - s * e * .55, c + [0, .19, 0]], [unit(o - [0, .4, 0])] * 4 + [[0, 1, 0]], [[0, 0], [.2, 0], [.2, .2], [0, .2], [.1, .3]], [[0, 1, 2], [0, 2, 3], [3, 2, 4]] if np.cross(2 * s, b - c) @ o > 0 else [[1, 0, 2], [2, 0, 3], [2, 3, 4]], 'stub')
    for i in range(n):
        a = i * 2.39996 + r.normal(0, .08); f = i / n; e = math.radians(86 - 88 * f ** 1.15 + r.normal(0, 4)); o = np.array([math.cos(a), 0, -math.sin(a)]); q = np.array([-o[2], 0, o[0]]); K = L * (.84 + .24 * r.random()) * (.92 + .16 * min(1, f * 2)); s = np.linspace(0, 1, 9); dr = .10 + .34 * math.cos(e) + .12 * r.random(); X = math.cos(e) * K * s + .10 * K * s ** 2 * math.sin(e); Y = math.sin(e) * K * s - dr * K * s ** 2.4; C = top + o * (.10 + X[:, None]) + np.array([0, 1, 0]) * (Y[:, None] - .10 * f); W = .47 * np.sin(np.pi * np.clip(.04 + .93 * s, 0, 1)) ** .7 * np.where(s < .12, 0.0, 1.)
        T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.cross(q, T); up *= np.sign(up[:, 1:2] + 1e-6); g.tube(C[:4], [.050, .038, .026, .016], 'stalk', n=5, caps=False); k0 = 1
        for z_ in (-1, 1): A = C + q * z_ * W[:, None] + up * W[:, None] * .34; Z = np.array([C, A])[:, k0:] if z_ > 0 else np.array([A, C])[:, k0:]; vv = np.array([[[k, .5] for k in s], [[k, 1.] for k in s]]) if z_ > 0 else np.array([[[k, 0.] for k in s], [[k, .5] for k in s]]); g.net(Z, 'frond', uv=vv[:, k0:], lm=0)
    g.solid([x - thick, y, z - thick], [x + thick, y + 3, z + thick])
def vines(g, r, lo, hi, n, size=None, kinds=(.50, .26, .18, .06)):
    """shoots of the vine over a box of air (an arbour's top, a post's height), a dozen leaves to a sheet: bigger outside, some young, some turning; size: single leaves of that size instead, where a shoot runs out alone"""
    lo, hi = np.array(lo, float), np.array(hi, float); m = (lo + hi) / 2; h = np.maximum((hi - lo) / 2, .05)
    for i in range(n if size else int(n * .72)):
        p = lo + (hi - lo) * r.random(3); d = (p - m) / h; k = int(np.argmax(np.abs(d))); f = np.zeros(3); f[k] = np.sign(d[k]); f = unit(f + r.normal(0, .5, 3) + [0, .35, 0]); q = (size * (1 + .7 * r.random())) if size else .150 * (.85 + .45 * r.random()); a = unit(np.cross(f, [0, 1, 0]) + r.normal(0, .3, 3)); a = unit(a - (a @ f) * f); b = np.cross(f, a); b = b if b[1] < 0 else -b; j = int(r.choice(4, p=kinds))
        if size: card(g, p, a * q, -b * q, 'grape', GR[j], bend=.16)
        else: card(g, p, a * q, -b * q, 'shoot', BU[j], out=np.where(np.arange(3) == k, np.sign(d[k]), .35 * d) + [0, .25, 0])
