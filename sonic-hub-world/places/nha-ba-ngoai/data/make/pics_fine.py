"""python3 pics_fine.py [name …] : what was drawn a second time at the end of December 2026 with the photographs held beside it: the plush mats of the carved seats, the cloth under the glass in its two states, the paper lace on the little stand, the patterned
cement tile of the grandmother's floor, the cloth of the big sofa. Drawn, never cut from a photograph. The brushes are those of pics.py"""
import sys; from pics import *
rs = lambda n: np.random.default_rng(n)
def bloom(c, x, y, r, tones, seed, n=(7, 6, 5), edge=.28):
    """a rose seen from above, petal over petal: tones: outer, middle, heart, line"""
    g = rs(seed)
    for q, (m, f) in enumerate(zip(n, (1., .70, .40))):
        for i in range(m):
            a = i / m * 6.283 + q * .5 + g.normal(0, .08); px, py = x + math.cos(a) * r * f * .46, y + math.sin(a) * r * f * .46; c.save(); c.translate(px, py); c.rotate(a); c.scale(r * f * .52, r * f * (.50 + .10 * g.random())); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*[min(1, v * g.uniform(.93, 1.06)) for v in hx(tones[q])]); c.fill_preserve(); c.set_source_rgba(*hx(tones[3]), .55); c.set_line_width(max(1., r * .05)); c.stroke()
    c.set_source_rgb(*hx(tones[3])); c.arc(x, y, r * .10, 0, 6.3); c.fill()
def leaf2(c, x, y, a, L, w, col, al=.95):
    c.save(); c.translate(x, y); c.rotate(a); c.move_to(0, 0); c.curve_to(L * .3, -w, L * .7, -w, L, 0); c.curve_to(L * .7, w, L * .3, w, 0, 0); c.set_source_rgba(*hx(col), al); c.fill(); c.restore()
def shag(a, k, seed, mask):
    """plush: tufts that lie every way, long at the rim (mask 1), shorn in the field (0)"""
    S = a.shape[0]; r = rs(seed); o = a.astype(np.float32); g = np.zeros((S, S), np.float32)
    for th in np.linspace(0, np.pi, 7)[:-1]:
        n = r.normal(0, 1, (S, S)).astype(np.float32); K = np.zeros((13, 13), np.float32); d = np.array([math.cos(th), math.sin(th)]); cv2.line(K, tuple(int(round(v)) for v in 6 - d * 5), tuple(int(round(v)) for v in 6 + d * 5), 1., 1); g += cv2.filter2D(n, -1, K / K.sum()) * cloud(S, 11, seed + int(th * 100)).clip(0, 2)
    g /= g.std(); f = cloud(S, 1.3, seed + 7); return o * (1 + k * mask[..., None] * g[..., None] + .055 * (1 - mask[..., None]) * f[..., None])
def mat(name, rim, field_, tips, blooms, leafs, box, seed):
    """a seat's mat, 54 x 50 cm: a deep shaggy rim, a paler field with a scalloped edge tinted by turns, in its middle a rose between two others among leaves"""
    S = 640; s, c = surf(S, S, rim); x0, y0, x1, y1 = [v * S for v in box]; m, cm = surf(S, S, '#000000'); nx, ny = 11, 9
    P = [(x0 + (x1 - x0) * (i + .5) / nx, y) for y in (y0, y1) for i in range(nx)] + [(x, y0 + (y1 - y0) * (i + .5) / ny) for x in (x0, x1) for i in range(ny)]
    for k, (x, y) in enumerate(P): c.set_source_rgb(*hx(tips[k % len(tips)])); c.arc(x, y, S * .036, 0, 6.3); c.fill(); cm.set_source_rgb(1, 1, 1); cm.arc(x, y, S * .036, 0, 6.3); cm.fill()
    for k, (x, y) in enumerate(P): c.set_source_rgb(*hx(field_)); c.arc(x + (S / 2 - x) * .045, y + (S / 2 - y) * .045, S * .031, 0, 6.3); c.fill()
    for q in (c, cm): q.rectangle(x0 - S * .004, y0 - S * .004, x1 - x0 + S * .008, y1 - y0 + S * .008); q.set_source_rgb(*(hx(field_) if q is c else (1, 1, 1))); q.fill()
    g = rs(seed); mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    for i in range(15): a = i / 15 * 6.283 + g.normal(0, .1); q = S * g.uniform(.055, .10); leaf2(c, mx + math.cos(a) * q * 1.35, my + math.sin(a) * q * .85, a + g.normal(0, .35), S * g.uniform(.060, .095), S * .020, leafs[i % len(leafs)])
    for dx, dy, r, t in blooms: bloom(c, mx + dx * S, my + dy * S, r * S, t, seed + int(dx * 100) + 50)
    for i in range(10): a = i * .628 + .3; q = .205 + .03 * (i % 2); x, y = mx + math.cos(a) * q * S * 1.05, my + math.sin(a) * q * S * .80; leaf2(c, x, y, a + 1.2, S * .026, S * .009, leafs[1], .8); c.set_source_rgba(*hx(blooms[0][3][1]), .85); c.arc(x, y, S * .010, 0, 6.3); c.fill()
    a = cv2.GaussianBlur(arr(s), (0, 0), 1.7); w = 1 - cv2.GaussianBlur(arr(m)[..., 0], (0, 0), 2.5).astype(np.float32) / 255; o = shag(a, .30, seed, w); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); d = cv2.distanceTransform((w > .5).astype(np.uint8), cv2.DIST_L2, 5); o *= (1 - .22 * np.exp(-(d / 9.) ** 2) * (w > .5))[..., None]; save(name, o.clip(0, 255).astype(np.uint8), 84)
RED = lambda: mat('matred', '#6f0d1a', '#e7dfca', ('#a9b9c6', '#d8a3a8', '#e2d09c', '#c2c9b4'), ((-.115, .012, .068, ('#e4cf9e', '#d9bb80', '#c79a5c', '#a88248')), (.118, .006, .066, ('#e4cf9e', '#d9bb80', '#c79a5c', '#a88248')), (0, -.004, .090, ('#e8bfbc', '#dc8f94', '#bb3b4e', '#9a2f40'))), ('#6f8557', '#8a9c69', '#5a7049'), (.185, .19, .815, .805), 503)
GREEN = lambda: mat('matgreen', '#6fae8a', '#dfe3cf', ('#c9d8c0', '#e0c8a8', '#b9d2bd', '#d8d9b4'), ((-.105, .03, .075, ('#d9a880', '#c47f55', '#a85a36', '#8a4a2e')), (.11, .035, .070, ('#d9a880', '#c47f55', '#a85a36', '#8a4a2e')), (.0, -.03, .098, ('#d39a72', '#bd6e47', '#9c4c30', '#7f3f28'))), ('#7c8f5a', '#93a56e', '#667a4a'), (.15, .16, .85, .84), 505)
def undercloth(name, rose):
    """the cloth under the glass, 96 x 43 cm: printed plastic, cream, in small squares with a chain between them, each with a rosette in a lozenge; on it an oval of silver-grey lace. rose: the red thread one saw in its middle until about 2013"""
    W, H = 1792, 808; q = W / 12.; s, c = surf(W, H, '#e9e6da'); g = rs(21); L = '#a8987a'; c.set_line_cap(cairo.LINE_CAP_ROUND)
    def line(col, w, al=1.): c.set_source_rgba(*hx(col), al); c.set_line_width(w)
    for j in range(-1, 7):
        for i in range(13):
            x, y = i * q, H / 2 + (j - 3) * q + q * .5; m = q / 2; line(L, 1.5, .75)
            for z in (-1, 1):                                                                 # the chain: two lines that cross and cross again
                for up in (0, 1):
                    P = [(t * q, z * q * .030 * math.sin(t * math.pi * 4)) for t in np.linspace(0, 1, 33)]; c.new_path(); [(c.line_to if k else c.move_to)(*((x + a, y + b) if up else (x + b, y + a))) for k, (a, b) in enumerate(P)]; c.stroke()
            cx, cy = x + m, y + m; r = q * .40; line(L, 1.4, .70); c.rectangle(cx - r, cy - r, 2 * r, 2 * r); c.stroke()
            if (i + j) % 2: c.move_to(cx, cy - r); [c.line_to(cx + a * r, cy + b * r) for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))]; c.stroke()
            for k in range(6 if (i + j) % 2 else 8): a = k * 6.283 / (6 if (i + j) % 2 else 8) + .3; rr = r * (.23 if (i + j) % 2 else .36); c.new_path(); c.arc(cx + math.cos(a) * rr, cy + math.sin(a) * rr, rr * .62, 0, 6.3); line('#b8a888', 1.6, .75); c.stroke()
            for sx in (-1, 1):
                for sy in (-1, 1): line('#b8a888', 1.3, .7); [(c.move_to(cx + sx * r * .92, cy + sy * r * .92), c.line_to(cx + sx * r * (.92 - .30 * math.cos(t)), cy + sy * r * (.92 - .30 * math.sin(t))), c.stroke()) for t in (.3, .785, 1.27)]
    # the oval: silver thread, a ground of small rings, a border of flowers and leaves, feathers toward the middle
    cx, cy, A, B = W * .50, H * .50, W * .388, H * .420; el = lambda f, t: (cx + A * f * math.cos(t), cy + B * f * math.sin(t))
    def oval(f, scal=0.): c.new_path(); [(c.line_to if k else c.move_to)(*el(f + scal * abs(math.sin(k * math.pi * 26 / 416)), k / 416 * 6.2832)) for k in range(417)]
    oval(.975, .025); c.set_source_rgba(*hx('#c3cccd' if rose else '#b3b6b0'), .93); c.fill(); oval(.975, .025); line('#eef2f1', 3.2); c.stroke()
    for f in np.linspace(.62, .95, 6):
        n = int(150 * f); [(c.new_path(), c.arc(*el(f, (k + .5 * (int(f * 100) % 2)) / n * 6.2832), 6.2, 0, 6.3), line('#e6ecec', 1.5, .8), c.stroke()) for k in range(n)]
    for k in range(18):
        t = k / 18 * 6.2832; x, y = el(.80, t); a0 = g.uniform(0, 1)
        for j in range(5): a = a0 + j * 1.2566; leaf2(c, x, y, a, 40, 12, '#dfe6e6', .95); c.save(); c.translate(x, y); c.rotate(a); c.move_to(6, 0); c.line_to(34, 0); line('#9aa7aa', 1.6, .8); c.stroke(); c.restore()
        c.arc(x, y, 5, 0, 6.3); c.set_source_rgb(*hx('#f4f6f5')); c.fill(); x, y = el(.79, t + .175); [leaf2(c, x, y, t + 1.57 + z * .7 + (0 if z else 3.14), 34, 9, '#d3dcdc', .95) for z in (-1, 0, 1)]
    oval(.60, .02); c.set_source_rgba(*hx('#dbe2e1'), 1.); c.fill(); oval(.60, .02); line('#f3f6f5', 2.6); c.stroke()
    for k in range(84): t = k / 84 * 6.2832; p, q_ = el(.585, t), el(.44 + .03 * (k % 2), t + .03); c.move_to(*p); c.line_to(*q_); line('#eef2f1' if k % 2 else '#c4cdce', 1.8, .85); c.stroke()
    if rose:
        for k in range(13):
            x, y = (cx + (k - 6) * A * .080, cy + (B * .20 * (1 if k % 2 else -1) if 0 < k < 12 else 0)); r = B * .135
            for j in range(6): a = j * 1.0472 + k; c.save(); c.translate(x + math.cos(a) * r * .55, y + math.sin(a) * r * .55); c.rotate(a); c.scale(1, .72); c.new_path(); c.arc(0, 0, r * .46, 0, 6.3); c.restore(); line('#c2606a', 3.0, .80); c.stroke()
            c.new_path(); c.arc(x, y, r * .16, 0, 6.3); line('#b84a58', 3.0, .85); c.stroke()
        for f in (.40, .47): oval(f, .03); line('#cf8a8c', 2.4, .75); c.stroke()
        for k in range(40): t = k / 40 * 6.2832; c.new_path(); c.arc(*el(.435, t), 7, 0, 6.3); line('#c9767c', 2., .7); c.stroke()
    else:                                                                                     # a star of grey-beige lace, ten points, feathers between them
        P = [(cx + math.cos(k * .31416) * A * (.30 if k % 2 == 0 else .20), cy + math.sin(k * .31416) * B * (.36 if k % 2 == 0 else .24)) for k in range(20)]; c.new_path(); [(c.line_to if k else c.move_to)(*p) for k, p in enumerate(P)]; c.close_path(); c.set_source_rgba(*hx('#b4aea4'), .85); c.fill()
        for k in range(10): t = k * .62832; x, y = cx + math.cos(t) * A * .17, cy + math.sin(t) * B * .20; leaf2(c, x, y, math.atan2(math.sin(t) * B, math.cos(t) * A), 52, 11, '#d5d6d0', .9)
        c.save(); c.translate(cx, cy); c.scale(A * .10, B * .13); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx('#dfe3e0'), .95); c.fill()
    # its edge: scallops, a stitched line; small dark crosses where the folds were
    for x, y, n, hz in ((0, 9, 90, 1), (0, H - 9, 90, 1), (9, 0, 42, 0), (W - 9, 0, 42, 0)): [(c.new_path(), c.arc(*((k * W / n, y) if hz else (x, k * H / n)), 7, 0, 6.3), line('#cfc6ae', 1.8, .9), c.stroke()) for k in range(n + 1)]
    for i in range(1, 12): c.set_source_rgba(*hx('#4a4238'), .7); c.arc(i * q, 34, 3.4, 0, 6.3); c.fill()
    save(name, grain(cv2.GaussianBlur(arr(s), (0, 0), .7), 2.5, 1., 23), 84)
def paperlace():
    """the round lace of punched paper: a scalloped rim full of small holes and flowers, a plain ring, holes again, a flower of eight petals in the middle"""
    S = 768; m = S / 2; a = np.zeros((S, S), np.uint8); r = rs(31); y, x = np.mgrid[0:S, 0:S].astype(np.float32); t = np.arctan2(y - m, x - m); d = np.hypot(x - m, y - m) / m; a[d < .972 - .024 * np.abs(np.sin(t * 24))] = 255
    hole = lambda px, py, u, v, an: cv2.ellipse(a, (int(px), int(py)), (int(u), int(v)), math.degrees(an), 0, 360, 0, -1, cv2.LINE_AA); at = lambda q, f: (m + math.cos(q) * m * f, m + math.sin(q) * m * f); full = [i / 10 * 6.2832 for i in range(10)]
    for i in range(420):
        q, f = r.uniform(0, 6.283), r.uniform(.735, .925); hole(*at(q, f), r.uniform(3.4, 8.2), r.uniform(2.6, 4.8), r.uniform(0, 3.1))
    for i in range(170): q, f = r.uniform(0, 6.283), r.uniform(.425, .575); hole(*at(q, f), r.uniform(3.4, 7.4), r.uniform(2.6, 4.4), r.uniform(0, 3.1))
    for q in full:
        px, py = at(q, .83); cv2.circle(a, (int(px), int(py)), int(m * .088), 255, -1, cv2.LINE_AA)
        for k in range(8): b = q + k * .785; hole(px + math.cos(b) * m * .052, py + math.sin(b) * m * .052, m * .024, m * .0085, b)
        hole(px, py, m * .012, m * .012, 0)
    cv2.circle(a, (int(m), int(m)), int(m * .395), 255, -1, cv2.LINE_AA)
    for k in range(8):
        b = k * .7854 + .2; hole(*at(b, .115), m * .078, m * .0135, b)
        for i in range(34): u, v = r.uniform(.12, .34), r.normal(0, .55); q = b + .3927 + v * .27 * (1 - abs(u - .24) * 3); hole(*at(q, u), 2.2, 2.2, 0)
    hole(m, m, m * .030, m * .022, 0); o = np.zeros((S, S, 4), np.uint8); o[..., :3] = (np.array([236, 240, 240]) + (cloud(S, 9, 32) * 2.4)[..., None]).clip(0, 255); o[..., 3] = cv2.GaussianBlur(a, (0, 0), .7); save('doily', o, 90)
def ringtile():
    """the tile of the grandmother's floor as four photographs of 15/2/2018 have it: eight cream petals about a dark hub, eight scrolls that curl at both ends round them, a cream ring cut by eight barbs, a dark line; vines between. One picture is 40 cm"""
    S = 1024; s, c = surf(S, S, '#8fa691'); m = S / 2; D, P, G, Lt = '#43594a', '#ddd9c3', '#849c87', '#a5b8a4'; U = S / .40; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); w = lambda v: c.set_line_width(v * U)
    def poly(Q, col, wd): c.new_path(); c.move_to(*Q[0]); [c.curve_to(*Q[i], *Q[i + 1], *Q[i + 2]) for i in range(1, len(Q) - 2, 3)]; c.set_source_rgb(*hx(col)); w(wd); c.stroke()
    for ox in (0, S):
        for oy in (0, S):                                                                     # from each corner four lyres of vine, a pale bud in each fork
            for k in range(4):
                c.save(); c.translate(ox, oy); c.rotate(k * math.pi / 2 + math.pi / 4); c.scale(U, U)
                for z in (-1, 1):
                    c.new_path(); c.move_to(.012, z * .006); c.curve_to(.040, z * .012, .050, z * .040, .074, z * .036); c.curve_to(.092, z * .032, .088, z * .012, .074, z * .016); c.set_source_rgb(*hx(D)); c.set_line_width(.0058); c.stroke()
                    c.new_path(); c.move_to(.050, z * .030); c.curve_to(.050, z * .058, .078, z * .066, .098, z * .058); c.curve_to(.112, z * .050, .104, z * .036, .094, z * .042); c.set_line_width(.0052); c.stroke()
                    c.new_path(); c.arc(.076, z * .018, .0062, 0, 7); c.arc(.096, z * .043, .0058, 0, 7); c.fill(); c.new_path(); c.move_to(.022, z * .018); c.curve_to(.030, z * .034, .024, z * .048, .012, z * .046); c.set_line_width(.0042); c.stroke()
                c.new_path(); c.move_to(.058, 0); c.curve_to(.066, -.010, .080, -.010, .090, 0); c.curve_to(.080, .010, .066, .010, .058, 0); c.set_source_rgb(*hx(P)); c.fill(); c.restore()
            c.new_path(); c.arc(ox, oy, .010 * U, 0, 7); c.set_source_rgb(*hx(D)); c.fill()
    disc = lambda r, col: (c.new_path(), c.arc(m, m, r * U, 0, 7), c.set_source_rgb(*hx(col)), c.fill()); disc(.1655, D); disc(.1570, P); disc(.1235, G)
    for k in range(8):                                                                        # the barbs that part the cream ring
        c.save(); c.translate(m, m); c.rotate(k * math.pi / 4 + math.pi / 8); c.scale(U, U); c.new_path(); c.move_to(.1575, -.0060); c.curve_to(.150, -.0045, .143, -.0060, .139, -.0145); c.line_to(.1225, -.0205); c.line_to(.1225, .0205); c.line_to(.139, .0145); c.curve_to(.143, .0060, .150, .0045, .1575, .0060); c.close_path(); c.set_source_rgb(*hx(G)); c.fill_preserve(); c.restore()
        c.save(); c.translate(m, m); c.rotate(k * math.pi / 4 + math.pi / 8); c.scale(U, U); c.new_path(); c.move_to(.153, 0); c.line_to(.139, -.0085); c.line_to(.132, 0); c.line_to(.139, .0085); c.close_path(); c.set_source_rgb(*hx(D)); c.fill(); c.restore()
    for k in range(8):                                                                        # the scrolls
        a = k * math.pi / 4; R = .1085; c.save(); c.translate(m, m); c.rotate(a); c.scale(U, U); c.set_source_rgb(*hx(D)); c.new_path(); c.arc(0, 0, R, -.31, .31); c.set_line_width(.0078); c.stroke()
        for z in (-1, 1): e = z * .31; x, y = R * math.cos(e), R * math.sin(e); c.new_path(); c.move_to(x, y); c.curve_to(x - .004, y + z * .012, x - .020, y + z * .008, x - .019, y - z * .004); c.set_line_width(.0070); c.stroke(); c.new_path(); c.arc(x - .0175, y - z * .005, .0062, 0, 7); c.fill()
        c.new_path(); c.arc(0, 0, R - .013, -.16, .16); c.set_source_rgb(*hx(Lt)); c.set_line_width(.006); c.stroke(); c.restore()
    for k in range(8):                                                                        # the petals
        c.save(); c.translate(m, m); c.rotate(k * math.pi / 4); c.scale(U, U); c.new_path(); c.move_to(.016, 0); c.curve_to(.032, -.004, .046, -.0165, .064, -.0165); c.curve_to(.080, -.0165, .084, -.007, .084, 0); c.curve_to(.084, .007, .080, .0165, .064, .0165); c.curve_to(.046, .0165, .032, .004, .016, 0); c.set_source_rgb(*hx(P)); c.fill(); c.restore()
    disc(.0145, D); c.set_source_rgba(*hx('#4a5a4c'), .38); c.set_line_width(2); [(c.move_to(v, 0), c.line_to(v, S), c.move_to(0, v), c.line_to(S, v), c.stroke()) for v in (m, 1, S - 1)]
    a = cv2.GaussianBlur(arr(s), (0, 0), 1.2).astype(np.float32); a = a * (1 + .050 * cloud(S, 26, 3)[..., None]) + cloud(S, 2.0, 4)[..., None] * 4; q = np.clip(cloud(S, 60, 5) * .10 + .07, 0, .3)[..., None]; a = a * (1 - q) + np.array([142, 154, 152.]) * q; save('fig_green', a.clip(0, 255).astype(np.uint8), 82)
def sofacloths():
    """the cloth of the big sofa: a fine crêpe of blue-black and slate dashes; one back of it with its double seam that runs down like a U, the cloth puffed out between"""
    S = 1024; r = rs(101); d = np.zeros((S, S), np.float32)
    for th in (.35, 1.2, 2.1, 2.8):
        n = r.normal(0, 1, (S, S)).astype(np.float32); K = np.zeros((9, 9), np.float32); v = np.array([math.cos(th), math.sin(th)]); cv2.line(K, tuple(int(round(q)) for q in 4 - v * 4), tuple(int(round(q)) for q in 4 + v * 4), 1., 1); n = cv2.filter2D(np.pad(n, 8, mode='wrap'), -1, K / K.sum())[8:-8, 8:-8]; d = np.maximum(d, n / n.std())
    d = np.clip((d - .75) / 1.4, 0, 1); base = np.array([46, 39, 25.]); light = np.array([98, 86, 62.]); plain = lambda k: (base + (light - base) * d[..., None]) * (1 + .035 * cloud(S, 60, k)[..., None]); save('sofacloth', cv2.GaussianBlur(plain(104), (0, 0), .6).clip(0, 255).astype(np.uint8), 82)
    a = plain(103); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S
    def seam(q, low):
        t = np.linspace(0, 1, 260); u = np.clip((t - .30) / .40, 0, 1); X = np.where(t < .30, q + .020 * np.sin(np.clip(t / .30, 0, 1) * 1.57), np.where(t > .70, 1 - q - .020 * np.sin(np.clip((1 - t) / .30, 0, 1) * 1.57), .5 - (.5 - q - .020) * np.cos(u * np.pi))); Y = np.where(t < .30, t / .30 * .60, np.where(t > .70, (1 - t) / .30 * .60, .60 + low * np.sin(u * np.pi))); return (np.stack([X, Y], 1) * S).round().astype(np.int32)
    for q, low in ((.215, .240), (.262, .195)):
        P = seam(q, low); m = np.zeros((S, S), np.float32); cv2.polylines(m, [P], False, 1., 6, cv2.LINE_AA); w = np.zeros((S, S), np.float32); cv2.polylines(w, [P], False, 1., 24, cv2.LINE_AA); w = cv2.GaussianBlur(w, (0, 0), 13); up = cv2.GaussianBlur(np.roll(m, 9, 0), (0, 0), 4.5); a = a * (1 - .36 * w[..., None]) * (1 - .58 * m[..., None]) + up[..., None] * np.array([26, 23, 18.])
    a *= (1 + .22 * np.exp(-((xx - .5) / .20) ** 2 - ((yy - .34) / .36) ** 2))[..., None]; save('sofaback', cv2.resize(cv2.GaussianBlur(a, (0, 0), .6), (768, 768), interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8), 82)
def leafvase():
    """round the belly of the vase of February 2008: ochre, yellow-green and a breath of violet run into one another, leaves drawn over them in a thin black line, each with its midrib and three veins, some with a torn edge"""
    W, H = 1024, 432; g = rs(61); w = np.full((H, W), .06, np.float32); a = np.ones((H, W, 3), np.float32) * .06 * np.array(hx('#dccb96'), np.float32)[::-1] * 255; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for i in range(46):
        x, y, r = g.uniform(0, W), g.uniform(0, H), g.uniform(40, 105); c = np.array(hx(['#dda75c', '#e2b878', '#d8d293', '#c9cc8c', '#e6dcae', '#cf9648', '#b9a0b0', '#dfd5a2'][i % 8]))[::-1] * 255; dx = np.abs(xx - x); dx = np.minimum(dx, W - dx); q = np.exp(-(dx ** 2 + ((yy - y) * 1.3) ** 2) / (2 * (r * .52) ** 2)); a += q[..., None] * c; w += q
    s, c = surf(W, H); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def leaf(x, y, r, a0):
        c.save(); c.translate(x, y); c.rotate(a0); c.set_source_rgba(.13, .10, .08, .92); c.set_line_width(2.6)
        for k in range(5): t = -1.15 + k * .575; L = r * (1 - .10 * abs(k - 2)); c.move_to(0, 0); c.curve_to(L * .3 * math.cos(t - .22), L * .3 * math.sin(t - .22), L * .7 * math.cos(t - .12), L * .7 * math.sin(t - .12), L * math.cos(t), L * math.sin(t)); c.stroke()
        c.set_line_width(2.2); c.move_to(r * .92 * math.cos(-1.3), r * .92 * math.sin(-1.3)); c.curve_to(r * 1.05, -r * .72, r * 1.12, -r * .30, r * 1.02, -r * .10); c.stroke()
        for j in range(4): u = r * (.98 - j * .13); v = r * (.20 + j * .16); c.move_to(u, v); c.line_to(u - r * .10, v + r * .03); c.line_to(u - r * .02, v + r * .12); c.stroke()
        c.restore()
    P = [(80, 120, 92, .5), (250, 300, 88, 2.2), (330, 90, 84, .9), (520, 250, 96, .2), (640, 80, 80, 1.9), (770, 300, 92, .7), (900, 130, 90, 2.6), (1000, 330, 84, 1.2), (150, 390, 70, 5.4), (430, 390, 72, 4.9)]
    for x, y, r, t in P: [leaf(x + o, y, r, t) for o in (-W, 0, W)]
    a = a / w[..., None]; k = arr(s, True).astype(np.float32); al = cv2.GaussianBlur(k[..., 3], (0, 0), .7)[..., None] / 255; save('leafvase', (a * (1 - al) + np.array([20, 24, 32.]) * al).clip(0, 255).astype(np.uint8), 86)
def redleafvase():
    """round the black vase of the lilies, February 2013: a trailing stem, small red leaves by threes"""
    W, H = 1024, 512; g = rs(62); s, c = surf(W, H, '#1c1a26'); c.set_line_cap(cairo.LINE_CAP_ROUND); P = [(x, H * .5 + 120 * math.sin(x / W * 6.2832 * 2 + .6)) for x in np.linspace(-40, W + 40, 90)]; c.set_source_rgb(*hx('#8a2630')); c.set_line_width(5); [(c.line_to if i else c.move_to)(*p) for i, p in enumerate(P)]; c.stroke()
    for i in range(5, 88, 4):
        x, y = P[i]; z = 1 if i % 8 < 4 else -1; q = g.uniform(38, 62); X, Y = x + g.normal(0, 8), y + z * q; c.set_source_rgb(*hx('#8a2630')); c.set_line_width(3.2); c.move_to(x, y); c.line_to(X, Y); c.stroke()
        for o in ((-W, 0, W) if X < 90 or X > W - 90 else (0,)):
            for t in (-.9, 0, .9): leaf2(c, X + o, Y, z * 1.57 + t, 42, 15, ('#c23440', '#a82a38', '#d2484e')[i % 3], 1.)
    save('redleafvase', grain(arr(s), 3, 1., 6), 84)
def petals_():
    """petals, one a picture, their tip at the top: the tulip's pink with a cream seam down its middle and cream lips (2/2008), the lily's deep rose gone white at its edge, freckled (2/2013), the same in yellow"""
    S = 256; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); u, v = (xx + .5) / S * 2 - 1, 1 - (yy + .5) / S; mix = lambda A, B, t: A * (1 - t[..., None]) + B * t[..., None]; col = lambda h: np.array(hx(h))[::-1].astype(np.float32) * 255; g = rs(63); st = cv2.GaussianBlur(g.normal(0, 1, (1, S)).astype(np.float32), (0, 0), 2.); st = np.repeat(st / st.std(), S, 0)
    edge = np.clip((np.abs(u) - (.62 + .10 * np.sin(v * 9) * .3)) / .30, 0, 1); a = mix(np.ones((S, S, 3), np.float32) * col('#cf4f7e'), col('#e58fae'), np.clip(v * 1.1 - .1, 0, 1)); a = mix(a, col('#f1dfc0'), np.clip(edge * 1.1, 0, 1) * .85); a = mix(a, col('#efdcb8'), np.exp(-(u / .13) ** 2) * np.clip(v * 1.6 - .1, 0, .9)); a = mix(a, col('#dfe0b4'), np.clip(1 - v / .16, 0, 1) * .8); save('tulippetal', (a * (1 + .035 * st[..., None])).clip(0, 255).astype(np.uint8), 86)
    for n, mid, deep, rim, dot in (('lilypetal', '#cf6491', '#b43a6a', '#f8edf1', '#7a1a3a'), ('lilyyellow', '#f0d66a', '#e6bf3a', '#f8efc0', '#b98a2a')):
        a = mix(np.ones((S, S, 3), np.float32) * col(mid), col(deep), np.exp(-(u / .22) ** 2) * .75); a = mix(a, col(rim), np.clip((np.abs(u) - .52) / .40, 0, 1) ** 1.2); a = mix(a, col('#e9e3a6'), np.clip(1 - v / .20, 0, 1) * .9)
        for _ in range(60): x, y = g.normal(0, .26), g.uniform(.18, .62); a = mix(a, col(dot), np.exp(-(((u - x) * S / 2) ** 2 + ((v - y) * S) ** 2) / 5.) * .8)
        save(n, (a * (1 + .04 * st[..., None])).clip(0, 255).astype(np.uint8), 86)
def tablethings():
    """nine small pictures on one sheet, for what stood on the low table: four bags of foil (24/2/2008), an apple, the side of a cake rolled in stripes, chocolate striped with cream, a sweet's label with two cherries, a plate's border (23/2/2013). No letter on any of them"""
    C = 256; s, c = surf(3 * C, 3 * C, '#808080'); g = rs(71)
    def cell(i, j, bg): c.save(); c.translate(i * C, j * C); c.rectangle(0, 0, C, C); c.clip(); c.set_source_rgb(*hx(bg)); c.paint()
    def blob(x, y, r, col, al=1., q=.7): c.save(); c.translate(x, y); c.rotate(g.uniform(0, 3)); c.scale(1, q); c.set_source_rgba(*hx(col), al); c.arc(0, 0, r, 0, 6.3); c.fill(); c.restore()
    def star(x, y, r, col): c.new_path(); [(c.line_to if k else c.move_to)(x + math.cos(k * .6283 - 1.57) * r * (1 if k % 2 == 0 else .45), y + math.sin(k * .6283 - 1.57) * r * (1 if k % 2 == 0 else .45)) for k in range(10)]; c.set_source_rgb(*hx(col)); c.fill()
    cell(0, 0, '#5fb4dc'); [star(g.uniform(0, C), g.uniform(0, C), g.uniform(10, 20), '#2a3a5a') for _ in range(16)]; blob(70, 70, 46, '#dfeaf0', .9); blob(76, 76, 30, '#c8485a', .9); blob(180, 170, 40, '#8fd0ec', .9); c.restore()
    cell(1, 0, '#a04aa8'); [blob(g.uniform(20, C - 20), g.uniform(20, C - 20), g.uniform(18, 34), '#6e1a5e', .95) for _ in range(9)]; blob(90, 60, 50, '#e8e2ea', .9); blob(100, 66, 34, '#3a4a9a', .9); blob(150, 60, 20, '#d8485a', 1.); c.restore()
    cell(2, 0, '#e0357a'); [blob(g.uniform(20, C - 20), g.uniform(20, C - 20), g.uniform(14, 28), '#a81a4a', .9) for _ in range(9)]; blob(80, 90, 50, '#f2dce4', .95); blob(140, 170, 34, '#f0c83a', .95); blob(180, 96, 26, '#e8702a', .95); c.restore()
    cell(0, 1, '#8ecb2e'); [blob(g.uniform(20, C - 20), g.uniform(20, C - 20), g.uniform(14, 26), '#5c9a22', .9) for _ in range(8)]; blob(90, 60, 44, '#eef2e2', .95); blob(98, 64, 26, '#c8402e', .95); blob(180, 150, 30, '#e88a2a', .95); blob(70, 180, 30, '#c9e874', .95); c.restore()
    cell(1, 1, '#c4342a')
    for i in range(150): x = g.uniform(0, C); w = g.uniform(1.5, 5); col = ['#d8482e', '#b0241e', '#e0803a', '#a81e1c'][i % 4]; c.set_source_rgba(*hx(col), .55); c.set_line_width(w); c.move_to(x, g.uniform(-10, 40)); c.curve_to(x + g.normal(0, 6), 80, x + g.normal(0, 6), 170, x + g.normal(0, 8), g.uniform(180, 262)); c.stroke()
    q = cairo.LinearGradient(0, 0, 0, C); q.add_color_stop_rgba(0, *hx('#d8b24a'), .95); q.add_color_stop_rgba(.16, *hx('#d8a24a'), .55); q.add_color_stop_rgba(.36, *hx('#d8a24a'), 0); q.add_color_stop_rgba(.85, *hx('#d8a24a'), 0); q.add_color_stop_rgba(1, *hx('#dcb85a'), .8); c.set_source(q); c.paint(); c.restore()
    cell(2, 1, '#dcc79a')
    for i in range(22): x = i * C / 22 + g.normal(0, 1.2); c.set_source_rgba(*hx('#4a2416'), .92); c.set_line_width(g.uniform(3.4, 5.6)); c.move_to(x, 0); c.curve_to(x + g.normal(0, 3), 80, x + g.normal(0, 3), 170, x + g.normal(0, 2), C); c.stroke()
    c.restore(); cell(0, 2, '#2c1712')
    for i in range(-3, 14): c.set_source_rgb(*hx('#e6d9bf')); c.set_line_width(9.5); y = i * 24; c.move_to(-10, y); c.curve_to(80, y + 14, 170, y + 34, C + 10, y + 40); c.stroke()
    c.restore(); cell(1, 2, '#9c1420'); c.set_source_rgb(*hx('#f0eadc')); c.save(); c.translate(C / 2, C / 2); c.scale(86, 104); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.set_source_rgb(*hx('#9c1420')); c.set_line_width(5); c.save(); c.translate(C / 2, C / 2); c.scale(74, 92); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.stroke()
    c.set_source_rgb(*hx('#4f7a34')); c.set_line_width(6); c.move_to(104, 150); c.curve_to(112, 110, 130, 96, 146, 88); c.curve_to(150, 110, 152, 130, 156, 146); c.stroke(); blob(102, 160, 24, '#c8202a', 1., 1.); blob(156, 158, 24, '#c8202a', 1., 1.); blob(158, 86, 16, '#5f8a3a', 1., .5); c.restore()
    cell(2, 2, '#f1efe6')
    for i in range(7): x, y = (i + .5) * C / 7, 128 + (26 if i % 2 else -26); blob(x, y, 13, ['#c86a6a', '#d8a04a', '#8a7ab0'][i % 3], 1., 1.); blob(x, y, 5, '#f0e6c8', 1., 1.); [leaf2(c, x, y, a, 26, 6, '#7a9a6a', .9) for a in (.5, 2.6, 4.4)]
    c.set_source_rgb(*hx('#a8823a')); c.set_line_width(7); c.move_to(0, 8); c.line_to(C, 8); c.stroke(); c.restore()
    save('tablethings', cv2.GaussianBlur(arr(s), (0, 0), .6), 86)
def tvshow():
    """what the television showed on 16/2/2013, as far as one can tell: a studio all white, a post striped like barley sugar, a red letter-box of a thing, a window drawn in thin lines"""
    W, H = 512, 384; s, c = surf(W, H); q = cairo.LinearGradient(0, 0, 0, H); [q.add_color_stop_rgb(t, *hx(v)) for t, v in ((0, '#dfe9f6'), (.6, '#f4f8fc'), (1, '#cfdcec'))]; c.set_source(q); c.paint(); c.set_line_width(2); c.set_source_rgb(*hx('#a9b8c8')); [(c.move_to(x, 0), c.line_to(x + 6, 190), c.stroke()) for x in (130, 330)]; c.rectangle(380, 90, 90, 110); c.stroke(); c.move_to(425, 90); c.line_to(425, 200); c.move_to(380, 145); c.line_to(470, 145); c.stroke()
    for i in range(8): c.set_source_rgb(*hx('#e2486a' if i % 2 == 0 else '#f6f2f4')); c.save(); c.translate(82, 96 + i * 17); c.scale(1, .55); c.arc(0, 0, 34 - i * 2.4, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*hx('#d85a78')); [(c.rectangle(196, 170 + i * 16, 10, 9), c.fill()) for i in range(5)]; c.set_source_rgb(*hx('#5a78a8')); c.rectangle(400, 320, 62, 40); c.fill(); c.set_source_rgb(*hx('#dfe6ee')); c.rectangle(404, 324, 26, 14); c.fill(); save('tvshow', cv2.GaussianBlur(arr(s), (0, 0), 1.2), 84)
def frames14():
    """what hung in the long room at Tết 2014, seen aslant or half hidden behind heads: two tall narrow pictures by the doors (a grey-green ground, an old tree, birds: guessed) and over the doors a board with a yellow field and something green and leafy on it"""
    g = rs(141)
    for n in (0, 1):
        W, H = 256, 512; s, c = surf(W, H, '#c9cbb8'); q = cairo.LinearGradient(0, 0, 0, H); [q.add_color_stop_rgb(t, *hx(v)) for t, v in ((0, '#d3d5c6'), (.6, '#bfc4b0'), (1, '#a3ab98'))]; c.set_source(q); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        def limb(x, y, a, L, w):
            if w < 1.2: leaf2(c, x, y, a, 9, 3, ('#7a3a3a' if n else '#4f6a4a'), .9); return
            X, Y = x + math.cos(a) * L, y + math.sin(a) * L; c.set_source_rgba(*hx('#3a332a'), .9); c.set_line_width(w); c.move_to(x, y); c.curve_to(x + math.cos(a + .3) * L * .4, y + math.sin(a + .3) * L * .4, X, Y, X, Y); c.stroke(); [limb(X, Y, a + g.normal(z * .5, .16), L * g.uniform(.66, .84), w * .66) for z in (-1, 1)]
        limb(W * (.72 if n else .3), H * .92, -1.35 - (.35 if n else -.25), 84, 11); [(leaf2(c, W * x, H * y, 2.6, 17, 6, '#4a4440', .95), leaf2(c, W * x, H * y, .4, 15, 5, '#5a524a', .95)) for x, y in ((.35, .22), (.62, .30))]; c.set_source_rgba(*hx('#8a937f'), .7); c.rectangle(0, H * .93, W, H * .07); c.fill(); save('tall14_%d' % n, grain(cv2.GaussianBlur(arr(s), (0, 0), .8), 4, 1.2, n), 82)
    W, H = 512, 256; s, c = surf(W, H, '#cfe0dc'); c.set_source_rgb(*hx('#e6d232')); c.rectangle(46, 40, W - 92, H - 80); c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, h in ((150, 150), (176, 120), (352, 140), (378, 104)): c.set_source_rgb(*hx('#5f7a3a')); c.set_line_width(4); c.move_to(x, H - 48); c.curve_to(x + 4, H - 90, x - 4, H - 110, x + 6, H - 40 - h * .9); c.stroke(); [leaf2(c, x + 2, H - 60 - j * h * .11, g.uniform(-2.9, -.3), 34, 6, ('#4f6e34', '#6f8a40')[j % 2], .95) for j in range(8)]
    save('board14', grain(cv2.GaussianBlur(arr(s), (0, 0), .8), 3, 1.2, 5), 82)
def damp():
    """the strip of wall under the garden, 2004-2008: cream paint gone in patches, grey-brown clouds of damp with paler rims, ochre toward the floor"""
    W, H = 1536, 256; g = rs(171); n = lambda sx, sy, k: (lambda q: q / q.std())(cv2.GaussianBlur(np.random.default_rng(k).normal(0, 1, (H + 200, W + 200)).astype(np.float32), (0, 0), sigmaX=sx, sigmaY=sy)[100:-100, 100:-100]); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); y = yy / H; c = lambda h: np.array(hx(h))[::-1].astype(np.float32) * 255
    f = n(34, 26, 1) * .75 + n(13, 11, 2) * .55 + n(5, 4, 3) * .32; low = f + (y - .35) * .9; a = np.ones((H, W, 3), np.float32) * c('#ddd4b8') + (n(60, 50, 4) * 5 + n(2, 2, 5) * 3)[..., None]
    for t, w, col, k in ((.02, .60, '#b9ab8c', .75), (.55, .45, '#978769', .70), (1.05, .35, '#7d6e55', .65)): m = np.clip((low - t) / w, 0, 1)[..., None] * k; a = a * (1 - m) + (c(col) + (n(7, 6, 7) * 9)[..., None]) * m
    m = (np.clip((n(26, 18, 8) - .8) / .4, 0, 1) * np.clip(1.2 - y, 0, 1))[..., None] * .8; a = a * (1 - m) + c('#e6dfca') * m; m = (np.clip((n(40, 14, 9) + (y - .62) * 3.2 - .9) / 1.6, 0, 1))[..., None] * .5; a = a * (1 - m) + c('#a07a3e') * m; e = np.abs(cv2.Laplacian(cv2.GaussianBlur((low > .75).astype(np.float32), (0, 0), 1.2), cv2.CV_32F)); a = a * (1 - np.clip(e * .8, 0, .16))[..., None]; save('mould', cv2.GaussianBlur(a, (0, 0), 1.1).clip(0, 255).astype(np.uint8), 82)
def crochet():
    """a bag of cream crochet: rings of thread close together, dark between them"""
    S = 256; s, c = surf(S, S, '#6a5a4c'); g = rs(172); c.set_line_width(7)
    for j in range(7):
        for i in range(7):
            x, y = (i + .5 * (j % 2)) * S / 7 + g.normal(0, 2), (j + .5) * S / 7 + g.normal(0, 2); t = g.uniform(0, 3.1)
            for ox in (-S, 0, S):
                for oy in (-S, 0, S): c.save(); c.translate(x + ox, y + oy); c.rotate(t); c.scale(1, .72); c.new_path(); c.arc(0, 0, 14.5, 0, 6.3); c.restore(); c.set_source_rgb(*hx('#e4d5c0')); c.stroke(); c.save(); c.translate(x + ox, y + oy); c.rotate(t); c.scale(1, .72); c.new_path(); c.arc(0, 0, 9, 0, 6.3); c.restore(); c.set_source_rgb(*hx('#b99a86')); c.fill()
    save('crochet', grain(arr(s), 5, 1., 3), 84)
def yard19():
    """for the yard of February 2019: the leaf of the spider plant (green, cream at its margins), that of the golden pothos (streaked with yellow from its midrib outward), the pitted dark rock of the little mountain, the trough's side with clouds carved into it"""
    H, W = 256, 64; g = rs(191); u = np.abs((np.arange(W) + .5) / W * 2 - 1); c = lambda h: np.array(hx(h))[::-1].astype(np.float32) * 255; e = np.clip((u - .66) / .20, 0, 1)[None, :, None]; a = np.tile(c('#5c9636') * (1 - e) + c('#dfe6b4') * e, (H, 1, 1)); a = a * (1 + .06 * np.sin(np.arange(W) * 1.9))[None, :, None]; a[:, W // 2 - 1:W // 2 + 1] = a[:, W // 2 - 1:W // 2 + 1] * .7 + c('#a8c878') * .3; save('spiderleaf', cv2.GaussianBlur(a, (0, 0), .8).clip(0, 255).astype(np.uint8), 86)
    S = 192; s, k = surf(S, S, '#5f9a38'); k.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(130): z = 1 if i % 2 else -1; y = g.uniform(0, S); L = g.uniform(14, 74); x0 = S / 2 + z * g.uniform(0, 40); k.set_source_rgba(*hx(('#d4e25c', '#b9d24a', '#e4ea80', '#86b844')[i % 4]), g.uniform(.20, .55)); k.set_line_width(g.uniform(1.5, 8)); k.move_to(x0, y); k.curve_to(x0 + z * L * .4, y - 3, x0 + z * L * .8, y - L * .35, x0 + z * L, y - L * .6); k.stroke()
    k.set_source_rgba(*hx('#d6e69a'), .9); k.set_line_width(2.6); k.move_to(S / 2, S); k.line_to(S / 2, 6); k.stroke(); save('pothosleaf', cv2.GaussianBlur(arr(s), (0, 0), .9), 86)
    S = 384; n = lambda z, q: cloud(S, z, q); a = np.ones((S, S, 3), np.float32) * c('#6e6258') + (n(30, 1) * 9 + n(8, 2) * 9 + n(2.2, 3) * 11)[..., None]; pit = np.clip((n(5.5, 4) * .7 + n(2.6, 5) * .6 - .62) / .45, 0, 1)[..., None]; a = a * (1 - pit * .86) + c('#1a1613') * pit * .86; up = np.clip((np.roll(pit[..., 0], -3, 0) - pit[..., 0]), 0, 1)[..., None]; a += up * 58; w = np.clip((n(14, 6) - 1.1) / .5, 0, 1)[..., None] * .5; a = a * (1 - w) + c('#a09386') * w; save('craggy', a.clip(0, 255).astype(np.uint8), 82)
    W, H = 768, 192; s, k = surf(W, H, '#808080'); k.set_line_cap(cairo.LINE_CAP_ROUND)
    def curl(x, y, r, z, t0=0.): P = [(x + z * r * (1 - q * .8) * math.cos(t0 + q * 8.2), y + r * (1 - q * .8) * math.sin(t0 + q * 8.2)) for q in np.linspace(0, 1, 40)]; [(k.line_to if i else k.move_to)(*p) for i, p in enumerate(P)]; k.stroke()
    for col, dx, dy, lw in (('#3c3a38', 3, 4, 11), ('#d6d2cc', -2, -3, 11), ('#8e8a86', 0, 0, 9)):
        k.set_source_rgb(*hx(col)); k.set_line_width(lw)
        for x, y, r, z, t in ((90, 96, 44, 1, 0), (190, 110, 34, -1, 1), (286, 84, 48, 1, 2), (384, 100, 56, -1, 0), (486, 88, 44, 1, 1.4), (580, 108, 36, -1, 2.2), (676, 94, 46, 1, .4)): curl(x + dx, y + dy, r, z, t)
        for x0 in (40, 232, 430, 620): k.move_to(x0 + dx, 150 + dy); k.curve_to(x0 + 40 + dx, 118 + dy, x0 + 80 + dx, 172 + dy, x0 + 126 + dx, 138 + dy); k.stroke()
    q = cv2.GaussianBlur(arr(s), (0, 0), 1.8).astype(np.float32); m = np.pad(cloud(W, 22, 7)[:H, :W], 0); a = q * .55 + 62; a = a * (1 + .10 * m + .05 * cloud(W, 2.2, 8)[:H, :W])[..., None] * np.array([.94, .99, 1.05]); yy = np.arange(H)[:, None, None] / H; a *= 1 - .28 * np.clip((yy - .72) / .28, 0, 1); save('troughside', a.clip(0, 255).astype(np.uint8), 84)
def cobalt():
    """the great pot of the yard in 2019: cobalt glaze with pale peonies and scrolling leaves; its rim, a painted border"""
    W, H = 512, 320; s, k = surf(W, H, '#1b2a5c'); g = rs(201); k.set_line_cap(cairo.LINE_CAP_ROUND)
    def bloom(x, y, r):
        for q, c in ((1., '#c9d4e8'), (.72, '#e6ecf4'), (.42, '#8fa4cc')):
            k.set_source_rgba(*hx(c), .95)
            for i in range(7): a = i / 7 * 6.283 + q; k.arc(x + math.cos(a) * r * q * .55, y + math.sin(a) * r * q * .55, r * q * .42, 0, 6.3); k.fill()
        k.set_source_rgb(*hx('#2a3f7c')); k.arc(x, y, r * .14, 0, 6.3); k.fill()
    for x0 in (0, 256):
        k.set_source_rgba(*hx('#9fb2d6'), .9); k.set_line_width(3.2); k.move_to(x0, 170); k.curve_to(x0 + 60, 90, x0 + 90, 250, x0 + 128, 160); k.curve_to(x0 + 170, 70, x0 + 200, 250, x0 + 256, 170); k.stroke()
        for i in range(16): x, y, a = x0 + g.uniform(6, 250), g.uniform(60, 270), g.uniform(0, 6.28); k.save(); k.translate(x, y); k.rotate(a); k.set_source_rgba(*hx(('#8ea6d2', '#b4c4e0', '#6f8ac2')[i % 3]), .9); k.move_to(0, 0); k.curve_to(8, -9, 22, -7, 30, 0); k.curve_to(22, 7, 8, 9, 0, 0); k.fill(); k.restore()
        bloom(x0 + 66, 140, 40); bloom(x0 + 196, 190, 34)
    for y, h, c in ((0, 16, '#b8c6e0'), (22, 4, '#8fa4cc'), (292, 5, '#8fa4cc'), (302, 18, '#24356c')): k.set_source_rgb(*hx(c)); k.rectangle(0, y, W, h); k.fill()
    save('cobalt', cv2.GaussianBlur(arr(s), (0, 0), .8), 86); s, k = surf(256, 64, '#22336e'); k.set_line_cap(cairo.LINE_CAP_ROUND); k.set_source_rgb(*hx('#a9b9d8')); k.set_line_width(4)
    for x in range(-16, 272, 32): k.arc(x, 32, 11, 0, 5.2); k.stroke(); k.move_to(x + 11, 34); k.curve_to(x + 16, 52, x + 22, 46, x + 21, 32); k.stroke()
    for y in (3, 61): k.move_to(0, y); k.line_to(256, y); k.stroke()
    save('cobaltrim', cv2.GaussianBlur(arr(s), (0, 0), .7), 86)
ALL = dict(yard19=yard19, cobalt=cobalt, damp=damp, crochet=crochet, frames14=frames14, tvshow=tvshow, tablethings=tablethings, leafvase=leafvase, redleafvase=redleafvase, petals=petals_, matred=RED, matgreen=GREEN, lace=lambda: undercloth('lace', True), laceplain=lambda: undercloth('laceplain', False), doily=paperlace, fig_green=ringtile, sofa96=sofacloths)
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]
