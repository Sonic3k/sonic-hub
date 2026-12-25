"""The parts a Vietnamese temple is put together from, laid down with kit.py. A building is drawn in its own axes: x to its right
(east), y up from the court, z towards whoever stands before it (south). ua, va: metres on the temple's own axes (local.py)."""
import numpy as np, math, sys
from contextlib import contextmanager
from kit import Kit, nrm, rot
OX, OZ, TURN, G = 2043.5, -202.1, 6.9, -13.4          # the great gate's middle in the region's metres, how far its axis is turned, the street's ground
G0 = .13                                             # the courts lie a kerb's height over the street
class TK(Kit):
    def __init__(g, lm=7, seed=5): super().__init__(lm=lm, small=.05, seed=seed); g.X = [rootm()]; g.step = 1.2; g.trees = []
    @contextmanager
    def uv(g, u, v, y=G0, ry=0):
        with g.at(u, y, -v, ry=ry): yield g
    # ── ground ──
    def flat(g, u0, v0, u1, v1, mat, y=G0, holes=(), lm=None, turn=0, step=None):
        g.panel((u0, y, -v0), (1, 0, 0), (0, 0, -1), u1 - u0, v1 - v0, mat, [(a - u0, b - v0, c - u0, d - v0) for a, b, c, d in holes], lm, turn=turn, step=step)
    def slab(g, u0, v0, u1, v1, mat, y, h=.1, side=None, lm=None, holes=()):
        """a raised floor: its top and the four small faces round it"""
        g.flat(u0, v0, u1, v1, mat, y, holes, lm); s = side or mat
        for a, b, c, d in ((u0, v0, u1, v0), (u1, v0, u1, v1), (u1, v1, u0, v1), (u0, v1, u0, v0)): L = math.hypot(c - a, d - b); g.panel((a, y - h, -b), ((c - a) / L, 0, -(d - b) / L), (0, 1, 0), L, h, s, lm=lm)
    def poly(g, pts, mat, y=G0, h=.03, side=None, lm=None):
        """an outline [(u, v), …] a little proud of the ground"""
        g.extrude([(p[0], -p[1]) for p in pts], y - h, y, mat, lm, side=side)
    def way(g, pts, w, mat, y=G0 + .03, h=.05, side=None, lm=None, closed=False, flat=False):
        """a path of one width along points (u, v)"""
        P = np.array(pts, float); n = len(P); t = np.zeros_like(P)
        for i in range(n): a = P[i - 1] if i or closed else P[i]; b = P[(i + 1) % n] if i < n - 1 or closed else P[i]; t[i] = b - a
        t /= np.linalg.norm(t, axis=1, keepdims=True); m = np.stack([-t[:, 1], t[:, 0]], 1); k = np.ones(n)
        for i in range(n):
            if 0 < i < n - 1 or closed: d = P[i] - P[i - 1]; d = d / np.linalg.norm(d); k[i] = 1 / max(.5, abs(np.array([-d[1], d[0]]) @ m[i]))
        A, B = P + m * w / 2 * k[:, None], P - m * w / 2 * k[:, None]; q = np.concatenate([A, A[:1]]) if closed else A; r = np.concatenate([B, B[:1]]) if closed else B
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff((q + r) / 2, axis=0), axis=1))]); N = len(q); V = np.concatenate([np.stack([r[:, 0], np.full(N, y), -r[:, 1]], 1), np.stack([q[:, 0], np.full(N, y), -q[:, 1]], 1)]); L = np.concatenate([np.stack([s, np.zeros(N)], 1), np.stack([s, np.full(N, w)], 1)]); T = []
        for i in range(N - 1): T += [[i, i + 1, N + i + 1], [i, N + i + 1, N + i]]
        g.add(V, np.tile([0, 1, 0], (2 * N, 1)), L[:, ::-1], T, mat, L, lm)
        if flat:                                                   # sharp corners: each length of its sides by itself
            for e, sg in ((r, 1), (q, -1)):
                for a, b in zip(e[:-1], e[1:]): l = np.linalg.norm(b - a); d = (b - a) / l; o = a if sg > 0 else b; g.panel((o[0], y - h, -o[1]), (sg * d[0], 0, -sg * d[1]), (0, 1, 0), l, h, side or mat, lm=lm)
            return
        for e, sg in ((r, 1), (q, -1)):
            E = np.concatenate([np.stack([e[:, 0], np.full(N, y - h), -e[:, 1]], 1), np.stack([e[:, 0], np.full(N, y), -e[:, 1]], 1)]); d = np.gradient(np.stack([e[:, 0], -e[:, 1]], 1), axis=0); no = nrm(np.stack([-d[:, 1], np.zeros(N), d[:, 0]], 1)) * sg; T = []
            for i in range(N - 1): T += [[i, i + 1, N + i + 1], [i, N + i + 1, N + i]]
            T = np.array(T); g.add(E, np.concatenate([no, no]), np.concatenate([np.stack([s, np.zeros(N)], 1), np.stack([s, np.full(N, h)], 1)]), T if sg > 0 else T[:, ::-1], side or mat, lm=0)
    def ribbon(g, pts, y0, y1, mat, closed=False, two=True, u0=0, lm=0, tilt=0, n=(0, 0, 0)):
        """an upright strip along points (u, v): grass edges, rails, fences; its picture runs along in metres"""
        P = np.array(pts, float); P = np.concatenate([P, P[:1]]) if closed else P; s = u0 + np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); N = len(P); Q = np.stack([P[:, 0], -P[:, 1]], 1); d = np.gradient(Q, axis=0); no = nrm(np.stack([-d[:, 1], np.zeros(N), d[:, 0]], 1))
        V = np.concatenate([np.stack([Q[:, 0], np.full(N, y0), Q[:, 1]], 1), np.stack([Q[:, 0], np.full(N, y1), Q[:, 1]], 1) + no * tilt]); U = np.concatenate([np.stack([s, np.zeros(N)], 1), np.stack([s, np.full(N, y1 - y0)], 1)]); T = []
        for i in range(N - 1): T += [[i, i + 1, N + i + 1], [i, N + i + 1, N + i]]
        g.add(V, np.concatenate([no, no]), U, T, mat, U, lm); return s[-1]
    def edge(g, pts, h=.24, mat='toc', closed=False, off=.10):
        """the thick dark grass that hems every path: two strips leaning apart"""
        P = np.array(pts, float); out = []
        for i in range(len(P) - (0 if closed else 1)): a, b = P[i], P[(i + 1) % len(P)]; L = np.linalg.norm(b - a); k = max(1, int(round(L / 3.))); out += [a + (b - a) * j / k for j in range(k)]
        if not closed: out.append(P[-1])
        g.ribbon(out, G0 - .02, G0 + h, mat, closed, tilt=off); g.ribbon(out[::-1], G0 - .02, G0 + h * .92, mat, closed, tilt=off, u0=.37)
    # ── walls ──
    def wall(g, pts, h, t=.4, mat='vo', cop='dacu', y=0, ch=.12, over=.07, lm=None, base=None, bh=.25, cap='flat'):
        """a wall along points (u, v) with a coping"""
        for (a, b) in zip(pts[:-1], pts[1:]):
            a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); ry = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            with g.at(a[0], y, -a[1], ry=ry):
                e = t / 2; g.box(-e * .98, 0, -e, L + e * .98, h, e, mat, skip='yY', lm=lm)
                if cap == 'flat': g.box(-e - over, h, -e - over, L + e + over, h + ch, e + over, cop, r=.015, lm=lm)
                else: g.gable(-e - over, L + e + over, e + over, h, ch * 2.2, cop, lm)
                if base: g.box(-e - .05, 0, -e - .06, L + e + .05, bh, e + .06, base, skip='y', lm=lm)
    def gable(g, x0, x1, e, y, h, mat, lm=None):
        """a small roof-shaped coping"""
        for s in (1, -1): d = np.array([0, h, -e * s]); l = np.linalg.norm(d); a = (x0, y, e) if s > 0 else (x1, y, -e); g.panel(a, (s, 0, 0), d / l, x1 - x0, l, mat, lm=lm)
        for x, s in ((x0, -1), (x1, 1)): g.add([[x, y, -e], [x, y, e], [x, y + h, 0]], [[s, 0, 0]] * 3, [[0, 0], [2 * e, 0], [e, h]], [[0, 1, 2]] if s < 0 else [[1, 0, 2]], mat)
        g.panel((x0, y, -e), (1, 0, 0), (0, 0, 1), x1 - x0, 2 * e, mat, lm=0)
    # ── roofs ──
    def roof(g, a, b, he, hr, r=None, tg=0., sag=.22, lift=.45, out=.18, mat='ngoi', under='rui', nu=28, nv=6, p=5., th=.13, lm=5, ulm=5, ridge='voi', rw=.26, rh=.34, sides=True, hip=True, tip=.5, ends=True, mep='mep', bow=0., barge=True):
        """a tiled roof over an eave of 2a by 2b at height he, its ridge at hr and 2r long. tg: how far down (0 … 1) the end slopes begin (the small gable
        over them); r = a: no end slopes at all. Its slopes hang a little (sag), its corners rise (lift) and reach out (out). bow: how far the ridge's own ends rise"""
        r = a if r is None else r; two = r >= a - 1e-6; H = hr - he
        f = lambda t: (1 + sag) * t - sag * t * t
        w = lambda t: np.where(t <= tg, r, r + (a - r) * (t - tg) / max(1e-6, 1 - tg)) if not two else np.full_like(t, r)
        def lay(k, t, side):                                       # k −1 … 1 along the slope, t 0 at the ridge … 1 at the eave → where, before it is turned
            e = np.abs(k) ** p * t ** 1.6; y = hr - H * f(t) + (0 if two and not lift else lift * e) + bow * np.abs(k) ** 4 * (1 - t); q = out * e * np.sign(k)
            return (np.stack([k * w(t) + q, y, b * t + np.abs(q)], -1) if not side else np.stack([k * b * t + q, y, w(t) + np.abs(q)], -1))
        def skin(side, sg, t0):
            n = nu if not side else max(8, int(nu * b / a)); k, t = np.meshgrid(np.sin(np.linspace(-1, 1, n + 1) * 1.25) / math.sin(1.25), np.linspace(1, t0, nv + 1)); P = lay(k, t, side)
            m = {(0, 1): 0, (0, -1): 180, (1, 1): 90, (1, -1): -90}[(int(side), sg)]
            with g.at(ry=m):
                d = np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1); v = np.concatenate([[0], np.cumsum(d)]); U = np.stack([P[..., 0], np.tile(v[:, None], (1, n + 1))], -1); g.net(P, mat, lm, uv=U); Q = P - [0, th, 0]; Q[0, :, 2] -= .02
                if under: i = np.unique(np.r_[0:n + 1:2, n]); j = np.unique(np.r_[0:nv + 1:2, nv]); g.net(Q[np.ix_(j, i)][:, ::-1], under, ulm, uv=U[np.ix_(j, i)][:, ::-1])
                g.net(np.stack([Q[0], P[0]]), mep, 0, uv=np.stack([np.stack([U[0, :, 0], np.zeros(n + 1)], -1), np.stack([U[0, :, 0], np.full(n + 1, th)], -1)]))
                if two and not side:                               # the slope's own ends
                    for c, s in ((0, -1), (-1, 1)): e = np.stack([Q[:, c], P[:, c]], 1); g.net(e[::-1] if s < 0 else e, ridge or mat, 0)
        skin(False, 1, 0); skin(False, -1, 0)
        if not two and sides: skin(True, 1, max(tg, 0)); skin(True, -1, max(tg, 0))
        if ridge:
            x = np.linspace(-r, r, 9); y = hr + bow * np.abs(x / r) ** 4; g.beam(np.stack([x, y - .05, np.zeros(9)], 1), rw, rh, ridge)
            if hip and not two:
                for sx in (1, -1):
                    for sz in (1, -1):
                        if tg > 0: t = np.linspace(.02, tg, 4); g.beam(np.stack([sx * np.full(4, r), hr - H * f(t) - .04, sz * b * t], 1), rw * .85, rh * .8, ridge)
                        t = np.linspace(max(tg, .03), 1, 8); P = lay(np.ones(8), t, False); q = np.stack([P[:, 0], P[:, 1] - .04, P[:, 2]], 1); e = nrm(np.array([q[-1][0] - q[-2][0], 0, q[-1][2] - q[-2][2]])); c = q[-1]
                        if tip: q = np.concatenate([q, [c + e * tip * .35 + [0, tip * .22, 0], c + e * tip * .55 + [0, tip * .62, 0], c + e * tip * .50 + [0, tip * 1.05, 0]]])
                        q = q * [sx, 1, sz]; m = len(q); g.beam(q, np.concatenate([np.full(8, rw * .8), np.linspace(rw * .7, .05, m - 8)]) if m > 8 else rw * .8, np.concatenate([np.full(8, rh * .75), np.linspace(rh * .6, .06, m - 8)]) if m > 8 else rh * .75, ridge)
            if two and barge:
                for sx in (1, -1):
                    for sz in (1, -1): t = np.linspace(.02, 1, 7); q = lay(np.full(7, sx * 1.), t, False); g.beam(np.stack([q[:, 0] - sx * .08, q[:, 1] - .03, q[:, 2] * sz], 1), rw * .8, rh * .7, ridge)
        if tg > 0 and not two and ends:                             # the little gables over the end slopes
            y1 = hr - H * f(tg)
            for s in (1, -1): x = s * (r - .10); z = b * tg; P = [[x, y1 - .05, -z], [x, y1 - .05, z], [x, hr - .05, 0]]; g.add(P if s < 0 else [P[1], P[0], P[2]], [[s, 0, 0]] * 3, [[0, 0], [2 * z, 0], [z, hr - y1]], [[0, 1, 2]], ridge or mat, [[0, 0], [2 * z, 0], [z, hr - y1]], lm); Q = [[q[0] - s * .14, q[1], q[2]] for q in (P[::-1] if s < 0 else [P[1], P[2], P[0]] if 0 else [P[0], P[1], P[2]])]; Q = Q if np.cross(np.subtract(Q[1], Q[0]), np.subtract(Q[2], Q[0]))[0] * s < 0 else Q[::-1]; g.add(Q, [[-s, 0, 0]] * 3, [[0, 0], [2 * z, 0], [z, hr - y1]], [[0, 1, 2]], 'gocu' if under else mat, lm=0)      # (and from within: boards)
        return f
    def beam(g, P, w, h, mat, lm=0, caps=True):
        """a ridge: a square bar lying along points, w wide and h high over them (one, or one a point)"""
        P = np.asarray(P, float); n = len(P); w = np.broadcast_to(np.asarray(w, float), (n,)); h = np.broadcast_to(np.asarray(h, float), (n,)); t = np.zeros_like(P); t[1:-1] = P[2:] - P[:-2]; t[0] = P[1] - P[0]; t[-1] = P[-1] - P[-2]; t = nrm(t); s = np.cross(t, [0, 1, 0]); bad = np.linalg.norm(s, axis=1) < .2
        if bad.any(): s[bad] = s[~bad][-1] if (~bad).any() else [1, 0, 0]
        s = nrm(s); up = nrm(np.cross(s, t)); A = P - s * w[:, None] / 2; B = P + s * w[:, None] / 2; C = B + up * h[:, None]; D = A + up * h[:, None]
        for q, r in ((B, C), (C, D), (D, A), (A, B)): g.net(np.stack([q, r], 0), mat, lm)
        if caps:
            for i, f in ((0, 1), (n - 1, 0)): q = [A[i], B[i], C[i], D[i]]; no = t[i] * (1 if i else -1); g.add(q, [no] * 4, [[0, 0], [w[i], 0], [w[i], h[i]], [0, h[i]]], [[0, 1, 2], [0, 2, 3]] if not f else [[0, 2, 1], [0, 3, 2]], mat)
    # ── wood ──
    def cot(g, x, z, y0, y1, r=.17, mat='son', base=.10, bw=None, n=10, foot='da', belly=.06, chan=0):
        """a post on its stone"""
        if base: b = bw or r * 1.75; g.box(x - b, y0, z - b, x + b, y0 + base * .55, z + b, foot, skip='y', lm=0); 
        with g.at(x, 0, z):
            if base: g.lathe([(r * 1.55, y0 + base * .55), (r * 1.2, y0 + base)], foot, n)
            y = y0 + base; h = y1 - y; w = lambda t: r * float(np.interp(t, (0, .36, 1), (.97, 1 + belly, .88)))
            if chan: g.lathe([(w(0), y), (w(chan / h), y + chan)], 'den', n)                                       # (its foot is black)
            g.lathe([(w(chan / h), y + chan), (r * (1 + belly), y + h * .36), (r * .88, y1)], mat, n)
    def xa(g, a, b, y, w=.14, h=.24, mat='son'):
        """a tie beam between two posts (x, z)"""
        a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d)
        with g.at(a[0], y, a[1], ry=-math.degrees(math.atan2(d[1], d[0]))): g.box(0, 0, -w / 2, L, h, w / 2, mat, lm=0)
    def steps(g, x0, x1, z, y, n=3, d=.34, mat='dabac', stringer=True, sw=.34):
        """n steps down from y towards +z, with a sloping kerb at either end"""
        h = (y - 0) / (n + 0)
        for k in range(n - 1): g.box(x0, 0, z + d * k, x1, y - h * (k + 1), z + d * (k + 1), mat, r=.012, skip='yz', lm=8)
        if stringer:
            for x in (x0 - sw, x1):
                D = d * (n - 1) + .25; P = [[x, y], [x + sw, y]]; prof = [(z, y + .10), (z + .22, y + .10), (z + D, .16), (z + D, 0), (z, 0)]
                for q, s in ((x, -1), (x + sw, 1)): p = np.array([[q, b, a] for a, b in prof]); g.add(p, [[s, 0, 0]] * 5, p[:, [2, 1]], [[0, 1, 2], [0, 2, 3], [0, 3, 4]] if s > 0 else [[0, 2, 1], [0, 3, 2], [0, 4, 3]], mat)
                for i in range(3): (a0, b0), (a1, b1) = prof[i], prof[i + 1]; g.quad((x, b1, a1), (x + sw, b1, a1), (x + sw, b0, a0), (x, b0, a0), mat, lm=0)
    # ── stucco beasts ──
    def cuon(g, p, d, s, mat='voi', turns=1.2, n=12, up=1, w=.16):
        """a curl of stucco with flames on its back (hinh.py: cuonvan): from p along d (x, z), s across"""
        import hinh; P, T, N = hinh.cuon1()['a']
        with g.at(*p, ry=math.degrees(math.atan2(-d[1], d[0])), s=s * .92): g.add(P, N, np.c_[P[:, 0], P[:, 1]] * s, T, mat, lm=0)
    def rong(g, x0, x1, y, z=0, h=.8, mat='voi', n=26, r=.10):
        """a dragon along a ridge, its head at x1, turned to the middle (hinh.py: rongnoc, carved)"""
        import hinh; L = abs(x1 - x0); k = min((1, 2, 3), key=lambda q: abs((1.95 + .86 * (q - 1)) * h / 1.12 - L)); P, T, N = hinh.thu(f'rong{k}')['a']; sx = L / (1.95 + .86 * (k - 1)); sy = h / 1.12; d = -1 if x1 > x0 else 1
        with g.at(x1, y - .03, z): Q = P * [sx * d, sy, sy * 1.25]; g.add(Q, N / [sx * d, sy, sy * 1.25], np.c_[Q[:, 0], Q[:, 1]], T if d > 0 else T[:, ::-1], mat, lm=0)
    def thu(g, kind, x, y, z, s=1., ry=0, mat='voi'):
        """a beast on a pillar"""
        import hinh; P, T, N = hinh.thu(kind)['a']
        with g.at(x, y, z, ry=ry, s=s): g.add(P, N, np.c_[P[:, 0] + P[:, 2], P[:, 1]], T, mat, lm=0)
    def rai(g, P, N, s, mat='lanho', seed=0, jit=.5, tint=None):
        """sprays of leaves at points P that face along N, each s across, turned about as it likes"""
        q = np.random.default_rng(seed); n = len(P); D = nrm(np.asarray(N, float) + q.normal(0, jit, (n, 3))); A = nrm(np.cross(D, q.normal(0, 1, (n, 3)))); B = np.cross(D, A); h = s * q.uniform(.75, 1.25, (n, 1)) / 2; P = np.asarray(P, float)
        V = np.stack([P - A * h - B * h, P + A * h - B * h, P + A * h + B * h, P - A * h + B * h], 1).reshape(-1, 3); K = np.arange(n)[:, None, None] * 4 + np.array([[0, 1, 2], [0, 2, 3]]); g.add(V, np.repeat(nrm(np.asarray(N, float)), 4, 0), np.tile([[0, 0], [1, 0], [1, 1], [0, 1]], (n, 1)), K.reshape(-1, 3), mat, lm=0)
    def tan(g, c, r, sy=.55, n=26, s=.17, seed=0, core='hangrao', mat='lanho', a=9, b=6):
        """a clipped cloud of leaves: a dark heart, sprays all over it"""
        c = np.array(c, float); g.ball(*c, r * .84, core, a, b, sy); q = np.random.default_rng(seed + int(abs(c).sum() * 97)); D = nrm(q.normal(0, 1, (n, 3)) + [0, .25, 0]); g.rai(c + D * [r * .92, r * sy * .95, r * .92], nrm(D / [1, sy, 1]), s, mat, seed + 1)
    def nguyet(g, x, y, z=0, s=.42, mat='voi'):
        """the moon with its flames in the middle of a ridge"""
        with g.at(x, y + s * .85, z, rx=90): g.lathe([(s * .55, -.07), (s * .60, 0), (s * .55, .07)], mat, 16); g.disc(s * .55, .07, mat, 16); g.disc(s * .55, -.07, mat, 16, up=False)
        g.box(x - s * .8, y, z - .12, x + s * .8, y + s * .28, z + .12, mat, r=.03, lm=0)
        for k in range(5): a = math.radians(30 + 30 * k); c = np.array([x + math.cos(a) * s * .55, y + s * .85 + math.sin(a) * s * .55, z]); e = np.array([math.cos(a), math.sin(a), 0]); g.tube([c, c + e * s * .3 + [.05, 0, 0], c + e * s * .62], [.05, .035, .006], mat, 5)
    def longdinh(g, x, z, y0, h=1.05, mat='da'):
        """a small stone lantern"""
        with g.at(x, y0, z, s=h): g.box(-.17, 0, -.17, .17, .10, .17, mat, r=.01, skip='y', lm=0); g.box(-.085, .10, -.085, .085, .46, .085, mat, r=.015, lm=0); g.box(-.17, .46, -.17, .17, .53, .17, mat, r=.012, lm=0); g.box(-.115, .53, -.115, .115, .74, .115, 'dakhuyet', lm=0, skip='yY'); g.lathe([(.27, .73), (.25, .77), (.11, .88), (.05, .90)], mat, 4, a0=45, a1=405); g.disc(.27, .73, mat, 4, up=False); g.lathe([(.05, .90), (.065, .94), (.04, .98), (.004, 1.02)], mat, 8)
    def ghe(g, x, z, y0, ry=0, w=1.45):
        """a stone bench"""
        with g.at(x, y0, z, ry=ry): g.box(-w / 2, .36, -.2, w / 2, .46, .2, 'da', r=.012); [g.box(s * w * .33 - .09, 0, -.15, s * w * .33 + .09, .36, .15, 'da', r=.01, skip='yY', lm=0) for s in (-1, 1)]
    def chau(g, x, z, y0, r=.42, h=.46, kind='chaucanh', mat='da'):
        """a pot, its mouth r wide"""
        with g.at(x, y0, z): g.lathe([(r * .55, 0), (r * .60, .05), (r * .50, .09), (r * .72, h * .38), (r * .98, h * .72), (r * 1.02, h * .88), (r * 1.10, h * .93), (r * 1.08, h), (r * .92, h), (r * .90, h * .90)], mat, 16); g.disc(r * .92, h * .90, 'datchau', 16)
def rootm(): m = np.eye(4); m[:3, 3] = OX, G, OZ; return m @ rot('y', TURN)
# ── faces with arches ──
def arch(w, h, x=0, y=0, n=12):
    """a round-headed opening w wide and h high, its foot in the middle at (x, y)"""
    r = w / 2; t = np.linspace(0, math.pi, n + 1); return [(x + r, y)] + [(x + r * math.cos(a), y + h - r + r * math.sin(a)) for a in t] + [(x - r, y)]
def rect(x0, y0, x1, y1): return [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]
def disk(x, y, r, n=20): return [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
def _face(g, outline, holes, mat, z=0, back=False, lm=None):
    """a flat face in the plane z, seen from +z (back: from −z): an outline [(x, y)] with openings"""
    import mapbox_earcut as E
    R = [np.array(outline, float)] + [np.array(h, float) for h in holes]; p = np.concatenate(R); T = E.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; T = T[:, ::-1] if back else T
    P = np.stack([p[:, 0], p[:, 1], np.full(len(p), float(z))], 1); L = p * ([-1, 1] if back else [1, 1]); g.add(P, np.tile([0, 0, -1. if back else 1.], (len(p), 1)), L + g.rng.random(2) * 2, T, mat, L, lm)
def _reveal(g, hole, z0, z1, mat, lm=None, foot=False):
    """the sides of an opening, from the plane z0 back to z1"""
    h = np.array(hole, float); h = h if not foot else np.concatenate([h, h[:1]]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]); n = len(h); d = np.gradient(h, axis=0); no = nrm(np.stack([-d[:, 1], d[:, 0], np.zeros(n)], 1))
    A = np.stack([h[:, 0], h[:, 1], np.full(n, float(z0))], 1); B = np.stack([h[:, 0], h[:, 1], np.full(n, float(z1))], 1); L = np.concatenate([np.stack([s, np.zeros(n)], 1), np.stack([s, np.full(n, abs(z1 - z0))], 1)]); T = []
    for i in range(n - 1): T += [[i, n + i + 1, i + 1], [i, n + i, n + i + 1]]
    T = np.array(T); g.add(np.concatenate([A, B]), np.concatenate([no, no]), L, T if z0 > z1 else T[:, ::-1], mat, L, lm)
def _thick(g, outline, holes, z0, z1, mat, inner=None, lm=None, rim=True):
    """a wall with openings, z0 its front, z1 its back"""
    _face(g, outline, holes, mat, z0, lm=lm); _face(g, outline, holes, inner or mat, z1, True, lm); [_reveal(g, h, z0, z1, inner or mat, lm=0) for h in holes]
    if rim: o = np.array(outline, float); _reveal(g, o[::-1], z0, z1, mat, lm=0, foot=True)
TK.face, TK.reveal, TK.thick = _face, _reveal, _thick
def _skirt(g, a0, b0, a1, b1, h0, h1, lift, mat, nu=22, out=.28, under='rui', rmat='voi', rw=.26, rh=.30, p=8, lm=5, sag=.16, nv=5):
    """a roof that runs round a room like a skirt: from a0 by b0 at height h0 down to an eave of a1 by b1 at h1"""
    f = lambda t: (1 + sag) * t - sag * t * t
    for ry, (p0, p1, q0, q1) in ((0, (a0, a1, b0, b1)), (180, (a0, a1, b0, b1)), (90, (b0, b1, a0, a1)), (-90, (b0, b1, a0, a1))):
        k, t = np.meshgrid(np.sin(np.linspace(-1, 1, nu + 1) * 1.25) / math.sin(1.25), np.linspace(1, 0, nv + 1)); e = np.abs(k) ** p * t ** 1.6; P = np.stack([k * (p0 + (p1 - p0) * t) + out * e * np.sign(k), h0 - (h0 - h1) * f(t) + lift * e, q0 + (q1 - q0) * t + out * e], -1)
        with g.at(ry=ry): d = np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1); v = np.concatenate([[0], np.cumsum(d)]); U = np.stack([P[..., 0], np.tile(v[:, None], (1, nu + 1))], -1); g.net(P, mat, lm, uv=U); Q = P - [0, .13, 0]; i = np.unique(np.r_[0:nu + 1:2, nu]); g.net(Q[::nv][:, i][:, ::-1] if nv < 3 else Q[np.unique(np.r_[0:nv + 1:2, nv])][:, i][:, ::-1], under, 4, uv=(U[np.unique(np.r_[0:nv + 1:2, nv])][:, i][:, ::-1])); g.net(np.stack([Q[0], P[0]]), 'mep', 0, uv=np.stack([np.stack([U[0, :, 0], np.zeros(nu + 1)], -1), np.stack([U[0, :, 0], np.full(nu + 1, .13)], -1)]))
    for sx in (-1, 1):
        for sz in (-1, 1): t = np.linspace(0, 1, 7); e = t ** 1.6; g.beam(np.stack([sx * (a0 + (a1 - a0) * t + out * e), h0 - (h0 - h1) * f(t) + lift * e - .04, sz * (b0 + (b1 - b0) * t + out * e)], 1), rw, rh, rmat)
TK.skirt = _skirt
def _gface(g, outline, holes, mat, y=G0, lm=None):
    """ground: an outline in metres (u, v) with openings"""
    import mapbox_earcut as E
    R = [np.array(outline, float)] + [np.array(h, float) for h in holes]; p = np.concatenate(R); T = E.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]
    g.add(np.stack([p[:, 0], np.full(len(p), y), -p[:, 1]], 1), np.tile([0, 1, 0], (len(p), 1)), p, T, mat, p, lm)
TK.gface = _gface
def quadr(u0, v0, u1, v1): return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
def _hedge(g, pts, w=.5, h=.34, mat='hangrao', closed=False):
    """a clipped hedge along points (u, v): a green block, small leaves all over it"""
    P = np.array(pts, float)
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])):
        d = b - a; n = np.linalg.norm(d); q = np.random.default_rng(int(abs(a[0] * 7 + a[1] * 13)) + i)
        with g.at(a[0], G0, -a[1], ry=math.degrees(math.atan2(d[1], d[0]))):
            g.box(0, 0, -w / 2 + .03, n, h - .03, w / 2 - .03, mat, r=.06, skip='y', lm=4); m = int(n * 24); t = q.uniform(0, n, m); k = q.random(m); top = k < .5; sd = np.where(k < .75, 1, -1); X = np.where(top[:, None], np.stack([t, np.full(m, h - .03), q.uniform(-w / 2, w / 2, m)], 1), np.stack([t, q.uniform(.06, h - .04, m), sd * (w / 2 - .02)], 1)); g.rai(X, np.where(top[:, None], [0, 1, 0], np.stack([0 * t, 0 * t + .3, sd], 1)), .20, 'lanho', int(q.integers(1e6)), .55)
TK.hedge = _hedge
