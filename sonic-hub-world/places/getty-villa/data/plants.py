"""What grows in the garden: clipped box in rows, balls and barrels, laurels on bare stems, oleanders in their rings, vines over the arbours, date palms, ivy, what lies low in the beds."""
import numpy as np, math
unit = lambda v: np.asarray(v, float) / max(np.linalg.norm(v), 1e-9)
TW = dict(laurel=(0, 0, .2, 1), oleander=(.2, 0, .4, 1), pome=(.4, 0, .6, 1), rose=(.6, 0, .8, 1), nerium=(.8, 0, 1, 1)); HB = dict(ivy=(0, 0, .2, 1), silver=(.2, 0, .4, 1), lavender=(.4, 0, .6, 1), strap=(.6, 0, .8, 1), cover=(.8, 0, 1, 1)); GR = [(0, 0, .25, 1), (.25, 0, .5, 1), (.5, 0, .75, 1), (.75, 0, 1, 1)]
def card(g, c, a, b, mat, uv, bend=0.):
    """a picture on two triangles about c: a its half width, b its half height (vectors); its light is even"""
    c, a, b = (np.asarray(q, float) for q in (c, a, b)); n = unit(np.cross(a, b)); u0, v0, u1, v1 = uv
    if bend: k = n * np.linalg.norm(b) * bend; g.add([c - a - b, c + a - b, c - a + k, c + a + k, c - a + b, c + a + b], [n] * 6, [[u0, v0], [u1, v0], [u0, (v0 + v1) / 2], [u1, (v0 + v1) / 2], [u0, v1], [u1, v1]], [[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4]], mat)
    else: g.add([c - a - b, c + a - b, c + a + b, c - a + b], [n] * 4, [[u0, v0], [u1, v0], [u1, v1], [u0, v1]], [[0, 1, 2], [0, 2, 3]], mat)
def dense(P, step=.45, closed=False):
    """points along a broken line, no further apart than step"""
    P = [np.asarray(p, float) for p in P] + ([np.asarray(P[0], float)] if closed else []); o = [P[0]]
    for a, b in zip(P, P[1:]): n = max(1, int(math.ceil(np.linalg.norm(b - a) / step))); o += [a + (b - a) * (i + 1) / n for i in range(n)]
    return np.array(o)
def hedge(g, r, path, w=.42, h=.42, y=0., closed=False, tips=True, step=.4, lean=.012, lm=9, solid=True):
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
    g.net(P[:3], 'boxs', lm=lm, uv=UV[:3]); g.net(P[2:7], 'box', lm=lm, uv=UV[2:7]); g.net(P[6:], 'boxs', lm=lm, uv=UV[6:])
    if not closed:
        for j, z in ((0, -1), (-1, 1)):
            R = np.array([p[j] for p in rows]); m = R.mean(0); d = np.array([S[j][0], 0, S[j][1]]) * z; T3 = [[0, i, i + 1] for i in range(1, len(R) - 1)]; fl = np.cross(R[1] - R[0], R[4] - R[0]) @ d < 0; g.add(R, np.tile(d, (len(R), 1)), np.stack([(R - R[0]) @ np.array([N[j][0], 0, N[j][1]]), R[:, 1] - y], 1), [t[::-1] for t in T3] if fl else T3, 'boxs')
    if tips:
        for z in (-1, 1):
            for off, hh, up in ((q - .012, .052, .030), (q * .45, .046, .050)):
                A = np.stack([C[:, 0] + N[:, 0] * z * off * mit, y + H - .012, C[:, 1] + N[:, 1] * z * off * mit], 1); B = A + np.stack([N[:, 0] * z * up, np.full(n, hh), N[:, 1] * z * up], 1); u = s / 1.0 + r.random(); g.net(np.array([A, B]), 'boxtip', uv=np.array([np.stack([u, np.zeros(n)], 1), np.stack([u, np.ones(n)], 1)]), lm=0)
    if solid:
        for a_, b in zip(C, C[1:]): m = q * .8; g.solid([min(a_[0], b[0]) - m, y, min(a_[1], b[1]) - m], [max(a_[0], b[0]) + m, y + h, max(a_[1], b[1]) + m])
def ballof(g, r, x, z, R=.33, h=None, y=0., mat='box', n=22, m=11, ivy=False):
    """a ball of clipped box, or (h given) a barrel with a round head; ivy: grown over with ivy instead"""
    h = h or R * 1.85; t = np.linspace(0, 1, m + 1); prof = []
    for q in t: b = q * h; k = h - R * .85; prof.append((R * (.90 + .10 * min(1, b / .25)) if b < k else R * math.sqrt(max(0., 1 - ((b - k) / (h - k)) ** 2)), b))
    P = np.zeros((m + 1, n, 3)); a = np.arange(n) * 2 * math.pi / n
    for j, (q, b) in enumerate(prof): w = 1 + .022 * np.sin(a * 3 + r.random() * 6) + r.normal(0, .010, n); P[j] = np.stack([x + max(q, .004) * w * np.cos(a), np.full(n, y + b), z - max(q, .004) * w * np.sin(a)], 1)
    P = np.concatenate([P, P[:, :1]], 1); u = np.linspace(0, 2 * math.pi * R, n + 1); v = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.array(prof), axis=0).T))]); g.net(P, 'herbball' if ivy else mat, lm=0, uv=np.stack(np.meshgrid(u, v), 2))
    k = int((150 if not ivy else 90) * (R / .33) ** 2)
    for i in range(k):
        q = r.random() ** .7; j = min(m - 1, int(q * m)); a_ = r.random() * 6.283; R_, b = prof[j][0] + (prof[j + 1][0] - prof[j][0]) * (q * m - j), h * q; o = np.array([math.cos(a_), 0, -math.sin(a_)]); nn = unit(o * max(.15, 1 - q ** 3) + [0, q ** 2 * 1.3, 0]); c = np.array([x, y, z]) + o * R_ + [0, b, 0]; tx = unit(np.cross([0, 1, 0], nn) + 1e-6); ty = np.cross(nn, tx)
        if ivy: s = .075 * (.8 + .5 * r.random()); card(g, c + nn * .018, (tx * math.cos(i) + ty * math.sin(i)) * s + nn * .02 * r.normal(), (ty * math.cos(i) - tx * math.sin(i)) * s, 'herb', (.06, .3, .14, .7))
        else: s = .055; f = r.random() * .9; card(g, c + nn * .020, tx * s + nn * r.normal(0, .01), nn * .030 + ty * .02, 'boxtip', (f, 0, f + .10, 1))
    g.solid([x - R, y, z - R], [x + R, y + h, z + R])
def crown(g, r, c, R, n, size, uv, mat='twig', low=-.55, hollow=.55, up=.35):
    """a clipped or loose head of twigs: cards on an egg, their tips outward"""
    c, R = np.array(c, float), np.array(R, float)
    for i in range(n):
        d = unit(r.normal(0, 1, 3)); 
        if d[1] < low: d[1] = low; d = unit(d)
        q = hollow + (1 - hollow) * r.random() ** .7; p = c + d * R * q; o = unit(d + [0, up, 0] + r.normal(0, .28, 3)); s = size * (.8 + .4 * r.random()); a = unit(np.cross(o, r.normal(0, 1, 3))); card(g, p, a * s * .5, o * s * .5, mat, uv, bend=.12)
def laurel(g, r, x, z, h=3.15, R=(1.12, .86, 1.12), y=0., stem=1.62, n=250):
    """a bay laurel on a bare grey stem, its head a flattened ball"""
    t = .055; bend = r.normal(0, .03, 2); top = np.array([x + bend[0], y + stem, z + bend[1]]); g.tube([[x, y - .02, z], [x + bend[0] * .2, y + .08, z], [x + bend[0] * .6, y + stem * .6, z + bend[1] * .5], top], [t * 1.5, t * 1.08, t, t * .95], 'bark', n=9, caps=False); c = np.array([x, y + h - R[1], z])
    for i in range(7): a = i * .9 + r.random() * .5; o = np.array([math.cos(a), 0, math.sin(a)]); e = c + o * R[0] * (.55 + .2 * r.random()) + [0, R[1] * (.1 + .5 * r.random()), 0]; g.tube([top - [0, .05, 0], (top + e) / 2 + [0, .12, 0], e], [t * .55, t * .36, .010], 'bark', n=6, caps=False)
    crown(g, r, c, R, n, .50, TW['laurel'], low=-.50); g.solid([x - .09, y, z - .09], [x + .09, y + 2, z + .09])
def oleander(g, r, x, z, R=.75, h=1.25, y=0., n=150, uv='oleander', ring=True):
    """a bush of many stems out of one foot, its heads in flower; it stands in a ring of clay"""
    if ring:
        with g.at(x, y, z): g.lathe([(.31, -.02), (.31, .10), (.285, .125), (.25, .10), (.24, .03)], 'terracotta', 24, 0); g.disc(.245, .05, 'soil', 20)
    for i in range(16): a = i * 2.4; o = np.array([math.cos(a), 0, math.sin(a)]); q = .25 + .7 * r.random(); g.tube([[x + o[0] * .06, y, z + o[2] * .06], [x + o[0] * R * q * .45, y + h * .4, z + o[2] * R * q * .45], [x + o[0] * R * q * .9, y + h * .75, z + o[2] * R * q * .9]], [.014, .010, .005], 'barkd', n=4, caps=False)
    for i in range(n): a = r.random() * 6.283; q = r.random() ** .55; o = np.array([math.cos(a), 0, math.sin(a)]); b = .30 + .62 * r.random() * (1 - .45 * q ** 2); p = np.array([x, y + h * b, z]) + o * R * q; d = unit(o * (.25 + .8 * q) + [0, 1., 0] + r.normal(0, .16, 3)); s = .44 * (.8 + .4 * r.random()); k = unit(np.cross(d, r.normal(0, 1, 3))); card(g, p + d * s * .3, k * s * .5, d * s * .5, 'twig', TW['nerium' if uv == 'oleander' and (b < .62 or r.random() < .42) else uv], bend=.10)
    g.solid([x - R * .6, y, z - R * .6], [x + R * .6, y + h, z + R * .6])
def pomegranate(g, r, x, z, h=2.5, R=(1.35, .85, 1.35), y=0., n=260):
    """an old pomegranate: a few crooked stems, a loose light green head, some fruit"""
    c = np.array([x, y + h - R[1], z])
    for i in range(6): a = i * 1.05 + r.random() * .4; o = np.array([math.cos(a), 0, math.sin(a)]); g.tube([[x + o[0] * .10, y, z + o[2] * .10], [x + o[0] * .30 + r.normal(0, .05), y + .55, z + o[2] * .30], [x + o[0] * .55, y + 1.05, z + o[2] * .55 + r.normal(0, .06)], [x + o[0] * R[0] * .72, y + h * .72, z + o[2] * R[0] * .72]], [.055, .045, .034, .008], 'bark', n=7, caps=False)
    crown(g, r, c, R, n, .46, TW['pome'], low=-.42, hollow=.35, up=.55); [g.ball(*(c + unit(r.normal(0, 1, 3) * (1, .5, 1)) * np.array(R) * .93), .038, 'fruit', 8, 6) for _ in range(9)]; g.solid([x - .35, y, z - .35], [x + .35, y + 1.5, z + .35])
def tuft(g, r, x, z, kind, R=.35, h=.45, y=0., n=7):
    """a low plant: cards that cross at its foot"""
    for i in range(n): a = i * math.pi / n + r.normal(0, .15); o = np.array([math.cos(a), 0, math.sin(a)]); s = .85 + .3 * r.random(); t = np.array([-o[2], 0, o[0]]) * r.normal(0, .16) * h; card(g, [x + r.normal(0, .04), y + h * s / 2 - .02, z + r.normal(0, .04)], o * R * s, np.array([0, h * s / 2, 0]) + t, 'herb', HB[kind])
def cover(g, r, poly, kind='cover', n=60, y=.03, s=.17, h=.13):
    """a low carpet of leaves over a piece of a bed"""
    P = np.array(poly, float); lo, hi = P.min(0), P.max(0); k = 0; t = 0
    while k < n and t < n * 30:
        t += 1; q = lo + (hi - lo) * r.random(2)
        if not inside(P, q): continue
        k += 1; a = r.random() * 6.283; e = np.array([math.cos(a), r.normal(0, .25), math.sin(a)]); f = np.array([-math.sin(a), r.normal(.12, .25), math.cos(a)]); card(g, [q[0], y + h * r.random(), q[1]], e * s * (.8 + .5 * r.random()), f * s * (.8 + .5 * r.random()), 'herb', HB[kind])
def inside(P, q):
    x, z = q; c = False; j = len(P) - 1
    for i in range(len(P)):
        if (P[i][1] > z) != (P[j][1] > z) and x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]: c = not c
        j = i
    return c
def palm(g, r, x, z, h=4.6, thick=.36, n=62, L=3.1, y=0., old=None):
    """a date palm: a trunk in the stubs of its old fronds, a head of long arching fronds"""
    ys = np.linspace(0, 1, 7); rad = np.array([thick * 1.28, thick * 1.08, thick, thick * .98, thick, thick * 1.10, thick * 1.05]); t = np.linspace(0, 2 * math.pi, 15); P = np.array([[[x + rr * math.cos(a), y + h * q, z - rr * math.sin(a)] for a in t] for q, rr in zip(ys, rad)]); uv = np.array([[[1.6 * k / 14 * 1, h * q] for k in range(15)] for q in ys]); g.net(P, 'trunk', uv=uv, lm=0); top = np.array([x, y + h, z])
    for i in range(int(26 * h)): a = i * 2.39996; q = (i + .5) / (26 * h); rr = np.interp(q, ys, rad); o = np.array([math.cos(a), 0, -math.sin(a)]); s = np.array([-o[2], 0, o[0]]); c = np.array([x, y + h * q, z]) + o * rr * .96; e = .10; b = c + o * .085 + [0, .16, 0]; g.add([c - s * e, c + s * e, b + s * e * .55, b - s * e * .55, c + [0, .19, 0]], [unit(o - [0, .4, 0])] * 4 + [[0, 1, 0]], [[0, 0], [.2, 0], [.2, .2], [0, .2], [.1, .3]], [[0, 1, 2], [0, 2, 3], [3, 2, 4]] if np.cross(2 * s, b - c) @ o > 0 else [[1, 0, 2], [2, 0, 3], [2, 3, 4]], 'stub')
    for i in range(n):
        a = i * 2.39996 + r.normal(0, .08); f = i / n; e = math.radians(86 - 88 * f ** 1.15 + r.normal(0, 4)); o = np.array([math.cos(a), 0, -math.sin(a)]); q = np.array([-o[2], 0, o[0]]); K = L * (.84 + .24 * r.random()) * (.92 + .16 * min(1, f * 2)); s = np.linspace(0, 1, 9); dr = .16 + .46 * math.cos(e) + .10 * r.random(); X = math.cos(e) * K * s + .10 * K * s ** 2 * math.sin(e); Y = math.sin(e) * K * s - dr * K * s ** 2.4; C = top + o * (.10 + X[:, None]) + np.array([0, 1, 0]) * (Y[:, None] - .10 * f); W = .47 * np.sin(np.pi * np.clip(.04 + .93 * s, 0, 1)) ** .7 * np.where(s < .12, 0.0, 1.)
        T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.cross(q, T); up *= np.sign(up[:, 1:2] + 1e-6); g.tube(C[:4], [.050, .038, .026, .016], 'stalk', n=5, caps=False); k0 = 1
        for z_ in (-1, 1): A = C + q * z_ * W[:, None] + up * W[:, None] * .34; Z = np.array([C, A])[:, k0:] if z_ > 0 else np.array([A, C])[:, k0:]; vv = np.array([[[k, .5] for k in s], [[k, 1.] for k in s]]) if z_ > 0 else np.array([[[k, 0.] for k in s], [[k, .5] for k in s]]); g.net(Z, 'frond', uv=vv[:, k0:], lm=0)
    g.solid([x - thick, y, z - thick], [x + thick, y + 3, z + thick])
def vines(g, r, lo, hi, n, out=None, hang=.0):
    """grape leaves over a box of air (an arbour's top, a post's height): bigger outside, some young, some turning"""
    lo, hi = np.array(lo, float), np.array(hi, float); m = (lo + hi) / 2; h = np.maximum((hi - lo) / 2, .05)
    for i in range(n):
        p = lo + (hi - lo) * r.random(3); d = (p - m) / h; k = int(np.argmax(np.abs(d))); f = np.zeros(3); f[k] = np.sign(d[k]); f = unit(f + r.normal(0, .5, 3) + [0, .35, 0]); q = .100 + .070 * r.random(); a = unit(np.cross(f, [0, 1, 0]) + r.normal(0, .3, 3)); a = unit(a - (a @ f) * f); b = np.cross(f, a); b = b if b[1] < 0 else -b; u = GR[int(r.choice(4, p=[.34, .44, .16, .06]))]
        card(g, p, a * q, -b * q, 'grape', u, bend=.16)
