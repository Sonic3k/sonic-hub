"""the alleys' floor: concrete poured in place, trowelled and patched, with hair cracks, damp and dust: tex/lanecon.webp, five metres square, joining at its edges"""
import numpy as np, cv2
N = 1024; r = np.random.default_rng(7)
def noise(n, s=1.):
    a = r.random((n, n)).astype(np.float32); a = np.tile(a, (3, 3)); a = cv2.resize(a, (3 * N, 3 * N), interpolation=cv2.INTER_CUBIC)[N:2 * N, N:2 * N]; return (a - .5) * s
v = 158 + noise(4, 16) + noise(9, 13) + noise(24, 10) + noise(70, 9) + noise(210, 12) + noise(512, 13) + r.normal(0, 3.2, (N, N)).astype(np.float32); im = np.stack([v * .955, v * .985, v * 1.0], -1)
def seam(draw):
    for dx in (-N, 0, N):
        for dy in (-N, 0, N): draw(dx, dy)
m = np.zeros((N, N), np.float32)
for i in range(11):                                              # hair cracks that wander and fork
    p = r.uniform(0, N, 2); a = r.uniform(0, 6.28); P = [p.copy()]
    for _ in range(int(r.integers(14, 40))): a += r.normal(0, .42); p = p + 11 * np.array([np.cos(a), np.sin(a)]); P.append(p.copy())
    P = np.array(P); w = 1 if i % 3 else 2; seam(lambda dx, dy: cv2.polylines(m, [np.round(P + [dx, dy]).astype(np.int32)], False, float(r.uniform(.5, 1)), w, cv2.LINE_AA))
im -= cv2.GaussianBlur(m, (0, 0), .7)[..., None] * 62
for i in range(9):                                               # patches of another pour, a shade off
    c = r.uniform(0, N, 2); s = r.uniform(40, 150, 2); q = cv2.boxPoints(((float(c[0]), float(c[1])), (float(s[0]), float(s[1])), float(r.uniform(-12, 12)))); k = np.zeros((N, N), np.float32); seam(lambda dx, dy: cv2.fillPoly(k, [np.round(q + [dx, dy]).astype(np.int32)], 1.)); e = cv2.GaussianBlur(k, (0, 0), 1.3); im += e[..., None] * r.uniform(-13, 11); ed = np.abs(e - cv2.GaussianBlur(k, (0, 0), 3.)); im -= ed[..., None] * 30
s = np.zeros((N, N), np.float32)
for i in range(70): c = r.uniform(0, N, 2); d = r.uniform(3, 26); seam(lambda dx, dy: cv2.ellipse(s, (int(c[0] + dx), int(c[1] + dy)), (int(d), int(d * r.uniform(.5, 1))), float(r.uniform(0, 180)), 0, 360, float(r.uniform(.2, .8)), -1))
im -= cv2.GaussianBlur(s, (0, 0), 5)[..., None] * np.array([17, 15, 13])
for i in range(500): x, y = r.integers(0, N, 2); cv2.circle(im, (int(x), int(y)), int(r.integers(1, 3)), tuple(float(q) for q in np.array([1, 1.02, 1.05]) * r.uniform(105, 205)), -1, cv2.LINE_AA)
cv2.imwrite('tex/lanecon.webp', np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82]); import os; print(os.path.getsize('tex/lanecon.webp'), im.mean((0, 1)))
