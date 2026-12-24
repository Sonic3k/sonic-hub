"""python3 pics_kem.py : what the ice-cream hall on Tràng Tiền wears: its boards of each time in plain letters, shelves of boxes, brick floor, iron lattice, the fronts across the street.
All drawn here; the round trade mark, the wrappers and the mascot of the real boards are left out"""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'nha-ba-ngoai', 'data', 'make')); from pics import *
def text(c, s, x, y, size, col, font='Fira Sans', bold=True, italic=False, out=None, ow=0, mid=True, sx=1., gap=0, fit=None):
    c.save(); c.select_font_face(font, 1 if italic else 0, 1 if bold else 0); c.set_font_size(size); e = c.text_extents(s); sx = min(sx, (fit or 1e9) / max(e[4], 1)); w = e[4] * sx + gap * len(s); c.translate(x - (w / 2 if mid else 0), y); c.scale(sx, 1); X = 0
    cols = col if isinstance(col, list) else [col]; n = 0
    for ch in s:
        c.move_to(X, 0); c.text_path(ch)
        if out: c.set_source_rgb(*hx(out)); c.set_line_width(ow); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgb(*hx(cols[n % len(cols)])); c.fill(); X += c.text_extents(ch)[4] + gap / sx; n += ch != ' '
    c.restore(); return w
def grad(c, w, h, a, b, down=True):
    g = cairo.LinearGradient(0, 0, 0 if down else w, h if down else 0); g.add_color_stop_rgb(0, *hx(a)); g.add_color_stop_rgb(1, *hx(b)); c.set_source(g); c.paint()
def cone(c, x, y, s, scoop='f4ecd6', waf='c98a3c'):
    """a scoop on its wafer, y: its tip"""
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 0); c.line_to(-.26, -.95); c.line_to(.26, -.95); c.close_path(); c.set_source_rgb(*hx(waf)); c.fill_preserve(); c.save(); c.clip(); c.set_source_rgba(.45, .25, .08, .6); c.set_line_width(.022)
    for i in range(-6, 7): c.move_to(i * .1 - .5, -1); c.line_to(i * .1 + .1, 0); c.stroke(); c.move_to(i * .1 + .5, -1); c.line_to(i * .1 - .1, 0); c.stroke()
    c.restore(); c.new_path(); c.arc(0, -1.12, .33, 0, 7); c.set_source_rgb(*hx(scoop)); c.fill(); c.arc(-.09, -1.22, .13, 0, 7); c.set_source_rgba(1, 1, 1, .5); c.fill(); c.restore()
def bar(c, x, y, s, a, col, band):
    """an ice on its stick in a plain wrapper"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.rectangle(-.05, .4, .1, .28); c.set_source_rgb(*hx('d9b98a')); c.fill(); c.rectangle(-.19, -.55, .38, 1.0); c.set_source_rgb(*hx(col)); c.fill(); c.rectangle(-.19, -.18, .38, .22); c.set_source_rgb(*hx(band)); c.fill(); c.rectangle(-.19, -.55, .07, 1.0); c.set_source_rgba(1, 1, 1, .35); c.fill(); c.restore()
MANY = ['3f8f5a', 'd8702a', 'c8465a', '7a9a2a', '7a5a9a', 'd98a1a', '2f8a9a']
def dots_(c, w, h, cols, n, r0, r1, seed, where=None):
    q = np.random.default_rng(seed)
    for _ in range(n): x, y = (q.random() * w, q.random() * h) if not where else where(q); c.arc(x, y, q.uniform(r0, r1), 0, 7); c.set_source_rgba(*hx(cols[q.integers(len(cols))]), .8); c.fill()
def sign08(c, w, h):
    grad(c, w, h, 'f6f3b4', 'cfe08e'); edge = lambda q: ((q.random() * w * .10 if q.random() < .5 else w - q.random() * w * .10), h - abs(q.normal(0, h * .22))); dots_(c, w, h, ['d8402a', 'e88a2a', 'f4c83a', '5a9a3a'], 60, h * .03, h * .09, 3, edge)
    text(c, 'CÔNG TY CỔ PHẦN TRÀNG TIỀN', w * .5, h * .27, h * .17, '2f5f8a', sx=1.25); text(c, 'KEM ĐẶC BIỆT TRÀNG TIỀN', w * .5, h * .80, h * .44, MANY, 'Gelasio', out='fdfdf2', ow=h * .05, sx=1.12, fit=w * .90)
def inner08(c, w, h):
    grad(c, w, h, 'e9efb0', 'a9cf6a'); c.rectangle(0, 0, w * .12, h); c.set_source_rgb(*hx('c8321e')); c.fill(); c.rectangle(w * .88, 0, w * .12, h); c.fill(); dots_(c, w, h, ['f4c83a', 'e88a2a', '5a9a3a'], 34, h * .05, h * .13, 5, lambda q: ((q.random() * w * .12 if q.random() < .5 else w - q.random() * w * .12), q.random() * h))
    text(c, 'CÔNG TY CỔ PHẦN TRÀNG TIỀN', w * .5, h * .30, h * .15, '2f5f8a', sx=1.2); text(c, 'KEM ĐẶC BIỆT TRÀNG TIỀN', w * .5, h * .76, h * .30, 'c8281e', 'Gelasio', out='fff6d0', ow=h * .035, sx=1.1, fit=w * .72)
def price(c, w, h, bg, head, ink, rows=('Kem cốm', 'Kem đậu xanh', 'Kem sô-cô-la', 'Kem dừa', 'Kem sữa', 'Kem ốc quế', 'Kem tươi')):
    c.set_source_rgb(*hx(bg)); c.paint(); text(c, 'BẢNG GIÁ', w * .5, h * .14, h * .10, head)
    for i, s in enumerate(rows):
        y = h * (.27 + i * .098); text(c, s, w * .08, y, h * .058, ink, bold=False, mid=False); c.set_source_rgba(*hx(ink), .55); x = w * .60
        while x < w * .92: c.arc(x, y - h * .008, h * .005, 0, 7); c.fill(); x += h * .022
def stripes(c, w, h, a='e9e23a', b='9ec22f', n=12):
    for i in range(n): c.rectangle(0, i * h / n, w, h / n + 1); c.set_source_rgb(*hx(a if i % 2 else b)); c.fill()
def cones10(c, w, h): stripes(c, w, h, 'f0e24a', 'c4cf3a', 8); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .46, h * .32, 'd8581e', sx=1.1); text(c, 'ĐIỂM BÁN KEM ỐC QUẾ', w * .5, h * .80, h * .20, 'c03a1e', sx=1.1)
def poster(c, w, h):
    grad(c, w, h, 'f4d23a', 'e8b02a'); text(c, 'KEM TRÀNG TIỀN', w * .62, h * .24, h * .15, 'c8281e', out='fff6d0', ow=h * .014, fit=w * .62); c.rectangle(w * .08, h * .40, w * .84, h * .42); g = cairo.LinearGradient(0, h * .4, 0, h * .82); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, 'b9d8ea'), (.45, 'e8eee2'), (.5, '6f8f6a'), (1, '8fb0a8'))]; c.set_source(g); c.fill()
    for i in range(9): x = w * (.12 + i * .095); c.rectangle(x, h * .50, w * .075, h * .20); c.set_source_rgb(*hx('e6cf9a' if i % 2 else 'd9b98a')); c.fill(); [(c.rectangle(x + w * .012 + j * w * .03, h * .54, w * .018, h * .05), c.set_source_rgb(*hx('6a5a4a')), c.fill()) for j in (0, 1)]
    for x in (.10, .22): c.arc(w * x, h * .18, h * .05, 0, 7); c.set_source_rgb(*hx('d8a02a')); c.fill(); c.rectangle(w * x - h * .012, h * .2, h * .024, h * .1); c.fill(); c.rectangle(w * x - h * .04, h * .29, h * .08, h * .02); c.fill()
    [text(c, '★', w * (.35 + i * .06), h * .94, h * .07, 'c8281e', 'DejaVu Sans') for i in range(5)]
def lake(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, h); [g.add_color_stop_rgb(t, *hx(q)) for t, q in ((0, '3f8fd0'), (.45, 'a9d4ea'), (.5, '3f7a4a'), (.62, '2f6a4a'), (.63, '4f9ab8'), (1, '2f7aa8'))]; c.set_source(g); c.paint(); q = np.random.default_rng(2)
    for i in range(40): c.arc(q.random() * w, h * (.5 + q.normal(0, .02)), h * q.uniform(.03, .09), 0, 7); c.set_source_rgb(*hx(['2f6a3a', '3f7a42', '55904a'][q.integers(3)])); c.fill()
    [(c.rectangle(w * .46 - s * w, h * (.40 + i * .06), s * 2 * w, h * .055), c.set_source_rgb(*hx('c9bfa6')), c.fill()) for i, s in enumerate((.018, .028, .040))]
def ices(c, w, h, y, s):
    for i, (x, a, col, bd) in enumerate(((.20, -.35, 'b8d23a', '3f8a3a'), (.255, -.25, 'f4c83a', 'c8702a'), (.31, -.15, '6a3a24', 'd9a04a'), (.365, -.05, '3f9a4a', 'f4ecd6'), (.64, .1, '8a4a9a', 'f0d0e0'), (.70, .2, 'c8324a', 'f4d0c0'), (.76, .3, '5a3420', 'd9b06a'))): bar(c, w * x, y, s, a, col, bd)
    cone(c, w * .47, y + s * .62, s * .85, 'f3dce0'); cone(c, w * .545, y + s * .62, s * .85, 'f6f0dc')
def sign13(c, w, h):
    grad(c, w, h, '8fc53a', 'f4f6ea'); ices(c, w, h, h * .40, h * .50); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .94, h * .25, '7a1f3a', sx=1.15)
def front13(c, w, h):
    c.set_source_rgb(*hx('8fd63a')); c.paint(); [(c.rectangle(x * w, h * (.08 + i * .075), w * .075, h * .032), c.set_source_rgb(*hx('f2f8e2')), c.fill()) for x in (.02, .905) for i in range(12)]; c.set_source_rgba(.25, .45, .08, .35); c.set_line_width(2); [(c.move_to(w * i / 8, 0), c.line_to(w * i / 8, h), c.stroke()) for i in range(1, 8)]; [(c.move_to(0, h * i / 3), c.line_to(w, h * i / 3), c.stroke()) for i in (1, 2)]
    c.arc(w * .5, h * .33, h * .21, 0, 7); c.set_source_rgb(*hx('f6f6ee')); c.fill_preserve(); c.set_source_rgb(*hx('a8283a')); c.set_line_width(h * .02); c.stroke(); cone(c, w * .5, h * .49, h * .24); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .86, h * .23, 'c0202a', sx=1.1, out='8a141c', ow=2, fit=w * .76)
def fascia13(c, w, h): grad(c, w, h, '5f9a2a', '78b532'); text(c, 'CÔNG TY CỔ PHẦN KEM TRÀNG TIỀN', w * .5, h * .27, h * .15, 'a01f2a', sx=1.1); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .74, h * .42, 'a01f2a', sx=1.15); text(c, '35 Tràng Tiền', w * .5, h * .95, h * .13, 'a01f2a')
def red17(c, w, h): c.set_source_rgb(*hx('b4142c')); c.paint(); text(c, 'CÔNG TY CỔ PHẦN KEM TRÀNG TIỀN', w * .5, h * .70, h * .52, 'f6eef0', sx=1.1)
def fascia17(c, w, h): grad(c, w, h, '2f7a3a', '58a83a'); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .62, h * .50, 'a8142c', sx=1.15, out='f4f6ea', ow=h * .05); c.rectangle(0, h * .78, w, h * .22); c.set_source_rgb(*hx('b4142c')); c.fill(); text(c, '35 Tràng Tiền · Hoàn Kiếm · Hà Nội', w * .5, h * .95, h * .13, 'f6eef0')
def letters08(c, w, h): c.set_source_rgb(*hx('efece2')); c.paint(); text(c, 'KEM TRÀNG TIỀN', w * .5, h * .70, h * .52, MANY, 'Gelasio', sx=1.15); text(c, 'CÔNG TY CỔ PHẦN TRÀNG TIỀN', w * .5, h * .93, h * .14, '2f5f8a')
def panel(c, w, h, a='96cc3a', b='d8ea9a'):
    grad(c, w, h, a, b); c.arc(w * .5, h * .20, w * .30, 0, 7); c.set_source_rgb(*hx('f6f6ee')); c.fill_preserve(); c.set_source_rgb(*hx('a8283a')); c.set_line_width(w * .03); c.stroke(); cone(c, w * .5, h * .285, w * .34); bar(c, w * .36, h * .62, w * .62, -.12, '3f9a4a', 'f4ecd6'); bar(c, w * .66, h * .66, w * .62, .14, '6a3a24', 'd9a04a')
def boxes(c, w, h, cols, seed, nx=16, ny=6):
    c.set_source_rgb(*hx('3a4038')); c.paint(); q = np.random.default_rng(seed)
    for j in range(ny):
        y0 = h * j / ny; c.rectangle(0, y0 + h / ny * .93, w, h / ny * .07); c.set_source_rgb(*hx('e8e8e2')); c.fill()
        for i in range(nx):
            x = w * i / nx; k = q.integers(1, 4); col = cols[q.integers(len(cols))]
            for z in range(k): c.rectangle(x + w / nx * .04, y0 + h / ny * (.93 - .28 * (z + 1)), w / nx * .92, h / ny * .265); c.set_source_rgb(*hx(col)); c.fill(); c.rectangle(x + w / nx * .30, y0 + h / ny * (.97 - .28 * (z + 1)), w / nx * .38, h / ny * .18); c.set_source_rgb(*hx(['f6f2e2', 'a8283a', 'f4e08a'][q.integers(3)])); c.fill()
def lattice(c, w, h):
    """the white iron of 2008: squares above, diamonds below, a bow with leaves between"""
    c.set_source_rgb(*hx('f0efe6')); c.set_line_width(w * .012); n = 7
    for i in range(n + 1): c.move_to(w * i / n, 0); c.line_to(w * i / n, h * .34); c.stroke()
    for j in range(4): c.move_to(0, h * .34 * j / 3); c.line_to(w, h * .34 * j / 3); c.stroke()
    c.rectangle(0, h * .34, w, h * .66); c.save(); c.clip()
    for i in range(-8, 16): c.move_to(w * i / 6, h * .34); c.line_to(w * i / 6 + h * .66, h); c.stroke(); c.move_to(w * i / 6, h * .34); c.line_to(w * i / 6 - h * .66, h); c.stroke()
    c.restore(); c.set_line_width(w * .022); c.rectangle(w * .011, h * .006, w * .978, h * .988); c.stroke(); c.move_to(0, h * .34); c.line_to(w, h * .34); c.stroke()
def opposite(c, w, h, wall, trim, wins, sh, arch, n=5, board=None, letters=''):
    """a front across the street: a shop floor, two floors of windows, a cornice"""
    c.set_source_rgb(*hx(wall)); c.paint(); q = np.random.default_rng(len(letters) + n)
    for y, t in ((.0, .05), (.34, .02), (.655, .02)): c.rectangle(0, h * y, w, h * t); c.set_source_rgb(*hx(trim)); c.fill()
    for f in range(2):
        for i in range(n):
            x = w * (i + .5) / n; ww = w / n * .42; y0, y1 = h * (.09 + f * .31), h * (.30 + f * .31); c.new_path()
            if arch: c.move_to(x - ww / 2, y1); c.line_to(x - ww / 2, y0 + ww / 2); c.arc(x, y0 + ww / 2, ww / 2, math.pi, 0); c.line_to(x + ww / 2, y1); c.close_path()
            else: c.rectangle(x - ww / 2, y0, ww, y1 - y0)
            c.set_source_rgb(*hx(trim)); c.set_line_width(w * .012); c.stroke_preserve(); c.set_source_rgb(*hx(wins)); c.fill(); [(c.rectangle(x + s * ww * .5 - (ww * .36 if s < 0 else 0), y0 + (ww * .5 if arch else 0), ww * .36, y1 - y0 - (ww * .5 if arch else 0)), c.set_source_rgb(*hx(sh)), c.fill()) for s in (-1, 1)]
    c.rectangle(0, h * .70, w, h * .30); c.set_source_rgb(*hx('3a3a38')); c.fill(); c.rectangle(0, h * .68, w, h * .075); c.set_source_rgb(*hx(board or trim)); c.fill()
    if letters: text(c, letters, w * .5, h * .738, h * .05, 'f6f2e2' if board else '6a2a24', sx=1.2)
    for i in range(n): x = w * i / n; c.rectangle(x + w * .01, h * .775, w / n - w * .02, h * .225); c.set_source_rgb(*hx(['5a6468', '6f6a5a', '4a5256', '7a7468'][q.integers(4)])); c.fill(); c.rectangle(x + w * .03, h * .80, w / n * .5, h * .11); c.set_source_rgba(.95, .9, .75, .35); c.fill()
def upper(c, w, h, wall, trim, sash):
    """the old house over the arcade: bow windows under their fans, a parapet that rises and falls"""
    c.set_source_rgb(*hx(wall)); c.paint(); c.rectangle(0, h * .90, w, h * .10); c.set_source_rgb(*hx(trim)); c.fill(); c.rectangle(0, h * .13, w, h * .035); c.fill(); n = 9
    for i in range(n):
        x = w * (i + .5) / n; r = w / n * .30; y = h * .52; c.new_path(); c.move_to(x - r, h * .86); c.line_to(x - r, y); c.arc(x, y, r, math.pi, 0); c.line_to(x + r, h * .86); c.close_path(); c.set_source_rgb(*hx(trim)); c.set_line_width(h * .055); c.stroke_preserve(); c.set_source_rgb(*hx('3a3e40')); c.fill_preserve(); c.save(); c.clip(); c.set_source_rgb(*hx(sash)); c.set_line_width(h * .016)
        for a in np.linspace(0, math.pi, 7): c.move_to(x, y); c.line_to(x - math.cos(a) * r, y - math.sin(a) * r); c.stroke()
        c.arc(x, y, r * .45, math.pi, 0); c.stroke(); [(c.move_to(x + s * r, y), c.line_to(x + s * r, h * .86), c.stroke()) for s in (-.5, 0, .5)]; [(c.move_to(x - r, q), c.line_to(x + r, q), c.stroke()) for q in (y, h * .66)]; c.restore(); c.rectangle(x - r * .16, y - r - h * .06, r * .32, h * .09); c.set_source_rgb(*hx(trim)); c.fill()
        c.move_to(x - w / n * .5, h * .11); c.curve_to(x - w / n * .2, h * .11, x - w / n * .2, h * .02, x, h * .02); c.curve_to(x + w / n * .2, h * .02, x + w / n * .2, h * .11, x + w / n * .5, h * .11); c.set_line_width(h * .02); c.set_source_rgb(*hx(trim)); c.stroke()
if __name__ == '__main__':
    F = dict(k_sign08=(2048, 410, sign08), k_inner08=(1280, 320, inner08), k_price08=(384, 512, lambda c, w, h: price(c, w, h, 'eef2f2', 'c8281e', '2f4a8a')), k_price13=(384, 512, lambda c, w, h: price(c, w, h, 'cfe88a', '8a1f3a', '4a3a1a')), k_letters08=(2048, 330, letters08), k_cones10=(1280, 300, cones10), k_poster=(1024, 640, poster), k_lake=(512, 340, lake), k_sign13=(2048, 400, sign13), k_front13=(2048, 860, front13), k_fascia13=(2048, 300, fascia13), k_red17=(2048, 200, red17), k_fascia17=(2048, 330, fascia17), k_panel13=(256, 820, panel), k_panel17=(256, 820, lambda c, w, h: panel(c, w, h, '4f9a3a', 'a8d86a')),
             k_boxes08=(1024, 512, lambda c, w, h: boxes(c, w, h, ['f0e8d0', 'c9dca0', 'e8c8a0', 'b8d0e0', 'f0c0b8', '9ab86a'], 3)), k_boxes13=(1024, 512, lambda c, w, h: boxes(c, w, h, ['86c03a', '9ad04a', '6fae34', 'b8dc6a'], 4)), k_up08=(2048, 440, lambda c, w, h: upper(c, w, h, 'e2b8a4', 'f0e2d4', 'e8e2d4')), k_up13=(2048, 440, lambda c, w, h: upper(c, w, h, 'ecd79a', 'f6eed2', 'f2ecd8')), k_opp1=(1024, 768, lambda c, w, h: opposite(c, w, h, 'e2c98a', 'f0e6c8', '4a4640', '4f7a62', True, 5, None, 'HIỆU SÁCH')), k_opp2=(1024, 768, lambda c, w, h: opposite(c, w, h, 'd8d2c2', 'f0ede2', '4a4e52', '8a9298', False, 6)), k_opp3=(1024, 768, lambda c, w, h: opposite(c, w, h, 'e6d5a4', 'f4ecd2', '4a463c', '7a5238', True, 4, '8a2a24', 'NHÀ HÁT KỊCH')))
    for n, (w, h, f) in F.items(): s, c = surf(w, h); f(c, w, h); save(n, grain(arr(s), 2, .8, 4), 88)
    s, c = surf(1024, 256); stripes(c, 1024, 256); save('k_stripes', arr(s)); s, c = surf(512, 768); lattice(c, 512, 768); save('k_lattice', arr(s, True), 88)
    tiles('k_brickfloor', 6, 768, ['94523e', '8a4a3a', '9c5c48', '824636', '97584a'], '4a3e38', 5, 8, 4, 7); 
    S = 512; x = np.arange(S) / S * 10 % 1; v = 236 - 34 * np.exp(-((x - .5) / .035) ** 2) - 20 * np.exp(-((x - .60) / .03) ** 2) + 10 * np.exp(-((x - .44) / .03) ** 2); a = np.repeat(v[None, :, None], S, 0).repeat(3, 2).astype(np.float32) * np.array([.975, 1., .99], np.float32); save('k_ribs', grain(a.clip(0, 255).astype(np.uint8), 2.2, 1.5, 7))
    a = np.zeros((S, S, 3), np.float32); q = np.random.default_rng(8); a[:] = np.array(hx('b8a894'))[::-1] * 255
    for j in range(8):
        for i in range(-1, 5): x = int((i + (j % 2) * .5) * S / 4); y = j * S // 8; a[y + 4:y + S // 8 - 3, max(x + 4, 0):max(x + S // 4 - 3, 0)] = np.array(hx(['a4533c', '94452f', 'b0614a', '8a3f2c'][q.integers(4)]))[::-1] * 255 + q.normal(0, 7)
    save('k_brickwall', grain((a + (cloud(S, 9, 4) * 7)[..., None]).clip(0, 255).astype(np.uint8), 5, 1, 6)); print('drawn')
