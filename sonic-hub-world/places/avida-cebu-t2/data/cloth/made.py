"""The bed as it was made up for him, the evening he came (19/11/2020, 18:58 to 19:01: IMG_4521, IMG_4522, IMG_4523, IMG_4526, IMG_4527), let fall as cloth (cloth.py):

    python3 made.py stacks pair cases over              the four pillows; the two of the last weeks; the gathers of their cases; the top sheet over the bed → build/stacks.npz, build/pair.npz, ../../world/case.webp, build/over.npz
    python3 made.py creases <photographs> <cams.json>   the sheet's creases off the pictures → build/creases.npz; and `sides`, with the same two: those of its side towards the room → build/sides.npz
    python3 made.py pack                                all of it → ../../world/made.bin, ../../world/made.webp (what linen.js reads in that phase; the pillows also on the pale sheet of the last weeks)

Where each thing lies was measured on three of the pictures at once, their cameras known (EVIDENCE.md): the top sheet two metres wide, its hem of small tucks at x = 0.585, double as far as x = 1.0, its lower edge 0.22 m over the floor
on the room's side and at the foot, its corner there falling in two points; two pillows on two, their long sides along the wall, their open ends to the middle, the upper ones a hand's breadth nearer to each other than the lower."""
import json, os, struct, sys, time, zlib
import cv2, numpy as np
from cloth import Cloth, distances, look, smooth
from scenes import HERE, NOW, load, save, tris

BED = dict(x0=.18, x1=2.082, z0=.695, z1=2.076, top=.5345); H = .0125; HEAD, SIDE = .585, .386          # (plan.js: BED; where the sheet begins, towards the pillows and towards the window)
LX, LZ, FOLD, TUCKS = 1.8125, 2.0, .415, .1                                                    # how long and wide it is; how far it lies double; how deep its hem of tucks is


# ── the pillows: a pad in each, its case loose round it ────────────────────────────────────────────────────────────────────────
# each: `c`, the middle of its case (without the hem of tucks), x and z; `yaw`, which way its open end lies (degrees from +x towards +z); the pad's length `L`, its width `W` and how far it is `push`ed to the open end; `mid`, how high its edge lies over the bed;
# `lean`, how much higher at the wall and lower in front; `up`, `down`, how far it bulges over and under its edge (`more`: more of the first towards the wall); `droop`, how far its two ends hang (`near`: the closed one more, at the wall); `p`, `q`, `e` (`p2`, `end`),
# how full it is towards its ends, its sides, how steep they are (the open end's fulness; the closed end's steepness); `crown`, where along it is thickest; `hem`, how much of the hem shows; `on`, the pillow it lies on.
# (fitted by their outlines to IMG_4522, the telephone's place known: the upper ones lean on the wall, their front edge a hand's breadth over the bed)
PADS = [dict(c=(.373, 1.764), yaw=-90, L=.63, W=.42, push=-.012, mid=.028, lean=0, up=.054, more=.040, down=.026, droop=.012, p=6, q=5, e=.45, hem=.085),
        dict(c=(.379, 1.728), yaw=-88.5, L=.644, W=.416, push=-.002, mid=.138, lean=.048, up=.092, more=0, down=.048, droop=.030, near=.055, p=1.9, p2=5.5, crown=.25, q=2.5, e=.5, end=.85, hem=0, on=0),
        dict(c=(.373, 1.034), yaw=90, L=.63, W=.42, push=-.012, mid=.025, lean=0, up=.078, more=.022, down=.021, droop=0, p=6, q=5, e=.45, hem=.085),
        dict(c=(.350, 1.036), yaw=90, L=.646, W=.416, push=-.002, mid=.156, lean=.034, up=.094, more=0, down=.044, droop=.008, p=4.4, q=2.5, e=.5, hem=0, on=2)]
hump = lambda u, v, p, q, e, e2=None: np.power(np.clip(1 - np.abs(u) ** p, 0, 1), e2 or e) * np.power(np.clip(1 - np.abs(v) ** q, 0, 1), e)


def along(P, X, Z):
    """how far a place lies along a pillow and across it, -1 … 1 over its pad"""
    a = np.radians(P['yaw']); c, s = np.cos(a), np.sin(a); dx, dz = X - P['c'][0], Z - P['c'][1]; return (c * dx + s * dz - P['push']) / (P['L'] / 2), (-s * dx + c * dz) / (P['W'] / 2)


def height(PADS, P, X, Z, top):
    """the pad's upper or under side over (X, Z): one that lies on another begins where that and two thicknesses of cloth end"""
    u, v = along(P, X, Z); u, v = np.clip(u, -1, 1), np.clip(v, -1, 1); w = np.clip((P['c'][0] - X) / (P['W'] / 2), -1, 1); k = P.get('crown', 0)
    f = np.where(u < k, hump((u - k) / (1 + k), v, P['p'], P['q'], P['e'], P.get('end')), hump((u - k) / (1 - k), v, P.get('p2', P['p']), P['q'], P['e'])); mid = BED['top'] + P['mid'] + P['lean'] * w - P['droop'] * np.abs(u) ** 3 - P.get('near', 0) * np.maximum(-u, 0) ** 2 * np.maximum(w, 0)
    hi, lo = mid + (P['up'] + P['more'] * np.maximum(w, 0)) * f + .004, mid - P['down'] * f - .004
    if 'on' in P: q = PADS[P['on']]; r, t = along(q, X, Z); lo = np.maximum(lo, np.where((np.abs(r) <= 1) & (np.abs(t) <= 1), height(PADS, q, X, Z, True) + .021, -9)); hi = np.maximum(hi, lo + .008)
    return hi if top else np.maximum(lo, BED['top'] + .0045)


def pad(PADS, P, n=(60, 40)):
    u, v = np.meshgrid(np.linspace(-1, 1, n[0] + 1), np.linspace(-1, 1, n[1] + 1)); a = np.radians(P['yaw']); c, s = np.cos(a), np.sin(a); x, z = np.sin(u * np.pi / 2) * P['L'] / 2 * .9999 + P['push'], np.sin(v * np.pi / 2) * P['W'] / 2 * .9999
    X, Z = P['c'][0] + c * x - s * z, P['c'][1] + s * x + c * z; return [np.stack([X, height(PADS, P, X, Z, top), Z], -1) for top in (True, False)]


def sewn(a, b):
    """the two faces of a case, the grain of the solver taken out: of each face, and along its edges, which it keeps in common with the other"""
    a, b = smooth(a, 3), smooth(b, 3); n, m = a.shape[:2]; ring = [(0, i) for i in range(m)] + [(j, m - 1) for j in range(1, n)] + [(n - 1, i) for i in range(m - 2, -1, -1)] + [(j, 0) for j in range(n - 2, 0, -1)]; J, I = np.array(ring).T; keep = np.zeros(len(ring), bool); keep[[0, m - 1, m + n - 2, 2 * m + n - 3]] = True
    c = (a[J, I] + b[J, I]) / 2; d = (a[J, I] - b[J, I]) / 2
    for _ in range(5):
        for k in (.5, -.47): c = np.where(keep[:, None], c, c + k * ((np.roll(c, 1, 0) + np.roll(c, -1, 0)) / 2 - c)); d = d + .5 * ((np.roll(d, 1, 0) + np.roll(d, -1, 0)) / 2 - d)
    a[J, I], b[J, I] = c + d, c - d; return smooth(a, 1), smooth(b, 1)


def settle(PADS, name, letter, seed, pinches):
    """pillows laid down in their cases and let settle: each a sheet over and a sheet under it, sewn round, their open ends beyond the pad (one whose hem does not show has it folded in)"""
    h, L, Wd = .010, .70, .48; pads = [pad(PADS, q) for q in PADS]; S = Cloth(thick=.77 * h, skin=.004, near=2.27 * h, mu=.5, sub=28, damp=2); P = []
    S.sdf = distances([np.concatenate([tris(a), tris(b, True)]) for a, b in pads], (.06, .5, .55), (.8, .96, 2.3), .008); nv, k = int(round(Wd / h)), int(round(L / h))
    for n, q in enumerate(PADS):
        a = np.radians(q['yaw']); c, s = np.cos(a), np.sin(a); cx, cz = q['c']; nu = int(round((L + q['hem']) / h))

        def lay(top, q=q, cx=cx, cz=cz, c=c, s=s):                                   # (at first close round its pad, what is beyond it flat)
            def f(u, v):
                x, z = u - .5 * L, v - Wd / 2; X, Z = cx + c * x * .985 - s * z * .97, cz + s * x * .985 + c * z * .97; i, j = along(q, X, Z); xn, zn = np.clip(i, -1, 1) * q['L'] / 2 * .999 + q['push'], np.clip(j, -1, 1) * q['W'] / 2 * .999; Xn, Zn = cx + c * xn - s * zn, cz + s * xn + c * zn
                hi, lo = height(PADS, q, Xn, Zn, True), height(PADS, q, Xn, Zn, False); far = np.clip(np.hypot(X - Xn, Z - Zn) / .04, 0, 1); y = (hi + .007 if top else lo - .007) * (1 - far) + ((hi + lo) / 2 + (.003 if top else -.003)) * far; return np.stack([np.maximum(X, .139), np.maximum(y, BED['top'] + .005), Z], -1)
            return f
        top = S.add(nu, nv, h, h, lay(True), bend=45, press=5, kind=10 * (n + 1)); bot = S.add(nu, nv, h, h, lay(False), bend=45, press=5, kind=10 * (n + 1) + .5); A, B = S.sheets[top]['ix'], S.sheets[bot]['ix']
        S.sew(A[0, :], B[0, :]); S.sew(A[-1, :], B[-1, :]); S.sew(A[:, 0], B[:, 0]); S.sew(A[1:-1, k], B[1:-1, k], .012); P.append((top, bot))
        if nu > k: S.sew(A[2:-2, k + 1:], B[2:-2, k + 1:], .007, 0)
    S.block((-1, .3, -1, .131, 3, 4), .002); S.block((BED['x0'] - .2, .2, BED['z0'], BED['x1'], BED['top'], BED['z1']), .02); S.ready(); R = np.random.default_rng(seed); g = 3
    kicks = [(R.uniform(.2, 1.9), P[k_ % len(P)][0 if R.random() < .75 else 1], R.integers(g + 2, nv - g - 2), R.integers(g + 2, k - g - 3), R.uniform(-1, 1, 3)) for k_ in range(pinches)]        # a hand that pinches the cases here and there

    def each(t):
        I, T, K = [np.zeros(0, int)], [np.zeros((0, 3))], [np.zeros((0, 3))]
        for tk, sh, j, i, d in kicks:
            if tk <= t < tk + .2: q = S.sheets[sh]['ix'][j - g:j + g + 1, i - g:i + g + 1].ravel(); I.append(q); T.append(S.x[q] + np.array([d[0] * .05, .010, d[2] * .05])); K.append(np.full((len(q), 3), .02))
        S.setHolds(np.concatenate(I), np.concatenate(T), np.concatenate(K))
    S.run(2.2, each); S.setHolds([], np.zeros((0, 3)), np.zeros((0, 3))); S.S.damp = 10; S.run(1.0)
    save(name, **{f'{letter}{n}_{w}': q for n, p in enumerate(P) for q, w in zip(sewn(S.at(p[0]), S.at(p[1])), ('top', 'bot'))}, hem=k, h=h)


def stacks(): settle(PADS, 'stacks', 'p', 8, 52)
def pair(): settle([dict(c=c, yaw=yaw, L=.63, W=.418, push=-.008, mid=.052, lean=.012, up=up, more=0, down=.047, droop=.012, p=3.2, q=2.6, e=.5, hem=.085) for c, yaw, up in (((.405, 1.700), -84, .112), ((.392, 1.020), 95, .104))], 'pair', 'q', 21, 34)          # (two, slept on, for the pale sheet of the last weeks: GUESSED, no picture has that bed's head)


def cases():
    """what is finer on a pillowcase than its points can carry, a normal map of it laid flat (0.70 × 0.48 m, its closed end left): the cotton gathered along its seams, a finger apart, each gather running out within a hand's breadth; long folds from its corners; a few soft
    ones over its belly (IMG_4526 has them along the front seam of the farther upper pillow, IMG_4522 at the nearer one's corner; where exactly each lies is GUESSED) → ../../world/case.webp"""
    L, Wd, px = .70, .48, .0011; w, h = int(L / px), int(Wd / px); X, Y = np.meshgrid((np.arange(w) + .5) * px, (np.arange(h) + .5) * px); R = np.random.default_rng(12); t = np.zeros((h, w))

    def fold(x, y, dx, dy, a, wide, long, grow=.6):                                   # a ridge from (x, y) on along (dx, dy)
        nonlocal t
        q = (X - x) * dx + (Y - y) * dy; o = (X - x) * -dy + (Y - y) * dx + .004 * np.sin(q * 38 + x * 90); r = wide * (1 + grow * np.clip(q, 0, None) / long); t += a * np.exp(-(o / r) ** 2) * np.exp(-(np.clip(q, 0, None) / long) ** 1.6) * np.clip(q / .010 + .15, 0, 1)
    for x0, y0, dx, dy, n in ((0, 0, 1, 0, L), (0, Wd, 1, 0, L), (0, 0, 0, 1, Wd), (L, 0, 0, 1, Wd)):            # along the four seams
        s = R.uniform(.004, .02)
        while s < n - .004:
            sl = R.normal(0, .16); ix, iy = (0 if dx else (1 if x0 == 0 else -1)), ((1 if y0 == 0 else -1) if dx else 0); vx, vy = ix + dx * sl, iy + dy * sl; m = np.hypot(vx, vy); fold(x0 + dx * s, y0 + dy * s, vx / m, vy / m, R.uniform(.0007, .0021), R.uniform(.0034, .0062), R.uniform(.022, .115) * (1 if R.random() < .75 else 1.5)); s += R.uniform(.013, .031)
    for cx, cy, a0 in ((0, 0, 45), (0, Wd, -45), (L, 0, 135), (L, Wd, -135)):                                    # out of the corners
        for _ in range(6): a = np.radians(a0 + R.normal(0, 21)); fold(cx + .012 * np.cos(np.radians(a0)), cy + .012 * np.sin(np.radians(a0)), np.cos(a), np.sin(a), R.uniform(.0012, .0026), R.uniform(.004, .0075), R.uniform(.09, .20), 1.2)
    for _ in range(26): a = R.normal(0, .5) + (np.pi if R.random() < .5 else 0); fold(R.uniform(.08, L - .08), R.uniform(.07, Wd - .07), np.cos(a), np.sin(a), R.uniform(-.0009, .0011), R.uniform(.004, .010), R.uniform(.05, .16), .3)
    g = lambda s: cv2.GaussianBlur(R.normal(size=(h, w)), (0, 0), s / px); n1, n2 = g(.004), g(.014); t += .00016 * n1 / n1.std() + .00045 * n2 / n2.std(); t = cv2.GaussianBlur(t, (0, 0), .0011 / px); gy, gx = np.gradient(t, px); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True)
    o = os.path.join(HERE, '..', '..', 'world', 'case.webp'); cv2.imwrite(o, np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 84]); print('case.webp', w, '×', h, os.path.getsize(o) // 1024, 'KB; slopes', np.percentile(np.hypot(gx, gy), [50, 95, 99]).round(2))


# ── the top sheet: laid out flat over the bed, its sides let fall ────────────────────────────────────────────────────────────────
def over():
    """its corner at the foot falls in two points, as the pictures have it: the cloth of the room's side goes round the post before it turns back (the two points drawn there while it falls, then let go)"""
    nu, nv = int(round(LX / H)), int(round(LZ / H)); S = Cloth(thick=.0095, skin=.0035, near=.034, mu=.75, muS=.3, sub=24, damp=1.6); R = np.random.default_rng(5); lump = cv2.GaussianBlur(R.normal(size=(nv + 1, nu + 1)).astype(np.float32), (0, 0), 5); lump *= .003 / np.abs(lump).max()

    def lay(u, v):                                                                   # (flat on the bed; beyond its edges already bent down a little way, so that it knows which way to fall)
        x, z = HEAD + u, SIDE + v; ox, a, b = np.maximum(x - BED['x1'], 0), np.maximum(z - BED['z1'], 0), np.maximum(BED['z0'] - z, 0); t = np.radians(38)
        return np.stack([np.minimum(x, BED['x1']) + ox * np.cos(t), BED['top'] + .0065 + lump - (np.maximum(np.maximum(ox, a), b)) * np.sin(t) * 1.0, np.clip(z, BED['z0'], BED['z1']) + (a - b) * np.cos(t)], -1)
    k = S.add(nu, nv, H, H, lay, bend=26, press=3.2, shear=5, bend4=160); ix = S.sheets[k]['ix']; S.block((BED['x0'] - .3, .0, BED['z0'], BED['x1'], BED['top'], BED['z1']), .02); S.ready()
    # the corner: lines of the cloth from the bed's corner out to its hem, and where the hem's end of each came to hang: the room's side a little past the post, turned back behind itself, the corner of the sheet straight down in that
    # side's plane, a dark fold, a second point, a dark fold, the foot's side (its folds were laid so by whoever made the bed: held there, not left to fall)
    C = np.array([BED['x1'], BED['z1']]); top = np.array([BED['x1'] + .001, BED['top'] + .002, BED['z1'] + .001]); X1, Z1 = HEAD + LX, SIDE + LZ
    ways = [((2.050, Z1), (2.050, .224, 2.090), .5), ((2.150, Z1), (2.118, .212, 2.0985), 1), ((2.250, Z1), (2.052, .172, 2.0885), 1), ((X1, Z1), (2.137, .094, 2.0775), 1), ((X1, 2.316), (2.0985, .152, 2.047), 1), ((X1, 2.246), (2.138, .187, 2.014), 1), ((X1, 2.165), (2.093, .212, 1.984), 1), ((X1, 2.05), (2.0915, .2225, 1.93), .5)]
    I, T, W = [], [], []
    for q, p, w in ways:
        for g in np.linspace(.3, 1, 8): f = C + (np.array(q) - C) * g; I.append(ix[int(round((f[1] - SIDE) / H)), int(round((f[0] - HEAD) / H))]); T.append(top + (np.array(p) - top) * g); W.append(w * (.4 + .6 * g))
    I, T, W = np.array(I), np.array(T), np.array(W); still = ix[18:nv - 32:6, :int(1.4 / H):6].ravel(); home = S.x[still].copy(); start = None

    def each(t):
        nonlocal start
        s = np.clip((t - .30) / 1.3, 0, 1); s = s * s * (3 - 2 * s)
        if t < .30: S.setHolds(still, home, np.full((len(still), 3), .002)); return
        if start is None: start = S.x[I].copy()
        S.setHolds(np.concatenate([I, still]), np.concatenate([start + (T - start) * s, home]), np.concatenate([np.repeat(W[:, None], 3, 1) * (.004 if t < 2.6 else .0016), np.full((len(still), 3), .002)]))
    S.run(3.4, each); S.S.damp = 8; S.run(1.2, lambda t: each(9)); q = smooth(S.at(k), 1); print('hem', q[nv, ::20, 1].round(3), q[::20, nu, 1].round(3), 'corner', q[nv, nu].round(3), q[nv - 11, nu].round(3), 'far', q[0, nu].round(3)); save('over', over=q)


# ── its creases: off IMG_4523, which has the half by the window's foot close to, and IMG_4526, which has all of it, laid back on the bed's top; the light is the round lamp's by the kitchenette, so what is brighter leans that way ─────
def creases():
    import wrinkle as W
    W.TOP = BED['top'] + .004; a = sys.argv.index('creases'); cams = json.load(open(sys.argv[a + 2])); A, B = [W.flat(os.path.join(sys.argv[a + 1], n + '.jpg'), cams[n]) for n in ('IMG_4523', 'IMG_4526')]
    rA, eA = W.ratio(A, W.area([(1.56, 1.18), (2.055, 1.305), (2.055, 1.985), (1.21, 1.99), (1.185, 1.87), (1.14, 1.76)])); rB, eB = W.ratio(B, W.area([(1.07, .81), (1.97, .80), (2.035, .92), (2.035, 2.035), (1.20, 2.035), (1.17, 1.73), (1.15, 1.63), (1.045, 1.26), (1.02, 1.20), (1.07, 1.0)]))
    r = rA * eA + cv2.GaussianBlur(rB, (0, 0), 1.6) * .8 * eB * (1 - eA); R_, w, h = W.RES, W.w, W.h; lx, lz, K, pad = .08, .9968, 1.1, int(.4 / R_); Q = np.pad(r, pad, mode='reflect'); Hh, Ww = Q.shape
    FX, FZ = np.meshgrid(np.fft.fftfreq(Ww, R_) * 2 * np.pi, np.fft.fftfreq(Hh, R_) * 2 * np.pi); wl, wp = FX * lx + FZ * lz, -FX * lz + FZ * lx
    t = np.real(np.fft.ifft2(np.conj(1j * wl) * np.fft.fft2(-Q / K) / (wl ** 2 + .07 * wp ** 2 + (2 * np.pi / .30) ** 2 * .10 + 1e-9)))[pad:-pad, pad:-pad].astype(np.float32)
    np.savez_compressed(os.path.join(HERE, 'build', 'creases.npz'), height=t, box=np.array([W.X0, W.X1, W.Z0, W.Z1, R_], np.float32)); print('heights, mm (1st, 99th of a hundred):', (np.percentile(t, [1, 99]) * 1000).round(1))
    cv2.imwrite('/tmp/creases.png', np.clip(128 + t * 1000 * 28, 0, 255).astype(np.uint8))


def sides():
    """the sheet's side towards the room, the same three pictures laid flat on its plane (IMG_4521, IMG_4522, IMG_4526: they lay each crease in the same place): brighter where it leans up to the round lamp. Where the black chair stands before it the same cotton is carried
    on, fainter (GUESSED) → build/sides.npz: heights out of its plane, from HEAD along and from the bed's edge down"""
    import wrinkle as W
    a = sys.argv.index('sides'); cams = json.load(open(sys.argv[a + 2])); R_ = .0015; w, h = int((BED['x1'] - HEAD) / R_), int(.312 / R_); X, D = np.meshgrid(HEAD + (np.arange(w) + .5) * R_, (np.arange(h) + .5) * R_); at = np.stack([X, BED['top'] - D, np.full_like(X, BED['z1'] + .013)], -1)
    b = lambda q, s: cv2.GaussianBlur(q.astype(np.float32), (0, 0), s / R_); m = ((X > 1.135) & (X < 1.975) & (D > .016) & (D < .296)).astype(np.float32); I = np.mean([(lambda g: g / g[m > 0].mean())(cv2.cvtColor(W.flat(os.path.join(sys.argv[a + 1], n + '.jpg'), cams[n], at) / 255, cv2.COLOR_BGR2GRAY) ** 2.2) for n in ('IMG_4521', 'IMG_4522', 'IMG_4526')], 0)
    r = np.clip(I / (b(I * m, .055) / (b(m, .055) + 1e-4) + 1e-4) - 1, -.5, .5) * m; sure = np.clip(b(cv2.erode(m, np.ones((9, 9))), .010) * 1.0, 0, 1); G = np.random.default_rng(4); fill = np.zeros_like(r); src = r[:, int((1.15 - HEAD) / R_):int((1.96 - HEAD) / R_)]
    n = int((1.2 - HEAD) / R_); fill[:, :n] = src[:, ::-1][:, :n]; fill[:, -int(.13 / R_):] = src[:, 40:40 + int(.13 / R_)]; r = b(r * sure + fill * .6 * (1 - sure), .0011); K, lx, ld, pad = 1.05, .05, -.9987, int(.2 / R_); Q = np.pad(r, pad, mode='reflect'); FX, FD = np.meshgrid(np.fft.fftfreq(Q.shape[1], R_) * 2 * np.pi, np.fft.fftfreq(Q.shape[0], R_) * 2 * np.pi); wl, wp = FX * lx + FD * ld, -FX * ld + FD * lx
    t = np.real(np.fft.ifft2(np.conj(1j * wl) * np.fft.fft2(-Q / K) / (wl ** 2 + .07 * wp ** 2 + (2 * np.pi / .30) ** 2 * .10 + 1e-9)))[pad:-pad, pad:-pad].astype(np.float32); t *= np.clip(D / .02, 0, 1); np.savez_compressed(os.path.join(HERE, 'build', 'sides.npz'), height=t, res=R_)
    print('heights, mm (1st, 99th of a hundred):', (np.percentile(t, [1, 99]) * 1000).round(1)); cv2.imwrite('/tmp/sides.png', np.vstack([np.clip(128 + t * 1000 * 20, 0, 255), np.clip(I * 110, 0, 255)]).astype(np.uint8))


# ── the corner at the foot, on the room's side: a cone of folds hung from the bed's corner ───────────────────────────────────────
#        where a line of the cloth from the bed's corner meets its hem (x, z of the cloth laid flat), and where that place of the hem hangs in the pictures: the room's side a little past the post, back behind itself, the corner of the sheet straight down, a dark fold, a second point, a dark fold, the foot's side
WAYS = [((2.050, SIDE + LZ), (2.050, .224, 2.0900)), ((2.150, SIDE + LZ), (2.112, .212, 2.0985)), ((2.250, SIDE + LZ), (2.068, .172, 2.0885)), ((HEAD + LX, SIDE + LZ), (2.137, .094, 2.0775)), ((HEAD + LX, 2.316), (2.0985, .152, 2.047)), ((HEAD + LX, 2.246), (2.138, .187, 2.014)), ((HEAD + LX, 2.165), (2.093, .212, 1.984)), ((HEAD + LX, 2.050), (2.0915, .2225, 1.930))]


def folded(q, K=4, peak=.0035):
    """that corner of the sheet q in points K times as close, laid in its folds as the pictures have them, its other two edges the sheet's own (`peak`: how far it stands up where the folds meet) → (the piece, from which column and row of the sheet on it is)"""
    from scipy.ndimage import map_coordinates
    from scipy.interpolate import PchipInterpolator
    nv, nu = q.shape[0] - 1, q.shape[1] - 1; C = np.array([BED['x1'], BED['z1']]); X1, Z1 = HEAD + LX, SIDE + LZ; I0, J0 = int(round((C[0] - .10 - HEAD) / H)), int(round((C[1] - .10 - SIDE) / H)); u, v = np.meshgrid(I0 + np.arange(K * (nu - I0) + 1) / K, J0 + np.arange(K * (nv - J0) + 1) / K)
    S = np.stack([map_coordinates(q[..., k], [v, u], order=1, mode='nearest') for k in range(3)], -1); top = np.array([C[0] + .0025, BED['top'] + peak, C[1] + .0025]); X, Z = HEAD + u * H - C[0], SIDE + v * H - C[1]; a, b = X1 - C[0], Z1 - C[1]
    along = lambda x, z: np.where(z / b >= x / a, C[0] + x - WAYS[0][0][0], (X1 - WAYS[0][0][0]) + b - z); s = np.array([along(np.array(p[0] - C[0]), np.array(p[1] - C[1])) for p, _ in WAYS], float); T = np.array([t for _, t in WAYS]); fine = np.linspace(0, s[-1], 900); hem = np.stack([PchipInterpolator(s, T[:, k])(fine) for k in range(3)], -1)
    hem = np.stack([np.interp(fine, fine, cv2.GaussianBlur(hem[:, k:k + 1].astype(np.float32), (0, 0), 7)[:, 0]) for k in range(3)], -1); hem[:3], hem[-3:] = T[0], T[-1]
    g = np.maximum(np.maximum(X / a, Z / b), 1e-6); t = along(X / g, Z / g); inside = (g > 1e-5) & (np.maximum(X / a, Z / b) > 0) & (t >= 0) & (t <= s[-1]); at = lambda t_, g_: top + g_[..., None] * (np.stack([np.interp(t_, fine, hem[:, k]) for k in range(3)], -1) - top)
    # beside the folds the sheet as it fell, drawn to them within a hand's breadth
    P = np.where(inside[..., None], at(np.clip(t, 0, s[-1]), g), S)
    for t0, (cx, cz) in ((0., (WAYS[0][0][0] - C[0], b)), (s[-1], (a, WAYS[-1][0][1] - C[1]))):
        gg = np.linspace(0, 1, 60); e = at(np.full(60, t0), gg) - np.stack([map_coordinates(q[..., k], [(C[1] + cz * gg - SIDE) / H, (C[0] + cx * gg - HEAD) / H], order=1, mode='nearest') for k in range(3)], -1); r = (X * cx + Z * cz) / (cx * cx + cz * cz); off = np.hypot(X - cx * r, Z - cz * r); w = np.exp(-(off / .028) ** 2) * np.clip((r + .12) / .12, 0, 1)
        edge = np.clip(np.minimum(u - I0, v - J0) * H / .03, 0, 1); P = P + np.where(inside[..., None], 0, np.stack([np.interp(np.clip(r, 0, 1), gg, e[:, k]) for k in range(3)], -1) * (w * edge)[..., None])
    G = lambda m, s_: cv2.GaussianBlur(m.astype(np.float32), (0, 0), s_, borderType=cv2.BORDER_REPLICATE); keep = np.clip(np.minimum(u - I0, v - J0) * 1.0, 0, 1)[..., None]; P = P * (1 - keep) + np.dstack([G(P[..., k], 1.7) for k in range(3)]) * keep
    return P, I0, J0


def pack():
    """made.bin, as cloth.bin is written (pack.py), and made.webp: the sheet's creases, a normal map of it laid flat; what its own points can carry of them goes into those"""
    import pack as Pk
    from wrinkle import over as carried
    Pk.head.clear(); Pk.body.clear(); q = load('over')['over'].astype(np.float64); C = np.load(os.path.join(HERE, 'build', 'creases.npz')); X0, X1, Z0, Z1, R_ = C['box']; T, x0, x1, z0, z1 = carried(C['height'], (X0, X1, Z0, Z1), R_, .34)
    px = .00175; W, Hh = int(round(LX / px)), int(round(LZ / px)); xx, zz = np.meshgrid(HEAD + (np.arange(W) + .5) * px, SIDE + (np.arange(Hh) + .5) * px); at = lambda m, x, z: cv2.remap(m, ((x - x0) / R_ - .5).astype(np.float32), ((z - z0) / R_ - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    t = 2.2 * at(T, xx, zz); step = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1)); line = HEAD + FOLD + .006 * np.sin(zz * 5.1 + 1) + .016 * (zz - 1.4)
    t = t + .0026 * (1 - step(xx, line - .002, line + .0025)) + .0009 * np.exp(-((xx - line + .004) / .004) ** 2)                                          # (double as far as that line: IMG_4522, IMG_4526)
    e = np.load(os.path.join(HERE, 'build', 'sides.npz')); r_ = float(e['res']); down = zz - BED['z1']; t = t + 1.15 * cv2.remap(e['height'], ((xx - HEAD) / r_ - .5).astype(np.float32), (np.maximum(down, 0) / r_ - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * (down > 0) * np.clip((BED['x1'] - .012 - xx) / .02, 0, 1)
    soft = cv2.GaussianBlur(t.astype(np.float32), (0, 0), .0075 / px); rest = (t - soft * .85) * 1.25; gy, gx = np.gradient(rest, px); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True)
    cv2.imwrite(os.path.join(Pk.OUT, 'made.webp'), np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 86])
    jj, ii = np.mgrid[0:q.shape[0], 0:q.shape[1]]; u, v = ii * H / px, jj * H / px; add = cv2.remap(soft, (u - .5).astype(np.float32), (v - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * .85; nn = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); nn /= np.linalg.norm(nn, axis=2, keepdims=True) + 1e-12
    q = q + nn * add[..., None]; mid = BED['z0'] + BED['z1']; other = q[::-1].copy(); other[..., 2] = mid - other[..., 2]; foot, I0, J0 = folded(q); far, _, _ = folded(other, peak=-.007); far = far[::-1].copy(); far[..., 2] = mid - far[..., 2]; nv = q.shape[0] - 1          # (the corner on the window's side falls as that one does: of it IMG_4521 and IMG_4522 have no more than the tip)
    q[J0 + 1:, I0 + 1:] = np.nan; q[:nv - J0, I0 + 1:] = np.nan; Pk.put('over', q); Pk.head['over']['hem'] = int(round(TUCKS / H))
    for name, p, j in (('foot', foot, J0), ('foot_far', far, 0)): Pk.put(name, p); Pk.head[name].update(at0=[I0, j], fine=4)
    for name in ('stacks', 'pair'):
        s = {k: np.array(v) for k, v in load(name).items()}
        for k in [k[:-3] for k in s if k.endswith('_top')]:          # (the two faces meet in their seams — the solver keeps them a cloth's thickness apart, and one would see in between them — and part only at the case's open end)
            t, u = s[k + 'top'], s[k + 'bot']
            for e in (np.s_[0, :], np.s_[-1, :], np.s_[:, 0]): t[e] = u[e] = (t[e] + u[e]) / 2
        for k in sorted(s):
            if k not in ('hem', 'h'): Pk.put(k, s[k].astype(np.float64)); Pk.head[k].update(hem=int(s['hem']), h=float(s['h']))
    js = json.dumps(dict(step=Pk.STEP, sheets=Pk.head), separators=(',', ':')).encode(); z = zlib.compress(b''.join(Pk.body), 9)
    with open(os.path.join(Pk.OUT, 'made.bin'), 'wb') as f: f.write(b'CLTH' + struct.pack('<I', len(js)) + js + z)
    print('made.bin', os.path.getsize(os.path.join(Pk.OUT, 'made.bin')) // 1024, 'KB · made.webp', os.path.getsize(os.path.join(Pk.OUT, 'made.webp')) // 1024, 'KB')


if __name__ == '__main__':
    for name in [a for a in sys.argv[1:] if a in ('stacks', 'pair', 'cases', 'over', 'creases', 'sides', 'pack')]:
        t = time.time(); globals()[name](); print(name, f'{time.time() - t:.0f} s', flush=True)
