"""The creases in the folding chair's seat, read off his own picture of the morning of 22/11/2020: IMG_4538 laid flat on the pad (its four corners
in the picture; IMG_4539 has the same creases from farther off), the light it mirrors turned into slopes (the vinyl shines where it leans to the window), the slopes
into heights. What the chair's leg hides, and where the window's own edges are mirrored in it, is carried on from the rest (GUESSED).

    python3 seat.py <folder with the photographs>     → ../../world/seat.webp, a normal map 0.4 m square: across the pad (u, the side by the window first), its back at the top

The photograph is not in the repository."""
import os, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); N, RES, W, L, HEAD = 400, .001, .357, .37, np.radians(97.9)
CORNERS = [(424, 1532.5), (728, 1534.7), (672.6, 1731.6), (278, 1731.6)]                     # rear and front on the far side, front and rear on the near one


def at(x, z): return [(x + .2) / RES, (z + .2) / RES]


if __name__ == '__main__':
    M = cv2.getPerspectiveTransform(np.float32(CORNERS), np.float32([at(-W / 2, L / 2), at(-W / 2, -L / 2), at(W / 2, -L / 2), at(W / 2, L / 2)]))
    im = cv2.warpPerspective(cv2.imread(os.path.join(sys.argv[1], 'IMG_4538.jpg')), M, (N, N), flags=cv2.INTER_AREA).astype(np.float32) / 255; g = cv2.GaussianBlur((im @ np.float32([.2, .5, .3])) ** 2.2, (0, 0), .7)
    # what is the pad, what of it can be seen, and clear of the edges mirrored in it
    m = np.zeros((N, N), np.uint8); x0, y0 = at(-W / 2 + .009, -L / 2 + .011); x1, y1 = at(W / 2 - .008, L / 2 - .008); r = 26; pts = [[int(round(cx + np.cos(a) * r)), int(round(cy + np.sin(a) * r))] for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)) for a in np.radians(np.linspace(a0, a0 + 90, 9))]; cv2.fillPoly(m, [np.array(pts)], 255)
    if len(sys.argv) > 2: cv2.imwrite(sys.argv[2], np.clip(im * 1.5 * 255, 0, 255).astype(np.uint8))
    cv2.fillPoly(m, [np.array([[400, 236], [158, 400], [400, 400]])], 0)
    for a, b, t in (((343, 0), (331, 188), 11), ((87, 0), (84, 150), 9)): cv2.line(m, a, b, 0, t)
    ok = (m > 0).astype(np.float32); lo = lambda s: cv2.GaussianBlur(g * ok, (0, 0), s) / (cv2.GaussianBlur(ok, (0, 0), s) + 1e-4); low = np.clip((np.arange(N) - 205) / 25, 0, 1)[:, None].astype(np.float32); q = np.clip(g / (lo(15) * (1 - low) + lo(5.5) * low + 2e-4) - 1, -.6, .8) * ok;          # (over its back half lie the soft shadows of the chair's own tubes)
    cover = cv2.GaussianBlur(cv2.erode(m, np.ones((9, 9), np.uint8)).astype(np.float32) / 255, (0, 0), 3)
    # the rest from pieces of what shows
    G = np.random.default_rng(3); acc, wt = np.zeros_like(q), np.zeros_like(q) + 1e-4; ph = 70; win = np.outer(np.hanning(ph + 2)[1:-1], np.hanning(ph + 2)[1:-1]).astype(np.float32)
    for y in range(-ph // 2, N, ph // 2):
        for x in range(-ph // 2, N, ph // 2):
            i, j = G.integers(200, 330 - ph), G.integers(40, 250 - ph); p = q[i:i + ph, j:j + ph]; p = p[::-1] if G.random() < .5 else p; b0, a0, b1, a1 = max(0, y), max(0, x), min(N, y + ph), min(N, x + ph)
            if b1 > b0 and a1 > a0: acc[b0:b1, a0:a1] += (p * win)[b0 - y:b1 - y, a0 - x:a1 - x]; wt[b0:b1, a0:a1] += win[b0 - y:b1 - y, a0 - x:a1 - x] ** 2
    q = q * cover + acc / np.sqrt(wt) * (1 - cover) * .7
    # along the way to the window the slope is known, across it the heights are held smooth
    lx, lz, K, pad = -np.sin(HEAD), -np.cos(HEAD), 4.2, 100; R = np.pad(q, pad, mode='reflect'); H = R.shape[0]; FX, FZ = np.meshgrid(*[np.fft.fftfreq(H, RES) * 2 * np.pi] * 2); wl, wp = FX * lx + FZ * lz, -FX * lz + FZ * lx
    t = np.real(np.fft.ifft2(np.conj(1j * wl) * np.fft.fft2(-R / K) / (wl ** 2 + .1 * wp ** 2 + (2 * np.pi / .12) ** 2 * .2 + 1e-9)))[pad:-pad, pad:-pad].astype(np.float32)
    gz, gx = np.gradient(t, RES); n = np.stack([-gx, -gz, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); out = os.path.join(HERE, '..', '..', 'world', 'seat.webp')          # (v grows towards the back, as the page lays it)
    cv2.imwrite(out, np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)[::-1, :, ::-1], [cv2.IMWRITE_WEBP_QUALITY, 90]); print('heights, mm (1st, 99th of a hundred):', (np.percentile(t, [1, 99]) * 1000).round(2), '·', os.path.getsize(out) // 1024, 'KB')
    if len(sys.argv) > 2: cv2.imwrite(sys.argv[2].replace('.', '_q.'), np.hstack([np.clip(im * 1.5 * 255, 0, 255).astype(np.uint8), cv2.cvtColor(m, cv2.COLOR_GRAY2BGR), np.dstack([np.clip(q * 200 + 128, 0, 255).astype(np.uint8)] * 3), cv2.imread(out)]))
