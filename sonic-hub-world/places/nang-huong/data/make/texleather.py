"""the leather's picture: a soft mottling, fine pores, long creases that run together (512 × 512, half a metre)"""
import numpy as np, cv2
def fbm(n, f, seed, oct=5, stretch=(1, 1)):
    r = np.random.default_rng(seed); o = np.zeros((n, n), np.float32); a = 1.
    for i in range(oct):
        m0, m1 = max(2, int(f * 2 ** i * stretch[0])), max(2, int(f * 2 ** i * stretch[1])); q = r.standard_normal((m0, m1)).astype(np.float32); q = np.pad(q, 3, mode='wrap'); s0, s1 = n / m0, n / m1; y, x = np.meshgrid((np.arange(n) + .5) / s0 + 2.5, (np.arange(n) + .5) / s1 + 2.5, indexing='ij'); o += a * cv2.remap(q, x.astype(np.float32), y.astype(np.float32), cv2.INTER_CUBIC); a *= .55
    return o / o.std()
def soft(a, s): q = int(s * 4) + 2; return cv2.GaussianBlur(np.pad(a, q, mode='wrap'), (0, 0), s)[q:-q, q:-q]
def normal(h, k): gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; z = np.ones_like(h); l = np.sqrt(gx * gx + gy * gy + 1); return np.stack([-gx / l, gy / l, z / l], -1)
if __name__ == '__main__':
    n = 512; w = fbm(n, 3, 1, 3) * 9; w2 = fbm(n, 3, 2, 3) * 9; y, x = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); base = fbm(n, 4, 3, 6, (1.7, 1)); W = cv2.remap(base, ((x + w) % n).astype(np.float32), ((y + w2) % n).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); cr = np.exp(-(W / .055) ** 2) * np.clip(fbm(n, 3, 5, 2) * .5 + .35, 0, 1); cr = soft(cr.astype(np.float32), .9)
    por = soft(np.random.default_rng(4).standard_normal((n, n)).astype(np.float32), 1.1); por /= por.std(); h = -1.6 * cr + .16 * por + .5 * fbm(n, 5, 6, 3); N = normal(h, .55); cv2.imwrite('tex/leather_n.webp', np.clip((N[..., ::-1] * .5 + .5) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 84])
    v = 1 + .010 * fbm(n, 3, 7, 4) - .055 * cr + .006 * por; c = np.array([236, 236, 236]) * np.clip(v, .6, 1.08)[..., None]; cv2.imwrite('tex/leather.webp', np.clip(c, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])
