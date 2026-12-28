"""python3 tttex.py : the pictures only this school wears → ../tex (tt_*.webp): its wash, the tower's tiles, pavers, crazy paving, red earth, turf, the stone sign, the round reliefs, chess boards, boards and banners.
All letters, figures and wreaths are drawn anew; the school's own emblem is not copied, a plain wreath with its number stands in its place"""
import sys, numpy as np, cv2, math; sys.path.insert(0, '/home/claude/tn/make')
from PIL import Image, ImageDraw, ImageFont
import tntex as N; from tntex import cloud, runs, S, mix, text, wash, moss, ARI, HEL, SLAB, HAND, ANT
T = '/home/claude/tt/tex/'; CHESS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def save(n, a, q=88): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(T + n + '.webp', quality=q, method=6)
def flat(n, col, seed, a=.03, b=.03): return (np.zeros((n, n, 3), np.float32) + np.array(col, np.float32)) * (1 + a * cloud(n, 5, seed) + b * cloud(n, 50, seed + 1))[..., None]
def pavers(n=1024, k=10, seed=311):
    """pressed grey pavers of forty centimetres (seen from close by in a picture of 2015): an eight-sided figure sunk into the middle of each and a quarter of one into every corner, a groove from the one to the other; sandy joints a finger wide; four metres of them"""
    m = n * 2; s = m / k; a = flat(n, (171, 172, 171), seed, .03, .03); r = np.random.default_rng(seed)
    for j in range(k):
        for i in range(k): x, y = int(i * s / 2), int(j * s / 2); a[y:int(y + s / 2), x:int(x + s / 2)] *= r.uniform(.94, 1.045) * (1 + r.normal(0, .009, 3))
    g = np.zeros((m, m), np.float32); R = s * .25; q = lambda p: np.round(np.asarray(p) * 8).astype(np.int32)
    for j in range(k + 1):
        for i in range(k + 1):
            for cx, cy in ((i * s, j * s), ((i + .5) * s, (j + .5) * s)): cv2.polylines(g, [q([(cx + R * math.cos(t * math.pi / 4), cy + R * math.sin(t * math.pi / 4)) for t in range(8)])], True, 1., 4, cv2.LINE_AA, 3)
            cx, cy = (i + .5) * s, (j + .5) * s; d = R * .7071; e = s * .5 - d; [cv2.line(g, tuple(int(v) for v in q((cx + dx * d, cy + dy * d))), tuple(int(v) for v in q((cx + dx * e, cy + dy * e))), 1., 4, cv2.LINE_AA, 3) for dx in (-1, 1) for dy in (-1, 1)]
    f = np.zeros((m, m), np.float32)
    for i in range(k + 1): p = int(i * s); f[:, max(0, p - 5):p + 5] = 1; f[max(0, p - 5):p + 5] = 1
    g, f = (cv2.resize(cv2.GaussianBlur(v, (0, 0), 1.2), (n, n), interpolation=cv2.INTER_AREA) for v in (g, f)); a = mix(a, (112, 109, 104), .80 * g); a = mix(a, (126, 121, 110), .85 * f)
    a = mix(a, (150, 160, 158), .30 * S(cloud(n, 9, seed + 7), .5, 2.)); a = mix(a, (186, 184, 178), .22 * S(cloud(n, 6, seed + 3), .3, 1.8)); a = mix(a, (120, 114, 102), .40 * S(cloud(n, 9, seed + 4) + .5 * cloud(n, 40, seed + 5), 1.2, 2.5)); return a
def tower(n=512, seed=321):
    """pale lilac tiles set upright in courses a third of a metre high, the joints between the courses stained brown: 1.32 m"""
    a = flat(n, (188, 195, 208), seed, .012, .02); c = n / 4; w = n / 14
    for i in range(14): a[:, int(i * w):int(i * w) + 2] = mix(a[:, int(i * w):int(i * w) + 2], (150, 156, 168), np.float32(np.full((n, 2), .6)))
    for j in range(4):
        y = int(j * c); a[y:y + 4] = mix(a[y:y + 4], (124, 108, 88), .55 + .35 * np.clip(cloud(n, 14, seed + 2)[:4], -1, 1)); a[y + 4:y + 22] = mix(a[y + 4:y + 22], (150, 140, 124), .30 * S(cloud(n, 20, seed + 3)[:18], .2, 1.6))
    return a
def crazy(n=1024, seed=331):
    """broken slabs of green-grey stone in pale mortar"""
    r = np.random.default_rng(seed); k = 9; P = np.array([((i + r.uniform(.12, .88)) * n / k, (j + r.uniform(.12, .88)) * n / k) for i in range(k) for j in range(k)]); Q = np.concatenate([P + [dx * n, dy * n] for dx in (-1, 0, 1) for dy in (-1, 0, 1)]); idx = np.tile(np.arange(len(P)), 9); y, x = np.mgrid[0:n:2, 0:n:2].astype(np.float32); d1 = np.full(x.shape, 1e9, np.float32); d2 = d1.copy(); w = np.zeros(x.shape, int)
    for q, i in zip(Q, idx): d = np.hypot(x - q[0], y - q[1]); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); w = np.where(m, i, w); d1 = np.where(m, d, d1)
    col = np.array([(104, 108, 96), (92, 98, 88), (122, 120, 104), (98, 92, 82), (112, 118, 110)], np.float32)[r.integers(0, 5, len(P))] * r.uniform(.9, 1.1, len(P))[:, None]; a = col[w].astype(np.float32); m = cv2.GaussianBlur((d2 - d1 < 13).astype(np.float32), (0, 0), .8); a = mix(a, (182, 180, 170), m); a = cv2.resize(a, (n, n), interpolation=cv2.INTER_LINEAR); return a * (1 + .06 * cloud(n, 60, seed + 1) + .04 * cloud(n, 9, seed + 2))[..., None]
def clay(n=1536, seed=341):
    """a playing field of red earth, six metres of it: trodden hard, pale where feet run, damp and darker in patches, thin tufts at its rim are another matter"""
    a = flat(n, (176, 122, 86), seed, .05, .05); a = mix(a, (208, 164, 126), .6 * S(cloud(n, 4, seed + 2, oct=6), .0, 1.6)); a = mix(a, (142, 94, 66), .5 * S(cloud(n, 6, seed + 3, oct=6), .7, 1.9)); g = cloud(n, 220, seed + 4); a = mix(a, (120, 84, 64), .55 * S(g, 1.6, 2.6)); a = mix(a, (224, 190, 158), .5 * S(-g, 1.7, 2.7)); r = np.random.default_rng(seed)
    for _ in range(420):                                     # studs and heels
        x, y = r.integers(0, n, 2); t = r.uniform(0, 3.2); l = r.uniform(5, 16); cv2.ellipse(a, (int(x), int(y)), (int(l), int(l * .4)), math.degrees(t), 0, 360, (np.array((152, 104, 74)) * r.uniform(.9, 1.1)).tolist(), -1, cv2.LINE_AA)
    return cv2.GaussianBlur(a, (0, 0), .7)
def turf(n=1024, seed=351):
    """laid turf, four metres: short green blades, black crumbs worked into them"""
    a = flat(n, (58, 104, 52), seed, .04, .05); r = np.random.default_rng(seed); f = cv2.resize(r.random((n // 2, n // 6)).astype(np.float32), (n, n), interpolation=cv2.INTER_LINEAR); a *= (1 + .30 * (f - .5))[..., None]; g = r.random((n, n)).astype(np.float32); a = mix(a, (36, 52, 34), .55 * S(cloud(n, 160, seed + 2), 1.1, 2.2)); a = mix(a, (104, 148, 82), .30 * (g > .9)); return cv2.GaussianBlur(a, (0, 0), .6)
def roundtext(im, s, font, size, c, R, a0, a1, fill):
    """letters along an arc"""
    f = ImageFont.truetype(font, size); w = [f.getlength(q) for q in s]; tot = sum(w); x = 0
    for q, l in zip(s, w): a = math.radians(a0 + (a1 - a0) * (x + l / 2) / tot); L = Image.new('L', (size * 2, size * 2), 0); ImageDraw.Draw(L).text((size, size), q, font=f, fill=255, anchor='mm'); L = L.rotate(-math.degrees(a), Image.BICUBIC); px, py = c[0] + R * math.sin(a), c[1] - R * math.cos(a); im.paste(Image.new(im.mode, L.size, fill), (int(px - size), int(py - size)), L); x += l
def shadow(im, off=(5, 7), k=.45):
    """a relief's own shade on the wall"""
    a = np.array(im, np.float32); al = a[..., 3] / 255; sh = cv2.GaussianBlur(np.roll(np.roll(al, off[1], 0), off[0], 1), (0, 0), 3.5) * k; o = al + sh * (1 - al); rgb = (a[..., :3] * al[..., None] + np.array((40, 34, 22), np.float32) * (sh * (1 - al))[..., None]) / np.maximum(o, 1e-4)[..., None]; return np.dstack([rgb, 255 * o])
def wreath(n=768):
    """the round relief high on the wall: a ring, two boughs, the number between them. (The real one is the school's emblem; this is not it)"""
    im = Image.new('RGBA', (n, n), (90, 100, 120, 0)); d = ImageDraw.Draw(im); c = n / 2; d.ellipse([10, 10, n - 11, n - 11], outline=(74, 88, 112, 255), width=15)
    for s in (-1, 1):
        for i in range(13):
            t = math.radians(200 - i * 11.5) if s > 0 else math.radians(160 + i * 11.5); R = n * .355; x, y = c + R * math.sin(t), c - R * math.cos(t); L = n * .085; h = t + s * -math.pi / 2
            for e in (-1, 1): g = h + e * .62; p, q = (x, y), (x + L * math.sin(g), y - L * math.cos(g)); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); u = (-(q[1] - p[1]) * .24, (q[0] - p[0]) * .24); d.polygon([p, (m[0] + u[0], m[1] + u[1]), q, (m[0] - u[0], m[1] - u[1])], fill=(112, 124, 148, 255) if e > 0 else (92, 106, 132, 255))
        d.arc([c - n * .355, c - n * .355, c + n * .355, c + n * .355], 90 if s < 0 else -28, 208 if s < 0 else 90, fill=(82, 94, 118, 255), width=6)
    text(im, '10-10', HEL, int(n * .25), (c, c - n * .02), (178, 120, 56, 255), w=n * .46); d.line([(c - n * .17, c + n * .13), (c + n * .17, c + n * .13)], fill=(178, 120, 56, 255), width=8); return shadow(im)
def sports(n=384):
    """five small reliefs in rings on the band under the pool: a runner, a ball player, a swimmer, a fighter, one with a racket: brown pebbles set in cement"""
    W = n * 5; im = Image.new('RGBA', (W, n), (110, 70, 46, 0)); d = ImageDraw.Draw(im); B = (118, 74, 48, 255); K = (62, 76, 104, 255)
    def limb(P, w): d.line([(x0 + n * x, n * y) for x, y in P], fill=B, width=int(n * w), joint='curve'); [d.ellipse([x0 + n * x - n * w / 2, n * y - n * w / 2, x0 + n * x + n * w / 2, n * y + n * w / 2], fill=B) for x, y in P]
    F = [([(.50, .36), (.47, .56)], [(.47, .56), (.60, .66), (.56, .82)], [(.47, .56), (.36, .68), (.22, .70)], [(.50, .39), (.62, .48), (.71, .40)], [(.50, .39), (.38, .47), (.32, .58)], (.54, .26)), ([(.48, .36), (.50, .57)], [(.50, .57), (.44, .82)], [(.50, .57), (.64, .66), (.74, .60)], [(.48, .39), (.34, .46), (.27, .40)], [(.48, .39), (.62, .44), (.72, .36)], (.47, .26)), ([(.36, .52), (.62, .56)], [(.62, .56), (.80, .52)], [(.62, .57), (.78, .66)], [(.36, .52), (.26, .38), (.16, .46)], [(.38, .54), (.46, .66)], (.27, .54)), ([(.46, .36), (.48, .57)], [(.48, .57), (.46, .82)], [(.48, .57), (.66, .48), (.80, .40)], [(.46, .39), (.36, .48), (.44, .50)], [(.46, .39), (.58, .42), (.60, .34)], (.44, .26)), ([(.44, .36), (.46, .57)], [(.46, .57), (.38, .82)], [(.46, .57), (.56, .68), (.60, .82)], [(.44, .39), (.32, .48), (.30, .58)], [(.44, .39), (.58, .42), (.66, .36)], (.43, .26))]
    for i, f in enumerate(F):
        x0 = i * n; d.ellipse([x0 + 8, 8, x0 + n - 9, n - 9], outline=K, width=13)
        for q, w in zip(f[:5], (.10, .075, .075, .055, .055)): limb(q, w)
        h = f[5]; d.ellipse([x0 + n * (h[0] - .062), n * (h[1] - .062), x0 + n * (h[0] + .062), n * (h[1] + .062)], fill=B)
        if i == 1: d.ellipse([x0 + n * .74, n * .50, x0 + n * .86, n * .62], fill=(150, 104, 72, 255))
        if i == 2: [d.arc([x0 + n * (.14 + .18 * q), n * .68, x0 + n * (.34 + .18 * q), n * .80], 200, 340, fill=K, width=9) for q in range(4)]
        if i == 4: d.ellipse([x0 + n * .66, n * .20, x0 + n * .84, n * .40], outline=B, width=9)
    a = np.array(im, np.float32); q = cloud(W, 260, 361)[:n]; r = a[..., 0] > 95; a[..., :3] *= np.where(r, 1 + .26 * q, 1)[..., None]; return shadow(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (3, 4))
def stonesign(W=1536, H=600):
    a = np.zeros((H, W, 3), np.float32) + np.array((96, 46, 40), np.float32); a *= (1 + .10 * cloud(W, 120, 371)[:H] + .05 * cloud(W, 30, 372)[:H])[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); g = (206, 166, 84); d.rectangle([16, 16, W - 17, H - 17], outline=(150, 112, 66), width=5)
    text(im, 'ỦY BAN NHÂN DÂN QUẬN BA ĐÌNH', ARI, 58, (W / 2, 110), g, w=1010); text(im, 'TRƯỜNG THỂ THAO THIẾU NIÊN 10-10', HEL, 150, (W / 2, 300), g, w=1410); text(im, 'Địa chỉ: C5A Giảng Võ, Ba Đình, Hà Nội', ARI, 50, (W / 2, 478), g, w=900); a = np.array(im, np.float32)
    for j in (1, 2): a[int(H * j / 3):int(H * j / 3) + 2] *= .78
    for i in range(1, 5): a[:, int(W * i / 5):int(W * i / 5) + 2] *= .78
    return mix(a, (140, 116, 100), .35 * S(runs(W, 373, sx=60, sy=2)[:H], 1.1, 2.4))
def notice(W=1280, H=660):
    """the black board outside: what is taught, and when, in chalk (what stands on it is made up)"""
    im = Image.new('RGB', (W, H), (30, 33, 33)); w = (222, 224, 214); y_ = (232, 208, 120); text(im, 'Thông báo', HAND, 92, (W / 2, 70), y_); ImageDraw.Draw(im).line([(W / 2 - 200, 122), (W / 2 + 200, 122)], fill=y_, width=4)
    for i, q in enumerate(('Lớp cờ vua: thứ Năm đến Chủ nhật, 19h – 21h', 'Bóng đá: chiều thứ Ba, Năm, Bảy', 'Cầu lông, võ, bơi: đăng ký tại văn phòng', 'Học sinh để xe đúng nơi quy định')): text(im, q, HAND, 62, (90, 200 + 108 * i), w, anchor='lm')
    a = np.array(im, np.float32); return a + 12 * S(cloud(W, 6, 381)[:H] + .4 * runs(W, 382, sx=20, sy=30)[:H], .2, 2.)[..., None]
def boards(n=512):
    """rolled-out boards of soft plastic, blue on white and green on cream, letters and numbers at their rims: two side by side"""
    im = Image.new('RGB', (2 * n, n), (232, 234, 230)); d = ImageDraw.Draw(im)
    for b, (dk, lt) in enumerate((((44, 98, 176), (234, 236, 232)), ((52, 116, 78), (236, 230, 204)))):
        x0 = b * n; d.rectangle([x0, 0, x0 + n, n], fill=lt); m = n * .055; s = (n - 2 * m) / 8; d.rectangle([x0 + 5, 5, x0 + n - 6, n - 6], outline=dk, width=2)
        for i in range(8):
            for j in range(8):
                if (i + j) % 2: d.rectangle([x0 + m + i * s, m + j * s, x0 + m + (i + 1) * s - 1, m + (j + 1) * s - 1], fill=dk)
            text(im, 'abcdefgh'[i], ARI, 16, (x0 + m + (i + .5) * s, n - m / 2 - 1), dk); text(im, str(8 - i), ARI, 16, (x0 + m / 2 + 1, m + (i + .5) * s), dk)
        d.rectangle([x0 + m, m, x0 + n - m, n - m], outline=dk, width=2)
    return np.array(im, np.float32) * (1 + .02 * cloud(2 * n, 12, 391)[:n])[..., None]
def demo(n=1024):
    """the board on the wall a lesson is shown on: green and buff cloth, flat men in its pockets; the opening of the Spanish game after three moves"""
    im = Image.new('RGB', (n, n), (110, 76, 48)); d = ImageDraw.Draw(im); m = n * .05; s = (n - 2 * m) / 8; f = ImageFont.truetype(CHESS, int(s * .86)); P = ['r.bqkbnr', 'pppp.ppp', '..n.....', '.B..p...', '....P...', '.....N..', 'PPPP.PPP', 'RNBQK..R']; G = dict(k='\u265a', q='\u265b', r='\u265c', b='\u265d', n='\u265e', p='\u265f')
    for j in range(8):
        for i in range(8):
            x, y = m + i * s, m + j * s; d.rectangle([x, y, x + s, y + s], fill=(74, 118, 82) if (i + j) % 2 else (222, 208, 166)); q = P[j][i]
            if q != '.': w = q.isupper(); d.text((x + s / 2, y + s * .52), G[q.lower()], font=f, fill=(244, 242, 232) if w else (26, 26, 28), anchor='mm', stroke_width=3, stroke_fill=(44, 40, 34) if w else (150, 146, 130))
        text(im, 'abcdefgh'[j], ARI, 34, (m + (j + .5) * s, n - m / 2), (236, 226, 196)); text(im, str(8 - j), ARI, 34, (m / 2, m + (j + .5) * s), (236, 226, 196))
        d.line([(m, m + (j + 1) * s), (n - m, m + (j + 1) * s)], fill=(60, 78, 58), width=3)
    return np.array(im, np.float32) * (1 + .03 * cloud(n, 60, 395))[..., None]
def honour(W=1024, H=1280):
    """the white board of those who won something: a heading, rows of lines where names would be (no name is written)"""
    im = Image.new('RGB', (W, H), (236, 238, 238)); d = ImageDraw.Draw(im); text(im, 'TRƯỜNG THỂ THAO THIẾU NIÊN 10 - 10', ARI, 44, (W / 2, 90), (70, 74, 80), w=820); text(im, 'BỘ MÔN CỜ', ARI, 44, (W / 2, 170), (70, 74, 80)); text(im, 'BẢNG VÀNG TRUYỀN THỐNG', ARI, 66, (W / 2, 270), (196, 40, 40), w=860); r = np.random.default_rng(5)
    for i in range(12): y = 380 + i * 70; [d.line([(x, y), (x + w * r.uniform(.6, 1), y)], fill=(120, 124, 132), width=9) for x, w in ((90, 60), (190, 330), (600, 320))]
    return np.array(im, np.float32) * (1 + .015 * cloud(1280, 6, 397)[:H, :W])[..., None]
def frames(n=384):
    """three things in frames beside it: a certificate, a flag of honour, a team seen from so far that nobody can be told from another"""
    im = Image.new('RGB', (3 * n, n), (150, 104, 60)); d = ImageDraw.Draw(im); b = 26
    d.rectangle([b, b, n - b, n - b], fill=(240, 234, 214)); d.rectangle([b + 14, b + 14, n - b - 14, n - b - 14], outline=(196, 60, 48), width=5); text(im, 'GIẤY KHEN', HEL, 62, (n / 2, n * .30), (196, 40, 36)); [d.line([(n * .2, n * y), (n * .8, n * y)], fill=(120, 110, 96), width=4) for y in (.46, .56, .66)]; d.ellipse([n * .62, n * .70, n * .78, n * .86], outline=(200, 50, 44), width=5)
    x = n; d.rectangle([x + b, b, x + n - b, n - b], fill=(188, 30, 30)); text(im, 'ĐƠN VỊ', HEL, 50, (x + n / 2, n * .30), (246, 214, 84)); text(im, 'TIÊN TIẾN', HEL, 66, (x + n / 2, n * .50), (246, 214, 84)); text(im, 'XUẤT SẮC', HEL, 50, (x + n / 2, n * .70), (246, 214, 84))
    x = 2 * n; d.rectangle([x + b, b, x + n - b, n - b], fill=(120, 140, 150)); d.rectangle([x + b, n * .62, x + n - b, n - b], fill=(110, 128, 92)); r = np.random.default_rng(3)
    for j in range(2):
        for i in range(8): px = x + n * (.17 + .094 * i); py = n * (.46 + .16 * j); c = tuple(int(v) for v in r.integers(60, 220, 3)); d.rectangle([px - 12, py, px + 12, py + 52], fill=c); d.ellipse([px - 9, py - 20, px + 9, py - 1], fill=(150, 116, 92))
    a = np.array(im, np.float32); a[:, 2 * n + b:3 * n - b] = cv2.GaussianBlur(a[:, 2 * n + b:3 * n - b], (0, 0), 4.5); return a
PAWN = [(0, .30), (.06, .30), (.10, .27), (.14, .20), (.22, .15), (.45, .10), (.58, .09), (.60, .17), (.64, .17), (.66, .10), (.70, .14), (.80, .18), (.90, .15), (.97, .07), (1, 0)]
KING = [(0, .22), (.05, .22), (.08, .19), (.12, .145), (.20, .10), (.45, .07), (.60, .075), (.62, .125), (.65, .125), (.67, .08), (.72, .10), (.80, .125), (.84, .115), (.86, .045), (.89, .026), (.91, .026), (.91, .062), (.935, .062), (.935, .026), (1, .026), (1, 0)]
def hang(lines, W=1536, H=1040):
    """a cloth behind the judges' table on the day of a tournament, half as broad again as it is high: blue that pales toward its foot, a board running into it with a few men out of focus, letters in yellow and white. The words are after the papers he kept, what it looked like is guessed"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip(y / H, 0, 1)[..., None]; a = np.array((52, 134, 204), np.float32) * (1 - t) ** 1.2 + np.array((186, 214, 232), np.float32) * (1 - (1 - t) ** 1.2); h = H * .70; g = np.maximum(y - h + 54, 1); u = (x - W / 2) / g * 2.0; v = 250 / g * 4; q = ((np.floor(u) + np.floor(v)) % 2 > 0).astype(np.float32); q = cv2.GaussianBlur(q, (0, 0), 2.2) * np.clip((y - h) / 90, 0, 1); a = a * (1 - .62 * q[..., None]) + np.array((118, 74, 56), np.float32) * .62 * q[..., None]
    for X, base, z, prof, c, b in ((.16, .90, .34, KING, (236, 226, 204), 7), (.84, .92, .36, KING, (74, 50, 42), 7), (.30, .955, .22, PAWN, (240, 232, 214), 5), (.70, .965, .23, PAWN, (66, 44, 38), 5)):
        m = np.zeros((H, W), np.float32); P_ = [(W * X + r * z * H, H * (base - q_ * z)) for q_, r in prof] + [(W * X - r * z * H, H * (base - q_ * z)) for q_, r in prof[::-1]]; cv2.fillPoly(m, [np.round(np.array(P_)).astype(np.int32)], 1.); s_ = np.clip((x - W * X) / (z * H * .34), -1, 1); m = cv2.GaussianBlur(m, (0, 0), b)[..., None]; body = np.array(c, np.float32) * (.86 - .22 * s_ + .16 * np.exp(-((s_ + .35) / .22) ** 2))[..., None]; a = a * (1 - .86 * m) + body * .86 * m
    a *= (1 + .022 * np.sin(x / W * 47 + np.sin(y / H * 3.1)))[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    for s, f, z, yy, c, w in lines: text(im, s, f, z, (W / 2 + (4 if sum(c) > 380 else 2), H * yy + (5 if sum(c) > 380 else 2)), (20, 50, 96) if sum(c) > 380 else (214, 230, 240), w=w); text(im, s, f, z, (W / 2, H * yy), c, w=w)
    return np.array(im, np.float32)
def lesson(W=1536, H=1104):
    """the lesson on the black board of the class-room: the first moves of the game that hangs beside it, in the letters Vietnamese players write"""
    im = Image.new('RGB', (W, H), (32, 52, 46)); w = (224, 226, 214); g = (236, 214, 130); text(im, 'Khai cuộc Tây Ban Nha', HAND, 118, (W / 2, 100), g); ImageDraw.Draw(im).line([(W / 2 - 400, 172), (W / 2 + 400, 172)], fill=g, width=5)
    for i, q in enumerate(('1.  e4      e5', '2.  Mf3    Mc6', '3.  Tb5    a6', '4.  Ta4    Mf6', '5.  O-O   Te7')): text(im, q, HAND, 104, (110, 280 + 142 * i), w, anchor='lm')
    for i, q in enumerate(('Kiểm soát trung tâm', 'Ra quân nhanh', 'Nhập thành sớm', 'Không đi một quân', 'nhiều lần')): text(im, q, HAND, 84, (820, 290 + 118 * i - (30 if i == 4 else 0)), w, anchor='lm')
    a = np.array(im, np.float32); return a + 12 * S(cloud(W, 6, 383)[:H] + .4 * runs(W, 384, sx=20, sy=30)[:H], .2, 2.)[..., None]
def news(W=1536, H=684):
    """the board in the lobby: what one may learn here, sheets of paper pinned beside it"""
    im = Image.new('RGB', (W, H), (34, 92, 140)); d = ImageDraw.Draw(im); text(im, 'CÁC MÔN HUẤN LUYỆN', HEL, 92, (W * .33, 84), (246, 214, 92), w=720); r = np.random.default_rng(8)
    for i, q in enumerate(('Cờ vua – Cờ tướng', 'Bơi lội', 'Bóng đá', 'Cầu lông', 'Võ thuật', 'Bóng bàn')): x, y = W * .06 + (i % 2) * W * .30, 210 + (i // 2) * 140; d.ellipse([x, y - 16, x + 32, y + 16], fill=(246, 214, 92)); text(im, q, ARI, 56, (x + 60, y), (240, 244, 246), anchor='lm')
    for i in range(6):
        x, y = W * .70 + (i % 3) * 145, 60 + (i // 3) * 300; w, h = 120, 170 + int(r.integers(0, 50)); d.rectangle([x, y, x + w, y + h], fill=tuple(int(v) for v in np.array((240, 240, 232)) - r.integers(0, 14))); [d.line([(x + 12, y + 26 + 18 * j), (x + w * r.uniform(.6, .9), y + 26 + 18 * j)], fill=(110, 112, 118), width=4) for j in range(int(h / 18) - 2)]; d.ellipse([x + w / 2 - 5, y + 4, x + w / 2 + 5, y + 14], fill=(190, 40, 40))
    return np.array(im, np.float32) * (1 + .03 * cloud(W, 12, 385)[:H])[..., None]
def netting(n=256):
    """cords of a net, two meshes a side, seen through: thin, so that from afar only a breath of them is left"""
    a = np.zeros((n, n, 4), np.float32); a[..., :3] = 235
    for i in (0, 1): p = int(n * (i + .5) / 2); a[:, p - 2:p + 2, 3] = 235; a[p - 2:p + 2, :, 3] = 235; cv2.circle(a, (p, p), 5, (235, 235, 235, 245), -1)
    a[..., 3] = cv2.GaussianBlur(a[..., 3], (0, 0), .8); return a
def door(w=320, h=832, seed=401):
    """a white aluminium leaf: glass above, a plain panel below"""
    a = np.zeros((h, w, 3), np.float32) + np.array((222, 224, 224), np.float32); m = 34; cv2.rectangle(a, (m, m), (w - m, int(h * .62)), (58, 74, 72), -1); cv2.rectangle(a, (m, int(h * .62) + 30), (w - m, h - m), (206, 209, 210), -1)
    for p, q in (((m, m), (w - m, int(h * .62))), ((m, int(h * .62) + 30), (w - m, h - m))): cv2.rectangle(a, p, q, (150, 154, 156), 3)
    cv2.rectangle(a, (w - m + 6, int(h * .50)), (w - 8, int(h * .56)), (120, 122, 122), -1); return a * (1 + .02 * cloud(h, 9, seed)[:, :w])[..., None]
def granito(n=512, seed=421):
    """steps of pale yellow terrazzo: marble crumbs in cement, worn"""
    r = np.random.default_rng(seed); a = flat(n, (206, 184, 142), seed, .02, .03)
    for _ in range(5200): x, y = r.integers(0, n, 2); c = [(232, 220, 190), (176, 144, 100), (150, 120, 86), (222, 200, 160), (120, 104, 88)][r.integers(5)]; cv2.circle(a, (int(x), int(y)), int(r.integers(1, 4)), c, -1, cv2.LINE_AA)
    return cv2.GaussianBlur(a, (0, 0), .7)
def paint(n=1024, seed=301):
    """a cream-yellow paint on smooth plaster, four metres: even, a breath of dust, hair-fine runs, a few places gone over with a slightly other pot"""
    a = np.zeros((n, n, 3), np.float32) + np.array((242, 226, 168), np.float32); a *= (1 + .012 * cloud(n, 4, seed) + .010 * cloud(n, 120, seed + 1) + .007 * runs(n, seed + 2, sx=140, sy=4))[..., None]; a = mix(a, (228, 212, 156), .30 * S(cloud(n, 3, seed + 3, oct=5), .6, 1.8)); a = mix(a, (206, 194, 152), .22 * S(runs(n, seed + 5, sx=60, sy=3) * .7 + cloud(n, 5, seed + 6) * .5, 1.3, 2.6)); return a
def indoor(n=1024, seed=431):
    """paint rolled on smooth plaster inside a house that is kept: even, a breath of the roller, no specks; three metres of it (each wall lays its own colour over it)"""
    a = np.zeros((n, n, 3), np.float32) + np.array((227, 227, 226), np.float32); r = np.random.default_rng(seed); f = cv2.GaussianBlur(r.normal(0, 1, (n, n)).astype(np.float32), (0, 0), 1.6); f /= f.std(); return a * (1 + .006 * f + .007 * cloud(n, 3, seed + 1) + .005 * cloud(n, 14, seed + 2) + .004 * runs(n, seed + 3, sx=70, sy=3))[..., None]
def streaks(W=1536, H=512, seed=443):
    """what a few rains leave on paint that is still young: thin grey runs that hang from an edge, each of its own length, hardly darker than the wall; three metres of them, seen through"""
    r = np.random.default_rng(seed); al = np.zeros((H, W), np.float32); y = np.arange(H, dtype=np.float32)[:, None] / H
    for _ in range(150):
        x = int(r.integers(4, W - 4)); w = r.uniform(1.2, 5.5); l = r.uniform(.12, 1.) ** 1.5; a = r.uniform(.06, .26); q = np.exp(-((np.arange(W) - x) / w) ** 2)[None].astype(np.float32); al = np.maximum(al, a * q * np.clip((l - y) / (.35 * l), 0, 1) * (1 - .4 * y))
    al += .05 * np.clip(1 - y * 9, 0, 1) * np.clip(.7 + .5 * cloud(W, 30, seed + 1)[:H], 0, 1); al = cv2.GaussianBlur(al, (0, 0), .9) * np.clip(.85 + .25 * cloud(W, 60, seed + 2)[:H], 0, 1); return np.dstack([np.full((H, W), 86.), np.full((H, W), 84.), np.full((H, W), 66.), np.clip(al, 0, .4) * 255])
def footing(W=1536, H=256, seed=445):
    """dust and splashed rain along a wall's foot: brown-grey, a hand or two high, fading upward; three metres"""
    y = 1 - np.arange(H, dtype=np.float32)[:, None] / H; t = np.clip(.34 + .10 * cloud(W, 7, seed)[:1] + .05 * cloud(W, 26, seed + 1)[:1], .08, .9); al = np.clip(1 - y / t, 0, 1) ** 1.4 * (.40 + .10 * cloud(W, 40, seed + 2)[:H]) + .10 * np.clip(1 - y * 1.6, 0, 1); return np.dstack([np.full((H, W), 112.), np.full((H, W), 100.), np.full((H, W), 80.), np.clip(cv2.GaussianBlur(al, (0, 0), 1.2), 0, .5) * 255])
def floortile(n=1024, k=5, seed=435):
    """floor tiles of forty centimetres, glazed, pale cream with a breath of cloud in each, thin grey joints; two metres of them, kept clean"""
    r = np.random.default_rng(seed); s = n / k; a = np.zeros((n, n, 3), np.float32); c = cloud(n, 9, seed + 1); d = cloud(n, 40, seed + 2)
    for j in range(k):
        for i in range(k): y0, y1, x0, x1 = int(j * s), int((j + 1) * s), int(i * s), int((i + 1) * s); q = int(r.integers(0, n)); a[y0:y1, x0:x1] = np.array((226, 221, 209), np.float32) * (1 + r.normal(0, .008) + .014 * np.roll(c, q, 1)[y0:y1, x0:x1] + .008 * np.roll(d, q, 0)[y0:y1, x0:x1])[..., None]
    g = np.zeros((n, n), np.float32)
    for i in range(k + 1): p = int(i * s); g[:, max(0, p - 1):p + 2] = 1; g[max(0, p - 1):p + 2] = 1
    return mix(a, (158, 150, 136), .8 * cv2.GaussianBlur(g, (0, 0), .7))
def tabletop(W=1024, H=512, seed=437):
    """tops of the class-room's tables, side by side: orange-brown boards under varnish; the same with the skin gone in places and yellow wood under it; green paint in a yellow frame, scratched"""
    r = np.random.default_rng(seed); w = W // 4; o = np.zeros((H, W, 3), np.float32); g = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=1.1, sigmaY=26); g /= g.std(); f = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=9, sigmaY=60); f /= f.std(); wood = np.array((186, 96, 50), np.float32) * (1 + .055 * g + .06 * f)[..., None]
    o[:] = wood; p = cloud(W, 7, seed + 2)[:H, w:2 * w] + .4 * cloud(W, 30, seed + 3)[:H, w:2 * w]; e = np.abs(np.linspace(-1, 1, w))[None] ** 3 * 1.0; m = S(p + e, 1.05, 1.18); o[:, w:2 * w] = mix(o[:, w:2 * w], np.array((206, 142, 62), np.float32), m)
    q = o[:, 2 * w:3 * w]; q[:] = np.array((62, 104, 80), np.float32) * (1 + .05 * f[:, :w])[..., None]; b = 16; q[:b] = q[-b:] = (214, 170, 62); q[:, :b] = q[:, -b:] = (214, 170, 62); sc = S(cloud(W, 60, seed + 4)[:H, :w] + .5 * cloud(W, 150, seed + 5)[:H, :w], 1.9, 2.6); q[:] = mix(q, np.array((186, 190, 160), np.float32), .75 * sc)
    o[:, 3 * w:] = np.array((112, 52, 34), np.float32) * (1 + .05 * g[:, 3 * w:] + .05 * f[:, 3 * w:])[..., None]; return o
def xiangqi(W=640, H=704):
    """the yellow board on which Chinese chess is shown: its lines, the river, a few men left of an end game"""
    im = Image.new('RGB', (W, H), (232, 170, 44)); d = ImageDraw.Draw(im); x0, y0, s = 64, 64, 64; c = (120, 62, 24)
    for j in range(10): d.line([(x0, y0 + j * s), (x0 + 8 * s, y0 + j * s)], fill=c, width=4)
    for i in range(9): [d.line([(x0 + i * s, a), (x0 + i * s, b)], fill=c, width=4) for a, b in (((y0, y0 + 9 * s),) if i in (0, 8) else ((y0, y0 + 4 * s), (y0 + 5 * s, y0 + 9 * s)))]
    for a in (0, 7): d.line([(x0 + 3 * s, y0 + a * s), (x0 + 5 * s, y0 + (a + 2) * s)], fill=c, width=3); d.line([(x0 + 5 * s, y0 + a * s), (x0 + 3 * s, y0 + (a + 2) * s)], fill=c, width=3)
    for i, j, q in ((4, 0, 0), (3, 1, 0), (5, 2, 0), (4, 9, 1), (5, 7, 1), (3, 5, 1), (6, 4, 1), (2, 2, 0)): x, y = x0 + i * s, y0 + j * s; d.ellipse([x - 27, y - 27, x + 27, y + 27], fill=(226, 206, 172), outline=(90, 50, 30), width=4); d.ellipse([x - 18, y - 18, x + 18, y + 18], outline=(176, 36, 32) if q else (30, 34, 40), width=4); d.line([(x - 9, y), (x + 9, y)], fill=(176, 36, 32) if q else (30, 34, 40), width=5); d.line([(x, y - 11), (x, y + 11)], fill=(176, 36, 32) if q else (30, 34, 40), width=5)
    return np.array(im, np.float32)
def squareclock(n=384):
    """a square clock in a wooden frame: seven in the evening, when the class begins"""
    im = Image.new('RGB', (n, n), (176, 158, 128)); d = ImageDraw.Draw(im); b = 26; d.rectangle([b, b, n - b, n - b], fill=(236, 237, 236)); c = n / 2
    for i in range(12): t = math.radians((i + 1) * 30); text(im, str(i + 1), ARI, 34, (c + n * .33 * math.sin(t), c - n * .33 * math.cos(t)), (30, 32, 36))
    for i in range(60): t = math.radians(i * 6); R0 = n * (.385 if i % 5 else .375); d.line([(c + R0 * math.sin(t), c - R0 * math.cos(t)), (c + n * .40 * math.sin(t), c - n * .40 * math.cos(t))], fill=(60, 62, 66), width=2)
    for t, l, w in ((210, .19, 9), (0, .28, 6)): t = math.radians(t); d.line([(c, c), (c + n * l * math.sin(t), c - n * l * math.cos(t))], fill=(24, 24, 28), width=w)
    return np.array(im, np.float32)
def hallboards(W=1536, H=972, seed=441):
    """the hall's floor: boards of nineteen centimetres, a middling brown (golden under the lamps, redder by day: pictures of both), varnished, their ends out of step; 2.4 m by 1.52"""
    r = np.random.default_rng(seed); k = 8; h = H / k; g = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=34, sigmaY=.9); g /= g.std(); f = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=90, sigmaY=7); f /= f.std(); a = np.zeros((H, W, 3), np.float32); j_ = np.zeros((H, W), np.float32)
    for j in range(k):
        y0, y1 = int(j * h), int((j + 1) * h); o = int((j * .37 % 1) * W / 2)
        for q in range(-1, 2):
            x0, x1 = o + q * W // 2, o + (q + 1) * W // 2; c = np.array((146, 101, 67), np.float32) * (1 + r.normal(0, .07)) * (1 + r.normal(0, .015, 3))
            for d in (-W, 0, W): u, v = max(0, x0 + d), min(W, x1 + d); (a[y0:y1, u:v].__setitem__(slice(None), c), j_[y0:y1, max(0, u - 1):u + 1].__setitem__(slice(None), 1.)) if v > u else None
        j_[max(0, y0 - 1):y0 + 1] = 1
    a *= (1 + .075 * g + .05 * f)[..., None]; return mix(a, (62, 41, 27), .75 * cv2.GaussianBlur(j_, (0, 0), .6))
def tarpaulin(n=1024, seed=439):
    """the sheet laid over the hall's boards on a day of play: old yellow canvas, creased where it was folded, trodden grey along the ways"""
    a = flat(n, (196, 170, 98), seed, .012, .015); x = np.abs(((np.arange(n) / n * 5) % 1) - .5) * 2; l = np.exp(-((1 - x) * 60) ** 2).astype(np.float32); a *= (1 - .10 * l[None, :] - .08 * l[:, None])[..., None]; a = mix(a, (170, 150, 100), .28 * S(cloud(n, 3, seed + 1), .2, 1.9)); a = mix(a, (212, 190, 122), .18 * S(cloud(n, 6, seed + 2), .5, 1.8)); return a * (1 + .020 * runs(n, seed + 3, sx=60, sy=60))[..., None]
def mosaic(n=1000, k=40, seed=411, base=(146, 204, 221), joint=(194, 221, 226)):
    """the basin's floor: small glazed tiles of two and a half centimetres, pale turquoise, one metre of them; no two quite alike"""
    r = np.random.default_rng(seed); c = np.array(base, np.float32); t = c * (1 + r.normal(0, .035, (k, k, 1)) + r.normal(0, .012, (k, k, 3))); a = cv2.resize(t.astype(np.float32), (n, n), interpolation=cv2.INTER_NEAREST); s = n // k; f = np.zeros((n, n), np.float32)
    for i in range(k + 1): p = i * s; f[:, max(0, p - 1):p + 2] = 1; f[max(0, p - 1):p + 2] = 1
    f = cv2.GaussianBlur(f, (0, 0), .7); return mix(a, joint, .75 * f)
def deckpaint(n=1024, seed=415):
    """the deck round the pool: turquoise paint on smooth cement, 2.6 m of it: gone thin where feet go, wet in places, the cement showing in scuffs"""
    a = flat(n, (98, 182, 164), seed, .02, .025); a = mix(a, (124, 198, 181), .30 * S(cloud(n, 4, seed + 2), .1, 1.7)); a = mix(a, (74, 154, 140), .28 * S(cloud(n, 5, seed + 3), .4, 1.8)); a = mix(a, (168, 190, 182), .55 * S(cloud(n, 22, seed + 4) + .6 * cloud(n, 70, seed + 5), 1.5, 2.6)); return cv2.GaussianBlur(a, (0, 0), .8)
def walltile(n=768, seed=417):
    """glazed wall tiles of twenty by thirty centimetres set upright, white with a breath of blue, grey joints: 1.2 m by 1.2 m"""
    r = np.random.default_rng(seed); a = np.zeros((n, n, 3), np.float32); w, h = n // 6, n // 4
    for j in range(4):
        for i in range(6): a[j * h:(j + 1) * h, i * w:(i + 1) * w] = np.array((222, 233, 234), np.float32) * (1 + r.normal(0, .010)) * (1 + r.normal(0, .004, 3))
    for i in range(7): p = i * w; a[:, max(0, p - 1):p + 2] = (176, 184, 182)
    for j in range(5): p = j * h; a[max(0, p - 1):p + 2] = (170, 178, 174)
    a = mix(a, (196, 204, 194), .25 * S(cloud(n, 5, seed + 1), .5, 1.9)); return cv2.GaussianBlur(a, (0, 0), .6)
def panels(n=1152, k=6, seed=419):
    """the ceiling over the pool, one bay from beam to beam: thirty-six square boards painted a pale blue, dark joints between them"""
    r = np.random.default_rng(seed); a = np.zeros((n, n, 3), np.float32); s = n // k
    for j in range(k):
        for i in range(k): a[j * s:(j + 1) * s, i * s:(i + 1) * s] = np.array((185, 215, 232), np.float32) * (1 + r.normal(0, .014)) * (1 + r.normal(0, .004, 3))
    a *= (1 + .012 * cloud(n, 60, seed + 1) + .015 * cloud(n, 4, seed + 2))[..., None]; g = np.zeros((n, n), np.float32)
    for i in range(k + 1): p = i * s; g[:, max(0, p - 1):p + 2] = 1; g[max(0, p - 1):p + 2] = 1
    return mix(a, (92, 116, 124), .8 * cv2.GaussianBlur(g, (0, 0), .8))
def marks(n=192):
    """how deep it is, in red on the pillars: 1m, 1m20, 1m30, side by side, the paint a little thin"""
    im = Image.new('RGBA', (3 * n, n // 2), (190, 40, 44, 0)); [text(im, q, HEL, int(n * .40), (i * n + n / 2, n / 4), (186, 40, 46, 255), w=n * f) for i, (q, f) in enumerate((('1m', .52), ('1m20', .90), ('1m30', .90)))]; a = np.array(im, np.float32); a[..., 3] *= np.clip(.92 + .12 * cloud(3 * n, 40, 421)[:n // 2], 0, 1); a[..., :3] = (186, 40, 46); return a
def rules(W=1024, H=512):
    """two sheets on the wall at the pool's end: its rules, the hours of the classes (the headings are what any pool has; the lines under them are only lines)"""
    im = Image.new('RGB', (W, H), (238, 240, 238)); d = ImageDraw.Draw(im); r = np.random.default_rng(7); h = W // 2; d.rectangle([h - 5, 0, h + 5, H], fill=(150, 150, 120)); text(im, 'NỘI QUY BỂ BƠI', HEL, 50, (h / 2, 56), (180, 40, 40), w=400); text(im, 'LỊCH HỌC BƠI', HEL, 50, (h * 1.5, 56), (32, 66, 140), w=360)
    for i in range(9): y = 118 + i * 41; d.ellipse([36, y - 5, 46, y + 5], fill=(60, 64, 72)); d.line([(62, y), (62 + 400 * r.uniform(.6, 1.), y)], fill=(78, 82, 92), width=7)
    for i in range(8): y = 100 + i * 50; d.line([(h + 30, y), (W - 30, y)], fill=(120, 126, 140), width=3); [d.line([(h + 48 + 158 * q, y + 25), (h + 48 + 158 * q + 118 * r.uniform(.5, 1.), y + 25)], fill=(88, 92, 104), width=8) for q in range(3) if i < 7]
    [d.line([(h + 30 + 154 * q, 100), (h + 30 + 154 * q, 450)], fill=(120, 126, 140), width=3) for q in range(4)]; return np.array(im, np.float32)
def dial(n=512):
    """a round clock's face, a quarter past eight"""
    im = Image.new('RGB', (n, n), (238, 238, 232)); d = ImageDraw.Draw(im); c = n / 2
    for i in range(60): t = math.radians(i * 6); R0, R1, w = (n * .40, n * .46, 9) if i % 5 == 0 else (n * .435, n * .46, 3); d.line([(c + R0 * math.sin(t), c - R0 * math.cos(t)), (c + R1 * math.sin(t), c - R1 * math.cos(t))], fill=(30, 32, 36), width=w)
    for i in range(12): t = math.radians((i + 1) * 30); text(im, str(i + 1), ARI, 46, (c + n * .335 * math.sin(t), c - n * .335 * math.cos(t)), (30, 32, 36))
    for t, l, w in ((247.5, .22, 13), (90, .33, 9)): t = math.radians(t); d.line([(c - n * .05 * math.sin(t), c + n * .05 * math.cos(t)), (c + n * l * math.sin(t), c - n * l * math.cos(t))], fill=(24, 24, 28), width=w)
    d.ellipse([c - 11, c - 11, c + 11, c + 11], fill=(24, 24, 28)); return np.array(im, np.float32)
def lanes_(n=128):
    """the numbers on the blocks they start from, red on grey cement"""
    im = Image.new('RGB', (4 * n, n), (120, 122, 120)); [text(im, str(i + 1), HEL, int(n * .78), (i * n + n / 2, n / 2), (178, 40, 44)) for i in range(4)]; return np.array(im, np.float32) * (1 + .05 * cloud(4 * n, 40, 423)[:n])[..., None]
def stencil(W=1024, H=300):
    """what is painted in red on the tower's tiles, beside the stairs"""
    im = Image.new('RGBA', (W, H), (178, 84, 74, 0)); c = (180, 82, 72, 235); text(im, 'YÊU CẦU PHỤ HUYNH', HEL, 104, (W / 2, 82), c, w=960); text(im, 'KHÔNG LÊN BỂ BƠI', HEL, 104, (W / 2, 218), c, w=880); a = np.array(im, np.float32); a[..., :3] = (180, 82, 72); a[..., 3] *= np.clip(.86 + .16 * cloud(W, 50, 425)[:H], 0, 1); return a
def splash(n=256, seed=427):
    """water thrown up by feet: a white burst with drops round it"""
    r = np.random.default_rng(seed); al = np.zeros((n, n), np.float32)
    for _ in range(420):
        t = r.uniform(-1.25, 1.25); l = abs(r.normal(0, .36)) * n * .9; x = n / 2 + math.sin(t) * l * .85; y = n * .96 - math.cos(t) * l; s = max(1, int(r.uniform(.4, 1.) * n * .030 * (1 - l / n))); cv2.circle(al, (int(x), int(y)), s, float(r.uniform(.35, 1.)), -1, cv2.LINE_AA)
    b = np.zeros((n, n), np.float32); cv2.ellipse(b, (n // 2, int(n * .98)), (int(n * .30), int(n * .34)), 0, 180, 360, 1., -1, cv2.LINE_AA); b = cv2.GaussianBlur(b, (0, 0), n * .045) * np.clip(.75 + .4 * cloud(n, 18, seed), 0, 1); al = np.clip(cv2.GaussianBlur(al, (0, 0), .8) + b, 0, 1); return np.dstack([np.full((n, n), 236.), np.full((n, n), 246.), np.full((n, n), 247.), al * 235])
def under(W=1536):
    """what is under the water while a lesson goes on, from above (above in the picture: bodies, trunks and legs, dim; below: where feet beat it white), as tt_boi.py (SWIM) puts them there"""
    import tt_boi as tt; x0, z0, x1, z1 = tt.POOL; H = int(round(W * (z1 - z0) / (x1 - x0))); k = W / (x1 - x0); q = 4; im = np.zeros((H, W, 4), np.float32); fo = np.zeros((H, W), np.float32); P = lambda x, z: (int(round((x - x0) * k * 16)), int(round((z - z0) * k * 16)))
    def limb(pts, w0, w1, col, a=1.):
        n = 14; p = np.array(pts, float); s = np.linspace(0, len(p) - 1, n)
        for t in s: i = min(int(t), len(p) - 2); c = p[i] + (p[i + 1] - p[i]) * (t - i); r = w0 + (w1 - w0) * t / (len(p) - 1); cv2.circle(im, P(*c), int(r * k * 16), (*[float(v) for v in col], 255. * a), -1, cv2.LINE_AA, 4)
    for x, z, h, how, cap, top, leg in tt.SWIM:
        t = math.radians(h); f = np.array([math.sin(t), -math.cos(t)]); s = np.array([math.cos(t), math.sin(t)]); c = np.array([x, z]); at = lambda a, b: c + f * a + s * b; SK = (176, 128, 98); hx = lambda v: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5))
        if how in ('bam', 'van', 'boi'):                       # lying along the water: legs behind, trunk, arms before
            for b in (-1, 1): limb([at(-.62, b * .07), at(-.95, b * .09), at(-1.28, b * .11)], .060, .038, SK)
            limb([at(-.40, 0), at(-.66, 0)], .115, .105, hx(leg)); limb([at(-.12, 0), at(-.42, 0)], .140, .115, hx(top)); [limb([at(-.10, b * .15), at(.16, b * .20), at(.40, b * .14)], .036, .026, SK) for b in (-1, 1)] if how != 'bam' else None
            if how != 'boi' or True: w = P(*at(-1.30, 0)); cv2.ellipse(fo, w, (int(.42 * k * 16), int(.24 * k * 16)), h, 0, 360, 1. if how != 'van' else .8, -1, cv2.LINE_AA, 4)
        else: limb([at(0, 0), at(-.04, 0)], .150, .140, hx(top)); limb([at(-.03, .02), at(-.06, .0)], .115, .110, hx(leg)); [limb([at(.02, b * .16), at(.16, b * .30)], .040, .030, SK) for b in (-1, 1)]
    a = cv2.GaussianBlur(im[..., 3], (0, 0), 1.6); c = cv2.GaussianBlur(im[..., :3] * im[..., 3:] / 255, (0, 0), 1.6) / np.maximum(a, 1.)[..., None] * 255; m = cv2.GaussianBlur((im[..., 3] > 0).astype(np.float32), (0, 0), 12); c = np.where((a > 2)[..., None], c, (120, 130, 130)); up = np.dstack([c, a]); f = np.clip(cv2.GaussianBlur(fo, (0, 0), 7), 0, 1) * 255; lo = np.dstack([f, f, f, np.full_like(f, 255.)]); return np.vstack([up, lo])
PICS = dict(tt_vang=(paint,), tt_san=(pavers, 86), tt_thap=(tower,), tt_da=(crazy, 86), tt_datdo=(clay, 84), tt_co=(turf, 84), tt_vong=(wreath, 90), tt_mon=(sports, 90), tt_bien=(stonesign, 90), tt_thongbao=(notice, 90), tt_banco=(boards, 92), tt_treo=(demo, 90), tt_bangvang=(honour, 90), tt_khung=(frames, 88), tt_baihoc=(lesson, 90), tt_tin=(news, 88), tt_cua=(door,), tt_luoi=(netting, 90), tt_buoc=(granito, 86), tt_son=(indoor, 90), tt_gachsan=(floortile, 88), tt_matban=(tabletop, 86), tt_cotuong=(xiangqi, 88), tt_dongho2=(squareclock, 88), tt_bat=(tarpaulin, 82), tt_sango=(hallboards, 86), tt_vet=(streaks, 88), tt_chan=(footing, 88),
 tt_gachbe=(mosaic, 88), tt_sannuoc=(deckpaint, 84), tt_gachnho=(lambda: mosaic(800, 20, 433, (208, 224, 229), (176, 190, 194)), 88), tt_gachtuong=(walltile, 86), tt_tranbe=(panels, 86), tt_moc=(marks, 90), tt_noiquy=(rules, 88), tt_dongho=(dial, 88), tt_so=(lanes_, 88), tt_phuhuynh=(stencil, 90), tt_toe=(splash, 88), tt_nuoi=(under, 88))
def cloths():
    Y, WH, SC = (250, 214, 64), (250, 250, 246), 'TRƯỜNG THỂ THAO THIẾU NIÊN 10-10'
    DAY = lambda q, w: (q, ARI, 58, .725, (24, 52, 104), w)
    save('tt_bg08', hang([(SC, ARI, 60, .09, (238, 244, 248), 980), ('GIẢI CỜ VUA', HEL, 224, .285, Y, 1080), ('TRUYỀN THỐNG MỞ RỘNG', HEL, 122, .47, WH, 1240), ('NĂM 2004', HEL, 104, .60, WH, 460), DAY('Hà Nội, ngày 29 tháng 8 năm 2004', 860)]), 90)
    save('tt_bg11', hang([('ỦY BAN NHÂN DÂN QUẬN BA ĐÌNH', ARI, 60, .09, (238, 244, 248), 900), ('GIẢI CỜ VUA, CỜ TƯỚNG', HEL, 196, .285, Y, 1390), ('HỌC SINH QUẬN BA ĐÌNH', HEL, 120, .47, WH, 1200), ('NĂM 2004', HEL, 104, .60, WH, 460), DAY('Ba Đình, ngày 12 – 14/11/2004', 780)]), 90)
    save('tt_bg01', hang([(SC, ARI, 60, .09, (238, 244, 248), 980), ('GIẢI CỜ CHỚP, CỜ NHANH', HEL, 188, .285, Y, 1410), ('TRUYỀN THỐNG LẦN THỨ NHẤT', HEL, 114, .47, WH, 1280), ('NĂM 2005', HEL, 104, .60, WH, 460), DAY('Hà Nội, ngày 8 – 9/1/2005', 700)]), 90)
if __name__ == '__main__':                                   # python3 tttex.py [name,name]: these only
    A = sys.argv[1].split(',') if len(sys.argv) > 1 else [*PICS, 'cloths']
    for n in A: cloths() if n == 'cloths' else save(n, PICS[n][0](), *PICS[n][1:]); print(n)
