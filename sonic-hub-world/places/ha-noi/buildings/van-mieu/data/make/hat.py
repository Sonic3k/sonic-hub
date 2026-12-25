"""grain for what is fired, cut or plastered: pores, grit, hairlines, dirt in the hollows. A picture leaves with the colour it came with (its mean is kept), so the light traced with it stays true"""
import numpy as np, cv2
def _n(n, s, r):
    """noise of about r points, joined at its edges, mean 0, deviation 1"""
    w = np.random.default_rng(s).normal(0, 1, (n, n)).astype(np.float32); p = int(r * 4) + 4; w = cv2.GaussianBlur(np.pad(w, p, mode='wrap'), (0, 0), r)[p:-p, p:-p] if r > 0 else w; return (w - w.mean()) / w.std()
def _cracks(n, s, many, long):
    """hairlines that wander, 0 … 1"""
    r = np.random.default_rng(s); o = np.zeros((n, n), np.uint8)
    for _ in range(many):
        L = int(r.uniform(.4, 1.) * long / 5) + 2; a = r.uniform(0, 6.28); p = [r.uniform(0, n, 2)]
        for _ in range(L): a += r.normal(0, .13) + (r.choice([-.8, .8]) if r.random() < .10 else 0); p.append(p[-1] + 5 * np.array([np.cos(a), np.sin(a)]))
        p = np.array(p)
        for dx in (-n, 0, n):
            for dy in (-n, 0, n): cv2.polylines(o, [np.round((p + [dx, dy]) * 16).astype(np.int32)], False, int(r.integers(70, 220)), 1, cv2.LINE_AA, 4)
    return o.astype(np.float32) / 255
def hat(c, s=1, k=1., ro=1., cat=1., nut=0, dai=90, vet=0.):
    """k: how rough its face; ro: pores; cat: light grit; nut, dai: so many hairlines, so long; vet: the tool's short strokes"""
    n = c.shape[0]; c = c.astype(np.float32); f = 1 + k * (.040 * _n(n, s, .55) + .036 * _n(n, s + 1, 1.3) + .030 * _n(n, s + 2, 3.2) + .022 * _n(n, s + 3, 8.))
    big = np.clip(_n(n, s + 4, 14.) * .5 + .5, 0, 1); p = np.clip((_n(n, s + 5, 1.05) - 1.75 + .5 * (big - .5)) * 1.1, 0, 1); q = np.clip((_n(n, s + 6, 2.3) - 2.25) * 1.2, 0, 1); f *= 1 - ro * (.34 * p + .30 * q)
    f *= 1 + cat * .30 * np.clip((_n(n, s + 7, .8) - 2.1) * 1.2, 0, 1)
    if vet:
        w = np.random.default_rng(s + 8).normal(0, 1, (n, n)).astype(np.float32); w = np.pad(w, 24, mode='wrap'); K = np.zeros((25, 25), np.float32); cv2.line(K, (4, 20), (20, 4), 1, 1); w = cv2.filter2D(cv2.GaussianBlur(w, (0, 0), .7), -1, K)[24:-24, 24:-24]; f *= 1 + vet * .05 * (w / w.std())
    if nut: f *= 1 - .36 * _cracks(n, s + 9, nut, dai)
    o = c * np.clip(f, .3, 1.6)[..., None]; return o * (c.mean((0, 1)) / o.mean((0, 1)))
# what gets it, how much, and how closely the picture is kept
HAT = dict(vm_san=dict(s=501, k=1.1, ro=1.1, nut=26, dai=150, q=80), vm_gach=dict(s=502, k=1.0, ro=1.0, nut=18, dai=130, q=80), vm_dalat=dict(s=503, k=1.2, ro=.7, cat=1.4, nut=5, dai=90, vet=.6, q=80), vm_vo=dict(s=504, k=1.4, ro=1.3, cat=1.2, nut=20, dai=60, q=78),
           vm_moi=dict(s=505, k=1.0, ro=1.0, q=78), vm_da=dict(s=506, k=1.4, ro=.8, cat=1.4, vet=.8, q=82), vm_ngoi=dict(s=507, k=1.0, ro=.9, q=78), vm_ngoiold=dict(s=508, k=1.3, ro=1.2, q=78), vm_ngoiong=dict(s=509, k=1.3, ro=1., q=80),
           vm_trang=dict(s=510, k=.42, ro=.35, cat=.2, nut=9, dai=240, q=78), vm_voi=dict(s=511, k=.7, ro=.8, cat=.3, nut=18, dai=260, q=78), vm_rui=dict(s=512, k=1.3, ro=1.0, q=82))
