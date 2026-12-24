"""what years of rain do to a wall: streaks from ledges, damp climbing from the ground, blotches; laid over the light page of what stands out of doors (colours only, one pattern whatever the hour)"""
import numpy as np, cv2
def lattice(seed, n=256):
    g = np.random.default_rng(seed); return g.random((n, n)).astype(np.float32)
_L = [lattice(i + 40) for i in range(6)]
def noise(i, a, b):
    """smooth noise 0…1 over a plane, one cell a unit"""
    n = 256; x, y = np.floor(a), np.floor(b); fx, fy = a - x, b - y; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy); x, y = x.astype(np.int64) % n, y.astype(np.int64) % n; L = _L[i]; x1, y1 = (x + 1) % n, (y + 1) % n
    return (L[y, x] * (1 - fx) + L[y, x1] * fx) * (1 - fy) + (L[y1, x] * (1 - fx) + L[y1, x1] * fx) * fy
def fbm(i, a, b, o=3): return sum(noise((i + k) % 6, a * 2 ** k + 17.3 * k, b * 2 ** k + 5.1 * k) * .5 ** k for k in range(o)) / sum(.5 ** k for k in range(o))
st = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
WALLS = ('stucco', 'greywash', 'limewhite', 'ochre', 'ochrewall', 'yellowold', 'yellowchip', 'concrete', 'oldwall', 'mint', 'skyblue', 'olive')
FLATS = ('concrete', 'pave', 'hexpave', 'asphalt', 'yardcon', 'tin', 'clay', 'oldcement', 'stucco', 'greywash')
def factor(P, N, M, mats, ground=-13.4, ledges=(), strength=1.):
    """a colour to multiply each texel's light by; ledges: heights under which streaks start (the storeys)"""
    F = np.ones((len(P), 3), np.float32); base = np.array([m.split('#')[0] for m in mats]); up = np.abs(N[:, 1]) < .5
    k = np.flatnonzero(up & np.isin(base[M], WALLS))
    if len(k):
        p, n = P[k], N[k]; h = p[:, 0] * -n[:, 2] + p[:, 2] * n[:, 0] + 31 * np.round(np.arctan2(n[:, 0], n[:, 2]) * 2); y = p[:, 1]
        s1 = fbm(0, h * 3.1, y * .16); s2 = fbm(2, h * 8.7, y * .33); far = np.full(len(k), 3.)
        for l in ledges: d = l - y; far = np.where((d > -.02) & (d < far), d, far)
        run = st(.52, .80, s1 * .62 + s2 * .38) * (1 - .62 * st(.2, 2.6, far)); blot = fbm(1, h * .55, y * .55); fine = fbm(3, h * 2.3, y * 2.3)
        damp = st(0, 1, 1 - (y - ground) / (.55 + 1.5 * fbm(4, h * .8, y * 0 + 3.3) ** 1.5)); 
        a = (1 - .40 * strength * run) * (1 + .16 * strength * (blot - .5) * 2) * (1 + .07 * (fine - .5) * 2) * (1 - .46 * strength * damp)
        F[k] = a[:, None] * (1 - strength * np.stack([.05 * run + .10 * damp, .055 * run + .03 * damp, .10 * run + .14 * damp], 1))
    k = np.flatnonzero((N[:, 1] > .5) & np.isin(base[M], FLATS))
    if len(k):
        p = P[k]; b = fbm(1, p[:, 0] * .42 + 9, p[:, 2] * .42); f = fbm(4, p[:, 0] * 1.7, p[:, 2] * 1.7); spot = st(.70, .86, fbm(5, p[:, 0] * .9, p[:, 2] * .9)); q = np.where(base[M[k]] == 'asphalt', .38, 1.); a = (1 + .20 * strength * q * (b - .5) * 2) * (1 + .10 * q * (f - .5) * 2) * (1 - .22 * strength * q * spot); F[k] = a[:, None] * (1 - np.stack([.0 * spot, .01 * spot, .03 * spot], 1))
    return F.astype(np.float32)
