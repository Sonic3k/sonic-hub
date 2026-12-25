"""python3 pics_more.py [name …] : the second set of pictures for phố Cầu Gỗ, drawn after the family's photographs of the very things (never cut from them): the iron of the doors, the rail and
the windows, the stone floor of the nineties, the sofa's stitching, frets, calendars, rough walls. pics.py has the first set and the brushes used here"""
import sys; from pics import *
rs = lambda n: np.random.default_rng(n)
def spiral(c, x, y, r, a0, turns, s=1, inner=.12):
    """a curl that runs inward from the angle a0 at radius r; s: which way round. Gives back where it begins"""
    t = np.linspace(0, turns, int(34 * turns)); q = r * (1 - (1 - inner) * (t / turns) ** .8); P = [(x + math.cos(a0 + s * u * 2 * math.pi) * k, y + math.sin(a0 + s * u * 2 * math.pi) * k) for u, k in zip(t, q)]; [c.line_to(*p) for p in P]; return P[0]
def iron(name, w, h, col, draw, lw, q=90): s, c = surf(w, h); c.set_source_rgb(*hx(col)); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); draw(c, w, h); save(name, arr(s, True), q)
# ── the doors: within thin bars a star with hollow sides, above and below it a ring that opens into two horns, a small heart in the ring ──
def lyre(c, m, y, w, up):
    """the ring with its horns; y: the ring's far end, up: -1 the horns point up from it"""
    k = w * .285
    for s in (-1, 1):
        c.move_to(m, y); c.curve_to(m + s * k * .62, y, m + s * k * 1.02, y + up * k * .42, m + s * k * 1.0, y + up * k * .95); c.curve_to(m + s * k * .98, y + up * k * 1.55, m + s * k * .52, y + up * k * 1.55, m + s * k * .50, y + up * k * 1.98); c.curve_to(m + s * k * .50, y + up * k * 2.35, m + s * k * .82, y + up * k * 2.52, m + s * k * 1.02, y + up * k * 2.38); c.curve_to(m + s * k * 1.24, y + up * k * 2.2, m + s * k * 1.10, y + up * k * 1.92, m + s * k * .92, y + up * k * 2.02); c.stroke()
        c.move_to(m, y + up * k * 1.05); c.curve_to(m + s * k * .10, y + up * k * 1.42, m + s * k * .62, y + up * k * 1.62, m + s * k * .60, y + up * k * 1.22); c.curve_to(m + s * k * .56, y + up * k * .98, m + s * k * .30, y + up * k * 1.05, m + s * k * .34, y + up * k * 1.22); c.stroke()
    c.save(); c.translate(m, y + up * k * .86); c.scale(1, 1.9); c.arc(0, 0, w * .020, 0, 7); c.restore(); c.fill()
def doorscroll2(c, w, h):
    m = w / 2; a = w * .37; c.rectangle(3, 3, w - 6, h - 6); c.stroke()
    for x in (m - a, m + a): c.move_to(x, 0); c.line_to(x, h); c.stroke()
    for p, q in ((0, .115), (.245, .755), (.885, 1)): c.move_to(m, h * p); c.line_to(m, h * q); c.stroke()
    y, d = h * .5, h * .145; P = [(m, y - d), (m + a, y), (m, y + d), (m - a, y)]; c.move_to(*P[0])
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]): c.curve_to(m + (x0 - m) * .30 + (x1 - m) * .16, y + (y0 - y) * .30 + (y1 - y) * .16, m + (x1 - m) * .30 + (x0 - m) * .16, y + (y1 - y) * .30 + (y0 - y) * .16, x1, y1)
    c.stroke(); c.move_to(0, y); c.line_to(w, y); c.stroke()
    lyre(c, m, h * .945, w, -1); lyre(c, m, h * .055, w, 1)
def transom2(c, w, h):
    m = w / 2; c.rectangle(3, 3, w - 6, h - 6); c.stroke()
    for x in (m - w * .035, m + w * .035): c.move_to(x, 0); c.line_to(x, h * .40); c.move_to(x, h * .60); c.line_to(x, h); c.stroke()
    c.arc(m, h * .5, h * .085, 0, 7); c.stroke()
    for s in (-1, 1):
        q = m + s * w * .255
        c.move_to(m + s * w * .035, h); c.curve_to(m + s * w * .06, h * .55, q - s * w * .10, h * .12, q, 3); c.curve_to(q + s * w * .12, h * .14, m + s * w * .47, h * .50, m + s * w * .485, h); c.stroke(); c.move_to(q, 0); c.line_to(q, h * .72); c.stroke()
        for z in (-1, 1): c.move_to(q, h * .74); c.curve_to(q + z * w * .035, h * .60, q + z * w * .125, h * .56, q + z * w * .115, h * .36); c.curve_to(q + z * w * .105, h * .20, q + z * w * .030, h * .22, q + z * w * .035, h * .36); c.curve_to(q + z * w * .040, h * .46, q + z * w * .080, h * .44, q + z * w * .072, h * .36); c.stroke()
def baluster(c, w, h, flip):
    """one upright of the stair's rail: a lozenge on one half of it, two pairs of curls on the other"""
    m = w / 2; f = (lambda v: 1 - v) if flip else (lambda v: v); c.move_to(m, 0); c.line_to(m, h); c.stroke(); a, b, d = f(.07) * h, f(.27) * h, f(.47) * h; c.move_to(m, a); c.line_to(m + w * .17, b); c.line_to(m, d); c.line_to(m - w * .17, b); c.close_path(); c.stroke(); q = -1 if flip else 1
    for s in (-1, 1):
        for y0, y1 in ((.50, .705), (.735, .94)):
            u, v = f(y0) * h, f(y1) * h; r = w * .125
            for y, g in ((u, 1), (v, -1)): spiral_(c, m + s * (w * .10 + r), y + q * g * r * .95, r, s, q * g)
            c.move_to(m + s * w * .10, u + q * r * .95); c.curve_to(m + s * w * .02, u + q * (abs(v - u) * .35), m + s * w * .02, v - q * (abs(v - u) * .35), m + s * w * .10, v - q * r * .95); c.stroke()
def spiral_(c, x, y, r, s, g):
    a0 = math.pi if s > 0 else 0; c.new_path(); spiral(c, x, y, r, a0, 1.15, s * g, .30); c.stroke()
def grille2(c, w, h):
    """the window's iron: upright and level bars, in every other field a square with round corners about a ring"""
    nx, ny = 13, 7; ax, ay = w / nx, h / ny; F = [(i, j) for i in range(1, nx - 1, 4) for j in (0, 4)] + [(i, 2) for i in (3, 7)]; hole = [(i * ax - ax * .02, j * ay + ay * .10, (i + 2) * ax + ax * .02, (j + 2) * ay - ay * .10 + (0)) for i, j in F]
    def bar(x0, y0, x1, y1):
        n = 60; on = False
        for t in np.linspace(0, 1, n):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; inn = any(a < x < b_ and p < y < q for a, p, b_, q in hole)
            if inn: on = False; continue
            (c.line_to if on else c.move_to)(x, y); on = True
        c.stroke()
    for i in range(nx + 1): x = min(max(i * ax, 3), w - 3); bar(x, 0, x, h)
    for j in range(0, ny + 1): y = min(max(j * ay, 3), h - 3); bar(0, y, w, y)
    for a, p, b_, q in hole:
        r = (b_ - a) * .24; c.new_path(); c.arc(b_ - r, p + r, r, -math.pi / 2, 0); c.arc(b_ - r, q - r, r, 0, math.pi / 2); c.arc(a + r, q - r, r, math.pi / 2, math.pi); c.arc(a + r, p + r, r, math.pi, math.pi * 1.5); c.close_path(); c.stroke(); x, y = (a + b_) / 2, (p + q) / 2; k = (b_ - a) * .17; c.arc(x, y, k, 0, 7); c.stroke()
        for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)): c.move_to(x + u * k, y + v * k); c.line_to(x + u * (b_ - a) / 2, y + v * (q - p) / 2); c.stroke()
def ventiron(c, w, h):                                                                   # the small opening behind the stair: two bows and four curls lying on their side
    m = w / 2; c.rectangle(4, 4, w - 8, h - 8); c.stroke(); c.move_to(0, h / 2); c.line_to(w, h / 2); c.stroke()
    for s in (-1, 1):
        for z in (-1, 1): c.move_to(m + s * w * .02, h / 2); c.curve_to(m + s * w * .06, h / 2 + z * h * .42, m + s * w * .20, h / 2 + z * h * .44, m + s * w * .23, h / 2 + z * h * .20); c.curve_to(m + s * w * .24, h / 2 + z * h * .06, m + s * w * .17, h / 2 + z * h * .10, m + s * w * .18, h / 2 + z * h * .22); c.stroke(); c.move_to(m + s * w * .47, h / 2 + z * h * .40); c.curve_to(m + s * w * .36, h / 2 + z * h * .44, m + s * w * .28, h / 2 + z * h * .30, m + s * w * .31, h / 2 + z * h * .14); c.stroke()
    for x in np.linspace(w * .06, w * .94, 9): c.move_to(x, h * .04); c.line_to(x, h * .96)
    c.set_line_width(2.2); c.stroke()
def fret2(c, w, h):
    """the long-life sign cut out of a board, in a ring, key frets in the corners"""
    m, n = w / 2, h / 2; c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_MITER); L = c.get_line_width(); c.rectangle(L * .4, L * .4, w - L * .8, h - L * .8); c.stroke(); R = w * .385; c.arc(m, n, R, 0, 7); c.stroke(); b = R / 4.1; line = lambda *P: (c.move_to(*P[0]), [c.line_to(*p) for p in P[1:]], c.stroke())
    line((m, n - R), (m, n + R))
    for y, k in ((-2.9, .60), (-1.75, .92), (-.6, .55), (.6, .55), (1.75, .92), (2.9, .60)): line((m - R * k * .98, n + y * b), (m + R * k * .98, n + y * b))
    for s in (-1, 1): line((m + s * R * .55, n - .6 * b), (m + s * R * .55, n + .6 * b)); line((m + s * R * .92, n - 1.75 * b), (m + s * R * .92, n - .5 * b), (m + s * R * .74, n - .5 * b)); line((m + s * R * .92, n + 1.75 * b), (m + s * R * .92, n + .5 * b), (m + s * R * .74, n + .5 * b)); line((m + s * R, n), (m + s * w * .5, n)); line((m, n + s * R), (m, n + s * h * .5))
    for sx in (-1, 1):
        for sy in (-1, 1): u, v = m + sx * w * .47, n + sy * h * .47; q = w * .15; line((u, v - sy * q * 1.35), (u - sx * q * .62, v - sy * q * 1.35), (u - sx * q * .62, v - sy * q * .62), (u - sx * q * 1.35, v - sy * q * .62), (u - sx * q * 1.35, v))
def keyfrieze(c, w, h):
    """the openwork that hangs under the top of the black cabinet: square hooks, a scroll in the middle of every field"""
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_MITER); n = 5; a = w / n; L = c.get_line_width(); c.move_to(0, L / 2); c.line_to(w, L / 2); c.stroke()
    for i in range(n):
        x = i * a; m = x + a / 2
        for s in (-1, 1):
            P = [(m + s * a * .5, 0), (m + s * a * .5, h * .92), (m + s * a * .36, h * .92), (m + s * a * .36, h * .30), (m + s * a * .22, h * .30), (m + s * a * .22, h * .66), (m + s * a * .29, h * .66), (m + s * a * .29, h * .48)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke(); c.move_to(m + s * a * .22, h * .30); c.line_to(m + s * a * .08, h * .30); c.line_to(m + s * a * .08, 0); c.stroke()
        c.arc(m, h * .52, a * .085, 0, 7); c.stroke(); c.move_to(m, h * .30); c.line_to(m, h * .38); c.stroke(); c.move_to(m - a * .22, h * .52); c.line_to(m - a * .085, h * .52); c.move_to(m + a * .085, h * .52); c.line_to(m + a * .22, h * .52); c.stroke()
def bracket(c, w, h):
    """a carved corner: leaves that curl down from the top into the open field"""
    c.move_to(0, 4); c.line_to(w, 4); c.stroke()
    for s, x0 in ((1, 4), (-1, w - 4)): c.move_to(x0, 0); c.line_to(x0, h * .96); c.stroke(); c.move_to(x0, h * .93); c.curve_to(x0 + s * w * .10, h * .86, x0 + s * w * .03, h * .62, x0 + s * w * .12, h * .55); c.curve_to(x0 + s * w * .22, h * .48, x0 + s * w * .14, h * .30, x0 + s * w * .24, h * .27); c.curve_to(x0 + s * w * .36, h * .24, x0 + s * w * .34, h * .08, x0 + s * w * .47, h * .06); c.stroke(); [(c.new_path(), spiral(c, x0 + s * w * u, h * v, w * r, 0, 1.2, s, .25), c.stroke()) for u, v, r in ((.075, .40, .050), (.17, .165, .060), (.285, .115, .040))]
# ── stone, plaster ──
def stonefloor():
    """grey sawn stone in squares of thirty centimetres, worn, with pale veins: four by four on a picture"""
    S = 1024; n = 4; q = S // n; r = rs(12); a = np.zeros((S, S, 3), np.float32); big = [cloud(S, s, 30 + i) for i, s in enumerate((44, 12, 3.2, 1.1))]
    for i in range(n):
        for j in range(n):
            y, x = r.integers(0, S - q, 2); d = r.uniform(-.9, .9); yy, xx = np.mgrid[0:q, 0:q] / q; t = r.uniform(0, 3.1); u = np.cos(t) * xx + np.sin(t) * yy; g = sum(k * b[y:y + q, x:x + q] for k, b in zip((.75, .55, .30, .22), big)); v = np.abs(np.sin(u * r.uniform(5, 9) + g * 1.3 + d * 3)); vein = np.clip(1 - v / .13, 0, 1) * r.uniform(.3, 1.); base = np.array([108, 109, 103], np.float32) + d * 9; a[i * q:(i + 1) * q, j * q:(j + 1) * q] = base + g[..., None] * [6.5, 6.5, 6] + vein[..., None] * [34, 35, 33]
    J = np.zeros((S, S), np.float32)
    for i in range(n + 1): [cv2.line(J, p, p2, 1, 2, cv2.LINE_AA) for p, p2 in (((0, i * q), (S, i * q)), ((i * q, 0), (i * q, S)))]
    a = a * (1 - .62 * J[..., None]); a = a * (1 - .10 * np.clip(cloud(S, 70, 41), -1, 1.6)[..., None]); save('stonefloor', a.clip(0, 255).astype(np.uint8), 84)
def mould():
    """the strip of wall under the garden, 2004-2009: cream lime with clouds of brown and grey where the damp climbed, bare in places down to the render"""
    W, H = 1536, 224; n = lambda s, k: cloud(1536, s, k)[:H]; y = np.linspace(1, 0, H)[:, None]; a = np.full((H, W, 3), (184, 206, 214), np.float32) + n(40, 1)[..., None] * [9, 8, 7]; w1 = np.clip(n(30, 2) * .42 + n(10, 3) * .32 + (.62 - y) * .7 - .10, 0, 1)[..., None]; a = a * (1 - w1 * .55) + np.array([104, 132, 150.]) * w1 * .55
    w2 = np.clip((n(15, 4) * .8 + n(4, 5) * .45 - 1.15) * 2.4, 0, 1)[..., None]; a = a * (1 - w2 * .85) + (np.array([138, 148, 152.]) + n(2, 6)[..., None] * 12) * w2 * .85; w3 = np.clip((n(9, 7) * .9 + n(2.6, 8) * .5 - 1.45 + (.30 - y) * .9) * 1.8, 0, 1)[..., None]; a = a * (1 - w3 * .55) + np.array([84, 100, 114.]) * w3 * .55; a += n(1.1, 9)[..., None] * 4
    save('mould', cv2.GaussianBlur(a, (0, 0), .8).clip(0, 255).astype(np.uint8), 84)
def doily(c, w, h):
    """the round lace on the small table: rings of loops and petals"""
    m = w / 2; c.set_source_rgba(1, 1, 1, .93); c.arc(m, m, m * .30, 0, 7); c.fill(); c.set_source_rgba(1, 1, 1, .97)
    for r, n, q in ((.36, 12, .078), (.50, 18, .080), (.645, 24, .078), (.79, 30, .076), (.915, 38, .066)):
        for i in range(n): a = i / n * 6.2832; c.save(); c.translate(m + math.cos(a) * m * r, m + math.sin(a) * m * r); c.rotate(a); c.scale(1.25, .82); c.new_path(); c.arc(0, 0, m * q, 0, 7); c.restore(); c.set_line_width(w * .0085); c.stroke()
        c.new_path(); c.arc(m, m, m * (r + q * 1.05), 0, 7); c.set_line_width(w * .006); c.stroke()
    for i in range(24): a = i / 24 * 6.2832; c.move_to(m + math.cos(a) * m * .30, m + math.sin(a) * m * .30); c.line_to(m + math.cos(a) * m * .86, m + math.sin(a) * m * .86); c.set_line_width(w * .004); c.stroke()
def roughcast():
    """the walls of the yard: cement thrown on and painted cream, sagging in folds, streaked where rain runs; and its bumps"""
    S = 1024; hgt = cloud(S, 34, 51) * .55 + cloud(S, 9, 52) * .8 + cloud(S, 3.6, 53) * .75 + cloud(S, 1.5, 54) * .45; st_ = soft(np.random.default_rng(55).normal(0, 1, (S, S)).astype(np.float32), 6); st_ = cv2.blur(np.pad(st_, 101, mode='wrap'), (9, 201))[101:-101, 101:-101]; st_ /= st_.std(); a = np.full((S, S, 3), 232, np.float32) + hgt[..., None] * 4.2 + np.minimum(st_, 0)[..., None] * [5, 6, 7]; w = np.clip(cloud(S, 24, 56) * .6 + cloud(S, 6, 57) * .4 - .9, 0, 1)[..., None]; a = a * (1 - w * .20) + np.array([150, 160, 162.]) * w * .20
    save('roughcast', a.clip(0, 255).astype(np.uint8), 82); g = soft(hgt, .8) * 2.4; dx, dy = np.roll(g, -1, 1) - np.roll(g, 1, 1), np.roll(g, -1, 0) - np.roll(g, 1, 0); N = np.dstack([-dx, dy, np.full_like(g, 2.2)]); N /= np.linalg.norm(N, axis=2, keepdims=True); save('roughcast_n', ((N[..., ::-1] * .5 + .5) * 255).clip(0, 255).astype(np.uint8), 84)
def onyx():
    S = 768; a = np.full((S, S, 3), (178, 214, 220), np.float32); q = cloud(S, 34, 61) * .7 + cloud(S, 12, 62) * .45; v = np.clip(1 - np.abs(np.sin(q * 2.1)) / .22, 0, 1)[..., None]; g = np.clip(cloud(S, 26, 63), 0, 1.6)[..., None]; a = a * (1 - v * .42) + np.array([92, 142, 158.]) * v * .42; a = a * (1 - g * .20) + np.array([150, 190, 172.]) * g * .20; save('onyx', (a + cloud(S, 1.6, 64)[..., None] * 2).clip(0, 255).astype(np.uint8), 84)
def speckled():
    S = 512; r = rs(3); a = np.full((S, S, 3), (186, 200, 206), np.float32) + cloud(S, 5, 71)[..., None] * 6
    for col, n, z in (((120, 134, 146), 5200, 2), ((222, 230, 232), 4200, 2), ((70, 78, 86), 2600, 1), ((150, 166, 184), 2600, 3)):
        for x, y in r.integers(0, S, (n, 2)): cv2.circle(a, (int(x), int(y)), int(r.integers(1, z + 1)), col, -1)
    save('speckled', cv2.GaussianBlur(a, (0, 0), .6).clip(0, 255).astype(np.uint8), 82)
def bigtile():
    """the kitchen's white tiles, forty by thirty"""
    W, H = 960, 720; a = np.full((H, W, 3), 236, np.float32) + cloud(960, 40, 81)[:H, :W, None] * 1.6; r = rs(9)
    for i in range(3):
        for j in range(3): a[i * 240:(i + 1) * 240, j * 320:(j + 1) * 320] += r.normal(0, 1.6)
    J = np.zeros((H, W), np.float32); [cv2.line(J, (0, i * 240), (W, i * 240), 1, 3, cv2.LINE_AA) for i in range(4)]; [cv2.line(J, (i * 320, 0), (i * 320, H), 1, 3, cv2.LINE_AA) for i in range(4)]; J = cv2.GaussianBlur(J, (0, 0), .8)[..., None]; save('bigtile', (a * (1 - J) + np.array([196, 200, 200.]) * J).clip(0, 255).astype(np.uint8), 84)
def pumice():
    """the stone of the little mountain: full of holes"""
    S = 512; r = rs(5); g = cloud(S, 14, 91) * .8 + cloud(S, 4, 92) * .6; a = np.full((S, S, 3), (112, 124, 134), np.float32) + g[..., None] * 16; m = np.zeros((S, S), np.float32)
    for k, n in ((9, 90), (5, 420), (2, 1500)):
        for x, y in r.integers(0, S, (n, 2)): cv2.ellipse(m, (int(x), int(y)), (int(r.integers(k // 2 + 1, k + 1)), int(r.integers(k // 2 + 1, k + 1))), int(r.integers(0, 180)), 0, 360, float(r.uniform(.4, 1)), -1)
    m = cv2.GaussianBlur(m, (0, 0), 1.0)[..., None]; hi = np.roll(m, (-2, -2), (0, 1)); a = a * (1 - .72 * m) + np.clip(hi - m, 0, 1) * 44; save('pumice', a.clip(0, 255).astype(np.uint8), 82)
# ── cloth, clay ──
def sofaback():
    """the dark cloth of the big sofa, one seat wide: its pebbled weave, the double seam that runs down like a U, the cloth puffed out between"""
    S = 512; p = cloud(S, 2.6, 101) * .8 + cloud(S, 1.2, 102) * .5; plain = lambda k: np.full((S, S, 3), (66, 57, 44), np.float32) + p[..., None] * [10, 8.5, 7] + cloud(S, 40, k)[..., None] * 3; a = plain(103); y = np.linspace(0, 1, S)[:, None, None]; yy, xx = np.mgrid[0:S, 0:S] / S
    def seam(q, low):
        t = np.linspace(0, 1, 240); u = (t - .30) / .40; X = np.where(t < .30, q + .035 * np.sin(np.clip(t / .30, 0, 1) * 1.57), np.where(t > .70, 1 - q - .035 * np.sin(np.clip((1 - t) / .30, 0, 1) * 1.57), .5 - (.5 - q - .035) * np.cos(np.clip(u, 0, 1) * np.pi))); Y = np.where(t < .30, t / .30 * .56, np.where(t > .70, (1 - t) / .30 * .56, .56 + low * np.sin(np.clip(u, 0, 1) * np.pi))); return (np.stack([X, Y], 1) * S).round().astype(np.int32)
    for q, low in ((.145, .25), (.200, .185)):
        P = seam(q, low); m = np.zeros((S, S), np.float32); cv2.polylines(m, [P], False, 1., 4, cv2.LINE_AA); w = np.zeros((S, S), np.float32); cv2.polylines(w, [P], False, 1., 16, cv2.LINE_AA); w = cv2.GaussianBlur(w, (0, 0), 9); up = cv2.GaussianBlur(np.roll(m, 6, 0), (0, 0), 3.0); a = a * (1 - .42 * w[..., None]) * (1 - .62 * m[..., None]) + up[..., None] * np.array([30, 27, 22.])
    a += (np.exp(-((xx - .5) / .22) ** 2 - ((yy - .30) / .34) ** 2) * 11)[..., None] * [1., .9, .75]
    save('sofaback', a.clip(0, 255).astype(np.uint8), 86); save('sofacloth', plain(104).clip(0, 255).astype(np.uint8), 84)
def crackle():
    """the pale yellow vase: brown lines run over it like cracks in mud, a few violet flowers"""
    W, H = 1024, 512; r = rs(7); P = np.stack([r.uniform(0, W, 74), r.uniform(0, H, 74)], 1); Q = np.concatenate([P, P + [W, 0], P - [W, 0]]); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); xx = xx + cloud(1024, 9, 111)[:H] * 3; d = np.sort(np.stack([np.hypot(xx - x, yy - y) for x, y in Q]), 0)[:2]; e = np.clip(1 - (d[1] - d[0]) / 5.5, 0, 1)[..., None]; a = np.full((H, W, 3), (128, 196, 226), np.float32) + cloud(1024, 40, 112)[:H, :, None] * 6; a = a * (1 - e * .72) + np.array([44, 74, 104.]) * e * .72
    for i in range(9):
        x, y = r.uniform(0, W), r.uniform(H * .2, H * .8)
        for k in range(5): t = k * 1.257 + i; cv2.ellipse(a, (int(x + math.cos(t) * 22), int(y + math.sin(t) * 22)), (19, 13), math.degrees(t), 0, 360, (196, 168, 190), -1, cv2.LINE_AA)
        cv2.circle(a, (int(x), int(y)), 8, (110, 170, 214), -1, cv2.LINE_AA)
    save('crackle', cv2.GaussianBlur(a, (0, 0), .8).clip(0, 255).astype(np.uint8), 84)
def bluewhite():
    """blue on white: clouds, a pair of birds' worth of brushwork, a band of waves at the foot"""
    s, c = surf(1024, 512, '#dfe5e6'); r = rs(9); B = hx('#2f4f8f')
    for i in range(46):
        x, y = r.uniform(0, 1024), r.uniform(60, 400)
        for ox in (-1024, 0, 1024): c.set_source_rgba(*B, r.uniform(.35, .85)); c.set_line_width(r.uniform(2, 6)); c.new_path(); spiral(c, x + ox, y, r.uniform(12, 40), r.uniform(0, 6), 1.1, 1 if i % 2 else -1, .2); c.stroke()
    for y, h_ in ((10, 26), (470, 34)): c.set_source_rgba(*B, .85); c.rectangle(0, y, 1024, h_ * .3); c.fill(); [(c.arc(x, y + h_, h_ * .6, math.pi, 0), c.set_line_width(4), c.stroke()) for x in range(16, 1024, 32)]
    save('bluewhite', cv2.GaussianBlur(arr(s), (0, 0), .9), 82)
# ── sheets on the walls ──
def write(c, t, x, y, size, col, bold=False, mid=True, face='DejaVu Sans'):
    """figures of a calendar (no words: whose it was is nobody's business)"""
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); e = c.text_extents(t); w = e[2] if isinstance(e, tuple) else e.width; c.set_source_rgb(*hx(col)); c.move_to(x - (w / 2 if mid else 0), y); c.show_text(t)
def grid(c, x, y, w, h, first=0, days=31, col='#3a3c44', small=True):
    """a month: its days in weeks, Sundays in red, the moon's day in small under each"""
    for d in range(days): i, j = (first + d) % 7, (first + d) // 7; px, py = x + w * (i + .5) / 7, y + h * (j + .55) / 6; write(c, str(d + 1), px, py, h * .105, '#c4342c' if i == 6 else col, True); small and write(c, str((d + 17) % 30 + 1), px + w * .040, py + h * .055, h * .048, '#8a8c94')
def flower(c, x, y, k, tilt=0., open_=.55, seed=1):
    """a lotus half open, seen from the side: petals behind, petals before, each paler at its foot and veined"""
    r = rs(seed); c.save(); c.translate(x, y); c.rotate(tilt)
    def petal(a, L, w, tip, foot):
        c.save(); c.rotate(a); g = cairo.LinearGradient(0, 0, 0, -L); g.add_color_stop_rgb(0, *hx(foot)); g.add_color_stop_rgb(.45, *(np.array(hx(foot)) * .45 + np.array(hx(tip)) * .55)); g.add_color_stop_rgb(1, *hx(tip)); c.set_source(g); c.move_to(0, 0); c.curve_to(-w * 1.15, -L * .28, -w * .95, -L * .78, 0, -L); c.curve_to(w * .95, -L * .78, w * 1.15, -L * .28, 0, 0); c.fill_preserve(); c.set_source_rgba(.62, .16, .36, .38); c.set_line_width(k * .008); c.stroke()
        for v in (-.55, -.28, 0, .28, .55): c.move_to(v * w * .30, -L * .06); c.curve_to(v * w * 1.15, -L * .32, v * w * 1.0, -L * .70, v * w * .16, -L * .95); c.set_source_rgba(.70, .20, .42, .16); c.set_line_width(k * .006); c.stroke()
        c.restore()
    for a in (-1.15, 1.15, -.86, .86): petal(a * open_ * 1.25, k * .80, k * .20, '#c93a78', '#efc6d2')
    for a in (-.60, .60, -.32, .32, 0): petal(a * open_ * 1.2, k * r.uniform(.96, 1.04), k * .23, '#d64a86', '#f4d3dc')
    for a in (-.98, .98): petal(a * open_ * 1.35, k * .66, k * .21, '#dd5d94', '#f8e2e6')
    for a in (-.46, .46, 0): petal(a * open_ * 1.3, k * r.uniform(.74, .82), k * .24, '#e06c9e', '#fbeaec')
    c.restore()
def lotus(c, W, H):
    """a long calendar of two sheets: a lotus over mist, and lower down another over its leaf"""
    g = cairo.LinearGradient(0, 0, W * .3, H); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#dfeadb'), (.30, '#b9d3b4'), (.62, '#86b088'), (1, '#5c9468'))]; c.set_source(g); c.paint(); r = rs(5)
    for _ in range(46): x, y, q = r.uniform(0, W), r.uniform(0, H), r.uniform(.04, .16) * W; g = cairo.RadialGradient(x, y, 0, x, y, q); v = r.uniform(.04, .13); g.add_color_stop_rgba(0, 1, 1, .92, v); g.add_color_stop_rgba(1, 1, 1, .92, 0); c.set_source(g); c.arc(x, y, q, 0, 7); c.fill()
    for x, y, a, b, t in ((.18, .93, .46, .17, .1), (.86, .84, .40, .13, -.22), (.62, .70, .30, .08, .12)):
        c.save(); c.translate(W * x, H * y); c.rotate(t); c.scale(1, b / a * (H / W) * .42); g = cairo.RadialGradient(-W * a * .2, -W * a * .3, 0, 0, 0, W * a); g.add_color_stop_rgb(0, *hx('#7fb07a')); g.add_color_stop_rgb(1, *hx('#2f6a45')); c.set_source(g); c.arc(0, 0, W * a, 0, 7); c.fill(); c.set_source_rgba(.80, .92, .76, .35); c.set_line_width(2.4); [(c.move_to(0, 0), c.line_to(math.cos(u) * W * a * .96, math.sin(u) * W * a * .96), c.stroke()) for u in np.arange(0, 6.28, .42)]; c.restore()
    for x, y, lean in ((.44, .36, -.16), (.64, .635, .10)): g = cairo.LinearGradient(W * x - 6, 0, W * x + 6, 0); g.add_color_stop_rgb(0, *hx('#86ad62')); g.add_color_stop_rgb(1, *hx('#4b7a3e')); c.set_source(g); c.set_line_width(W * .022); c.move_to(W * x, H * y); c.curve_to(W * (x + lean * .3), H * (y + .14), W * (x + lean), H * (y + .22), W * (x + lean * .8), H * (y + .36)); c.stroke()
    flower(c, W * .44, H * .372, W * .50, -.10, .62, 3); flower(c, W * .64, H * .645, W * .36, .12, .45, 4); c.set_source_rgba(1, 1, 1, .85); c.rectangle(0, H * .492, W, H * .006); c.fill()
def bonsai(c, W, H):
    """a pine in a white dish, clipped into clouds; over it a grey sheet of rocks, under it the maker's lines and a month"""
    c.set_source_rgb(*hx('#f3f2ee')); c.paint(); r = rs(6); g = cairo.LinearGradient(0, 0, 0, H * .34); g.add_color_stop_rgb(0, *hx('#8b9094')); g.add_color_stop_rgb(.7, *hx('#c4c8c8')); g.add_color_stop_rgb(1, *hx('#f3f2ee')); c.set_source(g); c.rectangle(0, 0, W, H * .36); c.fill()
    for _ in range(60): x, y = r.uniform(0, W), r.uniform(0, H * .24); c.set_source_rgba(*(np.array(hx('#5f666a')) + r.uniform(-.1, .2)), .16); c.move_to(x, y); [c.line_to(x + r.normal(0, W * .10), y + r.normal(0, H * .03)) for _ in range(5)]; c.fill()
    m = W * .5; c.set_source_rgb(*hx('#e6e3da')); c.rectangle(W * .22, H * .452, W * .56, H * .042); c.fill(); c.set_source_rgb(*hx('#cfcabd')); c.rectangle(W * .22, H * .484, W * .56, H * .010); c.fill(); c.set_source_rgb(*hx('#f3f1ea')); c.rectangle(W * .19, H * .444, W * .62, H * .012); c.fill()
    for x0, x1, x2, x3, w in ((.52, .40, .60, .50, .050), (.50, .62, .66, .74, .016), (.47, .38, .34, .27, .016)): c.set_source_rgb(*hx('#4b382a')); c.set_line_width(W * w); c.set_line_cap(cairo.LINE_CAP_ROUND); y0, y1 = (.446, .15) if w > .03 else (.38, .335); c.move_to(W * x0, H * y0); c.curve_to(W * x1, H * (y0 * .68 + y1 * .32), W * x2, H * (y0 * .36 + y1 * .64), W * x3, H * y1); c.stroke()
    for x, y, a in ((.50, .128, .13), (.43, .168, .16), (.58, .178, .17), (.36, .218, .17), (.62, .228, .19), (.50, .245, .18), (.28, .275, .17), (.70, .285, .18), (.46, .300, .21), (.24, .340, .17), (.76, .348, .16), (.58, .352, .18), (.38, .366, .17)):
        for lay, (dy, q) in enumerate(((.010, '#2c4418'), (.004, '#4a6a24'), (-.004, '#6f8f34'))):
            for _ in range(70): u, v = r.normal(0, .44), abs(r.normal(0, .5)); c.set_source_rgba(*(np.array(hx(q)) + r.uniform(-.04, .07)), .9); c.arc(W * (x + np.clip(u, -1, 1) * a * (.98 - lay * .08)), H * (y + dy - v * .010 * (1 - min(1, abs(u)) ** 2)), r.uniform(.006, .015) * W, 0, 7); c.fill()
    [(c.set_source_rgb(*hx(q)), c.rectangle(W * (.5 - w / 2), H * y, W * w, H * .0055), c.fill()) for y, w, q in ((.530, .70, '#c43a5a'), (.552, .76, '#c43a5a'), (.574, .60, '#c43a5a'), (.612, .72, '#2f6fae'), (.632, .50, '#6f94bc'), (.646, .56, '#6f94bc'))]; grid(c, W * .10, H * .70, W * .80, H * .27, 3, 30)
def bankcal(c, W, H):
    """a bank's block calendar: yellow running to red, a heap of gold in a glow, and the pad of days"""
    g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#f5cf1c'), (.20, '#f3bd1a'), (.42, '#e6701c'), (.62, '#c4281c'), (1, '#9c1618'))]; c.set_source(g); c.paint(); g = cairo.RadialGradient(W * .52, H * .36, 0, W * .52, H * .36, W * .46); g.add_color_stop_rgba(0, 1, .97, .70, .95); g.add_color_stop_rgba(.4, 1, .86, .34, .6); g.add_color_stop_rgba(1, 1, .7, .1, 0); c.set_source(g); c.paint(); r = rs(9)
    [(c.set_source_rgb(*hx('#a8201c' if i == 0 else '#b8461e')), c.rectangle(W * (.5 - w / 2), H * y, W * w, H * h), c.fill()) for i, (y, w, h) in enumerate(((.055, .60, .030), (.105, .74, .014)))]
    for i in range(120): t = r.random() ** .7; x, y = W * (.52 + r.normal(0, .17) * (.35 + t)), H * (.30 + .17 * t); q = W * r.uniform(.018, .040); c.save(); c.translate(x, y); c.scale(1, .55); g = cairo.RadialGradient(-q * .3, -q * .4, 0, 0, 0, q); g.add_color_stop_rgb(0, *hx('#fff0b0')); g.add_color_stop_rgb(.6, *hx('#e6ac2c')); g.add_color_stop_rgb(1, *hx('#9a5e14')); c.set_source(g); c.new_path(); c.arc(0, 0, q, 0, 7); c.fill(); c.restore()
    c.set_source_rgba(0, 0, 0, .25); c.rectangle(W * .265, H * .585, W * .49, H * .365); c.fill(); c.set_source_rgb(*hx('#f4f1e6')); c.rectangle(W * .25, H * .575, W * .50, H * .365); c.fill(); c.set_source_rgb(*hx('#b8241c')); c.rectangle(W * .25, H * .575, W * .50, H * .050); c.fill(); write(c, '19', W * .5, H * .790, H * .165, '#1f7a4a', True, face='Liberation Serif'); write(c, '6', W * .34, H * .905, H * .060, '#c4342c', True); write(c, '9', W * .66, H * .905, H * .060, '#c4342c', True); c.set_source_rgb(*hx('#8a8a86')); [(c.rectangle(W * .43, H * y, W * .14, H * .006), c.fill()) for y in (.860, .880, .900)]
def groups(c, x, y, w, h, g, tone, n=0):
    """a photograph in a frame, as one sees it from across a room: people close together, tones, nobody's face"""
    c.save(); c.rectangle(x, y, w, h); c.clip(); T = (lambda v: (v, v * .985, v * .95)) if tone == 'grey' else None; a, b = g.uniform(.45, .7), g.uniform(.16, .32); q = cairo.LinearGradient(0, y, 0, y + h); q.add_color_stop_rgb(0, *(T(a) if T else hx(['#8a5a4a', '#5f7080', '#7a7a5a'][int(g.integers(3))]))); q.add_color_stop_rgb(1, *(T(b) if T else hx('#3a2a26'))); c.set_source(q); c.paint(); n = n or int(g.integers(3, 8))
    for r_ in (0, 1):
        for i in range(n - r_): px = x + w * (i + .55 + .45 * r_ + g.uniform(-.12, .12)) / n; py = y + h * (.36 + .22 * r_ + g.uniform(-.05, .05)); k = min(w / n * .44, h * .13) * g.uniform(.9, 1.1); col = T(g.uniform(.22, .88)) if T else hx(['#b8322c', '#d8d4c8', '#34486a', '#8a6a4a', '#c98a9a', '#2f2a2c'][int(g.integers(6))]); c.set_source_rgb(*col); c.move_to(px - k * 1.15, y + h + 9); c.curve_to(px - k * 1.3, py + k * 1.5, px - k * .8, py + k * .9, px, py + k * .8); c.curve_to(px + k * .8, py + k * .9, px + k * 1.3, py + k * 1.5, px + k * 1.15, y + h + 9); c.fill(); s_ = T(g.uniform(.62, .78)) if T else tuple(np.array(hx('#c49c80')) * g.uniform(.85, 1.05)); c.set_source_rgb(*s_); c.save(); c.translate(px, py); c.scale(.80, 1); c.arc(0, 0, k * .66, 0, 7); c.restore(); c.fill(); c.set_source_rgb(*(T(.13) if T else hx('#1f1816'))); c.save(); c.translate(px, py - k * .20); c.scale(.86, .78); c.arc(0, 0, k * .72, math.pi * .96, math.pi * 2.04); c.restore(); c.fill()
    c.restore()
def collage2(c, W, H):
    """the big frame: many small photographs of family days, most of them grey, one in colour under a red banner"""
    c.set_source_rgb(*hx('#d9d6cc')); c.paint(); g = rs(15); R9 = [(.02, .03, .16, .28), (.20, .02, .17, .24), (.39, .03, .15, .27), (.56, .02, .20, .25), (.78, .03, .20, .28), (.02, .34, .19, .27), (.23, .29, .15, .30), (.40, .33, .15, .26), (.72, .34, .12, .27), (.86, .34, .12, .27), (.02, .65, .20, .32), (.24, .63, .14, .34), (.72, .65, .26, .32)]
    for x, y, w, h in R9: groups(c, x * W, y * H, w * W, h * H, g, 'grey')
    groups(c, .395 * W, .62 * H, .305 * W, .35 * H, g, 'colour', 8); c.set_source_rgb(*hx('#b8241c')); c.rectangle(.415 * W, .635 * H, .265 * W, .060 * H); c.fill(); groups(c, .565 * W, .30 * H, .14 * W, .29 * H, g, 'grey', 2)
def pairframe(c, W, H):
    c.set_source_rgb(*hx('#e2d8c0')); c.paint(); g = rs(21); groups(c, .03 * W, .05 * H, .44 * W, .90 * H, g, 'colour', 4); groups(c, .52 * W, .05 * H, .45 * W, .90 * H, g, 'colour', 3); c.set_source_rgb(*hx('#d9587a')); [(c.arc(W * (.74 + g.normal(0, .035)), H * (.66 + g.normal(0, .06)), W * .016, 0, 7), c.fill()) for _ in range(16)]
def portrait(c, W, H):
    """a small child in a white cap sitting among flowers on a violet ground, too small to tell more"""
    c.set_source_rgb(*hx('#b8b2ac')); c.paint(); g = cairo.LinearGradient(0, H * .1, 0, H * .9); g.add_color_stop_rgb(0, *hx('#4a4478')); g.add_color_stop_rgb(1, *hx('#7a5a98')); c.set_source(g); c.rectangle(W * .13, H * .10, W * .74, H * .80); c.fill(); r = rs(4)
    for i in range(40): c.set_source_rgba(*hx(['#8f6ab0', '#5f8a5a', '#a884c0', '#4a6a4a'][i % 4]), .8); c.arc(W * r.uniform(.15, .85), H * r.uniform(.68, .89), W * .035, 0, 7); c.fill()
    c.set_source_rgb(*hx('#e9e4e6')); c.move_to(W * .34, H * .78); c.curve_to(W * .33, H * .52, W * .42, H * .47, W * .5, H * .46); c.curve_to(W * .58, H * .47, W * .67, H * .52, W * .66, H * .78); c.fill(); c.set_source_rgb(*hx('#cfa58c')); c.arc(W * .5, H * .39, W * .085, 0, 7); c.fill(); [(c.arc(W * (.5 + s * .15), H * .66, W * .040, 0, 7), c.fill()) for s in (-1, 1)]; c.set_source_rgb(*hx('#f4f1f2')); c.arc(W * .5, H * .365, W * .098, math.pi, 0); c.fill(); c.rectangle(W * .39, H * .355, W * .22, H * .022); c.fill()
def rockart(c, W, H):
    """strokes of cream and ochre on red, on a black ground"""
    c.set_source_rgb(*hx('#17120f')); c.paint(); r = rs(17); x0, y0, w, h = W * .07, H * .18, W * .86, H * .58; c.set_source_rgb(*hx('#a83a24')); c.move_to(x0, y0 + h * .1)
    [c.line_to(x0 + w * t, y0 + r.uniform(0, h * .10)) for t in np.linspace(.03, 1, 24)]; [c.line_to(x0 + w * t, y0 + h - r.uniform(0, h * .10)) for t in np.linspace(1, .0, 24)]; c.close_path(); c.fill()
    for i in range(190): x, y = x0 + w * r.uniform(.03, .97), y0 + h * r.uniform(.12, .88); a = r.uniform(0, 6.28); L = r.uniform(.02, .07) * W; c.set_source_rgba(*hx(['#e6cfa0', '#e0b070', '#f0e0c0', '#8a2a18', '#2a1a14'][i % 5]), .85); c.set_line_width(r.uniform(2, 5)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, y); c.curve_to(x + math.cos(a) * L * .4, y + math.sin(a) * L * .4, x + math.cos(a + .9) * L * .8, y + math.sin(a + .9) * L * .8, x + math.cos(a + 1.3) * L, y + math.sin(a + 1.3) * L * .6); c.stroke()
def sketch(c, W, H):
    """a small drawing of old houses in a wide brown mount"""
    c.set_source_rgb(*hx('#5a3428')); c.paint(); x, y, w, h = W * .30, H * .30, W * .42, H * .36; c.set_source_rgb(*hx('#e6e2d4')); c.rectangle(x, y, w, h); c.fill(); r = rs(3); c.set_source_rgba(.25, .22, .20, .8); c.set_line_width(1.6)
    for i in range(5): a = x + w * (.08 + .17 * i); q = h * r.uniform(.30, .55); c.rectangle(a, y + h * .82 - q, w * .15, q); c.move_to(a - 2, y + h * .82 - q); c.line_to(a + w * .075, y + h * .82 - q - h * .13); c.line_to(a + w * .15 + 2, y + h * .82 - q); c.stroke(); [(c.rectangle(a + w * .03, y + h * .82 - q + 6 + j * 14, 5, 8), c.stroke()) for j in range(2)]
    c.move_to(x + 4, y + h * .84); c.line_to(x + w - 4, y + h * .84); c.stroke()
def officecal(c, W, H):
    """a wall calendar, two months to the sheet, three small photographs below"""
    c.set_source_rgb(*hx('#eff2f5')); c.paint(); c.set_source_rgb(*hx('#c8d4de')); [(c.arc(W * (.03 + i * .0405), H * .018, W * .008, 0, 7), c.fill()) for i in range(24)]; c.set_source_rgb(*hx('#3a5a9a')); c.arc(W * .26, H * .105, W * .030, 0, 7); c.set_line_width(4); c.stroke(); c.rectangle(W * .32, H * .085, W * .34, H * .012); c.fill(); c.rectangle(W * .32, H * .108, W * .26, H * .009); c.fill()
    for m, y, f, n in (('01', .20, 1, 31), ('02', .43, 4, 28)):
        write(c, m, W * .115, H * (y + .115), H * .058, '#c4522f', True)
        for d in range(n): i, j = (f + d) % 14, (f + d) // 14; px, py = W * (.215 + i * .0545), H * (y + .045 + j * .062); write(c, str(d + 1), px, py, H * .026, '#c4342c' if i % 7 == 6 else '#5a6272'); write(c, str((d * 7 + 3) % 30 + 1), px, py + H * .020, H * .013, '#9aa2ae')
    g = rs(8)
    for i in range(3): groups(c, W * (.075 + .29 * i), H * .70, W * .265, H * .165, g, 'colour', 6)
    c.set_source_rgb(*hx('#5a9a4a')); c.rectangle(W * .74, H * .915, W * .17, H * .012); c.fill()
def tetcard(c, W, H): c.set_source_rgb(*hx('#e2606a')); c.paint(); c.set_source_rgb(*hx('#e9c24a')); c.arc(W / 2, H * .22, H * .09, 0, 7); c.fill(); c.set_source_rgb(*hx('#f3d98a')); c.set_line_width(5); [(c.move_to(W * .2, H * y), c.curve_to(W * .4, H * (y - .08), W * .6, H * (y + .08), W * .8, H * y), c.stroke()) for y in (.48, .60)]; c.rectangle(W * .3, H * .78, W * .4, H * .03); c.fill()
def bedcloth2():
    """the cover of 2018: poppies in orange, buff and olive scattered over cream, grey stalks between"""
    S = 1024; s, c = surf(S, S, '#ece4cc'); r = rs(19); P = []
    for _ in range(4000):
        p = r.uniform(0, S, 2)
        if all(min(abs(p[0] - q[0]), S - abs(p[0] - q[0])) ** 2 + min(abs(p[1] - q[1]), S - abs(p[1] - q[1])) ** 2 > 132 ** 2 for q in P): P.append(p)
    W9 = [(a, b) for a in (-S, 0, S) for b in (-S, 0, S)]
    for i, (x, y) in enumerate(P):
        for ox, oy in W9: c.set_source_rgba(*hx('#a3a184'), .8); c.set_line_width(2.4); c.move_to(x + ox, y + oy); c.curve_to(x + ox + 50, y + oy + 30, x + ox + 70 * math.cos(i), y + oy + 90, x + ox + 105 * math.cos(i), y + oy + 112 * abs(math.sin(i)) + 20); c.stroke()
    for i, (x, y) in enumerate(P):
        a, b, m = [('#e8925e', '#d9683a', '#b8a86a'), ('#eed089', '#e0b866', '#a39a5a'), ('#c9bf86', '#a9a562', '#8f8a54'), ('#efa56a', '#e07a42', '#c4b47a')][i % 4]; R_ = r.uniform(50, 66); t0 = r.uniform(0, 6)
        for ox, oy in W9:
            for k in range(6): t = t0 + k * 1.047; c.save(); c.translate(x + ox + math.cos(t) * R_ * .55, y + oy + math.sin(t) * R_ * .55); c.rotate(t); c.scale(1, 1.18); g = cairo.RadialGradient(-R_ * .4, 0, 2, 0, 0, R_ * .62); g.add_color_stop_rgba(0, *hx(b), .98); g.add_color_stop_rgba(1, *hx(a), .95); c.set_source(g); c.arc(0, 0, R_ * .50, 0, 7); c.fill(); c.restore()
            c.set_source_rgba(*hx(b), .55); c.set_line_width(1.6); [(c.move_to(x + ox + math.cos(t0 + k * .35) * R_ * .25, y + oy + math.sin(t0 + k * .35) * R_ * .25), c.line_to(x + ox + math.cos(t0 + k * .35) * R_ * .82, y + oy + math.sin(t0 + k * .35) * R_ * .82), c.stroke()) for k in range(18)]; c.set_source_rgb(*hx(m)); c.arc(x + ox, y + oy, R_ * .24, 0, 7); c.fill()
    save('bedcloth', grain(arr(s), 4, 1.1, 9), 84)
def seat2():
    """the plush mats of the carved set: dark red shag, a cream field with a wreath of roses"""
    s, c = surf(768, 640, '#7a1220'); r = rs(4); c.set_source_rgb(*hx('#ded6c4')); c.new_path(); x0, y0, x1, y1, q = 74, 70, 694, 570, 46; c.arc(x1 - q, y0 + q, q, -1.57, 0); c.arc(x1 - q, y1 - q, q, 0, 1.57); c.arc(x0 + q, y1 - q, q, 1.57, 3.14); c.arc(x0 + q, y0 + q, q, 3.14, 4.71); c.close_path(); c.fill()
    def rose(x, y, k, a, b):
        for j in range(3):
            for i in range(6): t = i * 1.047 + j * .5; c.set_source_rgba(*(np.array(hx(a)) * (1 - j / 3) + np.array(hx(b)) * j / 3), .92); c.arc(x + math.cos(t) * k * (.62 - .2 * j), y + math.sin(t) * k * (.62 - .2 * j), k * (.42 - .08 * j), 0, 7); c.fill()
    for i in range(16):
        t = i / 16 * 6.283; x, y = 384 + math.cos(t) * 210, 320 + math.sin(t) * 150
        for z in (-1, 1): c.save(); c.translate(x, y); c.rotate(t + z * .9); c.scale(1, .42); c.set_source_rgba(*hx('#7d8f6a'), .85); c.arc(40, 0, 26, 0, 7); c.restore(); c.fill()
        rose(x, y, 30 if i % 2 else 24, *[('#e3b0ae', '#b8485a'), ('#d9bfae', '#b07a6a'), ('#c9b4c4', '#8f6a8f')][i % 3])
    rose(384, 320, 56, '#e6b8b4', '#b03a50'); [rose(384 + math.cos(t) * 82, 320 + math.sin(t) * 60, 24, '#e2c6b4', '#b86a5a') for t in (0, 1.57, 3.14, 4.71)]
    a = arr(s).astype(np.float32); n = cloud(768, 2.2, 121)[:640]; a = a * (1 + .09 * n[..., None]); save('seatrun', a.clip(0, 255).astype(np.uint8), 84)
def lace2():
    """the runner under the glass: pale green-white plastic lace, a rose wreath in the middle, dots"""
    S = 1024; s, c = surf(S, S // 2, '#dfe8e2'); r = rs(8); c.set_source_rgba(.66, .72, .69, .95); W, H = S, S // 2
    for y in range(6, H, 14): [(c.arc(x + (y // 14 % 2) * 7, y, 2.3, 0, 7), c.fill()) for x in range(6, W, 14)]
    c.set_source_rgb(*hx('#e6eee9')); c.save(); c.translate(W / 2, H / 2); c.scale(1.55, .86); c.arc(0, 0, 236, 0, 7); c.restore(); c.fill()
    for i in range(30): t = i / 30 * 6.283; x, y = W / 2 + math.cos(t) * 330, H / 2 + math.sin(t) * 182; [(c.set_source_rgba(*hx('#b9a9a4' if k else '#c9bdb6'), .8), c.arc(x + math.cos(k * 1.257 + i) * 13, y + math.sin(k * 1.257 + i) * 13, 10, 0, 7), c.fill()) for k in range(5)]
    c.set_source_rgba(*hx('#c9a4a2'), .75); c.set_line_width(3); [(c.save(), c.translate(W / 2, H / 2), c.rotate(k * .524), c.move_to(12, 0), c.curve_to(46, -26, 92, -20, 118, 0), c.curve_to(92, 20, 46, 26, 12, 0), c.stroke(), c.restore()) for k in range(12)]; c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5); c.rectangle(10, 10, W - 20, H - 20); c.stroke()
    save('lace', grain(arr(s), 3, .8, 2), 84)
def tilework(name, base, field_, dark, pale, seed):
    """the patterned cement tile of the rooms above and of the hall: a rosette of twelve petals in a pale ring, cut by eight dark wedges; vines that cross between four of them. One picture: one rosette, forty centimetres"""
    S = 640; s, c = surf(S, S, base); m = S / 2; R_ = S * .425; c.set_line_cap(cairo.LINE_CAP_ROUND)
    def disc(r, col): c.new_path(); c.arc(m, m, r, 0, 7); c.set_source_rgb(*hx(col)); c.fill()
    for ox in (0, S):
        for oy in (0, S):                                                                  # the vines, from every corner of the picture
            for k in range(4):
                a = math.pi / 4 + k * math.pi / 2; c.save(); c.translate(ox, oy); c.rotate(a); c.set_source_rgb(*hx(dark)); c.set_line_width(S * .013); c.move_to(S * .02, 0); c.line_to(S * .16, 0); c.stroke()
                for z in (-1, 1): c.move_to(S * .10, 0); c.curve_to(S * .18, z * S * .02, S * .20, z * S * .09, S * .12, z * S * .115); c.curve_to(S * .07, z * S * .125, S * .055, z * S * .075, S * .095, z * S * .070); c.stroke(); c.move_to(S * .16, 0); c.curve_to(S * .20, z * S * .02, S * .235, z * S * .03, S * .235, z * S * .075); c.stroke()
                c.set_source_rgb(*hx(pale)); c.move_to(S * .035, 0); c.line_to(S * .065, S * .017); c.line_to(S * .095, 0); c.line_to(S * .065, -S * .017); c.close_path(); c.fill(); c.restore()
            c.set_source_rgb(*hx(dark)); c.new_path(); c.arc(ox, oy, S * .020, 0, 7); c.fill()
    disc(R_ + S * .012, dark); disc(R_, pale); c.set_source_rgb(*hx(dark))
    for k in range(8): a = k * math.pi / 4 + math.pi / 8; c.save(); c.translate(m, m); c.rotate(a); c.move_to(R_, -S * .030); c.curve_to(R_ * .93, -S * .008, R_ * .86, -S * .012, R_ * .78, -S * .030); c.line_to(R_ * .78, S * .030); c.curve_to(R_ * .86, S * .012, R_ * .93, S * .008, R_, S * .030); c.close_path(); c.fill(); c.restore()
    disc(R_ * .77, dark); disc(R_ * .745, field_)
    for k in range(12):
        c.save(); c.translate(m, m); c.rotate(k * math.pi / 6); c.move_to(R_ * .16, 0); c.curve_to(R_ * .34, -S * .038, R_ * .58, -S * .046, R_ * .70, 0); c.curve_to(R_ * .58, S * .046, R_ * .34, S * .038, R_ * .16, 0); c.set_source_rgb(*hx(pale)); c.fill_preserve(); c.set_source_rgb(*hx(dark)); c.set_line_width(S * .009); c.stroke(); c.move_to(R_ * .26, 0); c.line_to(R_ * .56, 0); c.set_line_width(S * .006); c.stroke(); c.restore()
    disc(R_ * .17, dark); disc(R_ * .13, field_); disc(R_ * .055, pale); c.set_source_rgba(*hx(dark), .7); c.set_line_width(2); [(c.move_to(v, 0), c.line_to(v, S), c.move_to(0, v), c.line_to(S, v), c.stroke()) for v in (m, 1, S - 1)]
    a = arr(s).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), .9); a = a * (1 + .055 * cloud(S, 16, seed)[..., None]) + cloud(S, 1.6, seed + 1)[..., None] * 4; w = np.clip(cloud(S, 40, seed + 2) * .10 + .07, 0, .32)[..., None]; save(name, (a * (1 - w) + np.array([142, 152, 150.]) * w).clip(0, 255).astype(np.uint8), 84)
def yardcement():
    """the cement floor of the yard and of the way in before they were tiled: trowelled, grey, worn pale where one walks, a few hair cracks, dark rings where pots stood"""
    S = 1024; a = np.full((S, S, 3), (150, 158, 160), np.float32) + (cloud(S, 70, 161) * 4.5 + cloud(S, 18, 162) * 3.2 + cloud(S, 4, 163) * 2.6 + cloud(S, 1.2, 164) * 4.2)[..., None]; w = np.clip(cloud(S, 44, 165) * .5 + cloud(S, 11, 166) * .22 - .55, 0, .5)[..., None]; a = a * (1 - w * .55) + np.array([104, 112, 114.]) * w * .55; r = rs(12); m = np.zeros((S, S), np.float32)
    for _ in range(5):
        q = [r.uniform(0, S, 2)]; d = r.uniform(0, 6.28)
        for _ in range(46): d += r.normal(0, .22); q.append(q[-1] + np.array([math.cos(d), math.sin(d)]) * 12)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S): cv2.polylines(m, [(np.array(q) + [ox, oy]).round().astype(np.int32)], False, 1., 1, cv2.LINE_AA)
    for _ in range(4): x, y, k = r.uniform(120, S - 120), r.uniform(120, S - 120), r.uniform(46, 78); g = np.zeros((S, S), np.float32); cv2.circle(g, (int(x), int(y)), int(k), 1., 5, cv2.LINE_AA); a = a * (1 - .16 * cv2.GaussianBlur(g, (0, 0), 2.4)[..., None])
    save('yardcement', (a * (1 - .42 * m[..., None])).clip(0, 255).astype(np.uint8), 82)
def roofred():
    """red tiles out in the weather, twenty centimetres, worn pale, cement dust in their pores"""
    tiles('roofred', 5, 1000, ['#b5806c', '#be8c78', '#a87260', '#b98472'], '#8c857a', 31, 6, 5, 7); a = cv2.imread(f'{OUT}/roofred.webp').astype(np.float32); w = np.clip(cloud(1000, 46, 171) * .42 + cloud(1000, 9, 172) * .26 + .12, 0, .82)[..., None]; a = a * (1 - w) + (np.array([158, 166, 170.]) + cloud(1000, 2, 173)[..., None] * 8) * w; save('roofred', a.clip(0, 255).astype(np.uint8), 82)
def parapet():
    """cement rendered long ago: grey, black with algae from the coping down, paler where rain runs off"""
    W, H = 1024, 512; n = lambda s, k: cloud(1024, s, k)[:H]; y = np.linspace(0, 1, H)[:, None]; st_ = soft(np.random.default_rng(181).normal(0, 1, (1024, 1024)).astype(np.float32), 5); st_ = cv2.blur(np.pad(st_, 161, mode='wrap'), (7, 321))[161:-161, 161:-161][:H]; st_ /= st_.std(); a = np.full((H, W, 3), (148, 156, 158), np.float32) + (n(40, 182) * 7 + n(8, 183) * 5 + n(1.6, 184) * 5)[..., None]; w = np.clip(.62 - y * 1.05 + st_ * .20 + n(18, 185) * .16, 0, .86)[..., None]; a = a * (1 - w) + (np.array([62, 72, 72.]) + n(3, 186)[..., None] * 8) * w; w = np.clip(n(9, 187) * .6 - .85 + (y - .5) * .5, 0, .6)[..., None]; a = a * (1 - w) + np.array([84, 104, 88.]) * w; save('parapet', a.clip(0, 255).astype(np.uint8), 82)
def shutters(c, W, H, open_=False):
    """a wide window of four leaves of brown louvres; open_: two of them folded back from white bars and a dark room"""
    c.set_source_rgb(*hx('#5f3820')); c.paint(); q = W / 4
    def leaf(x, w, dark=0.):
        g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgb(0, *(np.array(hx('#8a5a32')) * (1 - dark))); g.add_color_stop_rgb(1, *(np.array(hx('#7a4c2a')) * (1 - dark))); c.set_source(g); c.rectangle(x + 2, 5, w - 4, H - 10); c.fill()
        for a, b in ((.05, .49), (.53, .95)):
            y = H * a
            while y < H * b - 4: c.set_source_rgb(*(np.array(hx('#a5734a')) * (1 - dark))); c.rectangle(x + w * .13, y, w * .74, 5); c.fill(); c.set_source_rgb(*(np.array(hx('#3f2614')) * (1 - dark))); c.rectangle(x + w * .13, y + 5, w * .74, 4); c.fill(); y += 9
    for i in range(4): leaf(i * q, q)
    if open_:
        x = q * .52; w = q * 1.5; c.set_source_rgb(*hx('#191714')); c.rectangle(x, 6, w, H - 12); c.fill(); g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, .55, .5, .42, .30); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.rectangle(x, 6, w, H - 12); c.fill(); c.set_source_rgb(*hx('#d9d4c4')); c.set_line_width(3.2)
        for i in range(1, 9): c.move_to(x + w * i / 9, 6); c.line_to(x + w * i / 9, H - 6); c.stroke()
        for y in (.18, .50, .82): c.move_to(x, H * y); c.line_to(x + w, H * y); c.stroke()
        c.set_line_width(2.4); [(c.save(), c.translate(x + w * (i + .5) / 3, H * .34), c.rotate(k * .785), c.move_to(0, 0), c.line_to(w * .10, 0), c.stroke(), c.restore()) for i in range(3) for k in range(8)]; leaf(0, q * .54, .25)
def yardtile():
    """twenty-centimetre tiles out of doors: cream, their joints dark with wet, water marks on them"""
    tiles('yardtile', 5, 1000, ['#dcd8cb', '#d7d3c5', '#dfdbcf', '#d9d4c6'], '#8f8b7f', 21, 2.4, 3, 2.2); a = cv2.imread(f'{OUT}/yardtile.webp').astype(np.float32); w = np.clip(cloud(1000, 60, 151) * .5 + cloud(1000, 14, 152) * .28 - .35, 0, .5)[..., None]; save('yardtile', (a * (1 - w) + np.array([150, 162, 168.]) * w).clip(0, 255).astype(np.uint8), 84)
def lichen():
    S = 256; a = np.full((S, S, 3), (74, 88, 98), np.float32) + cloud(S, 5, 141)[..., None] * 14 + cloud(S, 1.4, 142)[..., None] * 8; w = np.clip(cloud(S, 7, 143) - .35, 0, 1)[..., None]; a = a * (1 - w * .8) + np.array([158, 172, 170.]) * w * .8; save('lichen', a.clip(0, 255).astype(np.uint8), 82)
def dvd(c, W, H):
    """what a disc player shows when nothing plays: white above, blue below, a drop falling into rings"""
    g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#f4f6fb'), (.40, '#e6ecf8'), (.50, '#5f86e0'), (.66, '#1a34c8'), (1, '#0a16a0'))]; c.set_source(g); c.paint(); m = W * .46
    for i in range(7): c.save(); c.translate(m, H * .60); c.scale(1, .23); c.new_path(); c.arc(0, 0, W * (.045 + i * .062), 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .85 - i * .11); c.set_line_width(5 - i * .5); c.stroke()
    c.set_source_rgb(*hx('#1f3ac0')); c.move_to(m - W * .05, H * .60); c.curve_to(m - W * .01, H * .57, m - W * .006, H * .50, m, H * .47); c.curve_to(m + W * .006, H * .50, m + W * .01, H * .57, m + W * .05, H * .60); c.fill(); c.arc(m, H * .40, W * .010, 0, 7); c.fill(); c.set_source_rgb(*hx('#d9729a')); [(c.rectangle(m - W * .19 + i * W * .056, H * .19, W * .040, H * .085), c.fill()) for i in range(7)]; c.set_source_rgb(*hx('#8a92b8')); c.rectangle(W * .05, H * .055, W * .88, H * .022); c.fill()
def stitched(kind):
    """a small picture worked in cross stitch, four of them in red mounts hung over the bench in 2009: a vase, a pot, a bowl, a jar, each with its flowers, a pink scroll under it"""
    n = (56, 84); c_ = np.zeros((n[1], n[0], 3), np.uint8); c_[:] = (232, 236, 238); g = rs(40 + kind); V = [('#7a5a8f', '#c49ad0'), ('#a8483a', '#d98a6a'), ('#3f7a8a', '#8fc0c8'), ('#c49a3a', '#ecd08a')][kind]; bgr = lambda h: tuple(int(v * 255) for v in hx(h)[::-1])
    cx = 28
    if kind == 0: pts = np.array([[20, 66], [36, 66], [40, 54], [33, 44], [34, 40], [22, 40], [23, 44], [16, 54]])
    elif kind == 1: pts = np.array([[16, 66], [40, 66], [44, 56], [38, 48], [18, 48], [12, 56]])
    elif kind == 2: pts = np.array([[20, 66], [36, 66], [46, 50], [10, 50]])
    else: pts = np.array([[18, 66], [38, 66], [40, 44], [16, 44]])
    cv2.fillPoly(c_, [pts], bgr(V[0])); cv2.polylines(c_, [pts], True, bgr(V[1]), 1); top = int(pts[:, 1].min())
    if kind == 1: cv2.ellipse(c_, (46, 55), (5, 6), 0, 0, 360, bgr(V[0]), 1); cv2.line(c_, (12, 54), (6, 47), bgr(V[0]), 2)
    for i in range(9): x = int(cx + g.integers(-17, 18)); y = int(top - g.integers(5, 32)); cv2.line(c_, (cx + (x - cx) // 4, top), (x, y), bgr('#5f8a4a'), 1); col = ['#d9587a', '#e8b04a', '#b06ab8', '#e88a5a', '#f0d0d8'][int(g.integers(5))]; cv2.circle(c_, (x, y), int(g.integers(2, 5)), bgr(col), -1); c_[y, x] = bgr('#f2e08a')
    for x, col in ((11, '#d9a03a'), (17, '#c4485a'), (45, '#e0b84a')): cv2.circle(c_, (x, 64), 3, bgr(col), -1)
    t = np.linspace(0, 1, 60); P = np.stack([10 + 36 * t, 75 + 2.6 * np.sin(t * 19)], 1).round().astype(int); [c_.__setitem__((y, x), bgr('#d9728a')) for x, y in P]
    a = cv2.resize(c_, None, fx=6, fy=6, interpolation=cv2.INTER_NEAREST).astype(np.float32); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; q = ((xx % 6 == 0) | (yy % 6 == 0))[..., None]; save('stitch_%d' % kind, (a * (1 - .10 * q)).astype(np.uint8), 82)
def rug():
    """the mat of dark green leaves and the towels: a plain weave to be tinted"""
    S = 256; n = cloud(S, 1.3, 131); save('terry', (np.full((S, S, 3), 214, np.float32) + n[..., None] * 14).clip(0, 255).astype(np.uint8), 82)
ALL = dict(iron=lambda: (iron('doorscroll', 320, 800, '#e9e7dc', doorscroll2, 6), iron('transom', 480, 320, '#e9e7dc', transom2, 6.5), iron('baluster_a', 256, 800, '#ece2c4', lambda c, w, h: baluster(c, w, h, False), 12), iron('baluster_b', 256, 800, '#ece2c4', lambda c, w, h: baluster(c, w, h, True), 12), iron('grille', 1040, 900, '#ece8dc', grille2, 9), iron('ventiron', 512, 224, '#ffffff', ventiron, 7), iron('fret', 384, 384, '#ffffff', fret2, 15), iron('keyfrieze', 1024, 176, '#ffffff', keyfrieze, 13), iron('bracket', 512, 256, '#ffffff', bracket, 14)),
 stone=lambda: (stonefloor(), mould(), roughcast(), onyx(), speckled(), bigtile(), pumice()), cloth=lambda: (sofaback(), seat2(), lace2(), bedcloth2(), rug(), iron('doily', 512, 512, '#ffffff', doily, 5)), clay=lambda: (crackle(), bluewhite()), tiles=lambda: (tiles('whitewall', 6, 1020, ['#eceeec', '#eaecea'], '#c9ccca', 6, .8, 2, .6), tiles('creamtile40', 3, 1023, ['#dcdad0', '#d9d7cd', '#dedcd3'], '#b5b0a4', 5, 1.6, 2, 1.2), yardtile(), yardcement(), roofred(), parapet(), sheet('shutters', 640, 400, shutters, 84), sheet('shutters_open', 640, 400, lambda c, w, h: shutters(c, w, h, True), 84), tilework('fig_green', '#5d8272', '#557a6b', '#263630', '#d3d2bf', 3), tilework('fig_brown', '#b18f4e', '#a98544', '#4f3820', '#dfd0a2', 4), lichen()), sheets=lambda: ([stitched(i) for i in range(4)], sheet('dvd', 640, 380, dvd, 88), [save(n, grain(cv2.GaussianBlur(arr((lambda q: (f(q[1], w, h), q[0])[1])(surf(w, h))), (0, 0), b), 5, 1.1, 7), 84) for n, f, w, h, b in (('collage', collage2, 1180, 720, 2.1), ('pairframe', pairframe, 480, 340, 1.9), ('portrait', portrait, 240, 330, 1.7))], sheet('rockart', 480, 290, rockart), sheet('sketch', 300, 330, sketch), sheet('lotus', 320, 760, lotus), sheet('bonsai', 340, 860, bonsai), sheet('bankcal', 360, 520, bankcal), sheet('officecal', 480, 460, officecal), sheet('tetcard', 360, 260, tetcard)))
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]; print(sorted(f for f in os.listdir(OUT) if os.path.getmtime(f'{OUT}/{f}') > __import__('time').time() - 90))
