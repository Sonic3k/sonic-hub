"""The bed as it was made up for him, the evening he came (19/11/2020, 18:58 to 19:01: IMG_4521, IMG_4522, IMG_4523, IMG_4526, IMG_4527), let fall as cloth (cloth.py):

    python3 made.py stacks pair over                    the four pillows; the two of the last weeks; the top sheet over the bed → build/stacks.npz, build/pair.npz, build/over.npz
    python3 made.py creases <photographs> <cams.json>   the sheet's creases off the pictures → build/creases.npz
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
#          its middle x, z; which way its open end lies (degrees from +x towards +z); thick; long; wide; how high its belly's underside; how much higher at the wall than at the front; how flat it is pressed
PADS = [(.372, 1.728, -90, .125, .66, .425, .010, .000, .066), (.332, 1.640, -90, .178, .60, .40, .082, .050, 9),
        (.366, 1.040, 90, .125, .66, .425, .010, .000, .066), (.350, 1.122, 90, .182, .60, .40, .086, .036, 9)]


def pad(cx, cz, yaw, T, L, W, up, tilt, most, n=(44, 30)):
    u, v = np.meshgrid(np.linspace(-1, 1, n[0] + 1), np.linspace(-1, 1, n[1] + 1)); u, v = np.sin(u * np.pi / 2), np.sin(v * np.pi / 2)
    t = T * np.sqrt(np.clip(1 - np.abs(u) ** 2.7, 0, 1)) * np.sqrt(np.clip(1 - np.abs(v) ** 2.4, 0, 1)) * (1 - .22 * np.clip((u - .1) / .9, 0, 1) ** 1.5); a = np.radians(yaw); c, s = np.cos(a), np.sin(a); x, z = u * L / 2, v * W / 2; X, Z = cx + c * x - s * z, cz + s * x + c * z
    y0 = BED['top'] + up + .33 * T + tilt * (cx - X) / .2; hi = .67 * t; hi = np.where(hi > most * .7, most * .7 + (hi - most * .7) * .35, hi); return np.stack([X, y0 + hi, Z], -1), np.stack([X, y0 - .33 * t, Z], -1)


def settle(PADS, name, letter, seed, pinches):
    """pillows laid down in their cases and let settle: each a sheet over and a sheet under it, sewn round, their open ends beyond the pad"""
    h, L, Wd, hem = .015, .70, .48, .085; pads = [pad(*q) for q in PADS]; S = Cloth(thick=.0115, skin=.004, near=.034, mu=.55, sub=22, damp=2); P = []
    S.sdf = distances([np.concatenate([tris(a), tris(b, True)]) for a, b in pads], (.06, .5, .55), (.8, .96, 2.3), .008); nu, nv, k = int(round((L + hem) / h)), int(round(Wd / h)), int(round(L / h))
    for n, (cx, cz, yaw, T, PL, PW, up, tilt, most) in enumerate(PADS):
        a = np.radians(yaw); c, s = np.cos(a), np.sin(a); ym = BED['top'] + up + .33 * T

        def lay(top, cx=cx, cz=cz, c=c, s=s, T=T, PL=PL, PW=PW, ym=ym, tilt=tilt, n=n):
            def f(u, v):
                x = u - .5 * L; z = v - Wd / 2; p, q = np.clip(x / (L / 2), -1, 1), np.clip(z / (Wd / 2), -1, 1); t = (min(T, .16) + .02) * np.sqrt(np.clip(1 - np.abs(p) ** 4, 0, 1)) * np.sqrt(np.clip(1 - np.abs(q) ** 4, 0, 1))
                X, Z = cx + c * x * .98 - s * z * .97, cz + s * x * .98 + c * z * .97; y = ym + tilt * (cx - X) / .2 + (.69 * t + .004 if top else -.35 * t - .004); return np.stack([np.maximum(X, .139), np.maximum(y, BED['top'] + .005), Z], -1)
            return f
        top = S.add(nu, nv, h, h, lay(True), bend=45, press=5, kind=10 * (n + 1)); bot = S.add(nu, nv, h, h, lay(False), bend=45, press=5, kind=10 * (n + 1) + .5); A, B = S.sheets[top]['ix'], S.sheets[bot]['ix']
        S.sew(A[0, :], B[0, :]); S.sew(A[-1, :], B[-1, :]); S.sew(A[:, 0], B[:, 0]); S.sew(A[1:-1, k], B[1:-1, k], .012); S.sew(A[2:-2, k + 1:], B[2:-2, k + 1:], .007, 0); P.append((top, bot))
    S.block((-1, .3, -1, .131, 3, 4), .002); S.block((BED['x0'] - .2, .2, BED['z0'], BED['x1'], BED['top'], BED['z1']), .02); S.ready(); R = np.random.default_rng(seed)
    kicks = [(R.uniform(.2, 1.9), P[k_ % len(P)][0 if R.random() < .75 else 1], R.integers(4, nv - 4), R.integers(4, nu - 5), R.uniform(-1, 1, 3)) for k_ in range(pinches)]        # a hand that pinches the cases here and there

    def each(t):
        I, T, K = [np.zeros(0, int)], [np.zeros((0, 3))], [np.zeros((0, 3))]
        for tk, sh, j, i, d in kicks:
            if tk <= t < tk + .2: q = S.sheets[sh]['ix'][j - 2:j + 3, i - 2:i + 3].ravel(); I.append(q); T.append(S.x[q] + np.array([d[0] * .05, .010, d[2] * .05])); K.append(np.full((len(q), 3), .02))
        S.setHolds(np.concatenate(I), np.concatenate(T), np.concatenate(K))
    S.run(2.2, each); S.setHolds([], np.zeros((0, 3)), np.zeros((0, 3))); S.S.damp = 10; S.run(1.0)
    save(name, **{f'{letter}{n}_{w}': smooth(S.at(q), 1) for n, p in enumerate(P) for q, w in zip(p, ('top', 'bot'))}, hem=k)


def stacks(): settle(PADS, 'stacks', 'p', 8, 52)
def pair(): settle([(.405, 1.700, -84, .175, .62, .41, .010, .0, 9), (.392, 1.020, 95, .165, .62, .41, .010, .0, 9)], 'pair', 'q', 21, 34)          # (two, slept on, for the pale sheet of the last weeks: GUESSED, no picture has that bed's head)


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


def pack():
    """made.bin, as cloth.bin is written (pack.py), and made.webp: the sheet's creases, a normal map of it laid flat; what its own points can carry of them goes into those"""
    import pack as Pk
    from wrinkle import over as carried
    Pk.head.clear(); Pk.body.clear(); q = load('over')['over'].astype(np.float64); C = np.load(os.path.join(HERE, 'build', 'creases.npz')); X0, X1, Z0, Z1, R_ = C['box']; T, x0, x1, z0, z1 = carried(C['height'], (X0, X1, Z0, Z1), R_, .34)
    px = .00175; W, Hh = int(round(LX / px)), int(round(LZ / px)); xx, zz = np.meshgrid(HEAD + (np.arange(W) + .5) * px, SIDE + (np.arange(Hh) + .5) * px); at = lambda m, x, z: cv2.remap(m, ((x - x0) / R_ - .5).astype(np.float32), ((z - z0) / R_ - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    t = 2.2 * at(T, xx, zz); step = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1)); line = HEAD + FOLD + .006 * np.sin(zz * 5.1 + 1) + .016 * (zz - 1.4)
    t = t + .0026 * (1 - step(xx, line - .002, line + .0025)) + .0009 * np.exp(-((xx - line + .004) / .004) ** 2)                                          # (double as far as that line: IMG_4522, IMG_4526)
    soft = cv2.GaussianBlur(t.astype(np.float32), (0, 0), .0075 / px); rest = (t - soft * .85) * 1.25; gy, gx = np.gradient(rest, px); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True)
    cv2.imwrite(os.path.join(Pk.OUT, 'made.webp'), np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 86])
    jj, ii = np.mgrid[0:q.shape[0], 0:q.shape[1]]; u, v = ii * H / px, jj * H / px; add = cv2.remap(soft, (u - .5).astype(np.float32), (v - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * .85; nn = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1)); nn /= np.linalg.norm(nn, axis=2, keepdims=True) + 1e-12
    Pk.put('over', q + nn * add[..., None]); Pk.head['over']['hem'] = int(round(TUCKS / H))
    for name in ('stacks', 'pair'):
        s = load(name)
        for k in sorted(s):
            if k != 'hem': Pk.put(k, s[k].astype(np.float64)); Pk.head[k]['hem'] = int(s['hem'])
    js = json.dumps(dict(step=Pk.STEP, sheets=Pk.head), separators=(',', ':')).encode(); z = zlib.compress(b''.join(Pk.body), 9)
    with open(os.path.join(Pk.OUT, 'made.bin'), 'wb') as f: f.write(b'CLTH' + struct.pack('<I', len(js)) + js + z)
    print('made.bin', os.path.getsize(os.path.join(Pk.OUT, 'made.bin')) // 1024, 'KB · made.webp', os.path.getsize(os.path.join(Pk.OUT, 'made.webp')) // 1024, 'KB')


if __name__ == '__main__':
    for name in [a for a in sys.argv[1:] if a in ('stacks', 'pair', 'over', 'creases', 'pack')]:
        t = time.time(); globals()[name](); print(name, f'{time.time() - t:.0f} s', flush=True)
