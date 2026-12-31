"""python3 pics_more.py [name …] : the second set of pictures for phố Cầu Gỗ, drawn after the family's photographs of the very things (never cut from them): the iron of the doors, the rail and
the windows, the stone floor of the nineties, the sofa's stitching, frets, calendars, rough walls. pics.py has the first set and the brushes used here"""
import sys; from pics import *; from house_stair import ARCH14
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
def ventiron(c, w, h):
    """the iron of the small opening behind the stair, 88 by 33 cm, read off the photograph of 1/1/2010 laid flat: a frame of four rods, a level rod with a spear at either end, in each corner a wide bow that ends in a curl, and a second curl that springs from its back"""
    M = w / .88; X, Y = lambda x: w / 2 + x * M, lambda y: h / 2 + y * M; c.set_line_width(.0062 * M)
    for x in (-.352, .352): c.move_to(X(x), 0); c.line_to(X(x), h)
    for y in (-.119, .119): c.move_to(X(-.352), Y(y)); c.line_to(X(.352), Y(y))
    c.move_to(X(-.24), Y(0)); c.line_to(X(.24), Y(0)); c.stroke()
    bow = [(.349, 0), (.339, .0475), (.306, .089), (.2517, .114), (.206, .106), (.1725, .077), (.162, .0475), (.166, .018), (.184, .008), (.202, .014), (.210, .027), (.203, .038), (.190, .038), (.185, .029), (.193, .024)]; back = [(.225, .1135), (.168, .102), (.127, .068), (.093, .055), (.060, .063), (.045, .089), (.056, .110), (.077, .1125), (.087, .100), (.081, .089), (.070, .093)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            for P in (bow, back):
                P = [(X(sx * x), Y(sy * y)) for x, y in P]; c.move_to(*P[0]); P = [P[0]] + P + [P[-1]]
                for a_, b_, d_, e_ in zip(P, P[1:], P[2:], P[3:]): c.curve_to(b_[0] + (d_[0] - a_[0]) / 6, b_[1] + (d_[1] - a_[1]) / 6, d_[0] - (e_[0] - b_[0]) / 6, d_[1] - (e_[1] - b_[1]) / 6, *d_)
                c.stroke()
        c.move_to(X(sx * .278), Y(0)); [c.line_to(X(sx * x), Y(y)) for x, y in ((.235, .010), (.205, .006), (.195, 0), (.205, -.006), (.235, -.010))]; c.close_path(); c.fill()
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
def roughcast():
    """the walls of the yard: cement thrown on and painted cream, sagging in folds, streaked where rain runs; and its bumps"""
    S = 1024; hgt = cloud(S, 34, 51) * .55 + cloud(S, 9, 52) * .8 + cloud(S, 3.6, 53) * .75 + cloud(S, 1.5, 54) * .45; st_ = soft(np.random.default_rng(55).normal(0, 1, (S, S)).astype(np.float32), 6); st_ = cv2.blur(np.pad(st_, 101, mode='wrap'), (9, 201))[101:-101, 101:-101]; st_ /= st_.std(); a = np.full((S, S, 3), 232, np.float32) + hgt[..., None] * 4.2 + np.minimum(st_, 0)[..., None] * [5, 6, 7]; w = np.clip(cloud(S, 24, 56) * .6 + cloud(S, 6, 57) * .4 - .9, 0, 1)[..., None]; a = a * (1 - w * .20) + np.array([150, 160, 162.]) * w * .20
    save('roughcast', a.clip(0, 255).astype(np.uint8), 82); g = soft(hgt, .8) * 2.4; dx, dy = np.roll(g, -1, 1) - np.roll(g, 1, 1), np.roll(g, -1, 0) - np.roll(g, 1, 0); N = np.dstack([-dx, dy, np.full_like(g, 2.2)]); N /= np.linalg.norm(N, axis=2, keepdims=True); save('roughcast_n', ((N[..., ::-1] * .5 + .5) * 255).clip(0, 255).astype(np.uint8), 84)
def speckled():
    S = 512; r = rs(3); a = np.full((S, S, 3), (186, 200, 206), np.float32) + cloud(S, 5, 71)[..., None] * 6
    for col, n, z in (((120, 134, 146), 5200, 2), ((222, 230, 232), 4200, 2), ((70, 78, 86), 2600, 1), ((150, 166, 184), 2600, 3)):
        for x, y in r.integers(0, S, (n, 2)): cv2.circle(a, (int(x), int(y)), int(r.integers(1, z + 1)), col, -1)
    save('speckled', cv2.GaussianBlur(a, (0, 0), .6).clip(0, 255).astype(np.uint8), 82)
def granito():
    """the stair's treads: pale stone chips ground flat in cement, from a step away an even warm grey (2013)"""
    S = 768; r = rs(23); a = np.full((S, S, 3), (190, 199, 204), np.float32) + cloud(S, 26, 211)[..., None] * 2.6 + cloud(S, 4, 212)[..., None] * 2.2
    for col, n, z in (((206, 213, 216), 3600, 3), ((172, 180, 186), 3000, 3), ((158, 170, 182), 1500, 2), ((138, 148, 156), 900, 2), ((216, 220, 221), 1500, 2), ((112, 122, 130), 260, 1)):
        for x, y in r.integers(0, S, (n, 2)): p = np.array([[x + math.cos(t) * r.uniform(.6, 1.) * (z + 1), y + math.sin(t) * r.uniform(.6, 1.) * (z + 1)] for t in np.arange(5) * 1.2566 + r.uniform(0, 6)]); cv2.fillPoly(a, [np.int32(p.round())], tuple(v + int(r.integers(-6, 7)) for v in col))
    save('granito', cv2.GaussianBlur(a, (0, 0), .8).clip(0, 255).astype(np.uint8), 84)
# ── cloth, clay ──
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
def paleboard(c, w, h):
    """the board that hung over the upper landing of the first stair on May 2014: a sheet of sky blue that pales downward, broader and narrower bands in it"""
    g = cairo.LinearGradient(0, 0, w * .10, h); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '#5f9aa8'), (.35, '#8fb8c4'), (.62, '#c4d6dc'), (1, '#e4e9ea'))]; c.set_source(g); c.paint()
    for x, b, q, o in ((0, .10, '#dfe8ea', .35), (.10, .05, '#a9c8d0', .5), (.155, .012, '#3f7f92', .35), (.24, .10, '#4a8a9c', .25), (.70, .16, '#2f6f84', .35), (.90, .10, '#7fb0bc', .3)): l = cairo.LinearGradient(0, 0, 0, h); r_, g_, b_ = hx(q); l.add_color_stop_rgba(0, r_, g_, b_, o); l.add_color_stop_rgba(1, r_, g_, b_, 0); c.set_source(l); c.rectangle(x * w, 0, b * w, h); c.fill()
def redboard(c, w, h):
    """the red and gold board over it, as calendars for the new year hang on: within a scalloped gold line ingots, coins, peaches and clouds (what is on the real one in their place is not drawn)"""
    c.set_source_rgb(*hx('#b3201c')); c.paint(); g = rs(214); gold = hx('#e3b44a')
    def edge(q): P = [((.5 + (x - .5) * q) * w, (.5 - (y - .5) * (1 - (1 - q) * w / h)) * h) for x, y in ARCH14]; c.new_path(); [c.line_to(*v) for v in P]; c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*gold); c.set_line_width(26); edge(1); c.stroke(); c.set_line_width(3); edge(.90); c.stroke()
    def cloud_(x, y, r, col):
        c.set_source_rgb(*hx(col)); [(c.arc(x + dx * r, y + dy * r, q * r, 0, 7), c.fill()) for dx, dy, q in ((0, 0, .7), (.8, .1, .55), (-.8, .15, .5), (.35, -.45, .5), (-.35, -.4, .45))]; c.set_source_rgb(*gold); c.set_line_width(2.4); spiral(c, x, y, r * .55, 0, 1.3); c.stroke()
    [cloud_(x * w, y * h, r * w, q) for x, y, r, q in ((.20, .24, .075, '#3f86a8'), (.80, .22, .080, '#e8dcc0'), (.17, .70, .060, '#e8dcc0'), (.84, .66, .066, '#3f86a8'))]
    for i in range(26): x, y = w * g.uniform(.24, .76), h * g.uniform(.60, .84); r = w * .040; c.save(); c.translate(x, y); c.new_path(); c.move_to(-r, -r * .2); c.curve_to(-r * .7, r * .8, r * .7, r * .8, r, -r * .2); c.curve_to(r * .5, r * .1, -r * .5, r * .1, -r, -r * .2); c.set_source_rgb(*hx(('#f0c85a', '#d99a2c', '#f7de8a')[i % 3])); c.fill(); c.arc(0, -r * .06, r * .42, math.pi, 0); c.fill(); c.restore()
    for x, y, r in ((.40, .47, .085), (.60, .47, .085), (.50, .38, .095)): c.set_source_rgb(*hx('#4f8a3a')); [(c.save(), c.translate(x * w, y * h + r * w * .5), c.rotate(a), c.scale(1, .36), c.arc(r * w * .9, 0, r * w * .7, 0, 7), c.restore(), c.fill()) for a in (-.3, 3.4)]; q = cairo.RadialGradient(x * w - r * w * .3, y * h - r * w * .3, 2, x * w, y * h, r * w); q.add_color_stop_rgb(0, *hx('#fbe6d0')); q.add_color_stop_rgb(1, *hx('#e0607a')); c.set_source(q); c.arc(x * w, y * h, r * w, 0, 7); c.fill()
    for x in (.30, .5, .70): c.set_source_rgb(*gold); c.arc(x * w, h * .185, w * .035, 0, 7); c.fill(); c.set_source_rgb(*hx('#b3201c')); c.rectangle(x * w - w * .009, h * .185 - w * .009, w * .018, w * .018); c.fill()
def leafsheet(c, w, h):
    """the sheet tied to the rail at the head of the stair (May 2014): white, leaves of a dull olive green, a few flowers drawn in thin grey lines"""
    c.set_source_rgb(*hx('#dcdde0')); c.paint(); q = cairo.LinearGradient(0, 0, w, h); q.add_color_stop_rgba(0, .55, .56, .60, .16); q.add_color_stop_rgba(.5, 1, 1, 1, .12); q.add_color_stop_rgba(1, .55, .56, .60, .10); c.set_source(q); c.paint(); g = rs(431)
    def leaf(x, y, r, k, a):
        t = np.linspace(0, 2 * math.pi, 60, endpoint=False); u = r * (1 + .13 * np.sin(2 * t + a) + .09 * np.sin(3 * t + 2 * a) + .04 * np.sin(5 * t)); c.save(); c.translate(x * w, y * h); c.rotate(a); c.scale(w, w * k); c.new_path(); [c.line_to(b * math.cos(v), b * math.sin(v)) for b, v in zip(u, t)]; c.close_path(); c.restore()
        q = cairo.RadialGradient(x * w, y * h, 1, x * w, y * h, r * w * 1.15); q.add_color_stop_rgb(0, *hx('#a3a05a')); q.add_color_stop_rgb(1, *hx('#7f8038')); c.set_source(q); c.fill(); c.set_source_rgba(.75, .74, .52, .5); c.set_line_width(1.6); [(c.move_to(x * w, y * h), c.line_to((x + r * .72 * math.cos(v)) * w, y * h + r * k * .72 * math.sin(v) * w), c.stroke()) for v in np.arange(7) * .9 + a]
    def bloom(x, y, r, n, foot):
        c.set_source_rgba(.52, .53, .50, .55); c.set_line_width(1.7)
        for i in range(n): a = 2 * math.pi * i / n + .2; c.save(); c.translate(x * w, y * h); c.rotate(a); c.new_path(); c.move_to(r * w * .16, 0); c.curve_to(r * w * .4, -r * w * .42, r * w * .95, -r * w * .34, r * w, 0); c.curve_to(r * w * .95, r * w * .34, r * w * .4, r * w * .42, r * w * .16, 0); c.stroke(); c.restore()
        c.set_source_rgba(.70, .60, .22, .8); c.arc(x * w, y * h, r * w * .10, 0, 7); c.fill(); c.set_source_rgba(.50, .54, .44, .55); c.set_line_width(2.2); c.move_to(x * w, (y + .02) * h); c.curve_to((x - .03) * w, (y + .12) * h, foot * w, .85 * h, foot * w, h); c.stroke()
    bloom(.285, .775, .098, 7, .19); bloom(.275, .59, .085, 8, .11); bloom(.13, .52, .050, 6, .115); bloom(.80, .60, .090, 7, .70); bloom(.62, .33, .070, 8, .60); leaf(.235, .235, .185, .80, .5); leaf(.565, .845, .066, .74, .3); leaf(.455, .935, .080, .66, -.5); leaf(.80, .17, .125, .82, 2.1); leaf(.93, .42, .055, .8, 1.2)
    c.set_source_rgb(*hx('#7d2430')); c.rectangle(.205 * w, .955 * h, .065 * w, .016 * h); c.fill()
def boards14(c, w, h):
    for f, a, b in ((paleboard, 0, 660), (redboard, 660, 1100), (leafsheet, 1100, 1500)): c.save(); c.translate(w * a / 1500, 0); c.rectangle(0, 0, w * (b - a) / 1500, h); c.clip(); f(c, w * (b - a) / 1500, h); c.restore()
def railwood():
    """the wood of the stair's hand rail and posts: dark brown with a breath of red, long fine streaks, worn a little paler here and there (6/7/2014, May 2014)"""
    H, W = 256, 512; n = lambda sx, sy, k: (lambda g: g / g.std())(cv2.GaussianBlur(np.tile(rs(k).normal(0, 1, (H, W)).astype(np.float32), (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[H:2 * H, W:2 * W]); a = n(60, 1.1, 81) * .9 + n(110, 4, 82) * 1.0 + n(14, .8, 83) * .45 + n(40, 14, 84) * .6
    c = np.array([32, 38, 49], np.float32) * (1 + .11 * a[..., None]) + np.array([-1, .5, 3], np.float32) * n(70, 9, 85)[..., None]; save('railwood', c.clip(4, 190).astype(np.uint8), 84)
def stepfront():
    """the front of the lowest step, 0.97 m by 12 cm, under its band of stone (6/7/2014): white plaster gone grey and green, broken away in places down to the cement, a dirty line along the floor"""
    H, W = 128, 1024; Y = np.linspace(0, 1, H, dtype=np.float32)[:, None]; n = lambda s_, k: cloud(1100, s_, k)[:H, :W]; a = np.ones((H, W, 3), np.float32) * np.array([196, 206, 206], np.float32); lay = lambda w, c: a * (1 - w[..., None]) + np.array(c, np.float32) * w[..., None]
    a = lay(np.clip(.30 + .22 * n(46, 901) + .10 * n(12, 902), 0, .75), (150, 166, 164)); a = lay(np.clip((n(22, 903) * .8 + n(6, 904) * .5 + (Y - .45) * 1.5 - .95) / .5, 0, 1) * .62, (112, 126, 130)); a = lay(np.clip((n(9, 905) * .8 + n(3, 906) * .4 - 1.75) / .3, 0, 1) * .7, (88, 98, 102)); a = lay(np.clip((Y - .90) / .10, 0, 1) * (.55 + .2 * n(14, 907)).clip(0, .9), (60, 68, 70)); a = lay(np.clip((.07 - Y) / .07, 0, 1) * .5, (96, 106, 108)); a += (n(1.2, 908) * 5)[..., None]; save('stepfront', a.clip(0, 255).astype(np.uint8), 82)
def oldmat(c, w, h):
    """the worn mat under the stair (6/7/2014): sand and brown, broad leaves that curl into one another"""
    c.set_source_rgb(*hx('#a48a5e')); c.paint(); g = rs(706)
    for i in range(150):
        x, y, r, a = g.uniform(0, w), g.uniform(0, h), g.uniform(.05, .11) * w * 1.6, g.uniform(0, 6.28); c.save(); c.translate(x, y); c.rotate(a); c.new_path(); c.move_to(-r, 0); c.curve_to(-r * .4, -r * .62, r * .5, -r * .55, r, 0); c.curve_to(r * .4, r * .10, -r * .3, r * .22, -r, 0); c.set_source_rgba(*hx(('#5e4326', '#cdb98e', '#7d5f36', '#3f2c1a')[i % 4]), .82); c.fill(); c.restore()
    c.set_source_rgba(*hx('#4a3a26'), .8); c.set_line_width(w * .035); c.rectangle(w * .03, w * .03, w * .94, h - w * .06); c.stroke()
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
ALL = dict(iron=lambda: (iron('doorscroll', 320, 800, '#e9e7dc', doorscroll2, 6), iron('transom', 480, 320, '#e9e7dc', transom2, 6.5), iron('grille', 1040, 900, '#ece8dc', grille2, 9), iron('ventiron', 1024, 384, '#ffffff', ventiron, 7), iron('keyfrieze', 1024, 176, '#ffffff', keyfrieze, 13), iron('bracket', 512, 256, '#ffffff', bracket, 14)),
 stone=lambda: (stonefloor(), roughcast(), speckled(), granito()), stair=lambda: (sheet('boards14', 1500, 450, boards14, 83), sheet('oldmat', 420, 1500, oldmat, 78), railwood(), stepfront()), cloth=lambda: rug(), clay=lambda: (crackle(), bluewhite()), tiles=lambda: (tiles('creamtile40', 3, 1023, ['#dcdad0', '#d9d7cd', '#dedcd3'], '#b5b0a4', 5, 1.6, 2, 1.2), yardtile(), yardcement(), roofred(), parapet(), sheet('shutters', 640, 400, shutters, 84), sheet('shutters_open', 640, 400, lambda c, w, h: shutters(c, w, h, True), 84), tilework('fig_brown', '#b18f4e', '#a98544', '#4f3820', '#dfd0a2', 4), lichen()), sheets=lambda: ([stitched(i) for i in range(4)], sheet('dvd', 640, 380, dvd, 88), [save(n, grain(cv2.GaussianBlur(arr((lambda q: (f(q[1], w, h), q[0])[1])(surf(w, h))), (0, 0), b), 5, 1.1, 7), 84) for n, f, w, h, b in (('collage', collage2, 1180, 720, 2.1), ('pairframe', pairframe, 480, 340, 1.9), ('portrait', portrait, 240, 330, 1.7))], sheet('rockart', 480, 290, rockart), sheet('sketch', 300, 330, sketch), sheet('lotus', 320, 760, lotus), sheet('bonsai', 340, 860, bonsai), sheet('bankcal', 360, 520, bankcal), sheet('officecal', 480, 460, officecal)))
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]; print(sorted(f for f in os.listdir(OUT) if os.path.getmtime(f'{OUT}/{f}') > __import__('time').time() - 90))
