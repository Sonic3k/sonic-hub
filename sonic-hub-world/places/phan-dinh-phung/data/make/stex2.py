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
def grille(W=512, H=448):
    """a window's iron grille: a square set on its corner between bars, twice across (1.2 × 1.05 m)"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); w = int(.016 * W * s / 1.2); L = lambda *p: d.line([(x * W * s, y * H * s) for x, y in p], fill=255, width=w, joint='curve')
    for x in (.02, .25, .5, .75, .98): L((x, 0), (x, 1))
    for y in (.03, .5, .97): L((0, y), (1, y))
    for cx in (.25, .75):
        for cy in (.265, .735): L((cx - .16, cy), (cx, cy - .17), (cx + .16, cy), (cx, cy + .17), (cx - .16, cy))
    f = fbm(H, W, 9, 9, 3, 4); alpha('grille', mix(hexc('#4a3b30'), hexc('#7a5a44'), f), np.array(A.resize((W, H), Image.LANCZOS)), 86)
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
def ringgate(W=512, H=1024):
    """the stair's iron leaves, painted yellow long ago: tall bars joined by rings, a square mesh below"""
    s = 3; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); q = W * s / 4; lw = int(5 * s)
    for i in range(5): d.line([(i * q, 0), (i * q, H * s * .30)], fill=255, width=lw) if False else None
    for j in range(7):
        for i in range(4):
            cx = (i + .5) * q; cy = H * s * (.04 + .088 * j) + (q * .0); R = q * .30
            if (i + j) % 2 == 0: P = [(cx + R * math.cos(t), cy + R * math.sin(t)) for t in np.linspace(0, 6.283, 9 if j % 3 else 25)]; d.line(P, fill=255, width=lw, joint='curve'); d.line([(cx - R, cy), (cx - q, cy)], fill=255, width=lw); d.line([(cx + R, cy), (cx + q, cy)], fill=255, width=lw); d.line([(cx, cy - R), (cx, cy - H * s * .088 * 2 + R)], fill=255, width=lw); d.line([(cx, cy + R), (cx, cy + H * s * .088 * 2 - R)], fill=255, width=lw)
    y0 = H * s * .62
    for i in range(1, 8): d.line([(i * W * s / 8, y0), (i * W * s / 8, H * s)], fill=255, width=lw)
    for j in range(1, 6): d.line([(0, y0 + j * (H * s - y0) / 6), (W * s, y0 + j * (H * s - y0) / 6)], fill=255, width=lw)
    d.rectangle([0, 0, W * s - 1, H * s - 1], outline=255, width=16 * s); d.rectangle([0, y0 - 9 * s, W * s, y0 + 9 * s], fill=255); f = fbm(H, W, 20, 10, 4, 5, .6); c = mix(hexc('#a98f52'), hexc('#d4bd80'), f); ru = np.clip((fbm(H, W, 40, 20, 14, 4, .6) - .60) * 7, 0, 1); alpha('ringgate', mix(c, hexc('#6a4a2c'), ru * .6), np.array(A.resize((W, H), Image.LANCZOS)), 86)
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
    spokes(); wire(); archtop(); stagefl(); coping(); tile30(); plaques(); ndoor(); steppic(); foldgate(); dark_leaves(); brickbare(); plates(); posters07(); signs2(); notices(); goods(); breeze(); grille(); dry(); desk()
def steppic(W=1536, H=272):
    """a stair's tread of brown terrazzo, 1.74 m by .31: three slabs, the two at its ends paler; worn pale along its edge, dark in the joints and at the back"""
    r = np.random.default_rng(27); im = np.full((H, W, 3), rgb('#86725f'), np.uint8); C = ['#97816c', '#b3a08c', '#6a5848', '#cfc2b2', '#574638', '#a08872']
    for i in range(15000): x, y = r.integers(0, W), r.integers(0, H); a = r.uniform(1.2, 4.2); p = [(x + a * np.cos(t) * r.uniform(.5, 1), y + a * np.sin(t) * r.uniform(.5, 1)) for t in np.linspace(0, 6.28, 6)[:-1]]; cv2.fillPoly(im, [np.array(p, np.int32)], rgb(C[int(r.integers(len(C)))]), cv2.LINE_AA)
    c = im.astype(np.float32); f = fbm(H, W, 4, 18, 9, 6, .6); c = c * (.80 + .34 * f)[..., None]; x = np.arange(W) / W * 1.74; e = np.minimum(x, 1.74 - x); c = c * np.where(e < .30, 1.17, .98)[None, :, None]; j = np.clip(1 - np.abs(e - .30) / .0032, 0, 1); c = mix(c, np.zeros_like(c) + hexc('#4a3d32'), np.tile(j[None], (H, 1)) * .8); y = 1 - (np.arange(H) + .5) / H
    c = c * (1 + .16 * np.clip(1 - y / .16, 0, 1) - .20 * np.clip((y - .86) / .14, 0, 1))[:, None, None]; st = np.clip((fbm(H, W, 3, 9, 19, 5, .6) - .56) * 3, 0, 1); save('steppic', c * (1 - .18 * st[..., None]), 82)
if __name__ == '__main__': main()
