"""python3 palmpics.py : a royal palm's frond (rfrond) and a fan palm's leaf (fanleaf), drawn → tex/*.webp, with their cut"""
import numpy as np, cv2
def blade(im, al, P, w0, w1, c, S):
    """a leaflet along points P, w0 wide at its foot, w1 at its tip"""
    P = np.array(P, float); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; w = np.linspace(w0, w1, len(P))[:, None] / 2
    q = np.concatenate([P + n * w, (P - n * w)[::-1]]); q = (q * S * 16).astype(np.int32); cv2.fillPoly(im, [q], c, cv2.LINE_AA, 4); cv2.fillPoly(al, [q], 255, cv2.LINE_AA, 4)
def save(name, im, al, W, H):
    a = cv2.resize(al, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); m = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); k = cv2.GaussianBlur((al > 0).astype(np.float32), (0, 0), 9); b = cv2.GaussianBlur(im.astype(np.float32) * (al > 0)[..., None], (0, 0), 9) / np.maximum(k, 1e-3)[..., None]; b = cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA); f = (a / 255.)[..., None]
    o = np.where(f > .02, m, b); o = np.where((f > .02) & (f < .98), b * (1 - f) + m * f, o); cv2.imwrite(f'tex/{name}.webp', np.dstack([o.clip(0, 255), a.clip(0, 255)]).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82])
def frond(W=1024, H=320, S=3, seed=4):
    g = np.random.default_rng(seed); im = np.zeros((H * S, W * S, 3), np.uint8); al = np.zeros((H * S, W * S), np.uint8); n = 74
    for layer in (0, 1):
        for i in range(n):
            t = .035 + .94 * (i + g.uniform(-.3, .3)) / n; x = t * W; L = H * .5 * (.50 + .52 * np.sin(np.pi * min(1, t * 1.05 + .08)) ** .8) * (1 - .55 * max(0, t - .78) / .22)
            for s in (-1, 1):
                a = np.radians(64 - 36 * t + g.uniform(-7, 7)); l = L * g.uniform(.80, 1.02) / np.sin(np.radians(62)) * (.92 if layer else 1); u = np.linspace(0, 1, 7); bend = np.radians(26) * u ** 1.5
                P = [(x, H / 2)]; 
                for j in range(1, 7): e = a - bend[j]; P.append((P[-1][0] + np.cos(e) * l / 6, P[-1][1] + s * np.sin(e) * l / 6))
                v = g.uniform(.72, 1.12) * (.80 if layer == 0 else 1); c = tuple(float(q * v) for q in (58, 128, 104)); blade(im, al, P, 7.4, 1.6, c, S)
    blade(im, al, [(0, H / 2), (W * .35, H / 2), (W * .7, H / 2), (W * .985, H / 2)], 10, 2.2, (96, 170, 160), S); save('rfrond', im, al, W, H)
def fan(W=512, S=3, seed=9):
    g = np.random.default_rng(seed); im = np.zeros((W * S, W * S, 3), np.uint8); al = np.zeros((W * S, W * S), np.uint8); c0 = np.array([W / 2, W / 2]); n = 46
    for i in range(n):
        a = np.radians(-152 + 304 * i / (n - 1)); r = W * .49 * g.uniform(.90, 1.0); u = np.linspace(.02, 1, 8); droop = g.uniform(-.10, .10); P = [c0 + r * q * np.array([np.cos(a + droop * q ** 3), np.sin(a + droop * q ** 3)]) for q in u]; v = g.uniform(.78, 1.12); half = W * .49 * np.radians(304 / (n - 1)) * .5
        # one blade: as wide as its share of the round until half way, then free and pointed
        w = np.array([2 * half * min(q, .56) * 1.12 if q <= .6 else 2 * half * .60 * (1 - q) / .4 * 1.05 + 1. for q in u]); d = np.array([np.cos(a), np.sin(a)]); m = np.array([-d[1], d[0]]); Q = np.concatenate([[p + m * k / 2 for p, k in zip(P, w)], [p - m * k / 2 for p, k in zip(P, w)][::-1]]); q_ = (np.array(Q) * S * 16).astype(np.int32)
        col = tuple(float(z * v) for z in (52, 118, 92)); cv2.fillPoly(im, [q_], col, cv2.LINE_AA, 4); cv2.fillPoly(al, [q_], 255, cv2.LINE_AA, 4); L = (np.array(P[:7]) * S * 16).astype(np.int32); cv2.polylines(im, [L], False, tuple(float(z * v * 1.35) for z in (56, 122, 104)), 3, cv2.LINE_AA, 4)
    save('fanleaf', im, al, W, W)
if __name__ == '__main__':
    frond(); fan(); a = [cv2.imread(f'tex/{n}.webp', -1) for n in ('rfrond', 'fanleaf')]; f = lambda q: (q[..., :3] * (q[..., 3:] / 255.) + np.array([225, 205, 195]) * (1 - q[..., 3:] / 255.)).astype(np.uint8); b = np.full((512, 1024 + 512, 3), 200, np.uint8); b[:320, :1024] = f(a[0]); b[:, 1024:] = f(a[1]); cv2.imwrite('../shots/palms.png', b)
