"""The pictures the shapes wear, drawn here from nothing: leaves, blossoms, stone, cloth, letters. python3 tex.py <folder>"""
import sys, os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else None
def hexc(h): return tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
def mixc(a, b, t): return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))
def save(im, name, q=88):
    im.save(f'{OUT}/{name}.webp', quality=q, method=6, exact=True) if im.mode == 'RGB' or True else None
def bleed(im, n=24):
    """what lies round a cut-out shape takes the shape's own colour, so that its rim does not turn pale or dark far off"""
    a = np.asarray(im).astype(np.float32); A = a[..., 3:] / 255; c = a[..., :3] * A; w = A.copy()
    for r in (3, 9, 27, 81): c2, w2 = cv2.blur(c, (r, r)), cv2.blur(w, (r, r))[..., None]; k = (w < .02); c = np.where(k, c2, c); w = np.where(k, w2, w)
    o = c / np.maximum(w, 1e-4); a[..., :3] = np.where(A > .5, a[..., :3], o); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def noise(h, w, cell, seed, octaves=4, wrap=True):
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1; t = 0
    for k in range(octaves):
        n = max(2, int(round(h / cell * 2 ** k))), max(2, int(round(w / cell * 2 ** k))); g = r.random(n).astype(np.float32); g = np.pad(g, 2, mode='wrap'); y = (np.arange(h) + .5) / h * n[0] + 1.5; x = (np.arange(w) + .5) / w * n[1] + 1.5; o += a * cv2.remap(g, np.tile(x[None].astype(np.float32), (h, 1)), np.tile(y[:, None].astype(np.float32), (1, w)), cv2.INTER_CUBIC); t += a; a *= .5
    return o / t
def nmap(H, k, name, q=90):
    """a height in dots → which way the face looks (tiles)"""
    dx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * k; dy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * k; n = np.dstack([-dx, dy, np.ones_like(H)]); n /= np.linalg.norm(n, axis=2)[..., None]; Image.fromarray(((n * .5 + .5) * 255).round().astype(np.uint8)).save(f'{OUT}/{name}.webp', quality=q, method=6)
class Pen:
    def __init__(s, w, h, k=3, bg=(0, 0, 0, 0)): s.k = k; s.im = Image.new('RGBA', (w * k, h * k), bg); s.d = ImageDraw.Draw(s.im); s.w, s.h = w, h
    def poly(s, P, c): s.d.polygon([(x * s.k, y * s.k) for x, y in P], fill=tuple(c) + ((255,) if len(c) == 3 else ()))
    def line(s, P, c, w): s.d.line([(x * s.k, y * s.k) for x, y in P], fill=tuple(c) + ((255,) if len(c) == 3 else ()), width=max(1, int(round(w * s.k))), joint='curve')
    def dot(s, x, y, r, c, ry=None): ry = ry or r; k = s.k; s.d.ellipse([(x - r) * k, (y - ry) * k, (x + r) * k, (y + ry) * k], fill=tuple(c) + ((255,) if len(c) == 3 else ()))
    def done(s): return s.im.resize((s.w, s.h), Image.LANCZOS)
def leaf(p, x, y, L, W, a, c, vein=None, tip=0., heart=0., n=14, side=.5, dark=.12):
    """a leaf from its stalk at (x, y), L long, W wide, pointing along a; tip: how drawn out its end is; heart: how far it hangs back round the stalk. Two halves, one a shade darker, a line down its middle"""
    t = np.linspace(0, 1, n); w = np.sin(np.pi * np.clip(t, 0, 1) ** (.62 if heart else .85)) ** (.8 if heart else 1.) * W / 2
    if tip: b = 1 - tip; w = np.where(t > b, w[np.argmin(abs(t - b))] * ((1 - t) / tip) ** 1.6 * .55, w * np.where(t > b - .25, 1 - .45 * np.clip((t - b + .25) / .25, 0, 1), 1))
    ca, sa = math.cos(a), math.sin(a); at = lambda u, v: (x + ca * u - sa * v, y + sa * u + ca * v); s = np.linspace(0, 1, n); back = -heart * W * np.sin(np.pi * np.clip(s * 2.6, 0, 1)) * .5 * 0
    U = t * L; bow = .06 * L * np.sin(t * math.pi) * (side - .5) * 2; L1 = [at(u, b - q) for u, q, b in zip(U, w, bow)]; R1 = [at(u, b + q) for u, q, b in zip(U, w, bow)]; M = [at(u, b) for u, b in zip(U, bow)]
    if heart: h = heart * W; L1 = [at(0, 0), at(-h * .5, -W * .16), at(-h * .55, -W * .32), at(h * .1, -W * .46)] + L1[3:]; R1 = [at(0, 0), at(-h * .5, W * .16), at(-h * .55, W * .32), at(h * .1, W * .46)] + R1[3:]
    p.poly(L1 + M[::-1], c); p.poly(R1 + M[::-1], mixc(c, (0, 0, 0), dark))
    if vein:
        p.line(M, vein, max(.5, W * .022))
        for i in range(2, n - (4 if tip else 2), 2):
            for q in (-1, 1): e = min(n - 1, i + 3); p.line([M[i], at(U[e], bow[e] + q * w[e] * .86)], mixc(c, vein, .55), max(.35, W * .010))
def heart(p, x, y, L, W, a, c, vein):
    """a bodhi leaf hung from its stalk at (x, y): two round shoulders behind the stalk, then in to a long drawn-out tip"""
    K = np.array([(0, 0), (-.055, .09), (-.075, .20), (-.045, .33), (.05, .435), (.18, .485), (.33, .465), (.47, .375), (.59, .245), (.68, .125), (.76, .055), (.87, .022), (1., 0)]); Q = np.vstack([2 * K[0] - K[1], K, 2 * K[-1] - K[-2]]); o = []
    for i in range(1, len(K)):
        for t in np.linspace(0, 1, 6, endpoint=i == len(K) - 1): q0, q1, q2, q3 = Q[i - 1:i + 3]; o.append(.5 * (2 * q1 + (q2 - q0) * t + (2 * q0 - 5 * q1 + 4 * q2 - q3) * t * t + (3 * q1 - q0 - 3 * q2 + q3) * t ** 3))
    o = np.array(o); ca, sa = math.cos(a), math.sin(a); at = lambda u, v: (x + ca * u * L - sa * v * W, y + sa * u * L + ca * v * W)
    for z, d in ((1, 0), (-1, .13)): p.poly([at(u, z * v) for u, v in o], mixc(c, (0, 0, 0), d))
    p.line([at(0, 0), at(.97, 0)], vein, 2.4)
    for z in (-1, 1):
        for u0, u1, v1 in ((.02, -.01, .26), (.05, .10, .41), (.13, .24, .44), (.23, .37, .40), (.33, .48, .32), (.43, .58, .21), (.53, .66, .12)): p.line([at(u0, 0), at((u0 + u1) / 2, z * v1 * .55), at(u1, z * v1)], mixc(c, vein, .5), 1.2)
def bode():
    """four leaves of the bodhi tree, 256 × 320 each, the stalk at the top: broad hearts with a long drawn-out tip"""
    p = Pen(1024, 320, 3); C = ['#4f7a2e', '#3f6a2a', '#6b8a35', '#8a7a30']
    for i, c in enumerate(C): x = 128 + 256 * i; p.line([(x + 4 - 8 * (i % 2), 2), (x, 74)], hexc('#8a8a48'), 3.2); heart(p, x, 70, 246, 214, math.pi / 2 + (.05 if i % 2 else -.05), hexc(c), mixc(hexc(c), (235, 235, 170), .55))
    save(bleed(p.done()), 'la-bo-de')
def blades():
    """two leaves, 256 × 64 each, one over the other: a broad one with pale stripes, a long narrow one"""
    p = Pen(256, 128, 4); leaf(p, 4, 32, 248, 58, 0, hexc('#5f8a36'), hexc('#e2e6b0'), n=20); [p.line([(20 + 26 * i, 32), (46 + 26 * i, 32 + z * 18)], hexc('#d8dea0'), 2.6) for i in range(7) for z in (-1, 1)]; leaf(p, 2, 96, 252, 34, 0, hexc('#4c7030'), hexc('#8aa85a'), n=20); save(bleed(p.done()), 'la-dai')
def camellia():
    """twigs of dark glossy oval leaves (camellias, and any clipped shrub): two sprays, 512 × 512 each"""
    r = np.random.default_rng(4); p = Pen(1024, 512, 3)
    for s in range(2):
        cx = 256 + 512 * s
        for t in range(7):
            a = -math.pi / 2 + (t - 3) * .42 + r.normal(0, .08); L = 200 + 40 * r.random(); x0, y0 = cx, 480; P = [(x0 + math.cos(a) * L * q * (1 + .1 * q), y0 + math.sin(a) * L * q * 1.9) for q in np.linspace(0, 1, 8)]; p.line(P, hexc('#4a3a28'), 3)
            for q in np.linspace(.12, 1, 11):
                i = min(6, int(q * 7)); f = q * 7 - i; X = P[i][0] + (P[i + 1][0] - P[i][0]) * f if i < 7 else P[7][0]; Y = P[i][1] + (P[i + 1][1] - P[i][1]) * f if i < 7 else P[7][1]
                for z in (-1, 1): c = mixc(hexc('#23401f'), hexc('#4c7434'), r.random() ** 1.5); leaf(p, X, Y, 50 + 18 * r.random(), 24 + 7 * r.random(), a + z * (.75 + .4 * r.random()), c, mixc(c, (190, 210, 150), .35), n=10, side=r.random())
    save(bleed(p.done()), 'la-tra')
def blossoms():
    """a twig of yellow blossoms, 512 × 160, two of them one over the other: forsythia and the Tết yellow apricot are both this at arm's length"""
    r = np.random.default_rng(9); p = Pen(512, 320, 4)
    for s in range(2):
        y0 = 80 + 160 * s; P = [(6 + 100 * i, y0 + 10 * math.sin(i * 1.3 + s)) for i in range(6)]; p.line(P, hexc('#6a5434'), 4); 
        for i in range(70 if s == 0 else 46):
            x = 14 + 490 * r.random() ** .9; y = y0 + 10 * math.sin(x / 100 * 1.3 + s) + r.normal(0, 26); R = 9 + 7 * r.random(); b = r.random() * 6; c = mixc(hexc('#e8b414'), hexc('#ffe45a'), r.random()); p.line([(x, y), (x - 6, y0 + 10 * math.sin(x / 100 * 1.3 + s))], hexc('#7a6a34'), 1.6)
            if r.random() < .16: p.dot(x, y, 4.5, hexc('#b8a83a')); continue
            for k in range(5): a = b + k * 1.2566; p.dot(x + math.cos(a) * R * .62, y + math.sin(a) * R * .62 * .8, R * .52, mixc(c, (120, 80, 0), .10 * (k % 2)), R * .46)
            p.dot(x, y, R * .24, hexc('#b87a10'))
    save(bleed(p.done()), 'hoa-vang')
def gladiolus():
    """red sword lilies: two spikes, 160 × 512 each, buds at the top"""
    r = np.random.default_rng(12); p = Pen(320, 512, 4)
    for s in range(2):
        x0 = 80 + 160 * s; p.line([(x0, 510), (x0 + 6 * (-1) ** s, 20)], hexc('#5d7d34'), 5)
        for i in range(16):
            y = 470 - 27 * i; R = 27 - 1.25 * i; z = 1 if i % 2 else -1; x = x0 + z * (R * .55); c = mixc(hexc('#a30f14'), hexc('#e8302a'), r.random())
            if i > 11: leaf(p, x0, y, 30, 11, -math.pi / 2 + z * .5, mixc(hexc('#6f8f3a'), hexc('#c02020'), .4 if i < 14 else .1), n=8); continue
            for k in range(6): a = k * 1.0472 + r.random() * .4; leaf(p, x, y, R * (1 + .25 * r.random()), R * .74, a, mixc(c, (60, 0, 0), .22 * (k % 2)), mixc(c, (255, 170, 140), .5), n=9)
            p.dot(x, y, R * .16, hexc('#ffd9a0'))
    save(bleed(p.done()), 'lay-on-do')
def willow():
    """pussy willow: thin rods with grey silk buds, 256 × 512"""
    r = np.random.default_rng(17); p = Pen(256, 512, 4)
    for i in range(13):
        x1 = 128 + (i - 6) * 19 + r.normal(0, 5); P = [(128 + (i - 6) * 2.4, 511), (128 + (x1 - 128) * .45, 300), (x1, 20 + 60 * r.random())]; T = np.linspace(0, 1, 16); Q = [((1 - t) ** 2 * P[0][0] + 2 * t * (1 - t) * P[1][0] + t * t * P[2][0], (1 - t) ** 2 * P[0][1] + 2 * t * (1 - t) * P[1][1] + t * t * P[2][1]) for t in T]; p.line(Q, hexc('#6d4a34'), 2.2)
        for t in np.arange(.22, 1, .052): k = t * 15; j = min(14, int(k)); f = k - j; x, y = Q[j][0] + (Q[j + 1][0] - Q[j][0]) * f, Q[j][1] + (Q[j + 1][1] - Q[j][1]) * f; z = (-1) ** int(t * 40); c = mixc(hexc('#b9a7a2'), hexc('#efe6df'), r.random()); p.dot(x + z * 3.4, y, 3.4, c, 5.6)
    save(bleed(p.done()), 'nu-liem')
def lilies():
    """four cards of 256: a pink lily, a hanging spray of white orchids, a yellow orchid, a pink camellia"""
    r = np.random.default_rng(21); p = Pen(1024, 256, 4)
    for k in range(6): a = k * 1.0472 + .2; leaf(p, 128, 128, 118, 44 if k % 2 else 34, a, mixc(hexc('#c0608a'), hexc('#e79ab8'), .5 * (k % 2)), hexc('#fbe6ee'), n=14)
    for k in range(6): a = k * 1.05 + .5; p.line([(128, 128), (128 + 46 * math.cos(a), 128 + 46 * math.sin(a))], hexc('#e8d0a0'), 2.4); p.dot(128 + 48 * math.cos(a), 128 + 48 * math.sin(a), 5.5, hexc('#7a3414'))
    p.line([(300, 6), (350, 70), (400, 150), (420, 250)], hexc('#6d8a40'), 3.4)
    for i in range(17): t = i / 16; x = 300 + 125 * t ** .9 + r.normal(0, 13); y = 14 + 226 * t; R = 19 - 7 * t; [p.dot(x + math.cos(q) * R * .6, y + math.sin(q) * R * .55, R * .5, mixc(hexc('#fbf6e4'), hexc('#e6dcae'), r.random() * .7)) for q in (.2, 1.5, 2.8, 4.1, 5.4)]; p.dot(x, y, R * .26, hexc('#c98a2a'))
    for k, (a, L, W) in enumerate(((-1.57, 92, 44), (-.35, 96, 40), (-2.8, 96, 40), (.75, 88, 38), (2.4, 88, 38))): leaf(p, 640, 124, L, W, a, mixc(hexc('#d9b62c'), hexc('#f2d95a'), k / 5), hexc('#a8821a'), n=12)
    leaf(p, 640, 128, 58, 46, 1.57, hexc('#f6eebc'), hexc('#b0401a'), n=10); p.dot(640, 126, 10, hexc('#fff6cc'))
    for q, R in ((0, 96), (1, 74), (2, 52), (3, 30)): [p.dot(896 + math.cos(a + q * .5) * R * .55, 128 + math.sin(a + q * .5) * R * .55, R * .50, mixc(hexc('#d98c92'), hexc('#f7ccc8'), (q + k % 2) / 4.5)) for k, a in enumerate(np.arange(6) * 1.0472)]
    save(bleed(p.done()), 'hoa-le')
def bamboo():
    """bamboo leaves hanging from arched twigs, 512 × 512, and beside them a loose mass of small leaves for trees far off"""
    r = np.random.default_rng(31); p = Pen(1024, 512, 3)
    for t in range(6):
        z = -1 if t % 2 else 1; x0, y0 = 256 + r.normal(0, 70), 30 + 170 * r.random(); L = 150 + 90 * r.random(); P = [(x0 + z * L * q, y0 - 30 * math.sin(q * 2.4) + 120 * q * q) for q in np.linspace(0, 1, 8)]; P = [(min(500, max(12, u)), min(500, max(8, v))) for u, v in P]; p.line(P, hexc('#8a8a48'), 1.8)
        for i in range(1, 8):
            for k in range(2): X, Y = P[i]; leaf(p, X + r.normal(0, 7), Y, 84 + 62 * r.random(), 10.5, math.pi / 2 + z * -.25 + r.normal(0, .50), mixc(hexc('#58722e'), hexc('#a9b660'), r.random()), n=8)
    for i in range(520): a, q = r.random() * 6.283, r.random() ** .5; x, y = 768 + 236 * q * math.cos(a), 256 + 236 * q * math.sin(a); c = mixc(hexc('#35552a'), hexc('#7d9c56'), r.random() * (.4 + .6 * (1 - (y / 512)))); leaf(p, x, y, 26 + 14 * r.random(), 13, r.random() * 6.283, c, n=7)
    save(bleed(p.done()), 'la-tre')
def bark():
    """the bodhi tree's bark (1 m): pale brown, long shallow cracks, small dark marks across; a drawn curtain with a lamp behind it"""
    N = 512; g = noise(N, N, 130, 71, 4); u = np.arange(N)[None, :] / N; s = noise(N, N, 46, 72, 3); st = cv2.resize(np.random.default_rng(73).random((N, 40)).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC); st2 = cv2.remap(st, (np.tile(np.arange(N, dtype=np.float32), (N, 1)) + (s - .5) * 60).astype(np.float32) % (N - 1), np.tile(np.arange(N, dtype=np.float32)[:, None], (1, N)), cv2.INTER_LINEAR); h = cv2.GaussianBlur(st2 * .7 + g * .5, (0, 0), 1.2).T; m = np.zeros((N, N), np.float32); r = np.random.default_rng(74)
    for i in range(150): x, y = int(r.integers(N)), int(r.integers(N)); cv2.ellipse(m, (x, y), (int(3 + 8 * r.random()), 1), 90, 0, 360, 1., -1)
    q = np.array(hexc('#b08c64'), float) * (.62 + .50 * h)[..., None] * (1 - .35 * m)[..., None]; Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(f'{OUT}/vo-cay.webp', quality=84, method=6); nmap(h * 5 - m * 1.5, .7, 'vo-cay-n', 84)
    N = 256; u = np.linspace(0, 1, N); f = .72 + .28 * np.abs(np.sin(u * 23 + .6 * np.sin(u * 9))); v = np.linspace(1, .72, N)[:, None]; w = np.array(hexc('#ffdca0'), float)[None, None] * (f[None] * v)[..., None]; w[:, 124:132] *= .35; w[120:128] *= .55; Image.fromarray(w.clip(0, 255).astype(np.uint8)).save(f'{OUT}/rem.webp', quality=84, method=6)
def frond():
    """a date palm's frond, 512 × 160: the rib along the middle, narrow leaflets on both sides"""
    r = np.random.default_rng(41); p = Pen(512, 160, 4); p.line([(2, 80), (510, 80)], hexc('#8c8a4c'), 5)
    for i in range(84):
        t = i / 83; x = 26 + 478 * t; L = 74 * math.sin(math.pi * (.10 + .86 * t)) ** .55 * (1 - .35 * t)
        for z in (-1, 1): leaf(p, x, 80, L * (.9 + .2 * r.random()), 6.4, z * (1.12 - .55 * t), mixc(hexc('#3d5426'), hexc('#7d9048'), r.random()), n=6)
    save(bleed(p.done()), 'la-co')
def slate():
    """stamped concrete: slabs of slate in a running bond of uneven sizes, a tile of 2.44 m"""
    N = 1024; r = np.random.default_rng(6); lab = np.zeros((N, N), int); rows = [(0, 170), (170, 300), (300, 512), (512, 640), (640, 854), (854, 1024)]; k = 1; edge = np.zeros((N, N), np.float32)
    for y0, y1 in rows:
        x = int(r.integers(0, 160)); xs = []
        while not xs or xs[-1] - xs[0] < N - 150: xs.append(x); x += int(r.integers(190, 380))
        for i, a in enumerate(xs): b = xs[i + 1] if i + 1 < len(xs) else xs[0] + N; c = np.arange(a, b) % N; lab[np.ix_(np.arange(y0, y1), c)] = k; k += 1
    e = (lab != np.roll(lab, 1, 0)) | (lab != np.roll(lab, 1, 1)); w = noise(N, N, 60, 2, 3); d = cv2.distanceTransform(np.tile((~e).astype(np.uint8), (3, 3)), cv2.DIST_L2, 5)[N:2 * N, N:2 * N]; g = np.clip((d + (w - .5) * 5 - 2.2) / 4.5, 0, 1); H = noise(N, N, 210, 5, 6); layers = np.floor(H * 13) / 13 * .75 + H * .25; tone_ = r.random(k)[lab]
    c = np.array(hexc('#9a8f85'), float) * (.80 + .26 * tone_)[..., None] * (.86 + .30 * noise(N, N, 34, 8, 4))[..., None]; pink = np.array(hexc('#a88f84'), float); c = c + (pink - c) * (r.random(k)[lab] > .55)[..., None] * .35; c = c * (1 - .40 * (1 - g))[..., None] ; Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(f'{OUT}/da-phien.webp', quality=86, method=6); nmap(cv2.GaussianBlur(g * 3.2 + layers * 5.5 + noise(N, N, 12, 3, 2) * .8, (0, 0), .8), .62, 'da-phien-n')
def plain():
    """poured concrete (2 m), rough plaster (1 m), asphalt (2 m), a wood's grain (1 m), charcoal clay"""
    N = 1024; a, b, c = noise(N, N, 400, 1, 5), noise(N, N, 9, 2, 2), noise(N, N, 90, 3, 5); q = np.array(hexc('#b1aca2'), float) * (.78 + .24 * a + .10 * b + .12 * c)[..., None]; Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(f'{OUT}/be-tong.webp', quality=84, method=6)
    N = 512; h = cv2.GaussianBlur(noise(N, N, 22, 11, 3), (0, 0), 1.2); h2 = np.clip((h - .42) * 5, 0, 1); q = np.array(hexc('#ffffff'), float) * (.965 + .035 * h2)[..., None] * (.94 + .06 * noise(N, N, 200, 12, 3))[..., None]; Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(f'{OUT}/vua.webp', quality=84, method=6); nmap(h2 * 1.6 + noise(N, N, 5, 13, 1) * .7, .8, 'vua-n', 86)
    q = np.array(hexc('#6a6866'), float) * (.62 + .30 * noise(N, N, 5, 14, 2) + .22 * noise(N, N, 170, 15, 4))[..., None]; Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(f'{OUT}/nhua-duong.webp', quality=82, method=6)
    y = np.arange(N)[:, None] / N; g = noise(N, N, 60, 16, 4); s = np.sin((y * 26 + g * 3.2) * 2 * np.pi) * .5 + .5; st = cv2.resize(np.random.default_rng(17).random((N, 24)).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC); q = np.array(hexc('#7a3a22'), float) * (.70 + .22 * s + .22 * st)[..., None]; Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(f'{OUT}/go-do.webp', quality=86, method=6)
def pattern():
    """gold on red for the cloth lanterns: scrolling stems and round flowers (1 panel); gold damask for a stall's table; a mesh ribbon"""
    r = np.random.default_rng(51); p = Pen(512, 256, 4, hexc('#b3141a') + (255,)); G = hexc('#e6b95a'); p.d.rectangle([8 * 4, 8 * 4, 504 * 4, 248 * 4], outline=G + (255,), width=10)
    def scroll(x, y, R, s, n=2.0): P = [(x + s * R * (1 - t * .8) * math.cos(t * n * 6.283), y + R * (1 - t * .8) * math.sin(t * n * 6.283)) for t in np.linspace(0, 1, 40)]; p.line(P, G, 5); 
    for x, y, R, s in ((90, 80, 46, 1), (90, 180, 46, -1), (422, 80, 46, -1), (422, 180, 46, 1), (190, 60, 30, -1), (322, 60, 30, 1), (190, 200, 30, 1), (322, 200, 30, -1)): scroll(x, y, R, s)
    for k in range(8): leaf(p, 256, 128, 76, 34, k * .7854, G, hexc('#a8641c'), n=12)
    p.dot(256, 128, 22, hexc('#b3141a')); p.dot(256, 128, 14, G)
    for i in range(34): a = r.random() * 6.283; x, y = 30 + 452 * r.random(), 24 + 208 * r.random(); leaf(p, x, y, 22, 9, a, G, n=7)
    p.done().convert('RGB').save(f'{OUT}/vai-den.webp', quality=88, method=6)
    p = Pen(256, 256, 4, hexc('#b08a3a') + (255,)); D = hexc('#d8b45c')
    for x, y in ((64, 64), (192, 192)): [leaf(p, x, y, 52, 24, k * 1.0472, D, hexc('#9a7228'), n=10) for k in range(6)]; p.dot(x, y, 10, hexc('#9a7228'))
    for x, y in ((192, 64), (64, 192)): [p.line([(x + s * 26 * (1 - t) * math.cos(t * 9), y + 26 * (1 - t) * math.sin(t * 9)) for t in np.linspace(0, .9, 26)], D, 4) for s in (-1, 1)]
    p.done().convert('RGB').save(f'{OUT}/gam-vang.webp', quality=88, method=6)
    N = 256; im = np.zeros((N, N, 4), np.uint8); im[..., :3] = hexc('#d9cf2a'); y, x = np.mgrid[:N, :N]; g = ((x % 8) < 2) | ((y % 8) < 2); s = np.random.default_rng(3).random((N, N)) > .93; im[..., 3] = np.where(g, 255, 0); im[..., :3] = np.where((g & s)[..., None], hexc('#fff7a0'), im[..., :3]); Image.fromarray(im, 'RGBA').save(f'{OUT}/luoi-vang.webp', quality=90, method=6, exact=True)
FONT = lambda f, z: ImageFont.truetype(f, z)
def words():
    """the board over the doors, the number by them, the words carved on the chest"""
    F = os.environ.get('CHU', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'); W, H = 1024, 264; im = Image.new('RGB', (W, H), hexc('#33213f')); d = ImageDraw.Draw(im); L = hexc('#c9b6c4'); d.rectangle([22, 20, W - 23, H - 21], outline=L, width=3)
    def mid(t, y, z, sp=0):
        f = FONT(F, z); w = sum(d.textlength(c, font=f) + sp for c in t) - sp; x = (W - w) / 2
        for c in t: d.text((x, y), c, font=f, fill=L); x += d.textlength(c, font=f) + sp
        return w
    mid('THE BUDDHIST CONGREGATION OF THE UNITED STATES', 38, 21, 2); mid('CHÙA PHẬT TỔ', 72, 92, 6); w = mid('Gotama Temple', 200, 32, 1); [d.line([(x, 222), (x + 120, 222)], fill=L, width=3) for x in ((W - w) / 2 - 150, (W + w) / 2 + 30)]; im.save(f'{OUT}/bien-chua.webp', quality=92, method=6)
    im = Image.new('L', (1024, 768), 0); d = ImageDraw.Draw(im); f = FONT(F, 47); t = 'CÚNG DƯỜNG TAM BẢO'; w = d.textlength(t, font=f); d.text(((1024 - w) / 2, 84), t, font=f, fill=255); d.rounded_rectangle([40, 40, 983, 727], 18, outline=255, width=9); q = Pen(1024, 768, 2, (0, 0, 0, 255)); wht = (255, 255, 255)
    for x, s in ((102, 1), (922, -1)): [q.line([(x + s * 38 * (1 - t_ * .8) * math.cos(t_ * 12) , y + 38 * (1 - t_ * .8) * math.sin(t_ * 12)) for t_ in np.linspace(0, 1, 40)], wht, 7) for y in (110, 660)]
    q.line([(512, 700), (500, 600), (530, 480), (505, 360), (520, 250)], wht, 10)                                                            # a stem of lotus with leaves, a pair of birds
    for x, y, a, l in ((512, 640, -.5, 110), (505, 610, -2.7, 120), (525, 520, -.35, 130), (515, 470, -2.75, 130), (512, 400, -.6, 110), (508, 340, -2.5, 100)): leaf(q, x, y, l, 54, a, (210, 210, 210), wht, n=12)
    for x, y in ((516, 236), (650, 470), (390, 430)): [leaf(q, x, y, 66, 30, -1.57 + z * .42, (225, 225, 225), wht, n=10) for z in (-2, -1, 1, 2, 0)]
    for x, s in ((300, 1), (724, -1)): q.dot(x, 610, 44, (215, 215, 215), 28); q.dot(x + s * 40, 582, 17, wht); leaf(q, x - s * 20, 604, 90, 34, math.pi if s > 0 else 0, (200, 200, 200), wht, n=9); q.line([(x - 6, 636), (x - 6, 676)], wht, 5); q.line([(x + 10, 636), (x + 12, 676)], wht, 5)
    h = np.maximum(np.asarray(im, np.float32), np.asarray(q.done().convert('L'), np.float32)) / 255; h = cv2.GaussianBlur(h, (0, 0), 2.2); g = noise(768, 1024, 60, 5, 4); c = np.array(hexc('#6e2f1c'), float) * (.72 + .30 * h + .28 * g)[..., None]; Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(f'{OUT}/hom-cham.webp', quality=88, method=6); nmap(h * 9, .8, 'hom-cham-n')
    im = Image.new('RGBA', (256, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = FONT(F, 78); [d.text((14 + 82 * i, 2), c, font=f, fill=hexc('#a02a20') + (255,)) for i, c in enumerate('905')]; save(bleed(im), 'so-nha')
def mural():
    """behind the gilded one in the hall: a painted tree full of leaves with rings of light, seen through the doors; and a door-poster's grey"""
    r = np.random.default_rng(61); p = Pen(512, 384, 3, hexc('#9fc6c2') + (255,)); p.line([(256, 384), (250, 240), (256, 120)], hexc('#7a5a34'), 26)
    for i in range(420): a, q = r.random() * 6.283, r.random() ** .5; x, y = 256 + 240 * q * math.cos(a), 150 + 150 * q * math.sin(a); leaf(p, x, y, 30, 15, r.random() * 6.283, mixc(hexc('#2f7a4a'), hexc('#8cc05a'), r.random()), n=7)
    for R, c in ((104, '#f2d25a'), (92, '#3a6ad0'), (80, '#e86a4a'), (68, '#fff2c0')): p.dot(256, 176, R, hexc(c))
    p.dot(256, 176, 58, hexc('#ffe9a0')); p.done().convert('RGB').save(f'{OUT}/tranh-cay.webp', quality=84, method=6)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); [f() for f in (bode, blades, camellia, blossoms, gladiolus, willow, lilies, bamboo, bark, frond, slate, plain, pattern, words, mural)]; print(sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT)) // 1024, 'KB', len(os.listdir(OUT)))
