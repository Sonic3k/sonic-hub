"""python3 nen.py → the ground's pictures: vm_co (grass, blade by blade) with vm_co_n (which way each lies), vm_tan (a mass of small leaves, for clipped hedges), vm_mach (tufts of mạch môn: long narrow leaves that arch over),
vm_lanho, vm_la, vm_lathong (the small plants' leaves). Every one joins at its edges where it has to."""
import math, sys, numpy as np, cv2, cairo; from PIL import Image
from foliage import Sheet, leaf, over, rgb, spray, mass, wood, branch, pick, grain
import foliage
OUT = '/home/claude/vm/trees/nen/'
def lin(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def save(n, a, q=82):
    a = np.clip(a, 0, 1); im = (a * 255 + .5).astype(np.uint8); Image.fromarray(im).save(OUT + n + '.webp', quality=q, method=6, **(dict(exact=True, alpha_quality=80) if im.shape[2] == 4 else {}))
    if im.shape[2] == 4: m = a[..., :3] * a[..., 3:]; print(n, im.shape, 'mean', (m.reshape(-1, 3).sum(0) / a[..., 3].sum() * 255).round(), 'full', round(float((a[..., 3] > .5).mean()), 2))
    else: print(n, im.shape, 'mean', (a.reshape(-1, 3).mean(0) * 255).round())
def bleed(a):
    al = a[..., 3]; m = (al > .4).astype(np.float32); o = np.where((al > .4)[..., None], a[..., :3], 0).astype(np.float32); done = m.copy()
    for k in (2, 6, 20, 60):
        w = cv2.GaussianBlur(m, (0, 0), k); q = cv2.GaussianBlur((a[..., :3] * m[..., None]).astype(np.float32), (0, 0), k) / np.maximum(w, 1e-4)[..., None]; f = (done < .5) & (w > 2e-3); o[f] = q[f]; done[f] = 1
    return np.dstack([np.where((al > .4)[..., None], a[..., :3], o), al])
def grass(N=1024, metres=3., seed=5):
    """blades of carpet grass, five to nine centimetres long, laid over one another from the earth up; H: how high each point lies"""
    r = np.random.default_rng(seed); px = N / metres; comb = cv2.resize(grain(256, 256, 18, 18, seed), (N, N), interpolation=cv2.INTER_CUBIC); clump = grain(N, N, .040 * px, .040 * px, seed + 1); dry = grain(N, N, .20 * px, .20 * px, seed + 3)
    base = np.dstack([np.clip(np.array([.36, .34, .25]) * (1 + .22 * grain(N, N, 2, 2, seed + 4)[..., None]), 0, 1), np.ones((N, N))]).astype(np.float32); H = np.zeros((N, N), np.float32)
    green = [rgb(h) for h in ('6f7f4c', '64764a', '7c8a56', '5a6c44', '87935f', '4f6240')]; straw = [rgb(h) for h in ('a89c74', 'b8ab84', '948763', 'a49a78')]; L = 7
    for d in range(L):
        sh = Sheet(N, N); c = sh.c; t = d / (L - 1); lit = .74 + .62 * t; m = int(7600 * (1.15 - .30 * t)); xs, ys = r.uniform(0, N, m), r.uniform(0, N, m)
        for x, y in zip(xs, ys):
            i, j = int(y) % N, int(x) % N
            if clump[i, j] * .28 + r.normal(0, .5) < -1.0 + .8 * t: continue
            a = comb[i, j] * 1.6 + r.normal(0, 1.1); l = r.uniform(.040, .078) * px * (1.1 - .2 * t); w = r.uniform(.0062, .0098) * px; p = .10 + .05 * np.clip(dry[i, j], -1, 1.6); col = (straw[r.integers(4)] if r.random() < p else green[r.integers(6)]) * lit * r.uniform(.84, 1.16); b = r.normal(0, .22); e = np.array([math.cos(a), math.sin(a)]); o = np.array([-e[1], e[0]]); tip = np.array([math.cos(a + b), math.sin(a + b)]) * l
            for ox in (-N, 0, N):
                for oy in (-N, 0, N):
                    X = np.array([x + ox, y + oy])
                    if not (-l < X[0] < N + l and -l < X[1] < N + l): continue
                    for sd, f in ((1, 1.08), (-1, .86)):
                        c.set_source_rgb(*np.clip(col * f, 0, 1)); c.move_to(*X); c.curve_to(*(X + e * l * .25 + o * sd * w * .62), *(X + e * l * .62 + (tip - e * l) * .45 + o * sd * w * .55), *(X + tip)); c.curve_to(*(X + e * l * .62 + (tip - e * l) * .45), *(X + e * l * .25), *X); c.fill()
        q = sh.get(); al = q[..., 3]; wr = lambda z: np.pad(z, 32, mode='wrap'); s = cv2.GaussianBlur(wr(np.roll(al, (3, 2), (0, 1))), (0, 0), 3.2)[32:-32, 32:-32] * .36; base[..., :3] *= np.clip(1 - s, .2, 1)[..., None]; base[..., :3] = q[..., :3] * al[..., None] + base[..., :3] * (1 - al[..., None]); H = np.where(al > .5, t + .15, H * .985)
    # (each blade a shade lighter along one side: the relief gives that)
    H = cv2.GaussianBlur(np.pad(H.astype(np.float32), 16, mode='wrap'), (0, 0), .9)[16:-16, 16:-16]; g = 1 + .06 * np.clip(clump, -2, 2)[..., None]; rgb_ = np.clip(base[..., :3] * g, 0, 1); dx, dy = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * 2.4, (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * 2.4; n = np.dstack([-dx, dy, np.ones_like(H)]); n /= np.linalg.norm(n, axis=-1, keepdims=True); return rgb_, n * .5 + .5
MACH = ('748a68', '677e5d', '829673', '596f52', '90a37c')
def strap(c, P, w, col):
    """one long narrow leaf along P: a fold down its middle, a point at its end"""
    P = np.array(P); T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); N = np.stack([-T[:, 1], T[:, 0]], 1); n = len(P); wd = w * .5 * np.clip(np.minimum(np.linspace(.6, 3, n), np.linspace(3.4, .1, n)), 0, 1)
    for sd, f in ((1, 1.12), (-1, .82)): c.set_source_rgb(*np.clip(col * f, 0, 1)); Q = np.concatenate([P, (P + N * wd[:, None] * sd)[::-1]]); c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; c.close_path(); c.fill()
def tuft(seed, W=512, H=512):
    """a tuft of mạch môn from the side, .78 m wide, standing on the cell's lower edge: narrow leaves out of one root, up and over; the far ones dark"""
    r = np.random.default_rng(seed); K = 2; out = np.zeros((H * K, W * K, 4), np.float32); px = W * K / .78
    for d, lit in enumerate((.42, .66, .92)):
        sh = Sheet(W * K, H * K); c = sh.c
        for i in range((95, 88, 66)[d]):
            x0 = W * K * (.5 + r.normal(0, .125)); a = r.normal(0, (.62, .66, .74)[d]); l = r.uniform(.24, .37) * px; col = rgb(MACH[r.integers(5)]) * lit * r.uniform(.8, 1.2); col = rgb('a39a66') * lit if r.random() < .025 else col; w = r.uniform(.0062, .0088) * px; P = [(x0, H * K - 2)]; ang = -1.5708 + a * .55; bend = (a * 1.15 + np.sign(a) * r.uniform(.25, .75)) / 14; n = 14
            for k in range(n): ang += bend * (.4 + 1.5 * k / n); P.append((P[-1][0] + math.cos(ang) * l / n, P[-1][1] + math.sin(ang) * l / n))
            strap(c, P, w, col)
        out = over(out, sh.get(), .45, 9, 5) if d else sh.get()
    out[..., :3] *= (.42 + .58 * np.clip((H * K - np.arange(H * K)) / (px * .22), 0, 1))[:, None, None]; return cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA)
def crownof(seed, S=512):
    """the same tuft from above, .78 m across: leaves that go out from the middle on every side and bend down"""
    r = np.random.default_rng(seed); K = 2; Z = S * K; out = np.zeros((Z, Z, 4), np.float32); px = Z / .78
    for d, lit in enumerate((.50, .74, .98)):
        sh = Sheet(Z, Z); c = sh.c; m = (120, 105, 80)[d]
        for i in range(m):
            a = i / m * 6.2832 * 3.0 + r.normal(0, .2); x0, y0 = Z / 2 + r.normal(0, .055) * px, Z / 2 + r.normal(0, .055) * px; l = r.uniform(.17, .30) * px * (1.08, 1., .86)[d]; b = r.normal(0, .5) / 10; P = [(x0, y0)]
            for k in range(10): a += b; P.append((P[-1][0] + math.cos(a) * l / 10, P[-1][1] + math.sin(a) * l / 10))
            strap(c, P, r.uniform(.0062, .0088) * px, rgb(MACH[r.integers(5)]) * lit * r.uniform(.8, 1.2))
        out = over(out, sh.get(), .5, 11, 5) if d else sh.get()
    return cv2.resize(out, (S, S), interpolation=cv2.INTER_AREA)
def twigs(seed, scale, cols, n=(26, 24, 17), leaf_=(50, 74), wide=(.42, .54), size=384):
    """a spray of small leaves, for bonsai and shrubs"""
    r = np.random.default_rng(seed); S = 1024; out = np.zeros((S, S, 4), np.float32); C = S / 2; turn = r.uniform(0, 6.28)
    for d, lit in enumerate((.52, .78, 1.)):
        sh = Sheet(S, S); c = sh.c; todo = []; R = S * .44 * (1.05, .92, .72)[d]
        for q in range(n[d]):
            a = turn + d + q * 2.39996 + r.normal(0, .25); e = R * math.sqrt((q + .35) / n[d]) * r.uniform(.82, 1.1); x0, y0 = C + math.cos(a) * e, C + math.sin(a) * e; w = a + r.normal(0, .5); L = r.uniform(130, 210) * scale; P = branch(r, x0 - math.cos(w) * L * .5, y0 - math.sin(w) * L * .5, w, L, 8, .7); wood(c, P, 4.5)
            for i in range(1, 9): x, y = P[i]; b = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]) + (-1) ** i * r.uniform(.5, 1.2); l = r.uniform(*leaf_) * scale; todo.append((x, y, b, l, l * r.uniform(*wide), pick(r, cols, (.05, 'a3aa6a')) * lit, .5, r.normal(0, .08), .13 if d and r.random() < .4 else 0))
        r.shuffle(todo)
        for x, y, a, l, w, col, b, k, g in todo:
            x, y, a, l, w, b, k, g = (float(z) for z in (x, y, a, l, w, b, k, g))
            if 16 < x + math.cos(a) * l < S - 16 and 16 < y + math.sin(a) * l < S - 16: leaf(c, x, y, a, l, w, np.asarray(col, float), b, k, g)
        out = over(out, sh.get()) if d else sh.get()
    return cv2.resize(out, (size, size), interpolation=cv2.INTER_AREA)
def plume(seed, W=1024, H=512):
    """a bough of the araucaria: a rib with side twigs, each a rope of short needles, hanging a little"""
    r = np.random.default_rng(seed); K = 2; out = np.zeros((H * K, W * K, 4), np.float32)
    for d, lit in enumerate((.60, 1.)):
        sh = Sheet(W * K, H * K); c = sh.c
        for t in np.linspace(.04, .97, 52):
            for s in (-1, 1):
                L = W * K * .27 * math.sin(math.pi * min(1, t * .82 + .20)) ** .7 * r.uniform(.85, 1.05); a = s * math.radians(66 - 26 * t + r.normal(0, 5)); P = branch(r, t * (W * K - 70), H * K / 2, a, L, 12, .25); col = rgb(('5b7352', '50684a', '677f5c')[r.integers(3)]) * lit * r.uniform(.85, 1.15); wood(c, P, 9, col * .7)
                for i in range(1, 13):
                    for sd in (-1, 1):
                        for u in (.25, .75): b = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]) + sd * r.uniform(.45, .8); x, y = P[i - 1][0] + (P[i][0] - P[i - 1][0]) * u, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * u; leaf(c, float(x), float(y), float(b), float(r.uniform(30, 42)), 6.5, col * r.uniform(.85, 1.2), .3)
        out = over(out, sh.get(), .4, 10, 8) if d else sh.get()
    sh = Sheet(W * K, H * K); wood(sh.c, [(x, H * K / 2) for x in np.linspace(0, W * K - 60, 30)], 16, (.36, .33, .25)); return cv2.resize(over(sh.get(), out, .2, 5, 3), (W, H), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    c, n = grass(); save('vm_co', c, 78); n = cv2.resize(n.astype(np.float32), (512, 512), interpolation=cv2.INTER_AREA) * 2 - 1; save('vm_co_n', n / np.linalg.norm(n, axis=-1, keepdims=True) * .5 + .5, 76); m = mass(77)[..., :3]; save('vm_tan', np.clip(m * [1.35, 1.35, 1.32], 0, 1), 78)
    T = np.concatenate([crownof(2), tuft(3), tuft(4)], 1); save('vm_mach', bleed(T), 80); T = np.zeros((256, 1024, 4), np.float32); q = [cv2.resize(tuft(k)[214:], (512, 298), interpolation=cv2.INTER_AREA)[42:] for k in (6, 7, 8)]
    for i, x in enumerate((0, 171, 342, 512, 683, 854)): z = q[i % 3]; j = (np.arange(512) + x) % 1024; a = z[..., 3:]; T[:, j, :3] = z[..., :3] * a + T[:, j, :3] * (1 - a); T[:, j, 3:] = a + T[:, j, 3:] * (1 - a)
    T[..., :3] = np.where(T[..., 3:] > .01, T[..., :3], 0); T[-14:, :, 3] = 0; save('vm_toc', bleed(T), 80)
    save('vm_lanho', bleed(twigs(5, 1., ('5e744a', '516742', '6b8052', '455a3a', '7b8f5e'))), 82); save('vm_la', bleed(cv2.resize(spray('broad', 25), (512, 512))), 82); save('vm_lathong', bleed(plume(9)[::1]), 82)
    P = []
    for n_ in ('vm_co', 'vm_co_n', 'vm_tan', 'vm_mach', 'vm_lanho', 'vm_la', 'vm_lathong'):
        a = np.asarray(Image.open(OUT + n_ + '.webp')).astype(np.float32) / 255; a = a if a.shape[2] == 3 else a[..., :3] * a[..., 3:] + np.array([.62, .70, .78]) * (1 - a[..., 3:]); s = 560 / a.shape[1]; a = cv2.resize(a.astype(np.float32), None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if n_ not in ('vm_co', 'vm_tan') else a[:560, :560]; z = np.zeros((560, 560, 3), np.float32); h, w = min(560, a.shape[0]), min(560, a.shape[1]); z[:h, :w] = a[:h, :w]; P.append(z)
    P.append(np.zeros_like(P[0])); Image.fromarray((np.vstack([np.hstack(P[:4]), np.hstack(P[4:8])]) * 255).clip(0, 255).astype(np.uint8)).save('/tmp/nen.jpg', quality=90)
