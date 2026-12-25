"""the flat's woods: a glossy red-brown with a fine straight fibre, short pores and a faint cloudy figure, as his photographs of 2/2023
show it near (the post by the window, the kitchen's doors, the wardrobe); and the veneer on the corner room's wall with its ribbons"""
from tex import *
def fibre(n, base, dark, light, seed, m=(1.2, .6), fig=.5, pores=.5, streak=.35, cloud=.4, arch=0., W=1024, H=512, q=88):
    """the grain runs along the picture's width; m: metres it covers"""
    px = W / m[0]; w = lambda s: max(2, int(round(H / (s * px)))); l = lambda s: max(1, int(round(W / (s * px))))                 # so many cells across, along
    a = fbm(H, W, w(.0022), l(.09), seed, 2, .5); b = fbm(H, W, w(.007), l(.30), seed + 1, 3, .55); c = fbm(H, W, w(.035), l(.55), seed + 2, 3, .5); d = fbm(H, W, w(.05), l(.07), seed + 3, 3, .5); e = noise(H, W, w(.0017), l(.012), seed + 4); f = noise(H, W, w(.014), l(.05), seed + 5)
    z = lambda v: (v - v.mean()) / (v.std() + 1e-6)
    t = .20 * z(a) + fig * .42 * z(c) + streak * .42 * z(b) + cloud * .30 * z(d)
    if arch:                                                           # the arches of a board cut along its middle, few and soft
        y, x = np.mgrid[0:H, 0:W].astype(np.float32); y = (y / H - .5) * 2; k = np.zeros((H, W), np.float32); rg = np.random.default_rng(seed)
        for i in range(2):
            cx, cy, s = rg.uniform(0, W), rg.uniform(-.6, .6), rg.uniform(.10, .16); u = ((x - cx + W / 2) % W - W / 2) / W * 2; r = np.sqrt((u * .55) ** 2 + ((y - cy) / 1.) ** 2) + .05 * (c - .5); g = np.exp(-((y - cy) / .55) ** 2) * np.exp(-(u / .8) ** 2); k += np.sin(r / s * 6.283) * g
        t = t + arch * k
    hole = np.clip((e - .74) / .12, 0, 1) * np.clip((f - .35) / .2, 0, 1) * pores; t = np.tanh(t * .62)
    B, D_, L = (np.array(hexc(v), np.float32) for v in (base, dark, light)); im = np.where((t > 0)[..., None], B + (L - B) * t[..., None], B + (D_ - B) * -t[..., None]); im = im * (1 - .34 * hole)[..., None]; save(n, np.clip(im, 0, 255), q)
def burl(S=768):
    """the clouded panels of the doors under the sink: red brown with dark knots strewn over it (film of 12/2/2023); .62 m"""
    z = lambda v: (v - v.mean()) / (v.std() + 1e-6); w = fbm(S, S, 5, 5, 611, 4, .55); a = fbm(S, S, 26, 7, 612, 4, .55); f = fbm(S, S, 9, 150, 613, 2, .5).T; k = np.zeros((S, S), np.float32); rg = np.random.default_rng(61); y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    for _ in range(70): cx, cy = rg.uniform(0, S, 2); r = rg.uniform(7, 24); dx = (x - cx + S / 2) % S - S / 2; dy = (y - cy + S / 2) % S - S / 2; k = np.maximum(k, np.exp(-((dx / r) ** 2 + (dy / (r * rg.uniform(.7, 1.5))) ** 2) * (1 + .5 * z(a))) * rg.uniform(.45, 1.))
    t = np.tanh(.34 * z(w) + .22 * z(a) + .26 * z(f)); B, D_, L = (np.array(hexc(v), np.float32) for v in ('8c4122', '5f2714', 'ab5a2c')); im = np.where((t > 0)[..., None], B + (L - B) * t[..., None], B + (D_ - B) * -t[..., None]); im = im + (np.array(hexc('401509'), np.float32) - im) * (np.clip(k, 0, 1) * .72)[..., None]; save('burl', np.clip(im, 0, 255), 86)
def veneer(W=512, H=1024):
    """one sheet of the panelled wall, a metre by 2.24 m, out of the film of 2/2023 where the camera passes it, laid flat: ribbons a hand apart, flaring toward the floor; the light on it evened out, a fine fibre added that the film no longer holds"""
    im = cv2.resize(photo('veneer'), (W, H), interpolation=cv2.INTER_CUBIC); im = even(im, 220, .12); l = im @ np.array([.45, .45, .10], np.float32); l = (l - cv2.GaussianBlur(l, (0, 0), 150)) ; t = np.tanh(l / l.std() * .46); f = fbm(H, W, 10, 300, 402, 2, .5); g = noise(H, W, 70, 420, 403); t = np.clip(t + .28 * (f - .5) * 2 + .10 * (g - .5) * 2, -1, 1)[..., None]
    B, D_, L = (np.array(hexc(q), np.float32) for q in ('b2692a', '87481b', 'd28c3e')); im = np.where(t > 0, B + (L - B) * t, B + (D_ - B) * -t); save('veneer', np.clip(im, 0, 255), 88)
if __name__ == '__main__':
    fibre('joinery', '#8c5439', '#653723', '#b1744d', 201, (1.6, .6), .5, .5, .40, .45, .22); fibre('cabinet', '#93482a', '#6f3017', '#b4653c', 202, (1.0, .5), .5, .35, .35, .5, .35); fibre('walnut', '#8d6a4b', '#5f432c', '#ad8a63', 203, (1.4, .5), .9, .7, .7, .4, .3); fibre('altarwood', '#ac7c30', '#7d561b', '#c9994f', 204, (1.0, .5), .5, .5, .4, .4, .15); fibre('diningwood', '#b5834f', '#956334', '#cc9f6c', 205, (1.0, .5), .5, .35, .4, .5, .2)
    fibre('yellowboard', '#b99a4c', '#8f722b', '#d4bb72', 206, (1.6, .8), .6, .5, .5, .4, .25); fibre('bookcase', '#96622f', '#74481d', '#b17c48', 207, (1.0, .5), .5, .5, .45, .4, .25); fibre('bedwood', '#7e3a1c', '#58240f', '#a0573302'[:7], 208, (1.4, .5), .55, .4, .4, .45, .25); fibre('oak', '#a68e6f', '#8c7455', '#bda888', 214, (1.4, .35), .5, .3, .35, .3, .5, W=1024, H=256, q=84); fibre('wardwood', '#a4632c', '#8d5120', '#b87a42', 209, (1.2, .6), .4, .25, .25, .4, .35); burl(); veneer()
    import cv2; r = [cv2.resize(cv2.imread(f'{vt.OUT}/{n}.webp'), (512, 256)) for n in ('joinery', 'cabinet', 'walnut', 'altarwood', 'diningwood', 'bookcase', 'bedwood', 'wardwood')]; v = cv2.resize(cv2.imread(f'{vt.OUT}/veneer.webp'), (512, 512)); cv2.imwrite('/tmp/woods.jpg', np.hstack([np.vstack([np.hstack(r[i:i + 2]) for i in range(0, 4, 2)]), np.vstack([np.hstack(r[i:i + 2]) for i in range(4, 8, 2)]), v]), [1, 90])
