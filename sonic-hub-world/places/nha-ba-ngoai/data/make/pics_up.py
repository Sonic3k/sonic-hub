"""python3 pics_up.py [name …] : what the things in the two bedrooms above wear, drawn after the family's photographs of them (2003, January 2016, February 2018), never cut from them:
mats of foam printed as wood, spreads and mattresses with their flowers, rugs, a reed mat, figured glass, a cartoon of our own on the television. pics.py and pics_more.py have the rest and the brushes"""
import sys; from pics_more import *
def around(S, x, y): return [(x + ox, y + oy) for ox in (-S, 0, S) for oy in (-S, 0, S) if -S * .4 < x + ox < S * 1.4 and -S * .4 < y + oy < S * 1.4]
def scattered(S, d, seed, tries=5000):
    r = rs(seed); P = []
    for _ in range(tries):
        p = r.uniform(0, S, 2)
        if all(min(abs(p[0] - q[0]), S - abs(p[0] - q[0])) ** 2 + min(abs(p[1] - q[1]), S - abs(p[1] - q[1])) ** 2 > d * d for q in P): P.append(p)
    return P
def bloom(c, x, y, R, cols, heart, n=5, t0=0., layers=2):
    """an open flower: petals that overlap, darker toward the heart, a line down each"""
    for l in range(layers):
        q = R * (1 - .34 * l)
        for k in range(n):
            t = t0 + l * .6 + k * 2 * math.pi / n; c.save(); c.translate(x, y); c.rotate(t); g = cairo.RadialGradient(q * .1, 0, q * .05, q * .45, 0, q * .62); g.add_color_stop_rgb(0, *hx(cols[1])); g.add_color_stop_rgb(1, *hx(cols[0])); c.set_source(g); c.move_to(0, 0); c.curve_to(q * .20, -q * .52, q * .92, -q * .56, q, 0); c.curve_to(q * .92, q * .56, q * .20, q * .52, 0, 0); c.fill_preserve(); c.set_source_rgba(*hx(cols[1]), .55); c.set_line_width(max(1, R * .022)); c.stroke(); c.restore()
    c.set_source_rgb(*hx(heart)); c.arc(x, y, R * .16, 0, 7); c.fill()
def leaflet(c, x, y, t, L, w, col, vein=None):
    c.save(); c.translate(x, y); c.rotate(t); c.move_to(0, 0); c.curve_to(L * .25, -w, L * .75, -w * .85, L, 0); c.curve_to(L * .75, w * .85, L * .25, w, 0, 0); c.set_source_rgb(*hx(col)); c.fill()
    if vein: c.set_source_rgb(*hx(vein)); c.set_line_width(1.4); c.move_to(L * .05, 0); c.line_to(L * .92, 0); c.stroke()
    c.restore()
def woven(a, k=.07, s=2, seed=1):
    """threads over and under, seen from near"""
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; q = np.where(((xx // s) + (yy // s)) % 2, 1 + k, 1 - k); return (a.astype(np.float32) * q[..., None] * (1 + .03 * np.random.default_rng(seed).normal(0, 1, (h, w, 1)))).clip(0, 255).astype(np.uint8)
def foammat():
    """four mats, locked by their teeth, each printed as brown wood, the grain all one way: along the room, as in the picture of 2016"""
    S = 1024; q = S // 2; a = np.zeros((S, S, 3), np.float32); r = rs(401); yy, xx = np.mgrid[0:q, 0:q].astype(np.float32); streaks = lambda x, y, k: (lambda g: k * g / g.std())(cv2.GaussianBlur(r.normal(0, 1, (q, q)).astype(np.float32), (0, 0), x, sigmaY=y))
    for i in range(2):
        for j in range(2):
            g = streaks(1.0, 40, .026) + streaks(4.0, 160, .032) + streaks(15, 420, .036); g = cv2.remap(g, xx + 5 * np.sin(yy / q * 5.1 + i * 2 + j), yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); t = np.array([(92, 128, 171), (95, 132, 175), (90, 125, 167), (96, 134, 178)][i * 2 + j], np.float32) * (1 + g[..., None] * np.array([1.12, 1.04, .94], np.float32)); dark = np.clip(-g - .070, 0, .2)[..., None]; a[i * q:(i + 1) * q, j * q:(j + 1) * q] = t * (1 - dark * 1.1)
    J = np.zeros((S, S), np.float32); T = q / 13.
    def edge(pos, up):
        P = [(0, 0)]
        for k in range(26): x = k * T; s = 1 if k % 2 else -1; P += [(x + T * .10, s * 6), (x + T * .90, s * 6)]
        P.append((S, 0)); return np.array([((pos + v) % S if not up else u, u if not up else (pos + v) % S) for u, v in P])
    for pos in (0, q):
        for up in (True, False):
            P = edge(pos, up)
            if pos: cv2.polylines(J, [np.round(P * 8).astype(np.int32)], False, 1, 2, cv2.LINE_AA, 3)
    # the joints at the picture's rim, half on either side
    K = J.copy(); J = np.maximum(J, np.maximum(np.roll(K, q, 0), np.roll(K, q, 1))); J = cv2.GaussianBlur(J, (0, 0), .8); hi = np.roll(J, (3, 3), (0, 1)); a = a * (1 - .38 * J[..., None]) + 18 * np.clip(hi - J, 0, 1)[..., None]; a *= 1 + .05 * cloud(S, 40, 402)[..., None]; save('foammat', np.rot90(a.clip(0, 255).astype(np.uint8)).copy(), 80)
def redcloth():
    """the spread of the bed in the corner: large pale flowers on red"""
    S = 640; s, c = surf(S, S, '#c2384a'); r = rs(411)
    for i, (x, y) in enumerate(scattered(S, 118, 412)):
        t0, R = r.uniform(0, 6), r.uniform(52, 68); L = [(r.uniform(0, 6.3), r.uniform(.8, 1.2)) for _ in range(5)]
        for u, v in around(S, x, y): [leaflet(c, u + math.cos(t) * R * .7, v + math.sin(t) * R * .7, t + .3, R * .95 * z, R * .22, ('#e08c92', '#a52a3c', '#d9707c')[k % 3], '#c2384a') for k, (t, z) in enumerate(L)]; bloom(c, u, v, R, [('#f1cfcb', '#d6606e'), ('#efd9d0', '#cc4a5c'), ('#eec0be', '#c03c50')][i % 3], '#e8b46a', 6, t0)
    save('redcloth', woven(arr(s), .035, 1, 41), 82)
def nemvang():
    """the mattress that stands against the wall: satin the colour of old gold, quilted in upright bars with round tops, no two rows of them level; pale squares with a sprig of three leaves"""
    S = 768; n, m = 12, 5; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); w, h = S / n, S / m; co = np.floor(xx / w).astype(int); off = np.array([0, .55, .22, .78, .40, .95, .12, .66, .30, .85, .47, .70], np.float32)[co % n]; u = (xx / w) % 1 * 2 - 1; v = (yy / h + off) % 1
    top = .17 * (1 - np.sqrt(np.clip(1 - (u * .96) ** 2, 0, 1))); H = (1 - np.abs(u) ** 3.2) ** .6 * np.clip((v - top) / .045, 0, 1) ** .7 * (1 - .30 * v); H = cv2.GaussianBlur(np.tile(H, (3, 3)), (0, 0), 1.9)[S:2 * S, S:2 * S]; gy, gx = np.gradient(np.tile(H, (3, 3))); relief = (1.35 * gy + .55 * gx)[S:2 * S, S:2 * S]
    r = rs(431); fibre = cv2.GaussianBlur(np.tile(r.normal(0, 1, (S, S)).astype(np.float32), (3, 1)), (0, 0), .8, sigmaY=16)[S:2 * S]; a = np.full((S, S, 3), (73, 147, 159), np.float32) * (1 + .035 * (fibre / fibre.std())[..., None])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(s)
    for x in (S * .25, S * .75):
        for y in (S * .25, S * .75):
            k = 86; c.save(); c.translate(x, y); e = 9; c.new_path(); [c.arc(sx * (k - e), sy * (k - e), e, a0, a0 + math.pi / 2) for sx, sy, a0 in ((1, -1, -math.pi / 2), (1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi))]; c.close_path(); c.set_source_rgba(*hx('#cfc48c'), .96); c.fill_preserve(); c.set_source_rgba(*hx('#8b8248'), .8); c.set_line_width(3); c.stroke()
            c.set_source_rgb(*hx('#7d7640')); c.set_line_width(3); c.move_to(-54, 62); c.curve_to(-40, 34, -18, 18, -4, 4); c.stroke(); c.set_line_width(1.6); c.move_to(-66, 48); c.curve_to(-48, 28, -30, 16, -10, 8); c.stroke()
            [leaflet(c, x_, y_, t, L, b, '#9c9458', '#736c38') for x_, y_, t, L, b in ((-2, 2, -1.18, 74, 27), (0, 6, .34, 76, 27), (-16, 2, -2.75, 52, 21))]; c.restore()
    b = arr(s, True).astype(np.float32); al = b[..., 3:] / 255; a = a * (1 - al) + b[..., :3] * al; save('nemvang', (a * (1 + np.clip(relief, -.16, .22)[..., None] * (1 - .35 * al))).clip(0, 255).astype(np.uint8), 80)
def nemdo():
    """the mattress of 2003 that stood in the same place: grey-buff sprays of flowers on a red gone brown"""
    S = 640; s, c = surf(S, S, '#4a2428'); r = rs(421)
    for _ in range(420):
        x, y, t = r.uniform(0, S), r.uniform(0, S), r.uniform(0, 6.3); L = r.uniform(18, 46); col = ('#6e3434', '#7a4a42', '#5c3a3a', '#8a5a4a')[int(r.integers(4))]
        for u, v in around(S, x, y): c.set_source_rgb(*hx(col)); c.set_line_width(2.2); c.move_to(u, v); c.curve_to(u + math.cos(t) * L * .4, v + math.sin(t) * L * .4, u + math.cos(t + .8) * L * .8, v + math.sin(t + .8) * L * .8, u + math.cos(t + 1.3) * L, v + math.sin(t + 1.3) * L); c.stroke()
    for i, (x, y) in enumerate(scattered(S, 150, 422)):
        t0, R = r.uniform(0, 6), r.uniform(46, 60)
        for u, v in around(S, x, y): [(leaflet(c, u + math.cos(t0 + w) * R * .5, v + math.sin(t0 + w) * R * .5, t0 + w + .5, R * 1.05, R * .30, ('#7d7468', '#968b7c')[j % 2], '#4a2428')) for j, w in enumerate((0, 2.3, 4.4))]; bloom(c, u, v, R, [('#a0948a', '#6a4644'), ('#b0a498', '#7a5650')][i % 2], '#5a3030', 6, t0, 3)
    save('nemdo', woven(arr(s), .05, 2, 42), 80)
def flowerheap():
    """the folded blanket: many small bright flowers and leaves close together, on pale blue"""
    S = 512; s, c = surf(S, S, '#8e9cb4'); r = rs(431); P = scattered(S, 58, 432)
    for i, (x, y) in enumerate(P):
        t0, R = r.uniform(0, 6), r.uniform(26, 40); q = [('#d8455a', '#a42a3e'), ('#e8b0b4', '#c86a78'), ('#e6d6c4', '#c8a07a'), ('#c43a3a', '#8a2430'), ('#6f86b0', '#46608c')][i % 5]
        for u, v in around(S, x, y): [leaflet(c, u, v, t0 + k * 1.57, R * 1.5, R * .30, ('#6f8f6a', '#4f7458')[k % 2], '#8fae86') for k in range(4)]; bloom(c, u, v, R, q, '#e8c468', 5, t0)
    save('flowerheap', woven(arr(s), .04, 1, 43), 82)
def rugdark():
    """a woven rug, grey gone brown: a border of teeth, rows of lozenges in the field"""
    W, H = 768, 512; s, c = surf(W, H, '#5a5452'); r = rs(441)
    def teeth(x0, y0, x1, y1, n, d, col, lw):
        c.set_source_rgb(*hx(col)); c.set_line_width(lw); L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; c.move_to(x0, y0)
        for k in range(1, 2 * n + 1): t = k / (2 * n) * L; s_ = d if k % 2 else 0; c.line_to(x0 + ux * t - uy * s_, y0 + uy * t + ux * s_)
        c.stroke()
    for d, col, lw in ((16, '#8f8a84', 8), (30, '#6e3a40', 6), (74, '#8a847c', 5)): c.set_source_rgb(*hx(col)); c.set_line_width(lw); c.rectangle(d, d, W - 2 * d, H - 2 * d); c.stroke()
    for y in (44, H - 44 - 18): teeth(34, y, W - 34, y, 22, 18, '#9a8f8c', 4)
    for x in (62, W - 44): teeth(x, 34, x, H - 34, 14, 18, '#9a8f8c', 4)
    for i in range(7):
        for j in range(4):
            x, y = 132 + i * 84, 122 + j * 90; c.set_source_rgb(*hx(('#77605e', '#6a6e78', '#7d766c')[(i + j) % 3])); c.move_to(x, y - 34); c.line_to(x + 36, y); c.line_to(x, y + 34); c.line_to(x - 36, y); c.close_path(); c.fill(); c.set_source_rgb(*hx('#a09890')); c.set_line_width(2.4); c.move_to(x, y - 22); c.line_to(x + 23, y); c.line_to(x, y + 22); c.line_to(x - 23, y); c.close_path(); c.stroke(); bloom(c, x, y, 13, ('#a07a78', '#6a3a40'), '#c0b8a8', 5, i + j, 1)
    save('rugdark', woven(arr(s), .09, 2, 44), 80)
def reedmat():
    """a mat of split reed gone brown with use: bands across it, plum at their edges, in them blocks of red and ochre and short dark dashes by turns"""
    W, H = 1024, 512; a = np.full((H, W, 3), (62, 108, 160), np.float32); r = rs(451); a *= (1 + .09 * np.repeat(r.normal(0, 1, (H, 1)), W, 1) + .05 * cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 8, sigmaY=.6) * 6)[..., None]
    C = {k: np.array(hx(v))[::-1] * 255 for k, v in dict(plum='#41202c', red='#8c2f28', ochre='#bd7a2c', dark='#2c3426').items()}; put = lambda b, y0, y1, x0, x1, c, k=.80: b.__setitem__((slice(y0, y1), slice(x0, x1)), b[y0:y1, x0:x1] * (1 - k) + C[c] * k)
    for x0 in (96, 480, 864):
        w = 100; b = a[:, x0 - w // 2:x0 + w // 2]; put(b, 0, H, 0, 17, 'plum'); put(b, 0, H, w - 17, w, 'plum')
        for n, y in enumerate(range(0, H, 7)):
            put(b, y, y + 7, 39, 61, 'red' if n % 4 < 2 else 'ochre', .78)
            for u, v, o in ((17, 39, 0), (61, 83, 2)): put(b, y, y + 7, u, v, 'ochre', .62) if (n + o) % 4 < 2 else [put(b, y, y + 3, q, q + 8, 'dark', .85) for q in range(u, v - 6, 11)]
    xx = np.arange(W); a *= (1 - .16 * (xx % 7 == 0))[None, :, None]; save('reedmat', a.clip(0, 255).astype(np.uint8), 80)
def kinhhoa():
    """window glass pressed with a fine square net and pale flowers: it lets the day through and no shapes"""
    S = 512; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); a = np.full((S, S, 3), (206, 220, 222), np.float32); a *= (1 + .018 * np.sign(np.sin(xx / 16 * 2 * np.pi)) * np.sign(np.sin(yy / 16 * 2 * np.pi)))[..., None]; a[(xx % 16 < 2) | (yy % 16 < 2)] *= .95; s, c = surf(S, S, '#000000')
    for i, (x, y) in enumerate(scattered(S, 150, 461)): [bloom(c, u, v, 46, ('#ffffff', '#9a9a9a'), '#707070', 6, i, 2) for u, v in around(S, x, y)]
    f = cv2.GaussianBlur(arr(s).astype(np.float32), (0, 0), 1.6)[..., :1] / 255; a = a * (1 + .05 * (f - .3)) * (1 + .010 * cloud(S, 30, 462)[..., None]); save('kinhhoa', a.clip(0, 255).astype(np.uint8), 80)
def rosettes():
    """black cloth printed with white rings of petals"""
    S = 256; s, c = surf(S, S, '#16151a')
    for x, y in scattered(S, 62, 471):
        for u, v in around(S, x, y): [(c.set_source_rgb(*hx('#c9c7c4')), c.arc(u + math.cos(k * 1.047) * 13, v + math.sin(k * 1.047) * 13, 7.5, 0, 7), c.fill()) for k in range(6)]; c.set_source_rgb(*hx('#16151a')); c.arc(u, v, 7, 0, 7); c.fill()
    save('rosettes', arr(s), 82)
def toon(c, W, H):
    """a cartoon that is nobody's: a round fish with a hat looks at a star at the bottom of a green sea"""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('#0f6d78')); g.add_color_stop_rgb(.7, *hx('#0a3f56')); g.add_color_stop_rgb(1, *hx('#07263a')); c.set_source(g); c.paint(); r = rs(481)
    for i in range(6): c.set_source_rgba(.75, 1, .95, .07); x = W * (.05 + .17 * i); c.move_to(x, 0); c.line_to(x + W * .09, 0); c.line_to(x - W * .06, H); c.line_to(x - W * .20, H); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#c9a45a')); c.move_to(0, H); c.line_to(0, H * .84); c.curve_to(W * .3, H * .76, W * .6, H * .90, W, H * .80); c.line_to(W, H); c.close_path(); c.fill()
    for i in range(9): x = W * (.03 + i * .118); c.set_source_rgb(*hx(('#2f9a5a', '#3fb87a', '#1f7a4a')[i % 3])); c.set_line_width(W * .014); c.move_to(x, H * .88); c.curve_to(x + W * .03, H * .76, x - W * .03, H * .68, x + W * .012, H * (.50 + .10 * (i % 3))); c.stroke()
    x, y, k = W * .40, H * .46, H * .22; c.set_source_rgb(*hx('#f08a2a')); c.save(); c.translate(x, y); c.scale(1.25, 1); c.arc(0, 0, k, 0, 7); c.restore(); c.fill(); c.move_to(x - k * 1.1, y); c.line_to(x - k * 2.0, y - k * .8); c.line_to(x - k * 1.75, y); c.line_to(x - k * 2.0, y + k * .8); c.close_path(); c.fill(); c.set_source_rgb(*hx('#ffd23a')); c.move_to(x - k * .5, y - k * .85); c.curve_to(x - k * .2, y - k * 1.6, x + k * .5, y - k * 1.5, x + k * .5, y - k * .85); c.close_path(); c.fill()
    for i in (-1, 0, 1): c.set_source_rgba(1, .85, .55, .8); c.set_line_width(k * .12); c.arc(x - k * .35 + i * k * .42, y, k * .75, -.7, .7); c.stroke()
    c.set_source_rgb(1, 1, 1); c.arc(x + k * .62, y - k * .22, k * .34, 0, 7); c.fill(); c.set_source_rgb(.05, .08, .12); c.arc(x + k * .72, y - k * .20, k * .16, 0, 7); c.fill(); c.set_line_width(k * .07); c.arc(x + k * .78, y + k * .22, k * .30, .3, 2.0); c.stroke()
    c.set_source_rgb(*hx('#e8486a')); X, Y, q = W * .78, H * .70, H * .13; c.move_to(X, Y - q); [c.line_to(X + math.cos(-1.571 + i * .628) * q * (.45 if i % 2 else 1), Y + math.sin(-1.571 + i * .628) * q * (.45 if i % 2 else 1)) for i in range(1, 10)]; c.close_path(); c.fill(); c.set_source_rgb(1, 1, 1); [(c.arc(X + s * q * .20, Y - q * .1, q * .13, 0, 7), c.fill()) for s in (-1, 1)]
    for i in range(14): c.set_source_rgba(.85, 1, 1, .55); c.set_line_width(2); c.arc(W * r.uniform(.5, .98), H * r.uniform(.05, .55), H * r.uniform(.008, .03), 0, 7); c.stroke()
def tweed():
    """the cushion of the bent-wood chair: threads of dark and light brown, no two alike, over and under"""
    S = 384; r = rs(441); q = 4; n = S // q; C = np.array([(40, 48, 58), (52, 62, 76), (66, 80, 98), (92, 112, 134), (34, 38, 44)], np.float32); P = [.30, .30, .22, .06, .12]; warp, weft = C[r.choice(5, n, p=P)], C[r.choice(5, n, p=P)]; over = (np.add.outer(np.arange(n), np.arange(n)) // 1) % 2 == 0; a = np.where(over[..., None], warp[None], weft[:, None]); slub = r.random((n, n)); a = np.where((slub > .93)[..., None], C[3] * .9, a)
    a = np.repeat(np.repeat(a, q, 0), q, 1); yy, xx = np.mgrid[0:S, 0:S]; b = np.repeat(np.repeat(over, q, 0), q, 1); u = np.where(b, xx % q, yy % q) - (q - 1) / 2; a *= (1.10 - .16 * np.abs(u))[..., None]; a = cv2.GaussianBlur(a, (0, 0), .7) * (1 + .05 * r.normal(0, 1, (S, S, 1))); save('tweed', a.clip(0, 255).astype(np.uint8), 78)
UPS = dict(tweed=tweed, foammat=foammat, redcloth=redcloth, nemvang=nemvang, nemdo=nemdo, flowerheap=flowerheap, rugdark=rugdark, reedmat=reedmat, kinhhoa=kinhhoa, rosettes=rosettes, toon=lambda: sheet('toon', 512, 384, toon, 84))
if __name__ == '__main__': [UPS[n]() for n in (sys.argv[1:] or UPS)]
