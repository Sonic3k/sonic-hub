"""python3 yardwalltex.py : the old wall between the estate's yard and Vạn Bảo, drawn length by length after two street pictures of April 2017 laid out squarely (geo/yard/wallflat.py): where its plaster has fallen off the bricks,
the cement smeared over its foot, the soot under the coping, the three small holes in every bay → tex/yardwall.webp and its relief. The upper half runs from the main gate north to the small one, the lower half on from there; left is south."""
from tex import *
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
R = 150; H = 1.75; h_ = int(H * R); A0, A1 = 5.10, -4.98; B0, B1 = -6.15, -13.55; W = int((A0 - A1) * R)
POSTS = ((3.58, 3.26), (.17, -.0), (-1.63, -1.90), (-3.49, -3.77), (-4.62, -4.98), (-6.15, -6.52), (-7.41, -7.71), (-9.45, -9.72), (-11.62, -11.86)); HOLES = (-.39, -.77, -1.22, -2.17, -2.57, -3.02, -8.33, -8.75, -9.16, -10.30, -10.72, -11.16, 1.55, 1.15, 2.05)
# where bricks lie bare: (z, y, half length, half height, how sure)
BARE = ((3.42, .55, .20, .62, 1.3), (2.75, .42, .55, .34, .9), (2.55, .95, .32, .22, .7), (.09, .42, .12, .46, 1.2), (-.55, .30, .42, .20, .8), (-1.2, .55, .36, .26, .9), (-1.76, .55, .16, .62, 1.4), (-2.3, .85, .34, .30, .9), (-2.75, .42, .4, .22, .9), (-3.62, .62, .17, .60, 1.3), (-3.3, .5, .2, .5, .8), (-4.1, .22, .3, .12, .6),
        (-6.95, .75, .42, .42, 1.), (-7.25, .45, .3, .5, 1.1), (-7.56, .60, .17, .62, 1.4), (-8.2, .62, .55, .28, .9), (-9.0, .70, .60, .24, 1.), (-9.58, .5, .13, .3, .7), (-10.4, .62, .6, .22, .8), (-11.3, .7, .4, .25, .8), (-11.74, .75, .13, .5, 1.1), (-12.6, .6, .5, .3, .8))
def half(z0, z1, seed):
    w = int((z0 - z1) * R); y, x = np.mgrid[0:h_, 0:w].astype(np.float32); z = z0 - x / R; v = H - y / R; r = np.random.default_rng(seed); f = lambda cy, cx, s, o=4, k=.55: fbm(h_, w, cy, cx, seed * 100 + s, o, k); m = w / R      # (cells: down, across)
    big, mid, fine, grain = f(3, m * 1.4, 1), f(9, m * 5, 2), f(34, m * 19, 3, 3), f(120, m * 66, 4, 2); c = mix(hexc('#665a4c'), hexc('#9c8d78'), np.clip(.2 + (big - .5) * 1.5 + (mid - .5) * .9 + (fine - .5) * .35, 0, 1)); hm = (mid - .5) * 5 + (fine - .5) * 2.4 + (grain - .5) * .8
    # limewash left in patches, yellower
    lw = np.clip((f(4, m * 2.2, 7) - .55) * 5, 0, 1) * .55; c = mix(c, hexc('#a89877'), lw)
    # soot from the coping down, run in streaks, thinner lower
    st = noise(h_, w, 1.6, m * 11, seed + 40) * .55 + noise(h_, w, 2.2, m * 27, seed + 41) * .45; top = H - v; run = np.clip((st * .8 + (big - .5) * 1.5 + (mid - .5) * .7 + .10 - top * .80) * 1.9, 0, 1); c = c * (1 - .46 * run[..., None]); c = mix(c, hexc('#3b3a33'), np.clip(1 - top / (.05 + .12 * st), 0, 1) * .75)
    # bricks where the plaster is gone: running bond, every brick its own tone, dirty mortar
    bh, bl = .068, .225; j = np.floor(v / bh); xs = z0 - z + (j % 2) * bl / 2; i = np.floor(xs / bl); u_, v_ = xs - i * bl, v - j * bh; e = np.minimum(np.minimum(u_, bl - u_), np.minimum(v_, bh - v_)) - .006 + (fine - .5) * .010; T = np.random.default_rng(seed + 9).random((40, 80)); t = T[j.astype(int) % 40, i.astype(int) % 80]
    b = mix(hexc('#664536'), hexc('#a9705a'), np.clip(t * .8 + (fine - .5) * .8 + .1, 0, 1)); b = mix(b, hexc('#7d6e61'), np.clip((f(12, m * 7, 11) - .30) * 2.0, .12, .85)); b = b * (.80 + .36 * grain[..., None]); mo = mix(hexc('#5f564b'), hexc('#8a8072'), fine); b = mix(mo, b, np.clip(e / .006, 0, 1)); bhm = np.clip(e / .010, 0, 1) * 3.2 - 9
    g = np.full((h_, w), -1., np.float32)
    for a, q, p, s, k in BARE: d = np.sqrt(((z - a) / p) ** 2 + ((v - q) / s) ** 2); g = np.maximum(g, k * (1.05 - d))
    g = g + (mid - .5) * 2.3 + (big - .5) * .9 + (fine - .5) * .5; bare = np.clip((g - .28) * 7, 0, 1); rim = np.clip((g - .10) * 7, 0, 1) - bare; c = mix(c, hexc('#4b4238'), np.clip(rim, 0, 1) * .55); c = mix(c, b, bare); hm = hm * (1 - bare) + bhm * bare
    # cement rubbed over the foot, black mould above it
    foot = .17 + .16 * noise(h_, w, 1, m * 1.6, seed + 60) + .05 * (mid - .5); cem = np.clip((foot - v) * 22, 0, 1) * np.clip((noise(h_, w, 1, m * .8, seed + 61) - .30) * 6, 0, 1); c = mix(c, mix(hexc('#6d665e'), hexc('#8b847a'), mid), cem); hm = hm * (1 - cem) + cem * 2.; mould = np.clip(1 - abs(v - foot - .10) / .16, 0, 1) * np.clip((f(5, m * 4, 13) - .38) * 3.4, 0, 1); c = c * (1 - .52 * mould[..., None]); c = mix(c, hexc('#3e4634'), mould * .22); c = c * (1 - .30 * np.clip(1 - v / .10, 0, 1)[..., None])
    # the posts stand out of it: an edge of light on the south side, of shade on the north
    for a, q in POSTS:
        if a > z0 + .01 or q < z1 - .01: continue
        d = np.clip(1 - abs(z - q + .02) / .05, 0, 1); c = c * (1 - .42 * d[..., None]); d = np.clip(1 - abs(z - a) / .018, 0, 1); c = c * (1 + .16 * d[..., None])
    # three small holes in every bay, the sky or the dark yard in them; two are stopped with paper
    for n, a in enumerate(HOLES):
        if not (z1 < a < z0): continue
        q = 1.11 + r.uniform(-.02, .02); du, dv = abs(z - a) - .072, abs(v - q) - .064; o = np.clip(-np.maximum(du, dv) * R + (fine - .5) * 2, 0, 1); lip = np.clip(1 - np.abs(np.maximum(du, dv)) / .016, 0, 1); c = mix(c, hexc('#9c9080'), lip * .45); c = mix(c, hexc('#c9c6bb' if n in (3, 4, 12) else '#25231f') * 1., o); hm = hm - o * 14
        dr = np.clip(1 - abs(z - a + .01) / .06, 0, 1) * np.clip((q - .07 - v) * 9, 0, 1) * np.clip(1 - (q - v) / .55, 0, 1); c = c * (1 - .28 * dr[..., None] * st[..., None] * 1.4)
    # stencilled notices in blue, washed out: who drills and cuts concrete, as on every old wall in the city; the figures under them lie twice over each other, so that nobody can read a number (nor is there one)
    for n, (a, q, w_, tilt, words) in enumerate(((2.42, 1.30, .92, -5, 1), (-1.05, .90, .84, 4, 0), (-4.18, .98, .74, -7, 1), (-4.22, .70, .66, -3, 0), (-6.95, 1.18, .62, 6, 0), (-8.30, 1.36, .86, 3, 1), (-9.98, 1.36, .80, -4, 0), (-11.15, .92, .80, -9, 1), (-12.9, 1.20, .86, 4, 0))):
        if not (z1 < a < z0): continue
        im = Image.new('L', (int(w_ * R * 4), int(.17 * R * 4)), 0); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); rows = (['KHOAN CẮT BÊ TÔNG'] if words else []) + ['0']; y0 = 0
        for row in rows:
            hh = im.size[1] * (.40 if row != '0' else .50); s = int(hh)
            if row != '0':
                while F(s).getlength(row) > im.size[0] * .98: s -= 1
                d.text((0, y0), row, 230, F(s))
            else:
                for k in range(2): s = int(hh * .95); u = ''.join(str(v) for v in r.integers(0, 10, 9)); L = F(s).getlength(u); g_ = Image.new('L', im.size, 0); ImageDraw.Draw(g_).text((im.size[0] * .02 + k * 7, y0 + k * 5), u, 190, F(s)); im.paste(255, (0, 0), g_)
            y0 += hh * 1.12
        k = np.asarray(im.rotate(tilt, expand=True, resample=Image.BICUBIC).resize([int(v / 4) for v in im.rotate(tilt, expand=True).size], Image.LANCZOS)).astype(np.float32) / 255; cx, cy = int((z0 - a) * R), int((H - q) * R); K = np.zeros((h_, w), np.float32); y_, x_ = cy - k.shape[0] // 2, cx - k.shape[1] // 2; ya, xa, yb, xb = max(y_, 0), max(x_, 0), min(y_ + k.shape[0], h_), min(x_ + k.shape[1], w)
        if yb <= ya or xb <= xa: continue
        K[ya:yb, xa:xb] = k[ya - y_:yb - y_, xa - x_:xb - x_]; K = cv2.GaussianBlur(K, (0, 0), .55) * np.clip((noise(h_, w, 9, m * 6, seed + 70 + n) * .6 + noise(h_, w, 60, m * 34, seed + 90 + n) * .4 - .24) * 3.6, 0, 1); c = mix(c, hexc('#33486c'), np.clip(K, 0, 1) * .80)
    c = c * (.93 + .14 * grain[..., None]); return c, hm
if __name__ == '__main__':
    a, ha = half(A0, A1, 3); b, hb = half(B0, B1, 5); out, hh = np.zeros((2 * h_, W, 3), np.float32), np.zeros((2 * h_, W), np.float32); out[:h_, :a.shape[1]] = a; hh[:h_, :a.shape[1]] = ha; out[h_:, :b.shape[1]] = b; hh[h_:, :b.shape[1]] = hb; w = W - b.shape[1]; out[h_:, b.shape[1]:] = a[:, :w]; hh[h_:, b.shape[1]:] = ha[:, :w]
    f = save('yardwall', out, 82); n = normal(cv2.GaussianBlur(hh, (0, 0), .7), .22); g = save('yardwall_n', cv2.resize(n, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), 80); print(out.shape, os.path.getsize(f) // 1000, 'kB', os.path.getsize(g) // 1000, 'kB'); cv2.imwrite('/tmp/yw.jpg', np.clip(out[..., ::-1], 0, 255).astype(np.uint8), [1, 92])
