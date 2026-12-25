"""python3 trees.py : the streets' trees, fourteen kinds, two to four of each, as they stand in June → ../kit/trees.json, trees.bin (the shapes: trunk, limbs, boughs, twigs, sprays of leaves), trees.webp (each from the side, colour x light, cut out)
0 xà cừ 1 sấu 2 bàng 3 bằng lăng (purple in June) 4 phượng (red in June) 5 hoa sữa 6 sao đen 7 liễu 8 lộc vừng 9 cau vua 10 muồng, keo 11 đa, bồ đề 12 bàng lá nhỏ, newly planted 13 cọ
Grown, not heaped: a trunk parts into limbs, a limb into boughs, a bough into twigs, and a twig's end carries four or five sprays (leafsheet.py), each a strip of four faces that bends down. So the sky shows between the boughs
as it does over Vạn Bảo and Vạn Phúc, and one sees what the leaves hang on."""
import sys, os, json, math, gzip, struct, time, numpy as np, cv2; import mods; from mods import M, Kit; import plants; from plants import blob, cards; from kit import nrm; from view import Look; from glowpack import look, Place, lin; from PIL import Image; from scipy.spatial import cKDTree
OUT = '/home/claude/hn/kit/' if len(sys.argv) < 2 else '/tmp/trees_try/'; os.makedirs(OUT, exist_ok=True); TEX = '/home/claude/vb/make/tex'; SKY = np.ones((64, 128, 3), np.float32); SKY[32:] = .30; REF = .65; C = 384
_l = dict(map='trees_leaf', color='#ffffff', tile=[1, 1], clamp=True, rough=.62, two=True, alpha='cut')
M['leaf'] = dict(_l, thin=.35); M['bloom'] = dict(_l, thin=.45); M['frond'] = dict(_l, thin=.3)      # (bloom: flowers, pale in the picture, their colour laid over them; the page drops them out of season)
for _i in range(16): M[f'bark{_i}'] = dict(map=f'trees_bark_{_i}', color='#b0aca4', tile=[1.1, 1.1], rough=.95)      # (barks.py: a picture a kind, the sixteenth the stakes'; the colour: the grey of the street's dust and of standing in one's own shade)
def limb(k, P, r0, r1, bark, n=6, fine=True):
    """a bough through these points, thinner toward its end, its joints round"""
    P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(3, 2 * len(P) - 1) if fine else len(P); q = np.linspace(0, s[-1], m); c = np.stack([np.interp(q, s, P[:, a]) for a in range(3)], 1); c[1:-1] = (c[:-2] + 2 * c[1:-1] + c[2:]) / 4; r = np.linspace(r0, r1, m); d = nrm(np.gradient(c, axis=0)); u = nrm(np.cross(d, [.31, .17, .93])); w = np.cross(d, u); a = np.arange(n) / n * 2 * np.pi; pts, nn, uv, T = [], [], [], []
    for x in range(m):
        for y in range(n + 1): b = a[y % n] + x * .15; e = u[x] * np.cos(b) + w[x] * np.sin(b); pts.append(c[x] + e * r[x]); nn.append(e); uv.append((y / n * .8, q[x]))
    for x in range(m - 1):
        for y in range(n): z = x * (n + 1) + y; T += [[z, z + n + 1, z + 1], [z + 1, z + n + 1, z + n + 2]]
    pts, nn, T = np.array(pts), np.array(nn), np.array(T); g = np.cross(pts[T[:, 1]] - pts[T[:, 0]], pts[T[:, 2]] - pts[T[:, 0]]); T = T if (g * nn[T[:, 0]]).sum() > 0 else T[:, ::-1]; k.add(pts, nn, np.array(uv), T, bark)
def trunk(k, P, r, bark, g, n=10, lobes=.10, foot=1.7, end=.84):
    """one trunk in one piece from the ground to the fork: spread at its foot, and lobed there where its roots go down, thinner toward the fork"""
    P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = s[-1]; q = np.r_[-.08, .10, .32, .75, 1.35]; q = np.r_[q[q < L * .8], np.linspace(max(1.35, L * .4) if L * .8 > 1.35 else L * .9, L, max(2, int(L / 1.7) + 1))[1 if L * .8 > 1.35 else 0:]]; m = len(q); c = np.stack([np.interp(q, s, P[:, a]) for a in range(3)], 1); c[:, 1] = np.interp(q, np.r_[-1, s], np.r_[P[0, 1] - 1, P[:, 1]]); c[2:-1] = (c[1:-2] + 2 * c[2:-1] + c[3:]) / 4
    f = np.exp(-np.maximum(q, 0) / .34); R = r * (1 + (foot - 1) * f) * np.interp(q, [0, L], [1, end]); a = np.arange(n) / n * 2 * np.pi; ph = g.uniform(0, 6.28); lb = 1 + lobes * (f * 1.5 + .25)[:, None] * np.cos(a * (3 if n < 10 else 4) + ph)[None] + g.normal(0, .018, (m, n)); pts, nn, uv, T = [], [], [], []
    X = c[:, None, :] + (R[:, None] * lb)[..., None] * np.stack([np.cos(a), np.zeros(n), np.sin(a)], 1)[None]
    for x in range(m):
        for y in range(n + 1):
            i = y % n; du = X[x, (i + 1) % n] - X[x, i - 1]; dv = X[min(x + 1, m - 1), i] - X[max(x - 1, 0), i]; e = np.cross(dv, du); e = e / np.linalg.norm(e); o = X[x, i] - c[x]; e = e if e @ o > 0 else -e; pts.append(X[x, i]); nn.append(e); uv.append((y / n * max(1.1, round(2 * np.pi * r / 1.1) * 1.1), q[x]))
    for x in range(m - 1):
        for y in range(n): z = x * (n + 1) + y; T += [[z, z + n + 1, z + 1], [z + 1, z + n + 1, z + n + 2]]
    pts, nn, T = np.array(pts), np.array(nn), np.array(T); w = np.cross(pts[T[:, 1]] - pts[T[:, 0]], pts[T[:, 2]] - pts[T[:, 0]]); T = T if (w * nn[T[:, 0]]).sum() > 0 else T[:, ::-1]; k.add(pts, nn, np.array(uv), T, bark)
class Leaves:
    """sprays gathered up, then laid down in one lot: strips of two pieces, each from its twig outward and down"""
    CELL = dict(feather=(0, 4), pinnate=(1, 5), broad=(2, 2), whorl=(3, 3), bloom=(6,), strand=(6,))
    def __init__(s, g): s.g = g; s.P, s.N, s.U, s.K = {}, {}, {}, {}; s.ends = []
    def spray(s, p, d, L, kind, out, droop=.3, wide=1., mat='leaf', tone=None, face=None):
        """from p along d, L long; out: the way out of the crown there, which its light goes by"""
        g = s.g; d = nrm(np.asarray(d, float)); u = np.array([0, 1., 0]) if face is None else face; a = np.cross(d, u); a = nrm(a) if np.linalg.norm(a) > .05 else np.array([1., 0, 0]); roll = g.normal(0, .42); up = np.cross(a, d); a = a * math.cos(roll) + up * math.sin(roll); up = np.cross(a, d); W = L * wide * .5
        c = s.CELL[kind][g.integers(len(s.CELL[kind]))]; x0, w = (c % 4) * .25, .25; y0 = (c // 4) * .5
        if kind == 'bloom': w = .125
        if kind == 'strand': x0 += .125; w = .125
        e = .004; fl = g.random() < .5; P, N, U = [], [], []
        for t in (0., .52, 1.):
            q = p + d * L * t * (1 - .10 * droop * t) - np.array([0, droop * L * t * t, 0]); tan = nrm(d - np.array([0, 2 * droop * t, 0])); n = nrm(np.cross(a, tan)); n = n if n @ up > 0 else -n; n = nrm(n * .42 + out * .80)
            for f in (-1, 1): P.append(q + a * W * f * (1 if t < .9 else .96)); N.append(n); k = (f + 1) / 2; k = 1 - k if fl else k; U.append((x0 + e + k * (w - 2 * e), 1 - (y0 + e + (1 - t) * (.5 - 2 * e))))
        if tone is None: l = g.normal(1., .10); h = g.normal(0, .06); tone = np.array([l * (1 + .9 * max(h, 0)), l * (1 + .35 * h), l * (1 - .5 * h)]).clip(.6, 1.35)
        s.P.setdefault(mat, []).append(P); s.N.setdefault(mat, []).append(N); s.U.setdefault(mat, []).append(U); s.K.setdefault(mat, []).append(np.tile(tone, (6, 1)))
    def lay(s, k, tint):
        for m in s.P:
            n = len(s.P[m]); T = np.concatenate([[[6 * i + 2 * j, 6 * i + 2 * j + 1, 6 * i + 2 * j + 3], [6 * i + 2 * j, 6 * i + 2 * j + 3, 6 * i + 2 * j + 2]] for i in range(n) for j in range(2)]); k.add(np.concatenate(s.P[m]), np.concatenate(s.N[m]), np.concatenate(s.U[m]), T, m + (tint if m == 'leaf' else '')); k.K[-1] = np.clip(k.K[-1] * np.concatenate(s.K[m]), 0, 1.6)
def path(p, az, reach, y1, g, m=6, rise=1.8, wind=.07, turn=0.):
    """a limb's way: out as far as reach, up to y1, quickly at first, never straight"""
    t = np.linspace(0, 1, m + 1); a = az + turn * t + wind * 2.2 * np.sin(t * g.uniform(3, 5.5) + g.uniform(0, 6)) * (t > 0); rr = reach * np.diff(t ** .92); q = np.zeros((m + 1, 3)); q[1:, 0] = np.cumsum(np.cos(a[1:]) * rr); q[1:, 2] = np.cumsum(np.sin(a[1:]) * rr); q[:, 1] = (y1 - p[1]) * (1 - (1 - t) ** rise) + g.normal(0, reach * .018, m + 1) * (t > 0); return p + q
def along(Q, t): x = t * (len(Q) - 1); return np.array([np.interp(x, range(len(Q)), Q[:, i]) for i in range(3)])
def course(Q, t): i = min(len(Q) - 2, int(t * (len(Q) - 1))); d = Q[i + 1] - Q[i]; return math.atan2(d[2], d[0])
def grow(k, lv, g, Q, r0, bark, top, mid, o):
    """a limb along Q with its boughs, twigs and leaves. top(x, z): how high the crown's surface lies there; mid: the crown's middle"""
    L = float(np.linalg.norm(np.diff(Q, axis=0), axis=1).sum()); limb(k, Q, r0, max(.022, r0 * .22), bark, 6 if r0 > .07 else 5, r0 > .07); ends = []
    def twig(p, az, l, y1):
        q = path(p, az, l, y1, g, 2, 1.3, .1); limb(k, q, .020 if o['size'] < 1 else .026, .010, bark, 3, False); ends.append((q[-1], course(q, 1.), q))
    nb = o.get('boughs', 5); F = np.linspace(o.get('from', .28), .94, nb) + g.normal(0, .03, nb); sd = g.choice((-1, 1))
    for i, t in enumerate(F):
        p = along(Q, t); sd = -sd; az = course(Q, t) + sd * g.uniform(.55, 1.05); l = L * (.52 - .26 * t) * g.uniform(.78, 1.18); e = p + np.array([math.cos(az) * l, 0, math.sin(az) * l]); ye = p[1] + (top(e[0], e[2]) - p[1]) * g.uniform(*o.get('climb', (.55, .95))); B = path(p, az, l, ye, g, 3, 1.5, .10); rb = max(.022, r0 * (.46 - .22 * t)); limb(k, B, rb, .016, bark, 4, False); st = g.choice((-1, 1)); nt = o.get('twigs', 4)
        for j in range(nt):
            u = .34 + .66 * j / max(1, nt - 1); q = along(B, u); st = -st; a2 = course(B, u) + st * g.uniform(.45, 1.0) * (u < .97); lt = o['size'] * g.uniform(.35, .75) * (1.15 - .3 * u); y2 = q[1] + lt * g.uniform(*o.get('hang', (-.10, .55))); twig(q, a2, lt, min(y2, top(q[0], q[2]) + .4))
    for j in range(2): twig(along(Q, .97), course(Q, 1.) + g.uniform(-.9, .9), o['size'] * g.uniform(.4, .8), Q[-1][1] + g.uniform(-.1, .4))
    for p, az, q in ends:
        out = nrm((p - mid) * [1, 1.15, 1] + [0, .45, 0]); m = o.get('sprays', 4); a0 = g.uniform(-.25, .25)
        for j in range(m):
            f = (j - (m - 1) / 2) / max(1, m - 1) * 2; a = az + a0 + f * o.get('fan', 1.35) + g.normal(0, .15); el = g.uniform(*o.get('lift', (-.12, .42))) * (1 - .3 * abs(f)); lv.spray(p + np.array([0, .01 * j, 0]) - np.array([math.cos(az), 0, math.sin(az)]) * abs(f) * .12 * o['size'], (math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)), o['size'] * g.uniform(.78, 1.2), o['leaf'], out, g.uniform(*o.get('droop', (.12, .42))))
        if o.get('inner', .5) > g.random(): a = az + g.choice((-1, 1)) * g.uniform(1.0, 1.9); lv.spray(along(q, .4), (math.cos(a), .15, math.sin(a)), o['size'] * .8, o['leaf'], out, .3)
    lv.ends += [p for p, _, _ in ends]; return ends
def heads(lv, g, n, gap):
    """the twigs' ends one sees from above: each the highest within gap metres of itself"""
    E = np.array(lv.ends); o = np.argsort(-E[:, 1]); K = []
    for i in o:
        if all(np.hypot(*(E[i] - E[j])[[0, 2]]) > gap for j in K): K.append(i)
    K = [E[i] for i in K]; g.shuffle(K); return K[:n]
COUNT = {0: 3, 1: 3, 3: 3, 4: 4, 13: 3, 15: 3}                                                 # (how many of a kind, where it is more than two: the ones that stand in rows)
def make(kind, v):
    """→ (Kit, height it was drawn at)"""
    k = Kit(lm=0, seed=3, small=.1); g = np.random.default_rng(kind * 100 + v + 7); bk = f'bark{0 if kind == 15 else kind}'; lv = Leaves(g); tint = '#ffffff'
    def dome(H, y0, R, p=2., flat=1.): return lambda x, z: y0 + (H - y0) * max(0., 1 - (math.hypot(x, z) / (R * 1.12)) ** p * flat) ** .5
    def forked(H, fork, tr, n, R, o, lean=.3, rise=(1.7, 2.3), shape=(2., 1.), foot=1.7, bend=.12):
        """the trunk parts into n limbs at one height"""
        a = g.uniform(0, 6.28); w = np.array([math.cos(a), 0, math.sin(a)]) * lean * g.uniform(.5, 1.1); T = w + [0, fork, 0]; side = np.array([-w[2], 0, w[0]]) / (np.linalg.norm(w) + 1e-6); trunk(k, [(0, 0, 0), tuple(T * [.30, .36, .30] - side * bend * fork * .5), tuple(T * [.72, .72, .72] + side * bend * fork * .3), tuple(T)], tr, bk, g, 12 if tr > .3 else 10 if tr > .14 else 8, .12 if kind in (0, 11) else .06, foot)
        up = dome(H, fork + (H - fork) * .30, R, *shape); mid = T + [0, (H - fork) * .42, 0]; a0 = g.uniform(0, 6.28)
        for i in range(n):
            az = a0 + i / n * 2 * math.pi + g.normal(0, .20); rr = R * g.uniform(.70, .92); e = T + np.array([math.cos(az) * rr, 0, math.sin(az) * rr]); y1 = min(H - .2, up(e[0], e[2]) - (H - fork) * g.uniform(*o.get('under', (.02, .12)))); grow(k, lv, g, path(T - [0, tr * 1.1, 0], az, rr, y1, g, 7, g.uniform(*rise), .09), tr * g.uniform(.50, .62), bk, up, mid, o)
        if o.get('crest', 1): az = g.uniform(0, 6.28); grow(k, lv, g, path(T - [0, tr, 0], az, R * .30, H - (H - fork) * .14, g, 5, 1.2, .05), tr * .5, bk, up, mid, {**o, 'from': .40, 'climb': (.3, 1.)})
        return H
    def leader(H, fork, tr, n, R, o, prof, lean=.2, foot=1.6, up_=.35):
        """the trunk goes on through the crown, limbs leave it one after the other"""
        w = np.array([g.normal(0, lean), 0, g.normal(0, lean)]); T = w + [0, fork, 0]; trunk(k, [(0, 0, 0), tuple(T * .5 + [g.normal(0, .06), 0, g.normal(0, .06)]), tuple(T)], tr, bk, g, 11 if tr > .2 else 9, .08, foot, .86); E = w * 1.4 + [0, H * .93, 0]; Q = np.array([T - [0, .3, 0], T + (E - T) * .35 + [g.normal(0, .1), 0, g.normal(0, .1)], T + (E - T) * .7, E]); limb(k, Q, tr * .86, .04, bk, 8); a = g.uniform(0, 6.28); mid = T + [0, (H - fork) * .45, 0]; top_ = lambda x, z: H - (H - fork) * .5 * (math.hypot(x, z) / R) ** 1.6
        for i in range(n):
            u = (i + .4) / n; y = fork + (H * .95 - fork) * u ** .92; a += 2.4 + g.normal(0, .2); rr = R * prof(u) * g.uniform(.82, 1.08); p = along(Q, min(.98, .08 + .92 * u)); y1 = p[1] + rr * up_ * g.uniform(.6, 1.35); grow(k, lv, g, path(p, a, rr, y1, g, 4, 1.5, .09), max(.035, tr * .42 * (1 - .55 * u)), bk, lambda x, z, y1=y1: min(H, y1 + .55 + (H - fork) * .05), mid, o)
        return H
    def crooked(H, fork, tr, R, o, n=2, lean=.5, flat=.16):
        """as the flame trees of Vạn Bảo grow: a thin trunk that leans and bends, parting low into two or three limbs that go on in bends themselves and part again and again, till a flat thin roof of feathers lies on their ends"""
        a = g.uniform(0, 6.28); w = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-w[2], 0, w[0]]); T = w * lean * g.uniform(.7, 1.2) + [0, fork, 0]; trunk(k, [(0, 0, 0), tuple(T * [.10, .30, .10] + s * .055 * fork), tuple(T * [.55, .66, .55] - s * .065 * fork), tuple(T)], tr, bk, g, 10, .10, 1.7, .86); mid = np.array([T[0], H * .72, T[2]]); ends = []; b = g.uniform(0, 6.28)
        roof = lambda q: H * (1 - flat * min(1.3, (math.hypot(q[0], q[2]) / R)) ** 2.2) + g.normal(0, .14)
        def go(p, az, lv_, r0, low=0.):
            L = R * (.50, .36, .25)[lv_] * g.uniform(.80, 1.22); m = (6, 5, 4)[lv_]; t = np.linspace(0, 1, m + 1); out = p + np.array([math.cos(az), 0, math.sin(az)]) * L; far = math.hypot(out[0], out[2]); y1 = p[1] + max(.1 * L, (roof(out) - .35 - low - p[1]) * (.50, .60, .84)[lv_] * g.uniform(.82, 1.14)); ph = g.uniform(0, 6.28); am = (.13, .17, .15)[lv_] * L; sw = am * np.sin(t * g.uniform(4.6, 7.6) + ph) - am * math.sin(ph) * (1 - t) + g.normal(0, .045 * L, m + 1); q = np.zeros((m + 1, 3)); q[:, 0] = p[0] + (out[0] - p[0]) * t - math.sin(az) * sw * (t > 0); q[:, 2] = p[2] + (out[2] - p[2]) * t + math.cos(az) * sw * (t > 0); q[:, 1] = p[1] + (y1 - p[1]) * t ** (.70, .85, 1.)[lv_] + g.normal(0, .035 * L, m + 1) * (t > 0)
            limb(k, q, r0, r0 * .62 if lv_ < 2 else .020, bk, (7, 6, 5)[lv_], lv_ < 2); e = q[-1]; az2 = course(q, .9)
            if lv_ < 2:
                c = (3 if g.random() < .45 else 2) if lv_ == 0 else 2; f = np.linspace(-1, 1, c) * g.uniform(.42, .80)
                for x in f: go(e, az2 + x + g.normal(0, .12), lv_ + 1, r0 * (.66 if c == 2 else .58), low * .6)
                sd = g.choice((-1, 1))
                for u, z in ((.40, g.uniform(1.0, 2.8)), (.70, g.uniform(.2, 1.7))): sd = -sd; go(along(q, u), course(q, u) + sd * g.uniform(.7, 1.25), lv_ + 1, r0 * .46, low + z)
            else:
                st = g.choice((-1, 1))
                for u in (.22, .42, .60, .80, 1.):
                    st = -st; z = along(q, u); a2 = course(q, u) + (st * g.uniform(.55, 1.2) if u < 1 else g.normal(0, .3)); l = o['size'] * g.uniform(.55, 1.0); z2 = path(z, a2, l, min(roof(z) + .1, z[1] + l * g.uniform(-.12, .55)), g, 2, 1.3, .1); limb(k, z2, .016, .008, bk, 3, False); ends.append((z2[-1], course(z2, 1.), z2))
        for i in range(n): go(T - [0, tr * .8, 0], b + i / n * 6.283 + g.normal(0, .28), 0, tr * (.74 if n == 2 else .62))
        for p, az, q in ends:
            out = nrm((p - mid) * [1, 1.2, 1] + [0, .5, 0]); m = o.get('sprays', 4)
            if g.random() < o.get('bare', .10): continue
            for j in range(m): f = (j - (m - 1) / 2) / max(1, m - 1) * 2; a = az + f * 1.45 + g.normal(0, .18); el = g.uniform(-.10, .26); lv.spray(p - np.array([math.cos(az), 0, math.sin(az)]) * abs(f) * .10, (math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)), o['size'] * g.uniform(.74, 1.16), 'feather', out, g.uniform(.08, .32))
            if g.random() < .55: a = az + g.choice((-1, 1)) * g.uniform(1.0, 1.9); lv.spray(along(q, .3), (math.cos(a), .1, math.sin(a)), o['size'] * .8, 'feather', out, .25)
        lv.ends += [p for p, _, _ in ends]; return H
    F = lambda **q: dict(leaf='feather', size=1.15, boughs=5, twigs=4, sprays=4, lift=(-.05, .38), droop=(.10, .36)) | q
    if kind == 15: h = forked(19., 7. + .8 * v, .24, 4 + v % 2, 4.9, dict(leaf='pinnate', size=1.36, boughs=8, twigs=4, sprays=7, droop=(.15, .55), inner=1., climb=(.05, 1.), hang=(-.6, .5), under=(.04, .34), fan=1.7, **{'from': .22}), .8, (1.1, 1.45), (2.4, .92), 1.65, .06); tint = '#a9bb98'      # (a khaya that grew up in a row, four metres from the next: Kim Mã's lawn, 4/2017: a trunk of forty to seventy centimetres, bare for eight metres, a narrow crown)
    elif kind == 0: h = forked(18., 6.3 + .5 * v, .43, 5, 6.7, dict(leaf='pinnate', size=1.38, boughs=7, twigs=4, sprays=6, droop=(.15, .55), inner=1., climb=(.15, 1.), hang=(-.5, .55), under=(.04, .22), fan=1.7), .5, (1.35, 1.8), (2.2, .95), 1.9, .05); tint = '#a9bb98'
    elif kind == 1: h = leader(13., 3.4, .25, 22, 4.5, dict(leaf='pinnate', size=1.22, boughs=3, twigs=3, sprays=5, droop=(.12, .5), inner=1., climb=(.2, .9), hang=(-.45, .5), fan=1.6), lambda u: math.sin(math.pi * min(1, .22 + .80 * u)) ** .75, .25, 1.9, .42); tint = '#a6bd93'
    elif kind == 2:                                                                  # tiers of level boughs, stars of big leaves
        h = 9.; o = dict(leaf='whorl', size=1.05, boughs=4, twigs=3, sprays=4, lift=(.02, .55), droop=(.0, .2), climb=(.05, .6), hang=(-.2, .5), fan=1.6, inner=1.); T = np.array([g.normal(0, .15), h * .93, g.normal(0, .15)]); trunk(k, [(0, 0, 0), tuple(T * .5), tuple(T)], .17, bk, g, 10, .07, 1.6, .30); a = g.uniform(0, 6.28)
        for t, (y, r) in enumerate(((3.2, 3.3), (5.0, 3.0), (6.7, 2.3), (8.2, 1.4))):
            for i in range(5): az = a + t * .6 + i / 5 * 6.283 + g.uniform(-.2, .2); p = T * (y / h); p[1] = y; rr = r * g.uniform(.82, 1.05); y1 = y + rr * .10; grow(k, lv, g, path(p, az, rr, y1, g, 3, 1.4, .05), .048, bk, lambda x, z, y1=y1: y1 + .55, np.array([0, y - 1., 0]), o)
        tint = '#bccd9c'
    elif kind == 3:
        h = forked(6.6, 1.9, .085, 5, 2.15, dict(leaf='broad', size=.82, boughs=5, twigs=3, sprays=5, droop=(.05, .35), inner=1., climb=(.1, .9), hang=(-.45, .5), under=(.05, .35), fan=1.6, **{'from': .20}), .12, (1.0, 1.3), (2.2, .92), 1.4, .06); tint = '#b6c99e'
        for p in heads(lv, g, 26, .55): d = nrm(nrm(p - [0, 3., 0]) * [.6, 0, .6] + [0, 1., 0] + g.normal(0, .12, 3)); [lv.spray(p, d, g.uniform(.46, .66), 'bloom', d, .02, .50, 'bloom', np.array([.66, .30, .80]) * g.uniform(.80, 1.2), f_) for f_ in (np.array([1., 0, .1]), np.array([.1, 0, 1.]))]
    elif kind == 4:
        h = crooked((12., 12.6, 11.4, 12.2)[v], (2.9, 3.6, 2.4, 3.2)[v], (.175, .19, .165, .18)[v], (6.2, 6.8, 5.8, 6.4)[v], dict(size=1.12, sprays=4), (2, 2, 3, 2)[v], (.7, .5, .9, .6)[v]); tint = '#bccb95'
        for p in heads(lv, g, 90, .55):
            for q in range(2): a = g.uniform(0, 6.28); d = nrm(np.array([math.cos(a), g.uniform(.3, .9), math.sin(a)])); lv.spray(p + [0, .10, 0], d, g.uniform(.34, .54), 'bloom', np.array([0, 1., 0]), .1, .62, 'bloom', np.array([1.15, .17, .05]) * g.uniform(.80, 1.1))
    elif kind == 5: h = leader(12., 3.4, .18, 16, 3.0, dict(leaf='whorl', size=1.0, boughs=3, twigs=3, sprays=4, lift=(.0, .4), droop=(.05, .3), inner=.7), lambda u: (1 - .62 * u) * (.75 + .25 * math.sin(u * 19)), .15, 1.6, .22); tint = '#a8bb92'
    elif kind == 6: h = leader(19.5, 8.0, .29, 16, 3.4, dict(leaf='broad', size=1.15, boughs=3, twigs=3, sprays=4, droop=(.1, .45), inner=.7), lambda u: math.sin(math.pi * min(1, .25 + .76 * u)) ** .8, .15, 1.6, .55); tint = '#9fb48c'
    elif kind == 7:                                                                  # a willow: curtains
        h = 7.5; T = np.array([.3 + g.normal(0, .2), 3.4, .1 + g.normal(0, .2)]); trunk(k, [(0, 0, 0), tuple(T * [.4, .5, .4]), tuple(T)], .17, bk, g, 9, .10, 1.7); tint = '#c3d58e'
        for i in range(7):
            az = i * .8976 + g.uniform(-.2, .2); Q = path(T - [0, .2, 0], az, g.uniform(1.3, 2.4), g.uniform(6.2, 7.2), g, 5, 1.9, .08); limb(k, Q, .075, .02, bk, 5)
            for t in np.linspace(.35, 1., 13):
                p = along(Q, t)
                for f in range(2): a = az + g.uniform(-1.6, 1.6); L = g.uniform(1.5, min(3.4, p[1] - 1.5)); out = np.array([math.cos(a), .1, math.sin(a)]); lv.spray(p, np.array([math.cos(a) * .35, -.55, math.sin(a) * .35]), L, 'strand', out, .22, .30, face=out)
    elif kind == 8:
        o = dict(leaf='broad', size=.92, boughs=4, twigs=3, sprays=4, droop=(.1, .4), inner=.7); h = forked(7.2, 1.5, .16, 5, 2.9, o, .2, (1.1, 1.5), (2.2, .85), 1.7, .08); tint = '#b3c68f'
    elif kind == 9:                                                                  # the royal palms of Liễu Giai (his pictures of 8/2010): a stem like a pillar, thickest a man's height up, a green neck, fronds as long as two men that arch over and hang
        h = 8.9; e = np.array([.12 if v else -.08, 5.1, .06]); trunk(k, [(0, 0, 0), tuple(e * [.2, .34, .3]), tuple(e * [.6, .7, .6]), tuple(e)], .215, bk, g, 12, .0, 1.32, .72); n0 = len(k.T); limb(k, [e - [0, .12, 0], e + [.01, .5, 0], e + [.02, 1.12, .01]], .165, .085, 'leaf#a9cf86', 9); U = k.U[-1]; U[:] = [.944, .81]; top = e + [.02, 1.0, .01]
        for i in range(19):
            a = i * 2.4 + g.uniform(-.2, .2); f = i / 18; el = 1.36 - 1.10 * f ** .9 + g.normal(0, .05); d = np.array([math.cos(a), 0, math.sin(a)]); L = g.uniform(3.0, 3.6) * (.8 if f < .1 else 1); s = np.linspace(0, 1, 8); ang = el - (1.55 + .50 * f) * s ** 1.15; st = L / 7; q = np.zeros((8, 3)); q[0] = top + [0, .22 - .30 * f, 0]
            for m in range(1, 8): q[m] = q[m - 1] + (d * math.cos(ang[m]) + np.array([0, math.sin(ang[m]), 0])) * st
            side = np.cross(d, [0, 1., 0]); P, N, U_ = [], [], []
            for m in range(8): w = L * .20 * (.62 + .38 * math.sin(math.pi * min(1, s[m] * 1.1 + .1))); nn = nrm(np.cross(side, d * math.cos(ang[m]) + np.array([0, math.sin(ang[m]), 0]))); nn = nn if nn[1] > -.2 else -nn; dr = np.array([0, -.36 * w, 0]); P += [q[m] - side * w + dr, q[m], q[m] + side * w + dr]; N += [nrm(nn * .6 + [0, .5, 0] - side * .5), nrm(nn + [0, .4, 0]), nrm(nn * .6 + [0, .5, 0] + side * .5)]; U_ += [(.75 + .25 * s[m] * .996 + .001, .255), (.75 + .25 * s[m] * .996 + .001, .375), (.75 + .25 * s[m] * .996 + .001, .495)]
            k.add(np.array(P), np.array(N), np.array(U_), [z for m in range(7) for c in (0, 1) for o_ in [3 * m + c] for z in ((o_, o_ + 1, o_ + 4), (o_, o_ + 4, o_ + 3))], 'frond')
    elif kind == 12:                                                                 # a bàng of the small-leaved sort, a year or two in the ground: a thin stem, level tiers with much air between them, three stakes tied to it
        h = 7.6; T = np.array([g.normal(0, .10), h * .97, g.normal(0, .10)]); trunk(k, [(0, 0, 0), tuple(T * .5), tuple(T)], .062, bk, g, 8, .04, 1.3, .45); a = g.uniform(0, 6.28); o = dict(leaf='whorl', size=.38, boughs=2, twigs=2, sprays=2, lift=(.0, .35), droop=(-.05, .12), climb=(.05, .5), hang=(-.1, .25), fan=1.5, inner=.6)
        for t, (y, r) in enumerate(((3.3, 1.30), (4.4, 1.20), (5.4, 1.0), (6.3, .78), (7.1, .52))):
            for i in range(4): az = a + t * .8 + i / 4 * 6.283 + g.uniform(-.25, .25); p = T * (y / h); p[1] = y; rr = r * g.uniform(.72, 1.1); y1 = y + rr * .16; grow(k, lv, g, path(p, az, rr, y1, g, 3, 1.4, .05), .018, bk, lambda x, z, y1=y1: y1 + .20, np.array([0, y - .5, 0]), o)
        for i in range(3): az = a + i * 2.094; q = np.array([math.cos(az), 0, math.sin(az)]); limb(k, [q * .95, q * .52 + np.array([0, .95, 0]), q * .09 + np.array([0, 1.9, 0])], .030, .024, 'bark15', 5, False)
        for y in (.98, 1.86): q = [np.array([math.cos(a + i * 2.094), 0, math.sin(a + i * 2.094)]) * (.95 - .93 * y / 2.05) + [0, y, 0] for i in range(4)]; [limb(k, [q[i], (q[i] + q[i + 1]) / 2, q[i + 1]], .020, .018, 'bark15', 4, False) for i in range(3)]
        tint = '#b9cf90'
    elif kind == 13:                                                                 # the fan palms of Liễu Giai's middle (4/2017, and behind the rounds in his picture of 11/2013): two to four thin dark stems out of one foot, leaning apart, each its round head of fans, and young ones without a stem round their feet
        stems = (((5.7, .85), (4.7, .70), (3.6, 1.05)), ((5.1, .55), (4.0, .95)), ((6.1, .60), (5.3, 1.00), (4.4, .80), (3.2, 1.25)))[v]; a0 = g.uniform(0, 6.28); h = stems[0][0] + 1.0; S_ = []
        for i, (y, out) in enumerate(stems): a = a0 + i / len(stems) * 6.283 + g.uniform(-.35, .35); d = np.array([math.cos(a), 0, math.sin(a)]); b = d * g.uniform(.16, .30); T = b + d * out + [0, y, 0]; trunk(k, [tuple(b), tuple(b + d * out * .42 + [0, y * .33, 0]), tuple(b + d * out * .80 + [0, y * .70, 0]), tuple(T)], .088, bk, g, 8, .05, 1.35, .84); S_.append((T, 27, 1.))
        for i in range((2, 2, 3)[v]): a = a0 + 1.1 + i * 2.3; S_.append((np.array([math.cos(a) * .55, .42, math.sin(a) * .55]), 8, .72))
        for top, n, big in S_:
            if big == 1.: [limb(k, [top + [math.cos(i * 2.4) * .07, -.85 + i * .09, math.sin(i * 2.4) * .07], top + [math.cos(i * 2.4) * .17, -.62 + i * .09, math.sin(i * 2.4) * .17]], .030, .016, bk, 4, False) for i in range(9)]
            for i in range(n):
                f = i / (n - 1); a = i * 2.4 + g.normal(0, .14); el = 1.35 - 1.95 * f ** 1.05 + g.normal(0, .08) if big == 1. else 1.25 - .95 * f; d = np.array([math.cos(el) * math.cos(a), math.sin(el), math.cos(el) * math.sin(a)]); L = g.uniform(.62, .90) * big * (.8 if f < .12 else 1); p0 = top + [0, -.10 - .30 * f * big, 0]; p1 = p0 + d * L + [0, -.08 * math.cos(el) * L, 0]; k.tube([tuple(p0), tuple((p0 + p1) / 2 + np.array([0, .04, 0])), tuple(p1)], .011, 'leaf#8d9a58', n=3); k.U[-1][:] = [.944, .81]
                ax = nrm(d + np.array([0, -.42 * math.cos(el) - .10, 0])); sd = np.cross(ax, [0, 1., 0]); sd = nrm(sd) if np.linalg.norm(sd) > .1 else np.array([1., 0, 0]); up = nrm(np.cross(sd, ax)); R = g.uniform(.74, .94) * big * (.78 if f < .12 else 1); m = 13; span = 2.0 if f > .12 else 1.1; tone = g.uniform(.78, 1.10) * (1 if f < .8 else .90); old = f > .93 and g.random() < .4
                for s in range(m):
                    th = -span + 2 * span * (s + .5) / m; e = ax * math.cos(th) + sd * math.sin(th); w = math.tan(span / m) * 1.12; cr = np.cross(up, e); fold = up * (.10 if s % 2 else -.10); drop = np.array([0, -1., 0]) * R * (.30 + .24 * f) * (.75 + .25 * abs(math.sin(th))); P = []; U = []
                    for t_, wd in ((.0, .22), (.50, 1.), (1., .50)): c = p1 + e * R * t_ + drop * max(0., t_ - .42) ** 1.6 * 1.7 + fold * R * .10 * t_; hw = max(.010, R * .5 * w) * wd; P += [c - cr * hw, c + cr * hw]; U += [(.9366, .757 + .118 * t_), (.9520, .757 + .118 * t_)]
                    q0 = np.array(P); nn = nrm(up + .9 * e * (.15 + .3 * f) + fold * 4 * .5); k.add(q0, np.tile(nn, (6, 1)), np.array(U), np.array([[0, 1, 3], [0, 3, 2], [2, 3, 5], [2, 5, 4]]), 'leaf#%02x%02x%02x' % tuple(int(min(255, c * tone)) for c in ((190, 210, 146) if not old else (206, 186, 128))))
    elif kind == 14:                                                                 # the pine of tiers (bách tán) that stands in yards: a stem like a mast, five or six level boughs to a tier, each a flat feather that turns up at its end, shorter tier by tier; air between them
        h = (11.6, 9.2)[v]; T = np.array([g.normal(0, .10), h * .985, g.normal(0, .10)]); trunk(k, [(0, 0, 0), tuple(T * .5 + [g.normal(0, .05), 0, 0]), tuple(T)], (.120, .100)[v], bk, g, 9, .05, 1.4, .12); y = (1.9, 1.5)[v]; a = g.uniform(0, 6.28); n = 0
        while y < h * .965:
            u = y / h; R = (2.15, 1.75)[v] * (1 - u) ** .72 * (.80 + .20 * min(1, (u - .1) / .14)) + .12; m = 6 if u < .7 else 5; p = T * u; p[1] = y
            for i in range(m):
                az = a + n * .5 + i / m * 6.283 + g.normal(0, .07); L = R * g.uniform(.84, 1.08); d = np.array([math.cos(az), 0, math.sin(az)]); Q = [p, p + d * L * .55 + [0, -.05 * L, 0], p + d * L * .9 + [0, .02 * L, 0], p + d * L + [0, .14 * L, 0]]; limb(k, [np.array(q, float) for q in Q], .026 * (1.2 - u), .007, bk, 4, False)
                for t_ in np.arange(.16, 1.0, .16 if L > .8 else .27):
                    c = along(np.array(Q, float), t_); w = L * .50 * (1 - .50 * t_) + .16; sd = np.array([-d[2], 0, d[0]])
                    for s in (-1, 1): [lv.spray(c, nrm(d * .75 + s * sd * x + [0, z, 0]), w * g.uniform(.86, 1.14) * q, 'feather', nrm(np.array([-s * sd[0] * z, 1., -s * sd[2] * z])), .10, .74) for x, z, q in ((1., .12, 1.), (.55, .62, .84))]
                lv.spray(along(np.array(Q, float), .80), nrm(d + [0, .34, 0]), L * .34 + .14, 'feather', np.array([0, 1., 0]), .05, .7)
            y += (.80 - .34 * u) * g.uniform(.9, 1.1); n += 1
        tint = '#8ea387'
    elif kind == 10: h = crooked((10., 9.4)[v], (3.6, 3.1)[v], (.125, .115)[v], (4.2, 3.8)[v], dict(size=.98, sprays=5, bare=.05), 2, .4, .22); tint = '#c2d098'
    else:
        h = forked(15., 3.6, .60, 6, 7.4, dict(leaf='broad', size=1.45, boughs=6, twigs=4, sprays=5, droop=(.15, .5), inner=.8), .4, (1.4, 1.9), (2.4, .85), 1.8, .05); tint = '#a4b78b'
        for i in range(14): a = g.uniform(0, 6.283); q = g.uniform(.5, 2.6); k.tube([(np.cos(a) * q, 5.2 + g.uniform(0, 1.4), np.sin(a) * q), (np.cos(a) * q * 1.02, 2.5, np.sin(a) * q * 1.02), (np.cos(a) * q * .95, g.uniform(0, 2.2) * (i % 2), np.sin(a) * q * .95)], .03, bk, n=3)
    lv.lay(k, tint); return k, h
def pack(A, out):
    """the corners as few bytes as they need: places to 4 mm, ways and colours to one part in 32 and 64; column by column, each number as its step from the one before, low bytes and high bytes apart (things.js, unzip)"""
    A = dict(A); A['pos'] = np.round(A['pos'].reshape(-1, 3) / 4.).astype(np.int64) * 4; n = A['nor'].reshape(-1, 4).astype(np.int64).copy(); n[:, :3] = np.round(n[:, :3] / 4.) * 4; A['nor'] = n.clip(-127, 127); A['col'] = (np.round(A['col'].reshape(-1, 4) / 4.) * 4).clip(0, 255).astype(np.int64); A['uv'] = A['uv'].reshape(-1, 2); A['idx'] = A['idx'].reshape(-1, 3); b, at = bytearray(), {}
    for k, two in (('pos', 1), ('nor', 0), ('uv', 1), ('col', 0), ('idx', 1)):
        a = A[k].astype(np.int64); mod = 65536 if two else 256; d = np.diff(a, axis=0, prepend=np.zeros((1, a.shape[1]), np.int64)) % mod; d = np.where(d >= mod // 2, d - mod, d); z = ((d << 1) ^ (d >> 63)) % mod; at[k] = [len(b), *a.shape]; b.extend(b''.join((z[:, c] >> (8 * w) & 255).astype(np.uint8).tobytes() for c in range(a.shape[1]) for w in range(1 + two)))
    j = json.dumps(dict(v=2, at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open(out, 'wb').write(gzip.compress(b'HNK2' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); print(out, os.path.getsize(out) // 1000, 'kB')
def main():
    t0 = time.time(); PER = 6; n = sum(COUNT.get(q, 2) for q in range(16)); sheet = np.zeros((-(-n // PER) * C, PER * C, 4), np.float32); info = []; i = -1; A = dict(pos=[], nor=[], uv=[], col=[], own=[], idx=[]); vb = ib = 0
    only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(16)
    for kd in range(16):
        for v in range(COUNT.get(kd, 2)):
            i += 1
            if kd not in only or (len(sys.argv) > 2 and str(v) not in sys.argv[2]): continue
            k, h = make(kd, v); k.quad((-60, -60, -60), (-59, -60, -60), (-59, -59, -60), (-60, -59, -60), 'paint', lm=8); m = k.done(); pl = Place(m, M, TEX, 256, 64, .02, None); gr = Kit(lm=6); gr.quad((-60, 0, 60), (60, 0, 60), (60, 0, -60), (-60, 0, -60), 'pave#8a8a84', lm=6); pl.scene(None, SKY, [], (), 0, others=[gr.done()]); im, V = pl.light(16, 28, 4)
            nm = [str(x).split('#')[0] for x in m['mats']]; keep = np.array([nm[i] != 'paint' for i in m['M']]); T = m['T'][keep]; mt = m['M'][keep]; vs, inv = np.unique(T.ravel(), return_inverse=True); mv = np.zeros(len(m['P']), int); mv[T.ravel()] = np.repeat(mt, 3); mv = mv[vs]; P = m['P'][vs]; tile = np.array([M[str(x)].get('tile', (1, 1)) for x in m['mats']], float); alb = np.array([lin(M[str(x)].get('color', '#ffffff')) for x in m['mats']]); lay = np.array([dict(leaf=1, frond=1, bloom=3, bark15=-1).get(x, 0) for x in nm]); R = float(np.percentile(np.hypot(P[:, 0], P[:, 2]), 99)); top = float(P[:, 1].max())
            # (lay: 0 wood, 1 leaves, 3 flowers; -1 the stakes, for which the page has a picture of its own)
            o_ = np.clip(V[vs] @ [.3, .59, .11] / REF, 0, 1); wood = np.flatnonzero(lay[mv] <= 0)                                      # (the light on the wood evened out over a span: where a leader grows out of the trunk's end no ring shows)
            if len(wood): T_ = cKDTree(P[wood]); o_[wood] = [o_[wood[j]].mean() for j in T_.query_ball_point(P[wood], .42)]
            A['pos'].append(np.round(P * 1000).clip(-32767, 32767).astype(np.int16)); A['nor'].append(np.concatenate([np.round(m['N'][vs] * 127), lay[mv][:, None]], 1).astype(np.int8)); A['uv'].append(np.round(m['U'][vs] / tile[mv] * 4096).clip(-32768, 32767).astype(np.int16)); A['col'].append(np.concatenate([np.round(np.sqrt(np.clip(alb[mv] * m['K'][vs], 0, 1)) * 255), np.round(o_ ** .5 * 255)[:, None]], 1).astype(np.uint8)); A['idx'].append(inv.astype(np.uint16)); 
            # from the side, twice as fine, cut out
            S = C * 2; w = 2 * max(R * 1.04, top * .5); D = 400.; f = D * S / w; hh = w; eye = np.array([0, hh / 2 - .02 * hh, D]); pl.scene(None, SKY, [], (), 0); o, a, nn, z = pl.sc.image(eye, look(tuple(eye), (0, eye[1], 0)), f, S, S, None, 24, 3); z = np.asarray(z); hit = ((z > 0) & (z < D + 25)).astype(np.float32); from glowpack import denoise; o = np.clip(o / REF, 0, 1.2) * hit[..., None]; q = np.dstack([o, hit]); q = cv2.resize(q, (C, C), interpolation=cv2.INTER_AREA); r, c = divmod(i, PER); sheet[r * C:(r + 1) * C, c * C:(c + 1) * C] = q
            info.append(dict(k=kd, h=round(top, 2), r=round(R, 2), at=[vb, len(vs), ib, int(T.size)], w=round(w, 3), y0=round(-.02 * hh, 3))); vb += len(vs); ib += T.size; print(kd, v, len(T), 'triangles', len(vs), 'corners', round(time.time() - t0), 's', flush=True)
    al = sheet[..., 3:]; rgb = np.where(al > .02, sheet[..., :3] / np.maximum(al, .02), 0); m_ = (al[..., 0] > .02).astype(np.float32); bl = cv2.blur(rgb * m_[..., None], (25, 25)) / np.maximum(cv2.blur(m_, (25, 25)), 1e-3)[..., None]; rgb = np.where(m_[..., None] > 0, rgb, bl); enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055); Image.fromarray((np.dstack([enc(np.clip(rgb, 0, 1)), np.clip(al[..., 0] * 1.15, 0, 1)]) * 255 + .5).astype(np.uint8)).save(OUT + 'trees.webp', quality=80, method=6, exact=True)
    A.pop('own'); pack({k_: np.concatenate(v_) for k_, v_ in A.items()}, OUT + 'trees.bin')
    json.dump(dict(cell=C, per=PER, trees=info), open(OUT + 'trees.json', 'w'), separators=(',', ':'))
    q = (np.dstack([enc(np.clip(rgb, 0, 1)) * al + (1 - al) * np.array([.75, .85, .95])]) * 255).clip(0, 255).astype(np.uint8); Image.fromarray(q).save('/tmp/trees.jpg', quality=88); print({f: os.path.getsize(OUT + f) for f in ('trees.webp', 'trees.bin')}, round(time.time() - t0), 's')
if __name__ == '__main__': main()
