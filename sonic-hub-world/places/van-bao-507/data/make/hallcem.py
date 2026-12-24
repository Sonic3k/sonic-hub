"""the halls' worn screed out of the film, laid flat, its light evened out, made to repeat: tex/hall3cem.webp (3110: 171-174 s), tex/hall2cem.webp (3110: 196-198 s)"""
import sys; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm'); import numpy as np, cv2, hallcam; from sfit import K, D
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, None) ** (1 / 2.4) - .055)
BAD = dict(hall2cem=[(-2.7, -11.65, -2.22, -11.0, 1.0, -.35), (-.42, -13.7, .0, -12.86, -.9, .55), (-.24, -13.7, 0, -11., -.35, .0)], hall3cem=[(-.62, -13.7, -.3, -12.98, -.8, .3)])
H = hallcam.halls_(); px = 2.02 / 1024
def ortho(h, d, n, x0, x1, z0, z1):
    img = cv2.imread(f'/home/claude/vb/sfm/h/{d}/img/{n:05d}.jpg'); X, Z = np.meshgrid(np.arange(x0, x1, px) + px / 2, np.arange(z0, z1, px) + px / 2); P = np.stack([X, np.zeros_like(X), Z], -1).reshape(-1, 3); W = (P - h.at) / h.k @ h.S + h.o; R, t, _ = h.F[n]; q = W @ R.T + t; uv = cv2.projectPoints((q / np.maximum(q[:, 2:], 1e-3)).reshape(-1, 1, 3), np.zeros(3), np.zeros(3), K, D)[0].reshape(*X.shape, 2).astype(np.float32); return cv2.remap(img, uv[..., 0], uv[..., 1], cv2.INTER_CUBIC)
def repeat(a, m=170):
    """opposite edges led into each other: what lies beyond an edge fades over what lies before the other"""
    for ax in (0, 1):
        a = np.moveaxis(a, ax, 0); n = len(a) - m; w = np.linspace(0, 1, m)[:, None, None]; w = w * w * (3 - 2 * w); b = a[:n].copy(); b[:m] = a[:m] * w + a[n:] * (1 - w); a = np.moveaxis(b, 0, ax)
    return a
if __name__ == '__main__':
    import os
    for name, k, d, n, x0, z0, tone in (('hall3cem', 3, 'three', (5171, 5142), -2.80, -13.55, (.262, .252, .243)), ('hall2cem', 2, 'two', (5850, 5793, 5770), -2.48, -13.52, (.262, .243, .232))):
        h = H[k][0]; F = sorted(h.F); S = 1024 + 170; L = w = None
        for n_ in n:                                                              # the frames one after the other, each lit like what lies there already
            o = ortho(h, d, min(F, key=lambda q: abs(q - n_)), x0, x0 + S * px, z0, z0 + S * px)[:S, :S]; m = cv2.erode((o.sum(2) > 6).astype(np.uint8), np.ones((9, 9), np.uint8), borderValue=1) > 0; l = lin(o.astype(np.float32) / 255) + .002; v = np.clip(cv2.distanceTransform(np.pad(m, 1, constant_values=True).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1] / 90, 0, 1)
            if L is None: L, w = l * v[..., None], v; continue
            b = (w > .9) & m; g = np.exp(np.median(np.log((L / np.maximum(w, 1e-3)[..., None])[b] / l[b]), 0)); a = np.minimum(v, 1 - w) + 1e-4 * m; L = L + l * g * a[..., None]; w = w + a
        L = (L / np.maximum(w, 1e-6)[..., None]).astype(np.float32)
        for a0, b0, a1, b1, dx, dz in BAD.get(name, ()):                          # what stands on the floor there: another piece of it laid over, let in softly
            X, Z = np.meshgrid(x0 + (np.arange(S) + .5) * px, z0 + (np.arange(S) + .5) * px); f = np.clip(np.minimum(np.minimum(X - a0, a1 - X), np.minimum(Z - b0, b1 - Z)) / .07 + 1, 0, 1)[..., None]; q = np.roll(L, (-int(dz / px), -int(dx / px)), (0, 1)); r = (f[..., 0] > .02) & (f[..., 0] < .9); q = q * np.exp(np.median(np.log(L[r] / q[r]), 0)); L = L * (1 - f) + q * f
        L = L.astype(np.float32); print('open', round(float((w < 1e-5).mean()), 3)); o = (srgb(L.clip(0, 1)) * 255).astype(np.uint8); g = np.log(L.mean(2) + .004); low = cv2.GaussianBlur(g, (0, 0), .42 / px); f = np.exp(np.clip((g - low) * 1.15, -1.1, .85)); hue = L / L.mean(2, keepdims=True); hue = hue / cv2.GaussianBlur(hue, (0, 0), .5 / px)
        a = f[..., None] * hue; a = repeat(a); a = a / a.mean((0, 1)) * np.array(tone[::-1]); a = (srgb(a.clip(0, 1)) * 255).astype(np.uint8); a = cv2.resize(a, (1024, 1024), interpolation=cv2.INTER_AREA); cv2.imwrite(f'tex/{name}.webp', a, [cv2.IMWRITE_WEBP_QUALITY, 86]); print(name, n, a.reshape(-1, 3).mean(0)[::-1].round(), a.std().round(1)); cv2.imwrite(f'/home/claude/vb/sheets/h/{name}.jpg', np.hstack([cv2.resize(o, (700, 700)), cv2.resize(np.tile(a, (2, 2, 1)), (700, 700), interpolation=cv2.INTER_AREA)]))
