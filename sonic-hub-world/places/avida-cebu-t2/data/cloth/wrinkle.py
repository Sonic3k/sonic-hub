"""The creases on his fitted sheet, read off his own pictures of the morning of 22/11/2020: IMG_4537 and IMG_4539 laid back on the
mattress's top, 0.4975 m up (their cameras: EVIDENCE.md; there, and at no other height, the two lay each crease in the same place), the light they catch turned into slopes (the cloth is brighter where it leans to
the window), the slopes into heights. Where the heap, the pillows and the towel hide the bed the same cotton is carried on,
fainter, from pieces of the part that shows (GUESSED).

    python3 wrinkle.py <folder with the photographs> <cams.json>     → build/wrinkle.npz

The photographs are not in the repository; the heights it wrote are (../../world/crease.webp and in ../../world/cloth.bin)."""
import json, os, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); RES = .0025; X0, X1, Z0, Z1 = .13, 2.01, .46, 1.96
w, h = int((X1 - X0) / RES), int((Z1 - Z0) / RES); xx, zz = np.meshgrid(X0 + (np.arange(w) + .5) * RES, Z0 + (np.arange(h) + .5) * RES)


def flat(photo, cam):
    """the picture as seen from straight above, on the plane of the mattress's top"""
    im = cv2.imread(photo); q = np.array(cam['quat']); x, y, z, s = q; R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * s), 2 * (x * z + y * s)], [2 * (x * y + z * s), 1 - 2 * (x * x + z * z), 2 * (y * z - x * s)], [2 * (x * z - y * s), 2 * (y * z + x * s), 1 - 2 * (x * x + y * y)]])
    d = (np.stack([xx, np.full_like(xx, .4975), zz], -1) - cam['pos']) @ R; f = im.shape[0] / 2 / np.tan(np.radians(cam['fov'] / 2)); u = im.shape[1] / 2 - f * d[..., 0] / d[..., 2]; v = im.shape[0] / 2 + f * d[..., 1] / d[..., 2]
    return cv2.remap(im, u.astype(np.float32), v.astype(np.float32), cv2.INTER_CUBIC, borderValue=(0, 0, 0)).astype(np.float32)


def area(*ps):
    m = np.zeros((h, w), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.round((np.array(p) - [X0, Z0]) / RES).astype(np.int32)], 255)
    return m


def ratio(I, m):
    """how much brighter than round about, where the bare sheet shows"""
    g = cv2.cvtColor(I / 255, cv2.COLOR_BGR2GRAY) ** 2.2; k = (m > 0).astype(np.float32); s = .038 / RES; lo = cv2.GaussianBlur(g * k, (0, 0), s) / (cv2.GaussianBlur(k, (0, 0), s) + 1e-4)
    return np.clip(g / (lo + 1e-4) - 1, -.7, .9) * (m > 0), cv2.GaussianBlur(cv2.erode(m, np.ones((19, 19), np.uint8)).astype(np.float32) / 255, (0, 0), 6)


if __name__ == '__main__':
    cams = json.load(open(sys.argv[2])); A, B = [flat(os.path.join(sys.argv[1], n + '.jpg'), cams[n]) for n in ('IMG_4537', 'IMG_4539')]
    rA, eA = ratio(A, area([(1.05, 1.96), (1.005, 1.82), (1.01, 1.7), (.94, 1.6), (.92, 1.51), (1.0, 1.475), (1.08, 1.445), (1.12, 1.4), (1.22, 1.375), (1.3, 1.29), (1.42, 1.235), (1.52, 1.155), (1.58, 1.225), (1.66, 1.295), (1.75, 1.315), (1.85, 1.275), (1.92, 1.175), (1.985, 1.05), (1.985, 1.96)], [(1.6, .64), (1.975, .64), (1.985, .72), (1.9, .73), (1.8, .77), (1.62, .74)]))
    rB, eB = ratio(B, area([(.9, 1.955), (.89, 1.92), (1.01, 1.8), (.93, 1.62), (.82, 1.48), (.98, 1.49), (1.1, 1.41), (1.25, 1.37), (1.42, 1.23), (1.52, 1.15), (1.62, 1.29), (1.72, 1.33), (1.85, 1.28), (1.95, 1.13), (1.98, 1.955)]))
    wB = eB * (1 - eA); r = cv2.GaussianBlur(rA * eA + rB * wB, (0, 0), .8); cover = np.clip(eA + wB, 0, 1)
    src = r[int((1.38 - Z0) / RES):int((1.73 - Z0) / RES), int((1.36 - X0) / RES):int((1.96 - X0) / RES)]; G = np.random.default_rng(6); acc, wt = np.zeros_like(r), np.zeros_like(r) + 1e-4; ph, pw = 120, 150; win = np.outer(np.hanning(ph + 2)[1:-1], np.hanning(pw + 2)[1:-1]).astype(np.float32)
    for y in range(-ph // 2, h, ph // 2):
        for x in range(-pw // 2, w, pw // 2):
            i, j = G.integers(0, src.shape[0] - ph), G.integers(0, src.shape[1] - pw); q = src[i:i + ph, j:j + pw]; q = -q[::-1, ::-1] if G.random() < .4 else q; y0, x0, y1, x1 = max(0, y), max(0, x), min(h, y + ph), min(w, x + pw)
            if y1 > y0 and x1 > x0: acc[y0:y1, x0:x1] += (q * win)[y0 - y:y1 - y, x0 - x:x1 - x]; wt[y0:y1, x0:x1] += win[y0 - y:y1 - y, x0 - x:x1 - x] ** 2
    r = r + acc / np.sqrt(wt) * (1 - cover) * .45
    # along the light (from the window: up the bed and a little to the right) the slope is known; across it the heights are held smooth
    lx, lz, K, pad = .42, -.9075, 1.25, 200; R = np.pad(r, pad, mode='reflect'); H, W = R.shape; FX, FZ = np.meshgrid(np.fft.fftfreq(W, RES) * 2 * np.pi, np.fft.fftfreq(H, RES) * 2 * np.pi); wl, wp = FX * lx + FZ * lz, -FX * lz + FZ * lx
    t = np.real(np.fft.ifft2(np.conj(1j * wl) * np.fft.fft2(-R / K) / (wl ** 2 + .07 * wp ** 2 + (2 * np.pi / .30) ** 2 * .10 + 1e-9)))[pad:-pad, pad:-pad].astype(np.float32)
    os.makedirs(os.path.join(HERE, 'build'), exist_ok=True); np.savez_compressed(os.path.join(HERE, 'build', 'wrinkle.npz'), height=t, box=np.array([X0, X1, Z0, Z1, RES], np.float32)); print('heights, mm (1st, 99th of a hundred):', (np.percentile(t, [1, 99]) * 1000).round(1))
