"""The pictures the office wears, all drawn: polished and rough concrete, carpets, cloth, the parquet of ducts. → tex/<name>.webp"""
import numpy as np, cv2, os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../world/office'); os.makedirs(OUT, exist_ok=True); R = np.random.default_rng(7)
def noise(n, s, seed, w=None):
    """soft noise that repeats: n texels wide, s cells"""
    r = np.random.default_rng(seed); w = w or n; a = r.normal(size=(s, max(2, round(s * w / n)))).astype(np.float32); a = np.tile(a, (3, 3)); b = cv2.resize(a, (3 * w, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, w:2 * w]; return (b - b.mean()) / b.std()
def fbm(n, seed, cells=(3, 7, 17, 41, 97), k=.62, w=None): return sum(noise(n, c, seed + i, w) * k ** i for i, c in enumerate(cells)) / sum(k ** (2 * i) for i in range(len(cells))) ** .5
def save(n, a, q=88): cv2.imwrite(f'{OUT}/{n}.webp', np.clip(a, 0, 255).astype(np.uint8)[..., ::-1] if a.ndim == 3 else np.clip(a, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, q])
def normal(n, h, k): gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; N = np.dstack([-gx, gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2, keepdims=True); save(n, (N * .5 + .5) * 255, 82)
c = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
mix = lambda a, b, t: a + (b - a) * t[..., None]
n = 1024
# the floor: concrete ground and polished — brown-grey, clouded, its stones just seen, hair cracks (6729, 6734, 6738)
f = fbm(n, 11); g = fbm(n, 31, (23, 51, 113, 257), .8); a = mix(c('#8d8377'), c('#a59a8b'), np.clip(.5 + .26 * f, 0, 1)); a += (g * 5.0)[..., None]; st = np.zeros((n, n), np.float32)
for _ in range(2600): x, y, r = R.integers(0, n), R.integers(0, n), R.uniform(.7, 2.6); cv2.ellipse(st, (int(x), int(y)), (int(r + 1), int(r * .7 + 1)), float(R.uniform(0, 180)), 0, 360, float(R.normal(0, 13)), -1, cv2.LINE_AA)
a += st[..., None] * .55
for _ in range(5):
    p = np.array([R.integers(100, n - 100), R.integers(100, n - 100)], float); d = R.uniform(0, 6.28); L = [p.copy()]
    for _ in range(40): d += R.normal(0, .22); p += np.array([np.cos(d), np.sin(d)]) * 7; L.append(p.copy())
    cv2.polylines(a, [np.int32(np.array(L) * 16)], False, tuple(float(v) for v in c('#6f6459')), 1, cv2.LINE_AA, 4)
save('polished', a)
# the slab and its beams overhead, the columns: poured concrete, its boards' marks, holes, stains (6728, 6740, 6742)
f = fbm(n, 51); g = fbm(n, 61, (31, 67, 141, 301), .8); a = mix(c('#89847b'), c('#a6a196'), np.clip(.5 + .24 * f, 0, 1)); a += (g * 6)[..., None]
for k in range(0, n, 128): a[k:k + 2] *= .86; a[k + 2:k + 128] += R.normal(0, 3)
for _ in range(700): x, y = int(R.integers(0, n)), int(R.integers(0, n)); cv2.circle(a, (x, y), int(R.integers(1, 3)), tuple(float(v) for v in c('#5d554b')), -1, cv2.LINE_AA)
for _ in range(24):                                                                  # (old water: a stain with a ragged edge, a shade darker toward it)
    x, y = R.integers(0, n), R.integers(0, n); st = np.zeros((n, n), np.float32); cv2.ellipse(st, (int(x), int(y)), (int(R.integers(20, 90)), int(R.integers(8, 40))), float(R.uniform(0, 180)), 0, 360, 1., -1); k = 3.2 + .4 * abs(float(R.normal(0, 8, 1)[0]))
    e = cv2.GaussianBlur(st, (0, 0), 9) * (1 + .30 * f + .22 * g); w = np.clip((e - .30) * 5, 0, 1); a -= (w * (1.5 - .8 * np.clip((e - .42) * 3, 0, 1)) * k * .8)[..., None]
save('slab', a); normal('slab_n', cv2.GaussianBlur(g + f, (0, 0), 1.2), 1.6)
# the carpet of the rooms: dark, ribbed (6736); and the one among the desks: streaks that run one way, thicker and thinner (6728)
m = 512; y = np.arange(m)[:, None]; rib = .5 + .5 * np.sin(y / m * 2 * np.pi * 64); q = R.normal(0, 1, (m, m)); a = mix(c('#383838'), c('#616162'), np.clip(rib * .75 + q * .16, 0, 1)); save('ribbed', a, 80); save('greycar', mix(c('#6b6764'), c('#93908c'), np.clip(rib * .6 + q * .16 + .12, 0, 1)), 80)
s = noise(m * 2, 6, 71, m * 2); L = R.normal(0, 1, (1, m * 2)); L = cv2.GaussianBlur(np.tile(L, (3, 3)).astype(np.float32), (0, 0), 1.1)[1:2, m * 2:m * 4]; L /= L.std(); br = cv2.GaussianBlur(np.tile(R.normal(0, 1, (m * 2, m * 2)).astype(np.float32), (3, 1)), (0, 0), sigmaX=.8, sigmaY=26)[m * 2:m * 4]; br /= br.std()
t = np.clip(.42 + .30 * (L * .6 + br * .8) + .10 * s + .05 * R.normal(0, 1, (m * 2, m * 2)), 0, 1); save('streaks', mix(c('#25272a'), c('#4e4d4a'), t), 82)
# the cloth of the partitions (6744), and the shades' (6727)
def weave(n_, cells, seed, soft=.8): r = np.random.default_rng(seed); u = np.arange(n_) / n_ * cells * 2 * np.pi; h = np.maximum(np.cos(u)[None] * (1 + .0 * u[:, None]), 0) * (np.sin(u)[:, None] > 0) + np.maximum(np.cos(u)[:, None], 0) * (np.sin(u)[:, None] <= 0); return cv2.GaussianBlur((h + r.normal(0, .22, (n_, n_))).astype(np.float32), (0, 0), soft)
w = weave(512, 48, 3); save('panel', mix(c('#b4b1a8'), c('#d2cfc6'), np.clip(w * .8 + .1 + .05 * fbm(512, 81), 0, 1)), 80)
w = np.clip(.5 + .28 * cv2.GaussianBlur(R.normal(0, 1, (512, 512)).astype(np.float32), (0, 0), sigmaX=.7, sigmaY=5) * 3 + .20 * cv2.GaussianBlur(R.normal(0, 1, (512, 512)).astype(np.float32), (0, 0), sigmaX=5, sigmaY=.7) * 3, 0, 1); save('shade', mix(c('#bdad95'), c('#dfd2bd'), w), 82)
# wrapped ducts: silver foil, crumpled (6729, 6740)
h = np.abs(fbm(m, 91, (9, 19, 43, 89), .85)); h = h - h.mean(); normal('foil_n', h * 1.3, 3.2)
# round ducts: the seam that winds round them, a hand's breadth apart, and dents (6740)
h = np.zeros((m, m), np.float32); [cv2.line(h, (int(x) - 40, m), (int(x) + 40, 0), 1., 5, cv2.LINE_AA) for x in np.arange(-m, 2 * m, m / 3)]; h = cv2.GaussianBlur(h, (0, 0), 1.6) + .10 * fbm(m, 97, (5, 11, 23), .7); normal('seams_n', h, 3.0)
# dark wood of the long bar and the cubicles' ends, and the brown shells of the high chairs (6734, 6729, 6740)
def wood(lo, hi, seed, rings=5): r = np.random.default_rng(seed); g_ = cv2.GaussianBlur(np.tile(r.normal(0, 1, (m, m)).astype(np.float32), (3, 1)), (0, 0), sigmaX=.8, sigmaY=42)[m:2 * m]; g_ /= g_.std(); f_ = noise(m, 4, seed + 1); return mix(c(lo), c(hi), np.clip(.5 + .24 * g_ + .16 * np.sin(np.arange(m)[None] / m * 2 * np.pi * rings + f_ * .9), 0, 1))
save('darkwood', wood('#2c2521', '#4a3f37', 101)); save('brownwood', wood('#5b3f2b', '#83603f', 111))
# the rug of many colours in the room behind the curtain (6740)
n2 = 512; a = np.zeros((n2, n2, 3)); PAL = [c(q) for q in ('#8d2f2b', '#c9a13a', '#2f6a70', '#d8cdb4', '#54803d', '#b0552e', '#3a3a44', '#7c4a78')]
for j in range(32):
    x = -int(R.integers(0, 40))
    while x < n2: w_ = int(R.integers(16, 64)); a[j * 16:j * 16 + 16, max(0, x):x + w_] = PAL[R.integers(len(PAL))] * R.uniform(.75, 1.1); x += w_
save('rug', a + R.normal(0, 7, a.shape), 80)
print(sorted(os.listdir(OUT)), sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT)) // 1024, 'kB')
