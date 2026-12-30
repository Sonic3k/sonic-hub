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
    d = np.clip((d - .75) / 1.4, 0, 1); base = np.array([49, 42, 20.]); light = np.array([105, 94, 53.])      # (petrol: in the print its red lies under that of black hair, its green and blue over)
    plain = lambda k: (base + (light - base) * d[..., None]) * (1 + .035 * cloud(S, 60, k)[..., None]); save('sofacloth', cv2.GaussianBlur(plain(104), (0, 0), .6).clip(0, 255).astype(np.uint8), 82)
    a = plain(103); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S; o = .13; yy = (yy - o) / (1 - o)      # o: what lies over the crest
    def seam(q, low):
        t = np.linspace(0, 1, 260); u = np.clip((t - .30) / .40, 0, 1); X = np.where(t < .30, q + .020 * np.sin(np.clip(t / .30, 0, 1) * 1.57), np.where(t > .70, 1 - q - .020 * np.sin(np.clip((1 - t) / .30, 0, 1) * 1.57), .5 - (.5 - q - .020) * np.cos(u * np.pi))); Y = np.where(t < .30, t / .30 * .60, np.where(t > .70, (1 - t) / .30 * .60, .60 + low * np.sin(u * np.pi))); P = np.stack([X, o + (1 - o) * Y], 1); return (np.r_[[(q, -.02)], P, [(1 - q, -.02)]] * S).round().astype(np.int32)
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
    S = 256; s, c = surf(S, S, '#a08e7c'); g = rs(172); c.set_line_width(7)
    for j in range(7):
        for i in range(7):
            x, y = (i + .5 * (j % 2)) * S / 7 + g.normal(0, 2), (j + .5) * S / 7 + g.normal(0, 2); t = g.uniform(0, 3.1)
            for ox in (-S, 0, S):
                for oy in (-S, 0, S): c.save(); c.translate(x + ox, y + oy); c.rotate(t); c.scale(1, .72); c.new_path(); c.arc(0, 0, 14.5, 0, 6.3); c.restore(); c.set_source_rgb(*hx('#ede2d0')); c.stroke(); c.save(); c.translate(x + ox, y + oy); c.rotate(t); c.scale(1, .72); c.new_path(); c.arc(0, 0, 9, 0, 6.3); c.restore(); c.set_source_rgb(*hx('#c6ad98')); c.fill()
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
def veneers18():
    """the wardrobe of the grandmother's room: walnut veneer in upright bands, lighter and darker, turned about the seam of its doors, its north side after them; the flamed mahogany of the cabinet's door"""
    H, W = 768, 1024; g = rs(218); c = lambda h: np.array(hx(h))[::-1].astype(np.float32) * 255; a = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); wob = cv2.GaussianBlur(g.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=26, sigmaY=130); wob = wob / wob.std() * 7
    B = [(0, 120, '#6e4a33', 0), (120, 205, '#573826', 1), (205, 363, '#7a5439', 2), (363, 490, '#50331f', 3), (490, 560, '#8a6040', 4), (560, 717, '#74502f', 5), (717, 1024, '#7d5638', 6)]
    for x0, x1, col, i in B:                                                # each band a leaf of its own: a fine grain that runs up and wanders
        x = xx + wob + 6 * np.sin(yy / 190 + i * 1.7); s_ = g.normal(0, 1, 4096).astype(np.float32); f1 = np.convolve(s_, np.ones(5) / 5, 'same'); f2 = np.convolve(s_, np.ones(23) / 23, 'same'); f3 = np.convolve(s_, np.ones(90) / 90, 'same'); k = np.clip((x * 1.0 + 700 + i * 260).astype(int), 0, 4095); t = f1[k] * .16 + f2[k] * .42 + f3[k] * 1.0; m = (xx >= x0) & (xx < x1); a[m] = (c(col) * .74 * (1 + t[..., None] * .62))[m]
    d = np.exp(-((xx - 872 + 30 * np.sin(yy / 130)) / 46) ** 2) * np.clip((yy - 90) / 200, 0, 1) * .42; a *= (1 - d)[..., None]                                           # (a dark smear down the side)
    a *= (1 + .10 * cv2.GaussianBlur(g.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=.8, sigmaY=9))[..., None]; a *= (1 - .20 * np.clip((yy - 420) / 348, 0, 1))[..., None]; save('veneer18', a.clip(0, 255).astype(np.uint8), 84)
    H, W = 512, 384; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); n = lambda sx, sy, q: (lambda z: z / z.std())(cv2.GaussianBlur(rs(q).normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=sx, sigmaY=sy)); u = xx * .80 + yy * .60 + 16 * n(40, 40, 1); v = -xx * .60 + yy * .80; q = np.sin(u / 23 + 1.4 * n(60, 60, 2)) * .5 + .5 * np.sin(u / 9.5 + 2 * n(30, 30, 3)); m = n(34, 34, 4); a = c('#44261c') * (1 + .15 * m + .11 * q + .07 * n(1.0, 1.0, 5))[..., None]; e = np.clip(m * .4 + q * .35, 0, 1)[..., None]; a = a * (1 - e * .4) + c('#6a3c2a') * e * .4; save('flame18', a.clip(0, 255).astype(np.uint8), 84)
def bedcloth18():
    """the bed cover of February 2018, a square of 1.3 m of it: poppies 16 cm across in orange with white threads and sage hearts, yellow ones the same, pale sage and tan peonies, a few of bright green, thin grey stalks between"""
    S = 1200; s, k = surf(S, S, '#eae4d6'); g = rs(2182); k.set_line_cap(cairo.LINE_CAP_ROUND); P = []
    while len(P) < 4000 and True:
        n0 = len(P)
        for _ in range(9000):
            p = g.uniform(0, S, 2)
            if all(min(abs(p[0] - q[0]), S - abs(p[0] - q[0])) ** 2 + min(abs(p[1] - q[1]), S - abs(p[1] - q[1])) ** 2 > 146 ** 2 for q in P): P.append(p)
        if len(P) == n0: break
    W9 = [(a, b) for a in (-S, 0, S) for b in (-S, 0, S)]
    def lobes(R, n, t0, z, m=150): t = np.linspace(0, 6.28319, m, endpoint=False); q = np.abs(np.sin((t - t0) * n / 2)) ** .55; e = np.array([np.sin(t * j + z * j) for j in (9, 17, 26, 34)]); r = R * (.70 + .30 * q) * (1 + .022 * e[0] + .024 * e[1] + .022 * e[2] + .014 * e[3]); return np.cos(t) * r, np.sin(t) * r
    def shape(x, y): k.move_to(x[0], y[0]); [k.line_to(a, b) for a, b in zip(x[1:], y[1:])]; k.close_path()
    for i, (x, y) in enumerate(P):                                                                # the stalks under them
        a = g.uniform(0, 6.28); l = g.uniform(70, 110); b = a + g.choice([-1, 1]) * .8
        for ox, oy in W9: k.set_source_rgba(*hx('#8f9088'), .85); k.set_line_width(2.2); k.move_to(x + ox + math.cos(a) * 52, y + oy + math.sin(a) * 52); k.curve_to(x + ox + math.cos(a) * l, y + oy + math.sin(a) * l, x + ox + math.cos(b) * l * 1.1, y + oy + math.sin(b) * l * 1.1, x + ox + math.cos(b) * l * 1.35 + 14, y + oy + math.sin(b) * l * 1.35); k.stroke()
    kind = 'OYOSOTOYSOGOYTO'
    for i, (x, y) in enumerate(P):
        q = kind[i % len(kind)]; t0 = g.uniform(0, 6.28); z = g.uniform(0, 6.28); R = dict(O=76, Y=68, S=62, T=60, G=58)[q] * g.uniform(.92, 1.08); sq = g.uniform(.82, 1.); X, Y = lobes(R, 6 if q in 'OY' else 9, t0, z); c = dict(O=('#e08a5a', '#e89a6a'), Y=('#ead98c', '#efe2a4'), S=('#cbcdb4', '#d6d8c2'), T=('#cdb676', '#d8c48c'), G=('#c2cc62', '#ced67c'))[q]
        for ox, oy in W9:
            if not (-90 < x + ox < S + 90 and -90 < y + oy < S + 90): continue
            k.save(); k.translate(x + ox, y + oy); k.rotate(z); k.scale(1, sq); k.set_source_rgb(*hx(c[0])); shape(X, Y); k.fill()
            if q in 'OY':
                for j in range(6):
                    a = t0 + (j + .5) * 1.0472; k.set_source_rgba(*hx(c[1]), .75); k.save(); k.rotate(a); k.scale(1, .62); k.arc(R * .56, 0, R * .34, 0, 6.3); k.fill(); k.restore(); k.set_source_rgba(*hx('#f6ead8' if q == 'O' else '#f7f0cc'), .92)
                    for d, l in ((-.30, .74), (-.10, .84), (.12, .80), (.32, .70)): k.set_line_width(1.8); k.move_to(math.cos(a + d * .5) * R * .30, math.sin(a + d * .5) * R * .30); k.curve_to(math.cos(a + d * .8) * R * .5, math.sin(a + d * .8) * R * .5, math.cos(a + d) * R * .6, math.sin(a + d) * R * .6, math.cos(a + d) * R * l, math.sin(a + d) * R * l); k.stroke(); k.arc(math.cos(a + d) * R * l, math.sin(a + d) * R * l, 2.6, 0, 6.3); k.fill()
                    k.set_line_width(2.4); k.move_to(math.cos(a + .5236) * R * .34, math.sin(a + .5236) * R * .34); k.line_to(math.cos(a + .5236) * R * .74, math.sin(a + .5236) * R * .74); k.stroke()
                k.set_source_rgb(*hx('#a9b08c')); k.arc(0, 0, R * .25, 0, 6.3); k.fill()
                for j in range(34): a, d = g.uniform(0, 6.28), g.uniform(0, .27) * R; k.set_source_rgba(*hx(('#8d9676', '#c6cbb0')[j % 2]), .9); k.arc(math.cos(a) * d, math.sin(a) * d, 2.6, 0, 6.3); k.fill()
            else:
                k.set_source_rgba(*hx(c[1]), .95); k.set_line_width(2.6)
                for ring in (.78, .52, .28):
                    n = int(3 + ring * 7)
                    for j in range(n): a = t0 + j / n * 6.283 + ring * 3; k.arc(math.cos(a) * R * ring * .72, math.sin(a) * R * ring * .72, R * .22, a - 1.5, a + 1.5); k.stroke()
                if q == 'T':
                    k.set_source_rgba(*hx('#efe6c8'), .85); k.set_line_width(1.5)
                    for j in range(9): a = t0 + (j - 4) * .16; k.move_to(0, 0); k.line_to(math.cos(a) * R * .66, math.sin(a) * R * .66); k.stroke()
            k.restore()
    save('bedcloth', grain(arr(s), 4, 1.1, 5), 84)
def finetweed():
    """the armchair's cushion: dark threads of brown and grey, no pattern larger than a thread"""
    S = 256; g = rs(77); a = np.zeros((S, S, 3), np.float32); C = np.array([hx(c)[::-1] for c in ('#3a332e', '#4a433c', '#2a2522', '#5c5248', '#6e6052', '#332d29')], np.float32) * 255; w = g.integers(0, 6, S // 2), g.integers(0, 6, S // 2)
    for j in range(S // 2):
        for i in range(S // 2): c = (C[w[0][i] if (i + j) % 2 else w[1][j]] * .28 + C[g.integers(0, 6)] * .72) * g.uniform(.72, 1.28); a[j * 2:j * 2 + 2, i * 2:i * 2 + 2] = c
    a = cv2.GaussianBlur(np.tile(a, (3, 3, 1)), (0, 0), .7)[S:2 * S, S:2 * S]; save('finetweed', a.clip(0, 255).astype(np.uint8), 82)
def birch():
    """bent birch under clear lacquer: pale, its grain hardly to be seen"""
    H, W = 256, 512; g = rs(91); c = np.array(hx('#dcb585'))[::-1].astype(np.float32) * 255; n = lambda sx, sy, q: (lambda z: z / z.std())(cv2.GaussianBlur(np.tile(rs(q).normal(0, 1, (H, W)).astype(np.float32), (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[H:2 * H, W:2 * W]); a = np.ones((H, W, 3), np.float32) * c * (1 + .045 * n(60, 2.0, 1) + .035 * n(110, 9, 2) + .02 * n(6, .7, 3))[..., None]; save('birch', a.clip(0, 255).astype(np.uint8), 84)
def door03():
    """the calendar on the grandmother's door in 2003: a pine clipped to a cone in a white dish, over it rocks in ink and violet; lines of writing only as strokes. And the blanket on her bed then: salmon, cream and brown, small figures run together"""
    W, H = 420, 872; s, k = surf(W, H, '#f4f2ec'); g = rs(331); k.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(420):
        t = g.uniform(0, 1) ** 1.3; x, y = g.uniform(-20, W * (.98 - .62 * t)), t * H * .42; c = ('#6d7078', '#8d8a9a', '#a59aa8', '#c3bcc4', '#54585e')[i % 5]; k.set_source_rgba(*hx(c), .10 + .16 * (1 - t)); l = g.uniform(18, 74); a = 1.15 + g.normal(0, .35); k.set_line_width(g.uniform(3, 20)); k.move_to(x, y); k.curve_to(x + math.cos(a) * l * .3 + 8, y + math.sin(a) * l * .3, x + math.cos(a) * l * .7 - 8, y + math.sin(a) * l * .7, x + math.cos(a) * l, y + math.sin(a) * l); k.stroke()
    cx = W * .57; y0, y1 = H * .245, H * .575; k.set_source_rgb(*hx('#4a3424')); k.set_line_width(26); k.move_to(cx - 14, H * .605); k.curve_to(cx + 16, H * .57, cx - 10, H * .52, cx + 6, H * .44); k.stroke()
    for j in range(8):
        t = j / 7; y = y0 + (y1 - y0) * t; hw = 14 + 128 * t ** .92
        for lay, (dy, cs) in enumerate(((9, ('#26381a', '#2f4420')), (3, ('#3f5a26', '#4d6c2c')), (-4, ('#6b8a34', '#8aa03a' if t < .4 else '#5f7f30')))):
            for q in range(int(26 + hw * 1.1)): u = g.uniform(-1, 1); k.set_source_rgba(*hx(cs[q % 2]), .92); k.arc(cx + u * hw * (1 - .06 * lay), y + dy + abs(u) ** 2 * 9 - g.uniform(0, 13) * (1 - u * u), g.uniform(4, 8.5), 0, 6.3); k.fill()
    for v0, v1, h0, h1, c in ((.27, .88, .600, .612, '#dfe0d6'), (.29, .86, .612, .660, '#cdd2c8'), (.33, .42, .660, .670, '#b8beb4'), (.74, .82, .660, .670, '#b8beb4')): k.set_source_rgb(*hx(c)); k.rectangle(W * v0, H * h0, W * (v1 - v0), H * (h1 - h0)); k.fill()
    for i, y in enumerate((.712, .752, .792)): k.set_source_rgba(*hx('#c06a80'), .8); k.set_line_width(3); k.set_dash([7, 4]); k.move_to(W * .16, H * y); k.line_to(W * (.92 - .05 * (i % 2)), H * y); k.stroke()
    k.set_dash([]); k.set_source_rgb(*hx('#2f6aa6')); k.set_line_width(13); k.set_dash([15, 7]); k.move_to(W * .20, H * .870); k.line_to(W * .90, H * .870); k.stroke(); k.set_line_width(4); k.set_dash([9, 5]); [(k.move_to(W * .32, H * y), k.line_to(W * .80, H * y), k.stroke()) for y in (.905, .932)]; k.set_dash([]); save('doorcal', cv2.GaussianBlur(arr(s), (0, 0), .8), 84)
    S = 512; s, k = surf(S, S, '#dcab88'); g = rs(332); W9 = [(a, b) for a in (-S, 0, S) for b in (-S, 0, S)]
    for i in range(1500):
        x, y, a, l, w = g.uniform(0, S), g.uniform(0, S), g.uniform(0, 6.28), g.uniform(6, 26), g.uniform(3, 9); c = ('#ecd9c2', '#cf8f66', '#e3b896', '#efe3d2', '#b9764f', '#d99a74', '#8a6248')[int(g.choice(7, p=[.24, .2, .2, .14, .1, .08, .04]))]
        for ox, oy in W9: k.save(); k.translate(x + ox, y + oy); k.rotate(a); k.set_source_rgba(*hx(c), .8); k.scale(l, w); k.arc(0, 0, 1, 0, 6.3); k.restore(); k.fill()
    for i in range(60):
        x, y, a = g.uniform(0, S), g.uniform(0, S), g.uniform(-.4, .4)
        for ox, oy in W9: k.save(); k.translate(x + ox, y + oy); k.rotate(a); k.set_source_rgba(*hx('#6f4c38'), .75); k.scale(15, 5); k.arc(0, 0, 1, 0, 6.3); k.restore(); k.fill()
    save('oldblanket', grain(arr(s), 6, 1.4, 5), 82)
def redsheet():
    """the sheet of the bed in the long room upstairs in 2016: more white than red, blossoms of coral and rose run together"""
    S = 640; s, k = surf(S, S, '#efcfc6'); g = rs(161); W9 = [(a, b) for a in (-S, 0, S) for b in (-S, 0, S)]
    for i in range(70):
        x, y, R, t0 = g.uniform(0, S), g.uniform(0, S), g.uniform(34, 62), g.uniform(0, 6.28); c = ('#d8504a', '#e27468', '#c93c40', '#e89a90')[i % 4]
        for ox, oy in W9:
            for j in range(6): a = t0 + j * 1.047; k.save(); k.translate(x + ox + math.cos(a) * R * .55, y + oy + math.sin(a) * R * .55); k.rotate(a); k.scale(1, .72); q = cairo.RadialGradient(0, 0, 2, 0, 0, R * .52); q.add_color_stop_rgba(0, *hx(c), .30); q.add_color_stop_rgba(.7, *hx(c), .72); q.add_color_stop_rgba(1, *hx(c), .10); k.set_source(q); k.arc(0, 0, R * .52, 0, 6.3); k.fill(); k.restore()
            k.set_source_rgba(*hx('#f7ece4'), .9); k.arc(x + ox, y + oy, R * .16, 0, 6.3); k.fill()
    for i in range(260):
        x, y, a, l = g.uniform(0, S), g.uniform(0, S), g.uniform(0, 6.28), g.uniform(8, 26); c = ('#d2524c', '#f6eae2', '#e08a80')[i % 3]
        for ox, oy in W9: k.set_source_rgba(*hx(c), .55); k.set_line_width(g.uniform(2, 5)); k.move_to(x + ox, y + oy); k.curve_to(x + ox + l * .4, y + oy - 5, x + ox + math.cos(a) * l * .7, y + oy + math.sin(a) * l * .7, x + ox + math.cos(a) * l, y + oy + math.sin(a) * l); k.stroke()
    save('redcloth', grain(arr(s), 5, 1.2, 6), 82)
def rings():
    """the dark cloth at the edge of the picture of 2003: white rings four centimetres across, uneven as if daubed"""
    S = 512; s, k = surf(S, S, '#15141b'); g = rs(171); n = 6; q = S / n
    for i in range(n):
        for j in range(n):
            x, y = (i + .5 * (j % 2) + g.normal(0, .06)) * q, (j + .5 + g.normal(0, .06)) * q; r = q * .215
            for ox in (-S, 0, S):
                for oy in (-S, 0, S):
                    k.set_source_rgb(*hx('#dcdce2')); t = np.linspace(0, 6.28319, 24); e = r * (1 + .12 * np.sin(t * 5 + i + j * 2) + .08 * np.sin(t * 8 + j)); k.set_line_width(q * .135); [(k.line_to if a else k.move_to)(x + ox + math.cos(b) * c, y + oy + math.sin(b) * c) for a, (b, c) in enumerate(zip(t[:-1], e))]; k.close_path(); k.stroke()
    save('rosettes', cv2.GaussianBlur(arr(s), (0, 0), .8), 84)
def petals96():
    """for the flowers of 1996, the tip at the top of each picture: the calla's sheath, yellow-green at its foot; tulip petals in orange flame with yellow lips, dark red, white flushed with pink"""
    S = 192; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); u, v = (xx + .5) / S * 2 - 1, 1 - (yy + .5) / S; col = lambda h: np.array(hx(h))[::-1].astype(np.float32) * 255; mix = lambda A, B, t: A * (1 - np.clip(t, 0, 1)[..., None]) + B * np.clip(t, 0, 1)[..., None]; one = np.ones((S, S, 3), np.float32); g = rs(196); st = cv2.GaussianBlur(g.normal(0, 1, (1, S)).astype(np.float32), (0, 0), 2.); st = np.repeat(st / st.std(), S, 0)[..., None]
    a = mix(one * col('#a9b84a'), col('#f5f2e6'), (v - .10) / .34); save('callaskin', (a * (1 + .012 * st)).clip(0, 255).astype(np.uint8), 86); e = np.clip((np.abs(u) - .45) / .45, 0, 1)
    a = mix(mix(one * col('#d8431e'), col('#e8842a'), 1.2 - v * 1.5), col('#f0c24a'), e * (.35 + .6 * v)); save('tulipfire', (a * (1 + .05 * st)).clip(0, 255).astype(np.uint8), 86)
    a = mix(mix(one * col('#a01a1c'), col('#7a1014'), 1 - v * 1.4), col('#c8382c'), e * .6); save('tulipred', (a * (1 + .05 * st)).clip(0, 255).astype(np.uint8), 86)
    a = mix(mix(one * col('#f3e6dc'), col('#e8a9b4'), (v - .35) * 1.3), col('#dfe0b0'), 1 - v / .22); save('tulipblush', (a * (1 + .025 * st)).clip(0, 255).astype(np.uint8), 86)
def bowl12():
    """the bowl of the wild peach of 2012, as far as its cloth lets one see it: washes of blue water and hills, a row of dark rocks, a few trees in thin strokes, clumps of leaves left white in cobalt; at its foot upright petals between two lines"""
    W, H = 640, 256; s, k = surf(W, H, '#dfe5ec'); g = rs(212); D, B, L_, P = '#22366e', '#2f4d92', '#7f9ac4', '#b4c5de'; k.set_line_cap(cairo.LINE_CAP_ROUND)
    def blob(x, y, a, b, h, al, t=0.):
        for q in (x - W, x, x + W): k.save(); k.translate(q, y); k.rotate(t); k.scale(a, b); k.new_path(); k.arc(0, 0, 1, 0, 6.2832); k.restore(); k.set_source_rgba(*hx(h), al); k.fill()
    for x0 in (0, 320):
        for i in range(16): blob(x0 + g.uniform(60, 300), 118 + g.normal(0, 16), g.uniform(24, 60), g.uniform(4, 11), (P, L_)[i % 2], .42, g.normal(0, .08))
        for i in range(9): x = x0 + 70 + i * 26; blob(x, 168 + g.normal(0, 4), g.uniform(22, 34), g.uniform(7, 12), L_, .55); blob(x + g.normal(0, 5), 160 + g.normal(0, 5), g.uniform(9, 19), g.uniform(7, 14), D, .86); blob(x + 6, 154, 6, 5, B, .8)
        for i in range(26): blob(x0 + g.normal(0, 26), g.uniform(8, 132), g.uniform(12, 26), g.uniform(10, 20), (D, B)[i % 2], .80)
        for i in range(44): blob(x0 + g.normal(0, 26), g.uniform(6, 136), g.uniform(6, 11), g.uniform(2, 3.6), '#e6ebf2', .92, g.uniform(0, 6.28))
        k.set_source_rgba(*hx(B), .9); k.set_line_width(2.4)
        for i in range(7): x = x0 + 176 + i * 9 + g.normal(0, 3); k.move_to(x, 138); k.curve_to(x + g.normal(0, 6), 122, x + g.normal(0, 8), 110, x + g.normal(0, 12), 96 + g.normal(0, 7)); k.stroke()
        for i in range(12): blob(x0 + 180 + g.uniform(0, 60), g.uniform(92, 112), g.uniform(5, 11), g.uniform(2, 4), B, .75, g.normal(0, .5))
        for i in range(8): blob(x0 + g.uniform(90, 300), g.uniform(28, 74), g.uniform(20, 46), g.uniform(2, 5), P, .5)
    for y, w in ((4, 5), (186, 3.4), (193, 2.), (247, 5)): k.set_source_rgb(*hx(B)); k.set_line_width(w); k.move_to(0, y); k.line_to(W, y); k.stroke()
    n = 40
    for i in range(n): x = (i + .5) * W / n; k.new_path(); k.move_to(x - 6.6, 244); k.curve_to(x - 7.6, 214, x - 3, 204, x, 199); k.curve_to(x + 3, 204, x + 7.6, 214, x + 6.6, 244); k.set_source_rgba(*hx(P), .8); k.fill_preserve(); k.set_source_rgb(*hx(D)); k.set_line_width(2.6); k.stroke(); k.move_to(x, 243); k.line_to(x, 211); k.set_line_width(2.2); k.stroke()
    save('bowl12', cv2.GaussianBlur(arr(s), (0, 0), .8), 86)
def bankcal08():
    """the calendar on the back wall as on 15 April 2008: yellow over orange, a white gourd of a purse between two red cushions in a glow of gold, a heap of gold and white blossom running along a torn edge; under it red, and in the
    middle of that the little green pad, a day behind: 14. Where its bank had its name and mark there are plain bars"""
    W, H = 288, 416; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); g = rs(408); X = lambda x: x * W; Y = lambda y: y * H; box = lambda x0, y0, x1, y1, q, a=1.: (c.set_source_rgba(*hx(q), a), c.rectangle(X(x0), Y(y0), X(x1 - x0), Y(y1 - y0)), c.fill())
    q = cairo.LinearGradient(0, 0, 0, Y(.66)); [q.add_color_stop_rgb(t, *hx(v)) for t, v in ((0, '#f2cf12'), (.20, '#f0c21c'), (.34, '#e8782a'), (.46, '#e2502a'), (.62, '#ea8a24'), (1, '#f0b42a'))]; c.set_source(q); c.paint()
    box(.22, .075, .80, .108, '#6a5a3a', .75); box(.24, .135, .80, .150, '#a8803a', .8);
    q = cairo.RadialGradient(X(.5), Y(.38), 0, X(.5), Y(.38), X(.42)); q.add_color_stop_rgba(0, *hx('#fbe58a'), .95); q.add_color_stop_rgba(1, *hx('#fbe58a'), 0); c.set_source(q); c.rectangle(0, Y(.2), W, Y(.45)); c.fill()
    for x0, x1 in ((.29, .47), (.55, .71)): box(x0, .325, x1, .465, '#b8302a', .92); box(x0, .325, x1, .345, '#d8584a', .8)
    c.set_source_rgb(*hx('#f3efe4')); c.move_to(X(.50), Y(.315)); c.curve_to(X(.42), Y(.33), X(.43), Y(.43), X(.485), Y(.475)); c.line_to(X(.54), Y(.475)); c.curve_to(X(.60), Y(.43), X(.60), Y(.33), X(.52), Y(.315)); c.fill(); c.set_source_rgb(*hx('#e9c23a')); c.save(); c.translate(X(.51), Y(.285)); c.scale(X(.13), Y(.024)); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    for i in range(170):                                                              # gold and blossom, thicker toward the sides
        t = g.uniform(-1, 1); x, y = .5 + .5 * t, .615 - abs(t) ** 1.5 * g.uniform(0, .17) - g.uniform(0, .035); w = g.uniform(.012, .030); c.set_source_rgba(*hx(['#f3efe0', '#e9e2cc', '#e0b43a', '#c98a26', '#dfe0c8', '#f6e7a8', '#8fa06a'][int(g.integers(7))]), .9); c.save(); c.translate(X(x), Y(y)); c.rotate(g.uniform(0, 3.1)); c.scale(X(w), X(w) * .62); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*hx('#c8302c')); c.move_to(0, H); c.line_to(0, Y(.632)); [c.line_to(X(i / 24), Y(.632 + .012 * math.sin(i * 1.9) + .008 * math.sin(i * 4.3))) for i in range(25)]; c.line_to(W, H); c.fill(); q = cairo.LinearGradient(0, Y(.63), 0, H); q.add_color_stop_rgba(0, 0, 0, 0, .10); q.add_color_stop_rgba(1, *hx('#e0603a'), .35); c.set_source(q); c.rectangle(0, Y(.64), W, H); c.fill()
    [box(.085, .690 + .034 * i, .115, .708 + .034 * i, '#f2cf6a', .9) for i in range(4)]; [box(.70, .70 + .030 * i, .92 - .06 * (i % 3), .706 + .030 * i, '#8f2a22', .7) for i in range(8)]; box(.86, .968, .95, .978, '#f0ddb0', .8)
    box(.262, .650, .634, .992, '#2a2018', .35); box(.255, .645, .625, .985, '#5f9a54'); box(.255, .682, .625, .862, '#c9cdd0'); box(.255, .872, .625, .955, '#bcd07a'); c.set_source_rgb(*hx('#3c8a5a')); c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(H * .150); e = c.text_extents('14'); c.move_to(X(.44) - e[2] / 2 - e[0], Y(.832)); c.show_text('14')
    c.set_font_size(H * .055); c.move_to(X(.415), Y(.932)); c.show_text('9'); [box(x, .895, x + .07, .903, '#6a8a5a', .8) for x in (.28, .53)]
    save('bankcal08', arr(s), 86)
def vinylred():
    """the leatherette of the red chairs: nearly black, veined with red as fine as hair"""
    S = 128; g = rs(19); n = np.zeros((S, S), np.float32)
    for th in np.linspace(0, np.pi, 9)[:-1]:
        q = np.tile(g.normal(0, 1, (S, S)).astype(np.float32), (3, 3)); K = np.zeros((9, 9), np.float32); d = np.array([math.cos(th), math.sin(th)]); cv2.line(K, tuple(int(round(v)) for v in 4 - d * 4), tuple(int(round(v)) for v in 4 + d * 4), 1., 1); f = cv2.filter2D(q, -1, K / K.sum())[S:2 * S, S:2 * S]; n = np.maximum(n, f / f.std())
    n = np.clip((n - 1.1) / 1.5, 0, 1)[..., None]; a = np.array(hx('#33101a'))[::-1] * (1 - n) + np.array(hx('#7a1c24'))[::-1] * n; save('vinylred', (a * 255).clip(0, 255).astype(np.uint8), 84)
def flaked13():
    """the wall under and beside the great mirror as on 28/9/2013, 2.60 m by 0.60 (z .25 to 2.85, y .12 to .72): one patch gone to the grey plaster, half a metre long, falling toward the right; round it and to both sides chips that curl off, each with its shadow. Where they are was read off the two photographs on the wall's own plane"""
    W, H = 1024, 240; X, Y = np.meshgrid((np.arange(W) + .5) / W * 2.60 + .25, .72 - (np.arange(H) + .5) / H * .60); n = cloud(1024, 9, 91)[:H]; f = cloud(1024, 3.2, 92)[:H]; n, f = n / n.std(), f / f.std()
    def spot(z, y, a, b, t=0.): u, v = (X - z) * math.cos(t) + (Y - y) * math.sin(t), -(X - z) * math.sin(t) + (Y - y) * math.cos(t); return np.exp(-(np.abs(u / a) ** 3 + np.abs(v / b) ** 3))
    core = spot(2.00, .335, .28, .078, -.41) * 5.2 + n * .62 + f * .40 > 2.6
    thin = np.max([spot(.57, .39, .27, .09) * .95, spot(1.20, .52, .11, .10) * .9, spot(1.62, .46, .14, .07), spot(2.41, .41, .28, .08) * 1.05, spot(2.14, .215, .16, .05) * .9], axis=0); chips = (thin * 1.9 + n * .55 + f * .85 > 2.55) & ~core
    m = (core | chips).astype(np.float32); edge = cv2.GaussianBlur(np.roll(m, (-2, -1), (0, 1)), (0, 0), 1.1) - cv2.GaussianBlur(m, (0, 0), 1.1)      # (a lifted rim: lit from above, dark under it)
    g = cloud(1024, 4, 93)[:H]; g = g / g.std(); a = np.zeros((H, W, 3), np.float32); a[:] = (188, 190, 189); a[core] = (118, 124, 127); a += (g * 9)[..., None] + (core * f * 10)[..., None]; a -= (np.clip(cv2.GaussianBlur(np.roll(m, (3, 1), (0, 1)), (0, 0), 1.4) - m * .2, 0, 1) * (~core) * 46)[..., None]; a += (np.clip(-edge, 0, 1) * 60)[..., None]
    rim = cv2.dilate(m, np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(rim, (0, 0), .8); save('flaked13', np.dstack([a.clip(0, 255).astype(np.uint8), (np.clip(al * 1.25 - .1, 0, 1) * 255).astype(np.uint8)]), 86)
def stoolweave():
    """the seat of the blue stools of September 2013: a cream plate cast as if it were plaited, ribbed bands crossing on the slant, a dark hole wherever four of them meet, an oval ring in the middle"""
    W, H = 320, 272; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*hx('#cfcfbd')); c.paint(); p = 36.; q = math.radians(38); k = 1 / math.sin(2 * q)
    def band(x0, x1, y, lit):
        g = cairo.LinearGradient(0, y - p * .38, 0, y + p * .38); g.add_color_stop_rgb(0, *hx('#bdbdab')); g.add_color_stop_rgb(.4, *hx(lit)); g.add_color_stop_rgb(1, *hx('#b8b8a5')); c.set_source(g); c.rectangle(x0, y - p * .40, x1 - x0, p * .80); c.fill(); c.set_source_rgba(*hx('#959583'), .55); c.set_line_width(1.2); [(c.move_to(x0, y + d * p), c.line_to(x1, y + d * p), c.stroke()) for d in (-.24, -.12, 0, .12, .24)]
    c.translate(W / 2, H / 2); c.save(); c.rotate(q); [band(-W, W, i * p, '#eeeede') for i in range(-9, 10)]; c.restore(); c.save(); c.rotate(-q)
    [band(x - p * .60 * k, x + p * .60 * k, i * p, '#e6e6d5') for i in range(-9, 10) for j in range(-9, 10) if (i + j) % 2 == 0 for x in ((j * p + i * p * math.cos(2 * q)) * k,)]; c.restore()      # the other way, over one and under the next
    for i in range(-9, 9):
        for j in range(-9, 9): a, b = (i + .5) * p, (j + .5) * p; x, y = (b - a) * .5 / math.sin(q), (a + b) * .5 / math.cos(q); c.set_source_rgb(*hx('#2c3550')); c.move_to(x - 6.4, y); c.line_to(x, y - 5.0); c.line_to(x + 6.4, y); c.line_to(x, y + 5.0); c.close_path(); c.fill()
    e = lambda r, col: (c.save(), c.scale(r, r * .66), c.arc(0, 0, 1, 0, 6.3), c.restore(), c.set_source_rgb(*hx(col)), c.fill()); e(25, '#b5b5a2'); e(23, '#e9e9d9'); e(15.5, '#8f8f7e'); e(14, '#2f3a5c')
    c.set_source_rgb(*hx('#dedecd')); c.set_line_width(16); c.rectangle(-W / 2, -H / 2, W, H); c.stroke(); save('stoolweave', arr(s), 86)
ALL = dict(stoolweave=stoolweave, flaked13=flaked13, bankcal08=bankcal08, vinylred=vinylred, yard19=yard19, bowl12=bowl12, petals96=petals96, rings=rings, redsheet=redsheet, door03=door03, birch=birch, bedcloth18=bedcloth18, finetweed=finetweed, veneers18=veneers18, cobalt=cobalt, damp=damp, crochet=crochet, frames14=frames14, tvshow=tvshow, tablethings=tablethings, leafvase=leafvase, redleafvase=redleafvase, petals=petals_, matred=RED, matgreen=GREEN, lace=lambda: undercloth('lace', True), laceplain=lambda: undercloth('laceplain', False), doily=paperlace, fig_green=ringtile, sofa96=sofacloths)
if __name__ == '__main__': [ALL[n]() for n in (sys.argv[1:] or ALL)]
