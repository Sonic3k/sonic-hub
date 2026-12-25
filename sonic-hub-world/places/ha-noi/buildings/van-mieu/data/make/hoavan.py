"""Carved and gilt: dragons, clouds, tendrils, flowers, frets, drawn as ridges with a rounded back (cairo), then turned into gold on lacquer, cut-out openwork, stone or bronze, each with its
bumps. The motives are the ones the photographs show on the altars, shrines, boards and steles; the drawing is this file's own."""
import cairo, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from vmtex import noise, hexc, save, normal
WK = '/home/claude/vm/fonts/wk.ttf'; A = np.array; TAU = 2 * math.pi
def fnt(s): return ImageFont.truetype(WK, int(round(s)))
def n2(w, h, cells, s, o=4): m = max(w, h); q = noise(1024 if m > 700 else 512, cells, s, o); return cv2.resize(q, (m, m))[:h, :w]
def cat(ctrl, n=14, closed=False):
    """a smooth line through points"""
    c = A(ctrl, float); c = np.vstack([c[-1], c, c[0], c[1]]) if closed else np.vstack([2 * c[0] - c[1], c, 2 * c[-1] - c[-2]]); o = []; t = np.linspace(0, 1, n, endpoint=False)[:, None]
    for i in range(1, len(c) - 2): a, b, d, e = c[i - 1], c[i], c[i + 1], c[i + 2]; o.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
    return np.vstack(o + [c[-2][None]])
class Cham:
    """a board to carve: up: what stands out of it, dn: what is cut into that (both 0…1)"""
    def __init__(s, w, h):
        s.w, s.h = w, h; s.f = [cairo.ImageSurface(cairo.FORMAT_RGB24, w, h) for _ in range(2)]; s.c = [cairo.Context(f) for f in s.f]; s.more = None
        for c in s.c: c.set_operator(cairo.OPERATOR_LIGHTEN); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def line(s, pts, w, top=.8, foot=.35, dn=False, closed=False):
        """a ridge along points: w how wide (a number, or one for each point), top how high its back, foot its flanks"""
        c = s.c[1 if dn else 0]; P = A(pts, float); P = np.vstack([P, P[:1]]) if closed else P; n = len(P); W = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(n, float(w)); m = float(W.max()); K = 1 if dn else max(2, min(6, int(m / 2.2) + 1))
        for k in range(K):
            r = 1 - k / K; v = top if dn or K == 1 else foot + (top - foot) * math.sqrt(1 - r * r * .96); c.set_source_rgb(v, v, v)
            if np.ptp(W) < 1e-6: c.set_line_width(max(m * r, .6)); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.stroke()
            else:
                for i in range(n - 1): c.set_line_width(max((W[i] + W[i + 1]) / 2 * r, .5)); c.move_to(*P[i]); c.line_to(*P[i + 1]); c.stroke()
    def blob(s, pts, top=.8, foot=.35, r=8, dn=False):
        """a filled shape with a rounded rim r wide"""
        c = s.c[1 if dn else 0]; P = A(pts, float); K = 1 if dn else 5; m = P.mean(0)
        for k in range(K): v = top if K == 1 else foot + (top - foot) * math.sqrt(1 - (1 - k / (K - 1)) ** 2 * .96); q = m + (P - m) * (1 - k / K * r / max(np.abs(P - m).max(), 1)); c.set_source_rgb(v, v, v); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.fill()
    def dot(s, x, y, r, top=.9, foot=.4, dn=False): a = np.linspace(0, TAU, 18, endpoint=False); s.blob(np.stack([x + r * np.cos(a), y + r * np.sin(a)], 1), top, foot, r, dn)
    def ring(s, x, y, r, w, top=.8, dn=False): a = np.linspace(0, TAU, 40, endpoint=False); s.line(np.stack([x + r * np.cos(a), y + r * np.sin(a)], 1), w, top, dn=dn, closed=True)
    def curl(s, x, y, r, a=0., d=1, turns=1.35, w=None, top=.8):
        """a tendril's end rolled up: it comes in at angle a and turns d"""
        t = np.linspace(0, 1, 26); R = r * (1 - t) ** .75; th = a + d * t * turns * TAU; w = w or r * .30; s.line(np.stack([x + R * np.cos(th), y + R * np.sin(th)], 1), np.interp(t, [0, .3, .85, 1], [w * .55, w, w * .9, w * 1.5]), top)
    def leaf(s, x, y, a, l, b=.32, bend=.35, top=.75):
        """a leaf l long that points along a"""
        t = np.linspace(0, 1, 12); th = a + bend * t; X = np.cumsum(np.r_[0, np.cos(th[1:])]) * l / 11; Y = np.cumsum(np.r_[0, np.sin(th[1:])]) * l / 11; W = l * b * np.sin(np.clip(t * 1.05 + .04, 0, 1) ** .8 * math.pi); P = np.stack([x + X, y + Y], 1); s.line(P, np.maximum(W, .8), top); s.line(P[1:-2], max(l * .035, .8), .55, dn=True)
    def flame(s, x, y, a, l, w, bend=.8, top=.8): t = np.linspace(0, 1, 14); th = a + bend * np.sin(t * math.pi * 1.6) * .8; P = np.stack([x + np.cumsum(np.cos(th)) * l / 14, y + np.cumsum(np.sin(th)) * l / 14], 1); s.line(P, np.interp(t, [0, .25, 1], [w * .7, w, .6]), top)
    def cloud(s, x, y, r, a=0., f=1, top=.7):
        """two or three curls and a tail that thins away"""
        R = lambda px, py: (x + (px * math.cos(a) - f * py * math.sin(a)) * r, y + (px * math.sin(a) + f * py * math.cos(a)) * r); q = R(0, 0); s.curl(*q, r * .62, a + f * 1.6, f, 1.3, r * .20, top); q = R(.72, .30); s.curl(*q, r * .42, a + f * 2.2, f, 1.2, r * .15, top); q = R(-.62, .36); s.curl(*q, r * .36, a + math.pi - f * 1.9, -f, 1.2, r * .14, top)
        s.line(cat([R(-.9, .62), R(-.2, .74), R(.6, .72), R(1.3, .52), R(2.1, .62)]), [r * .06, r * .16, r * .17, r * .12, 1.], top * .95)
    def flower(s, x, y, r, n=8, top=.85, two=True):
        for k in range(n): a = k * TAU / n; s.blob([(x + r * (.62 + .38 * math.cos(b)) * math.cos(a + .42 * math.sin(b) * (4.6 / n)), y + r * (.62 + .38 * math.cos(b)) * math.sin(a + .42 * math.sin(b) * (4.6 / n))) for b in np.linspace(0, TAU, 12, endpoint=False)], top * .85, .3, r * .2); s.line([(x + r * .3 * math.cos(a), y + r * .3 * math.sin(a)), (x + r * .8 * math.cos(a), y + r * .8 * math.sin(a))], max(r * .045, .8), .5, dn=True)
        if two: [s.dot(x + r * .32 * math.cos(k * TAU / n + .4), y + r * .32 * math.sin(k * TAU / n + .4), r * .15, top * .95) for k in range(n)]
        s.dot(x, y, r * .22, top)
    def vine(s, pts, amp, step, w, flowers=0, top=.75, seed=0):
        """a stem that winds along points, a curl or a leaf in every bend"""
        r = np.random.default_rng(seed); P = cat(pts, 30); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = max(2, int(round(L[-1] / step))); t = np.linspace(0, L[-1], m * 14 + 1); X = np.stack([np.interp(t, L, P[:, i]) for i in (0, 1)], 1); d = np.gradient(X, axis=0); d /= np.hypot(*d.T)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); Q = X + N * (amp * np.sin(t / L[-1] * m * math.pi))[:, None]; s.line(Q, w, top)
        for k in range(m):
            i = k * 14 + 7; sg = 1 if k % 2 == 0 else -1; b = math.atan2(d[i, 1], d[i, 0]); c = X[i] - N[i] * sg * amp * .28
            if flowers and k % flowers == flowers // 2: s.flower(*(c + N[i] * sg * amp * .1), amp * .82, 7, top + .1)
            else: s.curl(*c, amp * .74, b + sg * 1.9, -sg if 0 else sg, 1.15, w * 1.05, top)
            for q in (.32, .74): j = min(len(X) - 1, int(k * 14 + 14 * q)); s.leaf(*Q[j], b + sg * (1.1 if q < .5 else -1.2) * -1 + r.uniform(-.2, .2), amp * .62, .34, sg * .5, top * .92)
    def fret(s, x0, y0, x1, y1, h, w, top=.7):
        """a meander along a line, h high"""
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(round(L / (h * 1.25)))); p = L / n; e = A([(x1 - x0) / L, (y1 - y0) / L]); f = A([-e[1], e[0]]); o = A([x0, y0], float); q = [(0, 0), (0, 1), (.8, 1), (.8, .28), (.38, .28), (.38, .62), (.56, .62)]
        for k in range(n): s.line([o + e * (k + .08) * p + e * a * p + f * (b - .5) * h * .78 for a, b in q], w, top)
        for g in (-.62, .62): s.line([o + f * g * h, o + f * g * h + e * L], w, top)
    def frame(s, x0, y0, x1, y1, w, top=.8, foot=.35): s.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], w, top, foot, closed=True)
    def dragon(s, pts, w, f=1, legs=(.20, .40, .62, .80), top=.92, face=0):
        """along points from the neck to the tail, w thick; f: the side its back is on; face 1: it looks out at one"""
        P = cat(pts, 24); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(40, int(L[-1] / (w * .28))); t = np.linspace(0, 1, n); P = np.stack([np.interp(t * L[-1], L, P[:, i]) for i in (0, 1)], 1); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(*d.T), 1e-9)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1) * f; W = w * np.interp(t, [0, .08, .3, .6, .85, 1], [.80, .95, 1., .85, .5, .22])
        for i in range(3, n - 2, 2): b = P[i] + N[i] * W[i] * .42; s.line([b, b + N[i] * W[i] * .42 + d[i] * W[i] * .30, b + N[i] * W[i] * .36 + d[i] * W[i] * .62], [W[i] * .34, W[i] * .20, .5], top * .8)      # the crest
        for u in legs:
            i = int(u * (n - 1)); a = P[i] - N[i] * W[i] * .25; b = a - N[i] * w * .85 - d[i] * w * .55; c = b - N[i] * w * .55 + d[i] * w * .55; s.line([a, b, c], [w * .52, w * .38, w * .28], top * .85); s.flame(*b, math.atan2(*(d[i])[::-1]) , w * 1.3, w * .26, .5 * f, top * .7)
            for g in (-.9, -.3, .3, .9): h = math.atan2(*(-N[i])[::-1]) + g; e = c + A([math.cos(h), math.sin(h)]) * w * .52; s.line([c, (c + e) / 2 + A([math.cos(h + .7), math.sin(h + .7)]) * w * .10, e + A([math.cos(h + 1.5), math.sin(h + 1.5)]) * w * .08], [w * .17, w * .14, .6], top * .9)
        s.line(P, W, top)
        for i in range(2, n - 2):                                   # scales
            for g in ((-.22, .22) if i % 2 else (0, -.42, .42)): c = P[i] + N[i] * W[i] * g; r = W[i] * .15; a0 = math.atan2(d[i, 1], d[i, 0]); a = np.linspace(a0 - 1.35, a0 + 1.35, 6); s.line(np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a)], 1), max(w * .035, .7), .6, dn=True)
        e = P[-1]; a = math.atan2(d[-1, 1], d[-1, 0]); [s.flame(*e, a + g, w * q, w * .30, g * .9, top * .8) for g, q in ((-.9, 1.2), (-.45, 1.7), (0, 2.1), (.45, 1.7), (.9, 1.2))]
        o = P[0]; u = -d[0]; v = N[0]; q = w * 1.12; R = lambda a, b: o + u * a * q + v * b * q                                  # the head: u forwards, v up
        for k, (a, l) in enumerate(((2.75, 2.1), (2.45, 1.8), (2.15, 1.5), (3.1, 1.9), (3.45, 1.5))): b = math.atan2(*u[::-1]); s.flame(*R(-.05 - .06 * k, .30 - .16 * k), b + f * a * (1 if 1 else 0), w * l, w * .30, -f * .8, top * .75)
        for l in (1.0, 1.25): s.line(cat([R(.05, .42), R(-.35, .78), R(-.75 * l, .98 * l), R(-1.15 * l, .92 * l)], 8), [w * .26, w * .20, w * .15, w * .07], top)                          # horns
        s.blob([R(a, b) for a, b in ((-.45, .34), (0, .56), (.42, .50), (.62, .26), (.60, -.08), (.30, -.40), (-.20, -.46), (-.50, -.15))], top, .5, w * .4)
        s.line(cat([R(.35, .18), R(.85, .20), R(1.15, .32), R(1.30, .56), R(1.12, .66)], 8), [w * .55, w * .40, w * .30, w * .22, w * .16], top); s.line(cat([R(.20, -.30), R(.65, -.36), R(.95, -.20), R(1.10, .0)], 8), [w * .40, w * .30, w * .20, w * .10], top * .95)      # the jaws
        s.line([R(.45, -.06), R(.80, -.02), R(1.05, .10)], w * .16, .9, dn=True); [s.line([R(x, .06), R(x + .03, -.06)], w * .07, top) for x in (.62, .78, .94)]
        s.dot(*R(.30, .36), w * .20, 1., .6); s.dot(*R(.33, .36), w * .08, .9, dn=True); s.line(cat([R(.10, .50), R(.32, .66), R(.55, .56)], 6), w * .15, 1.)
        for g in (1, -1): s.line(cat([R(1.05, .30), R(1.35, .15 + .35 * g), R(1.70, .55 * g), R(2.05, .40 * g), R(2.30, .85 * g)], 9), [w * .13, w * .11, w * .09, .8], top * .8)
        [s.flame(*R(.30 - .22 * k, -.46), math.atan2(*(-v)[::-1]) - f * (.2 + .25 * k), w * .85, w * .2, .5, top * .75) for k in range(3)]
    def sun(s, x, y, r, top=.95):
        """the pearl in its flames"""
        s.dot(x, y, r * .72, top, .5); s.ring(x, y, r, r * .20, top); s.curl(x, y, r * .5, 0, 1, 1.1, r * .12, 1.); [s.flame(x + r * 1.05 * math.cos(a), y + r * 1.05 * math.sin(a), a + (.35 if k % 2 else -.1), r * (1.5 if k % 2 else 1.1), r * .32, .7, top * .8) for k, a in enumerate(np.linspace(0, TAU, 12, endpoint=False))]
    def lotus(s, x0, x1, y, h, n, up=1, top=.8):
        """a row of petals"""
        p = (x1 - x0) / n
        for k in range(n):
            for q, z in ((1., 1), (.62, 0)): c = x0 + p * (k + .5); a = np.linspace(0, 1, 14); X = p * .5 * q * np.sin(a * math.pi) ** .7 * np.where(a < .5, -1, 1) * 0 + p * .47 * q * np.cos(a * math.pi); Y = h * q * np.sin(a * math.pi) ** .8; s.line(np.stack([c + X, y - up * Y], 1), p * .09, top)
    def words(s, text, x, y, size, top=.9, vertical=False, step=None, dn=False):
        """letters, their middle at x, y"""
        k = s.more if s.more is not None else np.zeros((2, s.h, s.w), np.float32); s.more = k; im = Image.new('L', (s.w, s.h), 0); d = ImageDraw.Draw(im); f = fnt(size); st = step or size * 1.12; n = len(text)
        for i, ch in enumerate(text): px, py = (x, y + (i - (n - 1) / 2) * st) if vertical else (x + (i - (n - 1) / 2) * st, y); b = d.textbbox((0, 0), ch, font=f); d.text((px - (b[0] + b[2]) / 2, py - (b[1] + b[3]) / 2), ch, 255, font=f, stroke_width=max(0, int(size * .012)), stroke_fill=255)
        a = np.asarray(im, np.float32) / 255; e = cv2.GaussianBlur(a, (0, 0), max(size * .03, .8)); q = np.maximum(a * .45, np.clip((e - .35) * 2.2, 0, 1) * a) * top; k[1 if dn else 0] = np.maximum(k[1 if dn else 0], q)
    def tall(s):
        o = []
        for i, f in enumerate(s.f): f.flush(); a = np.ndarray((s.h, f.get_stride() // 4, 4), np.uint8, f.get_data())[:, :s.w, 1].astype(np.float32) / 255; o.append(a if s.more is None else np.maximum(a, s.more[i]))
        return np.clip(o[0] - o[1] * .42 * (o[0] > .05), 0, 1)
# ── what a carving is made of ──
def st(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def gilt(h, gold='#d9a441', deep='#7a4312', ground='#7c1912', seed=1, wear=.25, dark=.55, old=1.):
    """gold leaf on what stands out, red lacquer under it: brighter on the backs, brown in the hollows, rubbed here and there"""
    H, W = h.shape; a = st(.10, .24, h)[..., None]; b = cv2.GaussianBlur(h, (0, 0), 5); c = np.clip(.5 + (h - b) * 2.2, 0, 1); e = cv2.GaussianBlur(h, (0, 0), 1.2); gy = np.clip((np.roll(e, -2, 0) - np.roll(e, 2, 0)) * 1.4, -.35, .35); f = n2(W, H, 30, seed + 40); g = n2(W, H, 7, seed + 41)
    G = hexc(deep) + (hexc(gold) - hexc(deep)) * np.clip(c * .95 + .18 + gy * .6, 0, 1.12)[..., None]; G = G * (.90 + .22 * f)[..., None]; w = np.clip((f * .55 + g * .55 - .68) * 5, 0, 1)[..., None] * wear; G = G * (1 - w) + hexc('#6e2a16') * w
    R = hexc(ground) * (.80 + .32 * f)[..., None] * (1 - dark * np.clip(b * 1.6, 0, 1) * (1 - a[..., 0]))[..., None]; return R * (1 - a) + G * a
def pierced(name, h, seed=1, q=86, **k):
    """openwork: what is not carved is not there"""
    a = cv2.dilate(st(.10, .20, h).astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); c = gilt(h, seed=seed, ground=k.pop('ground', '#5a2c10'), **k); from vmtex import bleed      # (a hair wider than it is carved: seen from afar it would thin away)
    c = bleed(c, a * 255)
    save(name, c, a * 255, q); normal(name + '_n', cv2.GaussianBlur(h, (0, 0), .8) * 9, 1., 80)
def plated(name, h, seed=1, q=86, deepth=9, **k): c = gilt(h, seed=seed, **k); save(name, c, q=q); normal(name + '_n', cv2.GaussianBlur(h, (0, 0), .8) * deepth, 1., 82); return c
