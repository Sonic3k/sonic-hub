"""python3 foliage.py → trees-leaves.webp: what the city's trees wear, sixteen cells of 512 points, drawn leaf by leaf at the size a leaf has.
   row 0: fine, fine (feathered leaves of small leaflets) · broad, broad      row 1: long, long (tufts of lances that hang) · heart, hanging twigs
   row 2: a palm's frond (two cells) · rough bark, smooth bark (each two cells high)      row 3: blossom · a mass of leaves with no hole in it (it joins at its edges)
A spray is drawn in three depths, each throwing its shade on the one below: that is what makes a card of leaves look like leaves and not like a card."""
import math, numpy as np, cv2, cairo
from PIL import Image; from scipy.spatial import cKDTree
S = 1024                                                            # (drawn twice as fine as it is kept)
def rgb(h): return np.array([int(h[k:k + 2], 16) for k in (0, 2, 4)], float) / 255
class Sheet:
    def __init__(s, w, h): s.im = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); s.c = cairo.Context(s.im); s.w, s.h = w, h
    def get(s):
        s.im.flush(); a = np.ndarray((s.h, s.w, 4), np.uint8, s.im.get_data()).astype(np.float32) / 255; al = a[..., 3:]; return np.dstack([np.where(al > 0, a[..., 2::-1] / np.maximum(al, 1e-4), 0), al])
def leaf(c, x, y, a, L, w, col, belly=.42, curl=0., gloss=.0):
    """one leaf from its foot at (x, y) the way a; two halves, folded along the rib; curl: how far its end bends"""
    c.save(); c.translate(x, y); c.rotate(a); k = curl * L
    for side, f in ((1, 1.13), (-1, .80)):
        q = np.clip(col * f, 0, 1); c.set_source_rgb(*q); c.move_to(0, 0); c.curve_to(L * belly * .45, side * w * 1.05, L * (belly + .30), side * w + k * .5, L, k); c.curve_to(L * .7, k * .42, L * .35, k * .08, 0, 0); c.fill()
    if gloss: c.set_source_rgba(.86, .93, .95, gloss); c.move_to(L * .16, w * .16); c.curve_to(L * .35, w * .62, L * .6, w * .52 + k * .4, L * .84, k * .8); c.curve_to(L * .6, w * .22 + k * .4, L * .35, w * .24, L * .16, w * .16); c.fill()
    c.set_source_rgba(*np.clip(col * 1.35 + .05, 0, 1), .75); c.set_line_width(max(.8, L * .014)); c.move_to(0, 0); c.curve_to(L * .35, k * .08, L * .7, k * .42, L * .97, k * .95); c.stroke(); c.restore()
def wood(c, P, w, col=(.23, .19, .13)):
    c.set_source_rgb(*col); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(len(P) - 1): c.set_line_width(max(1.2, w * (1 - .75 * i / len(P)))); c.move_to(*P[i]); c.line_to(*P[i + 1]); c.stroke()
def over(base, top, shade=.62, r=15, dy=11):
    """a depth laid on what lies under it, and its shade there"""
    al = top[..., 3]; sh = cv2.GaussianBlur(np.roll(al, dy, 0), (0, 0), r) * shade + cv2.GaussianBlur(np.roll(al, dy // 3, 0), (0, 0), r / 4) * shade * .45; b = base.copy(); b[..., :3] *= np.clip(1 - sh, .12, 1)[..., None]; a = al[..., None]; o = b.copy(); ao = a + b[..., 3:] * (1 - a); o[..., :3] = (top[..., :3] * a + b[..., :3] * b[..., 3:] * (1 - a)) / np.maximum(ao, 1e-4); o[..., 3:] = ao; return o
def branch(r, x, y, a, L, n=9, bend=.5):
    P = [(x, y)]; b = r.normal(0, bend)
    for i in range(n): a += b / n + r.normal(0, .05); P.append((P[-1][0] + math.cos(a) * L / n, P[-1][1] + math.sin(a) * L / n))
    return P
def pick(r, cols, young):
    if r.random() < young[0]: return rgb(young[1]) * r.uniform(.85, 1.12)
    c = rgb(cols[r.integers(len(cols))]) * r.uniform(.82, 1.18); return np.clip(c * [1 + r.normal(0, .05), 1, 1 + r.normal(0, .06)], 0, 1)
def spray(kind, seed):
    r = np.random.default_rng(seed); out = np.zeros((S, S, 4), np.float32); C = S / 2; inside = lambda x, y, m=22: m < x < S - m and m < y < S - m
    if kind == 'fine': cols, young = ('5e7048', '516442', '6a7b50', '475a3c', '76875c'), (.05, 'a3a86a')
    elif kind == 'broad': cols, young = ('607446', '536a41', '6e8252', '48603b', '7d905f'), (.05, 'aaa364')
    elif kind == 'long': cols, young = ('566a4a', '4a6042', '627652', '40563b', '6e8260'), (.06, 'a49c6c')
    else: cols, young = ('5b7348', '4f6841', '697f52', '455f3b', '778c5c'), (.04, 'a5ac6c')
    R0 = dict(fine=.40, broad=.40, long=.37, heart=.42)[kind]; turn = r.uniform(0, 6.283); squash = r.uniform(.86, 1.0)
    for dep, lit in enumerate((.60, .82, 1.)):
        sh = Sheet(S, S); c = sh.c; todo = []; n = dict(fine=(19, 17, 12), broad=(15, 13, 9), long=(22, 19, 13), heart=(19, 16, 11))[kind][dep]; R = S * R0 * (1.06, .92, .72)[dep]
        for q in range(n):
            a = turn + dep * 1.1 + q * 2.39996 + r.normal(0, .22); d = R * math.sqrt((q + .35) / n) * r.uniform(.84, 1.10); x0, y0 = C + math.cos(a) * d, C + math.sin(a) * d * squash; w = a + r.normal(0, .35 + .9 * (1 - d / R)) + .18 * math.sin(3 * a + turn)
            if kind == 'fine':                                       # feathers: a rib with pairs of leaflets
                L = r.uniform(170, 250); P = branch(r, x0 - math.cos(w) * L * .5, y0 - math.sin(w) * L * .5, w, L, 9, .6); wood(c, P, 4)
                for i in range(1, 10):
                    x, y = P[i]; e = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]); l = r.uniform(50, 66) * (1.05 - .035 * i)
                    for sd in (-1, 1): todo.append((x, y, e + sd * r.uniform(.75, 1.05), l, l * .20, pick(r, cols, young) * lit, .45, r.normal(0, .10), .10 if dep == 2 and r.random() < .5 else 0))
                todo.append((*P[-1], e, 52, 11, pick(r, cols, young) * lit, .45, 0, 0))
            elif kind == 'long':                                     # tufts at the twigs' ends
                P = branch(r, x0 - math.cos(w) * 120, y0 - math.sin(w) * 120, w, 120, 5, .3); wood(c, P, 6); m = int(r.integers(8, 13)); hang = w + r.normal(0, .5)
                for i in range(m):                                   # (they lean one way together, as leaves hang from a twig; some fold away and look short)
                    x, y = P[-1] if r.random() < .6 else P[-2]; e = hang + r.normal(0, .95); l = r.uniform(84, 150) * (1 if r.random() < .75 else .66); todo.append((x, y, e, l, l * r.uniform(.10, .15), pick(r, cols, young) * lit * r.uniform(.86, 1.10), .42, float(np.clip(r.normal(0, .16) + .16 * math.sin(e - hang), -.34, .34)), .20 if dep and r.random() < .4 else 0))
            else:
                L, m = (r.uniform(120, 190), 5) if kind == 'broad' else (r.uniform(120, 200), 7); P = branch(r, x0 - math.cos(w) * L * .55, y0 - math.sin(w) * L * .55, w, L, m, .6); wood(c, P, 6 if kind == 'broad' else 5)
                for i in range(1, m + 1):
                    x, y = P[i]; e = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]) + (-1) ** i * r.uniform(.5, 1.2)
                    if kind == 'broad': l = r.uniform(86, 122); todo.append((x, y, e, l, l * r.uniform(.24, .31), pick(r, cols, young) * lit, .62, r.normal(0, .10), .16 if dep and r.random() < .4 else 0))
                    else: l = r.uniform(58, 86); todo.append((x, y, e, l, l * r.uniform(.33, .42), pick(r, cols, young) * lit, .32, r.normal(0, .08), .14 if dep and r.random() < .4 else 0))
        r.shuffle(todo)
        for x, y, a, l, w, col, b, k, g in todo:
            x, y, a, l, w, b, k, g = (float(q) for q in (x, y, a, l, w, b, k, g))
            if inside(x + math.cos(a) * l, y + math.sin(a) * l) and inside(x, y): leaf(c, x, y, a, l, w, np.asarray(col, float), b, k, g)
        out = over(out, sh.get(), .50) if dep else sh.get()
    return cv2.resize(out, (S // 2, S // 2), interpolation=cv2.INTER_AREA)
def blossom(seed):
    """flowers in heads, pale: whoever wears it lays his own colour over"""
    r = np.random.default_rng(seed); out = np.zeros((S, S, 4), np.float32)
    for dep, lit in enumerate((.60, .82, 1.)):
        sh = Sheet(S, S); c = sh.c
        for q in range((13, 12, 9)[dep]):
            a = r.uniform(0, 6.283); R = S * (.35, .29, .2)[dep] * math.sqrt(r.random()); x0, y0 = S / 2 + math.cos(a) * R, S / 2 + math.sin(a) * R
            for i in range(24):
                x, y = x0 + r.normal(0, 38), y0 + r.normal(0, 38)
                for j in range(5): d = j * 1.2566 + r.uniform(0, .5); v = r.uniform(.70, .98) * lit; leaf(c, float(x), float(y), float(d), float(r.uniform(20, 32)), float(r.uniform(9, 13)), np.array([v, v, v]), .65)
        out = over(out, sh.get(), .4) if dep else sh.get()
    return cv2.resize(out, (S // 2, S // 2), interpolation=cv2.INTER_AREA)
def strand(seed):
    """twigs that hang straight down with narrow leaves along them"""
    r = np.random.default_rng(seed); out = np.zeros((S, S, 4), np.float32); cols, young = ('6c8250', '5e7446', '7a9060', '52683e', '889c6c'), (.06, 'aeb274')
    for dep, lit in enumerate((.55, .78, 1.)):
        sh = Sheet(S, S); c = sh.c
        for q in range((8, 7, 6)[dep]):
            x = S * (.10 + .80 * (q + r.uniform(.15, .85)) / (8, 7, 6)[dep]); y = r.uniform(14, 150); L = r.uniform(.55, .95) * (S - 60 - y); P = [(x, y)]; b = r.normal(0, .05)
            for i in range(26): b = b * .9 + r.normal(0, .03); P.append((P[-1][0] + b * L / 26, P[-1][1] + L / 26))
            wood(c, P, 3.4, (.36, .38, .16))
            for i in range(1, 27):
                for sd in (-1, 1):
                    l = float(r.uniform(66, 104) * (1.05 - .014 * i)); a = 1.5708 + sd * r.uniform(.28, .75); px, py = P[i]
                    if 20 < px + math.cos(a) * l < S - 20 and py + l < S - 16: leaf(c, float(px), float(py), float(a), l, float(l * .085), pick(r, cols, young) * lit, .42, float(-sd * r.uniform(.05, .18)), .16 if dep and r.random() < .4 else 0)
        out = over(out, sh.get(), .45, 9, 5) if dep else sh.get()
    return cv2.resize(out, (S // 2, S // 2), interpolation=cv2.INTER_AREA)
def mass(seed):
    """leaves over leaves, none missing: the inside of a crown (tile of a metre and a half)"""
    r = np.random.default_rng(seed); out = np.dstack([np.full((S, S, 3), .045, np.float32) * [.9, 1.15, .7], np.ones((S, S), np.float32)]).astype(np.float32); cols = ('54684a', '485c40', '617551', '3e5238', '6a7d58')
    for dep, lit in enumerate((.42, .62, .82, 1.)):
        sh = Sheet(S, S); c = sh.c
        for i in range((420, 380, 300, 170)[dep]):
            x, y, a, l = r.uniform(0, S), r.uniform(0, S), r.uniform(0, 6.283), r.uniform(62, 105); col = pick(r, cols, (.03, '929a68')) * lit; w = l * r.uniform(.14, .30)
            for ox in (-S, 0, S):
                for oy in (-S, 0, S):
                    if -120 < x + ox < S + 120 and -120 < y + oy < S + 120: leaf(c, float(x + ox), float(y + oy), float(a), float(l), float(w), col, .45, float(r.normal(0, .02)), .10 if dep == 3 else 0)
        t = sh.get(); al = t[..., 3]; pad = lambda q: np.tile(q, (3, 3))[S - 64:2 * S + 64, S - 64:2 * S + 64]; m = cv2.GaussianBlur(pad(np.roll(al, 10, 0)), (0, 0), 13)[64:-64, 64:-64] * .55; out[..., :3] *= np.clip(1 - m, .15, 1)[..., None]; out[..., :3] = t[..., :3] * al[..., None] + out[..., :3] * (1 - al[..., None])
    return cv2.resize(out, (S // 2, S // 2), interpolation=cv2.INTER_AREA)
def grain(h, w, cu, cv_, seed):
    """noise that joins at its edges, as long as cu points across and cv_ down; mean 0, deviation 1"""
    n = np.fft.rfft2(np.random.default_rng(seed).normal(0, 1, (h, w))); fy, fx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]; o = np.fft.irfft2(n * np.exp(-2 * (math.pi ** 2) * ((fx * cu) ** 2 + (fy * cv_) ** 2)), (h, w)); return ((o - o.mean()) / o.std()).astype(np.float32)
def cracks(a, w):
    """dark lines a few points wide where the noise crosses nought, whatever its slope"""
    gx, gy = (np.roll(a, -1, 1) - np.roll(a, 1, 1)) / 2, (np.roll(a, -1, 0) - np.roll(a, 1, 0)) / 2; return np.exp(-(a / (np.hypot(gx, gy) + .012) / w) ** 2)
def plates(h, w, a, b, seed, wob):
    """scales some a points wide and b high that fit into each other and join at the edges: (0 at a crack … 1 in the middle, each scale's own number 0..1); wob: how crooked their edges run"""
    r = np.random.default_rng(seed); n = int(h * w / (a * b)); P = r.random((n, 2)) * [w, h]; Q = np.concatenate([P + [i * w, j * h] for i in (-1, 0, 1) for j in (-1, 0, 1)]); y, x = np.mgrid[0:h, 0:w].astype(np.float32); x = x + wob * grain(h, w, a * .22, b * .22, seed + 1) + .4 * wob * grain(h, w, 3, 4, seed + 2); y = y + wob * b / a * grain(h, w, a * .22, b * .22, seed + 3)
    d, i = cKDTree(Q / [a, b]).query(np.stack([x.ravel() / a, y.ravel() / b], 1), k=2); return np.clip((d[:, 1] - d[:, 0]) * 2.2, 0, 1).reshape(h, w).astype(np.float32), r.random(n)[i[:, 0] % n].reshape(h, w).astype(np.float32)
def bark(kind, seed, w=512, h=1024):
    """0.7 m round the trunk, 1.4 m up it. rough: scales that lift at their edges, small ones on large ones; smooth: skin with rings, stains and scars. Lichen on both. Its middling light is near a half: the tree's own colour lies over it"""
    N = lambda cu, cv_, k: grain(h, w, cu, cv_, seed + k)
    if kind == 'rough':
        e1, n1 = plates(h, w, 52, 104, seed + 30, 9.); e2, n2 = plates(h, w, 19, 34, seed + 40, 4.); g1 = 1 - np.clip(e1 / .16, 0, 1); g2 = 1 - np.clip(e2 / .22, 0, 1); deep = np.clip(.5 + .5 * N(40, 60, 13), 0, 1); high = .62 + .20 * n1 + .16 * n2 - g1 * (.30 + .34 * deep) - g2 * .20 * (.3 + .7 * np.clip(.5 + .6 * N(30, 40, 14), 0, 1)) + .05 * N(5, 10, 18) + .04 * N(1.2, 1.8, 19); high = cv2.GaussianBlur(np.clip(high, 0, 1.2).astype(np.float32), (0, 0), .9); lit = np.clip(high - np.roll(high, 3, 1), -.3, .3) + .6 * np.clip(high - np.roll(high, -3, 0), -.3, .3); groove = cv2.GaussianBlur(g1.astype(np.float32), (0, 0), 5) * .22
        v = .20 + .36 * high + .22 * lit - .5 * groove * .3 + .045 * N(50, 70, 6) + .014 * N(.8, 1.1, 7); tone = np.stack([v * 1.01, v * 1., v * .95], -1); pale = np.clip(N(17, 22, 8) * .75 + N(3.5, 4.5, 9) * .45 - .55, 0, 1)[..., None] * (.35 + .65 * np.clip(high, 0, 1)[..., None]); tone = tone * (1 - .8 * pale) + np.array([.60, .625, .56]) * (.45 + .85 * v[..., None]) * .8 * pale; dark = np.clip(N(30, 110, 10) - .8, 0, 1)[..., None] * .22; tone = tone * (1 - dark)
    else:
        v = .505 + .026 * N(3, 1.6, 0) + .040 * N(26, 12, 1) + .055 * N(60, 80, 2) + .012 * N(.7, .7, 8) + .022 * N(5, 7, 15); scar = np.clip(np.abs(N(20, 2.4, 3)) - 1.9, 0, .5); v = v - scar * .24 - np.clip(N(18, 90, 4) - .9, 0, 1) * .09 - .05 * cracks(N(7, 13, 16), 1.1) * np.clip(N(26, 26, 17) + .3, 0, 1); tone = np.stack([v * 1.025, v, v * .955], -1)
        for k, col, t in ((5, (.70, .73, .66), .85), (12, (.50, .555, .44), 1.15)): p = np.clip(N(14, 16, k) * .8 + N(3, 3, k + 1) * .4 - t, 0, 1)[..., None]; tone = tone * (1 - p * .75) + np.array(col) * p * .75
    return np.dstack([np.clip(tone, .02, 1), np.ones((h, w))]).astype(np.float32)
def frond(seed, W=1024, H=512):
    r = np.random.default_rng(seed); out = np.zeros((2 * H, 2 * W, 4), np.float32)
    for dep, lit in enumerate((.62, 1.)):
        sh = Sheet(2 * W, 2 * H); c = sh.c; X = np.linspace(0, 2 * W - 40, 60)
        for t in np.linspace(.04, .985, 74):
            for s in (-1, 1):
                L = (430 * math.sin(math.pi * min(1, t * .9 + .12)) ** .55 + 30) * r.uniform(.84, 1.05); a = math.radians(60 - 30 * t + r.normal(0, 4) + (7 if dep == 0 else 0)) * s; col = rgb(('62784a', '566c42', '6f8556', '4b603a')[r.integers(4)]) * r.uniform(.85, 1.15) * lit; leaf(c, float(t * (2 * W - 60)), float(H), float(a), float(L), float(15 + 6 * r.random()), col, .35, float(s * r.uniform(.02, .16)), .12 if dep else 0)
        out = over(out, sh.get(), .4, 10, 8) if dep else sh.get()
    sh = Sheet(2 * W, 2 * H); wood(sh.c, [(x, H) for x in X], 24, (.50, .52, .29)); out = over(out, sh.get(), .3, 6, 4); return cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA)
def sheet():
    A = np.zeros((2048, 2048, 4), np.float32); put = lambda c, r, q: A.__setitem__((slice(r * 512, r * 512 + q.shape[0]), slice(c * 512, c * 512 + q.shape[1])), q)
    for c, (k, s) in enumerate((('fine', 3), ('fine', 4), ('broad', 5), ('broad', 6))): put(c, 0, spray(k, s))
    for c, (k, s) in enumerate((('long', 7), ('long', 8), ('heart', 9), ('strand', 10))): put(c, 1, strand(s) if k == 'strand' else spray(k, s))
    put(0, 2, frond(11)); put(2, 2, bark('rough', 21)); put(3, 2, bark('smooth', 41)); put(0, 3, blossom(12)); put(1, 3, mass(13)); return A
if __name__ == '__main__':
    A = sheet(); al = A[..., 3]; m = (al > .35).astype(np.float32); bl = A[..., :3].copy()
    for k in (3, 9, 31): w = cv2.GaussianBlur(m, (0, 0), k); q = cv2.GaussianBlur(A[..., :3] * m[..., None], (0, 0), k) / np.maximum(w, 1e-4)[..., None]; bl = np.where((m > 0)[..., None], A[..., :3], np.where((w > .02)[..., None] & (bl.sum(-1, keepdims=True) <= .001), q, bl))
    rgbs = np.where((al > .35)[..., None], A[..., :3], bl); lum = (rgbs * [.30, .59, .11]).sum(-1, keepdims=True); g = np.ones(A.shape[:2]) * 1.10; g[1024:, 1024:] = 1; g[1536:, :512] = 1; rgbs = np.clip(lum + (rgbs - lum) * g[..., None], 0, 1)      # (a little greener than the grey-green the dusty air shows from afar)
    im = (np.dstack([rgbs, al]) * 255 + .5).clip(0, 255).astype(np.uint8); Image.fromarray(im).save('out/trees-leaves.png'); Image.fromarray(im).save('out/trees-leaves.webp', quality=62, method=6, exact=True, alpha_quality=50); import os; print(os.path.getsize('out/trees-leaves.webp') // 1000, 'kB'); bg = np.array([.62, .70, .80]); Image.fromarray(((rgbs * al[..., None] + bg * (1 - al[..., None])) * 255).clip(0, 255).astype(np.uint8)).save('/tmp/leaves.jpg', quality=90)
