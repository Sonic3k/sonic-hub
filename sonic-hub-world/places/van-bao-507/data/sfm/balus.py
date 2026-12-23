"""the balustrade of the fifth floor and the stained wall beside it, straight on, out of the frames 95.6–101.2 s (plane x = -.30): → make/pic/bal.png, z -8.6 … -3.0 across, y 1.06 … -.44 down, 420 px a metre"""
import around as A, numpy as np, cv2
v = A.YAR; ppm = 420; Z0, Z1, Y1, Y0 = -8.6, -3.0, 1.06, -.44; X = A.grid([-.30, Y1, Z0], [0, 0, 1], [0, -1, 0], Z1 - Z0, Y1 - Y0, ppm)
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, None) ** (1 / 2.4) - .055)
R = [A.rect(v, t, X) for t in (98.2, 97.4, 97.8, 98.6, 99., 99.6, 100.4, 101.2, 96.8, 96.4, 96., 95.6)]; ref = None; acc = np.zeros((*X.shape[:2], 3)); W = np.zeros(X.shape[:2]); g0 = None
for n, (im, m) in enumerate(R):
    m = cv2.erode(m.astype(np.uint8), np.ones((9, 9), np.uint8), borderValue=0) > 0; a = im.astype(np.float32); g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.5)
    if n:
        cur = (srgb(acc / np.maximum(W, 1e-6)[..., None]).clip(0, 1) * 255).astype(np.uint8); g0 = cv2.GaussianBlur(cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY), (0, 0), 1.5); both = (W > 0) & m; w = np.eye(2, 3, dtype=np.float32)
        try: cc, w = cv2.findTransformECC(g0.astype(np.float32), g.astype(np.float32), w, cv2.MOTION_AFFINE, (3, 60, 1e-5), (both * 255).astype(np.uint8), 5)
        except cv2.error as e: print(n, 'left out'); continue
        im = cv2.warpAffine(im, w, im.shape[1::-1], flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP); m = cv2.warpAffine(m.astype(np.uint8), w, im.shape[1::-1], flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP) > 0; both = (W > 0) & m; print(n, round(cc, 3), w.round(3).ravel())
    l = lin(im.astype(np.float32) / 255)
    if n: k = np.median((acc / np.maximum(W, 1e-6)[..., None])[both] / np.maximum(l[both], 1e-3), 0); l = l * k
    d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); ww = np.clip(d / 60, 0, 1) ** 2 * (1 if n < 8 else .5); acc += l * ww[..., None]; W += ww
o = acc / np.maximum(W, 1e-6)[..., None]; cv2.imwrite('/home/claude/vb/make/pic/bal.png', (srgb(o).clip(0, 1) * 255).round().astype(np.uint8)); np.save('/home/claude/vb/make/pic/bal_w.npy', W > 0)
s = (srgb(o).clip(0, 1) * 255).astype(np.uint8)
for z in np.arange(Z0, Z1, .2): x = int((z - Z0) * ppm); cv2.line(s, (x, 0), (x, 10), (0, 255, 255), 1); cv2.putText(s, f'{z:.1f}', (x + 2, 22), 0, .4, (0, 0, 255), 1)
for y in np.arange(-.4, 1.05, .1): q = int((Y1 - y) * ppm); cv2.line(s, (0, q), (10, q), (0, 255, 255), 1); cv2.putText(s, f'{y:.1f}', (12, q + 4), 0, .4, (0, 0, 255), 1)
cv2.imwrite('/home/claude/vb/sheets/bal2.jpg', s, [1, 90]); print(s.shape)
p = o[int((Y1 - .85) * ppm):int((Y1 - .1) * ppm)].mean(2).mean(0); e = np.abs(np.diff(cv2.GaussianBlur(p.astype(np.float32)[None], (0, 0), 2)[0])); i = [j for j in range(5, len(e) - 5) if e[j] == e[j - 5:j + 6].max() and e[j] > .004]; print('edges at z', [round(Z0 + j / ppm, 3) for j in i])
