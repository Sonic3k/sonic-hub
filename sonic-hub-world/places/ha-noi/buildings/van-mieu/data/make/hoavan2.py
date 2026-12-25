"""The temple's carved and painted pictures, several on one sheet so that what stands in a hall is drawn in few strokes. CELL: where on its sheet each lies (0…1, from the lower left).
python3 hoavan2.py [name …]"""
from hoavan import *
from vmtex import bleed, rng
import sys
CELL, T = {}, {}
def tex(f): T[f.__name__] = f; return f
def cell(sheet, W, H, **q):
    for k, (x0, y0, x1, y1) in q.items(): CELL[k] = (sheet, (x0 / W, 1 - y1 / H, x1 / W, 1 - y0 / H))
def put(o, a, x, y): o[y:y + a.shape[0], x:x + a.shape[1]] = a
def hophu(s, x, y, r, top=.95):
    """the guardian's face that holds an apron up: brows like clouds, round eyes, a broad nose, teeth, paws"""
    for f in (-1, 1):
        s.curl(x + f * r * .42, y - r * .50, r * .30, -math.pi / 2, f, 1.2, r * .13, top); s.line(cat([(x + f * r * .10, y - r * .22), (x + f * r * .38, y - r * .34), (x + f * r * .72, y - r * .20), (x + f * r * .95, y - r * .48)], 8), [r * .16, r * .18, r * .14, r * .04], top); s.ring(x + f * r * .34, y - r * .04, r * .17, r * .07, top); s.dot(x + f * r * .34, y - r * .04, r * .10, 1., .6); s.dot(x + f * r * .34, y - r * .03, r * .035, .9, dn=True)
        s.curl(x + f * r * .16, y + r * .24, r * .13, 0, f, .9, r * .08, top); s.line(cat([(x, y + r * .42), (x + f * r * .35, y + r * .46), (x + f * r * .66, y + r * .30), (x + f * r * .82, y + r * .04)], 8), [r * .13, r * .13, r * .10, r * .05], top); s.line([(x + f * r * .40, y + r * .46), (x + f * r * .36, y + r * .66)], [r * .10, r * .02], top)
        for k in range(5): a = -.9 + .42 * k; s.flame(x + f * r * .86, y + r * (-.30 + .16 * k), a if f > 0 else math.pi - a, r * (.85 - .05 * k), r * .17, .6 * f, top * .8)
        s.line(cat([(x + f * r * .62, y + r * .60), (x + f * r * .95, y + r * .52), (x + f * r * 1.15, y + r * .72)], 6), [r * .2, r * .18, r * .15], top * .9); [s.line([(x + f * r * (1.05 + .10 * k), y + r * .74), (x + f * r * (1.06 + .12 * k), y + r * .92)], [r * .08, 1], top) for k in range(3)]
    s.dot(x, y + r * .14, r * .17, top); s.ring(x, y - r * .48, r * .15, r * .06, top); s.dot(x, y - r * .48, r * .08, 1.); [s.line([(x + r * .13 * k, y + r * .46), (x + r * .13 * k, y + r * .56)], r * .09, top) for k in (-1.5, -.5, .5, 1.5)]; s.line(cat([(x - r * .3, y + r * .62), (x, y + r * .72), (x + r * .3, y + r * .62)], 6), r * .10, top * .9)
def phuong(s, x, y, r, f=1, top=.88):
    """a phoenix on the wing"""
    P = lambda a, b: (x + f * a * r, y + b * r); s.line(cat([P(1.05, -.62), P(.82, -.50), P(.62, -.18), P(.20, .08), P(-.35, .05)], 9), [r * .10, r * .12, r * .18, r * .34, r * .14], top); s.dot(*P(1.08, -.64), r * .10, top); s.line([P(1.12, -.64), P(1.34, -.54)], [r * .09, .8], top); [s.flame(*P(1.02, -.72), (-1.9 - .3 * k) if f > 0 else math.pi + 1.9 + .3 * k, r * .32, r * .07, .5 * f, top * .8) for k in range(3)]; s.dot(*P(1.11, -.66), r * .025, .9, dn=True)
    for k in range(6): a = (-2.35 - .20 * k); a = a if f > 0 else math.pi - a; s.leaf(*P(.10 - .07 * k, -.06), a, r * (1.05 - .09 * k), .20, .25 * f, top * .9)
    for k in range(5): a = (2.75 + .17 * k); a = a if f > 0 else math.pi - a; q = P(-.30, .04 + .02 * k); t = np.linspace(0, 1, 20); th = a + .55 * np.sin(t * 5 + k) * f; X = q[0] + np.cumsum(np.cos(th)) * r * 1.6 / 20; Y = q[1] + np.cumsum(np.sin(th)) * r * 1.6 / 20; s.line(np.stack([X, Y], 1), np.interp(t, [0, .8, 1], [r * .06, r * .09, r * .03]), top * .85); s.dot(X[-2], Y[-2], r * .075, top)
def fillclouds(s, w, h, n, r, seed, room=.10, top=.55, lo=(0, 0)):
    """clouds wherever there is room"""
    g = np.random.default_rng(seed); s.f[0].flush(); used = []
    for _ in range(n * 30):
        if len(used) >= n: break
        x, y = lo[0] + g.uniform(r, w - r * 1.4), lo[1] + g.uniform(r * .8, h - r * .8); a = np.ndarray((s.h, s.f[0].get_stride() // 4, 4), np.uint8, s.f[0].get_data())[int(max(0, y - r * .75)):int(y + r * .85), int(max(0, x - r * .95)):int(x + r * 1.5), 1]
        if (a > 40).mean() > room: continue
        s.cloud(x, y, r * g.uniform(.6, .8), g.uniform(-.2, .2) + (math.pi if g.random() < .5 else 0), 1 if g.random() < .5 else -1, top); used.append((x, y)); s.f[0].flush()
def rongchau(s, x, y, w, h, t=None, sun=True, waves=1):
    """two dragons that turn to the sun between them, in a field w by h about x, y"""
    t = t or h * .15
    for f in (-1, 1): q = [(.24, -.02), (.33, -.26), (.47, -.24), (.56, .06), (.68, .28), (.82, .16), (.88, -.12), (.94, -.34)] if waves else [(.22, -.05), (.34, -.25), (.50, -.10), (.62, .22), (.80, .20), (.90, -.15)]; s.dragon([(x + f * a * w / 2, y + b * h) for a, b in q], t, f)
    if sun: s.sun(x, y - h * .06, h * .14)
def panel(s, x0, y0, x1, y1, what, seed=1, rim=5):
    """a framed field: rong (dragons), hoa (a flower among tendrils), tho (the character for long life), phuong, van (clouds)"""
    s.frame(x0 + rim, y0 + rim, x1 - rim, y1 - rim, rim, .8); w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; m = rim * 3
    if what == 'rong': rongchau(s, cx, cy, w - 2 * m, h - 2 * m, min(h * .16, w * .06))
    elif what == 'hoa':
        s.flower(cx, cy, min(w, h) * .30, 8); 
        for f in (-1, 1):
            n = max(1, int((w / 2 - h * .4) / (h * .55)))
            for k in range(n): X = cx + f * (h * .42 + (k + .5) * (w / 2 - h * .42 - m) / n); s.curl(X, cy - h * .12, h * .24, .5 if f > 0 else 2.6, f, 1.2, h * .06); s.curl(X + f * h * .14, cy + h * .16, h * .18, 3.4 if f > 0 else -.3, -f, 1.2, h * .05); s.leaf(X - f * h * .1, cy + h * .20, .9 if f > 0 else 2.2, h * .26, .36, .4 * f); s.leaf(X + f * h * .1, cy - h * .26, -.7 if f > 0 else math.pi + .7, h * .24, .36, -.4 * f)
    elif what == 'tho':
        r = min(w, h) * .33; s.ring(cx, cy, r, r * .12); s.words('壽', cx, cy, r * 1.45, .95)
        for a in (-1, 1):
            for b in (-1, 1): s.curl(x0 + w / 2 + a * (w / 2 - m - r * .28), y0 + h / 2 + b * (h / 2 - m - r * .28), r * .34, 0, a * b, 1.2, r * .11)
    elif what == 'phuong': phuong(s, cx - w * .06, cy + h * .06, min(w * .30, h * .42)); fillclouds(s, w - 2 * m, h - 2 * m, 6, min(w, h) * .13, seed, lo=(x0 + m, y0 + m))
    elif what == 'van': fillclouds(s, w - 2 * m, h - 2 * m, 40, h * .20, seed, lo=(x0 + m, y0 + m))
    elif what == 'vong': n = 2 * max(1, int(w / h / 1.0)); s.vine([(x0 + m, cy), (x1 - m, cy)], h * .23, (w - 2 * m) / n, h * .07, 2, seed=seed)
TEN = dict(vtsb='萬世師表', tkch='傳經正學', qhtc='國學肇基', vgdp='文教誕敷', hhnh='興學任賢', hien='賢才國家之元氣')
CAU = dict(cd1='萬代褒封尊敬帝王而後帝王師', cd2='一元磅礴周流天地所生天地小', cd3='後帝王而生事業高帝王上', cd4='中天地而立功德與天地參', cd5='學而時習之不亦說乎', cd6='有朋自遠方來不亦樂乎')
cell('vm_cham', 2048, 2048, an1=(0, 0, 1152, 640), an1b=(1152, 0, 1628, 640), lung=(1628, 0, 2048, 640), xarong=(0, 640, 1024, 896), xahoa=(1024, 640, 2048, 896), dai=(0, 1496, 1024, 1624), cknn=(1024, 1496, 2048, 1624), **{k: (1024 * (i % 2), 896 + 200 * (i // 2), 1024 * (i % 2) + 1024, 1096 + 200 * (i // 2)) for i, k in enumerate(TEN)}, **{k: (1024 * (i % 2), 1624 + 141 * (i // 2), 1024 * (i % 2) + 1024, 1765 + 141 * (i // 2)) for i, k in enumerate(CAU)})
@tex
def vm_cham():
    """gilt reliefs on lacquer: the fronts of the altars, the boards of the beams, the boards with names, the couplets"""
    W = H = 2048; O = np.zeros((H, W, 3), np.float32); Z = np.zeros((H, W), np.float32)
    def lay(s, x, y, dep=1., **k): h = s.tall(); put(O, gilt(h, **k), x, y); put(Z, h * dep, x, y)
    s = Cham(1152, 640); s.frame(6, 6, 1146, 634, 8); s.fret(20, 34, 1132, 34, 26, 4); s.line([(0, 62), (1152, 62)], 7)                      # an altar's front, two metres thirty wide
    for i, k in enumerate(('hoa', 'phuong', 'tho', 'phuong', 'hoa')): panel(s, 14 + 225 * i, 72, 14 + 225 * (i + 1) - 2, 202, k, i, 4)
    s.line([(0, 212), (1152, 212)], 9); s.lotus(8, 1144, 262, 38, 22, 1); s.line([(0, 268), (1152, 268)], 7)
    panel(s, 14, 280, 250, 560, 'tho', 5, 6); panel(s, 258, 280, 894, 560, 'rong', 6, 6); panel(s, 902, 280, 1138, 560, 'tho', 7, 6); fillclouds(s, 600, 250, 16, 34, 9, lo=(276, 296)); s.line([(0, 572), (1152, 572)], 8); panel(s, 10, 578, 1142, 632, 'vong', 8, 3); lay(s, 0, 0, seed=1, ground='#8a1c14')
    s = Cham(476, 640); s.frame(6, 6, 470, 634, 8); s.fret(20, 34, 456, 34, 26, 4); s.line([(0, 62), (476, 62)], 7); panel(s, 14, 72, 236, 202, 'phuong', 11, 4); panel(s, 240, 72, 462, 202, 'hoa', 12, 4); s.line([(0, 212), (476, 212)], 9); s.lotus(8, 468, 262, 38, 9, 1); s.line([(0, 268), (476, 268)], 7); panel(s, 14, 280, 462, 560, 'phuong', 13, 6); fillclouds(s, 420, 250, 8, 34, 14, lo=(28, 296)); s.line([(0, 572), (476, 572)], 8); panel(s, 10, 578, 466, 632, 'vong', 15, 3); lay(s, 1152, 0, seed=2, ground='#8a1c14')
    s = Cham(420, 640); s.frame(8, 8, 412, 632, 10); s.frame(24, 24, 396, 616, 4); s.dragon([(210, 180), (290, 210), (330, 300), (250, 380), (130, 400), (90, 500), (190, 560), (320, 540)], 44, -1); s.sun(200, 100, 32); fillclouds(s, 360, 580, 26, 40, 21, lo=(30, 30)); lay(s, 1628, 0, seed=3, ground='#6f170f')
    s = Cham(1024, 256); s.frame(6, 6, 1018, 250, 8); s.frame(20, 20, 1004, 236, 3); rongchau(s, 512, 130, 940, 190, 30); fillclouds(s, 960, 200, 22, 34, 31, lo=(32, 28)); lay(s, 0, 640, seed=4, ground='#7c1912')
    s = Cham(1024, 256); s.frame(6, 6, 1018, 250, 8); s.frame(20, 20, 1004, 236, 3); s.vine([(40, 128), (984, 128)], 58, 118, 15, 2, seed=41); lay(s, 1024, 640, seed=5, ground='#7c1912')
    s = Cham(1024, 128); s.line([(0, 8), (1024, 8)], 9); s.line([(0, 120), (1024, 120)], 9); s.vine([(0, 64), (1024, 64)], 30, 64, 8, 4, seed=51); lay(s, 0, 1496, seed=6, ground='#7c1912'); s = Cham(1024, 128); s.frame(6, 6, 1018, 122, 9); s.frame(22, 20, 1002, 108, 3); s.words('古今日月'[::-1], 512, 64, 74, .95, step=220); lay(s, 1024, 1496, seed=61, ground='#8c1b14')
    for i, (k, t) in enumerate(TEN.items()):
        blackongold = k in ('tkch',); s = Cham(1024, 200); s.frame(7, 7, 1017, 193, 11); s.vine([(22, 26), (1002, 26)], 8, 32, 4, seed=60 + i); s.vine([(22, 174), (1002, 174)], 8, 32, 4, seed=70 + i); s.vine([(26, 40), (26, 160)], 8, 30, 4, seed=80 + i); s.vine([(998, 40), (998, 160)], 8, 30, 4, seed=90 + i); s.frame(44, 42, 980, 158, 4); st_ = (936 - 40) / len(t)
        if not blackongold: s.words(t[::-1], 512, 100, 92, .95, step=min(st_, 210))
        h = s.tall(); c = gilt(h, seed=7 + i, ground='#8c1b14' if k != 'hien' else '#241914')
        if blackongold:                                            # black letters on a gilt field
            q = Cham(1024, 200); q.words(t[::-1], 512, 100, 92, 1., step=min(st_, 210)); m = q.tall(); f = n2(1024, 200, 30, 77); box_ = np.zeros((200, 1024), bool); box_[46:154, 48:976] = True; c[box_] = (hexc('#c9963c') * (.80 + .3 * f)[..., None])[box_]; a = st(.1, .3, m)[..., None]; c = c * (1 - a) + hexc('#17110d') * a; h = np.maximum(h, m * .8)
        x, y = 1024 * (i % 2), 896 + 200 * (i // 2); put(O, c, x, y); put(Z, h, x, y)
    for i, (k, t) in enumerate(CAU.items()):                        # laid on their side: their head is at the left
        gold = i in (4, 5); s = Cham(141, 1024); s.frame(6, 6, 135, 1018, 8); s.vine([(18, 24), (123, 24)], 7, 26, 4); s.vine([(18, 1000), (123, 1000)], 7, 26, 4); s.frame(20, 44, 121, 980, 3); h = s.tall(); q = Cham(141, 1024); q.words(t, 70, 512, min(74, 900 / len(t) * .92), 1., True, 912 / len(t)); m = q.tall()
        if gold: f = n2(141, 1024, 30, 87 + i); c = gilt(h, seed=20 + i, ground='#8a5a1c'); box_ = np.zeros((1024, 141), bool); box_[47:977, 23:118] = True; c[box_] = (hexc('#c9963c') * (.80 + .3 * f)[..., None])[box_]; a = st(.1, .3, m)[..., None]; c = c * (1 - a) + hexc('#17110d') * a; h = np.maximum(h, m * .7)
        else: h = np.maximum(h, m); c = gilt(h, seed=20 + i, ground='#86180f')
        x, y = 1024 * (i % 2), 1624 + 141 * (i // 2); put(O, np.rot90(c, 1), x, y); put(Z, np.rot90(h, 1), x, y)
    save('vm_cham', O, q=86); normal('vm_cham_n', cv2.GaussianBlur(Z, (0, 0), .8) * 9, 1., 80)
cell('vm_thung', 2048, 1024, vong=(0, 0, 1024, 1024), yem=(1024, 0, 2048, 360), diem=(1024, 360, 2048, 560), **{f'bb{i}': (1024 + 128 * i, 560, 1152 + 128 * i, 816) for i in range(8)}, goc=(1024, 816, 1232, 1024), dinh=(1232, 816, 2048, 1024))
@tex
def vm_thung():
    """openwork, gilt: the arch of a shrine, an altar's apron, a frieze, the eight emblems on their poles, a bracket, a crest"""
    W, H = 2048, 1024; Z = np.zeros((H, W), np.float32); s = Cham(1024, 1024)
    s.line([(0, 12), (1024, 12)], 22); s.line([(0, 208), (1024, 208)], 14); rongchau(s, 512, 112, 980, 170, 27); fillclouds(s, 980, 170, 60, 34, 101, .26, lo=(22, 26))
    for f in (0, 1):                                                # the two sides, broad above and narrow below, their edge in curls
        X = (lambda x: x) if not f else (lambda x: 1024 - x); d = -1 if f else 1; s.line([(X(10), 0), (X(10), 1024)], 20); s.line(cat([(X(430), 216), (X(330), 262), (X(270), 330), (X(214), 352), (X(182), 440), (X(150), 520), (X(150), 700), (X(128), 860), (X(150), 1010)], 12), 13)
        s.dragon([(X(250), 262), (X(170), 270), (X(90), 330), (X(78), 440), (X(110), 540), (X(70), 640), (X(76), 760), (X(110), 850)], 30, -d if 0 else d); s.curl(X(390), 262, 30, 0, d, 1.2, 10); s.curl(X(300), 300 - 14, 26, 1, -d, 1.2, 9); s.curl(X(214), 384, 26, 0, d, 1.2, 9); s.curl(X(166), 486, 22, 1, -d, 1.2, 8); s.flower(X(74), 930, 44, 8); fillclouds(s, 120, 760, 50, 32, 103 + f, .30, lo=((20 if not f else 884), 226)); [s.cloud(X(200 + 40 * k), 236 + 10 * (k % 2), 28, 0 if d > 0 else math.pi, d, .6) for k in range(3)]; s.line([(X(0), 1012), (X(156), 1012)], 22)
        for y in range(560, 1000, 52): s.curl(X(168), y, 15, 0, d, 1.1, 6)
    put(Z, s.tall(), 0, 0)
    s = Cham(1024, 360); s.line([(0, 10), (1024, 10)], 20); s.line([(0, 60), (1024, 60)], 8); s.vine([(14, 35), (1010, 35)], 11, 40, 6, seed=5); hophu(s, 512, 170, 118); edge = cat([(1024 * a, b) for a, b in ((.0, 340), (.05, 330), (.09, 250), (.17, 190), (.25, 178), (.32, 214), (.38, 262), (.44, 300), (.5, 318), (.56, 300), (.62, 262), (.68, 214), (.75, 178), (.83, 190), (.91, 250), (.95, 330), (1., 340))], 10); s.line(edge, 14)
    for f in (-1, 1): X = lambda x: 512 + f * x; s.dragon([(X(196), 120), (X(260), 90), (X(320), 130), (X(390), 140), (X(440), 100), (X(480), 170), (X(488), 260)], 24, -f if 0 else f); s.curl(X(220), 196, 24, 0, f, 1.2, 9); s.curl(X(292), 172, 20, 0, -f, 1.2, 8)
    fillclouds(s, 1000, 250, 70, 30, 7, .28, lo=(12, 68)); h = s.tall(); y, x = np.mgrid[0:360, 0:1024]; lim = np.interp(np.arange(1024), edge[:, 0], edge[:, 1]); h = h * (y <= lim + 8); put(Z, h, 1024, 0)
    s = Cham(1024, 200); s.line([(0, 10), (1024, 10)], 18); s.line([(0, 190), (1024, 190)], 18); s.vine([(0, 100), (1024, 100)], 56, 102, 13, 2, seed=9); fillclouds(s, 1000, 170, 60, 28, 8, .24, lo=(12, 16)); put(Z, s.tall(), 1024, 360)
    for i in range(8):                                              # book and brush, sword, lute, fan, gourd, flute and basket, fly whisk, scroll
        s = Cham(128, 256); s.line([(64, 256), (64, 214)], 13); s.lotus(26, 102, 214, 30, 3, 1); s.line([(28, 216), (100, 216)], 9); s.ring(64, 108, 50, 6, .7) if i in (0, 2, 5, 7) else None; B = lambda *p, w=10, t=.95: s.line(cat(p, 6), w, t)
        if i == 0: s.blob([(34, 78), (94, 66), (98, 130), (38, 142)], .8, .5, 8); [s.line([(42, y_), (90, y_ - 9)], 3, .8, dn=True) for y_ in (94, 108, 122)]; B((92, 50), (70, 100), (44, 160), w=8)
        elif i == 1: s.line([(64, 30), (64, 160)], [6, 16, 16], .95); s.line([(40, 160), (88, 160)], 12, .95); s.line([(64, 160), (64, 200)], 10, .9); s.flame(64, 60, .4, 50, 10); s.flame(64, 80, 2.7, 50, 10, -.8)
        elif i == 2: s.blob([(64 + 26 * math.cos(a), 140 + 34 * math.sin(a)) for a in np.linspace(0, TAU, 20)], .9, .5, 10); s.line([(64, 110), (64, 50)], 9, .95); s.curl(64, 46, 12, 1, 1, 1, 6); [s.line([(60 + 4 * q, 60), (56 + 8 * q, 160)], 2, .7, dn=True) for q in range(3)]
        elif i == 3: s.blob([(64, 158)] + [(64 + 56 * math.cos(a), 108 + 56 * math.sin(a)) for a in np.linspace(-math.pi * .98, -.06, 14)], .8, .45, 8); [s.line([(64, 156), (64 + 50 * math.cos(a), 108 + 50 * math.sin(a))], 3, .7, dn=True) for a in np.linspace(-math.pi * .9, -.3, 8)]; s.flower(64, 100, 18, 6)
        elif i == 4: s.dot(64, 146, 34, .95); s.dot(64, 92, 22, .95); s.line([(64, 72), (70, 48)], 8); s.leaf(70, 52, -.4, 34, .4); B((30, 130), (64, 116), (100, 132), w=7); s.flame(90, 126, .6, 50, 9)
        elif i == 5: s.blob([(38, 120), (90, 120), (82, 160), (46, 160)], .85, .5, 8); s.ring(64, 112, 28, 6); s.flower(50, 104, 14, 6); s.flower(76, 98, 15, 6); s.line([(28, 150), (102, 62)], 8, 1.)
        elif i == 6: s.line([(64, 200), (64, 90)], 8); [s.line(cat([(64, 88), (64 + 14 * q, 70 - abs(q) * 3), (64 + 20 * q, 112), (64 + 17 * q, 160)], 6), 5, .85) for q in (-2, -1, 0, 1, 2)]; s.dot(64, 84, 12)
        else: s.line([(34, 70), (34, 150)], 15, .95); s.line([(94, 60), (94, 140)], 15, .95); s.blob([(38, 74), (90, 64), (90, 136), (38, 146)], .7, .5, 4); s.curl(64, 105, 16, 0, 1, 1, 5); B((22, 160), (64, 176), (106, 152), w=7)
        s.flame(24, 190, -2.0, 50, 9, .8); s.flame(104, 190, -1.1, 50, 9, -.8); put(Z, s.tall(), 1024 + 128 * i, 560)
    s = Cham(208, 208); s.line([(6, 0), (6, 208)], 12); s.line([(0, 6), (208, 6)], 12); s.curl(70, 70, 46, 2.4, 1, 1.4, 15); s.curl(140, 40, 26, 3, -1, 1.2, 9); s.curl(40, 142, 26, 5, 1, 1.2, 9); s.line(cat([(200, 14), (150, 80), (92, 118), (60, 160), (12, 204)], 8), 11); s.leaf(100, 100, .5, 40, .4); put(Z, s.tall(), 1024, 816)
    s = Cham(816, 208); s.line([(0, 198), (816, 198)], 20); s.sun(408, 104, 38)
    for f in (-1, 1):
        for k in range(5): s.cloud(408 + f * (110 + 68 * k), 150 - 34 * (1 - k / 5) , 58 - 6 * k, 0 if f > 0 else math.pi, 1 if f > 0 else -1, .85)
        for k in range(7): s.flame(408 + f * (62 + 48 * k), 186, -math.pi / 2 + f * .3, 104 - 12 * k, 16, f * .6, .7)
    put(Z, s.tall(), 1232, 816); pierced('vm_thung', Z, 3)
@tex
def vm_cotrong():
    """round a lacquered column: a dragon that climbs among clouds; 1.2 round, 2.4 high"""
    s = Cham(512, 1024); s.dragon([(300, 130), (400, 190), (420, 300), (300, 360), (150, 400), (100, 510), (190, 600), (340, 630), (420, 730), (340, 840), (190, 860), (110, 950)], 56, -1); s.sun(190, 90, 34); fillclouds(s, 512, 1024, 46, 44, 201); h = s.tall(); c = gilt(h, seed=31, gold='#b87a30', deep='#74300f', ground='#741710', dark=.3, wear=.75); save('vm_cotrong', c, q=86); normal('vm_cotrong_n', cv2.GaussianBlur(h, (0, 0), .8) * 4, 1., 78)
cell('vm_tuong2', 1024, 1024, ao=(0, 0, 512, 576), aok=(512, 0, 1024, 576), hom=(768, 768, 1024, 832), mat=(0, 576, 256, 832), mukhong=(256, 576, 512, 832), muchuon=(512, 576, 768, 832), tay=(768, 576, 832, 640), rau=(832, 576, 896, 640), giay=(896, 576, 960, 640), hot=(960, 576, 1024, 640), vang=(768, 640, 896, 768), do=(896, 640, 1024, 768), dai=(0, 832, 1024, 896), khan=(0, 896, 1024, 1024))
@tex
def vm_tuong2():
    """the painted wooden statues on one sheet: the red robe with its gilt clouds and dragons (unrolled, its front in the middle), the face seen from the front, two hats, plain patches"""
    W = H = 1024; O = np.zeros((H, W, 3), np.float32); Z = np.zeros((H, W), np.float32); f = n2(W, H, 30, 301); s = Cham(1024, 576)
    # the four's: gold clouds in outline strewn over the red. The master's: shoulders, breast and sleeves all in gilt relief, dragons and clouds, the skirt strewn like the others'
    g = rng(303)
    for ox, rich in ((0, 0), (512, 1)):
        used = []
        for _ in range(4000):
            x, y, r = g.uniform(24, 488), g.uniform(18, 556), g.uniform(20, 30)
            if any((x - a) ** 2 + ((y - b) * .8) ** 2 < (62 if not rich or y > 300 else 200) ** 2 for a, b in used) or (rich and y < 230): continue
            used.append((x, y)); s.cloud(ox + x, y, r, 0 if g.random() < .5 else math.pi, 1 if g.random() < .5 else -1, .8); s.curl(ox + x + r * .3, y + r * .8, r * .4, .5, 1, 1.2, r * .12, .7)
        if rich:
            for e in (-1, 1): s.dragon([(ox + 256 + e * a, b) for a, b in ((40, 150), (66, 100), (110, 70), (160, 96), (200, 150), (232, 210))], 24, e); s.line(cat([(ox + 256 + e * 16, 0), (ox + 256 + e * 34, 60), (ox + 256 + e * 14, 130)], 8), 9); s.line(cat([(ox + 256 + e * 60, 236), (ox + 256 + e * 130, 260), (ox + 256 + e * 240, 236)], 8), 7)
            s.dragon([(ox + 262, 176), (ox + 300, 190), (ox + 296, 226), (ox + 250, 236), (ox + 214, 222), (ox + 212, 260)], 15, -1); fillclouds(s, 480, 236, 46, 30, 305, .22, lo=(ox + 12, 4))
    h = s.tall(); put(O, gilt(h, gold='#c8923a', deep='#7a4014', ground='#861712', seed=33, dark=.25, wear=.35), 0, 0); put(Z, h, 0, 0)
    # the face: a unit is a head's height of .25; the middle at (128, 128), 1024 texels a metre of it
    k = 4; im = Image.new('RGB', (256 * k, 256 * k), '#dfb986'); d = ImageDraw.Draw(im); X = lambda x, y: ((128 + x * 1024) * k, (128 - y * 1024) * k); E = lambda x, y, a, b, c, **q: d.ellipse([*X(x - a, y + b), *X(x + a, y - b)], fill=c, **q)
    for g in (-1, 1):
        E(g * .050, -.030, .022, .015, '#dda878'); E(g * .033, .0026, .0195, .0068, '#2a1c16'); E(g * .033, .0014, .0178, .0050, '#e9e0cc'); E(g * .032, .0022, .0066, .0062, '#17110e'); d.line([X(g * .012, .0005), X(g * .022, .0082), X(g * .036, .0094), X(g * .053, .0030)], fill='#1c1310', width=int(2.6 * k), joint='curve'); d.line([X(g * .010, .022), X(g * .024, .0335), X(g * .046, .0325), X(g * .068, .0160)], fill='#241a15', width=int(4.6 * k), joint='curve')
        d.line([X(g * .020, -.0300), X(g * .034, -.0480), X(g * .036, -.0640)], fill='#b98a58', width=int(1.6 * k)); E(g * .0065, -.0440, .0036, .0026, '#7a4a32')
    d.polygon([X(-.026, -.0655), X(-.008, -.0585), (X(0, -.0605)), X(.008, -.0585), X(.026, -.0655), X(.012, -.0775), X(-.012, -.0775)], fill='#b23a2c'); d.line([X(-.026, -.0660), X(0, -.0675), X(.026, -.0660)], fill='#6a1d18', width=int(1.7 * k)); a = np.asarray(im.resize((256, 256), Image.LANCZOS), np.float32); a = a * (.93 + .12 * n2(256, 256, 20, 5))[..., None]; put(O, a, 0, 576)
    # hats, from the front: .56 wide (the official's, with its wings) and .25 (the master's), from .04 up
    s = Cham(256, 256); s.line([(0, 214), (256, 214)], 14); s.line([(0, 180), (256, 180)], 8); s.vine([(0, 197), (256, 197)], 7, 26, 4); s.frame(66, 26, 190, 172, 10); s.dragon([(128, 60), (160, 80), (150, 118), (104, 120), (100, 150), (140, 156)], 17, -1); s.sun(120, 48, 9); [s.cloud(x, y, 24, 0 if x > 128 else 3.1, 1 if x > 128 else -1, .8) for x, y in ((216, 60), (222, 130), (38, 60), (34, 130))]; h = s.tall(); c = gilt(h, ground='#8a1a13', seed=36); c[222:] = hexc('#1a1412') * (.8 + .4 * n2(256, 34, 20, 6))[..., None]; put(O, c, 256, 576); put(Z, h, 256, 576)
    s = Cham(256, 256); s.line([(82, 206), (174, 206)], 8); s.line([(82, 176), (174, 176)], 5); s.vine([(84, 191), (172, 191)], 6, 20, 3); s.frame(108, 128, 148, 172, 5); s.flower(128, 150, 14, 6); [s.cloud(x, 110, 20, 0 if x > 128 else 3.1, 1 if x > 128 else -1, .85) for x in (106, 150)]; s.sun(128, 92, 8); [s.cloud(x, 192, 17, 0 if x > 128 else 3.1, 1 if x > 128 else -1, .85) for x in (30, 220)]; [s.ring(x, 194, 27, 5, .8) for x in (34, 222)]; h = s.tall(); c = gilt(h, ground='#8a1a13', seed=37); c[212:, 78:178] = hexc('#1a1412') * (.8 + .4 * n2(256, 44, 20, 6))[:, 78:178, None]; put(O, c, 512, 576); put(Z, h, 512, 576)
    for q, col in (('tay', '#deb884'), ('rau', '#1d1714'), ('giay', '#1f1916'), ('hot', '#c99a4a')): x0, y0, x1, y1 = [int(round(v)) for v in np.array(CELL[q][1])[[0, 3, 2, 1]] * [W, -H, W, -H] + [0, H, 0, H]]; O[y0:y1, x0:x1] = hexc(col) * (.90 + .2 * f[y0:y1, x0:x1])[..., None]
    O[640:768, 768:896] = hexc('#c8953a') * (.84 + .3 * f[640:768, 768:896])[..., None]; O[640:768, 896:1024] = hexc('#8a1c14') * (.86 + .3 * f[640:768, 896:1024])[..., None]
    im = Image.new('RGB', (1024, 256), '#8a1a13'); d = ImageDraw.Draw(im); f_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 92); t = 'HÒM CÔNG ĐỨC'; d.text((512 - d.textlength(t, font=f_) / 2, 66), t, fill='#e4d2a4', font=f_); put(O, np.asarray(im.resize((256, 64), Image.LANCZOS), np.float32), 768, 768)
    s = Cham(1024, 64); s.line([(0, 6), (1024, 6)], 8); s.line([(0, 58), (1024, 58)], 8); [(s.frame(x + 8, 16, x + 56, 48, 4), s.flower(x + 32, 32, 13, 6)) for x in range(0, 1024, 64)]; h = s.tall(); put(O, gilt(h, ground='#3a1410', seed=38), 0, 832); put(Z, h, 0, 832)
    s = Cham(1024, 128); s.line([(0, 10), (1024, 10)], 9); s.line([(0, 110), (1024, 110)], 9); s.vine([(0, 60), (1024, 60)], 32, 64, 8, 2, seed=8); [s.line([(x, 112), (x, 127)], 3, .6) for x in range(4, 1024, 8)]; h = s.tall(); put(O, gilt(h, ground='#a8241a', seed=39), 0, 896); put(Z, h, 0, 896); save('vm_tuong2', O, q=88); normal('vm_tuong2_n', cv2.GaussianBlur(Z, (0, 0), .8) * 6, 1., 80)
# ── stone ──
HAN = '賜狀元及第出身同進士科第一甲三名第二甲正進士第三甲同進士出身大明天南山河文武聖皇帝國家崇尚儒術設科取士學校之制禮樂之化士風日盛人才輩出題名于石以壽其傳使後之觀者知所興起焉年月日翰林院東閣大學士奉敕撰文中書監正字書丹國子監祭酒立石清化乂安山南京北海陽山西諒江歸化社縣府阮黎陳范鄭吳武裴杜丁朱鄧潘'
KY = '賢才國家之元氣元氣盛則國勢強以隆元氣餒則國勢弱以污是以聖帝明王莫不以育才取士培植元氣為先務也'
cell('vm_bia', 2048, 1024, **{f'bia{i}': (512 * i, 0, 512 * i + 512, 1024) for i in range(4)})
@tex
def vm_bia():
    """four faces of steles, .92 by 1.55 each: the sun among clouds (or two dragons, two phoenixes) in the arch, tendrils down the sides, the name of the examination across, then column after column of letters: names of laureates between lines of small ones. The text is a stand-in (words such steles use; the oldest opens with its well-known sentence)"""
    W, H = 2048, 1024; O = np.zeros((H, W, 3), np.float32); Z = np.zeros((H, W), np.float32); TIT = ('大寶三年壬戌科進士題名記', '洪德十二年辛丑科進士題名', '永盛十一年乙未科進士題名', '景興二十四年癸未科進士題名')
    for i in range(4):
        w, h = 512, 1024; s = Cham(w, h); g = rng(400 + i); s.line([(6, 1016), (6, 150)] + [(256 + 250 * math.cos(a), 150 - 140 * math.sin(a) ** .8) for a in np.linspace(math.pi, 0, 24)] + [(506, 150), (506, 1016), (6, 1016)], 6, .7); m = (62, 66, 58, 60)[i]; s.frame(m, 196, w - m, h - 74, 5, .8); s.frame(m + 10, 206, w - m - 10, h - 84, 2.5, .6); s.line([(m, 252), (w - m, 252)], 4, .75); s.line([(10, 184), (w - 10, 184)], 4, .7)
        if i in (0, 3): s.sun(256, 100, 30, .9); [s.cloud(256 + f * (74 + 44 * k), 112 + 10 * k - 24 * (k % 2), 32 - 2 * k, 0 if f > 0 else math.pi, 1 if f > 0 else -1, .8) for f in (-1, 1) for k in range(4)]; [s.cloud(256 + f * (60 + 48 * k), 158, 22, 0 if f > 0 else math.pi, 1 if f > 0 else -1, .7) for f in (-1, 1) for k in range(4)]
        elif i == 1: s.sun(256, 96, 22, .9); [s.dragon([(256 + f * a, b) for a, b in ((46, 104), (78, 74), (116, 92), (150, 130), (190, 138), (216, 160))], 17, f) for f in (-1, 1)]; [s.cloud(256 + f * a, b, 18, 0 if f > 0 else math.pi, 1 if f > 0 else -1, .65) for f in (-1, 1) for a, b in ((60, 154), (110, 160), (150, 84), (24, 160))]
        else: s.sun(256, 96, 22, .9); phuong(s, 150, 118, 58, 1, .85); phuong(s, 362, 118, 58, -1, .85); [s.cloud(x, 160, 18, 0, 1, .65) for x in (60, 110, 210, 300, 400, 450)]
        for x, d in ((m / 2 + 3, 1), (w - m / 2 - 3, -1)): s.vine([(x, 196), (x, h - 30)], m * .26, 40, 4.5, 3 if i % 2 else 0, .75, 500 + i)
        s.vine([(m, h - 44), (w - m, h - 44)], 15, 38, 4.5, 3, .75, 510 + i); t = TIT[i]; s.words(t[::-1], 256, 224, 29, .8, step=(w - 2 * m - 24) / len(t))
        im = Image.new('L', (w * 2, h * 2), 0); d = ImageDraw.Draw(im); small, big = fnt(20), fnt(38); src = KY + HAN if i == 0 else HAN; k = int(g.integers(0, 40)) * (i > 0); x = w - m - 28; row = 0
        while x > m + 14:                                          # columns from the right: the record first, then the names with small lines about them
            names = i > 0 and row % 3 == 2 or (i == 0 and row > 20 and row % 3 == 2); f_, st_ = (big, 23) if names else (small, 11.6); y = 262 + (0 if not names else 8); end = h - 98 - (g.integers(0, 260) if g.random() < .35 else 0)
            while y < end:
                if names and (y - 270) % 150 > 84: y += st_; continue
                ch = src[k % len(src)]; k += 1; d.text((x * 2 - (14 if names else 0), y * 2), ch, 255 if g.random() > .06 else 90, font=f_); y += st_
            x -= 21 if names else 11.8; row += 1
        a = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255; z = s.tall(); worn = n2(w, h, 6, 410 + i); a = a * np.clip(1.5 - worn * 1.15, .15, 1); f = n2(w, h, 40, 420 + i); v = cv2.resize(noise(512, 26, 430 + i, 4, ar=9), (w, h)); y = np.mgrid[0:h, 0:w][0] / h; c = hexc(('#a9a79f', '#9d9d96', '#b0aa9d', '#a3a49e')[i]) * (.80 + .26 * f + .10 * worn)[..., None]
        q = np.clip((v - .52) * 2.4, 0, 1) * .40 + np.clip((y - .84) * 5, 0, 1) * .22; c = c * (1 - q[..., None]) + hexc('#4c4c47') * q[..., None]; l = np.clip((worn - .60) * 4, 0, 1)[..., None] * .22; c = c * (1 - l) + hexc('#c9c5b4') * l; b = cv2.GaussianBlur(z, (0, 0), 4); c = c * np.clip(1 + (z - b) * .75, .62, 1.22)[..., None] * (1 - .40 * a)[..., None]; put(O, c, 512 * i, 0); put(Z, z * 1. - a * .55 + f * .10, 512 * i, 0)
    save('vm_bia', O, q=84); normal('vm_bia_n', cv2.GaussianBlur(Z, (0, 0), .6) * 5, 1., 76)
@tex
def vm_mai():
    """a stele's tortoise from above, 1.6 by 2.4: six-sided plates cut in double lines, the head and the shell's edge worn dark and smooth by hands"""
    n, h = 512, 768; s = Cham(n, h); sc = 320.; k = .30 * sc; X = lambda x, z: (n / 2 + x * sc, h * .5 + (z - .04) * sc)
    for j in range(-6, 7):
        for i in range(-3, 4):
            cx, cy = (i + (j % 2) * .5) * .30, j * .26; 
            if (abs(cx) / .60) ** 3 + (abs(cy + .06) / .82) ** 3 > 1: continue
            for r, w, v in ((.166, 4.5, .9), (.128, 2.5, .6)): s.line([X(cx + r * math.sin(a), cy + r * math.cos(a) * .98) for a in np.linspace(0, TAU, 7)], w, v, dn=False)
    e = [X(.66 * np.sign(math.cos(a)) * abs(math.cos(a)) ** .62, -.06 + .88 * np.sign(math.sin(a)) * abs(math.sin(a)) ** .62) for a in np.linspace(0, TAU, 60)]; s.line(e, 6, .8, closed=True); z = s.tall(); f = n2(n, h, 40, 610); g = n2(n, h, 6, 611); c = hexc('#aaa79c') * (.80 + .28 * f)[..., None]; c *= (1 - .34 * z)[..., None]; a = np.clip((g - .48) * 2.6, 0, 1)[..., None] * .38; c = c * (1 - a) + hexc('#5d5d55') * a
    y, x = np.mgrid[0:h, 0:n]; r = np.hypot((x - n / 2) / (.20 * sc), (y - X(0, 1.02)[1]) / (.24 * sc)); q = np.clip(1.25 - r, 0, 1)[..., None] ** .8 * .80; c = c * (1 - q) + hexc('#33302b') * (.85 + .3 * f)[..., None] * q; save('vm_mai', c, q=86); normal('vm_mai_n', -z * 4 + f * 1.2, 1., 80)
SER, SEB = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def viet(d, x, y, w, text, size, fill, bold=False, gap=1.28):
    """lines of Vietnamese, broken where they reach w; gives back where the next may start"""
    f = ImageFont.truetype(SEB if bold else SER, size); line = ''
    for q in text.split():
        if line and d.textlength(line + ' ' + q, font=f) > w: d.text((x, y), line, fill=fill, font=f); y += size * gap; line = q
        else: line = (line + ' ' + q).strip()
    d.text((x, y), line, fill=fill, font=f); return y + size * gap
cell('vm_dovat', 1024, 1024, su1=(0, 0, 512, 256), su2=(512, 0, 1024, 256), **{f'tranh{i}': (256 * (i % 4), 256 + 192 * (i // 4), 256 * (i % 4) + 256, 448 + 192 * (i // 4)) for i in range(8) if i != 6}, **{f'bv{i}': (512 + 51 * i, 448, 563 + 51 * i, 640) for i in range(5)}, **{f'bang{i}': (256 * i, 640, 256 * i + 256, 1024) for i in range(4)})
@tex
def vm_dovat():
    """small things on one sheet: blue and white porcelain (two bands to go round), papers in frames for the walls, boards that tell what one sees (this file's own words)"""
    O = np.zeros((1024, 1024, 3), np.float32); white = hexc('#e9ece8'); blue = hexc('#27407e')
    for i in range(2):
        s = Cham(512, 256); [s.line([(0, y), (512, y)], w) for y, w in ((8, 5), (18, 2), (40, 3), (212, 3), (236, 2), (246, 6))]
        if i == 0: s.vine([(0, 126), (512, 126)], 52, 128, 7, 2, seed=5); [s.leaf(x, 126 + 60 * (-1) ** k, k * 1.3, 40, .4) for k, x in enumerate(range(20, 512, 62))]
        else: s.dragon([(60, 150), (120, 90), (190, 100), (250, 160), (330, 170), (400, 110), (460, 100)], 26, 1); fillclouds(s, 512, 160, 20, 30, 6, .2, lo=(0, 48))
        s.lotus(0, 512, 38, 18, 16, 1); s.lotus(0, 512, 214, -18, 16, 1); h = s.tall()[..., None]; g = n2(512, 256, 20, 12 + i)[..., None]; put(O, white * (.95 + .07 * g) * (1 - h * .92) + blue * (.8 + .5 * g) * h * .92, 512 * i, 0)
    for i in range(8):                                              # papers: a plan of the courts, columns of letters, a block's print, a rubbing, a pavilion in ink …
        im = Image.new('RGB', (512, 384), '#5a3a26'); d = ImageDraw.Draw(im); pa = ('#e8ddc0', '#eadfbd', '#e4dcc8', '#1e1d1b', '#ece6d6', '#e6d9b8', '#1e1d1b', '#efe9da')[i]; d.rectangle([20, 20, 492, 364], fill='#f0ebdd'); d.rectangle([44, 44, 468, 340], fill=pa); ink = '#2a241e' if i not in (3, 6) else '#dcd8cc'; g = rng(700 + i)
        if i == 0: [d.rectangle([x0, 92, x1, 292], outline=ink, width=3) for x0, x1 in ((62, 130), (130, 200), (200, 286), (286, 376), (376, 450))]; d.rectangle([218, 160, 268, 224], outline='#3a6a86', width=3); [d.rectangle([a, b, a + 30, b + 26], outline='#3a6a86', width=2) for a in (80, 148) for b in (112, 246)]; [d.rectangle([x, 176, x + 14, 208], fill='#8a3a26') for x in (56, 124, 194, 280, 300, 330, 392, 420)]; d.text((60, 54), 'Sơ đồ khu di tích', fill=ink, font=ImageFont.truetype(SEB, 22))
        elif i in (1, 2, 3, 5, 6): st_ = 19 if i in (3, 6) else 26; f_ = fnt(st_ * .92); [d.text((x, y), HAN[int(g.integers(0, len(HAN)))], fill=ink, font=f_) for x in range(440 - st_, 52, -int(st_ * 1.28)) for y in range(56, 334 - st_, st_)]; [d.line([(x, 52), (x, 332)], fill='#a8644a', width=1) for x in range(60, 460, 33)] if i in (2, 5) else None
        elif i == 4:                                                # the pavilion of the constellation
            [d.polygon([(256 - w_, y), (256 + w_, y), (256 + w_ * .55, y - h_), (256 - w_ * .55, y - h_)], fill='#6a5a4a') for w_, y, h_ in ((104, 150, 46), (70, 104, 40))]; d.rectangle([186, 156, 326, 216], outline=ink, width=4); d.ellipse([222, 160, 290, 214], outline='#8a3a26', width=5); [d.line([(256, 187), (256 + 34 * math.cos(a), 187 + 27 * math.sin(a))], fill='#8a3a26', width=3) for a in np.linspace(0, TAU, 13)]; [d.rectangle([x, 218, x + 26, 326], outline=ink, width=4) for x in (186, 300)]; d.line([(60, 328), (452, 328)], fill=ink, width=3)
        else: d.text((62, 60), 'Các mốc xây dựng', fill=ink, font=ImageFont.truetype(SEB, 24)); [(d.text((70, 104 + 36 * k), a, fill='#8a3a26', font=ImageFont.truetype(SEB, 20)), d.text((146, 104 + 36 * k), b, fill=ink, font=ImageFont.truetype(SER, 18))) for k, (a, b) in enumerate((('1070', 'lập Văn Miếu'), ('1076', 'lập Quốc Tử Giám'), ('1484', 'dựng những bia đầu tiên'), ('1805', 'dựng Khuê Văn Các'), ('1999', 'khởi công nhà Thái Học'), ('2000', 'khánh thành')))]
        if i == 6:                                                 # tablets with the names of those who are honoured, gold on red
            for j, t in enumerate(('至聖先師孔子神位', '復聖顏子神位', '宗聖曾子神位', '述聖子思子神位', '亞聖孟子神位')):
                q = Cham(102, 384); q.frame(5, 5, 97, 379, 8); q.frame(18, 22, 84, 362, 3); q.sun(51, 40, 9); q.words(t, 51, 204, 38, .95, True, 296 / len(t)); h = q.tall(); put(O, cv2.resize(gilt(h, ground='#94201a', seed=50 + j).astype(np.float32), (51, 192), interpolation=cv2.INTER_AREA), 512 + 51 * j, 448)
            continue
        a = np.asarray(im.resize((256, 192), Image.LANCZOS), np.float32) * (.92 + .14 * n2(256, 192, 20, 710 + i))[..., None]; put(O, a, 256 * (i % 4), 256 + 192 * (i // 4))
    TXT = (('Khuê Văn Các', 'Gác Khuê Văn, dựng năm 1805: bốn trụ gạch, tầng gác gỗ sơn son, bốn cửa tròn tỏa tia như sao Khuê.', 'Pavilion of the Constellation of Literature, 1805.'),
           ('Bia Tiến sĩ', '82 tấm bia ghi các khoa thi từ 1442 đến 1779, đặt trên lưng rùa, xếp hai bên giếng Thiên Quang.', '82 steles of the doctoral examinations, 1442–1779.'),
           ('Đại Bái Đường', 'Nhà bái đường chín gian trước Thượng Điện, nơi làm lễ. Phía sau thờ Khổng Tử, Tứ Phối và Thập Triết.', 'House of Ceremonies, before the sanctuary.'),
           ('Nhà Thái Học', 'Dựng lại trên nền Quốc Tử Giám xưa, khánh thành tháng 10 năm 2000. Tầng dưới thờ Chu Văn An.', 'The rebuilt Imperial Academy, opened in October 2000.'))
    for i, (a, b, c) in enumerate(TXT):
        im = Image.new('RGB', (512, 768), '#efe8d6'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 511, 767], outline='#5a2a1c', width=16); d.rectangle([24, 24, 487, 112], fill='#7c2219'); f_ = ImageFont.truetype(SEB, 42); d.text((256 - d.textlength(a, font=f_) / 2, 40), a, fill='#f2dca0', font=f_); y = viet(d, 44, 140, 424, b, 31, '#2a211b'); d.line([(44, y + 12), (468, y + 12)], fill='#a8644a', width=3); y = viet(d, 44, y + 28, 424, c, 25, '#55483c'); s = Cham(256, 100); s.vine([(10, 50), (246, 50)], 22, 48, 6, 3, seed=i); h = cv2.resize(s.tall(), (424, 150))[..., None]; q = np.asarray(im, np.float32).copy(); q[596:746, 44:468] = q[596:746, 44:468] * (1 - h * .6) + hexc('#9a5a34') * h * .6; put(O, cv2.resize(q, (256, 384), interpolation=cv2.INTER_AREA), 256 * i, 640)
    save('vm_dovat', O, q=88)
cell('vm_hoa2', 512, 512, ly=(0, 0, 256, 512), cuc=(256, 0, 512, 256), hong=(256, 256, 512, 512))
@tex
def vm_hoa2():
    """cut flowers for the vases: white lilies on tall stems, yellow chrysanthemums, red roses with their leaves"""
    k = 3; im = Image.new('RGBA', (512 * k, 512 * k), (60, 84, 40, 0)); d = ImageDraw.Draw(im); g = rng(800); P = lambda q: [(float(x) * k, float(y) * k) for x, y in q]
    def leaf(x, y, a, l, b, c): t = np.linspace(0, 1, 10); m = np.stack([x + np.cos(a) * l * t, y + np.sin(a) * l * t + l * .12 * t * t], 1); n = np.array([-math.sin(a), math.cos(a)]); w = (l * b * np.sin(t * math.pi) ** .8)[:, None]; d.polygon(P(np.vstack([m + n * w, (m - n * w)[::-1]])), fill=c); d.line(P(m[1:-1]), fill=tuple(int(v * .8) for v in c), width=k)
    for i in range(6):                                              # lilies
        x0, x1, y1 = 128 + g.uniform(-14, 14), 128 + (i - 2.5) * 36 + g.uniform(-6, 6), 60 + abs(i - 2.5) * 22 + g.uniform(0, 26); s_ = cat([(x0, 511), (x0 * .6 + x1 * .4, 340), (x1, y1)], 14); d.line(P(s_), fill=(88, 122, 58), width=4 * k)
        for j in range(4, 26, 3): leaf(*s_[j], -math.pi / 2 + (1 if j % 2 else -1) * g.uniform(.5, 1.0), 62, .10, (66 + int(g.integers(0, 24)), 104 + int(g.integers(0, 26)), 48))
        if i in (0, 5): leaf(x1, y1 + 6, -math.pi / 2 + (i - 2.5) * .10, 58, .16, (206, 214, 176)); continue
        for q in range(6): a = q * TAU / 6 + .3 * i; c = 236 - 10 * (q % 2); leaf(x1, y1, a, 42, .26, (c, c - 4, c - 14))
        for q in range(5): a = q * TAU / 5; d.line(P([(x1, y1), (x1 + 15 * math.cos(a), y1 + 15 * math.sin(a))]), fill=(190, 150, 70), width=k); d.ellipse([*P([(x1 + 15 * math.cos(a) - 2, y1 + 15 * math.sin(a) - 2)])[0], *P([(x1 + 15 * math.cos(a) + 2, y1 + 15 * math.sin(a) + 2)])[0]], fill=(150, 80, 36))
    for ox, oy, kind in ((256, 0, 'cuc'), (256, 256, 'hong')):
        L = [(128 + g.uniform(-96, 96), 40 + g.uniform(0, 118)) for _ in range(22)]; L = [p for p in L if ((p[0] - 128) / 104) ** 2 + ((p[1] - 98) / 84) ** 2 < 1]; L.sort(key=lambda p: p[1])
        for x, y in L: d.line(P([(ox + x, oy + y), (ox + 128 + (x - 128) * .16, oy + 255)]), fill=(80, 112, 52), width=3 * k)
        for _ in range(40): x, y = 128 + g.uniform(-104, 104), 60 + g.uniform(0, 140); leaf(ox + 128 + (x - 128) * .8, oy + y, g.uniform(-2.8, -.3), 38, .26, (60 + int(g.integers(0, 28)), 96 + int(g.integers(0, 28)), 44))
        for x, y in L:
            r = 21 + g.uniform(-3, 3)
            if kind == 'cuc':
                for e, c in ((1., (214, 158, 34)), (.74, (232, 184, 48)), (.46, (244, 206, 76))): [leaf(ox + x, oy + y, a + e, r * e, .20, c) for a in np.linspace(0, TAU, 15)[:-1]]
            else:
                for e, c in ((1., (150, 22, 34)), (.76, (182, 30, 44)), (.52, (204, 48, 60)), (.28, (150, 20, 34))): d.ellipse([*P([(ox + x - r * .8 * e + 2 * math.cos(e * 9), oy + y - r * .8 * e)])[0], *P([(ox + x + r * .8 * e, oy + y + r * .8 * e)])[0]], fill=c, outline=tuple(int(v * .72) for v in c), width=k)
    a = np.asarray(im.resize((512, 512), Image.LANCZOS), np.float32); save('vm_hoa2', bleed(a[..., :3], a[..., 3]), a[..., 3], 86)
@tex
def vm_lanho():
    """a spray of small leaves, as on clipped shrubs and little trees"""
    k = 3; n = 256; im = Image.new('RGBA', (n * k, n * k), (70, 92, 48, 0)); d = ImageDraw.Draw(im); g = rng(900)
    L = [(r, a) for r, a in ((g.uniform(0, 1) ** .5 * 118, g.uniform(0, TAU)) for _ in range(430)) if r < 74 + 22 * math.sin(a * 3 + 1) + 20 * math.sin(a * 5) + g.uniform(-8, 14)]; g.shuffle(L)
    for r, a in L:
        x, y = 128 + r * math.cos(a), 128 + r * math.sin(a); b = a + g.normal(0, .8); l = g.uniform(13, 21); w = l * .27; v = g.uniform(.62, 1.14); c = tuple(int(min(255, q * v)) for q in ((104, 134, 58) if g.random() < .72 else (132, 156, 70))); t = np.linspace(0, 1, 9); m = np.stack([x + np.cos(b) * l * (t - .5), y + np.sin(b) * l * (t - .5)], 1); o = np.array([-math.sin(b), math.cos(b)]); W = (w * np.sin(t * math.pi) ** .8)[:, None]; d.polygon([(float(p) * k, float(q) * k) for p, q in np.vstack([m + o * W, (m - o * W)[::-1]])], fill=c); d.line([tuple(m[1] * k), tuple(m[-2] * k)], fill=tuple(int(q * .82) for q in c), width=k)
    a = np.asarray(im.resize((n, n), Image.LANCZOS), np.float32); save('vm_lanho', bleed(a[..., :3], a[..., 3]), a[..., 3], 86)
@tex
def vm_hoabui():
    """four tufts for the beds, side by side: red salvia, yellow marigolds, pink periwinkle, purple cockscomb"""
    k = 3; W, H = 512, 256; im = Image.new('RGBA', (W * k, H * k), (62, 88, 44, 0)); d = ImageDraw.Draw(im); g = rng(910); E = lambda x, y, r, c, f=1.: d.ellipse([(x - r) * k, (y - r * f) * k, (x + r) * k, (y + r * f) * k], fill=c)
    for i in range(4):
        ox = 128 * i + 64
        for _ in range(130):
            x, y = ox + g.normal(0, 27), 256 - g.uniform(0, 1) ** .8 * 170; x = np.clip(x, ox - 56, ox + 56); b = g.uniform(0, TAU); l = g.uniform(16, 28); v = g.uniform(.6, 1.1); c = tuple(int(q * v) for q in (84, 124, 54)); t = np.linspace(0, 1, 8); m = np.stack([x + np.cos(b) * l * (t - .5), y + np.sin(b) * l * (t - .5)], 1); o = np.array([-math.sin(b), math.cos(b)]); w = (l * .24 * np.sin(t * math.pi) ** .8)[:, None]; q = np.vstack([m + o * w, (m - o * w)[::-1]]); q[:, 0] = np.clip(q[:, 0], 128 * i + 2, 128 * i + 126); d.polygon([(float(a) * k, float(e) * k) for a, e in q], fill=c)
        F = sorted([(ox + g.uniform(-46, 46), g.uniform(26, 120)) for _ in range((9, 11, 18, 8)[i])], key=lambda q: q[1])
        for x, y in F:
            v = g.uniform(.85, 1.1); C_ = lambda r_, g_, b_: (int(min(255, r_ * v)), int(min(255, g_ * v)), int(min(255, b_ * v)))
            if i == 0: d.line([(x * k, (y + 60) * k), (x * k, y * k)], fill=(96, 40, 34), width=2 * k); [E(x + g.uniform(-6, 6), y + j * 5.2, 5.2 - .12 * j, C_(206, 34, 30)) for j in range(11)]
            elif i == 1: r = g.uniform(11, 15); E(x, y, r, C_(206, 138, 22), .8); E(x, y - 1, r * .78, C_(232, 172, 36), .8); [E(x + r * .8 * math.cos(a), y + r * .62 * math.sin(a), r * .26, C_(240, 188, 52)) for a in np.linspace(0, TAU, 11)[:-1]]; E(x, y - 1, r * .34, C_(214, 134, 20), .8)
            elif i == 2: r = g.uniform(8, 10); [E(x + r * .72 * math.cos(a), y + r * .60 * math.sin(a), r * .50, C_(222, 120, 160)) for a in np.linspace(0, TAU, 6)[:-1]]; E(x, y, 2, (250, 236, 200))
            else: d.line([(x * k, (y + 60) * k), (x * k, y * k)], fill=(90, 50, 80), width=2 * k); [E(x + g.uniform(-7, 7), y + j * 4.6, 6.4 - .3 * j, C_(142, 66, 142)) for j in range(9)]
    a = np.asarray(im.resize((W, H), Image.LANCZOS), np.float32); save('vm_hoabui', bleed(a[..., :3], a[..., 3]), a[..., 3], 86)
cell('vm_nguoi', 512, 512, cnao=(0, 0, 256, 512), cnmat=(256, 0, 384, 128), cnmat2=(384, 0, 512, 128), cnbang=(256, 128, 352, 264), cntoc=(384, 128, 448, 192), cnda=(448, 128, 512, 192), cntrang=(384, 192, 448, 256), cnden=(448, 192, 512, 256), cndo=(256, 272, 320, 336), cnhoa=(320, 272, 512, 512))
@tex
def vm_nguoi():
    """those in gowns: navy cloth with red facings, two faces that are nobody's, the red folder of a degree, a bunch of flowers in paper"""
    k = 4; W = 512; im = Image.new('RGB', (W * k, W * k), '#141c33'); d = ImageDraw.Draw(im); X = lambda x, y: (x * k, y * k); red = '#d2262c'
    # the gown from the front: .72 wide (x), from y = .26 at the foot to 1.80
    U = lambda x, y: X(128 + x * 256 / .74, 512 - (y - .24) * 512 / 1.58)
    d.polygon([U(-.045, .24), U(.045, .24), U(.030, 1.10), U(-.030, 1.10)], fill=red); [d.line([U(e * .045, .24), U(e * .030, 1.10)], fill='#8c1418', width=2 * k) for e in (-1, 1)]
    [d.polygon([U(e * .012, 1.17), U(e * .150, 1.385), U(e * .215, 1.30), U(e * .165, 1.255), U(e * .045, 1.12)], fill=red) for e in (-1, 1)]; [d.line([U(e * .012, 1.17), U(e * .150, 1.385)], fill='#e9e4dc', width=3 * k) for e in (-1, 1)]; d.polygon([U(-.05, 1.36), U(.05, 1.36), U(0, 1.20)], fill='#eae6de'); d.polygon([U(-.055, 1.20), U(0, 1.165), U(.055, 1.20), U(.050, 1.14), U(0, 1.155), U(-.050, 1.14)], fill='#b81c22'); [d.polygon([U(e * .006, 1.16), U(e * .030, .98), U(e * .012, .96)], fill='#c42026') for e in (-1, 1)]
    [d.polygon([U(e * .085, .775), U(e * .235, .80), U(e * .245, .86), U(e * .085, .835)], fill=red) for e in (-1, 1)]; [d.polygon([U(-.30, 1.66), U(-.12, 1.66), U(-.12, 1.72), U(-.30, 1.72)], fill=red) for _ in (0,)]
    for q, (cx, skin, lip) in enumerate(((320, '#e8bf98', '#c2443e'), (448, '#d8a87e', '#a65648'))):          # .20 of a face to 128
        Y = lambda x, y: X(cx + x * 640, 64 - (y - 1.485) * 640); d.rectangle([*X(cx - 64, 0), *X(cx + 64, 128)], fill=skin); [d.ellipse([*Y(e * .036 - .015, 1.470), *Y(e * .036 + .015, 1.448)], fill='#e6ad8c' if q == 0 else skin) for e in (-1, 1)]
        for e in (-1, 1): d.ellipse([*Y(e * .028 - .0115, 1.4985), *Y(e * .028 + .0115, 1.4885)], fill='#f4efe8'); d.ellipse([*Y(e * .028 - .0056, 1.4990), *Y(e * .028 + .0056, 1.4880)], fill='#241712'); d.line([Y(e * .015, 1.495), Y(e * .028, 1.5005), Y(e * .0415, 1.495)], fill='#1c1210', width=int(1.6 * k)); d.line([Y(e * .014, 1.510), Y(e * .030, 1.5155), Y(e * .046, 1.509)], fill='#3a2820', width=int((1.5 if q == 0 else 2.2) * k))
        d.polygon([Y(-.017, 1.4425), Y(-.005, 1.4455), Y(0, 1.4445), Y(.005, 1.4455), Y(.017, 1.4425), Y(0, 1.4345)], fill=lip); d.line([Y(-.017, 1.4425), Y(0, 1.4400), Y(.017, 1.4425)], fill='#7a2c28', width=k)
    d.rectangle([*X(256, 128), *X(352, 264)], fill='#d2242a'); d.ellipse([*X(284, 166), *X(324, 206)], outline='#e6c25a', width=3 * k); d.ellipse([*X(296, 178), *X(312, 194)], fill='#e6c25a'); [d.rectangle([*X(x0, y0), *X(x1, y0 + 4)], fill='#e6c25a') for x0, x1, y0 in ((276, 332, 142), (284, 324, 150), (272, 336, 222), (282, 326, 232))]
    for n, c in (('cntoc', '#1a1412'), ('cnda', '#e4ba92'), ('cntrang', '#eeeae2'), ('cnden', '#16161c'), ('cndo', '#c8202a')): x0, y0, x1, y1 = [int(round(v)) for v in np.array(CELL[n][1])[[0, 3, 2, 1]] * [W, -W, W, -W] + [0, W, 0, W]]; d.rectangle([*X(x0, y0), *X(x1, y1)], fill=c)
    d.rectangle([*X(320, 272), *X(512, 512)], fill='#5a7a3e'); g = rng(77); d.polygon([X(416, 512), X(332, 372), X(500, 372)], fill='#e6dccb'); [d.ellipse([*X(416 + 70 * math.cos(a) * r - 15, 340 + 54 * math.sin(a) * r - 15), *X(416 + 70 * math.cos(a) * r + 15, 340 + 54 * math.sin(a) * r + 15)], fill=c, outline='#7a1420', width=k) for a, r, c in ((g.uniform(0, 6.28), g.uniform(.1, 1), ('#c81e34', '#d83a52', '#e8c040')[int(g.integers(0, 3))]) for _ in range(34))]
    a = np.asarray(im.resize((W, W), Image.LANCZOS), np.float32); f = n2(W, W, 26, 91); a[:, :256] *= (.86 + .28 * f[:, :256])[..., None]; v = .90 + .16 * np.sin(np.arange(256) / 256 * 60)[None, :]; a[:, :256] *= v[..., None]; save('vm_nguoi', a, q=88)
if __name__ == '__main__':
    import time
    for n in (sys.argv[1:] or T): t = time.time(); T[n](); print(n, round(time.time() - t, 1), 's')
