"""The studio's cloth as he left it, made by letting it fall and pushing it about (cloth.py, cloth.c):

    python3 scenes.py [pillows sheet heap curtains washing towel]     each scene's grids of points → build/<scene>.npz
    python3 pack.py                                             all of them → ../../world/cloth.bin (what linen.js reads)

What each is after, from his pictures (EVIDENCE.md): the pillows, the top sheet in a heap and the fitted sheet (which is not let fall: it is
drawn tight over the mattress) on the morning of 22/11/2020 (IMG_4537 to IMG_4539: where each lies was measured on them), the curtains drawn aside the same morning, the
washing on its hangers (IMG_5007, IMG_5050, IMG_5056). Metres, the room's own frame (../../plan.js)."""
import os, sys, time
import numpy as np
from cloth import Cloth, distances, look, smooth

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'build'); os.makedirs(OUT, exist_ok=True)
BED = dict(x0=0.13, x1=2.0, z0=0.46, z1=1.952, y0=0.288, y1=0.495)      # the mattress as it was first measured: the scenes were let fall on this one
NOW = dict(x0=0.19, x1=2.07, z0=0.705, z1=2.068, y0=0.318, y1=0.532)    # the mattress as it lies since the cameras were solved better (EVIDENCE.md; bed.js: MATTRESS)
NONE = ([], np.zeros((0, 3)), np.zeros((0, 3)))


def save(name, **q): np.savez_compressed(f'{OUT}/{name}.npz', **{k: np.asarray(v, np.float32) for k, v in q.items()})
def load(name): return dict(np.load(f'{OUT}/{name}.npz'))


def laid(p):
    """a place on the scenes' bed → the same place on the bed as it lies now (what lies on it goes along: a tenth narrower across it)"""
    p = np.array(p, float); q = p.copy(); X, Z = (0, 2) if p.shape[-1] == 3 else (0, 1)
    for k, a, b in ((X, 'x0', 'x1'), (Z, 'z0', 'z1')): q[..., k] = NOW[a] + (p[..., k] - BED[a]) * (NOW[b] - NOW[a]) / (BED[b] - BED[a])
    if p.shape[-1] == 3: q[..., 1] = p[..., 1] - BED['y1'] + NOW['y1']
    return q


def tris(q, flip=False):
    a, b, c, d = q[:-1, :-1], q[:-1, 1:], q[1:, 1:], q[1:, :-1]; t = np.concatenate([np.stack([a, b, c], 2).reshape(-1, 3, 3), np.stack([a, c, d], 2).reshape(-1, 3, 3)]); return t[:, ::-1] if flip else t


# ── the pillows: a pad inside, its case loose round it, the case's open end beyond ────────────────────────────────────────────
PILLOWS = [(.36, 1.10, 102, .165, (-.1, .1), .01, .54, .37, .55), (1.15, .775, 24, .158, (-.6, 0), 0, .56, .40, 0), (.495, .735, 180, .155, (0, 0), 0, .63, .38, 0)]
#          its middle x, z; which way its open end lies (degrees from +x towards +z); how thick; where a head has been; how far its other end lies up on the next one;
#          how long and wide what is in it; how much it thins out towards the open end
# the open ends of the first two, from corner to corner, as the pictures have them: the edge of the case, the seam its tucks start from (its corners, then how far its middle
# stands over them), the lower half's edge
HEMS = {0: (((.505, .511, 1.545), (.07, .511, 1.455), .006), ((.52, .52, 1.468), (.08, .555, 1.39), .024), .0065),                       # (IMG_4539: on the sheet; the seam higher the nearer the wall)
        1: (((1.566, .55, .704), (1.44, .525, 1.14), .042), ((1.482, .565, .66), (1.365, .54, 1.10), .105), .024)}               # (IMG_4537: held up by what is in it, its mouth open)
PH = 0.015


def pad(cx, cz, yaw, T, dent, up, L, W, thin, n=(44, 30)):
    u, v = np.meshgrid(np.linspace(-1, 1, n[0] + 1), np.linspace(-1, 1, n[1] + 1)); u, v = np.sin(u * np.pi / 2), np.sin(v * np.pi / 2)
    t = T * np.sqrt(np.clip(1 - np.abs(u) ** 2.8, 0, 1)) * np.sqrt(np.clip(1 - np.abs(v) ** 2.5, 0, 1)) * (1 - thin * np.clip((u - .2) / .8, 0, 1) ** 1.3); d = .034 * np.exp(-((u - dent[0]) ** 2 + (v - dent[1]) ** 2) / .12)
    a = np.radians(yaw); c, s = np.cos(a), np.sin(a); x, z = u * L / 2, v * W / 2; X, Z = cx + c * x - s * z, cz + s * x + c * z; y0 = BED['y1'] + .012 + .33 * T + up * np.clip(-u, 0, 1) ** 1.5
    return np.stack([X, y0 + .67 * t - d * (t / T), Z], -1), np.stack([X, y0 - .33 * t, Z], -1)


def pillows():
    pads = [pad(*q) for q in PILLOWS]; S = Cloth(thick=.0125, skin=.004, near=.034, mu=.55, sub=20, damp=2); h, L, Wd, hem = PH, .72, .48, .085; P, edge, at = [], [], []
    S.sdf = distances([np.concatenate([tris(a), tris(b, True)]) for a, b in pads], (-.05, .44, .3), (1.95, .8, 1.8), .008)
    for n, (cx, cz, yaw, T, _, up, PL, PW, thin) in enumerate(PILLOWS):
        nu, nv = int(round((L + hem) / h)), int(round(Wd / h)); hu = h * min(1, (PL + .08) / L); a = np.radians(yaw);          # (as long as what is in it needs, and a little over)
        c, s = np.cos(a), np.sin(a); ym = BED['y1'] + .012 + .33 * T

        def lay(top):
            def f(u, v):
                x = u * h / hu - L / 2; z = v - Wd / 2; p = np.clip(x / (L / 2), -1, 1); q = np.clip(z / (Wd / 2), -1, 1); t = (T + .03) * np.sqrt(np.clip(1 - np.abs(p) ** 4, 0, 1)) * np.sqrt(np.clip(1 - np.abs(q) ** 4, 0, 1)) * (1 - thin * np.clip((p - .2) / .8, 0, 1) ** 1.3); y = ym + up * np.clip(-p, 0, 1) ** 1.5 + (.67 * t + .004 if top else -.33 * t - .004)
                x, z = np.where((x > 0) & (n == 0), .92, PL * 1.54) * x, z * PW * 2.375; return np.stack([cx + c * x - s * z, np.maximum(y, BED['y1'] + .005), cz + s * x + c * z], -1)
            return f
        top = S.add(nu, nv, hu, h, lay(True), bend=45, press=5, kind=10 * (n + 1)); bot = S.add(nu, nv, hu, h, lay(False), bend=45, press=5, kind=10 * (n + 1) + .5)
        A, B = S.sheets[top]['ix'], S.sheets[bot]['ix']; k = int(round(L / h))
        S.sew(A[0, :], B[0, :]); S.sew(A[-1, :], B[-1, :]); S.sew(A[:, 0], B[:, 0])
        if n not in HEMS: S.sew(A[1:-1, k], B[1:-1, k], .012); S.sew(A[2:-2, k + 1:], B[2:-2, k + 1:], .007, 0)
        P.append((top, bot, np.concatenate([A[:, -1], B[:, -1]])))
        if n in HEMS:
            t = np.linspace(0, 1, nv + 1)[:, None]; line = lambda q, w: np.array(q[0]) * (1 - t) + np.array(q[1]) * t + np.array([0, 1, 0]) * (q[2] * np.sin(np.pi * t) + w * np.sin(t * 9.4) * np.sin(t * np.pi)); flat = lambda q, y: np.array([1, 0, 1]) * q + np.array([0, BED['y1'] + y, 0])
            e, m, low = HEMS[n]; edge.append(np.concatenate([A[:, -1], A[:, k], B[:, -1], B[:, k]])); at.append(np.concatenate([line(e, .004), line(m, .006), flat(line(e, 0), low), flat(line(m, 0), .0065)]))
    S.block((BED['x0'] - .1, .29, BED['z0'], BED['x1'], BED['y1'], BED['z1']), .05); S.ready()       # (the stiff end of a case does not hang down where it looks over the mattress's edge)
    ends = np.concatenate([q[2] for q in P]); edge, at = np.concatenate(edge), np.concatenate(at); free = np.arange(len(ends)) >= 4 * (nv + 1); home = S.x[ends].copy(); was = S.x[edge].copy(); R = np.random.default_rng(3)
    kicks = [(R.uniform(.3, 1.7), P[k % 3][0], R.integers(4, 28), R.integers(4, 46), R.uniform(-1, 1, 3)) for k in range(36)]        # a hand that pinches the case here and there

    def each(t):
        T = home.copy(); T[:, 1] = home[:, 1] - (home[:, 1] - BED['y1'] - .022) * min(1, t / .8); K = np.zeros_like(T); K[:] = .02 if t < 1.3 else 0; I = ends; I = np.concatenate([I[free], edge]); T = np.concatenate([T[free], was + (at - was) * min(1, t / .9)]); K = np.concatenate([K[free], np.full((len(edge), 3), .05)])
        for tk, sh, j, i, d in kicks:
            if tk <= t < tk + .2: q = S.sheets[sh]['ix'][j - 2:j + 3, i - 2:i + 3].ravel(); I = np.concatenate([I, q]); T = np.concatenate([T, S.x[q] + np.array([d[0] * .05, .012, d[2] * .05])]); K = np.concatenate([K, np.full((len(q), 3), .02)])
        S.setHolds(I, T, K)
    still = lambda t: S.setHolds(edge, at, np.full((len(edge), 3), .05)); S.run(1.9, each); S.run(.4, still); S.S.damp = 10; S.run(.6, still)
    save('pillows', **{f'{w}{n}': smooth(S.at(q[k]), 1) for n, q in enumerate(P) for k, w in ((0, 'top'), (1, 'bot'))})


# ── the top sheet: thrown back towards the window (IMG_4537, IMG_4539). By the pillows it stands up in a billow, drawn tight from a gathering at
#    its left; from there to the bed's foot it is gathered like a curtain into a tail of long folds lying beside each other ─────────────────
def under(c, r, g, A=.018, k=11, n=(96, 40)):
    """the sheet's own cloth, crumpled up under the billow: a lump that is not seen, with ridges running out from the gathering g"""
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, n[0] + 1), np.linspace(-np.pi / 2, np.pi / 2, n[1] + 1)); p = lambda q: np.sign(q) * np.abs(q) ** .8; x, y, z = c[0] + r[0] * p(np.cos(b)) * p(np.cos(a)), r[1] * p(np.sin(b)), c[2] + r[2] * p(np.cos(b)) * p(np.sin(a))
    t, far = np.arctan2(z - g[1], x - g[0]), np.hypot(x - g[0], z - g[1]); y = y + A * np.clip((far - .04) / .12, 0, 1) * np.sin(k * t + 1.6 * np.sin(2.3 * t + .7)) * np.clip(y / r[1], 0, 1); y[:, -1] = y[:, 0]; return np.stack([x, c[1] + y, z], -1)


def heap(h=float(os.environ.get('H', .0066)), seed=9, n=17):
    PL = load('pillows'); k = int(round(.72 / PH)); BY = BED['y1']; LU, LV = 1.87, 1.60; nu, nv = int(round(LU / h)), int(round(LV / h)); l = LV / (2 * n)
    S = Cloth(thick=.84 * h, skin=.0035, near=2.3 * h, mu=.55, muS=.35, sub=26, damp=1.1)
    S.sdf = distances([np.concatenate([tris(PL[f'top{q}'][:, :k + 1]), tris(PL[f'bot{q}'][:, :k + 1], True)]) for q in range(3)] + [tris(under((.865, BY - .012, 1.165), (.31, .19, .185), (.74, 1.18)), True)], (0, .5, .3), (1.95, .85, 2.05), .01)
    S.block((BED['x0'], .2, BED['z0'], BED['x1'], BY, BED['z1']), .05); sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); ZC = lambda x: np.interp(x, [.4, .95, 1.25, 1.5, 1.75, 1.95, 2.05], [1.16, 1.16, 1.12, 1.03, 1.05, .97, .96])
    S.block((1.27, BY - .02, 1.13, 2.4, 1.2, 2.4), .02); S.block((1.27, BY - .02, .2, 2.4, 1.2, .86), .02); S.block((2.05, 0, .2, 2.6, 1.2, 2.4), .02); S.block((1.12, BY - .02, .2, 1.58, 1.2, .97), .02)      # (four boards that keep the tail together while it falls; then they are taken away)

    def lay(u, v):                       # a curtain lying down: its folds stand close beside each other at the foot, open towards the pillows
        x = .50 + u * .80; t = sm((x - 1.0) / .27); W = 1.04 * (1 - t) + .25 * t + .02 * np.sin(u * 7); q = v / l; z = np.minimum(W / (2 * n), l * .985); A = np.sqrt(l * l - z * z); tri = np.abs(((q + 1) % 2) - 1); y = np.sin((tri - .5) * np.pi) * .5 + .5
        up = .02 + .31 * np.exp(-((x - .86) / .34) ** 2) * np.exp(-(((v / LV) - .5) / .36) ** 2) + .05 * (1 - t); return np.stack([x + .012 * np.sin(v * 9), BY + .03 + up + A * y * .92, ZC(x) + (v / LV - .5) * W], -1)
    S.add(nu, nv, h, h, lay, bend=60, press=2.2, shear=2.2, bend4=320); S.ready(); ix = S.sheets[0]['ix']; R = np.random.default_rng(seed); U, V = np.mgrid[0:nv + 1, 0:nu + 1][::-1]; U, V = U * h, V * h
    # drawn together: its two edges by the billow in under it, a handful at the left gathered to a knot, the folds of the tail pushed over
    X0 = S.x.copy(); front = ix[-1, ::3][(U[-1, ::3] < .72)]; back = ix[0, ::3][(U[0, ::3] < .95)]; left = ix[4::7, 2].ravel(); knot = ix[(np.hypot(U - .24, V - .82) < .24)][::4]; hem = ix[::6, -1].ravel(); tail = ix[::4, ::5][(U[::4, ::5] > 1.0)]; loop = ix[-3, ::3][(np.abs(X0[ix[-3, ::3], 0] - 1.75) < .1)]

    def tie(pull, a): c = np.array([.78, BY + .172, 1.18]); p = X0[knot]; pull(knot, S.x[knot] + (c + (p - p.mean(0)) * np.array([.18, .1, .15]) - S.x[knot]) * .10 * a, .06)

    def each(t):
        I, T, K = [], [], []

        def pull(q, to, k): I.append(q); T.append(np.broadcast_to(to, (len(q), 3))); K.append(np.full((len(q), 3), k))
        x = S.x
        if .15 < t < 1.7:
            a = min(1, (t - .15) / 1.1); p = x[front]; to = p.copy(); to[:, 2] = X0[front][:, 2] + (1.20 + .035 * np.sin(X0[front][:, 0] * 17) - X0[front][:, 2]) * a; to[:, 1] = np.maximum(p[:, 1], BY + .02); pull(front, to, .02)
            p = x[back]; to = p.copy(); to[:, 2] = X0[back][:, 2] + (np.interp(X0[back][:, 0], [1.1, 1.3], [1.04, 1.0]) + .02 * np.sin(X0[back][:, 0] * 14) - X0[back][:, 2]) * a; pull(back, to, .015)
            p = x[left]; to = p.copy(); q = (X0[left][:, 2] - 1.17) / .5; to[:, 0] = X0[left][:, 0] + (.05 + .20 * q * q) * a; to[:, 2] = X0[left][:, 2] + (1.17 + .16 * q - X0[left][:, 2]) * a; pull(left, to, .02)
        if t > .5: tie(pull, min(1, (t - .5) / 1.2))
        if .35 < t < 1.3: p = x[tail]; w = np.clip((p[:, 1] - BY - .02) / .05, 0, 1); pull(tail, p + np.stack([0 * w, -.004 * w, .012 * w * np.sign(np.sin(U.ravel()[tail - ix[0, 0]] * 2.4 + .8))], 1), .02)
        if 1.2 < t < 2.0: p = x[hem]; pull(hem, p + np.stack([np.full(len(p), .002), np.zeros(len(p)), (.97 - p[:, 2]) * .05], 1), .02)
        if t > 8: p = x[loop]; to = p.copy(); to[:, 2] = 1.275; to[:, 1] = BY + .012; pull(loop, to, .04)                      # (a loop of its edge that hangs out of the tail)
        S.setHolds(np.concatenate(I), np.concatenate(T), np.concatenate(K)) if I else S.setHolds(*NONE)
    S.run(2.3, each); late = lambda t: each(9); S.run(.3, late); S.S.nbox -= 4; S.run(.8, late); S.setHolds(*NONE); S.run(.3); S.S.damp = 8; S.run(.6); save('heap', heap=smooth(S.at(0), 1))


# ── the fitted sheet: one piece from under the mattress over it to under the other side, its corners cut out and sewn, a little too
#    big for it, so that it sags in folds down the sides (the creases on its top are his own: wrinkle.py) ────────────────────────
def ticks(L, D, r, step=.0155):
    """along one way over the mattress: how far from its middle each row of points lies on the cloth, and the way it goes over the edge — flat, round it (r), down
    its side (D), a little way in under it → the place across, the height under the top"""
    f = L / 2 - r; flat = np.linspace(-f, f, int(round(2 * f / step)) + 1); arc = np.linspace(0, np.pi / 2, 5)[1:]; down = np.linspace(0, D - r, int(round((D - r) / step)) + 1)[1:]; turn = np.linspace(0, 1, 4)[1:]
    x = np.concatenate([f + r * np.sin(arc), np.full(len(down), L / 2), L / 2 - .026 * turn]); y = np.concatenate([-r + r * np.cos(arc), -r - down, -D - .006 * np.sin(turn * np.pi / 2)]); return np.concatenate([-x[::-1], flat, x]), np.concatenate([y[::-1], 0 * flat, y]), len(x)


def sheet(r=.017, rc=.036):
    """the fitted sheet, drawn tight: the mattress's own edges show through it, all but sharp (IMG_4537), its corners round as a fist, each gathered a little towards its foot by the elastic"""
    X0, X1, Z0, Z1, Y0, Y1 = [NOW[k] for k in ('x0', 'x1', 'z0', 'z1', 'y0', 'y1')]; Lx, Lz, D = X1 - X0 + .012, Z1 - Z0 + .012, Y1 - Y0 + .004
    a, ya, cu = ticks(Lx, D, r); b, yb, cv = ticks(Lz, D, r); x, z = np.meshgrid(a, b); y = np.minimum(*np.meshgrid(ya, yb)); nu, nv = len(a) - 1, len(b) - 1; ii, jj = np.meshgrid(np.arange(nu + 1), np.arange(nv + 1))
    ok = ~(((ii < cu) | (ii > nu - cu)) & ((jj < cv) | (jj > nv - cv)))
    # the strips over two edges that meet are cut on the slant: each row reaches as far along as it lies out
    sx, sz = (ii < cu) | (ii > nu - cu), (jj < cv) | (jj > nv - cv); end = lambda t, L: np.sign(t) * np.clip((np.abs(t) - (L / 2 - .13)) / (.13 - r), 0, 1) ** 2; x, z = x + np.where(sz & ~sx, (np.abs(z) - Lz / 2 + r) * end(x, Lx), 0), z + np.where(sx & ~sz, (np.abs(x) - Lx / 2 + r) * end(z, Lz), 0)
    # seen from above the corners are quarter rounds: the square at each is drawn in to one, its diagonal the seam
    dx, dz = np.abs(x) - (Lx / 2 - rc), np.abs(z) - (Lz / 2 - rc); k = (dx > 0) & (dz > 0); m, n = np.maximum(dx, dz), np.minimum(dx, dz); t = np.pi / 4 * n / np.maximum(m, 1e-9); p, q = m * np.cos(t), m * np.sin(t); wide = dx >= dz
    x = np.where(k, np.sign(x) * (Lx / 2 - rc + np.where(wide, p, q)), x); z = np.where(k, np.sign(z) * (Lz / 2 - rc + np.where(wide, q, p)), z)
    # the sides: out a finger's breadth at half their height, the gathers by the corners, a few soft folds slanting down (GUESSED but for the long side by the table: IMG_4537)
    side = np.clip((-y - r) / (D - r), 0, 1); along = np.where(sx, z, x); far = np.where(sx, Lz / 2 - np.abs(z), Lx / 2 - np.abs(x)); R = np.random.default_rng(4); w = np.zeros_like(x)
    for _ in range(16): c, l, sl, h_ = R.uniform(-1, 1), R.uniform(.05, .13), R.uniform(-.9, .9), R.uniform(-.0022, .0026); w += h_ * np.exp(-((along - c - sl * y * R.choice([-1, 1]) * .8) / l) ** 2)
    w = w * np.sin(np.pi * np.clip(side, 0, 1)) ** .7 + .0045 * np.sin(np.pi * side) + .0028 * np.sin(far * 170) * np.exp(-far / .07) * side ** 1.5 * (far > .012)
    x, z = x + np.where(sx, np.sign(x) * w, 0), z + np.where(sz & ~sx, np.sign(z) * w, 0)
    # at the foot it is loose: its hem comes down over the base by the corner that stands in the room, and hangs clear of it, a finger or two out, in ragged folds, along the rest (IMG_4538 and
    # IMG_4539, which see it from two sides: the hem's height and how far it stands out come out of the two together)
    zz = (Z0 + Z1) / 2 + z; ft = (ii > nu - cu) & ok; near = lambda d: np.clip(far / d, 0, 1) ** 2 * (3 - 2 * np.clip(far / d, 0, 1))
    hem = np.interp(zz, [.7, .85, 1.0, 1.15, 1.3, 1.6, 1.75, 1.9, 2.0, 2.07], [.335, .342, .345, .343, .338, .336, .322, .303, .3, .305]); wide = np.interp(zz, [.7, .9, 1.1, 1.25, 1.45, 1.65, 1.8, 1.95, 2.07], [.002, .006, .012, .024, .028, .022, .012, .008, .006])
    frill = np.sin(zz * 41 + 1.7 * np.sin(zz * 13)) * .6 + np.sin(zz * 73 + 2.3 * np.sin(zz * 17 + 1)) * .4; hem = hem + (.0045 * frill + .002 * np.sin(zz * 131)) * near(.08); D1 = D + (Y1 + .002 - hem - D) * near(.05)
    y = np.where(ft, np.where(-y > r, -(r + side * (D1 - r)), y), y); x = x + np.where(ft, (wide * side ** 1.7 + .0062 * frill * side ** 2.2) * near(.07), 0)
    q = np.stack([(X0 + X1) / 2 + x, Y1 + .002 + y, (Z0 + Z1) / 2 + z], -1); q[~ok] = np.nan; save('sheet', sheet=q, corner=[cu, cv])


# ── the curtains on their rod: eight eyelets each, the cloth going through them to and fro; the foot drawn aside and let lie ───
def curtains():
    """each on its six rings, pushed together beside the window: three folds stand out into the room; from the rings down they open, as far as his pictures have
    them (`out`: how high, from where to where its two edges are there, on IMG_4537 and IMG_4538 at once; `drag`: how far, low down, all but its window edge is pulled out into the room:
    the right one's hem lies slantwise on the floor, its far end by the backpack)"""
    from scipy.optimize import brentq
    RY, RZ, W, Hc, E, m = 2.0, .07, 1.0, 2.018, 6, .05; gap = (W - 2 * m) / (E - 1); t = np.linspace(0, np.pi, 60)
    CU = [dict(rings=np.array([1.411, 1.442, 1.502, 1.527, 1.538, 1.557]), low=[.05, .32, .355, .63, .645, .95], drag=[(0, 0), (2, 0)], out=[(1.95, 1.4, 1.567), (1.75, 1.385, 1.589), (1.51, 1.36, 1.626), (1.265, 1.34, 1.645), (1.02, 1.318, 1.661), (.78, 1.295, 1.668), (.535, 1.268, 1.671), (.02, 1.252, 1.675)]),
          dict(rings=np.array([2.821, 2.853, 2.875, 2.892, 2.902, 2.917]), low=[.08, .47, .5, .74, .76, .96], drag=[(0, .27), (.1, .21), (.3, .115), (.6, .045), (.9, 0), (2, 0)], out=[(1.95, 2.785, 2.925), (1.75, 2.776, 2.927), (1.51, 2.768, 2.928), (1.265, 2.755, 2.93), (1.02, 2.738, 2.935), (.78, 2.726, 2.938), (.535, 2.716, 2.938), (.29, 2.699, 2.938), (.1, 2.655, 2.938), (.02, 2.625, 2.938)])]
    S = Cloth(thick=.009, skin=.004, near=.05, mu=.6, muS=.25, sub=24, damp=1.2); C = []
    for c in CU:
        nu, nv = 80, 112; hu, hv = W / nu, Hc / nv; X, out = c['rings'], np.array(c['out'])[::-1]; shape = []      # the way from ring to ring: out into the room, back to the wall
        for e in range(E - 1):
            dx = X[e + 1] - X[e]; k = .8 if e % 2 == 0 else .35; long = lambda a: np.hypot(np.diff(dx * t / np.pi), np.diff(a * np.sin(t) ** k)).sum(); amp = brentq(lambda a: long(a) - gap * .985, .01, .3); px, pz = dx * t / np.pi, amp * np.sin(t) ** k; sl = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(pz)))]); shape.append((sl * gap / sl[-1], px, pz))

        def edges(y): return np.interp(y, out[:, 0], out[:, 1]), np.interp(y, out[:, 0], out[:, 2])

        def lay(u, v, X=X, shape=shape, edges=edges, low=c['low'], drag=np.array(c['drag'])):          # (what stands back has no more room than there is to the wall; `low`: where each ring's place comes to between the two edges, low down: the folds in front close up)
            k = np.clip(np.floor((u - m) / gap), -1, E - 1).astype(int); x, z = np.zeros_like(u), np.zeros_like(u)
            for e, (sl, px, pz) in enumerate(shape): w = k == e; q = u[w] - m - e * gap; x[w] = X[e] + np.interp(q, sl, px); z[w] = (1 if e % 2 == 0 else -1) * np.interp(q, sl, pz)
            w = k < 0; x[w] = X[0] - (m - u[w]) * .5; z[w] = -(m - u[w]) * .8; w = k >= E - 1; last = u[w] - m - (E - 1) * gap; x[w] = X[-1] + last * .5; z[w] = -last * .8
            y = RY + .035 - v * .995; a, b = edges(y); f = np.clip(v / .3, 0, 1); lo, hi = X[0] - .03, X[-1] + .03; g = (x - lo) / (hi - lo); g += (np.interp(g, [0, *((X - lo) / (hi - lo)), 1], [0, *low, 1]) - g) * np.clip(v / 1.1, 0, 1); q = a + (b - a) * g; w = np.clip(g / .35, 0, 1); return np.stack([x + (q - x) * f, y, np.maximum(RZ + z * np.where(z > 0, 1 - .25 * np.clip(v, 0, 1), 1) + np.interp(y, drag[:, 0], drag[:, 1]) * w * w * (3 - 2 * w), .014)], -1)
        k = S.add(nu, nv, hu, hv, lay, bend=30, press=2.5, shear=2.4, bend4=90); ix = S.sheets[k]['ix']; j = int(round(.035 / hv)); H = []
        for e in range(E):
            i = int(round((m + e * gap) / hu)); s = 1 if e % 2 == 0 else -1; H += [(ix[j, i + d], (X[e], RY, RZ + s * d * hu), (1, 1, 1)) for d in (-1, 0, 1)]
        for col in (0, 1, 2, nu - 2, nu - 1, nu):
            for row in range(0, 2 * j + 2, 2): H.append((ix[row, col], S.X[-1].reshape(nv + 1, nu + 1, 3)[row, col], (.3, .3, .3)))
        G = [(ix[row, i], S.X[-1].reshape(nv + 1, nu + 1, 3)[row, i]) for row in range(12, nv + 1, 12) for i in range(0, nu + 1, 4)]; C.append((k, H, G))
        if c['drag'][0][1]: H += [(ix[row, i], S.X[-1].reshape(nv + 1, nu + 1, 3)[row, i], (w_, w_ / 4, w_)) for row, w_ in ((nv, .12), (nv - 8, .03)) for i in range(0, nu + 1, 4)]          # (its hem lies where it was drawn to)
    S.block((-1, -1, -1, 4.2, 3, 0), .002); S.block((.73, 0, .04, 1.232, .84, .34), .02); S.block((.19, 0, .705, 2.08, .53, 2.07), .03); S.block((2.957, 0, .02, 3.19, .9, .34), .012); S.block((3.2, -1, -1, 4, 3, 3), .002); S.ready()

    def each(t):
        S.setHolds(*zip(*[q for _, H, G in C for q in H + [(i, p, (.0035 if t < 2.4 else .0012, 0, 0)) for i, p in G]]))
    S.run(3.4, each); S.S.damp = 6; S.run(.8, lambda t: each(9)); save('curtains', left=smooth(S.at(C[0][0]), 1), right=smooth(S.at(C[1][0]), 1))


# ── his washing on the rod (IMG_5050, IMG_5056): black shorts in front, a teal T-shirt behind them, two small things farther along;
# each about its hanger's hook: x across, y up from the rod, z out into the room ─────────────────────────────────────────────────
ZH, NECK, SLOPE, HALF = .034, -.075, -.15, .19             # the hanger: how far out, the heights of its neck and of its bar, half as wide


def pull_about(S, sheet, seed, n=7, first=.3):
    """tugs here and there while it still swings, so that it does not hang like a board"""
    R = np.random.default_rng(seed); q = S.sheets[sheet]; ok = np.argwhere(q['ok']); pk = [ok[R.integers(len(ok))] for _ in range(n)]; dv = [(R.uniform(-.035, .035), R.uniform(-.02, .03), R.uniform(-.04, .05)) for _ in pk]

    def each(t):
        I_, T_, K_ = [], [], []
        for k, ((j, i), d) in enumerate(zip(pk, dv)):
            if first + k * .16 <= t < first + .22 + k * .16: w = np.s_[max(0, j - 1):j + 2, max(0, i - 1):i + 2]; p = q['ix'][w][q['ok'][w]]; I_ += list(p); T_ += [S.x[c] + np.array(d) for c in p]; K_ += [(.01, .01, .01)] * len(p)
        return I_, T_, K_
    return each


def tee(out):
    h, HW, L, ARM, SIDE, CUFF = .0135, 31 * .0135, .70, 13 * .0135, 19 * .0135, 30 * .0135

    def head(x, front):                  # the cloth's upper edge: the neck's curve, then the shoulders falling away
        a = np.abs(x); n = 6.5 * h; return np.where(a < n, (.085 if front else .02) * np.sqrt(np.clip(1 - (x / n) ** 2, 0, 1)), (a - n) * .40)
    S = Cloth(thick=.0115, skin=.0035, near=.034, mu=.7, muS=.3, sub=24, damp=1.4, floor=-5); nu, nv = 62, int(round(L / h)); o = []
    for front, kind in ((True, 10.), (False, 10.5)):
        # the rows follow the upper edge, so that shoulders, sleeves and cuffs end on whole threads
        cutout = lambda u, v, f=front: (u - HW, head(u - HW, f) + v - head(u - HW, f) * np.clip((v - ARM) / (L - ARM), 0, 1))
        mask = lambda u, v: (np.abs(u - HW) <= SIDE + 1e-6) | ((np.abs(u - HW) <= CUFF + 1e-6) & (v <= ARM + 1e-6))

        def lay(u, v, f=front, s=1 if front else -1, c=cutout):   # wider than its hanger: what is too much hangs in folds, deeper towards the hem
            x, y = c(u, v); t = np.clip((y - .1) / (L - .1), 0, 1); k = np.where(np.abs(x) < SIDE, 1, np.clip(1 - (np.abs(x) - SIDE) / .1, 0, 1)); w = np.clip(1 - (x / .27) ** 2, 0, 1)
            z = ZH + s * (.014 + .042 * t * np.sqrt(w)) + .030 * t * k * np.sin(x * (31 if f else 25) + (.6 if f else 2.2)) * np.sqrt(w); return np.stack([np.maximum(x * (.985 - .23 * t * k), -.257), -.088 - y * .985, .5 * (z + .062 - np.sqrt((z - .062) ** 2 + .0004))], -1)
        o.append(S.add(nu, nv, h, h, lay, bend=30, press=1.6, shear=1.8, bend4=150, mask=mask, kind=kind, pattern=cutout))
    A, B = [S.sheets[k] for k in o]; jj, ii = np.mgrid[0:nv + 1, 0:nu + 1]; a, v = np.abs(ii * h - HW), jj * h; e = 1e-6
    seam = ((jj == 0) & (a > 6.5 * h - e) & (a <= CUFF + e)) | ((np.abs(v - ARM) < e) & (a >= SIDE - e) & (a <= CUFF + e)) | ((np.abs(a - SIDE) < e) & (v >= ARM - e))
    S.sew(A['ix'][seam], B['ix'][seam])                                    # its seams: shoulders, under the sleeves, down the sides
    for q in (((0, NECK, ZH), (-HALF, SLOPE, ZH)), ((0, NECK, ZH), (HALF, SLOPE, ZH)), ((-HALF, SLOPE, ZH), (HALF, SLOPE, ZH))): S.wire(*q, .0035)
    S.block((-2, -3, -2, -.262, 1, 2), .004); S.block((-.27, -.62, .082, .4, -.09, 2), .01)       # the curtain gathered at the window's side is in its left sleeve's way, the shorts hang before it
    S.ready(); f = pull_about(S, o[0], 12, 5); S.run(2.4, lambda t: S.setHolds(*[np.asarray(q).reshape(*s_) for q, s_ in zip(f(t), ((-1,), (-1, 3), (-1, 3)))])); S.S.damp = 6; S.setHolds(*NONE); S.run(.8)
    for k, w in zip(o, ('front', 'back')): q = S.at(k); q[~S.sheets[k]['ok']] = np.nan; out[f'tee_{w}'] = smooth(q, 1)


def shorts(out):
    h, n = .0135, 18; HW, L, CR = n * h, .50, 20 * .0135; nv = int(round(L / h)); wide = lambda v: .208 + .052 * np.clip(v / L, 0, 1); gap = lambda v: .05 * np.clip((v - CR) / (L - CR), 0, 1)

    def cutout(u, v):                    # a waist, two legs falling away from each other, a wedge of nothing between them
        x = u - HW; a = np.abs(x) / HW; return np.sign(x) * (gap(v) * (a > .01) + a * (wide(v) - gap(v))), v
    mask = lambda u, v: (v <= CR + 1e-6) | (np.abs(u - HW) > .5 * h)
    S = Cloth(thick=.0115, skin=.0035, near=.034, mu=.7, muS=.3, sub=24, damp=1.4, floor=-5); o = []
    for s, kind in ((1, 10.), (-1, 10.5)):
        def lay(u, v, s=s):
            x, y = cutout(u, v); t = np.clip(y / L, 0, 1); a = np.abs(x) / wide(v); leg = np.where(v > CR, np.sin(np.pi * np.clip((np.abs(x) - gap(v)) / (wide(v) - gap(v)), 0, 1)), np.sqrt(np.clip(1 - a ** 2, 0, 1)))
            return np.stack([x * (.99 - .05 * t) + .035 * np.sign(x) * np.clip((v - CR) / (L - CR), 0, 1), -.052 - y * .985, ZH + .012 + s * (.01 + .042 * leg) + .010 * t * np.sin(x * 47 + (0 if s > 0 else 1.8))], -1)
        o.append(S.add(2 * n, nv, h, h, lay, bend=70, press=1.8, shear=1.8, bend4=320, mask=mask, kind=kind, pattern=cutout))
    A, B = [S.sheets[k] for k in o]; jj, ii = np.mgrid[0:nv + 1, 0:2 * n + 1]; a, v = np.abs(ii - n), jj * h
    seam = (a == n) | ((a == 1) & (v > CR + 1e-6)) | ((a == 0) & (np.abs(v - CR) < 1e-6)); S.sew(A['ix'][seam], B['ix'][seam])
    # hung by the two ends of its waist from the hanger's shoulders
    end = (a >= n - 1) & (jj <= 1); I0 = np.concatenate([A['ix'][end], B['ix'][end]]); T0 = np.array([S.X[0 if k == 0 else 1][(q['ix'][end] - q['ix'][0, 0])] for k, q in enumerate((A, B))]).reshape(-1, 3)
    S.ready(); f = pull_about(S, o[0], 4, 5)

    def each(t): I_, T_, K_ = f(t); S.setHolds(list(I0) + list(I_), np.concatenate([T0, np.asarray(T_).reshape(-1, 3)]), np.concatenate([np.ones((len(I0), 3)), np.asarray(K_).reshape(-1, 3)]))
    S.run(2.4, each); S.S.damp = 6; S.run(.8, lambda t: S.setHolds(I0, T0, np.ones((len(I0), 3))))
    for k, w in zip(o, ('front', 'back')): q = S.at(k); q[~S.sheets[k]['ok']] = np.nan; out[f'shorts_{w}'] = smooth(q, 1)


def small(out):
    """two small things thrown over their hangers' bars, one end longer than the other"""
    h = .0125
    for name, wd, ln, back, seed in (('small_a', .25, .40, .17, 3), ('small_b', .24, .36, .16, 9)):
        nu, nv = int(round(wd / h)), int(round(ln / h)); r = .011

        def lay(u, v):
            s = v - back; q = np.pi * r / 2; y = np.where(np.abs(s) < q, SLOPE + r * np.cos(s / r), SLOPE - (np.abs(s) - q)); z = np.where(np.abs(s) < q, r * np.sin(s / r), np.sign(s) * r); x = u - wd / 2; t = np.clip(np.abs(s) / .25, 0, 1)
            return np.stack([x * (.96 - .16 * t), y, ZH + z + .016 * t * np.sin(x * 36 + seed) * np.sign(s + 1e-9)], -1)
        S = Cloth(thick=.0105, skin=.0035, near=.032, mu=.9, muS=.6, sub=24, damp=1.4, floor=-5); k = S.add(nu, nv, h, h, lay, bend=34, press=1.6, shear=1.6, bend4=120); S.wire((-HALF, SLOPE, ZH), (HALF, SLOPE, ZH), .003); S.ready(); f = pull_about(S, k, seed, 4, .2); on = S.sheets[k]['ix'][int(round(back / h))]; T0 = S.x[on].copy()

        def each(t): I_, T_, K_ = f(t); S.setHolds(list(on) + list(I_), np.concatenate([T0, np.asarray(T_).reshape(-1, 3)]), np.concatenate([np.full((len(on), 3), .4), np.asarray(K_).reshape(-1, 3)]))
        S.run(1.8, each); S.S.damp = 6; S.run(.7, lambda t: each(9)); out[name] = smooth(S.at(k), 1)


def washing():
    out = {}; tee(out); shorts(out); small(out); save('washing', **out)


# ── the towel at the bed's edge on the room's side, folded over any way (IMG_4537, IMG_4539) ───────────────────────────────────
def towel(h=.0105):
    W, q, cx, cz, turn = .345, .215, .757, 1.755, np.radians(27); y1, d = .008, .0150; R, r = 1.5 * d, .5 * d; parts = np.cumsum([0, q - R, np.pi * R, q - R - r, np.pi * r, q - R - r, np.pi * r, q - R])
    L = parts[-1]; nu, nv = int(round(W / h)), int(round(L / h)); BY = BED['y1'] + .006; S = Cloth(thick=.0102, skin=.004, near=.024, mu=.75, muS=.6, sub=20, damp=1.4)

    def lay(u, v):                                      # folded in half and in half again: the outer half goes round the inner one at its front
        k = np.clip(np.searchsorted(parts, v, side='right') - 1, 0, 6); f = v - parts[k]; a, b, F = f / R, f / r, q - R; z4 = [f, F + R * np.sin(a), F - f, r - r * np.sin(b), r + f, F + r * np.sin(b), F - f]
        y4 = [0 * f, R - R * np.cos(a), 0 * f + 3 * d, 3 * d - r + r * np.cos(b), 0 * f + 2 * d, 2 * d - r + r * np.cos(b), 0 * f + d]; z = np.choose(k, z4) - q / 2; y = np.choose(k, y4)
        x = (u - W / 2) * np.where((k > 1) & (k < 5), .96, 1) + np.where(k > 3, .008, 0) + np.where(k == 2, -.012, 0); y = BY + y1 + y + .003 * np.sin(u * 31 + k * 2.1) + .002 * np.sin(v * 27 + u * 19)
        return np.stack([cx + x * np.cos(turn) - z * np.sin(turn), y, cz + x * np.sin(turn) + z * np.cos(turn)], -1)
    k = S.add(nu, nv, h, h, lay, bend=220, press=2.6, shear=2.2, bend4=1000); S.block((BED['x0'], .2, BED['z0'], BED['x1'], BY, BED['z1']), .05); S.ready(); ix = S.sheets[k]['ix']; R = np.random.default_rng(8)
    tugs = [(.12 + .09 * i, R.integers(3, nv - 3), R.integers(3, nu - 3), R.uniform(-1, 1), R.uniform(-1, 1)) for i in range(9)]

    def each(t):                                        # (a hand that pushes it together here and there)
        I, T = [], []
        for t0, j, i, a, b in tugs:
            if t0 <= t < t0 + .16: c = ix[j - 2:j + 3, i - 2:i + 3].ravel(); I.append(c); T.append(S.x[c] + np.array([a * .016, .003, b * .010]))
        S.setHolds(np.concatenate(I), np.concatenate(T), np.full((sum(map(len, I)), 3), .02)) if I else S.setHolds(*NONE)
    S.run(1.5, each); S.setHolds(*NONE); S.run(.4); S.S.damp = 9; S.run(.6); q = smooth(S.at(k), 1); q[..., 1] = BY + (q[..., 1] - BY) * 1.22; save('towel', towel=q)


if __name__ == '__main__':
    for name in sys.argv[1:] or ['pillows', 'sheet', 'heap', 'curtains', 'washing', 'towel']:
        t = time.time(); globals()[name](); print(name, f'{time.time() - t:.0f} s', {k: v.shape for k, v in load(name).items()}, flush=True)
