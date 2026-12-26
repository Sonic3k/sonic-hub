"""pictures for the altar corner: carved friezes, blue-and-white porcelain"""
from tex import *
def round_(m, r): d = cv2.distanceTransform(m, cv2.DIST_L2, 5); return np.sqrt(np.clip(1 - (1 - np.clip(d / r, 0, 1)) ** 2, 0, 1)).astype(np.float32)
def carved(n, h, wood_, depth=1., q=86):
    """a height map (0…1) as wood that light has fallen on from above: its hollows dark, its edges worn bright"""
    b = cv2.GaussianBlur(h, (0, 0), 1.1); gy = cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3); ao = cv2.GaussianBlur(h, (0, 0), 7) - h; s = 1 - np.clip(ao * 1.25, -.25, .72) - np.clip(gy * .9, -.32, .38) ; s = np.where(h < .02, s * .55, s); H, W = h.shape; w = cv2.resize(cv2.imread(f'{vt.OUT}/{wood_}.webp')[..., ::-1], (W, W // 2))[:H]; save(n, np.clip(w * s[..., None], 0, 255), q); save(n + '_n', normal(cv2.GaussianBlur(h, (0, 0), .8), 2.2 * depth), 82)
def frieze(W=1024, H=160, seed=501):
    """peonies on a winding branch between two rims"""
    g = np.random.default_rng(seed); h = np.zeros((H, W), np.float32); y0, y1 = 14, H - 14; mid = H / 2; lay = lambda m, r, k=1.: np.maximum(h, round_(m, r) * k)
    x = np.arange(-20, W + 20); vine = lambda x: mid + 26 * np.sin(2 * np.pi * x / 256.); m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.stack([x, vine(x)], 1).astype(np.int32)], False, 255, 7); h = lay(m, 5, .55)
    for i in range(16):                                                               # curling side shoots with leaves
        cx = i * 64 + 20; cy = vine(cx); s = 1 if i % 2 else -1
        for w in (0, W, -W):
            m = np.zeros((H, W), np.uint8); t = np.linspace(0, 1, 26); r = 26 * (1 - .75 * t); a = s * (.6 + 4.6 * t); cv2.polylines(m, [np.stack([cx + w + 14 + r * np.cos(a), np.clip(cy + s * 18 + r * np.sin(a), y0 + 3, y1 - 3)], 1).astype(np.int32)], False, 255, 5); h = lay(m, 4, .6)
            for j in range(3): a = g.uniform(0, 6.28); p = np.array([cx + w + g.uniform(-26, 26), np.clip(cy - s * g.uniform(10, 34), y0 + 14, y1 - 14)]); m = np.zeros((H, W), np.uint8); cv2.ellipse(m, tuple(int(v) for v in p), (int(g.uniform(11, 17)), 6), math.degrees(a), 0, 360, 255, -1); h = lay(m, 6, .75); e = np.array([math.cos(a), math.sin(a)]) * 11; v = np.zeros((H, W), np.uint8); cv2.line(v, tuple(int(q) for q in p - e), tuple(int(q) for q in p + e), 255, 1); h = np.where(v > 0, h * .6, h)
    for i in range(8):                                                                # the flowers
        cx, cy = i * 128 + 64, mid + (-14 if i % 2 else 14)
        for r, n, k in ((33, 9, .8), (22, 7, .92), (12, 5, 1.)):
            for j in range(n): a = j * 6.2832 / n + r; m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(cx + r * .62 * math.cos(a)), int(cy + r * .62 * math.sin(a))), (int(r * .52), int(r * .36)), math.degrees(a), 0, 360, 255, -1); q = round_(m, 7) * k; h = np.where(m > 0, np.maximum(q, h * .0 + q), h)
    m = np.zeros((H, W), np.uint8); m[:9] = 255; m[-9:] = 255; h = np.maximum(h, round_(np.pad(m, ((6, 6), (0, 0)), constant_values=255), 5)[6:-6]); carved('frieze', h, 'bookcase')
def cartouche(W=1024, H=128, seed=502):
    """three long hollows with rounded ends, fruit and leaves in them"""
    g = np.random.default_rng(seed); h = np.ones((H, W), np.float32) * .8
    for i in range(4):
        cx = int((i + .5) * W / 4); a, b = 96, 38; m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (cx - a + b, 64 - b), (cx + a - b, 64 + b), 255, -1); cv2.circle(m, (cx - a + b, 64), b, 255, -1); cv2.circle(m, (cx + a - b, 64), b, 255, -1); r = cv2.dilate(m, np.ones((9, 9), np.uint8)) - m; h = np.where(r > 0, 1., h); h = np.where(m > 0, .04, h)
        for j in range(17): p = (int(cx + g.uniform(-a + 24, a - 24)), int(64 + g.uniform(-20, 20))); q = np.zeros((H, W), np.uint8); e = g.uniform(7, 14); cv2.ellipse(q, p, (int(e), int(e * g.uniform(.45, .95))), g.uniform(0, 180), 0, 360, 255, -1); h = np.maximum(h, np.where(m > 0, round_(q, 6) * g.uniform(.55, .95), 0))
    carved('cartouche', h, 'bookcase')
def bluewhite(W=1024, H=512, seed=503):
    """a band of clouds and a dragon's coils in cobalt between rings, waves at the foot"""
    g = np.random.default_rng(seed); f = fbm(H, W, 8, 16, seed, 3); k = np.zeros((H, W), np.float32); y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    def line(P, w, v=1.): m = np.zeros((H, W), np.uint8); [cv2.polylines(m, [(np.array(P) + [o, 0]).astype(np.int32)], False, 255, w, cv2.LINE_AA) for o in (-W, 0, W)]; return m.astype(np.float32) / 255 * v
    for yy, w, v in ((26, 5, .9), (44, 2, .7), (H - 20, 6, .9), (H - 40, 2, .6)): k = np.maximum(k, ((np.abs(y - yy) < w) * v).astype(np.float32))
    k = np.maximum(k, np.where((y > H - 150) & (y < H - 44), np.clip(1 - np.abs(((np.hypot((x % 64) - 32, (y - (H - 44)) * 1.0) / 13) % 1) - .5) * 4.4, 0, 1) * .85, 0)); t = np.linspace(0, 1, 160); body = np.stack([t * W, 220 + 62 * np.sin(t * 2 * np.pi * 3)], 1); k = np.maximum(k, line(body, 30, .55)); k = np.maximum(k, line(body, 6, 1.))
    for i in range(0, 160, 3): p, q = body[i], body[min(i + 1, 159)]; d = (q - p) / (np.linalg.norm(q - p) + 1e-6); n = np.array([-d[1], d[0]]); k = np.maximum(k, line([p + n * 15, p + n * 26 + d * 6], 4, .95))
    for i in range(24):
        cx, cy = g.uniform(0, W), g.uniform(74, 330); s = g.uniform(.6, 1.2)
        for j in range(4): a = np.linspace(0, 5.2, 24); r = s * 17 * (1 - a / 7.); k = np.maximum(k, line(np.stack([cx + j * 21 * s + r * np.cos(a), cy + (j % 2) * 9 * s + r * np.sin(a)], 1), 4, .75))
    k = cv2.GaussianBlur(k, (0, 0), 1.5) * (.72 + .55 * f); im = mix(mix(hexc('f1f2ee'), hexc('dfe6ea'), f), hexc('27407e'), np.clip(k, 0, 1)); save('bluewhite', im, 88)
if __name__ == '__main__': frieze(); cartouche(); bluewhite(); cv2.imwrite('/tmp/alt.png', np.vstack([cv2.imread(f'{vt.OUT}/{n}.webp')[:h] for n, h in (('frieze', 160), ('cartouche', 128), ('bluewhite', 512))]))
