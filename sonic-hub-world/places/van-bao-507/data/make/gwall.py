"""the block's old limewashes and cements, grown out of pieces of the real walls (crops.py) so that they repeat without a seam"""
import cv2, numpy as np, sys; from tex import *; C = '/home/claude/vb/make/crop/'
rng = np.random.default_rng(5)
def lin(a): return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def srgb(a): a = np.clip(a, 0, 1); return np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055)
def load(n, box=None, scale=1., flat=.12, ppm=520):
    im = cv2.imread(C + n + '.png').astype(np.float32) / 255
    if box: h, w = im.shape[:2]; x0, y0, x1, y1 = box; im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    if scale != 1: im = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC if scale > 1 else cv2.INTER_AREA)
    if flat: g = np.log(lin(im) + .003); b = cv2.GaussianBlur(g, (0, 0), flat * ppm, borderType=cv2.BORDER_REFLECT); im = srgb(np.exp(g - b + np.median(b.reshape(-1, 3), 0)) - .003).astype(np.float32)
    return im
def clean(im, k=41, thr=.035):
    """without its single marks (scratches, chips, spots), which would show as they come round again"""
    u = (np.clip(im, 0, 1) * 255).astype(np.uint8); m = cv2.medianBlur(u, k).astype(np.float32) / 255; d = np.abs(cv2.GaussianBlur(im, (0, 0), 1.2) - m).max(2); a = cv2.GaussianBlur(np.clip((d - thr) / thr, 0, 1), (0, 0), 3); a = np.clip(cv2.dilate(a, np.ones((7, 7))) * 1.5, 0, 1)[..., None]; n = im - cv2.GaussianBlur(im, (0, 0), 4); sh = np.roll(n, (31, 47), (0, 1)); return im * (1 - a) + (m + sh * .8) * a
def even(src, c=None):
    """pieces from different frames brought to one middle colour"""
    L = [np.log(lin(q) + .004) for q in src]; m = [np.median(l.reshape(-1, 3), 0) for l in L]; t = np.mean(m, 0); return [srgb(np.exp(l - a + t) - .004).astype(np.float32) for l, a in zip(L, m)]
def quilt(src, S=1024, B=230, O=96, seed=1, H=None):
    """src: pieces (float, bgr); a picture S wide (H high) that repeats, made of blocks B wide that overlap by O, each chosen to fit what lies there and not to come twice"""
    H = H or S; g = np.random.default_rng(seed); src = [q for im in src for q in (im, im[:, ::-1])]; src = [np.ascontiguousarray(q) for q in src if min(q.shape[:2]) > 60]; st = B - O; nx, ny = int(np.ceil(S / st)), int(np.ceil(H / st)); out = np.zeros((H, S, 3), np.float32); has = np.zeros((H, S), np.float32); used = []
    wob = cv2.GaussianBlur(g.random((B * 3, B * 3)).astype(np.float32), (0, 0), 9); wob = (wob - wob.mean()) / wob.std()
    for i in range(ny):
        for j in range(nx):
            order = g.permutation(len(src))[:6]; best = None
            for q in order:
                im = src[q]; bh, bw = min(B, im.shape[0]), min(B, im.shape[1]); y0, x0 = int(round(i * H / ny)) + (B - bh) // 2, int(round((j + .5 * (i % 2)) * S / nx)) + (B - bw) // 2; yy, xx = (np.arange(bh) + y0) % H, (np.arange(bw) + x0) % S; cur = out[np.ix_(yy, xx)]; m = (has[np.ix_(yy, xx)] > 0).astype(np.float32)
                e = cv2.matchTemplate(im, cur, cv2.TM_SQDIFF, mask=np.repeat(m[..., None], 3, 2)) / max(m.sum() * 3, 1) if m.sum() else np.zeros((im.shape[0] - bh + 1, im.shape[1] - bw + 1), np.float32); e = np.sqrt(np.maximum(e, 0)) + g.random(e.shape).astype(np.float32) * .012
                for (q2, uy, ux) in used:
                    if q2 // 2 == q // 2: ux2 = ux if q2 == q else im.shape[1] - ux - bw; a, b = np.ogrid[0:e.shape[0], 0:e.shape[1]]; e = e + .05 * np.exp(-(((a - uy) / (bh * .35)) ** 2 + ((b - ux2) / (bw * .35)) ** 2))
                y, x = np.unravel_index(int(np.argmin(e)), e.shape)
                if best is None or e[y, x] < best[0]: best = (e[y, x], q, y, x, bh, bw, yy, xx)
            _, q, y, x, bh, bw, yy, xx = best; used.append((q, y, x)); b = src[q][y:y + bh, x:x + bw]; cur = out[np.ix_(yy, xx)]; m = has[np.ix_(yy, xx)] > 0
            r = np.minimum(np.minimum(np.arange(bw) + 1, bw - np.arange(bw))[None], np.minimum(np.arange(bh) + 1, bh - np.arange(bh))[:, None]).astype(np.float32); a, c = g.integers(0, B * 2, 2); w = wob[a:a + bh, c:c + bw]; o2 = min(O, bh // 2, bw // 2); al = np.clip((r - o2 * .4 + w * o2 * .16) / (o2 * .30), 0, 1); al = al * al * (3 - 2 * al); al = np.where(m, al, 1.)[..., None]; out[np.ix_(yy, xx)] = cur * (1 - al) + b * al; has[np.ix_(yy, xx)] = 1
    return out
def tone_to(im, c, spread=1.):
    """its middle colour becomes c; spread: how much of its own variety it keeps"""
    l = np.log(lin(im) + .004); med = np.median(l.reshape(-1, 3), 0); return srgb(np.exp((l - med) * spread + np.log(lin(hexc(c)[::-1] / 255) + .004)) - .004).astype(np.float32)
def out(n, im, q=82, size=None):
    im = im if size is None else cv2.resize(im, size, interpolation=cv2.INTER_AREA); cv2.imwrite(TEXD + n + '.webp', (np.clip(im, 0, 1) * 255).round().astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, q])
def wrapn(S, s, seed): return fbm(S, S, s, s, seed, 5)
TEXD = OUT + '/'
def drips(im, seed, k=.35, cells=26, c='#5a4632'):
    S = im.shape[0]; f = fbm(S, im.shape[1], 2, cells, seed, 4); g = fbm(S, im.shape[1], 3, 5, seed + 3, 4); a = np.clip((f - .52) * 4, 0, 1) * np.clip((g - .38) * 3, 0, 1) * k; return im * (1 - a[..., None]) + (im * (hexc(c)[::-1] / 255) * 1.9) * a[..., None]
def base(im, seed, h, H=2.9, c='#4a3a2c', k=.7):
    """what hands, bicycles and wet mops leave low on a wall: darker toward the floor (the picture's foot), its upper edge wandering"""
    S, W = im.shape[:2]; y = (1 - (np.arange(S) + .5) / S)[:, None] * H; f = (fbm(S, W, 5, 6, seed, 5) - .5) * 1.0; a = np.clip((h - y + f) / (h * .9), 0, 1) ** 1.3 * k; return im * (1 - a[..., None]) + im * (hexc(c)[::-1] / 255 * 1.5) * a[..., None]
def stamp(im, p, x, y, seed, ppm):
    """a piece laid in at x, y (m from the left, from the foot), its edge lost in noise"""
    S, W = im.shape[:2]; h, w = p.shape[:2]; r = np.minimum(np.minimum(np.arange(w), w - 1 - np.arange(w))[None], np.minimum(np.arange(h), 10 ** 6 if y <= 0 else h - 1 - np.arange(h))[:, None]).astype(np.float32); n = (fbm(h, w, 4, 5, seed, 5) - .5) * min(h, w) * .5; a = np.clip((r - min(h, w) * .16 + n) / 14, 0, 1)[..., None]; y0 = S - int(y * ppm) - h; x0 = int(x * ppm)
    for i in range(h):
        if 0 <= y0 + i < S: xx = (np.arange(w) + x0) % W; im[y0 + i, xx] = im[y0 + i, xx] * (1 - a[i]) + p[i] * a[i]
    return im
def scatter(im, pieces, n, seed, ppm=507, lo=0., hi=1., a=(.6, 1.3)):
    """single marks (chips, flakes) thrown over it: pieces = [(picture, mask)]"""
    g = np.random.default_rng(seed); H, W = im.shape[:2]
    for _ in range(n):
        p, m = pieces[g.integers(len(pieces))]; k = g.uniform(*a); p, m = cv2.resize(p, None, fx=k, fy=k), cv2.resize(m, None, fx=k, fy=k)
        if g.random() < .5: p, m = p[:, ::-1], m[:, ::-1]
        h, w = m.shape; y, x = int(H * (1 - g.uniform(lo, hi))) - h // 2, int(g.integers(W)); yy, xx = (np.arange(h) + y) % H, (np.arange(w) + x) % W; c = im[np.ix_(yy, xx)]; im[np.ix_(yy, xx)] = c * (1 - m[..., None]) + p * m[..., None]
    return im
def marks(im, thr=.10, lo=40, hi=9000, grow=5, dark=True):
    """the chips in a piece, each cut out with a soft edge"""
    u = cv2.GaussianBlur(im, (0, 0), 1.); l = u.mean(2); b = cv2.medianBlur((np.clip(l, 0, 1) * 255).astype(np.uint8), 61).astype(np.float32) / 255; d = (b - l) if dark else np.abs(b - l); n, lab, st, _ = cv2.connectedComponentsWithStats((d > thr).astype(np.uint8)); o = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if lo < a < hi and x > 6 and y > 6 and x + w < im.shape[1] - 6 and y + h < im.shape[0] - 6:
            x0, y0, x1, y1 = max(0, x - 10), max(0, y - 10), min(im.shape[1], x + w + 10), min(im.shape[0], y + h + 10); m = (lab[y0:y1, x0:x1] == i).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((grow, grow), np.uint8)).astype(np.float32), (0, 0), 1.6); o.append((im[y0:y1, x0:x1].copy(), m))
    return o
def main():
    w1a, w1b, st2, st1 = load('white1', (.02, .55, .42, 1.)), load('white1', (.6, 0, 1, 1)), load('stain2', (.02, .02, .97, .95)), load('stain1', (.02, .02, .98, .72)); w2 = load('white2', None, 2.05); w3 = load('white3', (.1, .15, 1, 1)); y3 = load('yellow3', (.0, .0, 1, 1), 1.); chips = [q for q in marks(y3) if q[1].shape[0] < 90]; print(len(chips), 'chips')
    lw = quilt(even([clean(st2), clean(st1), clean(w3), clean(w2[:, 60:])]), 1024, 260, 110, 3); lw = tone_to(lw, '#ddd6ca', .75); lw = scatter(lw, chips, 26, 5, a=(.25, .6)); out('limewhite', drips(lw, 19, .16, 16, '#7a6e60'), 82)
    gw = quilt(even([clean(st1, 61, .06), clean(st2, 61, .06)]), 1024, 330, 130, 4); gw = tone_to(gw, '#c0b6a8', 1.15); gw = scatter(gw, chips, 34, 7, a=(.3, .8)); out('greywash', drips(gw, 9, .4, 14, '#5a5048'), 82)
    o1, o2 = clean(load('ochre1', (.12, .02, .98, .98))), load('ochre2', (.04, .02, 1, .98)); oc = quilt(even([o1, o2, o2]), 1024, 250, 100, 5); oc = tone_to(oc, '#be8a5e', .95); oc = scatter(oc, chips, 20, 8, a=(.25, .7)); out('ochre', drips(oc, 21, .4, 12), 82)
    # the ochre wall as high as it is, 2.02 × 2.9 m, dirty and broken at its foot
    ow = quilt(even([o1, clean(o2, 61, .05)]), 1024, 260, 110, 6, 1472); ow = tone_to(ow, '#c48e5e', .8); ow = drips(ow, 31, .45, 9); ow = base(ow, 33, .75, 2.9, '#4e3a28', .75); b = tone_to(load('ochrebase', (.35, .02, .99, .98)), '#b98452', 1.); ow = stamp(ow, b, .1, -.04, 5, 507); b2 = tone_to(load('ochrebase', (.0, .02, .5, .98)), '#a87c50', 1.); ow = stamp(ow, b2, 1.15, -.05, 8, 507); ow = scatter(ow, chips, 16, 9, lo=.05, hi=.6, a=(.25, .7)); out('ochrewall', ow, 82)
    y1, y2 = load('yellow1', (.06, .02, .72, .98), 1.5), load('yellow2', (.06, .02, .72, .98), 1.5); yf = [q for y in (y1, y2) for q in marks(y, .07, 200, 30000, 7)]; print(len(yf), 'flakes'); yo = quilt([clean(y1, 61, .09), clean(y2, 61, .09)], 1024, 200, 84, 7); yo = tone_to(yo, '#cdb068', 1.); yo = scatter(yo, yf + chips, 40, 11, a=(.5, 1.2)); out('yellowold', yo, 80)
    yc = quilt([clean(y3)], 1024, 250, 100, 8); yc = tone_to(yc, '#cfc0a8', 1.); yl = tone_to(quilt([clean(y1, 61, .09)], 1024, 200, 84, 17), '#cfae62', 1.); k = np.clip((fbm(1024, 1024, 4, 4, 71, 6) - .5) * 9, 0, 1)[..., None]; yc = yc * (1 - k) + yl * k; out('yellowchip', scatter(yc, chips, 130, 13, a=(.5, 1.3)), 80)
    ol = quilt(even([clean(load('olive1', (.03, .02, .98, .96))), clean(load('olive2', (.05, .03, .97, .9), .9))]), 1024, 330, 130, 9, 1472); ol = tone_to(ol, '#cdc49a', 1.); out('olive', base(ol, 41, .5, 2.9, '#4a4434', .5), 80); out('mint', tone_to(ol[:1024], '#a9c8b4', 1.), 78)
    c3, c1, c1b = load('cement3', (.62, .02, .99, .62)), load('cement1', (.0, .1, .3, .98), 1.2), load('cement1', (.56, .1, .98, .98), 1.2); ce = quilt(even([c3, clean(st1, 61, .06)]), 1024, 250, 100, 10); ce = tone_to(ce, '#8f8880', 1.1); g = fbm(1024, 1024, 60, 60, 62, 3); ce = ce * (.9 + .2 * g[..., None]); out('oldcement', drips(ce, 51, .3, 6, '#4a4440'), 80)
    sc = tone_to(quilt(even([clean(c3), clean(st2, 61, .06)]), 1024, 250, 100, 11), '#857b71', 1.1); out('stepcement', sc * (.86 + .28 * fbm(1024, 1024, 90, 90, 63, 2)[..., None]), 80)
    T = []
    for n in ('limewhite', 'greywash', 'ochre', 'ochrewall', 'yellowold', 'yellowchip', 'olive', 'mint', 'oldcement', 'stepcement'): im = cv2.imread(TEXD + n + '.webp'); im = np.hstack([im, im]) if im.shape[0] == 1024 else im[-1024:]; T.append(cv2.resize(im, (640, 320) if im.shape[1] == 2048 else (640, 640), interpolation=cv2.INTER_AREA)[-320:]); cv2.putText(T[-1], n, (6, 16), 0, .5, (0, 0, 255), 1)
    cv2.imwrite('/home/claude/vb/sheets/gwall.jpg', np.vstack([np.hstack(T[i:i + 2]) for i in range(0, 10, 2)]), [1, 90])
if __name__ == "__main__": main()
