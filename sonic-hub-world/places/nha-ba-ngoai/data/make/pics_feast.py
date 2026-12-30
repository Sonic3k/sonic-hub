"""python3 pics_feast.py [name …] : what was drawn once more after the page itself had been stood where each photograph was taken from: the food of the New Year's table, the flame of a candle, the paper lace of the round stand, tinsel,
the card that hung in the wild peach, the limewash of the yard, the damp behind the carved bench. Drawn, never cut from a photograph. The brushes are those of pics.py"""
import sys; from pics import *
from pics_fine import rs, leaf2
from scipy.spatial import cKDTree
C_ = 320
def tone(c, x0, y0, x1, y1, *stops):
    g = cairo.LinearGradient(x0, y0, x1, y1); [g.add_color_stop_rgb(t, *hx(h)) for t, h in stops]; c.set_source(g)
def shade(c, path, d=4, k=.13):
    """its shadow on what lies under it, soft: the same outline three times, a little further each time"""
    for i in (1, 2, 3): c.save(); c.translate(d * i * .45, d * i * .60); path(); c.set_source_rgba(.10, .06, .02, k); c.fill(); c.restore()
def around(P):
    """a closed outline through points, rounded"""
    def f(c):
        n = len(P); c.new_path(); c.move_to(*[(a + b) / 2 for a, b in zip(P[-1], P[0])])
        for i in range(n): p, q = P[i], P[(i + 1) % n]; m = [(a + b) / 2 for a, b in zip(p, q)]; c.curve_to(*[p[j] * .75 + o * .25 for j, o in enumerate([(a + b) / 2 for a, b in zip(P[i - 1], p)])], *[p[j] * .75 + m[j] * .25 for j in (0, 1)], *m)
        c.close_path()
    return f
def rag(g, a, b, n, k=.18): t = np.linspace(0, 2 * np.pi, n, endpoint=False) + g.normal(0, .10, n); r = 1 + g.normal(0, k, n); return list(zip(a * np.cos(t) * r, b * np.sin(t) * r))
def feast():
    """twelve foods on one sheet, each as it lies heaped and is seen from above, lit from the upper left. By rows: dried bamboo shoots stewed with pork, rice noodles, vegetables fried together (cauliflower, carrot, black fungus), rice; boiled chicken chopped with its skin,
    fried rolls, dark stewed meat, pickled shallots; a leaf of lettuce, fried pork loaf in slices, the pink of a sausage, a china border of small roses"""
    s, c = surf(4 * C_, 3 * C_, '#808080'); C = C_
    def cell(i, j, bg, seed): c.save(); c.translate(i * C, j * C); c.rectangle(0, 0, C, C); c.clip(); c.set_source_rgb(*hx(bg)); c.paint(); return rs(seed)
    def at(x, y, a, f): c.save(); c.translate(x, y); c.rotate(a); f(); c.restore()
    def spots(g, n, m=16): return [(g.uniform(-m, C + m), g.uniform(-m, C + m), g.uniform(0, 6.283)) for _ in range(n)]
    def strip(g, L, W, lo, mid, hi):
        P = around([(-L / 2, -W * g.uniform(.3, .5)), (-L * .1, -W * .55), (L / 2, -W * g.uniform(.3, .5)), (L * .52, W * .3), (L * .1, W * g.uniform(.4, .6)), (-L * .5, W * g.uniform(.3, .5))]); f = lambda: P(c)
        shade(c, f, 5); f(); tone(c, 0, -W * .55, 0, W * .55, (0, hi), (.45, mid), (1, lo)); c.fill()
        for i in range(6): y = (i - 2.5) * W * .15; c.set_source_rgba(*hx(hi if i % 2 else lo), .55); c.set_line_width(W * .05); c.move_to(-L * .44, y + g.normal(0, 1)); c.curve_to(-L * .15, y + g.normal(0, 1.5), L * .15, y + g.normal(0, 1.5), L * .44, y + g.normal(0, 1)); c.stroke()
    def floret(g, R):
        f = lambda: (c.new_path(), c.arc(0, 0, R * .98, 0, 6.3)); shade(c, f, 6); c.set_source_rgb(*hx('#c9bb8c')); f(); c.fill(); q = np.sort(g.random(34)) ** .55
        for r, t in zip(q[::-1], g.uniform(0, 6.283, 34)): x, y, b = math.cos(t) * r * R * .86, math.sin(t) * r * R * .86, R * g.uniform(.20, .30); z = cairo.RadialGradient(x - b * .35, y - b * .4, b * .1, x, y, b); z.add_color_stop_rgb(0, *hx('#fbf6e6')); z.add_color_stop_rgb(.55, *hx('#ece0ba')); z.add_color_stop_rgb(1, *hx('#c4b27c')); c.set_source(z); c.new_path(); c.arc(x, y, b, 0, 6.3); c.fill()
    def carrot(g, R):
        f = lambda: (c.new_path(), c.save(), c.scale(1, .82), c.arc(0, 0, R, 0, 6.3), c.restore()); shade(c, f, 4); f(); tone(c, -R, -R, R, R, (0, '#f6a04a'), (.6, '#e0701f'), (1, '#b84e10')); c.fill(); c.save(); c.scale(1, .82); c.set_source_rgba(*hx('#f7b866'), .7); c.set_line_width(R * .10); c.new_path(); c.arc(0, 0, R * .52, 0, 6.3); c.stroke(); c.restore()
    def fungus(g, R): P = around(rag(g, R, R * .62, 9, .28)); f = lambda: P(c); shade(c, f, 4, .10); f(); tone(c, -R, -R, R, R, (0, '#6e5442'), (.35, '#3a281e'), (1, '#1c120d')); c.fill(); c.set_source_rgba(*hx('#a48a70'), .5); c.set_line_width(2); c.move_to(-R * .6, -R * .1); c.curve_to(-R * .2, -R * .5, R * .2, -R * .3, R * .6, -R * .1); c.stroke()
    def green(g, L, W, lo='#4a7426', hi='#a6cc5c'): f = lambda: (c.new_path(), c.move_to(-L / 2, 0), c.curve_to(-L * .2, -W, L * .2, -W, L / 2, 0), c.curve_to(L * .2, W, -L * .2, W, -L / 2, 0)); shade(c, f, 3, .10); f(); tone(c, 0, -W * .7, 0, W * .7, (0, hi), (1, lo)); c.fill()
    def chop(g, R, body, line, skin=None):
        P = rag(g, R, R * .66, 7, .16); f = lambda: around(P)(c); shade(c, f, 6); f(); tone(c, -R, -R * .7, R, R * .7, (0, body[0]), (.55, body[1]), (1, body[2])); c.fill()
        for i in range(7): y = (i - 3) * R * .15; c.set_source_rgba(*hx(line), .40); c.set_line_width(1.6); c.move_to(-R * .55, y); c.curve_to(-R * .2, y + g.normal(0, 3), R * .2, y + g.normal(0, 3), R * .5, y + g.normal(0, 2)); c.stroke()
        if skin: c.new_path(); [(c.line_to if i else c.move_to)(*p) for i, p in enumerate(P[4:7] + P[:1])]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*hx(skin)); c.set_line_width(R * .26); c.stroke_preserve(); c.set_source_rgba(*hx('#f6e09a'), .55); c.set_line_width(R * .07); c.stroke()
    # by rows
    g = cell(0, 0, '#5c4418', 201); T = (('#7a5a1c', '#b48c34', '#dcbc62'), ('#66501c', '#a08430', '#ccb258'), ('#7c4c1e', '#b47c34', '#dcae60'), ('#4e3816', '#86642a', '#b8923e'), ('#84743a', '#bca850', '#e2d284'))
    [at(x, y, a, lambda i=i: strip(g, g.uniform(44, 92), g.uniform(15, 25), *T[i % 5])) for i, (x, y, a) in enumerate(spots(g, 190))]; c.restore()
    g = cell(1, 0, '#aeb0a8', 202); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(420):
        x, y, a = g.uniform(-40, C + 40), g.uniform(-40, C + 40), g.uniform(0, 6.283); L = g.uniform(50, 130); b = g.normal(0, .9, 2); P = [(x, y), (x + math.cos(a) * L * .33, y + math.sin(a) * L * .33), (x + math.cos(a + b[0]) * L * .66, y + math.sin(a + b[0]) * L * .66), (x + math.cos(a + b[0] + b[1] * .6) * L, y + math.sin(a + b[0] + b[1] * .6) * L)]
        for dx, dy, w, h, al in ((2.6, 3.4, 8.6, '#83867e', .38), (0, 0, 7.2, '#cfd1ca', 1.), (-.9, -1.1, 4.4, '#fcfcf8', 1.)): c.set_source_rgba(*hx(h), al); c.set_line_width(w); c.new_path(); c.move_to(P[0][0] + dx, P[0][1] + dy); c.curve_to(*[v + (dx, dy)[j % 2] for q in P[1:] for j, v in enumerate(q)]); c.stroke()
    c.restore(); g = cell(2, 0, '#6a5a2c', 203)
    for i, (x, y, a) in enumerate(spots(g, 120)): k = i % 12; at(x, y, a, lambda: floret(g, g.uniform(23, 36)) if k in (1, 4, 6, 9, 11) else carrot(g, g.uniform(15, 21)) if k in (2, 7) else fungus(g, g.uniform(17, 27)) if k in (0, 5, 8) else green(g, g.uniform(40, 62), g.uniform(10, 16)))
    c.restore(); g = cell(3, 0, '#b9b9b0', 204)
    for x, y, a in spots(g, 3000, 4):
        c.save(); c.translate(x, y); c.rotate(a)
        for dx, dy, L, W, h in ((1.4, 1.8, 6.4, 2.9, '#8f8f86'), (0, 0, 6.2, 2.7, '#dcdcd4'), (-.4, -.6, 5.0, 1.8, '#fefef9')): c.save(); c.translate(dx, dy); c.scale(L, W); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx(h)); c.fill()
        c.restore()
    c.restore(); g = cell(0, 1, '#a88a48', 205); [at(x, y, a, lambda i=i: chop(g, g.uniform(30, 46), (('#fbf2dc', '#eddcb4', '#c9a868'), ('#f6e8c4', '#e4c98c', '#b98f48'), ('#f2dcb0', '#dcb878', '#a87c40'))[i % 3], '#b08a4c', ('#e2b23c', '#d8a22e', None)[i % 3])) for i, (x, y, a) in enumerate(spots(g, 74))]; c.restore()
    g = cell(1, 1, '#4a260e', 206)
    def roll():
        L, W = g.uniform(92, 118), g.uniform(33, 40); f = lambda: (c.new_path(), c.arc(-L / 2 + W / 2, 0, W / 2, 1.571, 4.712), c.arc(L / 2 - W / 2, 0, W / 2, -1.571, 1.571), c.close_path()); shade(c, f, 7, .16); f(); tone(c, 0, -W / 2, 0, W / 2, (0, '#c98238'), (.25, '#e0a254'), (.6, '#a85c20'), (1, '#5f2e0e')); c.fill()
        for _ in range(26): x, y, r = g.uniform(-L * .44, L * .44), g.uniform(-W * .36, W * .36), g.uniform(1.6, 4.4); c.save(); c.translate(x, y); c.scale(r * 1.4, r); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx('#edc07a' if g.random() < .6 else '#6a3410'), .42); c.fill()
    [at(x, y, a, roll) for x, y, a in ((g.uniform(0, C), g.uniform(0, C), .5 + g.normal(0, .28) + 1.571 * (i % 5 == 0)) for i in range(44))]; c.restore()
    g = cell(2, 1, '#2c140a', 207); [at(x, y, a, lambda i=i: chop(g, g.uniform(26, 40), (('#a8683a', '#6a3218', '#331408'), ('#c08a5a', '#8a4a26', '#43200f'), ('#8a4c28', '#54260f', '#280f06'))[i % 3], '#2a1006', (None, '#d2a274', None, None)[i % 4])) for i, (x, y, a) in enumerate(spots(g, 84))]; c.restore()
    g = cell(3, 1, '#a89868', 208)
    def bulb():
        R = g.uniform(17, 27); P = around([(-R * 1.3, 0), (-R * .5, -R * .62), (R * .5, -R * .70), (R * .95, 0), (R * .5, R * .70), (-R * .5, R * .62)]); f = lambda: P(c); shade(c, f, 5, .11); f(); z = cairo.RadialGradient(R * .05, -R * .28, R * .1, R * .1, 0, R * 1.2); z.add_color_stop_rgb(0, *hx('#fffaf0')); z.add_color_stop_rgb(.6, *hx('#efe3c4')); z.add_color_stop_rgb(1, *hx('#bfa56c')); c.set_source(z); c.fill()
        for q in (-.35, -.12, .12, .35): c.set_source_rgba(*hx('#b99c66'), .45); c.set_line_width(1.5); c.move_to(-R * 1.1, 0); c.curve_to(-R * .3, q * R * 1.5, R * .4, q * R * 1.5, R * .85, 0); c.stroke()
    [at(x, y, a, bulb) for x, y, a in spots(g, 120)]; c.restore()
    g = cell(0, 2, '#9ccc4c', 209); tone(c, 0, C, 0, 0, (0, '#eef2cc'), (.22, '#c4de84'), (.55, '#92c442'), (1, '#74b02c')); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(90): x, y, r = g.uniform(0, C), g.uniform(0, C * .82), g.uniform(12, 40); c.save(); c.translate(x, y); c.scale(r, r * .7); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx('#d2ea8c' if i % 2 else '#5a9422'), .16); c.fill()
    for z in (-1, 1):
        for i in range(8): y = C * (1 - .08 - i * .115); c.set_source_rgba(*hx('#e6f0b8'), .85); c.set_line_width(5.6 - i * .5); c.move_to(C / 2, y); c.curve_to(C / 2 + z * 40, y - 26, C / 2 + z * 90, y - 36, C / 2 + z * 158, y - 74 + g.normal(0, 8)); c.stroke(); [(c.set_source_rgba(*hx('#dcecA4'.lower()), .55), c.set_line_width(2), c.move_to(C / 2 + z * q, y - 22 - q * .24), c.line_to(C / 2 + z * (q + 26), y - 60 - q * .3), c.stroke()) for q in (36, 72, 108)]
    c.set_source_rgb(*hx('#f2f5dc')); c.move_to(C / 2 - 13, C); c.line_to(C / 2 - 1.5, 14); c.line_to(C / 2 + 1.5, 14); c.line_to(C / 2 + 13, C); c.fill(); c.restore()
    g = cell(1, 2, '#6a3a18', 210)
    def loaf(): R = g.uniform(34, 46); P = around(rag(g, R, R * .74, 10, .05)); f = lambda: P(c); shade(c, f, 6, .14); f(); c.set_source_rgb(*hx('#8e5424')); c.fill(); c.save(); c.translate(-2, -2); c.scale(.88, .86); f(); tone(c, -R, -R, R, R, (0, '#ecc8a0'), (.6, '#d2a072'), (1, '#b07a4a')); c.fill(); c.restore(); [(c.new_path(), c.arc(g.uniform(-R * .6, R * .6), g.uniform(-R * .4, R * .4), g.uniform(1, 2.6), 0, 6.3), c.set_source_rgba(*hx('#8a5a34'), .5), c.fill()) for _ in range(14)]
    [at(x, y, a, loaf) for x, y, a in spots(g, 60)]; c.restore()
    g = cell(2, 2, '#dc9a92', 211)
    for i in range(900): x, y, r = g.uniform(0, C), g.uniform(0, C), g.uniform(1.2, 5.); c.save(); c.translate(x, y); c.rotate(g.uniform(0, 3)); c.scale(r * 1.5, r); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx(('#f4d8d0', '#c4746c', '#ecc0b8', '#d08880')[i % 4]), .55); c.fill()
    c.restore(); g = cell(3, 2, '#f1f0ea', 212)
    for i in range(4):
        x, y = (i + .5) * C / 4, C * .56 + (14 if i % 2 else -14)
        for a, L in ((.3, 34), (2.8, 36), (-.5, 24), (3.6, 26), (1.4, 22)): leaf2(c, x, y, a, L, 6.5, ('#8a9c6e', '#a0ad84')[i % 2], .92)
        for dx, dy, r, h in ((0, 0, 14, '#b4607e'), (24, 8, 8, '#c88a9c'), (-24, 6, 8, '#9c6a94'), (12, -17, 6.5, '#c88a9c')):
            for q in range(5): b = q * 1.2566 + dx; c.new_path(); c.arc(x + dx + math.cos(b) * r * .52, y + dy + math.sin(b) * r * .52, r * .50, 0, 6.3); c.set_source_rgba(*hx(h), .92); c.fill()
            c.new_path(); c.arc(x + dx, y + dy, r * .26, 0, 6.3); c.set_source_rgb(*hx('#f0dca8')); c.fill()
    c.set_source_rgba(*hx('#a86a72'), .9); c.set_line_width(5); c.move_to(0, 12); c.line_to(C, 12); c.stroke(); c.restore(); save('feast', cv2.GaussianBlur(arr(s), (0, 0), .7), 82)
def flame():
    """the flame of a thin candle and the glow round it: pale gold within, orange at its edge, a little blue at the wick"""
    H, W = 160, 96; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u = (x + .5) / W * 2 - 1; v = 1 - (y + .5) / H; t = np.clip((v - .20) / .62, 0, 1); w = .40 * np.maximum(np.sin(np.pi * t ** .58), 0) ** .8 + 1e-3; d = np.abs(u) / w; on = np.clip((1.06 - d) * 5, 0, 1) * (t > 0) * (t < 1); core = np.clip(1 - d * d, 0, 1) * np.clip(t * 4, 0, 1)
    c = lambda h: np.array(hx(h), np.float32); m = core[..., None]; a = c('#ff8a1c') * (1 - m) + c('#ffd268') * m; k = np.clip((m - .55) / .45, 0, 1); a = a * (1 - k) + c('#fff2c0') * k; b = (np.clip(1 - t / .16, 0, 1) * on)[..., None] * .55; a = a * (1 - b) + c('#5a6ad0') * b; halo = np.exp(-((u / .62) ** 2 + ((v - .47) / .30) ** 2) * 1.6) * .34; halo *= np.clip((1 - np.maximum(np.abs(u), np.abs(v * 2 - 1))) * 6, 0, 1); al = np.maximum(on * .96, halo); a = a * on[..., None] + c('#ff9a34') * (1 - on[..., None])
    save('flame13', (np.dstack([a[..., ::-1], al]) * 255).clip(0, 255).astype(np.uint8), 90)
def lace():
    """the paper lace on the round stand (two photographs of August 2013 from a metre off): in the middle a flower of eight netted petals, a ring of open work, a plain band, a broad border of open work with twelve flowers in it, its edge in scallops. The open work: cells of all shapes with a thread between them"""
    S = 1024; r = rs(31); m = S / 2; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); X, Y = (xx + .5 - m) / m, (yy + .5 - m) / m; R, Q = np.hypot(X, Y), np.arctan2(Y, X); a = np.ones((S, S), np.float32)
    def net(r0, r1, n, thread, seed, squeeze=1.):
        g = rs(seed); q, f = g.uniform(0, 2 * np.pi, n * 6), np.sqrt(g.uniform(r0 ** 2, r1 ** 2, n * 6)); P = np.stack([np.cos(q) * f, np.sin(q) * f], 1); keep = []
        for p in P:
            if len(keep) >= n: break
            if not keep or min(np.hypot(*(np.array(keep) - p).T)) > math.sqrt((r1 ** 2 - r0 ** 2) * np.pi / n) * .62: keep.append(p)
        on = (R > r0) & (R < r1); d, _ = cKDTree(np.array(keep)).query(np.stack([X[on], Y[on]], 1), k=2); h = np.zeros((S, S), np.float32); h[on] = np.clip((d[:, 1] - d[:, 0] - thread) * 260 + .5, 0, 1); edge = np.clip(np.minimum(R - r0, r1 - R) * 160, 0, 1); return h * edge
    a -= net(.735, .955, 430, .0135, 5); a -= net(.405, .600, 175, .0135, 6); a = np.clip(a, 0, 1); im = (a * 255).astype(np.uint8)
    hole = lambda x, y, A, B, t: cv2.ellipse(im, (int(round(m + x * m)), int(round(m + y * m))), (max(1, int(round(A * m))), max(1, int(round(B * m)))), math.degrees(t), 0, 360, 0, -1, cv2.LINE_AA); full = lambda x, y, q: cv2.circle(im, (int(m + x * m), int(m + y * m)), int(q * m), 255, -1, cv2.LINE_AA)
    for i in range(12):
        q = i * np.pi / 6 + .13; x, y = math.cos(q) * .845, math.sin(q) * .845; full(x, y, .092); hole(x, y, .013, .013, 0)
        for k in range(8): b = q + k * np.pi / 4; hole(x + math.cos(b) * .052, y + math.sin(b) * .052, .028, .0105, b)
    for i in range(8):
        q = i * np.pi / 4 + .2; hole(math.cos(q) * .115, math.sin(q) * .115, .070, .015, q); p = q + np.pi / 8; hole(math.cos(p) * .345, math.sin(p) * .345, .040, .017, p)
        for f in np.arange(.13, .345, .024): [hole(math.cos(q + w / f) * f, math.sin(q + w / f) * f, .0052, .0052, 0) for w in np.arange(-.052, .053, .021) if abs(w) < .056 * math.sin((f - .10) / .26 * np.pi) + .012 and (f > .20 or abs(w) > .018)]
    hole(0, 0, .034, .024, .3); al = im.astype(np.float32) / 255 * np.clip((.955 + .030 * np.abs(np.cos(Q * 15)) - R) * 200, 0, 1); o = np.zeros((S, S, 4), np.uint8); o[..., :3] = (np.array([236, 240, 241]) + (cloud(S, 9, 32) * 2.0)[..., None]).clip(0, 255); o[..., 3] = (cv2.GaussianBlur(al, (0, 0), .7) * 255).astype(np.uint8); save('doily', cv2.resize(o, (576, 576), interpolation=cv2.INTER_AREA), 74)
def tinsel():
    """a hand's breadth of tinsel after another, seen from the side: hair-thin strips of foil standing off a string both ways, each stretch of one colour or two, here and there one that has caught the light"""
    W, H = 2048, 192; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); g = rs(41); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_antialias(cairo.ANTIALIAS_GOOD)
    T = (('#3f62b4', '#b8d0ff', '#1c2f6a'), ('#6a34a8', '#d0a8ff', '#341460'), ('#8f98a8', '#ffffff', '#3c4450'), ('#2c7a44', '#a8ecb4', '#123a20'), ('#a8842a', '#fff0a8', '#54400e'), ('#a02840', '#ffa8b4', '#4e0e1c'), ('#2a80a8', '#b0ecff', '#0e3c54'), ('#7c88a4', '#f4f8ff', '#343c50')); seq = [int(v) for v in g.permutation(16) % 8]
    for i in range(9000):
        x = g.uniform(-30, W + 30); t = T[seq[int((x % W) / W * 16 + g.normal(0, .12)) % 16]]; z = 1 if i % 2 else -1; L = g.uniform(.55, 1.) * H * .49; a = g.uniform(.45, 1.45) * (1 if g.random() < .5 else -1); y = H / 2; h = t[int(g.choice(3, p=(.44, .22, .34)))]; wd = g.uniform(1.6, 3.2); q = max(0, 1 - abs(a) * .1)
        for ox in (-W, 0, W):
            if -60 < x + ox < W + 60: c.set_source_rgba(*hx(h), 1); c.set_line_width(wd); c.move_to(x + ox, y); c.line_to(x + ox + math.cos(a) * L * (1 if a > 0 else -1) * .9 * (1 if i % 4 < 2 else -1), y + z * abs(math.sin(a)) * L); c.stroke()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32).copy(); al = a[..., 3:] / 255; rgb = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0); k = cv2.blur((a[..., :3]).astype(np.float32), (9, 9)); w = cv2.blur(al, (9, 9))[..., None]; rgb = np.where(al > .02, rgb, k / np.maximum(w, 1e-3)); save('tinsel12', cv2.resize(np.dstack([rgb.clip(0, 255), al[..., 0] * 255]).astype(np.uint8), (1536, 144), interpolation=cv2.INTER_AREA), 74)
def card():
    """what hung from the great limb of the peach on a red thread: flowers of paper over a red purse with gilt scrolls, under it a red square on its point with a gilt flower (what was written on it is left out)"""
    W, H = 256, 680; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); g = rs(51); m = W / 2; c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(m - 78, 142); c.curve_to(m - 112, 190, m - 118, 330, m - 84, 372); c.curve_to(m - 40, 394, m + 40, 394, m + 84, 372); c.curve_to(m + 118, 330, m + 112, 190, m + 78, 142); c.close_path(); c.set_source_rgb(*hx('#cc2218')); c.fill_preserve(); c.set_source_rgb(*hx('#e6bc48')); c.set_line_width(9); c.stroke()
    for z in (-1, 1):
        for r, y in ((36, 236), (26, 318)): P = [(m + z * (42 + math.cos(q * 5.6) * r * (1 - q * .72)), y + math.sin(q * 5.6) * r * (1 - q * .72)) for q in np.linspace(0, 1, 26)]; c.new_path(); [(c.line_to if i else c.move_to)(*p) for i, p in enumerate(P)]; c.set_line_width(7.5); c.set_source_rgb(*hx('#f0c850')); c.stroke()
    c.move_to(m - 60, 176); c.curve_to(m - 24, 196, m + 24, 196, m + 60, 176); c.stroke()
    for i in range(17):
        x, y, r, h = m + (i % 5 - 2) * 27 + g.normal(0, 4), 146 - (i // 5) * 34 + g.normal(0, 4), g.uniform(18, 25), ('#f0b83a', '#e24a6a', '#f6e6c0', '#e8722a', '#7cba4a', '#f08aa8')[i % 6]
        for q in range(6): b = q * 1.047; c.new_path(); c.arc(x + math.cos(b) * r * .55, y + math.sin(b) * r * .55, r * .48, 0, 6.3); c.set_source_rgb(*hx(h)); c.fill()
        c.new_path(); c.arc(x, y, r * .28, 0, 6.3); c.set_source_rgb(*hx('#fff4d0' if h != '#f6e6c0' else '#e0a030')); c.fill()
    c.set_source_rgb(*hx('#c81c1c')); c.set_line_width(5); c.move_to(m, 0); c.line_to(m, 46); c.move_to(m, 386); c.line_to(m, 420); c.stroke()
    for q, h in ((118, '#e6bc48'), (108, '#d4241c')): c.new_path(); [(c.line_to if i else c.move_to)(m + dx * q, 526 + dy * q) for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0)))]; c.close_path(); c.set_source_rgb(*hx(h)); c.fill()
    for q in range(6): b = q * 1.047 + .5; c.new_path(); c.arc(m + math.cos(b) * 30, 526 + math.sin(b) * 30, 21, 0, 6.3); c.set_source_rgb(*hx('#f0c850')); c.fill()
    c.new_path(); c.arc(m, 526, 13, 0, 6.3); c.set_source_rgb(*hx('#c81c1c')); c.fill(); c.set_source_rgb(*hx('#c81c1c')); c.set_line_width(5); c.move_to(m, 642); c.line_to(m, H); c.stroke()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).copy(); al = a[..., 3:].astype(np.float32) / 255; a[..., :3] = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), np.array([28, 28, 200])).clip(0, 255).astype(np.uint8); save('tetcard12', a, 90)
def limewash():
    """the plaster of the yard's walls as three photographs of 5/2/2019 show it: cream limewash over a trowelled coat, its ridges, a few grey runs, no more. One picture is 2.6 m"""
    S = 1024; a = np.ones((S, S, 3), np.float32) * np.array(hx('#e6e0d2'), np.float32)[::-1] * 255; g = rs(61); r = np.zeros((S, S), np.float32)
    for i in range(230):                                                               # strokes of the trowel: a faint ridge along one side of each
        x, y, t, L, q = g.uniform(0, S), g.uniform(0, S), g.normal(.35, .5), g.uniform(60, 190), g.uniform(-.004, .004); P = [(x + math.cos(t) * u - math.sin(t) * u * u * q, y + math.sin(t) * u + math.cos(t) * u * u * q) for u in np.linspace(0, L, 14)]
        for ox in (-S, 0, S):
            for oy in (-S, 0, S): cv2.polylines(r, [np.round(np.array(P) + (ox, oy)).astype(np.int32).reshape(-1, 1, 2)], False, float(g.uniform(.4, 1.)), 2, cv2.LINE_AA)
    r = soft(r, 1.6); r = r - np.roll(r, (3, 2), (0, 1)); a += (r / max(r.std(), 1e-6) * 2.6)[..., None]; a += (cloud(S, 90, 62) * 2.6 + cloud(S, 26, 63) * 1.8 + cloud(S, 2., 64) * 1.7)[..., None]
    n = soft(rs(65).normal(0, 1, (S, S)).astype(np.float32), 3.); n = np.stack([np.roll(n, k, 0) for k in range(0, 260, 3)]).mean(0); n = n / n.std(); w = (np.clip((n - 1.25) / 1.6, 0, 1) * .30)[..., None]; a = a * (1 - w) + np.array(hx('#a7a59a'), np.float32)[::-1] * 255 * w; save('yardlime', a.clip(0, 255).astype(np.uint8), 82)
def bench09():
    """the wall behind the carved bench on 14 February 2009: brown and yellow blooms of damp, thick to the height of its arms, thinning out to the level of its frets"""
    W, H = 1536, 512; n = lambda z, q, s=1.: cloud(W, z, q)[:H, :W]; y = np.linspace(1, 0, H)[:, None]; k = np.clip(1.25 - y * 1.5, 0, 1); a = np.zeros((H, W, 3), np.float32); c = lambda h: np.array(hx(h), np.float32)[::-1] * 255; a[:] = c('#a08a58'); m = np.clip((n(30, 72) + .4) / 1.6, 0, 1)[..., None]; a = a * (1 - m) + c('#7d6f4c') * m; m = np.clip((n(12, 73) - .5) / 1.2, 0, 1)[..., None]; a = a * (1 - m) + c('#6a6656') * m
    al = np.clip((n(22, 74) * .55 + n(7, 75) * .45 + n(2.4, 76) * .30 + (k - .62) * 2.6) / 1.7, 0, 1) * k * .72; al = al * np.clip(np.minimum(np.arange(W), W - 1 - np.arange(W)) / 90., 0, 1)[None]; save('damp09', cv2.resize(np.dstack([a.clip(0, 255), al * 255]).astype(np.uint8), (768, 256), interpolation=cv2.INTER_AREA), 78)
def apron():
    """a fifth of the carved stand's apron (two photographs of August 2013): a coin with a hollow star in it between two leaves, all pierced; upright mouldings at its ends, its lower edge hung in a bow with a curl cut out at either side"""
    W, H = 640, 288; s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_source_rgba(1, 1, 1, 1); m = W / 2
    c.move_to(0, 0); c.line_to(W, 0); c.line_to(W, H * .70); c.curve_to(W * .955, H * .70, W * .93, H * .76, W * .90, H * .84); c.curve_to(W * .78, H * .99, W * .62, H * .995, m, H * .995); c.curve_to(W * .38, H * .995, W * .22, H * .99, W * .10, H * .84); c.curve_to(W * .07, H * .76, W * .045, H * .70, 0, H * .70); c.close_path(); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR)
    cy = H * .36; R = H * .235
    for i in range(4):                                                                # between the hollow star and its ring
        a = i * np.pi / 2; c.new_path(); c.arc(m, cy, R * .78, a + .20, a + np.pi / 2 - .20); q = [(m + math.cos(a + np.pi / 2 - .20) * R * .78, cy + math.sin(a + np.pi / 2 - .20) * R * .78), (m + math.cos(a + np.pi / 4) * R * .30, cy + math.sin(a + np.pi / 4) * R * .30), (m + math.cos(a + .20) * R * .78, cy + math.sin(a + .20) * R * .78)]; c.curve_to(m + math.cos(a + 1.05) * R * .52, cy + math.sin(a + 1.05) * R * .52, *q[1], *q[1]); c.curve_to(*q[1], m + math.cos(a + .52) * R * .52, cy + math.sin(a + .52) * R * .52, *q[2]); c.close_path(); c.fill()
    c.new_path(); c.arc(m, cy, R * .17, 0, 6.3); c.fill()
    for z in (-1, 1):                                                                 # the two leaves
        c.new_path(); c.move_to(m + z * W * .115, H * .22); c.curve_to(m + z * W * .17, H * .13, m + z * W * .25, H * .11, m + z * W * .325, H * .14); c.curve_to(m + z * W * .30, H * .30, m + z * W * .24, H * .46, m + z * W * .150, H * .52); c.curve_to(m + z * W * .165, H * .40, m + z * W * .15, H * .30, m + z * W * .115, H * .22); c.close_path(); c.fill()
        c.new_path(); c.save(); c.translate(m + z * W * .455, H * .60); c.scale(W * .030, H * .085); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    s.flush(); al = np.ndarray((H, s.get_stride()), np.uint8, bytearray(s.get_data()))[:, :W].astype(np.float32) / 255; d = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5); h = np.minimum(d, 13.) ** .6
    q = np.zeros((H, W), np.float32); [cv2.ellipse(q, (int(m), int(cy)), (int(R * f), int(R * f)), 0, 0, 360, 1., 6, cv2.LINE_AA) for f in (1.0,)]; [cv2.line(q, (int(W * x), 0), (int(W * (x + e)), int(H * .80)), 1., 5, cv2.LINE_AA) for x, e in ((.155, .015), (.845, -.015))]; h = h - cv2.GaussianBlur(q, (0, 0), 1.6) * 2.2 + cv2.GaussianBlur(cloud(W, 5, 81)[:H, :W], (0, 0), 1.) * .12
    gy, gx = np.gradient(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.3)); l = np.clip(.78 + gx * .55 + gy * .95, .30, 1.55); w = np.array(cv2.resize(cv2.imread(f'{OUT}/sofa.webp'), (W, W // 2))[:H], np.float32); save('apron13', np.dstack([(w * l[..., None]).clip(0, 255), al * 255]).astype(np.uint8), 82)
def carving():
    """the carving on the great mirror's head, from its heights (crest.py): dark lacquered wood, light where it swells, dark in its grooves"""
    import crest; h, on = crest.heights(1260); H, W = h.shape; q = cv2.GaussianBlur((h * 2000).astype(np.float32), (0, 0), 1.2); gy, gx = np.gradient(q); deep = np.clip((cv2.GaussianBlur(q, (0, 0), 9.) - q) / 14., -.25, .6); l = np.clip(.74 + gx * .22 + gy * .42 - deep, .16, 1.75); w = np.tile(cv2.resize(cv2.imread(f'{OUT}/sofa.webp'), (W, W // 2)), (1, 1, 1))[:H].astype(np.float32); g = np.clip((gy * .75 + gx * .4 - .62) * 2.2, 0, 1)[..., None] * 90; al = cv2.GaussianBlur(on, (0, 0), .8)
    save('crest12', np.dstack([(w * l[..., None] + g).clip(0, 255), al * 255]).astype(np.uint8), 82)
def cabinet_():
    """the carved front of the great black cabinet, from its heights (cabinet.py): black lacquer with brown under it, its ridges shining grey in the flash"""
    import cabinet; h = cabinet.heights(); H, W = h.shape; q = cv2.GaussianBlur((h * 1000).astype(np.float32), (0, 0), .9); gy, gx = np.gradient(q); deep = np.clip((cv2.GaussianBlur(q, (0, 0), 6.) - q) / 3.2, -.3, .8); l = np.clip(.95 + gx * .50 + gy * .95 - deep * .75, .10, 2.4); nz = 1 / np.sqrt(1 + gx * gx * 2 + (gy - .35) ** 2 * 2); g = np.clip(nz - .80, 0, 1)[..., None] * np.clip(q, 0, 4)[..., None] * 60
    w = np.tile(cv2.resize(cv2.imread(f'{OUT}/sofa.webp'), (512, 512)), (H // 512 + 1, W // 512 + 1, 1))[:H, :W].astype(np.float32); w = w / w.mean((0, 1)) * np.array([25, 26, 34.]); a = w * l[..., None] + g * np.array([1.04, 1., .98]); save('cabinet02', a.clip(0, 255).astype(np.uint8), 80)
ALL = dict(cabinet02=cabinet_, feast=feast, flame13=flame, doily=lace, tinsel12=tinsel, tetcard12=card, yardlime=limewash, damp09=bench09, apron13=apron, crest12=carving)
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]
