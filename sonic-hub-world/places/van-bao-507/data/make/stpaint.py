"""the stair's paints: the pictures laid straight by stpics.py with the light taken out of them and their colours set, and a few that repeat, sewn together out of pieces of the same frames (→ tex/*.webp)
python3 stpaint.py [name …]"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
import block32 as B; from stpics import lin, srgb, CAM, sample, W as PW; from see import vframe
TEX = '/home/claude/vb/make/tex/'; lum = lambda a: a @ np.array([.30, .59, .11])
def blurm(a, m, s):
    """a wide blur that reads only where m is set"""
    k = max(1, int(s / 6)); d = lambda x: cv2.resize(x.astype(np.float32), None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA); f = lambda x: cv2.GaussianBlur(x, (0, 0), s / k, borderType=cv2.BORDER_REFLECT); n = f(d(a * (m[..., None] if a.ndim == 3 else m))); w = f(d(m)) + 1e-5; r = n / (w[..., None] if a.ndim == 3 else w); return cv2.resize(r, m.shape[::-1], interpolation=cv2.INTER_CUBIC)
def fill(a, m):
    """what nobody saw takes on what lies nearest, the farther the softer"""
    P = [(a * m[..., None], m.astype(np.float32))]
    while min(P[-1][1].shape) > 3: x, w = P[-1]; h = (max(1, w.shape[1] // 2), max(1, w.shape[0] // 2)); w2 = cv2.resize(w, h, interpolation=cv2.INTER_AREA); P.append((cv2.resize(x.astype(np.float32), h, interpolation=cv2.INTER_AREA), w2))
    x, w = P[-1]; mean = x.reshape(-1, 3).sum(0) / max(1e-6, w.sum()); o = np.where((w > 1e-3)[..., None], x / np.maximum(w, 1e-3)[..., None], mean)
    for x, w in P[-2::-1]: u = cv2.resize(o.astype(np.float32), w.shape[::-1], interpolation=cv2.INTER_LINEAR); k = np.clip(w, 0, 1)[..., None]; o = np.where(k > 1e-4, x / np.maximum(w, 1e-4)[..., None], 0) * k + u * (1 - k)
    return o
def grain(shape, ppm, seed, amp=.05):
    g = np.random.default_rng(seed); o = np.zeros(shape, np.float32)
    for s, k in ((.0022, .5), (.006, .35), (.02, .25)): n = cv2.GaussianBlur(g.normal(0, 1, shape).astype(np.float32), (0, 0), max(.6, s * ppm)); o += n / n.std() * k
    return np.exp(o * amp)[..., None]
def flat(c, m, ppm, sig, keep, tgt, hi=None, chroma=.25):
    """the light out: its slow changes in brightness but for `keep` of them, in hue but for 1 - chroma; then the middle (or the hi-th percentile) set to tgt, linear"""
    L = np.log(np.maximum(c, 1e-4)); Y = lum(L); b = blurm(Y, m, sig * ppm); bc = blurm(L - Y[..., None], m, sig * 2 * ppm); mid = np.median(b[m]); mc = np.median(bc[m], 0); a = np.exp(L - ((b - mid) * (1 - keep))[..., None] - (bc - mc) * chroma); y = lum(a); s = m & (np.abs(y - np.percentile(y[m], hi)) < .08 * y[m].std() + 1e-4) if hi else m; return a * (np.array(tgt) / np.median(a[s], 0))
BY = '/home/claude/vb/make/pic/stby.json'
def tint(n, q=88):
    """the picture as made, times what the film says of its brightness and hue (strefit.py → pic/stby.json)"""
    import os; by = json.load(open(BY)) if os.path.exists(BY) else {}; a = lin(cv2.imread(f'pic/m_{n}.png')[..., ::-1] / 255.) * np.array(by.get(n, (1, 1, 1))); im = (srgb(np.clip(a, 0, 1)) * 255).round().astype(np.uint8); cv2.imwrite(TEX + n + '.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, q]); return np.median(a.reshape(-1, 3), 0)
def save(n, a, q=88):
    im = (srgb(np.clip(a, 0, 1)) * 255).round().astype(np.uint8); cv2.imwrite(f'pic/m_{n}.png', im[..., ::-1]); tint(n, q); import os; print('%-9s %s %d KB, middle %s' % (n, im.shape, os.path.getsize(TEX + n + '.webp') // 1024, np.median(a.reshape(-1, 3), 0).round(3)), flush=True)
# one-off pictures: how wide a change counts as light (m), how much of it stays, the colour in its middle (linear, in even light), at which brightness that is read
ONE = dict(stw=(.55, .22, (.44, .215, .050), None), stm=(.7, .30, (.68, .635, .565), 62), stu=(.6, .15, (.42, .245, .095), None), stl=(.7, .30, (.43, .355, .265), None), ste=(.7, .35, (.61, .575, .525), None), stp=(.6, .25, (.40, .205, .070), None), bal=(.55, .45, (.60, .55, .485), None), stq=(.8, .55, (.36, .285, .215), None), stw4=(.6, .4, (.42, .345, .270), None), stm4=(.7, .4, (.62, .59, .545), None), bali=(.5, .5, (.60, .55, .45), None), stme=(.5, .6, (.60, .54, .46), 62), stwe=(.5, .6, (.58, .52, .44), 62),
           stl4=(.45, .15, (.40, .33, .255), None), ste4=(.45, .12, (.54, .50, .445), None), stl3=(.45, .15, (.42, .345, .25), None), ste3=(.45, .12, (.54, .485, .41), None))
def one(n):
    im = cv2.imread(f'pic/st_{n}.png')[..., ::-1]; m = ~np.load(f'pic/st_{n}_hole.npy'); sig, keep, tgt, hi = ONE[n]; ppm = PW[n][5]
    if n == 'stw4': m[:, :int(.62 * ppm)] = False
    if n == 'stm4': m[:, int(4.25 * ppm):] = False; m[:, :int(.75 * ppm)] = False
    m = cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; c = lin(im / 255.); a = flat(c, m, ppm, sig, keep, tgt, hi); o = fill(a, m)
    if n in ('stl4', 'ste4', 'stl3', 'ste3'): d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) / ppm; far = cv2.GaussianBlur(fill(a, d > .05).astype(np.float32), (0, 0), .12 * ppm); d = np.clip(d / .11, 0, 1)[..., None]; d = d * d * (3 - 2 * d); o = o * d + far * (1 - d)   # its rim goes over softly into what nobody filmed
    g = grain(m.shape, ppm, len(n) * 7 + ord(n[2]), .045); soft = cv2.GaussianBlur((~m).astype(np.float32), (0, 0), 6)[..., None]; save(n, o * g ** (1 + soft))
def quilt(src, w, h, p, seed, ov=.28, tries=60):
    """a picture that repeats, sewn from pieces p pixels wide of the pictures in src: each laid where its rim fits what lies there best, cut along the line of least difference"""
    g = np.random.default_rng(seed); v = int(p * ov); s = p - v; nx, ny = int(np.ceil(w / s)), int(np.ceil(h / s)); O = np.zeros((ny * s, nx * s, 3), np.float32); D = np.zeros(O.shape[:2], bool); roll = lambda A, x, y: np.roll(A, (-y, -x), (0, 1))[:p, :p]
    def cut(E):                                                                     # a seam from top to bottom through the squares of difference
        C = E.copy()
        for i in range(1, len(C)): q = np.pad(C[i - 1], 1, constant_values=1e9); C[i] += np.minimum(np.minimum(q[:-2], q[1:-1]), q[2:])
        j = int(C[-1].argmin()); S = [j]
        for i in range(len(C) - 2, -1, -1): a = max(0, j - 1); j = a + int(C[i, a:j + 2].argmin()); S.append(j)
        return np.array(S[::-1])
    for iy in range(ny):
        for ix in range(nx):
            x, y = ix * s, iy * s; have, dm = roll(O, x, y), roll(D, x, y); best = None
            for _ in range(tries):
                a = src[g.integers(len(src))]; i, j = g.integers(0, a.shape[0] - p + 1), g.integers(0, a.shape[1] - p + 1); q = a[i:i + p, j:j + p]; q = q[:, ::-1] if g.random() < .5 else q; e = (((np.sqrt(q) - np.sqrt(have)) ** 2).sum(2) * dm).sum() / max(1, dm.sum())
                if best is None or e < best[0]: best = (e, q)
            q = best[1]; M = np.ones((p, p), np.float32); E = ((np.sqrt(q) - np.sqrt(have)) ** 2).sum(2)
            if dm[:, :v].mean() > .5: c = cut(E[:, :v]); M *= np.arange(p)[None] >= c[:, None]
            if dm[:, -v:].mean() > .5: c = cut(E[:, -v:][:, ::-1]); M *= (p - 1 - np.arange(p))[None] >= c[:, None]
            if dm[:v].mean() > .5: c = cut(E[:v].T); M *= np.arange(p)[:, None] >= c[None]
            if dm[-v:].mean() > .5: c = cut(E[-v:][::-1].T); M *= (p - 1 - np.arange(p))[:, None] >= c[None]
            M = np.where(dm, M, 1.); M = np.where(dm, cv2.GaussianBlur(M, (0, 0), 1.6), 1.)[..., None]; r = have * (1 - M) + q * M; yy, xx = (np.arange(p) + y) % O.shape[0], (np.arange(p) + x) % O.shape[1]; O[np.ix_(yy, xx)] = r; D[np.ix_(yy, xx)] = True
    return cv2.resize(O, (w, h), interpolation=cv2.INTER_AREA)
def lift(t, o, u, v, w, h, ppm):
    """a piece of a plane seen by frame t: from corner o along u, down along v"""
    a, b = np.meshgrid((np.arange(int(w * ppm)) + .5) / ppm, (np.arange(int(h * ppm)) + .5) / ppm); X = np.asarray(o, float) + a[..., None] * np.asarray(u, float) + b[..., None] * np.asarray(v, float); n = np.cross(np.asarray(v, float), np.asarray(u, float)); n = n / np.linalg.norm(n)
    class Free: hit = staticmethod(lambda o_, d: np.full(len(d), 1e9))
    c, g = sample(t, X, n, Free); c = c if (g > 0).any() else sample(t, X, -n, Free)[0]; return c
def cropq(t, q, w, h):
    im = lin(vframe(3110, t).astype(np.float32) / 255).astype(np.float32); return np.maximum(cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32(q), np.float32([[0, 0], [w, 0], [w, h], [0, h]])), (w, h), flags=cv2.INTER_CUBIC), 1e-4)
rgb = lambda c: c[..., ::-1].astype(np.float32)
def evened(c, ppm, sig, keep, tgt, chroma=.6): return flat(np.maximum(c, 1e-4), np.ones(c.shape[:2], bool), ppm, sig, keep, tgt, None, chroma)
def pic(n): return lin(cv2.imread(f'pic/st_{n}.png')[..., ::-1] / 255.).astype(np.float32), ~np.load(f'pic/st_{n}_hole.npy'), PW[n][5]
def big(a, k): return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).clip(.004)
def blotch(h, w, seed, amp, cells=(3, 7, 15)):
    """soft patches that repeat over the picture's rim"""
    g = np.random.default_rng(seed); o = np.zeros((h, w), np.float32)
    for i, c in enumerate(cells): r = g.normal(0, 1, (c, max(2, round(c * w / h)))).astype(np.float32); r = np.pad(r, 2, mode='wrap'); n = cv2.resize(r, None, fx=w / (r.shape[1] - 4), fy=h / (r.shape[0] - 4), interpolation=cv2.INTER_CUBIC); q = (n.shape[0] - h) // 2; v = (n.shape[1] - w) // 2; o += n[q:q + h, v:v + w] * .6 ** i
    return np.exp(o / o.std() * amp)[..., None]
def many(want=None):
    Y = lambda n: not want or n in want
    if Y('stepcement'):                                                             # the treads of the flight on down, seen from above: what lies between two edges
        S = []
        for t in (105.2, 105.6):
            for j in (2, 3, 4):
                z0 = B.ZD - (j - 1) * B.TD
                for x in (-1.90, -1.02): c = evened(rgb(lift(t, (x, -B.LAND - j * B.R2, z0 - .03), (1, 0, 0), (0, 0, -1), .52, B.TD - .05, 420)), 420, .10, .12, (.33, .292, .258)); S += [big(c[4:46, 4:-10], 1.7), big(c[68:-3, 4:-10], 1.7)]
        S = [a for a in S if np.log(lum(a)).std() < .16]; print(len(S), 'pieces of tread', [a.shape[:2] for a in S[:3]]); save('stepcement', quilt(S, 1024, 1024, 66, 3, tries=90) * blotch(1024, 1024, 4, .10) * grain((1024, 1024), 507, 5, .05))
    if Y('copecem'):
        S = [evened(rgb(cropq(103.6, ((880, 618), (1220, 612), (1220, 678), (880, 660)), 640, 125)), 900, .07, .2, (.30, .275, .245)), evened(rgb(cropq(73.4, ((30, 322), (300, 312), (300, 350), (30, 388)), 560, 125)), 900, .07, .2, (.30, .275, .245))]; save('copecem', quilt([S[0], S[0], S[1]], 1024, 512, 104, 4, tries=140) * blotch(512, 1024, 6, .09) * grain((512, 1024), 850, 6, .06))
    if Y('landcem') or Y('stf'):
        im, m, ppm = pic('stf'); m[:, int(2.15 * ppm):] = False; m[:, :int(.12 * ppm)] = False; m[:, int(1.9 * ppm):][:int(.55 * ppm)] = False; a = flat(im, m, ppm, .45, .45, (.40, .352, .300)); r = a[int(.95 * ppm):int(2.35 * ppm), int(.25 * ppm):int(1.75 * ppm)].astype(np.float32); T = quilt([big(r, 1.55)], 768, 768, 190, 8); save('landcem', T * grain((768, 768), 380, 9, .05))
        G = np.tile(cv2.resize(T, (int(2.02 * ppm),) * 2, interpolation=cv2.INTER_AREA), (3, 3, 1))[:m.shape[0], :m.shape[1]]; d = np.clip(cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) / (.16 * ppm), 0, 1)[..., None]; save('stf', (np.where(m[..., None], a, G) * d + G * (1 - d)) * grain(m.shape, ppm, 11, .04))
    if Y('stc'):
        h, w = 1176, 155; c = rgb(cropq(26.2, ((867, 5), (1077, 5), (1060, 715), (857, 715)), w, int(1.42 * 420))); c = evened(c, 420, .6, .35, (.40, .345, .27), .35); k = c.shape[0]; top = int((2.8 - 2.2) * 420); idx = np.abs((np.arange(h) - top) % (2 * k - 2)); idx = np.where(idx < k, idx, 2 * k - 2 - idx); save('stc', c[idx] * grain((h, w), 420, 13, .05))
    if Y('limepier'):                                                               # plaster knocked off the edges: the middle parapet's own chips
        im, m, ppm = pic('stm'); m[:, int(3.9 * ppm):] = False; a = flat(im, cv2.erode(m.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0, ppm, .16, .1, (.66, .615, .54), 62, .9).astype(np.float32); e = cv2.erode(m.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0; p = 110; S = []; g = np.random.default_rng(2)
        for _ in range(4000):
            y, x = g.integers(0, m.shape[0] - p), g.integers(int(.9 * ppm), m.shape[1] - p)
            if e[y:y + p, x:x + p].all(): S.append(big(a[y:y + p, x:x + p], 1.35))
            if len(S) > 120: break
        q = rgb(cropq(24.0, ((940, 432), (988, 456), (953, 618), (908, 598)), 112, 330)); q = evened(q, 370, .16, .2, (.62, .575, .50), .8); S += [q[8:-8, 6:-6]] * 14; print(len(S), 'pieces of chipped plaster'); save('limepier', quilt(S, 768, 768, 98, 12, tries=160) * grain((768, 768), 480, 15, .04))
    if Y('postcem'):
        im, m, ppm = pic('stq'); a = flat(im, m, ppm, .5, .3, (.36, .29, .215)).astype(np.float32); r = a[int(.10 * ppm):int(1.75 * ppm), 26:-34]; save('postcem', quilt([big(r, 1.5)], 768, 768, 118, 14, tries=200) * blotch(768, 768, 16, .10) * grain((768, 768), 480, 17, .05))
if __name__ == '__main__':
    want = sys.argv[1:]
    for n in ONE:
        if not want or n in want: one(n)
    many(want)
    if not want or 'limefresh' in want: a = lin(cv2.imread(TEX + 'limewhite.webp')[..., ::-1] / 255.); L = np.log(np.maximum(a, 1e-4)); m_ = np.median(L.reshape(-1, 3), 0); save('limefresh', np.exp((L - m_) * .62) * np.array((.76, .76, .75)))      # newly limed: the lower halls' walls
    for n, o in dict(stairpink='limewhite', hallcream='olive', limejamb='limewhite', crosswall='limewhite', soffit='limewhite', brownwash='greywash').items():
        if not want or n in want: save(n, lin(cv2.imread(TEX + o + '.webp')[..., ::-1] / 255.))
