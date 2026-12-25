"""the bathroom's tiles after the film of 2/2023: 25 by 40 cm, white over beige with hair-thin joints; the band between them of dark
squares with a scroll and pale tiles with two slots; the floor's brownish tiles"""
from tex import *
def wall(n, a, b, dark, seed, S=512, bump=False):
    """two tiles beside each other, .50 by .40 m"""
    H = int(S * .8); f = fbm(H, S, 5, 6, seed, 4); y, x = np.mgrid[0:H, 0:S].astype(np.float32); e = np.minimum(np.minimum(x % (S / 2), S / 2 - 1 - x % (S / 2)), np.minimum(y, H - 1 - y)); j = np.clip(e / 1.1, 0, 1)[..., None]
    save(n, mix(hexc(a), hexc(b), f) * (1 - dark + dark * j), 86)
    if bump: save(n + '_n', normal(np.clip(e, 0, 4) + (np.sin(x * .39) * np.sin(y * .39) > .2) * .25, .4), 80)
def band(W=640, H=205):
    """one dark square (8.5 cm) and one pale tile (16.5 cm), 8 cm high"""
    im = np.zeros((H, W, 3), np.float32); im[:] = hexc('dccfb4'); w = int(W * .34); s = 4; big = np.zeros((H * s, w * s), np.uint8); c = (w * s // 2, H * s // 2); r = .40 * min(w, H) * s
    for q in range(4):                                                # a scroll in every quarter
        a = q * math.pi / 2; t = np.linspace(0, 2.2 * math.pi, 60); R = r * (.42 - .055 * t); m = np.array([math.cos(a + .78), math.sin(a + .78)]) * r * .62; p = np.c_[c[0] + m[0] + R * np.cos(t + a), c[1] + m[1] + R * np.sin(t + a)]; cv2.polylines(big, [p.astype(np.int32)], False, 255, 19, cv2.LINE_AA)
    cv2.circle(big, c, int(r * .16), 255, 16, cv2.LINE_AA); cv2.rectangle(big, (14, 14), (w * s - 14, H * s - 14), 255, 9); k = cv2.resize(big, (w, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    im[:, :w] = hexc('20222f') * (1 - k) + hexc('8f94a6') * k; g = im[:, w:].copy(); q = W - w
    cv2.rectangle(g, (12, 14), (q - 12, H - 14), tuple(float(v) for v in hexc('8a7a62')), 2, cv2.LINE_AA)
    for x in (.33, .67): cv2.rectangle(g, (int(q * x) - 38, H // 2 - 15), (int(q * x) + 38, H // 2 + 15), tuple(float(v) for v in hexc('3c332c')), -1, cv2.LINE_AA); cv2.rectangle(g, (int(q * x) - 28, H // 2 - 8), (int(q * x) + 28, H // 2 + 8), tuple(float(v) for v in hexc('9c8a6c')), -1, cv2.LINE_AA)
    im[:, w:] = g; im[:7] = im[-7:] = hexc('2a2622'); im[:, :3] = im[:, w - 2:w + 2] = hexc('6a6052'); save('bathband', im, 88)
def ground(S=512):
    f = fbm(S, S, 6, 6, 83, 4); k, e, r, u, v = tiles(S, S, 2, 2, 3, 86); save('bathfloor', mix(hexc('97795c'), mix(hexc('b98e66'), hexc('cba47c'), f * .8 + r[..., 0] * .2), np.clip(e / 1.2, 0, 1)), 86)
if __name__ == '__main__': wall('walltop', 'dfdcdf', 'eceaec', .16, 83, bump=True); wall('wallfoot', 'e2cdb8', 'ecdac7', .12, 85); band(); ground()
