"""The creases on his fitted sheet, read off his own pictures of the morning of 22/11/2020: IMG_4537 and IMG_4539 laid back on the
mattress's top, 0.533 m up (their cameras: EVIDENCE.md; there, and at no other height, the two lay each crease in the same place), and IMG_4538 and IMG_4539 on
its side at the foot; the light they catch turned into slopes (the cloth is brighter where it leans to the window), the slopes into heights. Where the heap, the pillows and the towel on it hide the bed the same cotton is carried on,
fainter, from pieces of the part that shows (GUESSED).

    python3 wrinkle.py <folder with the photographs> <cams.json>     → build/wrinkle.npz

The photographs are not in the repository; the heights it wrote are (../../world/crease.webp and in ../../world/cloth.bin)."""
import json, os, sys
import cv2, numpy as np
from scenes import NOW

HERE = os.path.dirname(os.path.abspath(__file__)); RES = .0015; TOP = .5345; X0, X1, Z0, Z1 = NOW['x0'], NOW['x1'] + .01, NOW['z0'], NOW['z1'] + .008
w, h = int((X1 - X0) / RES), int((Z1 - Z0) / RES); xx, zz = np.meshgrid(X0 + (np.arange(w) + .5) * RES, Z0 + (np.arange(h) + .5) * RES)


def flat(photo, cam, at=None):
    """the picture as seen from straight above, on the plane of the mattress's top (or on any other points: `at`)"""
    im = cv2.imread(photo); q = np.array(cam['quat']); x, y, z, s = q; R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * s), 2 * (x * z + y * s)], [2 * (x * y + z * s), 1 - 2 * (x * x + z * z), 2 * (y * z - x * s)], [2 * (x * z - y * s), 2 * (y * z + x * s), 1 - 2 * (x * x + y * y)]])
    d = ((np.stack([xx, np.full_like(xx, TOP), zz], -1) if at is None else at) - cam['pos']) @ R; f = im.shape[0] / 2 / np.tan(np.radians(cam['fov'] / 2)); a, b = -d[..., 0] / d[..., 2], d[..., 1] / d[..., 2]; g = 1 + cam.get('kd', 0) * (a * a + b * b); u = im.shape[1] / 2 + f * a * g; v = im.shape[0] / 2 + f * b * g
    return cv2.remap(im, u.astype(np.float32), v.astype(np.float32), cv2.INTER_CUBIC, borderValue=(0, 0, 0)).astype(np.float32)


def area(*ps):
    m = np.zeros((h, w), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.round((np.array(p) - [X0, Z0]) / RES).astype(np.int32)], 255)
    return m


def ratio(I, m):
    """how much brighter than round about, where the bare sheet shows"""
    g = cv2.cvtColor(I / 255, cv2.COLOR_BGR2GRAY) ** 2.2; k = (m > 0).astype(np.float32); s = .038 / RES; q_ = .0025 / RES; lo = cv2.GaussianBlur(g * k, (0, 0), s) / (cv2.GaussianBlur(k, (0, 0), s) + 1e-4)
    return np.clip(g / (lo + 1e-4) - 1, -.7, .9) * (m > 0), cv2.GaussianBlur(cv2.erode(m, np.ones((2 * int(9 * q_) + 1,) * 2, np.uint8)).astype(np.float32) / 255, (0, 0), 6 * q_)


def foot(folder, cams):
    """the side at the foot, laid flat (z down, how far under the edge along): brighter and darker along the bed, from the light of the window that strokes it → heights out of its plane, how surely"""
    n = int(.21 / RES); s, z = np.meshgrid((np.arange(n) + .5) * RES, zz[:, 0]); at = np.stack([np.full_like(s, NOW['x1'] + .008), TOP - .002 - s, z], -1); m = ((s > .012) & (s < .165) & (z > 1.0) & (z < Z1 - .055)).astype(np.float32); R = np.zeros_like(s, np.float32)
    for k, a in (('IMG_4538', .5), ('IMG_4539', .5)):
        g = cv2.cvtColor(flat(os.path.join(folder, k + '.jpg'), cams[k], at) / 255, cv2.COLOR_BGR2GRAY) ** 2.2; b = lambda q, x, y: cv2.GaussianBlur(q, (0, 0), sigmaX=x / RES, sigmaY=y / RES); R += a * np.clip(g / (b(g * m, .03, .05) / (b(m, .03, .05) + 1e-4) + 1e-4) - 1, -.5, .6) * m
    R = cv2.GaussianBlur(R, (0, 0), sigmaX=1.2, sigmaY=2.5); p = int(.3 / RES); Q = np.pad(R, p, mode='reflect'); FX, FZ = np.meshgrid(np.fft.fftfreq(Q.shape[1], RES) * 2 * np.pi, np.fft.fftfreq(Q.shape[0], RES) * 2 * np.pi)
    t = np.real(np.fft.ifft2(np.conj(-1j * FZ) * np.fft.fft2(-Q / 2.2) / (FZ ** 2 + .05 * FX ** 2 + (2 * np.pi / .25) ** 2 * .10 + 1e-9)))[p:-p, p:-p].astype(np.float32); return t, cv2.GaussianBlur(m, (0, 0), .009 / RES)


def over(t, box, res, pad=.23):
    """the heights carried on over the mattress's edges and down its sides: each crease goes on as it came, and dies out within a hand's breadth (IMG_4537: over the long
    side by the table they hook down so; the others GUESSED after it)"""
    k = int(round(pad / res)); q = np.pad(t, k, mode='reflect'); y, x = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.maximum(np.maximum(k - x, x - (q.shape[1] - 1 - k)), np.maximum(k - y, y - (q.shape[0] - 1 - k))).clip(0) * res
    return (q * np.exp(-(d / .045) ** 1.3)).astype(np.float32), box[0] - k * res, box[1] + k * res, box[2] - k * res, box[3] + k * res


if __name__ == '__main__':
    cams = json.load(open(sys.argv[2])); A, B = [flat(os.path.join(sys.argv[1], n + '.jpg'), cams[n]) for n in ('IMG_4537', 'IMG_4539')]
    rA, eA = ratio(A, area([(1.12, 2.055), (1.07, 1.95), (1.07, 1.84), (.99, 1.77), (.93, 1.66), (.95, 1.625), (1.1, 1.615), (1.17, 1.55), (1.28, 1.52), (1.33, 1.45), (1.44, 1.375), (1.52, 1.26), (1.56, 1.25), (1.63, 1.32), (1.7, 1.385), (1.78, 1.41), (1.87, 1.385), (1.93, 1.3), (1.98, 1.2), (2.035, 1.12), (2.055, 1.12), (2.055, 2.055)], [(1.56, .715), (2.02, .715), (2.04, .82), (1.93, .81), (1.8, .835), (1.65, .85), (1.57, .83)]))
    rB, eB = ratio(B, area([(.99, 2.055), (1.08, 1.96), (1.09, 1.9), (1.0, 1.8), (.93, 1.7), (.9, 1.65), (1.02, 1.64), (1.13, 1.58), (1.22, 1.56), (1.32, 1.49), (1.44, 1.41), (1.5, 1.28), (1.55, 1.22), (1.6, 1.3), (1.7, 1.4), (1.77, 1.45), (1.86, 1.39), (1.93, 1.29), (1.98, 1.19), (2.04, 1.12), (2.055, 1.12), (2.055, 2.055)]))
    wB = eB * (1 - eA); r = cv2.GaussianBlur(rA * eA + rB * wB, (0, 0), .8); cover = np.clip(eA + wB, 0, 1)
    (a, c), (b, d) = (1.42, 1.47), (2.03, 1.8); src = r[int((c - Z0) / RES):int((d - Z0) / RES), int((a - X0) / RES):int((b - X0) / RES)]; G = np.random.default_rng(6); acc, wt = np.zeros_like(r), np.zeros_like(r) + 1e-4; ph, pw = int(.3 / RES), int(.375 / RES); win = np.outer(np.hanning(ph + 2)[1:-1], np.hanning(pw + 2)[1:-1]).astype(np.float32)
    for y in range(-ph // 2, h, ph // 2):
        for x in range(-pw // 2, w, pw // 2):
            i, j = G.integers(0, src.shape[0] - ph), G.integers(0, src.shape[1] - pw); q = src[i:i + ph, j:j + pw]; q = -q[::-1, ::-1] if G.random() < .4 else q; y0, x0, y1, x1 = max(0, y), max(0, x), min(h, y + ph), min(w, x + pw)
            if y1 > y0 and x1 > x0: acc[y0:y1, x0:x1] += (q * win)[y0 - y:y1 - y, x0 - x:x1 - x]; wt[y0:y1, x0:x1] += win[y0 - y:y1 - y, x0 - x:x1 - x] ** 2
    r = r + acc / np.sqrt(wt) * (1 - cover) * .45
    # along the light (from the window: up the bed and a little to the right) the slope is known; across it the heights are held smooth
    lx, lz, K, pad = .42, -.9075, 1.25, int(.5 / RES); R = np.pad(r, pad, mode='reflect'); H, W = R.shape; FX, FZ = np.meshgrid(np.fft.fftfreq(W, RES) * 2 * np.pi, np.fft.fftfreq(H, RES) * 2 * np.pi); wl, wp = FX * lx + FZ * lz, -FX * lz + FZ * lx
    t = np.real(np.fft.ifft2(np.conj(1j * wl) * np.fft.fft2(-R / K) / (wl ** 2 + .07 * wp ** 2 + (2 * np.pi / .30) ** 2 * .10 + 1e-9)))[pad:-pad, pad:-pad].astype(np.float32)
    side, sure = foot(sys.argv[1], cams); os.makedirs(os.path.join(HERE, 'build'), exist_ok=True); np.savez_compressed(os.path.join(HERE, 'build', 'wrinkle.npz'), height=t, foot=side, sure=sure, box=np.array([X0, X1, Z0, Z1, RES], np.float32)); print('heights, mm (1st, 99th of a hundred):', (np.percentile(t, [1, 99]) * 1000).round(1))
