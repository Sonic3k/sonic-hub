"""What he saw out of his window, as one wide picture for each of three hours: ../../world/view-{sang,chieu,toi}.webp.

    HUB=<folder with his pictures and films, big/IMG_*.jpg and vid/IMG_*.MP4> python3 view.py

Nothing of it is drawn. Each picture is laid where its camera pointed (cams.json: found by matching what they show with each other — SIFT, RANSAC,
all frames of a film turned at once until every match agrees, about a tenth of a degree; the room's own frame, plan.js, by the pictures that show the
room and the city together):
  · noon, 22/11/2020: IMG_4540, from 8° left of … to 68° right of straight out; left of it the evening's IMG_4552 in noon's colours
  · dusk, 24/11/2020: IMG_4552, the evening with the piece of rainbow (−17° … 37°); right of it IMG_4540 in dusk's colours
  · night, 19/11/2020, all of it the evening he came: IMG_4524 (6° … 57°), and beside it, on both sides, his film of the same evening, IMG_4525 — those of its
    frames in which he held the telephone nearly still (46 of 441), one on the other, which shows as much as a photograph: the lit building site with its two
    cranes (−13° … −9° as one sees it from the door, and so it stands in IMG_4526 and IMG_4527, taken inside the room), the unfinished tower in the woods, the
    hills' lights, and on the right the second and the third tower of Avida Riala
  · all round these the wide film of 24/11, IMG_4564 (−56° … 80°): the hills, the unfinished tower in the woods, the third tower of Avida Riala,
    the car park under the window — averaged over its frames, and brought to each hour's colours by a small net that learns them where both
    the film and the hour's own picture show the same thing (no lamps by day: the film was made at dusk)
GUESSED: the leaves of the woods left of −16° (the film has them black: their light and dark is the film's, their leaves are pieces of the same wood in
IMG_4552, taken at the same height in the picture), the noon sky left of 14° (its clouds are IMG_4540's own, again), everything left of −56°; at night the lights left of −46° (the
film's own, from elsewhere in it), the dark of the woods, everything right of 79°."""
import json, os, subprocess, tempfile
import cv2, numpy as np
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__)); HUB = os.environ.get('HUB', '.'); OUT = os.path.join(HERE, '..', '..', 'world'); CAMS = json.load(open(os.path.join(HERE, 'cams.json'))); TMP = tempfile.mkdtemp()

# ── the picture: bearing across (degrees right of straight out of the window), height over the horizon up ─────────────────────────
A0, A1, E0, E1 = -66., 84., -54., 44.; W = 2520; PPD = W / (A1 - A0); H = int(round((E1 - E0) * PPD)); H -= H % 2
_a, _e = np.radians(A0 + (np.arange(W) + .5) / PPD), np.radians(E1 - (np.arange(H) + .5) / PPD); AZ, EL = [np.degrees(q).astype(np.float32) for q in np.meshgrid(_a, _e)]; az, el = AZ[0], EL[:, 0]
RAY = np.stack([np.sin(np.radians(AZ)) * np.cos(np.radians(EL)), np.sin(np.radians(EL)), -np.cos(np.radians(AZ)) * np.cos(np.radians(EL))], -1).astype(np.float32)
X = lambda a: int(round((a - A0) * PPD)); Y = lambda e: int(round((E1 - e) * PPD)); col = np.arange(W)
luma = lambda p: p @ np.array([.114, .587, .299], np.float32)
def step(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, m): return a * (1 - m[..., None]) + b * m[..., None]
def back(x, lo, hi): n = hi - lo; t = np.mod(x - lo, 2 * n); return lo + np.where(t < n, t, 2 * n - 1 - t).astype(int)       # to and fro between lo and hi
def rim(k, f): return np.clip(cv2.distanceTransform(np.pad(k, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1] / f, 0, 1)
def filled(p, k, n=3): _, i = nd.distance_transform_edt(~(nd.binary_erosion(k, iterations=n) if n else k), return_indices=True); return p[tuple(i)].astype(np.float32)


def melt(a, b, m, n=6):
    """b into a by m, wide patches slowly and fine detail quickly"""
    m = np.repeat(m[..., None], 3, 2).astype(np.float32); A, B, M = [a.astype(np.float32)], [b.astype(np.float32)], [m]
    for _ in range(n): A.append(cv2.pyrDown(A[-1])); B.append(cv2.pyrDown(B[-1])); M.append(cv2.pyrDown(M[-1]))
    o = A[-1] * (1 - M[-1]) + B[-1] * M[-1]
    for k in range(n - 1, -1, -1): s = (A[k].shape[1], A[k].shape[0]); o = cv2.pyrUp(o, dstsize=s) + (A[k] - cv2.pyrUp(A[k + 1], dstsize=s)) * (1 - M[k]) + (B[k] - cv2.pyrUp(B[k + 1], dstsize=s)) * M[k]
    return o


def lay(im, M, F, blur=0.):
    """a picture (its camera turned by M, its focal length F) on the wide one; where it is; how far from its edge"""
    M = np.array(M, np.float32).reshape(3, 3); h, w = im.shape[:2]; c = RAY @ M; z = np.maximum(c[..., 2], 1e-3); u, v = w / 2 + F * c[..., 0] / z, h / 2 + F * c[..., 1] / z; k = (c[..., 2] > .1) & (u > 4) & (u < w - 5) & (v > 4) & (v < h - 5)
    e = np.where(k, np.clip(np.minimum(np.minimum(u, w - u) / (w / 2), np.minimum(v, h - v) / (h / 2)), 0, 1), 0).astype(np.float32); im = cv2.GaussianBlur(im, (0, 0), blur) if blur else im
    return cv2.remap(im, u.astype(np.float32), v.astype(np.float32), cv2.INTER_CUBIC if F < 1300 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), k, e


def film(n):
    """the frames of a film that cams.json has, laid: [(number, picture, where, how far in, how sharp, its bearing)]"""
    C = CAMS['films'][n]; subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', f'{HUB}/vid/IMG_{n}.MP4', '-vf', 'fps=3', '-q:v', '2', f'{TMP}/{n}_%03d.jpg']); out = []
    for k, M in C['frames'].items(): im = cv2.imread(f'{TMP}/{n}_{int(k):03d}.jpg'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); s = np.percentile(np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), .8), cv2.CV_32F)), 99.5); out.append((int(k), *lay(im, M, C['focal']), s, np.degrees(np.arctan2(M[2], -M[8]))))
    return out


def stitched(F, every):
    """one picture of a film: a sharp frame every so many degrees"""
    P = []; a, top = min(q[5] for q in F), max(q[5] for q in F)
    while a <= top + every:
        c = [q for q in F if abs(q[5] - a) <= every * .6]; b = max(c, key=lambda q: q[4] - abs(q[5] - a) * .4) if c else None
        if b and not any(b[0] == p[0] for p in P): P.append(b)
        a += every
    return joined(P)


def joined(P):
    """pictures laid beside and over each other, in one exposure, each pixel from the one it lies deepest in"""
    n = len(P); A, B = [np.ones(n) * .3], [np.zeros(3)]
    for i in range(n):
        for j in range(i + 1, n):
            k = P[i][2] & P[j][2]
            if k.sum() < 20000: continue
            a, b = P[i][1][k].astype(np.float32), P[j][1][k].astype(np.float32); ok = (a.max(1) < 235) & (b.max(1) < 235) & (a.min(1) > 6) & (b.min(1) > 6)
            if ok.sum() < 4000: continue
            w = np.sqrt(ok.sum()) / 300; e = np.zeros(n); e[i], e[j] = w, -w; A.append(e); B.append(np.median(np.log((b[ok] + 1) / (a[ok] + 1)), axis=0) * w)
    G = np.exp(np.linalg.lstsq(np.array(A), np.array(B), rcond=None)[0]); best = np.argmax(np.stack([p[3] for p in P]), 0); out = None
    for i in sorted(range(n), key=lambda i: -P[i][3].sum()):
        p = filled(np.clip(P[i][1].astype(np.float32) * G[i], 0, 255), P[i][2], 0)
        if out is None: out, have = p, P[i][2].copy(); continue
        out = melt(out, p, cv2.GaussianBlur(((best == i) | (P[i][2] & ~have)).astype(np.float32), (0, 0), 2.5), 5); have |= P[i][2]
    return np.clip(out, 0, 255), have


def averaged(F, ref, k0):
    """the still parts of a film over all its frames, each laid exactly on `ref`: finer tones than any one frame has"""
    S, N = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32); rg = cv2.cvtColor(ref.astype(np.uint8), cv2.COLOR_BGR2GRAY)
    for _, p, k, e, _, _ in F:
        g = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY); A, B = [], []
        for y in range(40, H - 200, 130):
            for x in range(40, W - 200, 130):
                if not k[y - 20:y + 148:12, x - 20:x + 148:12].all() or not k0[y:y + 128:12, x:x + 128:12].all() or g[y:y + 128, x:x + 128].std() < 5: continue
                _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(rg[y - 12:y + 140, x - 12:x + 140], g[y:y + 128, x:x + 128], cv2.TM_CCOEFF_NORMED))
                if v > .75 and 0 < l[0] < 24 and 0 < l[1] < 24: A.append((x + 64, y + 64)); B.append((x + 52 + l[0], y + 52 + l[1]))
        if len(A) > 5:
            T, _ = cv2.estimateAffine2D(np.array(A, np.float32), np.array(B, np.float32), ransacReprojThreshold=2.)
            if T is not None and abs(T[0, 0] - 1) < .02: p = cv2.warpAffine(p, T, (W, H), borderMode=cv2.BORDER_REPLICATE); e = cv2.warpAffine(e, T, (W, H)); k = cv2.warpAffine(k.astype(np.uint8), T, (W, H), flags=cv2.INTER_NEAREST) > 0
        p = p.astype(np.float32); ok = k & k0 & (ref.max(2) < 225) & (ref.min(2) > 4)
        if ok.sum() < 8000: continue
        w = np.clip(e * 3, 0, 1) * k; S += p * np.exp(np.median(np.log((ref[ok][::7] + 1) / (p[ok][::7] + 1)), axis=0)) * w[..., None]; N += w
    return np.where(N[..., None] > .05, S / np.maximum(N, .05)[..., None], ref).astype(np.float32), N


def still(n):
    """the frames of a film in which the telephone was held nearly still (cams.json: `still`, a set for each way it looked: degrees it turned from this frame to the next, how it
    was turned), one on the other: [(number, picture, where, how far in)]"""
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', f'{HUB}/vid/IMG_{n}.MP4', '-q:v', '2', f'{TMP}/{n}s_%03d.jpg']); out = []
    for i, q in enumerate(CAMS['films'][n]['still']):
        S, N, E = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
        for k, (v, *M) in q.items(): p, there, e = lay(cv2.imread(f'{TMP}/{n}s_{int(k):03d}.jpg').astype(np.float32), M, CAMS['films'][n]['focal']); w = there / (v * v + .003); S += p * w[..., None]; N += w; E = np.maximum(E, e)
        out.append((i, S / np.maximum(N, 1e-6)[..., None], N > .5 * N.max(), E))
    return out


def moved(p, table):
    """a picture put right by what was measured: at these bearings its things lie so many degrees too far to the right, and too high"""
    a, r, u = np.array(table, np.float32).T; r, u = np.interp(az, a, r), np.interp(az, a, u); x = np.tile((col + r * PPD).astype(np.float32), (H, 1)); y = (np.arange(H, dtype=np.float32)[:, None] - (u * PPD)[None]).astype(np.float32)
    return cv2.remap(p, x, y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


# ── one hour's colours from another's ──────────────────────────────────────────────────────────────────────────────────
def look(p): a = np.sqrt(np.clip(p, 0, 255) / 255); return np.concatenate([a, cv2.GaussianBlur(a, (0, 0), 5), cv2.GaussianBlur(a, (0, 0), 22), EL[..., None] / 30], 2)


def recoloured(src, dst, both, upto):
    """src as dst's hour would have it: taught where both show the same, used up to a height"""
    from sklearn.neural_network import MLPRegressor
    from sklearn.preprocessing import StandardScaler
    i = np.flatnonzero(both); i = np.random.default_rng(0).choice(i, min(60000, len(i)), replace=False); x = look(cv2.GaussianBlur(src, (0, 0), 1.4)).reshape(-1, 10)[i]; y = np.sqrt(np.clip(cv2.GaussianBlur(dst, (0, 0), 1.4), 0, 255) / 255).reshape(-1, 3)[i]
    sc = StandardScaler().fit(x); net = MLPRegressor(hidden_layer_sizes=(28, 28), activation='tanh', alpha=2e-2, max_iter=60, early_stopping=True, random_state=0, learning_rate_init=3e-3).fit(sc.transform(x), y); f = look(src).reshape(-1, 10); o = np.zeros((H * W, 3), np.float32); j = np.flatnonzero(EL < upto)
    for s in range(0, len(j), 400000): o[j[s:s + 400000]] = net.predict(sc.transform(f[j[s:s + 400000]]))
    return np.clip(o.reshape(H, W, 3), 0, 1) ** 2 * 255


def foliage(sharp, seed=0, P=58, every=26):
    """a wood grown out of pieces of the wood in a sharp picture: each from the same height in it, so from the same distance"""
    R = np.random.default_rng(seed); s = sharp.astype(np.float32); b = cv2.GaussianBlur(s, (0, 0), 1.5); tree = (b[..., 1] > b[..., 2] * 1.02) & (b[..., 1] > b[..., 0] * 1.04) & (luma(b) < 92) & (AZ > -15.6) & (AZ < 9) & (EL < -7) & (EL > -35.2)
    ys, xs = np.where(cv2.boxFilter(tree.astype(np.float32), -1, (P, P)) > .93); h = P // 2; g = np.arange(-h, h); gx, gy = np.meshgrid(g, g); w = (np.exp(-((np.abs(gx) / h) ** 2.4 + (np.abs(gy) / h) ** 2.4) * 2.2) ** 5 * (np.hypot(gx, gy) < h * 1.15)).astype(np.float32)[..., None]
    O, N = np.zeros((H + 2 * P, W + 2 * P, 3), np.float32), np.full((H + 2 * P, W + 2 * P, 1), 1e-9, np.float32)
    for cy in range(Y(-4.5), H, every):
        for cx in range(0, W + every, every):
            y, x = int(cy + R.integers(-9, 10)), int(cx + R.integers(-9, 10)); e = np.clip(E1 - y / PPD, -33., -8.5) if E1 - y / PPD > -35 else R.uniform(-33, -25); r = 1.6
            while np.searchsorted(ys, Y(e - r)) - np.searchsorted(ys, Y(e + r)) <= 40: r *= 1.5
            i = R.integers(np.searchsorted(ys, Y(e + r)), np.searchsorted(ys, Y(e - r))); t = s[ys[i] - h:ys[i] + h, xs[i] - h:xs[i] + h]; y0, x0 = y - h + P, x - h + P
            if t.shape != (P, P, 3): continue
            if R.random() < .5: t = t[:, ::-1]
            if y0 < 0 or x0 < 0 or y0 + P > O.shape[0] or x0 + P > O.shape[1]: continue
            O[y0:y0 + P, x0:x0 + P] += t * w; N[y0:y0 + P, x0:x0 + P] += w
    return (O / N)[P:-P, P:-P]


if __name__ == '__main__':
    ph = {n: lay(cv2.imread(f'{HUB}/big/IMG_{n}.jpg'), CAMS['photos'][n], CAMS['focal'], .55) for n in ('4540', '4552', '4524')}; K = {n: q[1] for n, q in ph.items()}; P = {n: filled(q[0], q[1]) for n, q in ph.items()}; D = {n: rim(q[1], 1.4 * PPD) for n, q in ph.items()}; noon, dusk, night = P['4540'], P['4552'], P['4524']
    F = film('4564'); B, kB = stitched(F, 9); B, n = averaged(F, B, kB); kB = kB & (n > .3); B = filled(B, kB, 8)
    # (against the photographs and the night's film it lies a little off, more the farther left; its lamps are out)
    slip = ((-66, -.85, .24), (-38, -.83, .24), (-31, -.75, .24), (-26, -.65, .18), (-17, -.54, .12), (-13, -.48, .06), (-7, -.45, .03), (2, -.36, .03), (8, -.26, 0), (14, -.1, -.03), (20, .03, 0), (30, .06, .03), (38, .18, .06), (46, .3, .06), (54, .4, .03), (62, .47, .03), (84, .5, .03))
    B, kB = moved(B, slip), moved(kB.astype(np.float32), slip) > .5; lum = luma(B); lamps = (lum - cv2.medianBlur(np.clip(lum, 0, 255).astype(np.uint8), 15).astype(np.float32) > np.maximum(9, lum * .16)) & (AZ < -12) & (EL < 6)
    n = cv2.connectedComponentsWithStats(cv2.dilate(lamps.astype(np.uint8), np.ones((3, 3)))); lamps = np.isin(n[1], 1 + np.flatnonzero(n[2][1:, 4] < 170)); B = cv2.inpaint(np.clip(B, 0, 255).astype(np.uint8), cv2.dilate(lamps.astype(np.uint8), np.ones((5, 5))), 4, cv2.INPAINT_TELEA).astype(np.float32); print('the wide film laid')

    wide = np.where(col < X(-51.8), back(col, X(-51.8), X(-40.2)), col); beside = lambda d: np.clip(col + int(round(d * PPD)), 0, W - 1)      # (left of what the film has: itself, to and fro; itself, from so many degrees beside)

    # ── the land by day: the film in noon's and in dusk's colours, each of the two pictures in the other's ──
    land = EL < -1.2; BN = recoloured(B, noon, K['4540'] & kB & land & (EL > -44), 14); BD = recoloured(B, dusk, K['4552'] & kB & land & (EL > -36), 14); two = K['4540'] & K['4552'] & land & (EL > -37); DN = recoloured(dusk, noon, two, 14); ND = recoloured(noon, dusk, two, 21)
    gy = cv2.GaussianBlur(luma(B), (9, 1), 3); ln = np.full(W, np.nan)                       # the hills' line, off the film left of −15°, off the pictures right of it
    for x in range(X(-58), X(40)): a, b = Y(6.5), Y(.2); c = cv2.GaussianBlur(gy[a - 14:b + 14, x:x + 1], (1, 9), 2)[:, 0]; ln[x] = E1 - (a + np.argmax((c[4:-24] - c[24:-4])[:b - a])) / PPD
    ok = ~np.isnan(ln); ln = cv2.GaussianBlur(np.interp(col, col[ok], nd.median_filter(ln[ok], 61))[None].astype(np.float32), (0, 0), 6)[0]; hill = np.where(col < X(-15), ln, np.interp(az, [-15, -13, -9, -5, -2, 2, 6, 10, 14, 90], [2.0, 2.3, 2.5, 2.1, 1.65, 1.42, 1.3, 1.1, .95, .95])); hill = cv2.GaussianBlur(hill[None].astype(np.float32), (0, 0), 4)[0]
    near = np.maximum(np.maximum(1 - step(AZ, -15, -13), step(-EL, 34.6, 36.2) * (1 - step(AZ, 8, 10))), step(AZ, 65, 67)); soft = lambda p, a: luma(p)[..., None] * (1 - a) + p * a

    def haze(p, ref):
        """far land on the left as light and as hazy as the sharp picture has it at the same height"""
        y = np.arange(Y(8), Y(-13)); a = p[:, X(-52):X(-17)]; hl = (EL < hill[None] - .25)[:, X(-52):X(-17)]; g = [i for i, q in enumerate(y) if hl[q].sum() > 60]; sm = lambda q: cv2.GaussianBlur(np.asarray(q, np.float32), (1, 61), 13); fit = lambda f: sm(np.stack([np.interp(np.arange(len(y)), g, [f(a[y[i]][hl[y[i]]][:, c]) for i in g]) for c in range(3)], 1))
        b = ref[np.maximum(y, Y(1.35))][:, X(-15.5):X(-1)]; ma, sa, mb, sb = fit(np.mean), fit(np.std), sm(b.mean(1)), sm(b.std(1)); t = (p[y] - ma[:, None]) * np.clip(sb / (sa + 1), .7, 1.4)[:, None] + mb[:, None]; o = p.copy(); o[y] = mix(p[y], np.clip(t, 0, 255), step(el[y], -12.5, -7)[:, None] * np.ones(W)[None] * .92); return o

    def wood(p, sharp, lum):
        """the woods beside and under the sharp picture: where they are and how they rise and fall from the film, their green and their leaves from the picture"""
        s = foliage(sharp); ls = luma(s); mean = cv2.GaussianBlur(np.median(s[:, X(-50):X(8)], axis=1).astype(np.float32).reshape(H, -1), (1, 161), 40); L = cv2.GaussianBlur(luma(p), (0, 0), 2.5); m = cv2.GaussianBlur(((1 - step(L, 48, 76)) * step(-EL, 5, 8.5) * near).astype(np.float32), (0, 0), 1.2)
        k = np.clip((L + 7) / (cv2.GaussianBlur(L, (0, 0), 46) + 7), .45, 1.9); return mix(p, s / (cv2.GaussianBlur(ls, (0, 0), 30) + 3)[..., None] * luma(mean)[:, None, None] * (k ** 1.15 * lum)[..., None], m)

    def ground(left, mid, right, far, at, leaves):
        s = np.maximum(step(AZ + np.maximum(-EL - 33, 0) * .55, *at), step(-EL, 34.4, 35.8) * step(AZ, 9.2, 11.5)); m = melt(left, mid, step(AZ, -16.4, -13.8) * np.where(EL < -20, step(D['4552'], .15, 1), 1)); m = melt(m, right, s * np.where(EL < -30, step(D['4540'], .15, 1), 1)); m = melt(m, far, step(AZ, 64.6, 66.2), 4)
        t = melt(m[:, beside(22)], m[:, beside(11)], step(AZ, -62.6, -61.2), 4); m = melt(m[:, wide], t, step(-EL, .2, 1.8) * (1 - step(AZ, -52, -50.6)), 4)      # (the hills to and fro, the houses and the woods from beside)
        return mix(m, leaves, step(-AZ, 49, 53) * step(-EL, 16, 19))
    GN = ground(wood(haze(soft(BN, .85) * 1.12, DN), DN, 1.05), DN, noon, soft(BN, .8) * 1.05, (13.2, 16.2), foliage(DN, 5)); GD = ground(wood(haze(soft(BD, .9) * 1.02, dusk), dusk, 1.), dusk, ND, soft(BD, .85), (33.2, 36.0), foliage(dusk, 5) * .95)
    hill = hill[wide]; under = step(-(EL - hill[None]), -.14, .14); print('the land by day')

    # ── the noon sky: the picture's own from 14° on; its clouds once more to the left, the plain blue overhead ──
    es = np.arange(1, 20, 1.); blue = np.stack([np.interp(el[::-1], es, [np.percentile(noon[Y(e + .5):Y(e - .5), X(16):X(41)][..., c], (62, 22, 14)[c]) for e in es])[::-1] for c in range(3)], 1); blue = cv2.GaussianBlur(blue.astype(np.float32)[:, None], (1, 151), 40)[:, 0]; blue = mix(blue, np.array([146, 86, 34], np.float32), step(el, 15, 44)); SN = np.repeat(blue[:, None], W, 1).astype(np.float32)
    cut = (slice(Y(18.9), Y(.95)), slice(X(15.5), X(41.5))); rel = noon[cut] - SN[cut]; rel[Y(4.55) - Y(.95):, X(23.2) - X(15.5):X(26.4) - X(15.5)] = 0; rel[Y(1.95) - Y(.95):] *= .15; rel = np.where(np.abs(rel).max(2, keepdims=True) < 5, rel * .4, rel)
    for a0, size, turned, lift in ((-8.5, .9, 1, .4), (-47., 1.45, 0, 1.), (-69, .85, 1, 0), (64, .85, 1, 0)):
        h, w = rel.shape[:2]; r = cv2.resize(rel[:, ::-1] if turned else rel, (int(w * size), int(h * size)), interpolation=cv2.INTER_AREA); h, w = r.shape[:2]; u, v = np.arange(w), np.arange(h)[::-1]; m = np.minimum(step(u, 0, w * .10), 1 - step(u, w * .9, w - 1))[None] * (1 - step(v, h * .86, h - 1))[:, None]; y1 = Y(.95 + lift); q = SN[y1 - h:y1]; xs = u + X(a0); ok = (xs >= 0) & (xs < W); al = (np.clip(np.abs(r).max(2) / 46, 0, 1) * m)[:, ok][..., None]; q[:, xs[ok]] = q[:, xs[ok]] * (1 - al) + (np.repeat(blue[y1 - h:y1][:, None], ok.sum(), 1) + r[:, ok]) * al
    hz = np.exp(-np.maximum(EL - hill[None], 0) / 2.4)[..., None] * .16; SN = SN * (1 - hz) + np.array([214, 190, 158], np.float32) * hz; SN = melt(SN, noon, step(AZ, 14.5, 19) * step(D['4540'], .1, 1) * (1 - step(EL, 16.6, 18.8) * step(AZ, 36, 40)) * (EL > 0), 7)

    # ── the dusk sky: the picture's own from −16° to 36°; beside it the film's clouds in its tones (without the crane's lamps, the towers) ──
    sky = lambda a0, a1, e0, e1: (AZ > a0) & (AZ < a1) & (EL > e0) & (EL < e1); lamp = luma(B) - luma(cv2.medianBlur(B.astype(np.uint8), 51).astype(np.float32)); C = cv2.inpaint(np.clip(B, 0, 255).astype(np.uint8), cv2.dilate(((lamp > 14) & sky(50, 64, 9, 30)).astype(np.uint8), np.ones((17, 17))), 5, cv2.INPAINT_TELEA).astype(np.float32)
    C = melt(C, C[:, np.where(col > X(38.5), back(col, X(12), X(38.5)), col)], np.maximum(step(AZ, 38.5, 41.5) * (1 - step(EL, 13, 17)), step(AZ, 74, 77))); C = C[:, np.where(col < X(-52.5), back(col, X(-52.5), X(-16)), col)]

    def toned(a0, a1, r0, r1):
        """the film's sky with the picture's middle tone and spread, height by height"""
        o, w, hs = np.zeros_like(C), np.zeros((H, 1, 1), np.float32), np.arange(1.5, 44, 3.)
        for e in hs:
            ee = min(e, 26.); t, v = C[sky(a0, a1, max(e - 2.5, .8), e + 2.5)], dusk[sky(r0, r1, max(ee - 2.5, 1.2), ee + 2.5)]; u = np.clip(1 - np.abs(el - e) / 3., 0, 1); u = np.where((e == hs[0]) & (el < e) | (e == hs[-1]) & (el > e), 1, u)[:, None, None]
            o += np.stack([(C[..., c] - np.median(t[:, c])) * np.clip(np.std(v[:, c]) / max(np.std(t[:, c]), 1), .5, 1.5) + np.median(v[:, c]) for c in range(3)], -1) * u; w += u
        return o / w
    SD = melt(melt(toned(-52, -14, -15, 8), toned(14, 40, 14, 35), step(AZ, 8, 26), 7), dusk, step(D['4552'], .1, 1) * (EL > .5), 7); print('the skies by day')

    # ── night: the photograph, and on both sides of it the film of the same evening in the photograph's tones ──
    c = cv2.GaussianBlur(np.median(night[Y(18.5):Y(1.0), X(10):X(24)], axis=1).astype(np.float32), (1, 61), 14); ST = np.repeat(np.stack([np.interp(np.arange(H), np.arange(Y(18.5), Y(1.0)), c[:, q]) for q in range(3)], 1)[:, None], W, 1).astype(np.float32); ST += cv2.resize(np.random.default_rng(1).normal(0, 1, (H // 2, W // 2, 1)).astype(np.float32), (W, H))[..., None] * .9
    ST = melt(ST, night, step(D['4524'], .1, 1) * step(AZ, 6, 12) * (EL > 0)); kT = K['4524']; P = still('4525'); (T1, k1), (T2, k2) = joined(P[:3]), joined(P[3:]); crisp = lambda p: np.clip(p + (p - cv2.GaussianBlur(p, (0, 0), 1.1)) * .5, 0, 255).astype(np.float32)
    T0 = T1; T1 = T0[:, beside(49.3)]
    for d, a0 in ((38.8, -62.3), (6.4, -51.8), (0, -45.6)): T1 = melt(T1, T0[:, beside(d)], step(AZ, a0, a0 + .9), 4)                            # (left of the film: its own lights again)
    k1 = np.where(AZ < -45.4, EL > -8.3, k1); q = T2[:, np.where(col > X(79.3), back(col, X(72.5), X(79.3)), col)]; T2 = mix(q, cv2.GaussianBlur(q, (0, 0), 16) * .35, step(AZ, 78.9, 80.2)); k2 = k2 | (AZ > 79)
    g = np.array([1.04, .93, 1.], np.float32); T1 = crisp(np.interp(T1 * (g + (1 - g) * (luma(T1)[..., None] / 255) ** 2), (0, 6, 9, 12, 16, 22, 30, 45, 70, 105, 150, 200, 235, 255), (0, .8, 3, 8, 15, 23, 34, 50, 70, 90, 120, 168, 215, 250)))              # (read off where both show the same)
    T2 = crisp(np.interp(T2, (0, 5, 8, 11, 15, 20, 28, 40, 60, 90, 130, 180, 220, 255), (0, 1.2, 4.5, 11, 17, 26, 35, 50, 74, 92, 112, 150, 196, 242))); e1, e2 = rim(k1, 1.6 * PPD), rim(k2, 1.6 * PPD)
    dark = (foliage(dusk, 3) * np.array([.085, .075, .06], np.float32) * 1.6 + np.array([5, 3, 2.5], np.float32)) * (.55 * step(-EL, 1, 10))[..., None]
    G = melt(dark, T1, step(e1, .05, 1)); G = melt(G, night, step(D['4524'], .1, 1) * step(AZ + np.maximum(-EL - 20, 0) * .12, 6.2, 8.2)); G = np.maximum(melt(G, T2, step(e2, .1, .8) * step(AZ, 57.0, 57.7), 3), dark); print('the night')

    # ── together; what stands up into the sky over it: the towers and cranes of IMG_4540 by how little blue they have, the third tower by its outline ──
    up = cv2.GaussianBlur((np.clip((52 - noon[..., 0] + noon[..., 2]) / 26 + .5, 0, 1) * step(AZ, 42.2, 43.0) * (EL > -.5) * np.clip(rim(K['4540'], .5 * PPD) * 1.2, 0, 1)).astype(np.float32), (0, 0), .6); third = np.zeros((H, W), np.uint8)
    cv2.fillPoly(third, [np.array([[(a - A0) * PPD * 8, (E1 - e) * PPD * 8] for a, e in ((67.2, -4), (67.2, 5.55), (69.0, 5.6), (69.0, 6.3), (71.4, 6.4), (78.2, 6.05), (78.25, 5.35), (78.65, 5.3), (78.65, -4))]).round().astype(np.int32)], 255, cv2.LINE_AA, shift=3); third = cv2.GaussianBlur(third.astype(np.float32) / 255, (0, 0), .7) * (EL > .1)
    for h, S, L in (('sang', SN, GN), ('chieu', SD, GD), ('toi', ST, G)):
        if h != 'toi': n = int(.7 * PPD); L = mix(L, np.vstack([L[n:], L[-n:]]), step(EL - hill[None], -.8, -.5) * (1 - step(AZ, -17, -14)))                     # (no light rim where the hills meet the film's sky)
        o = mix(S, L, under)
        if h == 'toi': o = mix(o, night, step(rim(kT, 1.4 * PPD), 0, .4) * step(AZ, 40, 41.5) * (1 - step(AZ, 57.0, 57.6) * (EL < 9)) * (EL > .2)); o = mix(o, T2, step(e2, .1, .8) * step(AZ, 57.0, 57.6) * (1 - step(AZ, 78.4, 78.7)) * (EL > .2) * (EL < 9) * step(cv2.GaussianBlur(cv2.morphologyEx(luma(T2), cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), .7), 24, 42))
        else: o = mix(o, noon if h == 'sang' else ND, up)
        if h != 'toi': o = mix(o, {'sang': BN * 1.03, 'chieu': BD}[h], third)
        o = o.astype(np.float32)
        if h != 'toi': o = mix(o, o + (o - cv2.GaussianBlur(o, (0, 0), 2.2)) * .9, np.clip(1 - step(AZ, -17, -14) + step(AZ, 65, 67), 0, 1) * (EL < hill[None] + .4) * (1 - step(-EL, 12, 20) * (AZ < -45)))      # (the film is softer than the pictures)
        f = os.path.join(OUT, f'view-{h}.webp'); cv2.imwrite(f, np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 84]); print(h, os.path.getsize(f) // 1024, 'KB')
