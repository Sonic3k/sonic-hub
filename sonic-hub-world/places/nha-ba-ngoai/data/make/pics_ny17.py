"""python3 pics_ny17.py : the wire of a bicycle's basket, and what the table of New Year's Day 2017 wears, on one sheet of 4 x 3 (the great dish takes four of them). By rows: the great oval dish with a brick-red edge, navy and orange fields under a lattice; a white plate
with sprays of blue flowers; the soup; a cream plate with a red ring, eaten empty; meat cooked in caramel; wings from the grill; potatoes fried in wedges; the flesh of a fish; the blue on the big bowl, the lid of the green bottle and its label
(grey strokes, nothing to read). Drawn, never cut from a photograph. The brushes are those of pics.py"""
from pics import *
from pics_fine import rs
S_ = 320
def sheet():
    s, c = surf(4 * S_, 3 * S_, '#808080'); C = S_; T = 2 * math.pi
    def cell(i, j, bg, seed, w=1, h=1): c.save(); c.translate(i * C, j * C); c.rectangle(0, 0, w * C, h * C); c.clip(); c.set_source_rgb(*hx(bg)); c.paint(); return rs(seed)
    def dot(x, y, a, b, h, al=1., t=0.): c.save(); c.translate(x, y); c.rotate(t); c.scale(a, b); c.new_path(); c.arc(0, 0, 1, 0, T); c.restore(); c.set_source_rgba(*hx(h), al); c.fill()
    def ring(x, y, r0, r1, h, al=1.): c.new_path(); c.arc(x, y, r1, 0, T); c.new_sub_path(); c.arc_negative(x, y, r0, T, 0); c.set_source_rgba(*hx(h), al); c.fill()
    def wedge(o, r0, r1, a, b, h): c.new_path(); c.arc(o, o, r1, a, b); c.arc_negative(o, o, r0, b, a); c.close_path(); c.set_source_rgb(*hx(h)); c.fill()
    # the great dish
    g = cell(0, 0, '#b4513a', 301, 2, 2); o = 320; R = 316; P = lambda r, a: (o + R * r * math.cos(a), o + R * r * math.sin(a)); ring(o, o, 0, R, '#b9563e'); ring(o, o, 0, R * .930, '#e8cdbd'); n = 96
    for i in range(n):
        a = i / n * T
        for k, h in ((0, '#c4685a'), (.5, '#3b4a86')): x, y = P(.888, a + k * T / n); c.save(); c.translate(x, y); c.rotate(a + k * T / n + math.pi / 4); q = 5.6 if k else 7.4; c.rectangle(-q / 2, -q / 2, q, q); c.restore(); c.set_source_rgb(*hx(h)); (c.fill if k else c.stroke)()
    for i in range(8): x, y = P(.888, (i + .5) / 8 * T); c.save(); c.translate(x, y); c.rotate((i + .5) / 8 * T); c.rectangle(-13, -13, 26, 26); c.set_source_rgb(*hx('#232b4e')); c.fill(); c.set_source_rgb(*hx('#f0e4d6')); c.set_line_width(3.4); c.move_to(-7, -7); c.line_to(7, 7); c.move_to(-7, 7); c.line_to(7, -7); c.stroke(); c.restore()
    ring(o, o, R * .835, R * .848, '#5d7c4a'); ring(o, o, 0, R * .835, '#232c50')
    for i in range(8):
        a, b = i / 8 * T, (i + 1) / 8 * T; m = (a + b) / 2
        if i % 2:
            wedge(o, R * .42, R * .835, a + .03, b - .03, '#d5652c'); c.save(); c.new_path(); c.arc(o, o, R * .82, a + .05, b - .05); c.arc_negative(o, o, R * .62, b - .05, a + .05); c.close_path(); c.clip(); c.set_source_rgb(*hx('#56784a')); c.set_line_width(3.2)
            for k in range(-40, 41): x = o + k * 15; c.move_to(x - 330, 0); c.line_to(x + 330, 660); c.move_to(x + 330, 0); c.line_to(x - 330, 660)
            c.stroke(); c.restore()
            for k in range(3): x, y = P(.52, m + (k - 1) * .22); dot(x, y, 13, 13, '#efe0c8'); dot(x, y, 8, 8, '#c23c2a'); dot(x, y, 3.4, 3.4, '#e8c04a')
        else:
            x, y = P(.70, m); dot(x, y, 27, 27, '#efe6d8'); c.set_source_rgb(*hx('#3b4a86')); c.set_line_width(2.2)
            for k in range(16): t = k / 16 * T; c.move_to(x + 9 * math.cos(t), y + 9 * math.sin(t)); c.line_to(x + 26 * math.cos(t), y + 26 * math.sin(t))
            c.stroke(); dot(x, y, 8, 8, '#d5652c')
            for dr, da in ((.56, .20), (.56, -.20), (.79, .24), (.79, -.24), (.46, 0)): x, y = P(dr, m + da); dot(x, y, 8, 5, '#6f93a8', 1, m); dot(x, y, 3, 3, '#efe6d8')
    ring(o, o, R * .405, R * .425, '#d8a94a')
    for i in range(12): x, y = P(.24, i / 12 * T); dot(x, y, 20, 11, '#d5652c' if i % 2 else '#efe0c8', 1, i / 12 * T)
    dot(o, o, 34, 34, '#c23c2a'); c.restore()
    # a white plate, blue flowers on its border
    g = cell(2, 0, '#efeeea', 302); o = 160
    z = cairo.RadialGradient(o, o, 30, o, o, 118); z.add_color_stop_rgba(0, *hx('#cdbb9a'), .75); z.add_color_stop_rgba(.8, *hx('#dccfb6'), .55); z.add_color_stop_rgba(1, *hx('#efeeea'), 0); c.set_source(z); c.paint()
    for m in (.75, 2.75, 4.75):
        for i in range(26): a = m + g.normal(0, .20); r = 112 + g.normal(0, 13); x, y = o + r * math.cos(a), o + r * math.sin(a); dot(x, y, g.uniform(4, 9), g.uniform(2.4, 4.4), ('#26336c', '#33468c', '#26336c', '#8fbcd8')[i % 4], .95, g.uniform(0, T))
        for q in (-.13, .10): a = m + q; x, y = o + 114 * math.cos(a), o + 114 * math.sin(a); [dot(x + 9 * math.cos(t), y + 9 * math.sin(t), 6.4, 4.6, '#b9d3e4', 1, t) for t in np.arange(5) / 5 * T]; dot(x, y, 4, 4, '#e7e2c8')
        c.set_source_rgba(*hx('#4a5066'), .8); c.set_line_width(1.1)
        for i in range(4): a = m + .30 + i * .03; x, y = o + 104 * math.cos(a), o + 104 * math.sin(a); c.move_to(x, y); c.curve_to(x + g.normal(0, 24), y + g.normal(0, 24), x + g.normal(0, 24), y + g.normal(0, 24), x + g.normal(0, 16), y + g.normal(0, 16)); c.stroke()
    c.restore()
    # the soup: brown, oily, thick with herbs
    g = cell(3, 0, '#6b4a16', 303)
    for i in range(260): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(6, 34), g.uniform(4, 16), ('#8a621c', '#5a3e14', '#a57822', '#4a4418', '#7a5a1a')[i % 5], .32, g.uniform(0, T))
    for i in range(130): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(3, 12), g.uniform(1.4, 4), ('#33381a', '#4a4a1c', '#26280f')[i % 3], .75, g.uniform(0, T))
    for i in range(12): x, y = g.uniform(30, C - 30, 2); dot(x, y, g.uniform(9, 20), g.uniform(6, 11), '#b8502a' if i % 2 else '#c8b874', .85, g.uniform(0, T))
    for i in range(90): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(1.2, 4), g.uniform(.8, 1.8), '#f0dcae', .75, g.uniform(0, T))
    c.restore()
    # the cream plate with its ring, eaten empty
    g = cell(2, 1, '#e9e0d0', 304); ring(o, o, 100, 119, '#98463c'); ring(o, o, 0, 100, '#d6c2a0')
    for i in range(46): a, r = g.uniform(0, T), g.uniform(0, 62); dot(o + 12 + r * math.cos(a), o + r * math.sin(a), g.uniform(6, 20), g.uniform(4, 11), ('#a88a60', '#8a6844', '#bfa278', '#6e5034')[i % 4], .40, g.uniform(0, T))
    c.restore()
    # meat in caramel
    g = cell(3, 1, '#40200f', 305)
    for i in range(420): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(4, 20), g.uniform(2, 7), ('#5c2e18', '#2a120a', '#7c4424', '#371a0e', '#1c0c07')[i % 5], .60, .35 + g.normal(0, .4))
    for i in range(120): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(1.5, 7), g.uniform(.9, 2.2), '#c08a58', .60, .35 + g.normal(0, .5))
    c.restore()
    # wings from the grill
    g = cell(0, 2, '#c08c50', 306)
    for i in range(240): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(10, 42), g.uniform(6, 20), ('#d3a266', '#a86c34', '#c99658', '#94582a', '#dcb27a')[i % 5], .36, g.uniform(0, T))
    for i in range(24): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(8, 22), g.uniform(5, 11), '#33200f', .62, g.uniform(0, T)); dot(x, y, g.uniform(4, 10), g.uniform(2, 6), '#1c110a', .75, g.uniform(0, T))
    for i in range(80): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(2, 9), g.uniform(1, 3), '#f2d6a4', .55, g.uniform(0, T))
    c.restore()
    # potatoes: yellow, browned at the edges of the picture
    g = cell(1, 2, '#e4c058', 307); z = cairo.LinearGradient(0, 0, 0, C); [z.add_color_stop_rgba(t, *hx(h), a) for t, h, a in ((0, '#a8701e', .9), (.16, '#cf9c3a', .6), (.4, '#f0d684', .5), (.62, '#e6c45e', .3), (.86, '#cc9434', .6), (1, '#9c641a', .9))]; c.set_source(z); c.paint()
    for i in range(170): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(10, 40), g.uniform(2, 7), '#f4dc92' if i % 2 else '#c08a30', .26, g.normal(0, .15))
    for i in range(9): x, y = g.uniform(0, C, 2); dot(x, y, 4, 3, '#4a3014', .8)
    c.restore()
    # the flesh of a fish: strands along it, the brown hollow where its bone lay, a rest of its skin along one side
    g = cell(2, 2, '#a58c72', 308)
    for i in range(560): x, y = g.uniform(-40, C, 2); c.set_source_rgba(*hx(('#c4ae90', '#86705a', '#b59c80', '#6c5644', '#d3c2a6', '#94785a')[i % 6]), .52); c.set_line_width(g.uniform(1, 4.4)); c.move_to(x, y); c.curve_to(x + 26, y + g.normal(0, 3), x + 52, y + g.normal(0, 4), x + g.uniform(50, 110), y + g.normal(0, 6)); c.stroke()
    for i in range(26): x, y = g.uniform(0, C), g.uniform(20, 250); dot(x, y, g.uniform(10, 34), g.uniform(2, 5), '#4e3c2e', .42, g.normal(0, .12))
    dot(160, 158, 230, 12, '#54402f', .75); dot(160, 300, 260, 26, '#4a5256', .95); dot(160, 276, 240, 9, '#a9aca2', .75)
    for i in range(46): dot(g.uniform(0, C), g.uniform(290, 320), g.uniform(4, 13), g.uniform(2, 4), '#262d33' if i % 3 else '#79858a', .75, g.normal(.5, .3))
    c.restore()
    # the blue on the big bowl (upper half); the bottle's lid and its label (lower half)
    g = cell(3, 2, '#e4eaf0', 309); [(c.set_source_rgba(*hx('#56789e'), .9), c.set_line_width(w), c.move_to(0, y), c.line_to(C, y), c.stroke()) for y, w in ((8, 3.6), (17, 1.6))]
    for i in range(70): x = g.uniform(0, C); y = 146 - 80 * abs(math.sin(x / C * T)) * g.uniform(.2, 1.); dot(x, y, g.uniform(7, 26), g.uniform(3, 9), ('#7c9fc4', '#4f76a4', '#a9c2da', '#3c5f90')[i % 4], .50, g.normal(0, .3))
    for i in range(26): x = g.uniform(0, C); y = g.uniform(84, 140); c.set_source_rgba(*hx('#33558a'), .8); c.set_line_width(1.6); c.move_to(x, y); c.line_to(x + g.normal(0, 4), y - g.uniform(10, 24)); c.stroke(); dot(x, y - 18, 8, 5, '#4f76a4', .7)
    c.rectangle(0, 160, 160, 160); c.set_source_rgb(*hx('#cfe0e6')); c.fill(); c.save(); c.rectangle(0, 160, 160, 160); c.clip()
    for i in range(90): dot(g.uniform(0, 160), g.uniform(196, 262), g.uniform(5, 18), g.uniform(3, 8), ('#4f7a3a', '#7ba04e', '#2f5a30', '#a8bc6a')[i % 4], .8, g.normal(0, .3))
    dot(80, 214, 26, 5, '#e8eef0', .9); c.set_source_rgb(*hx('#c8322c')); c.set_line_width(20); c.new_path(); c.arc(80, 240, 70, .55, 2.6); c.stroke(); c.restore()
    c.rectangle(160, 160, 160, 160); c.set_source_rgb(*hx('#e9e8e0')); c.fill()
    for i in range(7):
        for k in range(17): y = 166 + k * 9; L = g.uniform(3, 7); c.rectangle(166 + i * 15, y, 8 * g.uniform(.6, 1.), L); c.set_source_rgba(*hx('#3f4346'), .80); c.fill()
    for i in range(22): c.rectangle(276, 220 + i * 3.8, 36, g.uniform(1, 2.8)); c.set_source_rgb(*hx('#2b2d2f')); c.fill()
    c.restore(); a = arr(s).copy()
    # the lamp over the table makes pale what was drawn as the photographs (taken under it) have it: wings, potatoes and fish drawn deeper by as much
    for i, j, q in ((0, 2, (.25, .42, .60)), (1, 2, (.28, .62, .86)), (2, 2, (.40, .50, .58)), (3, 1, (.75, .72, .72))): b = a[j * C:(j + 1) * C, i * C:(i + 1) * C]; b[:] = deeper(b, q)
    save('ny17', a, 88)
def deeper(a, q):
    """a picture's light taken down by q (blue, green, red)"""
    l = a.astype(np.float32) / 255; l = np.where(l <= .04045, l / 12.92, ((l + .055) / 1.055) ** 2.4) * np.array(q, np.float32); return (np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055) * 255).clip(0, 255).astype(np.uint8)
def basket():
    """the wire of a bicycle's basket: black, in upright lozenges"""
    S, nx, ny = 384, 12, 8; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; d = np.minimum(*[abs(((x * nx + z * y * ny) % 1) - .5) / math.hypot(nx, ny) * S for z in (1, -1)]); a = np.zeros((S, S, 4), np.uint8); a[..., :3] = (26, 24, 24); a[..., 3] = (np.clip(3.4 - d, 0, 1) * 255).astype(np.uint8); save('basketwire', a, 90)
def foil():
    """kitchen foil crumpled and smoothed out again, a piece 18 cm wide: small faces that lie every way, one bright, the next dark, fine bright creases between them"""
    from scipy.spatial import cKDTree
    S = 512; r = rs(321); y, x = np.mgrid[0:S, 0:S].astype(np.float32); X = np.stack([x + soft(r.normal(0, 1, (S, S)).astype(np.float32), 9) * 90, y + soft(r.normal(0, 1, (S, S)).astype(np.float32), 9) * 90], 2); a = np.zeros((S, S), np.float32); e = np.zeros((S, S), np.float32)
    for n, w, sl in ((60, .40, .006), (240, .42, .015), (1300, .18, .030)):
        p = r.uniform(0, S, (n, 2)); q = np.concatenate([p + [i * S, j * S] for i in (-1, 0, 1) for j in (-1, 0, 1)]); d, k = cKDTree(q).query(X.reshape(-1, 2), k=2); d, k = d.reshape(S, S, 2), k.reshape(S, S, 2) % n; v, g = r.beta(.9, .9, n), r.normal(0, sl, (n, 2)); near = np.concatenate([p] * 1)[k[..., 0]]; o = (X - near + S / 2) % S - S / 2
        a += w * np.clip(v[k[..., 0]] + (o * g[k[..., 0]]).sum(2), 0, 1); e = np.maximum(e, np.clip(1.6 - (d[..., 1] - d[..., 0]) * .5, 0, 1) * (r.uniform(0, 1, n)[k[..., 0]] > .45) * w * 2.0)
    a = np.clip((a - .5) * 1.0 + .66, .30, .96); a = np.clip(a + e * .26, 0, 1); rgb = a[..., None] * np.array([204, 209, 211.]) + 22; m = (cloud(S, 60, 322).clip(.8, 1.8) - .8)[..., None] * .5; rgb = rgb * (1 - m * np.array([.42, .22, .12])); save('foilcrush', cv2.GaussianBlur(rgb.astype(np.float32), (0, 0), .7).clip(0, 255).astype(np.uint8), 82)
def herbs():
    """leaves, stalk down: lettuce, pale and frilled at its lip; red perilla, all but black, toothed; a sprig of coriander; the leaf of a rose, five toothed leaflets on their stalk"""
    H, W = 384, 256; s, c = surf(4 * W, H); g = rs(323); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def blade(half, teeth, deep, cx):
        L, R_ = [], []
        for t in np.linspace(0, 1, 150): w = half(t); z = 1 + deep * (abs(math.sin(t * teeth * math.pi)) - .5) + g.normal(0, deep * .12); L.append((cx - w * z, H - 12 - t * (H - 26))); R_.append((cx + w * (1 + deep * (abs(math.sin(t * teeth * math.pi + .7)) - .5)), H - 12 - t * (H - 26)))
        return L + R_[::-1]
    def fill(P, h): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*hx(h)); c.fill_preserve(); c.save(); c.clip()
    # lettuce
    fill(blade(lambda t: 118 * (math.sin(min(1, t * 1.02 + .03) * math.pi) ** .62) * (.42 + .62 * t), 15, .15, 128), '#7fae3c')
    for i in range(300): t, u = g.uniform(0, 1), g.uniform(-1, 1); x, y = 128 + u * 120 * (.4 + .6 * t), H - 12 - t * 358; k = ('#a9cf62', '#5f9430', '#8fbd4a', '#c4dc86', '#4a7a26')[i % 5]; c.save(); c.translate(x, y); c.rotate(-math.pi / 2 + u * .9 + g.normal(0, .4)); c.scale(g.uniform(10, 34), g.uniform(4, 11)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*hx(k), .34); c.fill()
    for q in range(-5, 6): c.set_source_rgba(*hx('#d9e6ac'), .75); c.set_line_width(2.6 - .25 * abs(q)); c.move_to(128 + q * 2, H - 20 - 26 * abs(q)); c.curve_to(128 + q * 9, H - 110 - 20 * abs(q), 128 + q * 17, H - 200, 128 + q * 23, 60 + 6 * q * q); c.stroke()
    z = cairo.LinearGradient(128, H, 128, 40); z.add_color_stop_rgba(0, *hx('#eef0d2'), 1); z.add_color_stop_rgba(1, *hx('#c6da90'), .5); c.set_source(z); c.new_path(); c.move_to(116, H); c.line_to(140, H); c.line_to(131, 40); c.line_to(125, 40); c.close_path(); c.fill(); c.restore()
    # perilla
    fill(blade(lambda t: 100 * math.sin(min(1, t * .98 + .06) * math.pi) ** .85 * (1.12 - .55 * t) if t > .10 else 5, 17, .13, 384), '#3a2436')
    for i in range(150): t, u = g.uniform(.1, 1), g.uniform(-1, 1); x, y = 384 + u * 100 * (1.05 - .6 * t), H - 12 - t * 358; c.save(); c.translate(x, y); c.rotate(-math.pi / 2 + u * .9); c.scale(g.uniform(10, 26), g.uniform(3, 8)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*hx(('#54344e', '#241422', '#463a30', '#6a4860')[i % 4]), .40); c.fill()
    c.set_source_rgba(*hx('#7a5268'), .9); c.set_line_width(4); c.move_to(384, H); c.line_to(384, 40); c.stroke(); c.set_line_width(1.8); [(c.move_to(384, H - 70 - q * 42), c.curve_to(384 + d * 30, H - 92 - q * 42, 384 + d * 60, H - 116 - q * 40, 384 + d * (92 - 9 * q), H - 146 - q * 36), c.stroke()) for q in range(6) for d in (-1, 1)]; c.restore()
    # coriander
    c.set_source_rgb(*hx('#7ea24a')); c.set_line_width(5); c.move_to(640, H); c.curve_to(634, H - 90, 642, H - 150, 640, H - 200); c.stroke(); c.set_line_width(3.4)
    for x, y, r, y0 in ((640, 92, 66, H - 200), (566, 170, 52, H - 170), (716, 164, 54, H - 180), (592, 262, 34, H - 96), (690, 268, 34, H - 110)):
        c.set_source_rgb(*hx('#7ea24a')); c.move_to(640, y0); c.curve_to(640, y0 - 20, x, y + r + 20, x, y + r * .3); c.stroke(); a0 = math.atan2(y - y0, x - 640)
        for q, w in ((-1.05, .74), (-.5, .9), (0, 1.), (.5, .9), (1.05, .74)):
            t = a0 + q
            for m in (-.26, 0, .26): u, v = x + math.cos(t) * r * .42 * w, y + r * .30 + math.sin(t) * r * .42 * w; ex, ey = u + math.cos(t + m) * r * .52 * w, v + math.sin(t + m) * r * .52 * w; c.set_source_rgb(*hx(('#5f9a3a', '#4d8630', '#74ae48')[int(abs(q * 7 + m * 9)) % 3])); c.set_line_width(r * .34 * w); c.move_to(x, y + r * .30); c.line_to(ex, ey); c.stroke()
        for q in (-1.05, -.5, 0, .5, 1.05): c.set_source_rgba(*hx('#a6cc78'), .7); c.set_line_width(1.6); c.move_to(x, y + r * .3); c.line_to(x + math.cos(a0 + q) * r * .8, y + r * .3 + math.sin(a0 + q) * r * .8); c.stroke()
    # a rose's leaf
    c.set_source_rgb(*hx('#4a5a34')); c.set_line_width(5); c.move_to(896, H); c.curve_to(892, H - 80, 899, H - 160, 896, 150); c.stroke()
    for x, y, a_, L, w in ((896, 172, -math.pi / 2, 164, 52), (896, 236, -math.pi * .845, 122, 42), (896, 228, -math.pi * .155, 122, 42), (896, 322, -math.pi * .90, 112, 38), (896, 314, -math.pi * .10, 112, 38)):
        c.save(); c.translate(x, y); c.rotate(a_); P_ = []
        for sg in (-1, 1):
            R_ = [(10 + t * (L - 10), sg * w * (math.sin(min(1, t * .96 + .06) * math.pi) ** .8) * (1.18 - .42 * t) * (1 + .11 * ((t * 11) % 1 - .5))) for t in np.linspace(0, 1, 90)]; P_ += R_ if sg < 0 else R_[::-1]
        c.new_path(); [c.line_to(*p) for p in P_]; c.close_path(); c.set_source_rgb(*hx('#2c4a30')); c.fill_preserve(); c.save(); c.clip()
        for i in range(60): u, v = g.uniform(0, L), g.uniform(-w, w); c.save(); c.translate(u, v); c.rotate(.7 * (1 if v > 0 else -1)); c.scale(g.uniform(8, 22), g.uniform(2, 6)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*hx(('#3f6440', '#223a26', '#4a7048', '#1c3022')[i % 4]), .42); c.fill()
        c.set_source_rgba(*hx('#7f9a6a'), .75); c.set_line_width(2.6); c.move_to(0, 0); c.line_to(L, 0); c.stroke(); c.set_line_width(1.3); c.set_source_rgba(*hx('#7f9a6a'), .5); [(c.move_to(L * q, 0), c.curve_to(L * (q + .06), d * w * .4, L * (q + .12), d * w * .7, L * (q + .20), d * w), c.stroke()) for q in (.10, .24, .38, .52, .66) for d in (-1, 1)]; c.restore(); c.restore()
    a = arr(s, True); a[:, :W, :3] = deeper(a[:, :W, :3], (.42, .70, .60)); a[:, 2 * W:3 * W, :3] = deeper(a[:, 2 * W:3 * W, :3], (.55, .75, .70)); save('herbs17', a, 84)
if __name__ == '__main__': sheet(); basket(); foil(); herbs()
