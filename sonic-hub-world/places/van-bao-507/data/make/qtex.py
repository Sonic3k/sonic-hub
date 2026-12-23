# pictures for out of doors: roof tiles, awning, cage, far windows
from tex import *
def clay(S=768):
    """a metre and a fifth of clay tiles: eight rows, each lapping over the next"""
    r = np.random.default_rng(3); H = np.zeros((S, S), np.float32); im = np.zeros((S, S, 3), np.float32); ny, nx = 6, 6; h, w = S // ny, S // nx; yy, xx = np.mgrid[0:h, 0:w]; u, v = xx / w, yy / h
    for j in range(ny):
        for i in range(nx): t = r.uniform(.78, 1.12); hue = r.normal(0, .04); prof = .45 + .55 * np.sin(np.pi * u) ** .6 * 1. ; hh = v * .8 + prof * .35; x0 = (i * w + (j % 2) * w // 2) % S; idx = (np.arange(w) + x0) % S; H[np.ix_(np.arange(j * h, (j + 1) * h), idx)] = hh; c = np.array([150, 86, 70]) * t * (1 + np.array([hue, 0, -hue])); im[np.ix_(np.arange(j * h, (j + 1) * h), idx)] = c * (.55 + .45 * np.clip(v * 6, 0, 1))[..., None] * (.8 + .25 * np.sin(np.pi * u) ** .5)[..., None]
    d = fbm(S, S, 6, 6, 8, 4); im = im * (.78 + .4 * d[..., None]); dk = np.clip((fbm(S, S, 9, 9, 19, 4) - .55) * 3, 0, 1); im = mix(im, hexc('#5a4a40'), dk * .55); save('clay', im, 82); save('clay_n', normal(H * 9, 1.), 78)
def scales(S=768):
    """a metre of round-tailed tiles, eight to the row"""
    r = np.random.default_rng(5); n = 7; c = S / n; im = np.zeros((S, S, 3), np.float32); im[:] = hexc('#4a2620'); H = np.zeros((S, S), np.float32); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); rows = n * 2
    for j in range(-2, rows + 1):
        y1 = (j + 1) * S / rows + c * .55
        for i in range(-1, n + 1):
            x0 = (i + (j % 2) * .5 + .5) * c; t = np.random.default_rng((j % rows) * 50 + (i % n)).uniform(.72, 1.2); w = c * .485; top = y1 - c * 1.1; m = (abs(xx - x0) < w) & (yy > top) & ((yy < y1 - w * .75) | (((xx - x0) / w) ** 2 + ((yy - (y1 - w * .75)) / (w * .75)) ** 2 < 1)); v = np.clip((yy - top) / (y1 - top), 0, 1); im[m] = (hexc('#a04a38') * t * (.62 + .5 * v[..., None]))[m]; H[m] = (v * 1.)[m]
    d = fbm(S, S, 5, 5, 28, 4); im = im * (.78 + .42 * d[..., None]); save('scales', im, 82); save('scales_n', normal(H * 7, 1.), 78)
def stripes(S=256):
    im = np.zeros((S, S, 3), np.float32); im[:] = hexc('#ffffff'); k = (np.arange(S) // 16) % 2 == 0; im[k] = hexc('#c9d4e4'); save('stripes', im * (.93 + .1 * noise(S, S, 20, 4, 2)[..., None]), 80)
def railnet(S=256):
    a = np.zeros((S, S, 4), np.uint8); a[..., :3] = 214
    for q in range(0, S, 32): a[:, q:q + 5] = (222, 220, 212, 255); 
    for q in range(0, S, 64): a[q:q + 5] = (222, 220, 212, 255)
    cv2.imwrite('/home/claude/vb/make/tex/railnet.webp', a, [cv2.IMWRITE_WEBP_QUALITY, 80])
def far(name, frame, glass, S=256, n=4, w=.62, h=.55, seed=1):
    r = np.random.default_rng(seed); c = S // n; im = np.zeros((S, S, 3), np.float32); im[:] = hexc(frame)
    for j in range(n):
        for i in range(n): g = hexc(glass) * r.uniform(.6, 1.35); x, y = int((i + (1 - w) / 2) * c), int((j + (1 - h) / 2) * c); im[y:y + int(h * c), x:x + int(w * c)] = g
    save(name, im * (.95 + .08 * noise(S, S, 30, 30, 4)[..., None]), 84)
def stucco():
    a = cv2.imread('/home/claude/vb/make/tex/oldpaint.webp').astype(np.float32); g = a.mean(2, keepdims=True); S = a.shape[0]; b = 236 + (g - g.mean()) * .13 + (fbm(S, S, 5, 5, 41, 5)[..., None] - .5) * 26; dk = np.clip((fbm(S, S, 7, 7, 43, 5) - .58) * 4, 0, 1)[..., None]; cv2.imwrite('/home/claude/vb/make/tex/stucco.webp', np.clip(b * (1 - .06 * dk), 0, 255).repeat(3, 2).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82])
def louv(S=256, n=12):
    """slats lying over one another: twelve to half a metre"""
    y = (np.arange(S) + .5) / S * n; f = y % 1; i = (y // 1).astype(int); g = np.random.default_rng(8); a = .93 + .07 * g.random(n)[i % n]; v = np.where(f < .80, a * (.86 + .14 * f / .80), .30); v = np.where((f >= .74) & (f < .80), v * 1.06, v); im = np.repeat(np.repeat(v[:, None], S, 1)[..., None], 3, 2).astype(np.float32); im = im * (.95 + .07 * noise(S, S, 60, 3, 4)[..., None]); save('louvre', np.clip(im * 250, 0, 255), 84)
    h = np.where(f < .80, f / .80, 0.) * .5; d = np.gradient(np.repeat(cv2.GaussianBlur(np.repeat(h[:, None], 8, 1).astype(np.float32), (0, 0), .7)[:, :1], S, 1), axis=0) * 9; nn = np.dstack([np.zeros_like(d), d, np.ones_like(d)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True); save('louvre_n', (nn * .5 + .5) * 255, 88)
louv(); stucco(); clay(); scales(); stripes(); railnet(); far('winfar', '#ffffff', '#59656c', S=256, n=4)
# four storeys by four bays of the picture are one metre of uv each: laid by counts
S = 256; r = np.random.default_rng(9); im = np.zeros((S, S, 3), np.float32); im[:] = hexc('#7f9db8')
for j in range(4):
    for i in range(8): im[j * 64 + 4:j * 64 + 62, i * 32 + 2:i * 32 + 31] = hexc('#6f93b4') * r.uniform(.88, 1.12)
    im[j * 64:j * 64 + 4] = hexc('#c9d3da')
save('glasswall', im, 84)
