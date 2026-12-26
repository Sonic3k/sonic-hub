"""python3 barks.py <folder of pictures> <out.webp> : what the trunks of the city's trees wear, a picture a kind (trees/trees.py has their numbers, and which of these its later kinds share), each 1.1 m square and without an edge, and the sixteenth the wood of the stakes young trees are tied to
→ trees_bark_<number>.webp in the folder to look at, and all sixteen on one sheet, four a row, for the page (engine/city/trees.js).
What sets them apart, as they were looked at along the five streets (4/2017) and in his pictures: 0 xà cừ: scales as big as a thumb, falling, red-brown where they fell · 1 sấu: grey, thin plates, shallow cracks up and down, lichen · 2 bàng: dark, small upright plates · 3 bằng lăng: pale and smooth, thin skins peeling in patches ·
4 phượng: grey, smooth, wrinkled across, rows of pores · 5 hoa sữa: yellowish grey, corky, full of pores · 6 sao đen: nearly black, deep furrows close together all the way up · 7 liễu: ridges that run into each other like a net · 8 lộc vừng: knobbed, cracked into squares · 9 cau vua: pale, a ring every hand's breadth where a leaf sat ·
10 muồng, keo: brown grey, fine cracks · 11 đa, bồ đề: smooth, folds across · 12 bàng lá nhỏ: young, smooth, pores · 13 cọ: dark fibres, rings close together · 14 tùng: thin skins peeling round · 15 stakes"""
import sys, os, numpy as np, cv2; from scipy.spatial import cKDTree
S = 512; y, x = np.mgrid[0:S, 0:S]; clip = lambda a, lo=0., hi=1.: np.clip(a, lo, hi)
enc = lambda v: np.where(v <= .0031308, 12.92 * v, 1.055 * np.clip(v, 1e-9, 1) ** (1 / 2.4) - .055); col = lambda h: np.where((c := np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])) <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def noise(fx, fy, seed, p=.6):
    """as many waves across as fx (from, to), as many up and down as fy"""
    r = np.random.default_rng(seed); F = np.fft.rfft2(r.normal(size=(S, S))); v, u = np.meshgrid(np.abs(np.fft.fftfreq(S) * S), np.fft.rfftfreq(S) * S, indexing='ij'); a, b = u / fx[1], v / fy[1]; q = np.hypot(a, b); lo = np.hypot(u / max(fx[0], 1e-3), v / max(fy[0], 1e-3)); F *= (q <= 1) * (lo >= 1) / np.maximum(q, .02) ** p; n = np.fft.irfft2(F, (S, S)); return (n - n.mean()) / n.std()
def cells(n, seed, tall=1., warp=3.):
    """the field broken into n pieces: how near the nearest edge (pixels), which piece"""
    q = np.random.default_rng(seed); P = q.random((n, 2)) * S; P9 = np.concatenate([P + [a * S, b * S] for a in (-1, 0, 1) for b in (-1, 0, 1)]); wx, wy = warp * noise((4, 26), (4, 26), seed + 1), warp * noise((4, 26), (4, 26), seed + 2); D, I = cKDTree(P9 * [tall, 1.]).query(np.stack([(x + wx).ravel() * tall, (y + wy).ravel()], 1), k=2); D, w = D.reshape(S, S, 2), I[:, 0].reshape(S, S) % n; return (D[..., 1] - D[..., 0]) / 2, w, q
grain = noise((60, 256), (60, 256), 1, .1); fine = noise((20, 90), (16, 70), 2, .4); hair = noise((90, 256), (2, 18), 3, .2); blot = noise((1, 5), (1, 5), 4, 1.); soot = noise((3, 14), (1, 5), 5, .8)
def paint(base, m, warm=None): b = np.ones((S, S, 1)) * col(base) * np.clip(m, .05, 2.2)[..., None]; return b if warm is None else b * (1 - warm[0][..., None]) + warm[0][..., None] * col(warm[1]) * np.clip(m, .05, 2.2)[..., None]
def lichen(b, k, seed, c='#9c9a8c'): s = clip((noise((3, 40), (3, 40), seed, .7) - 1.2) * 1.1) * k * .7; return b * (1 - s[..., None]) + s[..., None] * col(c) * (1 + .10 * fine + .08 * grain)[..., None]
def cracks(fx, fy, seed, wide, p=.5): n = noise(fx, fy, seed, p); return clip(1 - np.abs(n) / wide), n
def shade(h, k=1.): """light from the upper left over a relief""" ; return k * (h - np.roll(np.roll(h, 2, 1), 2, 0))
B = {}
# 0 khaya: scales the size of a thumb's end to a hand's palm, curling off
e, w, q = cells(1700, 100, .86, 2.4); t = q.normal(0, 1, 1700)[w]; off = (q.random(1700) < .10)[w]; j = clip((1.7 - e) / 1.7) * (.55 + .45 * clip(noise((4, 30), (4, 30), 102))); lift = clip((4. - e) / 3.) * (1 - j); m = 1 + .10 * t + .09 * fine + .07 * grain + .10 * blot - .16 * lift + .07 * clip(e / 9); b = paint('#8c7a65', m, (off * .75, '#93725c')); B[0] = lichen(b * (1 - .50 * j[..., None]) * (1 - .14 * clip(soot)[..., None]), .35, 101)
# 1 sấu: grey, plates that lie flat, shallow cracks, lichen
c1, n1 = cracks((9, 34), (2, 11), 110, .20); c2, _ = cracks((4, 12), (10, 30), 111, .10); m = 1 + .10 * n1 + .08 * fine + .07 * grain + .09 * blot + .05 * hair; B[1] = lichen(paint('#81796d', m) * (1 - .46 * c1 - .20 * c2 * clip(noise((2, 9), (2, 9), 112)))[..., None], .55, 113, '#a3a79a')
# 2 bàng: dark, upright plates two fingers wide, cracks across them
e, w, q = cells(330, 120, 2.3, 3.4); t = q.normal(0, 1, 330)[w]; j = clip((3.4 - e) / 2.6); m = 1 + .10 * t + .12 * fine + .08 * grain + .09 * blot + .08 * hair; B[2] = lichen(paint('#6f665b', m) * (1 - .60 * j)[..., None], .25, 121)
# 3 bằng lăng: pale, smooth, skins coming off in patches with a sharp edge
s1 = noise((3, 26), (2, 15), 130, .8); p1, p2 = clip((s1 - .35) * 9), clip((-s1 - .75) * 9); edge = clip(1 - np.abs(s1 - .40) / .10) * .5 + clip(1 - np.abs(s1 + .80) / .10) * .4; m = 1 + .05 * fine + .05 * grain + .05 * hair + .06 * blot; b = paint('#a19380', m); b = b * (1 - p1[..., None]) + p1[..., None] * col('#ab9d88') * m[..., None]; b = b * (1 - p2[..., None]) + p2[..., None] * col('#948a7a') * m[..., None]; B[3] = b * (1 - .22 * edge)[..., None]
# 4 phượng: grey, smooth, wrinkles across, pores in rows
wr, nw = cracks((1, 9), (26, 70), 140, .16); po = clip((noise((26, 60), (50, 120), 141, .1) - 1.75) * 2.2); up, _ = cracks((3, 12), (1, 4), 142, .05); m = 1 + .05 * nw + .07 * fine + .06 * grain + .11 * blot; B[4] = lichen(paint('#8a8275', m) * (1 - .20 * wr - .30 * po - .35 * up * clip(noise((2, 6), (2, 6), 143)))[..., None], .5, 144, '#aeb0a4')
# 5 hoa sữa: yellowish grey cork, pores as big as a lentil everywhere
po = clip((noise((34, 80), (34, 80), 150, .1) - 1.25) * 1.8); c1, n1 = cracks((8, 26), (2, 9), 151, .12); m = 1 + .13 * fine + .10 * grain + .07 * blot; B[5] = lichen(paint('#8f8774', m) * (1 - .34 * c1 + .22 * po)[..., None], .35, 152)
# 6 sao đen: near black, furrows two fingers apart from the foot to the crown, their ridges broken here and there
c1, n1 = cracks((15, 38), (1, 5), 160, .55, .3); br, _ = cracks((8, 24), (9, 22), 161, .10); rid = clip(np.abs(n1) - .3); m = .82 + .30 * rid + .10 * fine + .09 * grain + .07 * blot + .08 * hair; B[6] = lichen(paint('#584e43', m) * (1 - .74 * c1 - .30 * br * (1 - c1))[..., None], .22, 162, '#7f8672')
# 7 liễu: ridges running into each other, a net of long meshes
e, w, q = cells(150, 170, 3.0, 5.); j = clip((6.5 - e) / 5.); m = 1 + .16 * clip(e / 12) + .12 * fine + .09 * grain + .09 * hair; B[7] = lichen(paint('#74695a', m) * (1 - .66 * j)[..., None], .3, 171)
# 8 lộc vừng: thick, knobbed, cracked into squares, moss in it
e, w, q = cells(210, 180, 1.15, 5.); t = q.normal(0, 1, 210)[w]; j = clip((4.6 - e) / 3.4); m = 1 + .10 * t + .16 * clip(e / 12) + .14 * fine + .09 * grain; B[8] = lichen(paint('#786b5c', m) * (1 - .62 * j)[..., None], .5, 181, '#6f7a58')
# 9 cau vua: pale, a ring where every leaf sat, fine lines up and down
yy = y + 3.5 * noise((1, 5), (1, 3), 190); r_ = (yy % (S / 9)) / (S / 9); ring = clip(1 - np.abs(r_ - .5) / .055); under = clip(1 - np.abs(r_ - .60) / .10); m = 1 + .07 * hair + .05 * fine + .05 * grain + .08 * blot + .05 * soot; B[9] = lichen(paint('#968a78', m) * (1 - .26 * ring + .10 * under)[..., None], .45, 191, '#b9b6a8')
# 10 muồng, keo: brown grey, fine cracks up and down
c1, n1 = cracks((16, 46), (2, 10), 200, .16); m = 1 + .08 * n1 + .08 * fine + .07 * grain + .09 * blot; B[10] = lichen(paint('#7f7362', m) * (1 - .44 * c1)[..., None], .35, 201)
# 11 đa, bồ đề: smooth, folds across, pale
wr, nw = cracks((1, 6), (10, 34), 210, .14); m = 1 + .06 * nw + .06 * fine + .05 * grain + .10 * blot; B[11] = lichen(paint('#8f877a', m) * (1 - .26 * wr)[..., None], .7, 211, '#b0b2a6')
# 12 bàng lá nhỏ: young, smooth, small pores
po = clip((noise((40, 100), (40, 100), 220, .1) - 1.5) * 2.); m = 1 + .06 * fine + .05 * grain + .06 * hair + .08 * blot; B[12] = paint('#877b69', m) * (1 + .22 * po)[..., None]
# 13 cọ: dark fibres, the leaves' scars ring over ring
yy = y + 5 * noise((2, 9), (1, 4), 230); r_ = (yy % (S / 22)) / (S / 22); m = .80 + .34 * r_ + .16 * hair + .10 * fine + .08 * grain + .10 * blot; B[13] = paint('#6b6052', m) * (1 - .52 * clip((r_ - .86) / .10))[..., None]
# 14 tùng: thin skins peeling round the trunk
wr, nw = cracks((1, 9), (18, 48), 240, .22); m = 1 + .14 * nw + .08 * fine + .07 * grain; B[14] = paint('#776a5d', m) * (1 - .50 * wr)[..., None]
# 15 stakes: young wood with its bark off, grey-brown from the weather, a crack along it
c1, n1 = cracks((10, 40), (.6, 2.2), 250, .10); m = 1 + .10 * n1 + .12 * hair + .06 * grain + .07 * blot; B[15] = paint('#8d7459', m) * (1 - .5 * c1)[..., None]
os.makedirs(sys.argv[1], exist_ok=True); P = 8; sheet = np.zeros((4 * (S + 2 * P), 4 * (S + 2 * P), 3), np.uint8)
for i in range(16):
    im = (enc(np.clip(B[i], 0, 1))[..., ::-1] * 255 + .5).astype(np.uint8); cv2.imwrite(f'{sys.argv[1]}/trees_bark_{i}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 88]); r, c = divmod(i, 4); sheet[r * (S + 2 * P):(r + 1) * (S + 2 * P), c * (S + 2 * P):(c + 1) * (S + 2 * P)] = np.pad(im, ((P, P), (P, P), (0, 0)), 'wrap')
cv2.imwrite(sys.argv[2], sheet, [cv2.IMWRITE_WEBP_QUALITY, 62]); print(os.path.getsize(sys.argv[2]) // 1000, 'kB')
