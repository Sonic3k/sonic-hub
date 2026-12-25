"""What the well wears, after the photographs of 14–16/10/2011 and the panoramas of 3/2018: the glazed tiles of its parapet, the plants of its beds, the carved band of the pavilion, the flag.
python3 vmtex3.py [name …]. A bush is grown leaf by leaf in the round and painted from behind to the front, every leaf lit by the way it is turned."""
import numpy as np, cv2, sys, math
import cairocffi as cairo
from vmtex import noise, hexc, save, OUT, bleed
T = {}
def tex(f): T[f.__name__] = f; return f
class Cv:
    """a sheet to draw on, k times finer than it is kept"""
    def __init__(s, w, h, k=3): s.w, s.h, s.k = w, h, k; s.im = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * k, h * k); s.c = cairo.Context(s.im); s.c.scale(k, k)
    def poly(s, P, col, a=1.):
        c = s.c; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgba(*[min(1, max(0, q)) for q in col], a); c.fill()
    def line(s, P, w, col, a=1.):
        c = s.c; c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(*[min(1, max(0, q)) for q in col], a); c.stroke()
    def get(s):
        a = np.ndarray((s.h * s.k, s.w * s.k, 4), np.uint8, bytes(s.im.get_data())).astype(np.float32); a = cv2.resize(a, (s.w, s.h), interpolation=cv2.INTER_AREA); al = a[..., 3:]; rgb = np.where(al > 0, a[..., 2::-1] * 255 / np.maximum(al, 1e-3), 0); return np.clip(rgb, 0, 255), al[..., 0]
SUN = np.array([-.38, .84, .40]); SUN /= np.linalg.norm(SUN)
def unit(v): return v / np.linalg.norm(v)
def frame(n, turn):
    """two directions in the plane a leaf lies in"""
    a = np.cross(n, [math.cos(turn), .13, math.sin(turn)]); a = unit(a); return a, np.cross(n, a)
def lit(n, up, ao): return (.46 + .54 * max(0, abs(float(n @ SUN)) if n @ SUN < 0 else float(n @ SUN))) * (.42 + .58 * up) * ao
class Bush:
    """seen from e degrees above the level; W by H metres on w by h pixels, its foot in the middle of the lower edge"""
    def __init__(s, w, h, W, H, e=16, seed=1): s.cv = Cv(w, h); s.q = np.random.default_rng(seed); s.m = w / W; s.W, s.H = W, H; s.x0, s.y0 = w / 2, h; s.ce, s.se = math.cos(math.radians(e)), math.sin(math.radians(e)); s.todo = []
    def p(s, v): return s.x0 + v[0] * s.m, s.y0 - (v[1] * s.ce - v[2] * s.se) * s.m
    def depth(s, v): return v[2] * s.ce + v[1] * s.se
    def put(s, z, f): s.todo.append((z, f))
    def done(s): [f() for _, f in sorted(s.todo, key=lambda q: q[0])]; return s.cv.get()
    def leaves(s, n, R, top, kind, col, size):
        """n leaves over a mound R wide and top high"""
        q = s.q
        for _ in range(n):
            a = q.uniform(0, 2 * math.pi); r = math.sqrt(q.random()) * R; x, z = r * math.cos(a), r * math.sin(a) * .8; lid = top * (1 - .42 * (r / R) ** 2.4); y = lid * (1 - .80 * q.random() ** 1.9) - .01; k = y / top; c = np.array([x, max(.012, y), z])
            n_ = unit(np.array([x / R * .8 + q.normal(0, .33), 1.0, z / R * .8 + .28 + q.normal(0, .33)])); A, B = frame(n_, q.uniform(0, 6.28)); S = size * q.uniform(.72, 1.18); v = q.uniform(.84, 1.14); near = .72 + .28 * (z / R * .5 + .5)
            base = np.array(col) / 255 * v * lit(n_, k ** .8, near); base = base * np.array([1 + .22 * max(0, k - .6) + q.normal(0, .03), 1 + .08 * max(0, k - .6), 1 - .10 * max(0, k - .6)])
            s.put(s.depth(c), lambda c=c, A=A, B=B, S=S, base=base, kind=kind, g=float(n_ @ SUN): s.leaf(c, A, B, S, base, kind, g))
    def leaf(s, c, A, B, S, col, kind, g):
        t = np.linspace(0, 2 * math.pi, 37)[:-1]
        if kind == 'tron':                                         # geranium: round, scalloped, a darker ring in it
            r = S * (1 + .055 * np.cos(9 * t)) * np.where(np.cos(t) < -.93, .55, 1.); P = [s.p(c + (A * math.cos(a) + B * math.sin(a)) * q) for a, q in zip(t, r)]; s.cv.poly(P, col); s.cv.poly([s.p(c + (A * math.cos(a) + B * math.sin(a)) * q * .66) for a, q in zip(t, r)], col * .80, .55); s.cv.poly([s.p(c + (A * math.cos(a) + B * math.sin(a)) * q * .40) for a, q in zip(t, r)], col * 1.08, .8)
            for a in np.linspace(-2.3, 2.3, 7): s.cv.line([s.p(c - A * S * .5), s.p(c + (A * math.cos(a) + B * math.sin(a)) * S * .86)], .55, col * 1.42, .38)
        else:                                                      # dahlia: pointed, its middle vein light
            u = np.linspace(0, 1, 12); w = S * .46 * np.sin(math.pi * u ** .78) ** .9; droop = lambda k: -np.array([0, 1, 0]) * S * .28 * k * k; L = [c + A * S * 2 * (k - .5) + B * q + droop(k) for k, q in zip(u, w)]; R = [c + A * S * 2 * (k - .5) - B * q + droop(k) for k, q in zip(u, w)]; mid = [c + A * S * 2 * (k - .5) + droop(k) for k in u]
            s.cv.poly([s.p(v) for v in L + R[::-1]], col); s.cv.poly([s.p(v) for v in L + mid[::-1]], col * 1.16, .8); s.cv.line([s.p(v) for v in mid], .8, col * 1.5, .6)
    def umbel(s, x, y, z, r, col):
        """a geranium's head: a dome of small five-petalled flowers"""
        q = s.q; c = np.array([x, y, z]); foot = np.array([x * .7, y * .45, z * .7]); s.put(s.depth(c) - .03, lambda: s.cv.line([s.p(foot), s.p(c)], 1.3, (.34, .47, .22)))
        s.put(s.depth(c), lambda: s.cv.poly([s.p(c + np.array([math.cos(t) * r * .88, math.sin(t) * r * .80 * s.ce, math.sin(t) * r * .88 * s.se])) for t in np.linspace(0, 6.28, 25)[:-1]], np.array(col) / 255 * .46))
        for _ in range(46):
            a, b = q.uniform(0, 6.28), math.acos(q.uniform(-.25, 1)); n_ = np.array([math.sin(b) * math.cos(a), math.cos(b), math.sin(b) * math.sin(a)]); p = c + n_ * r * q.uniform(.82, 1.05); A, B = frame(unit(n_ + q.normal(0, .25, 3)), q.uniform(0, 6.28)); v = np.array(col) / 255 * q.uniform(.82, 1.12) * (.62 + .38 * max(0, float(n_ @ SUN)) + .10); f = r * .34
            def go(p=p, A=A, B=B, v=v, f=f):
                for k in range(5): d = A * math.cos(k * 1.2566) + B * math.sin(k * 1.2566); o = A * math.cos(k * 1.2566 + 1.57) + B * math.sin(k * 1.2566 + 1.57); m = p + d * f * .62; s.cv.poly([s.p(m + d * f * .52 * math.cos(t) + o * f * .44 * math.sin(t)) for t in np.linspace(0, 6.28, 11)[:-1]], v * (.93 + .05 * (k % 3)))
                s.cv.poly([s.p(p + (A * math.cos(t) + B * math.sin(t)) * f * .16) for t in np.linspace(0, 6.28, 7)[:-1]], v * .62)
            s.put(s.depth(p), go)
    def dahlia(s, x, y, z, r, col):
        q = s.q; c = np.array([x, y, z]); foot = np.array([x * .7, y * .5, z * .7]); s.put(s.depth(c) - .03, lambda: s.cv.line([s.p(foot), s.p(c)], 1.4, (.32, .42, .20))); n_ = unit(np.array([q.normal(0, .35), 1., .75 + q.normal(0, .3)])); A, B = frame(n_, q.uniform(0, 6.28)); v = np.array(col) / 255 * q.uniform(.9, 1.08)
        def go():
            for k, (R, m, h) in enumerate(((1., 15, 0.), (.80, 13, .10), (.58, 11, .22), (.36, 8, .32), (.18, 5, .38))):
                for j in range(m):
                    a = j * 2 * math.pi / m + k * .3; d = A * math.cos(a) + B * math.sin(a); o = -A * math.sin(a) + B * math.cos(a); e = c + n_ * r * h; w = r * R * 3.0 / m; li = .74 + .16 * float(d @ SUN) + .05 * k + .05 * (j % 2); P = [e + d * r * R * .15, e + d * r * R * .62 + o * w, e + d * r * R * .92 + o * w * .7, e + d * r * R * 1.02, e + d * r * R * .92 - o * w * .7, e + d * r * R * .62 - o * w]; s.cv.poly([s.p(p) for p in P], v * li); s.cv.line([s.p(e + d * r * R * .2), s.p(e + d * r * R * .95)], .5, v * li * .78, .5)
        s.put(s.depth(c) + .02, go)
GE, DA = (92, 126, 64), (74, 110, 56)
MAU = (((238, 84, 44), 0), ((214, 40, 34), 0), ((236, 128, 158), 0), ((200, 28, 62), 0), ((238, 208, 58), 1), ((246, 228, 112), 1), ((196, 30, 32), 1), ((214, 66, 40), 1))      # the heads: what colour, 0 a geranium's or 1 a dahlia's
@tex
def vm_hoabui():
    """what the beds of 2018 are set with. Above: four bushes without flowers, .56 by .50 m each, two of geraniums, two of dahlias; below them eight heads on their stalks from the side (.09 by .18 m) and the same eight from above (.09 m square), in the colours of MAU"""
    O = np.zeros((640, 1024, 3), np.float32); A = np.zeros((640, 1024), np.float32)
    def put(x, y, r): h, w = r[1].shape; O[y:y + h, x:x + w] = r[0]; A[y:y + h, x:x + w] = r[1]
    for i in range(4): b = Bush(256, 256, .56, .50, 16, 40 + i); b.leaves(430, .245, .42 if i < 2 else .44, 'tron' if i < 2 else 'nhon', GE if i < 2 else DA, .027 if i < 2 else .036); put(256 * i, 0, b.done())
    for i, (c, k) in enumerate(MAU):
        for w, h, H, e, x, y in ((128, 256, .18, 20, 128 * i, 256), (128, 128, .09, 82, 128 * i, 512)):
            b = Bush(w, h, .09, H, e, 60 + i); f = (lambda *q: b.dahlia(*q, c)) if k else (lambda *q: b.umbel(*q, c)); r = .037 if k else .031
            if e < 45: b.cv.line([b.p((.004, 0, 0)), b.p((-.003, .07, 0)), b.p((0, .135, 0))], 3.2, (.30, .42, .19)); f(0, .135, 0, r)
            else: b.y0 = h / 2 + .003 * b.m; f(0, .02, 0, r)
            put(x, y, b.done())
    save('vm_hoabui', bleed(O, A), A, 88)
def matla(name, kind, col, size, seed):
    """a bed of such leaves from above, 1 by 1 m, on all sides endless: the lower ones in the dark of the upper"""
    W = 448; b = Bush(W, W, 1., 1., 0, seed); q = b.q; b.cv.poly([(0, 0), (W, 0), (W, W), (0, W)], (.10, .145, .06)); n = 1900 if kind == 'tron' else 1800
    for i in range(n):
        k = i / n; x, z = q.uniform(0, 1), q.uniform(0, 1); n_ = unit(np.array([q.normal(0, .34), 1., q.normal(0, .34)])); X, Y = frame(n_, q.uniform(0, 6.28)); v = q.uniform(.84, 1.14) * (.30 + .72 * k ** .85) * (.62 + .46 * max(0, float(n_ @ np.array([-.35, .86, -.36])))); base = np.array(col) / 255 * v * 1.12; S = size * q.uniform(.74, 1.18)
        for dx in ((0, 1) if x < .07 else (0, -1) if x > .93 else (0,)):
            for dz in ((0, 1) if z < .07 else (0, -1) if z > .93 else (0,)): b.p = lambda v_, ox=x + dx, oz=z + dz: ((ox + v_[0]) * W, (oz + v_[2]) * W); b.leaf(np.zeros(3), X, Y, S, base, kind, 0)
    save(name, b.cv.get()[0], None, 84)
@tex
def vm_lapl(): matla('vm_lapl', 'tron', GE, .029, 91)
@tex
def vm_latd(): matla('vm_latd', 'nhon', DA, .040, 92)
@tex
def vm_tham11():
    """October 2011: the beds were a carpet of low lime-green leaves with a drawing in it of orange-red ones (letters, it seems: here a wave that comes back); 4.4 by 2.2 m, on both sides endless"""
    W, H = 1024, 512; c = Cv(W, H, 2); q = np.random.default_rng(77); c.poly([(0, 0), (W, 0), (W, H), (0, H)], (.30, .37, .11)); n = 52000; X, Y = q.uniform(0, W, n), q.uniform(0, H, n); f = noise(512, 9, 5, 3); g = noise(512, 40, 6, 2)
    k, x, y = 256, X % 256, Y - H * .5; w = 12                      # a fret: every 1.1 m the line goes up, in, down and on
    red = (np.abs(y - 118) < w) & ((x < 40) | (x > 216)) | (np.abs(x - 40) < w) & (np.abs(y) < 118 + w) | (np.abs(y + 118) < w) & (np.abs(x - 128) < 88 + w) | (np.abs(x - 216) < w) & (np.abs(y) < 118 + w) | (np.abs(y - 44) < w) & (x > 94) & (x < 164) | (np.abs(x - 128) < w) & (y > -58) & (y < 44 + w); red &= q.random(n) < .94
    for i in np.nonzero(red)[0]: c.poly([(X[i] + 7 * math.cos(t), Y[i] + 7 * math.sin(t)) for t in range(6)], (.66, .30, .19), .5)
    for i in range(n):
        x, y = X[i], Y[i]; a = q.uniform(0, 6.28); v = .76 + .56 * q.random() ** 1.2 * (.70 + .5 * float(f[int(y) % 512, int(x) % 512])) + .12 * (float(g[int(y) % 512, int(x * .5) % 512]) - .5); L, w = q.uniform(5, 8.5), q.uniform(2.0, 3.1)
        col = np.array([(255, 170, 122), (250, 132, 92), (255, 196, 152), (252, 152, 112)][i % 4] if red[i] else [(198, 224, 66), (214, 234, 88), (178, 210, 58), (228, 242, 118)][i % 4]) / 255 * v; d, o = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); p = np.array([x, y]); P = [p - d * L * .5, p + o * w * .5, p + d * L * .5, p - o * w * .5]
        for sx in ((0, W) if x < 10 else (0, -W) if x > W - 10 else (0,)):
            for sy in ((0, H) if y < 10 else (0, -H) if y > H - 10 else (0,)): c.poly([(z[0] + sx, z[1] + sy) for z in P], col); c.line([(P[0][0] + sx, P[0][1] + sy), (P[2][0] + sx, P[2][1] + sy)], .6, col * .72, .7)
    save('vm_tham11', c.get()[0], None, 84)
@tex
def vm_thamla():
    """the same low leaves without a drawing, darker between: the beds round the frangipanis at the academy; 2.2 by 2.2 m, on all sides endless"""
    W = 512; c = Cv(W, W, 2); q = np.random.default_rng(78); c.poly([(0, 0), (W, 0), (W, W), (0, W)], (.27, .37, .12)); n = 25000; f = noise(512, 9, 7, 3)
    for i in range(n):
        x, y, a = q.uniform(0, W), q.uniform(0, W), q.uniform(0, 6.28); v = .60 + .66 * q.random() ** 1.2 * (.60 + .7 * float(f[int(y) % 512, int(x) % 512])); L, w = q.uniform(5.5, 9.5), q.uniform(2.4, 3.8); col = np.array([(150, 188, 62), (170, 204, 78), (132, 172, 56), (188, 214, 96)][i % 4]) / 255 * v; d, o = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); p = np.array([x, y]); P = [p - d * L * .5, p + o * w * .5, p + d * L * .5, p - o * w * .5]
        for sx in ((0, W) if x < 10 else (0, -W) if x > W - 10 else (0,)):
            for sy in ((0, W) if y < 10 else (0, -W) if y > W - 10 else (0,)): c.poly([(z[0] + sx, z[1] + sy) for z in P], col); c.line([(P[0][0] + sx, P[0][1] + sy), (P[2][0] + sx, P[2][1] + sy)], .6, col * .72, .7)
    save('vm_thamla', c.get()[0], None, 80)
@tex
def vm_machsoc():
    """mạch môn with white stripes along its leaves (the hem of the beds in 10/2011): the picture of the green one, the light sides of its blades gone white"""
    a = cv2.imread(OUT + 'vm_mach.webp', cv2.IMREAD_UNCHANGED).astype(np.float32); al = a[..., 3]; L = a[..., 1]; s = cv2.GaussianBlur(L * al / 255, (0, 0), 1.3) / np.maximum(cv2.GaussianBlur(al / 255, (0, 0), 1.3), .05); hi = L - s; t = np.clip((L - 62) / 96 + hi / 34, 0, 1)[..., None]; dark, mid, white = np.array([52, 68, 34.]), np.array([138, 158, 78.]), np.array([250, 244, 204.]); rgb = np.where(t < .42, dark + (mid - dark) * t / .42, mid + (white - mid) * np.clip((t - .42) / .34, 0, 1)); o = cv2.resize(np.dstack([rgb, al]), (1152, 384), interpolation=cv2.INTER_AREA); save('vm_machsoc', bleed(o[..., :3], o[..., 3]), o[..., 3], 84)
@tex
def vm_guogieng():
    """the pierced tiles of the parapet, two of them (each .20 by .29 m as the picture lies): dark green glaze, an oval cut in four, light lying on every edge"""
    k = 4; W, H = 512 * k, 366 * k; m = np.full((H, W), 255, np.uint8); S = 256 * k
    for i in range(2):
        E = lambda cx, cy, rx, ry, t=0: cv2.ellipse(m, (int((i + cx) * S), int(cy * S)), (int(rx * S), int(ry * S)), t, 0, 360, 0, -1, cv2.LINE_AA)
        E(.5, .375, .172, .190); E(.5, 1.055, .172, .190); E(.218, .715, .116, .255, 8); E(.782, .715, .116, .255, -8)
        for cx, cy, t in ((.135, .20, 40), (.865, .20, -40), (.135, 1.23, -40), (.865, 1.23, 40)): E(cx, cy, .062, .145, t)
    a = cv2.resize(m, (512, 366), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5) / k; d = cv2.resize(d, (512, 366), interpolation=cv2.INTER_AREA); t = np.clip(d / 13, 0, 1); z = np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)) * 13; z = cv2.GaussianBlur(z, (0, 0), 1.1); gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.stack([-gx, -gy, np.ones_like(z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); l = np.array([-.35, -.78, .52]); l /= np.linalg.norm(l); s = np.clip((n * l).sum(-1), 0, 1); r = 2 * (n * l).sum(-1)[..., None] * n - l; sp = np.clip(r[..., 2], 0, 1) ** 22
    f = cv2.resize(noise(512, 30, 9, 4), (512, 366)); c = np.array([74, 104, 80.]) * (.42 + .86 * s)[..., None] * (.80 + .40 * f)[..., None]; c += np.array([205, 222, 208.]) * (sp * .62)[..., None]; x = np.abs((np.arange(512) % 256) - .5); joint = np.minimum(x, 256 - x) < 2.2; c[:, joint] *= .45; chip = np.clip((cv2.resize(noise(512, 44, 21, 4), (512, 366)) - .80) * 9, 0, 1)[..., None]; c = c * (1 - chip) + np.array([168, 160, 140.]) * chip; save('vm_guogieng', c, a * 255, 88)
@tex
def vm_dienkhue():
    """the band under the pavilion's gallery: scrolls and flowers in low relief, their red worn to a pale rose on all that stands out; 2.5 by .22 m"""
    im = cv2.imread(OUT + 'vm_cham.webp')[..., ::-1].astype(np.float32); H, W = im.shape[:2]; a = im[int(.735 * H):int(.785 * H), 0:W // 2]; g = np.clip((a[..., 1] - 45) / 120, 0, 1); g = cv2.resize(g, (1024, 90), interpolation=cv2.INTER_AREA); f = noise(512, 26, 31, 4); f = np.tile(cv2.resize(f, (512, 90)), (1, 2)); wear = np.clip(.62 + .9 * (f - .5), .2, 1)[..., None]; base, rel = np.array([138, 48, 46.]) * (.74 + .5 * f)[..., None], np.array([202, 160, 150.]); e = cv2.GaussianBlur(g, (0, 0), 1.0); lo = np.clip(np.roll(e, 2, 0) - e, 0, 1)[..., None]; c = base * (1 - g[..., None] * wear) + rel * g[..., None] * wear; c *= 1 - .55 * lo; save('vm_dienkhue', c, None, 88)
def vom(name, words, seed):
    """the arch of leaves that stood before the pavilion, by the well: small dark leaves within a white rim, letters of orange-red ones; 6.8 by 3.7 m"""
    from PIL import Image, ImageDraw, ImageFont
    k, w, h = 2, 1024, 560; a = np.zeros((h * k, w * k), np.uint8); S = w * k / 768; E = lambda cx, rx, ry, v: cv2.ellipse(a, (int(cx * S), h * k), (int(rx * S), int(ry * S)), 0, 180, 360, v, -1, cv2.LINE_AA)
    E(384, 330, 400, 255); [E(384 + s * 318, 64, 150, 255) for s in (-1, 1)]; E(384, 190, 235, 0); L = Image.new('L', (w * k, h * k), 0); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(80 * S)); m = int(75 * S)
    for i, ch in enumerate(words):
        t = math.radians(155 - (i * 18.5 + (9 if i > 2 else 0))); x, y = (384 + math.cos(t) * 262) * S, h * k - math.sin(t) * 322 * S; q = Image.new('L', (2 * m, 2 * m), 0); ImageDraw.Draw(q).text((m, m), ch, fill=255, font=f, anchor='mm'); q = q.rotate(math.degrees(t) - 90, resample=Image.BICUBIC); L.paste(255, (int(x - m), int(y - m)), q)
    L = np.asarray(L); c = Cv(w, h, k); c.poly([(0, 0), (w, 0), (w, h), (0, h)], (.10, .16, .07)); q = np.random.default_rng(seed); n = 30000; X, Y = q.uniform(0, w, n), q.uniform(0, h, n)
    for x, y in zip(X, Y):
        i, j = min(h * k - 1, int(y * k)), min(w * k - 1, int(x * k))
        if not a[i, j]: continue
        t = q.uniform(0, 6.28); v = q.uniform(.55, 1.15); col = np.array((226, 84, 52) if L[i, j] > 127 else (72, 108, 48)) / 255 * v; d, o = np.array([math.cos(t), math.sin(t)]) * q.uniform(3.6, 5.6), np.array([-math.sin(t), math.cos(t)]) * q.uniform(1.6, 2.4); p = np.array([x, y]); c.poly([p - d, p + o, p + d, p - o], col); c.line([p - d, p + d], .5, col * 1.4, .5)
    rgb = c.get()[0]; e = cv2.erode(a, np.ones((9, 9), np.uint8)); rim = cv2.resize(((a > 127) & (e < 127)).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)[..., None]; rgb = rgb * (1 - rim) + np.array([206, 208, 196.]) * rim; al = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32); o = cv2.resize(np.dstack([rgb, al]).astype(np.float32), (768, 420), interpolation=cv2.INTER_AREA); save(name, bleed(o[..., :3], o[..., 3]), o[..., 3], 84)
@tex
def vm_nam2013(): vom('vm_nam2013', 'NĂM2013', 5)
@tex
def vm_nam2011(): vom('vm_nam2011', 'NĂM2011', 6)
@tex
def vm_coto():
    """the flag, 3 : 2"""
    w, h = 240, 160; c = Cv(w, h, 3); c.poly([(0, 0), (w, 0), (w, h), (0, h)], (.76, .10, .08)); c.poly([(w / 2 + math.cos(math.radians(-90 + 36 * k)) * (48 if k % 2 == 0 else 18.4), h / 2 + math.sin(math.radians(-90 + 36 * k)) * (48 if k % 2 == 0 else 18.4)) for k in range(10)], (.96, .82, .16)); rgb = c.get()[0]; f = cv2.resize(noise(512, 6, 3, 3), (w, h)); save('vm_coto', rgb * (.90 + .18 * f)[..., None], np.full((h, w), 255.), 90)
if __name__ == '__main__': [T[n]() for n in (sys.argv[1:] or T)]
