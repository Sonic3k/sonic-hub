"""More of the school's surfaces, drawn closer to the photographs of 2005-2008 than stex.py had them: the yard's cement and its joints of pebble, bark, old tiles, lime wash,
the brick laid bare behind the bicycles, doors with panes one sees through, the arcade's floor. Run after stex.py: what has the same name here takes its place."""
import sys; sys.path.insert(0, '/home/claude/sch/make')
from texbase import *; from stex import font, rgb, FD, alpha
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SIZE = dict(slabs=2048, yardcon=1536, tileold=1024, tilered=1024, yellowold=1024, barebrick=1024, terrazzo=512, terrapink=512, terrabrown=512)
_save = save
def save(name, im, q=90, fmt='webp'):
    """as texbase's, the picture first made as small as it is worn (its normals half that again)"""
    im = np.asarray(im); S = SIZE.get(name) or (min(1024, SIZE[name[:-2]] // 2 if SIZE[name[:-2]] > 1024 else SIZE[name[:-2]]) if name[-2:] == '_n' and name[:-2] in SIZE else 0) or (1024 if name in ('slabs_n', 'yardcon_n', 'yellow_n') else 0)
    if S and im.shape[1] > S: im = cv2.resize(np.clip(im, 0, 255).astype(np.float32), (S, int(im.shape[0] * S / im.shape[1])), interpolation=cv2.INTER_AREA)
    return _save(name, im, q, fmt)
def worley(h, w, ny, nx, seed, jit=.9, sy=1.):
    """how far each pixel is from the nearest and the next of scattered points (periodic, in cells), and which it is of"""
    r = np.random.default_rng(seed); q = r.random((ny, nx, 2)) * jit + (1 - jit) / 2; y, x = np.mgrid[0:h, 0:w].astype(np.float32); u = x / w * nx; v = y / h * ny; i0 = np.floor(u).astype(int); j0 = np.floor(v).astype(int); a = np.full((h, w), 9., np.float32); b = a.copy(); idn = np.zeros((h, w), np.int32)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            i, j = i0 + di, j0 + dj; p = q[j % ny, i % nx]; d = np.hypot(u - i - p[..., 0], (v - j - p[..., 1]) * sy).astype(np.float32); n = d < a; b = np.where(n, a, np.minimum(b, d)); idn = np.where(n, (j % ny) * nx + i % nx, idn); a = np.minimum(a, d)
    return a, b, idn
def cracks(S, n, seed, L=(80, 420), w=1.2):
    """thin wandering cracks (periodic)"""
    r = np.random.default_rng(seed); im = np.zeros((S, S), np.uint8)
    for _ in range(n):
        p = r.random(2) * S; a = r.random() * 6.28; l = r.uniform(*L); q = [p]
        for _ in range(int(l / 9)): a += r.normal(0, .38); p = p + 9 * np.array([math.cos(a), math.sin(a)]); q.append(p)
        q = np.array(q)
        for dx in (-S, 0, S):
            for dy in (-S, 0, S): cv2.polylines(im, [np.round((q + [dx, dy]) * 8).astype(np.int32)], False, 255, 1, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(im.astype(np.float32) / 255, (0, 0), w * .5)
def slabs(S=2048, n=8):
    """the yard: slabs of cement half a metre square, laid by hand, white pebbles pressed into their joints (4 m)"""
    t = S / n; dx = (fbm(S, S, 14, 14, 71, 3) - .5) * 9; dy = (fbm(S, S, 14, 14, 72, 3) - .5) * 9; k, e, r, u, v = tiles(S, S, n, n, 7, 3); e = warp(e.astype(np.float32), dx, dy)
    f = fbm(S, S, 6, 6, 5, 7, .62); g = noise(S, S, 640, 640, 9); m = fbm(S, S, 40, 40, 19, 4, .7); st = np.clip((fbm(S, S, 3, 3, 12, 5, .6) - .50) * 3., 0, 1); c = mix(hexc('#7c7972'), hexc('#a9a59c'), np.clip(.50 + (f - .5) * .85 + (r[..., 0] - .5) * .30 + (m - .5) * .5 + (g - .5) * .30, 0, 1))
    warm = np.clip((r[..., 1] - .55) * 1.4, 0, .5); c = mix(c, c * np.array([1.05, 1., .92]), warm); c = c * (1 - .20 * st[..., None]); sp = (noise(S, S, 420, 420, 33) > .93).astype(np.float32) * .10; c = c * (1 - sp[..., None]); c = mix(c, hexc('#6f6b62'), np.clip(1 - e / 7, 0, 1) * .38)
    j = np.clip(1 - e / 2.2, 0, 1); c = mix(c, hexc('#58534a'), j * .9); rs = np.random.default_rng(8); P = np.zeros((S, S), np.float32); jj = np.argwhere((e < 1.4) & (rs.random((S, S)) < .010))
    for y, x in jj[: 5200]: cv2.circle(P, (int(x), int(y)), int(rs.integers(1, 4)), float(rs.uniform(.55, 1.)), -1, cv2.LINE_AA)
    c = mix(c, hexc('#cfc9ba'), np.clip(P, 0, 1) * .85); hl = cracks(S, 16, 4, (60, 300)); c = c * (1 - .42 * hl[..., None]); save('slabs', c, 84); hm = np.minimum(e, 9) * .32 + m * 1.6 + P * 1.6 - hl * 1.5; save('slabs_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.), .8), 78)
def court(S=2048):
    """the ball court: one skin of cement, worn, patched and cracked (6 m)"""
    f = fbm(S, S, 5, 5, 25, 7, .62); m = fbm(S, S, 30, 30, 29, 5, .65); g = noise(S, S, 700, 700, 39); c = mix(hexc('#7f7c75'), hexc('#aba79e'), np.clip(.5 + (f - .5) * 1.1 + (m - .5) * .55 + (g - .5) * .28, 0, 1)); p = fbm(S, S, 3, 3, 41, 3); q = np.clip((p - .66) * 14, 0, 1); c = mix(c, c * 1.05 + 3, q * .7)
    st = np.clip((fbm(S, S, 6, 6, 51, 5, .6) - .58) * 4, 0, 1); c = c * (1 - .22 * st[..., None]); hl = cracks(S, 34, 14, (160, 900), 1.6); c = c * (1 - .50 * hl[..., None]); pit = (noise(S, S, 300, 300, 77) > .955).astype(np.float32); pit = cv2.GaussianBlur(pit, (0, 0), .8); c = c * (1 - .20 * pit[..., None]); save('yardcon', c, 82); save('yardcon_n', normal(cv2.GaussianBlur((m * 2.6 - hl * 2.2 - pit * 1.2).astype(np.float32), (0, 0), 1.1), .8), 74)
def bark(W=1024, H=1024):
    """an old khaya's bark: grey-brown, flecked all over with paler scales and dark pits, great damp patches down it, a little lichen (1.2 m round, 1.2 m up)"""
    f = fbm(H, W, 7, 9, 9, 7, .68); fine = fbm(H, W, 70, 90, 23, 4, .75); mid = fbm(H, W, 22, 30, 29, 5, .7); g = noise(H, W, 420, 420, 19); k = np.clip(.46 + (f - .5) * .8 + (mid - .5) * .95 + (fine - .5) * .95 + (g - .5) * .25, 0, 1); c = mix(hexc('#443a2e'), hexc('#8c8070'), k)
    a = fbm(H, W, 34, 52, 31, 3, .6); li = np.clip((a - .60) * 9, 0, 1) * np.clip(fine * 1.6 - .2, 0, 1); c = mix(c, hexc('#b5a78f'), li * .62); b = fbm(H, W, 30, 60, 41, 3, .6); dk = np.clip((b - .60) * 9, 0, 1); c = mix(c, hexc('#2f271e'), dk * .60); s = np.clip((fbm(H, W, 1, 5, 51, 5, .6) - .52) * 3.4, 0, 1); c = c * (1 - .34 * s[..., None]); w = np.clip((fbm(H, W, 4, 5, 61, 5, .6) - .60) * 5, 0, 1); c = mix(c, hexc('#a3a08c'), w * .30 * np.clip(fine * 2 - .4, 0, 1)); m = np.clip((fbm(H, W, 3, 4, 67, 5, .6) - .62) * 5, 0, 1); c = mix(c, hexc('#626a48'), m * .30)
    save('bark', c, 82); hm = mid * 3.4 + fine * 3.2 + li * 1.6 - dk * 2.2; save('bark_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.0), 1.15), 74)
def roof(name, base, dark, lite, moss, wear, seed, S=2048, nx=12, ny=8):
    """interlocking clay tiles, old: each with its two channels, the row above throwing a shadow on it (2.52 m across by 2.64 m up the slope)"""
    k, e, r, u, v = tiles(S, S, nx, ny, 0, seed, .5); u = u.astype(np.float32); v = v.astype(np.float32); sag = (fbm(S, S, 3, 3, seed + 3, 3) - .5) * 10
    f = fbm(S, S, 9, 9, seed + 1, 6, .62); g = noise(S, S, 520, 520, seed + 2); fine = fbm(S, S, 50, 50, seed + 7, 4, .7); prof = .5 + .5 * np.cos(2 * np.pi * (u * 2)); rib = np.exp(-((u - .97) / .05) ** 2) + np.exp(-((u - .02) / .05) ** 2)
    c = mix(hexc(dark), hexc(base), np.clip(.45 + (r[..., 0] - .5) * .75 + (f - .5) * .9 + (fine - .5) * .5, 0, 1)); c = mix(c, hexc(lite), np.clip((r[..., 1] - .72) * 2.2, 0, .55) * np.clip(fine * 1.6, 0, 1)); w = np.clip((fbm(S, S, 6, 6, seed + 11, 5, .6) - .5) * 3, 0, 1) * wear; c = mix(c, hexc('#4b443b'), w * .65)
    mo = np.clip((fbm(S, S, 5, 5, seed + 13, 5, .62) - .5) * 4, 0, 1) * moss; c = mix(c, hexc('#66683f'), mo * (.35 + .5 * (1 - prof))); low = 1 - v                                      # (v runs down the picture, the picture's foot is the row's lower edge)
    sh = np.clip(1 - v / .14, 0, 1) ** 1.4; c = c * (1 - .66 * sh[..., None]); c = c * (.80 + .26 * prof[..., None]) * (1 - .10 * rib[..., None]); lip = np.clip((v - .955) / .03, 0, 1); c = c * (1 + .13 * lip[..., None]); gap = np.clip(1 - np.minimum(u, 1 - u) / .013, 0, 1); c = c * (1 - .48 * gap[..., None]); c = c * (.92 + .16 * g[..., None])
    save(name, c, 82); hm = prof * 7 + v * 13 + fine * 2 - gap * 5; save(name + '_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.4), .55), 76)
def lime(S=1024):
    """lime wash: nearly even, laid with a broad brush, a few faint runs; nothing on it that would be read as a mark (3 m)"""
    f = fbm(S, S, 4, 4, 5, 6, .6); br = fbm(S, S, 46, 9, 9, 4, .6); g = noise(S, S, 420, 420, 3); c = 236 + (f - .5) * 26 + (br - .5) * 13 + (g - .5) * 5; hl = cracks(S, 5, 31, (60, 260), 1.); c = c * (1 - .05 * hl); c = np.stack([c, c * .996, c * .985], 2); save('limefresh', c, 88)
    h = br * 1.6 + fbm(S, S, 80, 80, 15, 4, .7) * 1.4; save('lime_n', normal(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.2), .55), 80)
def oldlime(S=2048):
    """ochre lime wash many years old: coats of it, rain down it, the undercoat showing where it has flaked (3.4 m)"""
    f = fbm(S, S, 4, 5, 5, 7, .62); m = fbm(S, S, 22, 26, 7, 5, .65); g = noise(S, S, 520, 520, 13); c = mix(hexc('#b8923f'), hexc('#dcb868'), np.clip(.5 + (f - .5) * 1.1 + (m - .5) * .5 + (g - .5) * .16, 0, 1)); run = np.clip((fbm(S, S, 2, 60, 21, 4, .6) - .5) * 2.6, 0, 1) * np.clip(fbm(S, S, 3, 6, 23, 3) * 1.5 - .3, 0, 1); c = mix(c, hexc('#7c6a45'), run * .38)
    p = fbm(S, S, 9, 9, 33, 6, .66); fl = np.clip((p - .66) * 26, 0, 1); c = mix(c, mix(hexc('#cdbb8d'), hexc('#a59a80'), m), fl * .85); ed = np.clip(1 - np.abs(p - .662) * 170, 0, 1); c = c * (1 - .20 * ed[..., None]); q = fbm(S, S, 7, 7, 43, 6, .66); c2 = np.clip((q - .70) * 30, 0, 1); c = mix(c, hexc('#8b8272'), c2 * .8); hl = cracks(S, 10, 19, (90, 420), 1.2); c = c * (1 - .30 * hl[..., None]); save('yellowold', c, 84); save('yellow_n', normal(cv2.GaussianBlur((m * 1.8 - fl * 2.6 - c2 * 2).astype(np.float32), (0, 0), 1.2), .8), 76)
def patfl(S=1024, n=4):
    """the arcade's floor: cement tiles 20 cm wide, a brick-red flower of four broad lobes on ochre, cream in the corners (.8 m)"""
    y, x = np.mgrid[0:S, 0:S].astype(np.float32); t = S / n; u = (x % t) / t * 2 - 1; v = (y % t) / t * 2 - 1; st = lambda e, w=.05: np.clip(.5 - e / w, 0, 1); q = fbm(S, S, 18, 18, 4, 5, .6); g = noise(S, S, 330, 330, 8)
    o, red, lite, cr = hexc('#c08a45'), hexc('#8a4526'), hexc('#d8ae6c'), hexc('#d9c39a'); c = np.zeros((S, S, 3), np.float32) + o
    lob = np.minimum.reduce([np.hypot(u - a * .40, v - b * .40) - .30 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]); c = mix(c, red, st(lob)); c = mix(c, red, st(np.abs(u) + np.abs(v) - .52)); inn = np.minimum.reduce([np.hypot(u - a * .40, v - b * .40) - .125 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]); c = mix(c, hexc('#a4633a'), st(inn)); c = mix(c, lite, st(np.maximum(np.abs(u), np.abs(v)) - .10))
    cor = np.hypot(np.abs(u) - 1, np.abs(v) - 1); c = mix(c, red, st(cor - .40)); c = mix(c, lite, st(cor - .30)); c = mix(c, cr, st(cor - .16)); mid = np.minimum(np.hypot(np.abs(u) - 1, v), np.hypot(u, np.abs(v) - 1)); c = mix(c, lite, st(mid - .13)); e = np.minimum(1 - np.abs(u), 1 - np.abs(v)); c = c * (.62 + .38 * np.clip(e / .03, 0, 1))[..., None]
    wear = np.clip((fbm(S, S, 5, 5, 14, 5, .6) - .45) * 1.6, 0, .5); c = mix(c, hexc('#b39a72'), wear * .5); c = c * (.84 + .24 * q[..., None] + .10 * (g[..., None] - .5)); save('patfl', c, 86)
def plank(H=1024, W=2048, m=(4., 2.), b=.143):
    """the second floor's boards: narrow, long, grey with wear along the way feet go, black in their joints (4 × 2 m)"""
    n = int(round(m[1] / b)); sh = H / n; rs = np.random.default_rng(6); y, x = np.mgrid[0:H, 0:W].astype(np.float32); j = np.minimum((y / sh).astype(int), n - 1); off = rs.random(n) * W; ton = rs.normal(1, .085, n); seam = rs.random(n) * W; seam2 = (seam + W * rs.uniform(.42, .58, n)) % W; X = (x + off[j].astype(np.float32)) % W
    gr = noise(H, W, H / 2.4, 9, 5); gr2 = noise(H, W, H / 7, 5, 15); gr = cv2.remap(gr, X, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); gr2 = cv2.remap(gr2, X, y + 4 * np.sin(X / 90.), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); k = np.clip(.5 + (gr - .5) * .75 + (gr2 - .5) * .75, 0, 1); c = mix(hexc('#3b322c'), hexc('#5f5249'), k) * ton[j][..., None]
    wr = fbm(H, W, 5, 9, 25, 6, .62); c = mix(c, hexc('#8a7d72') * (.8 + .4 * gr[..., None]), np.clip((wr - .47) * 2.4, 0, .62)); vv = y - j * sh; e = np.minimum(vv, sh - vv); s1 = np.minimum(np.abs(x - seam[j]), np.abs(x - seam2[j])); e = np.minimum(e, s1); c = mix(hexc('#120e0c'), c, np.clip((e - .9) / 1.6, 0, 1)); nl = np.minimum(np.hypot(s1 - 11, vv - sh * .25), np.hypot(s1 - 11, vv - sh * .75)); c = c * (1 - .55 * np.clip(2.4 - nl, 0, 1))[..., None]; save('plank', c, 84); save('plank_n', normal(cv2.GaussianBlur((np.minimum(e, 5) * .8 + gr * 1.3 + gr2 * 1.2).astype(np.float32), (0, 0), .9), .55), 76)
def terrazzo(name, base, chips, S=1024, n=9000, seed=3, q=84):
    r = np.random.default_rng(seed); im = np.full((S * 2, S * 2, 3), rgb(base), np.uint8)
    for i in range(n):
        x, y = r.integers(0, 2 * S, 2); a = r.uniform(3, 11) * (1 if r.random() < .8 else 1.5); p = [(x + a * np.cos(t) * r.uniform(.5, 1), y + a * np.sin(t) * r.uniform(.5, 1)) for t in np.linspace(0, 6.28, 7)[:-1]]; c = tuple(int(min(255, v * r.uniform(.88, 1.1))) for v in rgb(chips[r.integers(len(chips))]))
        for dx in (0, -2 * S, 2 * S):
            for dy in (0, -2 * S, 2 * S):
                if -18 < x + dx < 2 * S + 18 and -18 < y + dy < 2 * S + 18: cv2.fillPoly(im, [np.array(p, np.int32) + [dx, dy]], c, cv2.LINE_AA)
    c = cv2.resize(im, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32); f = fbm(S, S, 5, 5, seed + 4, 5, .6); save(name, c * (.86 + .28 * f[..., None]), q)
def lattice(W=1536, H=218):
    """the arcade's parapet: cement blocks in groups of two, three and two, each a round boss held by four arms, dark between (3.1 × .44 m)"""
    s = 3; p = W * s / 3.1; A = Image.new('L', (W * s, H * s), 255); d = ImageDraw.Draw(A); C = Image.new('RGB', (W * s, H * s), rgb('#dcc078')); dc = ImageDraw.Draw(C); hh = H * s; m = .055 * p; w = (3.1 - .20) / 7 * p; x = 0; cy = hh * .50; R = .172 * p
    dc.rectangle([0, 0, W * s, .05 * p], rgb('#efece0'))
    for g in (2, 3, 2):
        for i in range(g):
            cx = x + w * (i + .5); a, b = R * .98, R * .36
            for t in range(4):
                cs, sn = math.cos(t * math.pi / 2), math.sin(t * math.pi / 2); q = [(-a * .80, -a), (a * .80, -a), (b * .62, -b * 1.30), (-b * .62, -b * 1.30)]; q = [(cx + X * cs - Y * sn, cy + X * sn + Y * cs) for X, Y in q]; d.polygon(q, 0); dc.line(q + [q[0]], rgb('#9b8452'), int(.010 * p))
            dc.ellipse([cx - b * 1.02, cy - b * 1.02, cx + b * 1.02, cy + b * 1.02], rgb('#e9e2cf'), rgb('#a8945c'), int(.008 * p))
        x += w * g
        if x < W * s - 2 * p * .1: dc.rectangle([x, 0, x + .10 * p, hh], rgb('#efece0')); x += .10 * p
    a = np.array(A.resize((W, H), Image.LANCZOS)); c = np.array(C.resize((W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, W, 3, 16, 2, 5); alpha('lattice', c * (.84 + .28 * f[..., None]), a, 90)
def glazed(name, w, h, cols, rows, frac, panels=1, frame='#2c1d1b', line='#d3c594', W=320, m=.075, b=.017, seed=3):
    """a leaf of a door or a window with its panes cut out (one sees what is behind), cream bars between them, below them panels lined in cream"""
    H = int(W * h / w); s = 3; p = W * s / w; im = Image.new('RGB', (W * s, H * s), rgb(frame)); A = Image.new('L', (W * s, H * s), 255); d = ImageDraw.Draw(im); da = ImageDraw.Draw(A); M, B = m * p, b * p; y1 = H * s * (1 - frac) - (M * .5 if frac else M); x0, x1, y0 = M, W * s - M, M; d.rectangle([x0, y0, x1, y1], rgb(line))
    for i in range(cols):
        for j in range(rows): da.rectangle([x0 + B + i * (x1 - x0 - B) / cols, y0 + B + j * (y1 - y0 - B) / rows, x0 + (i + 1) * (x1 - x0 - B) / cols, y0 + (j + 1) * (y1 - y0 - B) / rows], 0)
    if frac:
        Y0, Y1 = y1 + M, H * s - M * 1.35; g = M * .55; ww = (x1 - x0 - g * (panels - 1)) / panels
        for i in range(panels): X0 = x0 + i * (ww + g); d.rectangle([X0, Y0, X0 + ww, Y1], outline=rgb(line), width=int(B * 1.25)); d.rectangle([X0 + B * 2.6, Y0 + B * 2.6, X0 + ww - B * 2.6, Y1 - B * 2.6], rgb('#231716'))
    c = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); a = np.array(A.resize((W, H), Image.LANCZOS)); f = fbm(H, W, 14, 4, seed, 5, .6); c = c * (.80 + .36 * f[..., None]); alpha(name, c, a, 90)
def beaded(name, w, h, rows, frame='#271b1a', line='#cdbb8b', W=320, m=.075, slot='#1d1413', louv=None, seed=5):
    """a leaf of boards framed in cream beads: rows of (part of the height, how many side by side)"""
    H = int(W * h / w); s = 3; p = W * s / w; im = Image.new('RGB', (W * s, H * s), rgb(frame)); d = ImageDraw.Draw(im); M = m * p; T = H * s - M * (len(rows) + 1); y = M; tot = sum(r[0] for r in rows)
    for q, n in rows:
        hh = T * q / tot; g = M * .62; ww = (W * s - 2 * M - g * (n - 1)) / n
        for i in range(n):
            X = M + i * (ww + g); b = .013 * p; d.rectangle([X, y, X + ww, y + hh], rgb(slot))
            if louv is None: d.rectangle([X, y, X + ww, y + hh], outline=rgb(line), width=int(b * 1.5))
            else:
                k = int(hh / (.045 * p)); [d.polygon([(X, y + (j + .08) * hh / k), (X + ww, y + (j + .08) * hh / k), (X + ww, y + (j + .80) * hh / k), (X, y + (j + .80) * hh / k)], tuple(int(v * (1.03 - .10 * (j % 3))) for v in rgb(louv))) for j in range(k)]
        y += hh + M
    c = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, W, 14, 4, seed, 5, .6); save(name, c * (.80 + .36 * f[..., None]), 90)
def shutters(name, w, h, frame, slat, dark, W=256, step=.047, seed=4, mid=True, q=88):
    """a leaf of louvres: slats leaning out, each with its lit lip and the dark over the next"""
    H = int(W * h / w); p = W / w; m = .06 * p; y, x = np.mgrid[0:H, 0:W].astype(np.float32); t = ((y - m) / (step * p)) % 1; c = np.zeros((H, W, 3), np.float32) + hexc(slat); k = np.clip(.30 + 1.0 * t, 0, 1.12); k = np.where(t > .82, .28, k); c = mix(hexc(dark), c, np.clip(k, 0, 1)) * np.where(t < .10, 1.10, 1.)[..., None]
    in_ = (x > m) & (x < W - m) & (y > m) & (y < H - m)
    if mid: in_ &= np.abs(y - H * .52) > m * .55
    e = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)); fr = np.zeros((H, W, 3), np.float32) + hexc(frame); fr = fr * (.86 + .14 * np.clip(e / 5, 0, 1))[..., None]; c = np.where(in_[..., None], c, fr); ed = np.abs(x - m) < 1.4; c = np.where((ed & (y > m) & (y < H - m))[..., None], c * .6, c); f = fbm(H, W, 9, 3, seed, 5, .6); g = noise(H, W, H / 3, 40, seed + 2); save(name, c * (.80 + .30 * f[..., None] + .10 * (g[..., None] - .5)), q)
def brickbare(S=1536):
    """an old wall by the bicycles: red bricks, their joints fallen out, grey plaster left on it in maps, ochre wash left on the plaster (3 m)"""
    nx, ny = 12, 36; k, e, r, u, v = tiles(S, S, nx, ny, 9, 5, .5); dx = (fbm(S, S, 30, 30, 71, 3) - .5) * 7; e = warp(e.astype(np.float32), dx, dx.T); f = fbm(S, S, 8, 8, 3, 6, .62); m = fbm(S, S, 60, 60, 7, 4, .7); g = noise(S, S, 420, 420, 9)
    b = mix(hexc('#7d3f2c'), hexc('#b9674a'), np.clip(.5 + (r[..., 0] - .5) * .8 + (m - .5) * .7, 0, 1)); b = mix(b, hexc('#5d4038'), np.clip((r[..., 1] - .78) * 4, 0, .7)); b = mix(hexc('#8f8676'), b, np.clip(e / 2.5, 0, 1)); hol = np.zeros((S, S), np.float32)
    # bricks set on edge now and then show their four holes
    q = (r[..., 2] > .80); uu = (u * 4) % 1 - .5; vv = v - .5; hol = np.where(q & (np.hypot(uu * .55, vv) < .17), 1., 0.).astype(np.float32); b = b * (1 - .72 * cv2.GaussianBlur(hol, (0, 0), .8)[..., None])
    p = fbm(S, S, 5, 5, 23, 7, .60); pl = np.clip((p - .50) * 40, 0, 1); c = b; gr = mix(hexc('#8d8578'), hexc('#b3aa98'), np.clip(f * 1.1 + (g - .5) * .3, 0, 1)); c = mix(c, gr, pl); o = np.clip((fbm(S, S, 6, 6, 43, 6, .62) - .50) * 26, 0, 1) * np.clip((p - .53) * 40, 0, 1); c = mix(c, mix(hexc('#b08a45'), hexc('#cfae68'), f), o * .92); ed = np.clip(1 - np.abs(p - .497) * 150, 0, 1); c = c * (1 - .42 * ed[..., None])
    st = np.clip((fbm(S, S, 2, 14, 53, 5, .6) - .52) * 3, 0, 1); c = c * (1 - .30 * st[..., None]); save('barebrick', c, 82); hm = np.clip(e, 0, 5) * .6 * (1 - pl) + pl * 7 + m * 2 - hol * 5 + o * .8; save('barebrick_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.1), .7), 76)
def plates(W=1024, H=384):
    """what hung over each class's own piece of rail: a white enamel plate rimmed in red, the morning's class over the afternoon's"""
    im = Image.new('RGB', (W, H), rgb('#f1efe8')); d = ImageDraw.Draw(im); B = lambda s: font(FD + 'BeVietnamPro-Bold.ttf', s); L = [('12C2', '11D3'), ('12C1', '11D2'), ('12C3', '11D4'), ('12A1', '11A2'), ('12A3', '10A4'), ('12D1', '10D2'), ('12A5', '11A6'), ('12D4', '10C1')]
    for i, (a, b) in enumerate(L): x, y = (i % 4) * W / 4, (i // 4) * H / 2; d.rounded_rectangle([x + 5, y + 5, x + W / 4 - 6, y + H / 2 - 6], 10, rgb('#f4f2ec'), rgb('#b3262a'), 9); d.text((x + W / 8, y + H * .148), a, font=B(82), fill=rgb('#22307c'), anchor='mm'); d.text((x + W / 8, y + H * .352), b, font=B(82), fill=rgb('#b3262a'), anchor='mm')
    a = np.array(im).astype(np.float32); f = fbm(H, W, 6, 16, 4, 5); r = np.clip((fbm(H, W, 14, 36, 14, 5, .65) - .66) * 9, 0, 1); save('plates', mix(a * (.86 + .22 * f[..., None]), hexc('#7a4a2c'), r * .7), 90)
def posters07(W=1024, H=858):
    """the two great printed cloths by the entrance: sky, clouds, a bank of sunflowers, dragonflies, outlined words"""
    B = lambda s: font(FD + 'BeVietnamPro-ExtraBold.ttf', s); K = lambda s: font(FD + 'PatrickHand-Regular.ttf', s)
    def flower(im, x, y, r, rs):
        d = ImageDraw.Draw(im)
        for k, (R, n, c0, c1) in enumerate(((1., 21, '#c98a12', '#efb91e'), (.88, 19, '#d99a14', '#fbd63a'), (.70, 17, '#c06a10', '#f3b322'))):
            for i in range(n):
                a = i / n * 6.283 + k * .15 + rs.uniform(-.06, .06); q = np.array([np.cos(a), np.sin(a) * .94]); m = np.array([-q[1], q[0]]); o = np.array([x, y]); l = r * R * rs.uniform(.92, 1.06); w = r * .145
                P = [o + q * r * .30 - m * w * .5, o + q * l * .60 - m * w, o + q * l, o + q * l * .60 + m * w, o + q * r * .30 + m * w * .5]; d.polygon([tuple(v) for v in P], rgb(c1)); P2 = [o + q * r * .28 - m * w * .45, o + q * l * .52 - m * w * .30, o + q * l * .82, o + q * l * .52 + m * w * .30, o + q * r * .28 + m * w * .45]; d.polygon([tuple(v) for v in P2], rgb(c0))
        d.ellipse([x - r * .43, y - r * .41, x + r * .43, y + r * .41], rgb('#6a2f12'))
        for i in range(150): a = i * 2.39996; t = r * .41 * math.sqrt(i / 150); X, Y = x + t * math.cos(a), y + t * math.sin(a) * .95; s = r * .022; d.ellipse([X - s, Y - s, X + s, Y + s], rgb('#a8561c' if t > r * .25 else '#7a8a34' if t < r * .17 else '#8f4a18'))
    for name, L, bush, sd in (('poster07a', [('Học giỏi - Học chăm', B, 74, '#1f8a56', '#e8e27a', .125), ('PHONG CÁCH ĐẸP', B, 82, '#c4242a', '#ffffff', .255), ('Xứng đáng là học sinh', K, 78, '#2a4fa3', None, .385), ('PHAN ĐÌNH PHÙNG', B, 80, '#c4242a', '#ffffff', .515)], (.20, .76), 5), ('poster07b', [('Nhà trường văn hoá', B, 60, '#26368f', '#ffffff', .115), ('THẦY DẠY GIỎI', B, 100, '#c4242a', '#ffffff', .285), ('Học sinh văn minh', B, 70, '#1f8a72', '#d8e27a', .435), ('thanh lịch, hiện đại', B, 70, '#1f8a72', '#d8e27a', .545)], (.16, .745), 8)):
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; sky = hexc('#4aa3d8') * (1 - y) + hexc('#eaf3f3') * y; cl = np.clip((fbm(H, W, 4, 4, sd, 6, .58) - .44) * 3.4, 0, 1)[..., None]; im = Image.fromarray(np.clip(sky * (1 - cl) + 250 * cl, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); rs = np.random.default_rng(sd)
        for i in range(620): a, t = rs.uniform(0, 6.28), rs.random() ** .5; X = (bush[0] + .125 * t * math.cos(a)) * W; Y = (bush[1] - .02 + .085 * t * math.sin(a) * (1 if math.sin(a) < 0 else .6)) * H; s = rs.uniform(4, 11); d.ellipse([X - s, Y - s * .7, X + s, Y + s * .7], rgb(('#3f8a34', '#2f6f2c', '#5aa844', '#76bd55')[int(rs.integers(4))]))
        d.rectangle([0, H * .955, W, H], rgb('#4d8038'))
        for X, Y, r in ((.55, .90, 66), (.33, .93, 60), (.44, .84, 84), (.70, .89, 80), (.82, .95, 70), (.24, .95, 62)): d.line([(X * W, Y * H), (X * W + 14, H)], fill=rgb('#3f7430'), width=13); [d.ellipse([X * W + s * 26 - 30, Y * H + r + g - 13, X * W + s * 26 + 30, Y * H + r + g + 13], rgb('#3f7d33')) for s, g in ((1, 6), (-1, 22))]; flower(im, X * W, Y * H, r, rs)
        for X, Y, r in ((.07, .885, 150), (.955, .865, 142)): flower(im, X * W, Y * H, r, rs)
        for X, Y, a in ((.10, .60, .3), (.60, .69, -.2), (.44, .66, .1), (.86, .62, .5)):
            q = np.array([math.cos(a), math.sin(a)]); m = np.array([-q[1], q[0]]); o = np.array([X * W, Y * H]); d.line([tuple(o - q * 6), tuple(o + q * 22)], fill=rgb('#7a2f24'), width=4); [d.line([tuple(o), tuple(o + m * s * 24 + q * g)], fill=(150, 120, 110), width=3) for s in (1, -1) for g in (4, -5)]
        for s, F, z, c, o, Y in L:
            f = F(z); wd = d.textlength(s, font=f)
            if wd > W * .88: f = F(int(z * W * .88 / wd))
            d.text((W * .52 + 6, H * Y + 7), s, font=f, fill=(120, 140, 150), anchor='mm', stroke_width=8 if o else 0, stroke_fill=(120, 140, 150)) if o else None; d.text((W * .52, H * Y), s, font=f, fill=rgb(c), anchor='mm', stroke_width=8 if o else 1, stroke_fill=rgb(o) if o else rgb(c))
        a = np.array(im).astype(np.float32); a = a * (.90 + .16 * fbm(H, W, 5, 4, sd + 3, 4)[..., None]); save(name, a, 88)
def signs2():
    B = lambda s, k='Bold': font(FD + f'BeVietnamPro-{k}.ttf', s)
    im = Image.new('RGB', (512, 384), rgb('#e9ebea')); d = ImageDraw.Draw(im); [d.text((256, y), s, font=B(z), fill=rgb('#2b57a5'), anchor='mm') for s, z, y in (('VĂN PHÒNG', 74, 76), ('PHẨM', 74, 164), ('PHOTOCOPPY', 62, 312))]; d.ellipse([206, 222, 306, 262], rgb('#c4342c')); d.ellipse([222, 230, 290, 254], rgb('#e9ebea')); a = np.array(im).astype(np.float32); save('signvpp', a * (.84 + .22 * fbm(384, 512, 5, 6, 4, 5)[..., None]), 88)
    im = Image.new('RGB', (320, 128), rgb('#b9b0a0')); d = ImageDraw.Draw(im); d.text((160, 62), 'NAM', font=B(92), fill=rgb('#a8302a'), anchor='mm'); a = np.array(im).astype(np.float32); al = (np.abs(a - np.array(rgb('#b9b0a0'))).sum(2) > 90) * 255.; f = fbm(128, 320, 8, 20, 3, 4); alpha('signnam', a * (.8 + .3 * f[..., None]), al * (f > .28), 88)
    im = Image.new('RGB', (384, 160), rgb('#d98aa4')); d = ImageDraw.Draw(im); d.rectangle([5, 5, 378, 154], outline=(240, 236, 230), width=4); d.text((192, 80), 'CẦU THANG 3', font=B(50), fill=(250, 246, 240), anchor='mm'); save('signvp', np.array(im), 88)
    im = Image.new('RGB', (256, 128), rgb('#23508f')); d = ImageDraw.Draw(im); d.text((128, 62), 'P.18', font=B(80), fill=(244, 244, 238), anchor='mm'); save('sign18', np.array(im), 88)
def notices(W=1024, H=512):
    """a glazed notice board: lists, timetables, a few pictures cut from papers, none of it to be read"""
    r = np.random.default_rng(12); im = Image.new('RGB', (W, H), rgb('#3d6a57')); d = ImageDraw.Draw(im); x = 22
    while x < W - 90:
        w = int(r.integers(90, 170)); y = int(r.integers(22, 46))
        while y < H - 90:
            h = int(r.integers(90, 190)); h = min(h, H - 24 - y); c = [(238, 236, 226), (240, 232, 206), (226, 236, 240), (244, 220, 214)][int(r.integers(4))]; X = x + int(r.integers(-4, 5)); d.rectangle([X, y, X + w, y + h], c); t = y + 12; col = (70, 74, 86)
            if r.random() < .45: d.rectangle([X + 10, t, X + w - 10, t + 15], [(178, 44, 40), (40, 70, 140)][int(r.integers(2))]); t += 24
            if r.random() < .3: d.rectangle([X + 12, t, X + w - 12, t + 40], tuple(int(v) for v in r.integers(70, 200, 3))); t += 50
            while t < y + h - 10: d.line([(X + 9, t), (X + 9 + int((w - 20) * r.uniform(.5, 1)), t)], fill=col, width=2); t += 8
            y += h + int(r.integers(10, 20))
        x += w + int(r.integers(12, 22))
    a = np.array(im).astype(np.float32); gx = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]; gl = np.clip(1 - np.abs(gx - .3 - .25 * np.linspace(0, 1, H, dtype=np.float32)[:, None, None]) * 5, 0, 1); save('noticeg', a * .86 + 40 * gl, 84)
def goods(W=1024, H=512):
    """what the stall sold: sweets and biscuits hung in strips, tins, bags (colours only, nobody's name)"""
    r = np.random.default_rng(21); im = Image.new('RGB', (W, H), rgb('#2c2620')); d = ImageDraw.Draw(im); C = ['#d8422e', '#e8b32a', '#2f6fb8', '#3f9a55', '#e8862a', '#c93a78', '#f0ead8', '#7a3fa0', '#2fa0a8']
    for j in range(4):
        y0 = j * H / 4; d.rectangle([0, y0 + H / 4 - 7, W, y0 + H / 4], rgb('#b8bcbe')); x = 4
        while x < W - 14:
            w = int(r.integers(26, 62)); h = int(H / 4 * r.uniform(.58, .90)); n = int(r.integers(1, 5)); c = rgb(C[int(r.integers(len(C)))]); c2 = rgb(C[int(r.integers(len(C)))]); k = r.random()
            for i in range(n):
                X = x + i * (w + 2); Y = y0 + H / 4 - 8 - h
                if X + w > W: break
                if k < .55: d.rounded_rectangle([X, Y, X + w, Y + h], 5, c); d.rectangle([X + 2, Y + h * .34, X + w - 2, Y + h * .62], c2); d.ellipse([X + w * .25, Y + h * .1, X + w * .75, Y + h * .1 + w * .5], (245, 240, 228)); d.line([(X + w * .2, Y), (X + w * .2, Y + h)], fill=tuple(min(255, v + 50) for v in c), width=3)
                else: d.rectangle([X + 2, Y + 8, X + w - 2, Y + h], c); d.ellipse([X + 2, Y, X + w - 2, Y + 16], tuple(int(v * .7) for v in c2)); d.rectangle([X + 2, Y + h * .40, X + w - 2, Y + h * .72], (240, 236, 224))
            x += n * (w + 2) + int(r.integers(3, 12))
    save('goods', np.array(im).astype(np.float32) * (.80 + .34 * fbm(H, W, 6, 9, 3, 4)[..., None]), 84)
def breeze(W=512, H=512):
    """pierced blocks of cement laid as a window: four petals to a block (4 × 4)"""
    s = 3; A = Image.new('L', (W * s, H * s), 255); d = ImageDraw.Draw(A); n = 4; q = W * s / n
    for i in range(n):
        for j in range(n):
            cx, cy = (i + .5) * q, (j + .5) * q
            for a in range(4):
                t = a * math.pi / 2 + math.pi / 4; X, Y = cx + math.cos(t) * q * .21, cy + math.sin(t) * q * .21; P = [(X + q * .19 * math.cos(b) * (1 if abs(math.cos(b)) > .1 else .8), Y + q * .19 * math.sin(b)) for b in np.linspace(0, 6.283, 20)]; d.polygon(P, 0)
            d.line([(cx - q * .5, cy - q * .5 + q * .03), (cx + q * .5, cy - q * .5 + q * .03)], fill=255, width=int(q * .09))
    a = np.array(A.resize((W, H), Image.LANCZOS)); f = fbm(H, W, 10, 10, 3, 5, .6); alpha('breeze', mix(hexc('#8a8478'), hexc('#c2baa9'), f), a, 86)
def grille(W=384, H=560):
    """the old classrooms' window iron: thin bars in steps, a quarter round at either side (.80 × 1.19 m, photograph of 5/9/2006)"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); w = max(3, int(.012 * W * s / .8)); L = lambda *p: d.line([(x * W * s, y * H * s) for x, y in p], fill=255, width=w, joint='curve')
    for m in (0, 1):
        X = (lambda x: 1 - x) if m else (lambda x: x); Q = lambda *p: L(*[(X(x), y) for x, y in p])
        Q((.14, .02), (.14, .115)); Q((.273, .115), (.273, .90)); Q((0, .21), (.42, .21), (.42, .90)); Q((0, .305), (.273, .305)); Q((.14, .47), (.42, .47)); Q((.14, .70), (.42, .70)); Q((0, .62), (.14, .62)); Q(*[(.14 * math.sin(t), .50 - .095 * math.cos(t)) for t in np.linspace(0, np.pi / 2, 10)], (.14, .90))
    L((0, .02), (1, .02)); L((0, .115), (1, .115)); L((.42, .305), (.58, .305)); L((0, .90), (1, .90)); L((0, .98), (1, .98)); L((.5, .90), (.5, .98))
    f = fbm(H, W, 9, 9, 3, 4); alpha('grille', mix(hexc('#8d8468'), hexc('#b7ac8c'), f), np.array(A.resize((W, H), Image.LANCZOS)), 86)
def dry(S=512):
    """single fallen leaves, four by four, yellow, tan, brown, a few still green"""
    r = np.random.default_rng(5); n = 4; q = S // n; im = np.zeros((S, S, 4), np.uint8); im[..., :3] = (150, 120, 60); C = ['#d9b23a', '#c79a34', '#b07a34', '#8a5a2c', '#e2c65a', '#9c8a3c', '#a86a30', '#c9a83c', '#7a4a28', '#d2a63a', '#8f9a44', '#b98a3a', '#e0bc48', '#96632e', '#c4aa52', '#a98436']
    for i in range(16):
        cx, cy = (i % n + .5) * q, (i // n + .5) * q; a = r.uniform(-.5, .5) + (i % 2) * 1.57; L = q * .43; w = q * r.uniform(.15, .20); t = np.linspace(0, 1, 26); bend = r.uniform(-.35, .35); ax = np.stack([np.cos(a + bend * (t - .5)), np.sin(a + bend * (t - .5))], 1); mid = np.array([cx, cy]) + np.cumsum(ax, 0) * (2 * L / 26) - ax.mean(0) * L; pr = np.sin(np.pi * t ** .8) * w * (1 + .10 * np.sin(t * 19 + i)); nn = np.stack([-ax[:, 1], ax[:, 0]], 1); P = np.r_[mid + nn * pr[:, None], (mid - nn * pr[:, None])[::-1]]; c = hexc(C[i]); cv2.fillPoly(im, [np.round(P * 16).astype(np.int32)], (*[float(v) for v in c], 255), cv2.LINE_8, 4)
        cv2.polylines(im, [np.round(mid * 16).astype(np.int32)], False, (*[float(v * .72) for v in c], 255), 1, cv2.LINE_AA, 4)
        for k in range(4, 24, 3): [cv2.line(im, tuple(np.round(mid[k] * 16).astype(int)), tuple(np.round((mid[k] + ax[k] * 7 + s * nn[k] * pr[k] * .8) * 16).astype(int)), (*[float(v * .84) for v in c], 255), 1, cv2.LINE_AA, 4) for s in (1, -1)]
    f = fbm(S, S, 30, 30, 3, 4); a = im[..., 3]; c = im[..., :3].astype(np.float32) * (.82 + .32 * f[..., None]); bl = cv2.blur(c.astype(np.uint8), (15, 15)); c[a == 0] = bl[a == 0]; alpha('dry', c, a.astype(np.float32), 86)
def desk(W=1024, H=512):
    """a pupil's table after years of them: pale laminate, scratched, inked, gone at its corners down to the board (1.2 × .5 m)"""
    r = np.random.default_rng(17); f = fbm(H, W, 5, 9, 3, 6, .6); c = mix(hexc('#d0a87a'), hexc('#e8cba2'), np.clip(f * 1.2 - .1, 0, 1)); g = wood(H, W, '#dcb88a', '#c89a68', '#ebd0aa', 41, (1.2, .5), 12, .5, .5, .3); c = mix(c, g, np.full((H, W), .5, np.float32)); im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)); L = Image.new('L', (W, H), 0); d = ImageDraw.Draw(L)
    for i in range(150): x, y = r.uniform(0, W), r.uniform(0, H); a = r.normal(0, .8); l = r.exponential(46); d.line([(x, y), (x + l * math.cos(a), y + l * math.sin(a))], fill=int(r.integers(30, 120)), width=1)
    for i in range(26):
        x, y = r.uniform(40, W - 90), r.uniform(20, H - 40); n = int(r.integers(8, 26)); q = [(x + j * 3.2, y + 6 * math.sin(j * r.uniform(1.1, 1.5)) + r.normal(0, 1.4)) for j in range(n)]; d.line(q, fill=int(r.integers(70, 170)), width=2)
    a = np.array(L).astype(np.float32) / 255; c = np.array(im).astype(np.float32); c = mix(c, hexc('#3d3a5c'), a * .8); y, x = np.mgrid[0:H, 0:W].astype(np.float32); e = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)); cor = np.minimum(np.hypot(np.minimum(x, W - x), H - y), 1e9); n1 = fbm(H, W, 6, 12, 23, 6, .62); pe = np.clip((n1 * 150 - 66 - e - np.clip(cor - 60, 0, 200) * .11) / 4, 0, 1); board_ = mix(hexc('#6d4a2e'), hexc('#9a7048'), fbm(H, W, 40, 60, 9, 4, .7)); c = mix(c, board_, pe); ed = np.clip(1 - np.abs(pe - .5) * 2.2, 0, 1); c = c * (1 - .35 * ed[..., None]); save('desk', c, 86)
def skirt(W=2048, H=256):
    """the foot of the corridor's walls: the ochre stops short of the floor at a ragged line, under it old white, grey at the floor; cut out of its picture"""
    x = np.arange(W); e = .52 + .20 * (noise(1, W, 1, 7, 3)[0] - .5) + .34 * np.clip(noise(1, W, 1, 24, 5)[0] - .62, 0, 1) - .22 * np.clip(.36 - noise(1, W, 1, 24, 7)[0], 0, 1) + .10 * (noise(1, W, 1, 90, 8)[0] - .5) + .05 * (noise(1, W, 1, 330, 9)[0] - .5); y = 1 - (np.arange(H) + .5) / H; f = fbm(H, W, 6, 48, 11, 6, .62); g = noise(H, W, 90, 700, 4); lim = e[None] + (f - .5) * .16; a = (y[:, None] < lim); c = mix(hexc('#a9a294'), hexc('#dcd7cb'), np.clip(f * 1.2 - .15 + (g - .5) * .2, 0, 1)); c = c * (.66 + .34 * np.clip(y[:, None] * 6, 0, 1))[..., None]; ed = np.clip(1 - (lim - y[:, None]) / .035, 0, 1); c = c * (1 - .30 * ed[..., None]); alpha('skirt', c, a * 255., 88)
def rails(W=1024, w=1.31, h=.72):
    """the windows' rails, painted cream: square bars, under the hand-rail a row of paired scrolls"""
    H = int(W * h / w); s = 3; p = W * s / w
    for name, curls in (('railc', 1), ('railp', 0)):
        A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); n = 10; y = lambda v: (h - v) * p; d.rectangle([0, y(.05), W * s, y(.02)], 255)
        for i in range(n): X = (i + .5) * w / n * p; d.line([(X, y(.03)), (X, y(h - .13 if curls else h))], fill=255, width=int(.015 * p))
        if curls:
            d.rectangle([0, y(h - .125), W * s, y(h - .142)], 255); c = w / n
            for i in range(n):
                for sg in (-1, 1):
                    q = []
                    for t in np.linspace(0, 4.4, 30): r = .040 * (1 - .15 * t); q.append((((i + .5) * c + sg * (c * .25) + sg * r * math.cos(t + .6)) * p, y(h - .066 + r * 1.12 * math.sin(t + .6))))
                    d.line(q, fill=255, width=int(.011 * p), joint='curve')
        f = fbm(H, W, 10, 20, 4, 5, .6); c = mix(hexc('#a89c80'), hexc('#e2d9c0'), np.clip(f * 1.5 - .1, 0, 1)); ru = np.clip((fbm(H, W, 20, 40, 14, 4, .6) - .62) * 7, 0, 1); c = mix(c, hexc('#7a4a2c'), ru * .7); alpha(name, c, np.array(A.resize((W, H), Image.LANCZOS)), 86)
def ringgate(W=384, H=1120, w=.74, h=2.24):
    """a leaf of the stair's iron door, painted yellow long ago: rings joined by bars above, a panel of upright bars from the hip down (19/5/2008)"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); p = W * s / w; lw = int(.011 * p); y0 = (h - .80) * p
    rings_(d, W, H, s, 3, 4, .03 * p, y0, .066 * p, lw); [d.line([(i * W * s / 5, y0), (i * W * s / 5, H * s)], fill=255, width=lw) for i in range(1, 5)]; d.line([(0, y0 + .40 * p), (W * s, y0 + .40 * p)], fill=255, width=lw)
    d.rectangle([0, 0, W * s - 1, H * s - 1], outline=255, width=int(.032 * p)); d.rectangle([0, y0 - .016 * p, W * s, y0 + .016 * p], fill=255); ironpaint('ringgate', A, W, H, 4)
def hoopboard(W=768, H=470):
    """a basket's board: white paint gone grey, its square, a scrawl or two"""
    im = Image.new('RGB', (W, H), rgb('#dcdcd2')); d = ImageDraw.Draw(im); d.rectangle([4, 4, W - 5, H - 5], outline=rgb('#39424c'), width=12); d.rectangle([W * .355, H * .44, W * .645, H * .86], outline=rgb('#39424c'), width=11); r = np.random.default_rng(4)
    for x, y, n, sc in ((.12, .30, 9, 20), (.74, .24, 12, 15), (.10, .74, 7, 24), (.80, .70, 8, 18), (.46, .24, 6, 20)): t = np.linspace(0, n, n * 9); d.line([(W * x + t_ * sc * .55 + sc * .5 * math.cos(t_ * 3.1), H * y + sc * .8 * math.sin(t_ * 2.7) + r.normal(0, 1)) for t_ in t], fill=rgb(('#4a5a8a', '#7a3a3a', '#5a5a5a')[int(r.integers(3))]), width=4, joint='curve')
    a = np.array(im).astype(np.float32) * (.76 + .30 * fbm(H, W, 6, 9, 3, 5, .6)[..., None]); rn = np.clip((fbm(H, W, 3, 30, 13, 4, .6) - .55) * 4, 0, 1); save('hoop', mix(a, hexc('#7a5a40'), rn * .35), 86)
def spokes(S=256):
    s = 4; A = Image.new('L', (S * s, S * s), 0); d = ImageDraw.Draw(A); c = S * s / 2
    for i in range(28): a = i / 28 * 6.283; b = a + (.42 if i % 2 else -.42); d.line([(c + c * .09 * math.cos(b), c + c * .09 * math.sin(b)), (c + c * .99 * math.cos(a), c + c * .99 * math.sin(a))], fill=255, width=int(1.7 * s))
    alpha('spokes', np.zeros((S, S, 3), np.float32) + 196, np.array(A.resize((S, S), Image.LANCZOS)), 84)
def wire(S=64):
    """a basket's mesh, 3 cm to a side of the picture"""
    y, x = np.mgrid[0:S, 0:S]; a = ((x % 32) < 7) | ((y % 32) < 7); alpha('wire', np.zeros((S, S, 3), np.float32) + 40, a * 255., 84)
def archtop(W=768, H=144):
    """the light over an arcade's door, divided in four, each of two panes"""
    s = 3; im = Image.new('RGB', (W * s, H * s), rgb('#231817')); A = Image.new('L', (W * s, H * s), 255); d = ImageDraw.Draw(im); da = ImageDraw.Draw(A); p = W * s / 2.56
    for i in range(4):
        x0 = (i * .64 + .07) * p; x1 = ((i + 1) * .64 - .07) * p; y0, y1 = .03 * p, H * s - .05 * p; d.rectangle([x0, y0, x1, y1], rgb('#b9ae86')); b = .016 * p; m = (x0 + x1) / 2; [da.rectangle([q0, y0 + b, q1, y1 - b], 0) for q0, q1 in ((x0 + b, m - b / 2), (m + b / 2, x1 - b))]
    c = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); alpha('archtop', c * (.8 + .36 * fbm(H, W, 3, 14, 5, 5, .6)[..., None]), np.array(A.resize((W, H), Image.LANCZOS)), 88)
def stagefl(S=1024, n=4):
    """the stage's floor: tiles of pinkish terrazzo 40 cm wide (1.6 m)"""
    r = np.random.default_rng(15); im = np.full((S, S, 3), rgb('#ab8c80'), np.uint8); C = ['#bb9f92', '#d2c0b2', '#93705f', '#7f5f54', '#e2d8cc', '#a57c6e', '#6d5a52']
    for i in range(16000): x, y = r.integers(0, S, 2); a = r.uniform(1.2, 3.6); p = [(x + a * np.cos(t) * r.uniform(.5, 1), y + a * np.sin(t) * r.uniform(.5, 1)) for t in np.linspace(0, 6.28, 6)[:-1]]; cv2.fillPoly(im, [np.array(p, np.int32)], rgb(C[int(r.integers(len(C)))]), cv2.LINE_AA)
    k, e, q, u, v = tiles(S, S, n, n, 4, 5); f = fbm(S, S, 5, 5, 9, 6, .6); c = im.astype(np.float32) * (.84 + .26 * f + (q[..., 0] - .5) * .14)[..., None]; st = np.clip((fbm(S, S, 4, 4, 19, 5, .6) - .55) * 3, 0, 1); c = c * (1 - .11 * st[..., None]); save('stagefl', mix(hexc('#5d4a42'), c, np.clip(e / 1.6, 0, 1)), 84)
def coping(W=1024, H=128):
    """the parapet's cap: dark red tiles 25 cm long, pale mortar between them (1 m)"""
    x = np.mgrid[0:H, 0:W][1].astype(np.float32); u = (x % 256) / 256; q = np.random.default_rng(3).random(4)[(x // 256).astype(int)]; f = fbm(H, W, 4, 24, 5, 5, .65); g = noise(H, W, 60, 480, 8); c = mix(hexc('#7c3a2e'), hexc('#a85a46'), np.clip(f * .9 + (q - .5) * .35 + (g - .5) * .3, 0, 1)); e = np.minimum(u, 1 - u) * 256; save('coping', mix(hexc('#a3917f'), c, np.clip((e - 2) / 2, 0, 1)), 86)
def tile30(S=1024, n=5):
    """the stair-hall's floor: white tiles 30 cm wide, walked grey (1.5 m)"""
    k, e, r, u, v = tiles(S, S, n, n, 4, 18); f = fbm(S, S, 9, 9, 15, 6, .62); g = noise(S, S, 420, 420, 6); c = mix(hexc('#b3ada0'), hexc('#dcd7cb'), np.clip(.5 + (f - .5) * 1.3 + (r[..., 0] - .5) * .3 + (g - .5) * .25, 0, 1)); sp = np.clip((noise(S, S, 90, 90, 41) - .90) * 9, 0, 1); c = c * (1 - .28 * sp[..., None]); save('tile30', mix(hexc('#6f685c'), c, np.clip(e / 1.5, 0, 1)), 84)
def plaques():
    im = Image.new('RGB', (768, 256), rgb('#e8e4d6')); d = ImageDraw.Draw(im); d.rectangle([7, 7, 760, 248], outline=rgb('#8f2a26'), width=6); [d.text((384, y), t, font=font(FD + 'BeVietnamPro-Bold.ttf', z), fill=rgb(c), anchor='mm') for t, z, y, c in (('TRƯỜNG SƯ PHẠM', 74, 84, '#8f2a26'), ('MẪU GIÁO', 90, 180, '#8f2a26'))]; save('signmg', np.array(im).astype(np.float32) * (.86 + .2 * fbm(256, 768, 4, 9, 3, 5)[..., None]), 88)
def foldgate(W=1024, H=1024, w=1.65, h=2.0):
    """a folding gate of thin steel, cream once: upright channels, two crossing sets of flat bars riveted to them"""
    s = 2; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); p = W * s / w; n = 15; c = W * s / n; m = 5; q = H * s / m
    for i in range(n + 1): d.line([(i * c, 0), (i * c, H * s)], fill=255, width=int(.013 * p))
    for j in range(m):
        for i in range(-2, n + 2):
            for o in (0, .5): y0 = (j + o * .0) * q + q * .10; d.line([(i * c, y0), ((i + 2) * c, y0 + q * .80)], fill=255, width=int(.009 * p)) if o == 0 else d.line([((i + 2) * c, y0), (i * c, y0 + q * .80)], fill=255, width=int(.009 * p))
    d.rectangle([0, 0, W * s, .02 * p], 255); d.rectangle([0, H * s - .03 * p, W * s, H * s], 255); f = fbm(H, W, 20, 14, 4, 5, .6); c_ = mix(hexc('#a39264'), hexc('#cfc295'), f); ru = np.clip((fbm(H, W, 40, 30, 14, 4, .6) - .58) * 6, 0, 1); alpha('foldgate', mix(c_, hexc('#6a4a30'), ru * .6), np.array(A.resize((W, H), Image.LANCZOS)), 84)
def ndoor(W=320, w=.72, h=2.32):
    """the lavatory's door: a small light over a tall board and a short one, broad white beads"""
    H = int(W * h / w); s = 3; im = Image.new('RGB', (W * s, H * s), rgb('#2b2120')); d = ImageDraw.Draw(im); p = W * s / w
    for y0, y1, c in ((.07, .46, '#8f8562'), (.56, 1.60, '#30211e'), (1.70, 2.23, '#30211e')): d.rectangle([.09 * p, y0 * p, (w - .09) * p, y1 * p], rgb('#dcd6c6')); d.rectangle([.135 * p, (y0 + .045) * p, (w - .135) * p, (y1 - .045) * p], rgb(c))
    c = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); save('ndoor', c * (.80 + .34 * fbm(H, W, 14, 4, 8, 5, .6)[..., None]), 88)
def dark_leaves():
    from stex import leafp
    leafp('casedark', .62, 1.9, 2, 4, 0, '#474d45', line='#b9ae86', seed=5); leafp('doordark', .62, 2.42, 2, 4, .30, '#4a5046', line='#b9ae86', seed=6)
def main():
    slabs(); court(); bark(); lime(); oldlime(); patfl(); plank(); lattice(); skirt(); rails(); ringgate(); hoopboard()
    roof('tileold', '#8a6a58', '#5e4a40', '#b08a74', .62, .55, 31); roof('tilered', '#9a5743', '#6f3f33', '#bd8068', .16, .32, 41)
    terrazzo('terrazzo', '#6b352c', ['#7f4438', '#8f5a4a', '#a7826f', '#5a2a24', '#c0a08c', '#4a2420']); terrazzo('terrapink', '#a8877c', ['#b89a8e', '#cdb8ab', '#8f6a60', '#7a5a52', '#dccfc4', '#a0766a'], seed=5); terrazzo('terrabrown', '#8a7666', ['#8f7c6c', '#a8988a', '#665447', '#c4b8aa', '#55463c', '#97806c'], seed=7)
    glazed('doorleaf', .60, 2.42, 2, 4, .30, 2); glazed('casement', .62, 1.9, 2, 4, 0, seed=5); glazed('casetop', .62, .62, 2, 2, 0, seed=6, m=.06); glazed('archdoor', .62, 2.31, 2, 4, .24, 1, frame='#231817', line='#b9ae86', seed=8); beaded('cdoor', .55, 2.36, [(.34, 2), (.12, 1), (.30, 2)]); shutters('dlouv', .6, 1.9, '#37282a', '#5d4a4c', '#1d1516'); shutters('glouv', .6, .6, '#3a2f2d', '#a7a39a', '#4a4744', mid=False); shutters('plouv', .6, 1.9, '#d3c9b2', '#ddd5c2', '#8d8370'); shutters('slouv', .32, 1.84, '#33221f', '#cbbfa4', '#6a5c48', W=160); shutters('clouv', .45, 1.4, '#4a3830', '#cdbb94', '#6a5a42', mid=False)
    spokes(); wire(); archtop(); stagefl(); coping(); tile30(); plaques(); ndoor(); steppic(); foldgate(); dark_leaves(); brickbare(); plates(); posters07(); signs2(); notices(); goods(); breeze(); grille(); dry(); desk(); ringtop(); sqgrid(); stain(); leafmass(); flamleaf(); slabpatch(); rulesboard(); board(); heart2(); fusebox()
def steppic(W=1536, H=272):
    """a stair's tread of brown terrazzo, 1.74 m by .31: three slabs, the two at its ends paler; worn pale along its edge, dark in the joints and at the back"""
    r = np.random.default_rng(27); im = np.full((H, W, 3), rgb('#86725f'), np.uint8); C = ['#97816c', '#b3a08c', '#6a5848', '#cfc2b2', '#574638', '#a08872']
    for i in range(15000): x, y = r.integers(0, W), r.integers(0, H); a = r.uniform(1.2, 4.2); p = [(x + a * np.cos(t) * r.uniform(.5, 1), y + a * np.sin(t) * r.uniform(.5, 1)) for t in np.linspace(0, 6.28, 6)[:-1]]; cv2.fillPoly(im, [np.array(p, np.int32)], rgb(C[int(r.integers(len(C)))]), cv2.LINE_AA)
    c = im.astype(np.float32); f = fbm(H, W, 4, 18, 9, 6, .6); c = c * (.80 + .34 * f)[..., None]; x = np.arange(W) / W * 1.74; e = np.minimum(x, 1.74 - x); c = c * np.where(e < .30, 1.17, .98)[None, :, None]; j = np.clip(1 - np.abs(e - .30) / .0032, 0, 1); c = mix(c, np.zeros_like(c) + hexc('#4a3d32'), np.tile(j[None], (H, 1)) * .8); y = 1 - (np.arange(H) + .5) / H
    c = c * (1 + .16 * np.clip(1 - y / .16, 0, 1) - .20 * np.clip((y - .86) / .14, 0, 1))[:, None, None]; st = np.clip((fbm(H, W, 3, 9, 19, 5, .6) - .56) * 3, 0, 1); c = c * (1 - .18 * st[..., None]); q = cv2.blur(c, (41, 41)); save('steppic', (q + (c - q) * .55) * .80, 82)
def rings_(d, W, H, s, nx, ny, y0, y1, R, lw):
    """rows of iron rings joined by short bars, a bar down through every one"""
    q = W * s / nx
    for i in range(nx):
        cx = (i + .5) * q; d.line([(cx, y0), (cx, y1)], fill=255, width=lw)
        for j in range(ny): cy = y0 + (j + .5) * (y1 - y0) / ny; d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=0, outline=255, width=lw); d.line([(cx - q / 2, cy), (cx - R, cy)], fill=255, width=lw); d.line([(cx + R, cy), (cx + q / 2, cy)], fill=255, width=lw)
def ironpaint(name, A, W, H, seed, q=86, a='#a98f52', b='#d4bd80'):
    f = fbm(H, W, 20 * H // 1024 + 2, 10, seed, 5, .6); c = mix(hexc(a), hexc(b), f); ru = np.clip((fbm(H, W, 40 * H // 1024 + 2, 20, seed + 10, 4, .6) - .60) * 7, 0, 1); alpha(name, mix(c, hexc('#6a4a2c'), ru * .6), np.array(A.resize((W, H), Image.LANCZOS)), q)
def ringtop(W=704, H=272, w=1.42, h=.55):
    """the lattice over it, the same rings in two rows"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); p = W * s / w; rings_(d, W, H, s, 6, 2, .02 * p, (h - .02) * p, .062 * p, int(.011 * p)); d.rectangle([0, 0, W * s - 1, H * s - 1], outline=255, width=int(.024 * p)); ironpaint('ringtop', A, W, H, 6)
def sqgrid(W=640, H=860, w=1.75, h=2.34):
    """a mesh of squares of eleven centimetres in thin bars (19/5/2008)"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); p = W * s / w; lw = max(2, int(.008 * p)); [d.line([(i * W * s / 16, 0), (i * W * s / 16, H * s)], fill=255, width=lw) for i in range(17)]; [d.line([(0, j * H * s / 21), (W * s, j * H * s / 21)], fill=255, width=lw) for j in range(22)]; ironpaint('sqgrid', A, W, H, 8, 82, '#8f8055', '#bdaa74')
def stain(W=192, H=512):
    """what shoulders and hands leave in a corner of a wall: brown grease, runs in it (12/5/2008)"""
    f = fbm(H, W, 26, 5, 3, 5, .62); g = noise(H, W, 7, 46, 9); y, x = np.mgrid[0:H, 0:W].astype(np.float32); u = x / W; v = y / H; m = np.clip(1.25 - np.abs(u - .30) / .34, 0, 1) * np.clip(v / .10, 0, 1) * np.clip((1 - v) / .30, 0, 1); a = np.clip(m * (.35 + .9 * f + .45 * (g - .4)) - .16, 0, 1) ** .8; alpha('stain', mix(hexc('#80571f'), hexc('#4c3018'), np.clip(f * 1.2 - .1, 0, 1)), a * 225, 80)
def leafmass(S=640, n=1500, seed=11):
    """the thick of a crown, three metres of it: leaves over leaves, the near ones lighter, its outline all points and gaps"""
    r = np.random.default_rng(seed); im = np.zeros((S, S, 4), np.uint8); im[..., :3] = rgb('#2f421d'); C = [hexc(c) for c in ('#26361a', '#2f4420', '#3a5226', '#476130', '#56723a', '#688647')]; a_ = np.linspace(0, 6.283, 40); lob = 1 + .13 * np.sin(a_ * 3 + 1) + .09 * np.sin(a_ * 5 + 2) + .06 * np.sin(a_ * 8); Q = []
    for i in range(n):
        t = r.uniform(0, 6.283); q = .455 * np.interp(t, a_, lob) * math.sqrt(r.random()); Q.append((S * (.5 + q * math.cos(t)), S * (.5 + q * math.sin(t)), t))
    for i, (x, y, t) in enumerate(Q):
        k = i / n; L = r.uniform(20, 38); w = L * r.uniform(.22, .32); a = t + r.normal(0, .9); ax = np.array([math.cos(a), math.sin(a)]); nn = np.array([-ax[1], ax[0]]); s = np.linspace(0, 1, 10); prof = np.sin(np.pi * s ** .7) * w; p = np.r_[[np.array([x, y]) + ax * L * u + nn * e for u, e in zip(s, prof)], [np.array([x, y]) + ax * L * u - nn * e for u, e in zip(s, prof)][::-1]]
        if p.min() < 2 or p.max() > S - 3: continue
        c = C[min(5, int(k * 4.2 + r.uniform(0, 1.6)))] * r.uniform(.82, 1.16); cv2.fillPoly(im, [np.round(p * 16).astype(np.int32)], (*[int(v) for v in np.clip(c, 0, 250)], 255), cv2.LINE_8, 4)
    a = im[..., 3]; bl = cv2.blur(im[..., :3], (31, 31)); q = im[..., :3].copy(); q[a == 0] = bl[a == 0]; cv2.imwrite('/home/claude/sch/tex/leafmass.webp', np.dstack([q[..., ::-1], a]), [cv2.IMWRITE_WEBP_QUALITY, 80]); print('leafmass covers', round(float((a > 0).mean()), 2))
def slabpatch(x0=50.4, z0=45.4, size=5.0, S=1024, spots=((52.15, 47.0, 1.05), (53.8, 47.2, 1.15), (52.7, 49.2, 1.15))):
    """a piece of the yard's own slabs that fades out all round: laid where the flame tree and its benches had stood, over the shade they left (sets.py: moi)"""
    im = np.asarray(Image.open('/home/claude/sch/tex/slabs.webp').convert('RGB')).astype(np.float32); H, W = im.shape[:2]; q = (np.arange(S) + .5) / S * size; x, z = np.meshgrid(x0 + q, z0 + q); c = cv2.remap(im, ((x / 4) % 1 * W).astype(np.float32), ((z / 4) % 1 * H).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    d = np.min([np.hypot(x - a, z - b) - r for a, b, r in spots], 0); a = np.clip(1 - d / .62, 0, 1); e = np.minimum.reduce([x - x0, x0 + size - x, z - z0, z0 + size - z]); a = a * a * (3 - 2 * a) * np.clip(e / .12, 0, 1); alpha('slabpatch', c, a * 255, 84)
def flamleaf(S=512, seed=8, q=3):
    """the end of a flame tree's twig: seven feathered leaves round it, each a stalk with some sixteen pairs of small feathers"""
    r = np.random.default_rng(seed); W = S * q; im = np.zeros((W, W, 3), np.uint8); im[:] = rgb('#5b8436'); al = np.zeros((W, W), np.uint8); C = [hexc(c) for c in ('#4c7430', '#5c8638', '#6d9742', '#80a84d', '#94b95c')]
    for j in r.permutation(7):
        a = j / 7 * 2 * np.pi + r.uniform(-.16, .16); L = W * r.uniform(.385, .465); bend = r.uniform(-.16, .16) * L; d = np.array([math.cos(a), math.sin(a)]); m = np.array([-d[1], d[0]]); c0 = np.array([W / 2, W / 2]) + d * W * .012; at = lambda s: c0 + d * L * s + m * bend * s * s; n = 18; tone = r.uniform(.86, 1.12)
        for i in range(n):
            s = .13 + .87 * i / (n - 1); p = at(s); t = at(min(1, s + .02)) - at(s - .02); t = t / np.linalg.norm(t); u = np.array([-t[1], t[0]]); l = W * .100 * (math.sin(math.pi * (.16 + .74 * s)) ** .8)
            for e in (1, -1):
                g = u * e * math.sin(1.15) + t * math.cos(1.15); g = g / np.linalg.norm(g); h = np.array([-g[1], g[0]]); v = np.linspace(0, 1, 9); w = W * .0108 * np.sin(np.pi * np.clip(v * .92 + .06, 0, 1)) ** .55; b = p + np.outer(v, g) * l - np.outer(v ** 2, t) * l * .08; Q = np.r_[b + h * w[:, None], (b - h * w[:, None])[::-1]]; c = C[int(r.integers(5))] * r.uniform(.88, 1.12) * tone; cv2.fillPoly(im, [np.round(Q * 16).astype(np.int32)], [int(x) for x in np.clip(c, 0, 250)], cv2.LINE_8, 4); cv2.fillPoly(al, [np.round(Q * 16).astype(np.int32)], 255, cv2.LINE_8, 4)
        st = np.array([at(s) for s in np.linspace(0, 1, 14)]); [cv2.polylines(x, [np.round(st * 16).astype(np.int32)], False, y, q * 2, cv2.LINE_8, 4) for x, y in ((im, [int(x) for x in hexc('#a9bf72')]), (al, 255))]
    a = cv2.resize(al, (S, S), interpolation=cv2.INTER_AREA); c = cv2.resize(cv2.dilate(im, np.ones((3, 3), np.uint8)) if False else im, (S, S), interpolation=cv2.INTER_AREA); a = np.where(a > 110, 255, 0).astype(np.uint8); cv2.imwrite('/home/claude/sch/tex/flamleaf.webp', np.dstack([c[..., ::-1], a]), [cv2.IMWRITE_WEBP_QUALITY, 80]); print('flamleaf covers', round(float((a > 0).mean()), 2))
def rulesboard(W=640, H=1092):
    """the traffic rules on a tall sheet: a red head, lines in black and red on cream, a blue foot. The words are of our own, in the manner of such boards"""
    B = lambda s, k='Bold': font(FD + f'BeVietnamPro-{k}.ttf', s); im = Image.new('RGB', (W, H), rgb('#e9ecc9')); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 128], rgb('#c8232b')); [d.text((348, y), s, font=B(31), fill=(252, 250, 244), anchor='mm') for s, y in (('CHẤP HÀNH PHÁP LUẬT', 42), ('AN TOÀN GIAO THÔNG', 86))]; d.rounded_rectangle([24, 14, 76, 116], 12, (30, 32, 30)); [d.ellipse([34, y, 66, y + 30], c) for y, c in ((19, (226, 60, 50)), (50, (238, 200, 60)), (82, (70, 178, 90)))]
    T = [('- HỌC SINH ĐẾN TRƯỜNG', 1), ('+ Đi bên phải, đúng phần đường', 0), ('+ Không đi hàng ba, hàng tư', 0), ('+ Không lạng lách, đánh võng', 0), ('+ Không vượt đèn đỏ', 0), ('+ Sang đường nơi có vạch kẻ', 0), ('- NGỒI TRÊN MÔ TÔ, XE GẮN MÁY', 1), ('+ Đội mũ bảo hiểm, cài quai', 0), ('+ Không chở quá số người cho phép', 0), ('+ Chưa đủ tuổi thì không điều khiển xe', 0), ('- TRƯỚC CỔNG TRƯỜNG', 1), ('+ Không tụ tập dưới lòng đường', 0), ('+ Dắt xe qua cổng, để xe đúng chỗ', 0), ('+ Nghe lời thầy cô, bảo vệ', 0)]
    for i, (s, red) in enumerate(T): d.text((26 if red else 40, 176 + i * 59), s, font=B(29 if red else 28, 'Bold' if red else 'Medium'), fill=rgb('#c02530') if red else (44, 46, 52), anchor='lm')
    d.rectangle([0, H - 98, W, H], rgb('#2f6fb0')); [d.text((W // 2, y), s, font=B(29), fill=(250, 250, 246), anchor='mm') for s, y in (('AN TOÀN GIAO THÔNG', H - 68), ('LÀ HẠNH PHÚC CỦA MỌI NGƯỜI', H - 30))]
    a = np.array(im).astype(np.float32); f = fbm(H, W, 8, 5, 9, 5, .6); save('notice', a * (.88 + .16 * f)[..., None], 84)
def curve(P, n=14):
    """a smooth line through points (Catmull-Rom)"""
    P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = [(2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3) / 2 for a, b, c, d in zip(P[:-3], P[1:-2], P[2:-1], P[3:])]; return np.vstack(o + [P[-2:-1]])
def two(d, x, y, s, w, on, fill=None):
    """the class's sign: a 2 whose bow is a heart, two strokes under it. x, y: the notch of the heart; s: its size"""
    q = lambda *p: [(x + s * a, y + s * b) for a, b in p]; line = lambda P, k=1.: d.line([tuple(v) for v in curve(P)], fill=on, width=max(1, int(w * k)), joint='curve')
    line(q((-.02, .02), (-.16, -.13), (-.34, -.12), (-.47, .02), (-.45, .24), (-.28, .42), (-.13, .50))); line(q((0, .02), (.12, -.15), (.31, -.20), (.45, -.08), (.45, .12), (.30, .36), (.08, .62), (-.22, .92), (-.34, 1.06)), 1.15)
    d.line(q((-.34, 1.06), (-.05, .97), (.60, .88)), fill=on, width=max(1, int(w * 1.25)), joint='curve'); line(q((-.36, 1.17), (0, 1.07), (.72, 1.00)), .7); line(q((-.16, .93), (.12, .86), (.46, .81)), .6); line(q((-.12, .58), (-.30, .82), (-.46, 1.12)), .7)
    if fill:                                                               # rubbed in with the side of the chalk, stroke by stroke
        t = np.linspace(0, 2 * np.pi, 50); H_ = [(x + s * (.255 * np.sin(a) ** 3), y + s * (.20 - .0165 * (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)))) for a in t]; M_ = Image.new('L', d.im.size, 0); ImageDraw.Draw(M_).polygon(H_, 255); R_ = Image.new('L', d.im.size, int(fill * .55)); q_ = ImageDraw.Draw(R_); r = np.random.default_rng(5)
        for i in range(46): a = x - s * .5 + i * s * .022; q_.line([(a + r.normal(0, s * .01), y + s * .52), (a + s * .30 + r.normal(0, s * .01), y - s * .14)], fill=int(fill * r.uniform(.75, 1.15)), width=int(s * .013))
        d._image.paste(R_, (0, 0), M_); d.line(H_, fill=int(fill * 1.1), width=max(1, int(w * .4)), joint='curve')
def board(W=1536, H=512):
    """the blackboard on the last day (19/5/2008): the class's sign large in the middle, beside it a crowned one that shines, a flaming C with a 2, a hare that dreams, a chick with a board. Drawn after what stood there; who signed it is left out"""
    f = fbm(H, W, 3, 9, 3, 5, .6); g = noise(H, W, 60, 8, 7); c = mix(hexc('#173f37'), hexc('#2a5a4e'), np.clip(f * .8 + g * .3, 0, 1)); z = 2; L = Image.new('L', (W * z, H * z), 0); d = ImageDraw.Draw(L); X = lambda u: u * W * z; Yy = lambda v: v * H * z; pt = lambda P: [(X(a), Yy(b)) for a, b in P]
    ln = lambda P, w=4, on=190: d.line([tuple(q) for q in curve(pt(P))], fill=on, width=w * z // 2 * 1, joint='curve'); st = lambda P, w=4, on=190: d.line(pt(P), fill=on, width=w * z // 2, joint='curve'); el = lambda u, v, a, b, w=4, on=190: d.line([(X(u) + a * W * z * math.cos(t), Yy(v) + b * H * z * math.sin(t)) for t in np.linspace(0, 6.4, 50)], fill=on, width=w * z // 2, joint='curve'); r = np.random.default_rng(19)
    two(d, X(.505), Yy(.255), H * z * .47, 9 * z, 226, 150)
    # the crowned 2: a ring with a hub, its foot a slab, three plumes over it, rays at either side
    el(.374, .275, .031, .105, 26, 130); el(.374, .275, .036, .122, 6, 215); el(.374, .275, .025, .084, 6, 215); el(.374, .275, .014, .046, 5, 205); ln([(.350, .355), (.362, .398), (.386, .418), (.402, .428)], 30, 125); ln([(.346, .37), (.358, .412), (.380, .424)], 5, 210); ln([(.362, .378), (.384, .400), (.402, .408)], 5, 210); d.polygon(pt([(.341, .425), (.402, .418), (.402, .478), (.341, .478)]), 120); st([(.341, .425), (.402, .418), (.402, .478), (.341, .478), (.341, .425)], 6, 215)
    for u, v, a, b in ((.350, .115, .010, .055), (.374, .085, .012, .070), (.398, .115, .010, .055)): d.ellipse([X(u - a), Yy(v - b), X(u + a), Yy(v + b)], fill=95); el(u, v, a, b, 5, 205)
    for a, b, e in (((.322, .40), (.305, .425), (.309, .455)), ((.330, .49), (.316, .54), (.327, .565)), ((.413, .405), (.433, .40), (.431, .435)), ((.411, .49), (.423, .545), (.411, .55))): d.polygon(pt([a, b, e]), 110); st([a, b, e, a], 4, 200)
    # the flaming C and its 2
    ln([(.770, .16), (.735, .17), (.690, .24), (.655, .36), (.640, .52), (.645, .66), (.665, .77), (.690, .83)], 6, 190); ln([(.690, .83), (.725, .82), (.757, .74), (.782, .60), (.796, .48)], 6, 190); st([(.796, .48), (.772, .56), (.768, .60), (.758, .585), (.745, .66)], 5, 190); ln([(.745, .66), (.725, .70), (.700, .70), (.680, .62), (.678, .50), (.692, .38), (.718, .30)], 6, 190); st([(.718, .30), (.748, .27), (.744, .235), (.775, .225), (.770, .16)], 5, 190)
    for i in range(16): u = .690 + i * .0062; st([(u, .80 - .0035 * i ** 1.35), (u + .006, .74 - .0042 * i ** 1.35)], 4, 150)
    for i in range(9): u = .668 + i * .0095; st([(u, .37 - i * .018), (u + .010, .31 - i * .016)], 5, 135)
    ln([(.808, .30), (.822, .22), (.846, .21), (.852, .30), (.832, .46), (.812, .66), (.840, .64), (.872, .59)], 7, 190); ln([(.876, .46), (.862, .50), (.872, .54), (.892, .48), (.898, .44), (.900, .53), (.915, .46), (.922, .53), (.935, .45), (.944, .52), (.956, .46), (.965, .45), (.962, .60), (.945, .63), (.935, .58)], 5, 185)
    # the hare, what it dreams, the chick with its board; small signs; loops where names stood
    el(.272, .285, .021, .058, 5, 190); ln([(.262, .235), (.248, .20), (.247, .25), (.255, .275)], 5, 185); ln([(.279, .23), (.288, .13), (.304, .09), (.303, .16), (.290, .235)], 5, 190); [el(u, .28, .003, .014, 4, 190) for u in (.265, .277)]; st([(.267, .315), (.276, .335)], 4, 185); st([(.276, .315), (.267, .335)], 4, 185); [el(u, v, a, a * 3, 4, 170) for u, v, a in ((.243, .215, .0055), (.231, .195, .0045), (.222, .175, .0035))]
    el(.186, .125, .036, .082, 5, 185); Fh = font(FD + 'PatrickHand-Regular.ttf', 38 * z); d.text((X(.186), Yy(.145)), 'LURVE', font=Fh, fill=185, anchor='mm', stroke_width=1); t = np.linspace(0, 6.3, 30); d.polygon([(X(.186) + 11 * z * np.sin(a) ** 3, Yy(.075) - .66 * z * (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))) for a in t], 175)
    el(.112, .455, .034, .125, 5, 180); [st([(u - .012, .40), (u + .012, .40), (u + .011, .435), (u - .011, .435), (u - .012, .40)], 4, 180) for u in (.100, .126)]; st([(.105, .47), (.113, .45), (.121, .47), (.113, .495), (.105, .47)], 4, 180); [st([(u, .58), (u, .62), (u + .008, .63)], 4, 170) for u in (.104, .119)]; st([(.140, .42), (.155, .33)], 4, 175); st([(.146, .215), (.205, .275), (.187, .375), (.130, .310), (.146, .215)], 5, 180)
    lab = Image.new('L', (190 * z, 90 * z), 0); q = ImageDraw.Draw(lab); q.text((95 * z, 26 * z), 'Goodbye', font=font(FD + 'PatrickHand-Regular.ttf', 25 * z), fill=170, anchor='mm'); q.text((95 * z, 54 * z), '12C2', font=font(FD + 'PatrickHand-Regular.ttf', 27 * z), fill=170, anchor='mm'); lab = lab.rotate(-19, expand=True, resample=Image.BICUBIC); L.paste(lab, (int(X(.167) - lab.size[0] / 2), int(Yy(.300) - lab.size[1] / 2)), lab)
    for u, v in ((.283, .44), (.260, .55), (.288, .565)): two(d, X(u), Yy(v), H * z * .075, 2 * z, 175)
    for u, v, w, h, n in ((.330, .70, .080, .07, 4), (.145, .73, .055, .05, 4), (.235, .47, .05, .07, 4)):
        t = np.linspace(0, n * 2 * np.pi, n * 26); d.line([(X(u + w * (e / t[-1] - .5)) + 7 * z * np.sin(e), Yy(v) + H * z * h * .5 * np.cos(e) * (.55 + .45 * np.sin(e * .37))) for e in t], fill=165, width=2 * z, joint='curve')
    st([(.310, .775), (.365, .765)], 4, 165)
    a = np.array(L.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))).astype(np.float32) / 255 * np.clip(.62 + .34 * noise(H, W, 256, 700, 5) + .34 * noise(H, W, 40, 300, 6), 0, 1); sm = np.clip(fbm(H, W, 4, 6, 21, 4) - .56, 0, 1) * .55; save('board', mix(c, hexc('#e9e6da'), np.clip(a + sm * .5, 0, 1)), 90)
def heart2(S=256):
    """the same sign in blue ink, as somebody left it on the plaster of the back wall (13/5/2008)"""
    z = 3; L = Image.new('L', (S * z, S * z), 0); d = ImageDraw.Draw(L); two(d, S * z * .46, S * z * .20, S * z * .62, 9 * z, 235); t = np.linspace(0, 2 * np.pi, 50); d.line([(S * z * .455 + S * z * .085 * np.sin(e) ** 3, S * z * .335 - S * z * .0054 * (13 * np.cos(e) - 5 * np.cos(2 * e) - 2 * np.cos(3 * e) - np.cos(4 * e))) for e in t], fill=235, width=6 * z, joint='curve'); a = np.array(L.resize((S, S), Image.LANCZOS)).astype(np.float32); a *= .72 + .28 * noise(S, S, 90, 60, 4); alpha('heart2', np.zeros((S, S, 3), np.float32) + hexc('#26317c'), a, 90)
def fusebox(W=320, H=400):
    """the steel door of the fuses: white paint, holes along its edge, what each switch is for written down it in columns, a round lock, a red label at the foot (13/5/2008)"""
    r = np.random.default_rng(31); z = 3; im = Image.new('RGB', (W * z, H * z), rgb('#e4e2da')); d = ImageDraw.Draw(im); q = z
    for u, v in [(u, .035) for u in (.08, .27, .46, .65, .84)] + [(u, .965) for u in (.08, .30, .55, .80)] + [(.045, v) for v in (.2, .4, .6, .8)] + [(.955, v) for v in (.14, .62, .84)]: d.ellipse([u * W * z - 3 * q, v * H * z - 3 * q, u * W * z + 3 * q, v * H * z + 3 * q], fill=rgb('#4d4a46'))
    for i in range(6):
        x = (.22 + .115 * i) * W; y = (.30 - .026 * i) * H
        for j in range(5 if i != 2 else 7): h = r.uniform(7, 13); d.line([((x + r.uniform(-3, 3)) * z, (y + e) * z) for e in np.linspace(0, h, 4)], fill=rgb('#5d6478'), width=int(r.uniform(3, 6) * z)); y += h + r.uniform(4, 7)
    d.ellipse([.845 * W * z, .455 * H * z, .845 * W * z + 17 * z, .455 * H * z + 17 * z], fill=rgb('#26262a')); d.rectangle([.36 * W * z, .905 * H * z, .74 * W * z, .945 * H * z], fill=rgb('#c23a34')); [d.line([((.38 + .06 * i) * W * z, .925 * H * z), ((.415 + .06 * i) * W * z, .925 * H * z)], fill=rgb('#f0e6da'), width=4 * z) for i in range(6)]; d.line([(int((.16 + .02 * e) * W * z), int((.82 + .02 * math.sin(e * 2.4)) * H * z)) for e in range(6)], fill=rgb('#7f97c4'), width=2 * z)
    a = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, W, 7, 5, 9, 5, .6); y, x = np.mgrid[0:H, 0:W]; e = np.minimum(np.minimum(x, W - 1 - x), np.minimum(y, H - 1 - y)); a *= (.86 + .2 * f)[..., None]; a *= np.clip(.55 + e / 9, 0, 1)[..., None]; save('fusebox', a, 88)
if __name__ == '__main__': main()
