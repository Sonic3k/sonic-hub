"""What lay on the low glass table on three days that were photographed from near by, every dish where it stood: 24 February 2008 (one picture, its camera known from the room), 23 February 2013 (a birthday: three pictures solved together
with the dishes by the edges of glass and cloth), 21 February 2015 (another: one picture, by the marks the cloth has every 8 cm). In the room's own directions, about the middle of the glass: x east, z south. No word that stood on a cake, a card or a wrapper is written out."""
from house_things import *
M.update(tablethings=dict(map='tablethings', color='#ffffff', tile=[1, 1], clamp=True, rough=.30, two=True), flame=dict(map='flame13', emap='flame13', color='#000000', emi=(1., .80, .50), lamp='flame', tile=[1, 1], clamp=True, rough=1., alpha='blend', two=True))
def cell(i, j, u=0., v=0.): return (i + .02 + .96 * u) / 3, 1 - (j + 1 - .02 - .96 * v) / 3                       # a place on the sheet of nine pictures
def label(k, P, i, j): k.quad(*P, 'tablethings', [cell(i, j, *q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))], lm=0)
def foilbag(k, i, j, L=.115, W=.078, H=.036):
    """a small bag of coloured foil, blown up, crimped at both ends"""
    g = rng(i, j); U = np.linspace(-1, 1, 13); A = np.linspace(0, 2 * np.pi, 13); f = (1 - np.abs(U) ** 3.2) ** .6; P = [[(L / 2 * u, H * .5 + H * .5 * max(q, .05) * math.sin(a) * (1 + .06 * math.sin(a * 5 + u * 9)), -W / 2 * (.62 + .38 * q) * math.cos(a)) for u, q in zip(U, f)] for a in A]
    k.net(np.array(P), 'tablethings', two=True, uv=np.array([[cell(i, j, (u + 1) / 2, abs(a / np.pi - 1)) for u in U] for a in A]))
def ovalplate(k, a, b, h=.016, rims=('8a3a22', 'd9c6a0', '2c3050', 'a03a28')):
    """an oval dish with a border in bands"""
    with k.at(m=np.diag([a, 1., b, 1.])): k.lathe([(.55, 0), (.60, .003), (1., h), (.985, h + .002)], 'gl#e9e6dc', 30); k.lathe([(.985, h + .002), (.93, h - .0005)], 'gl#' + rims[0], 30); k.lathe([(.93, h - .0005), (.84, h - .003)], 'gl#' + rims[1], 30); k.lathe([(.84, h - .003), (.76, h - .006)], 'gl#' + rims[2], 30); k.lathe([(.76, h - .006), (.72, h - .007)], 'gl#' + rims[3], 30); k.lathe([(.72, h - .007), (.50, .005), (.002, .005)], 'gl#eceae2', 30)
def wrapped(k, x, y, z, a, c, s=1., clear=True):
    """a sweet twisted into its paper"""
    with k.at(x, y, z, ry=a, s=s): k.box(-.013, 0, -.008, .013, .014, .008, 'gl#' + c, r=.004); [k.net(np.array([[(q * (.012 + .016 * t), .007 + w * .009 * t + .004 * math.sin(w * 4 + t), w * .010 * (.3 + t)) for w in (-1, -.3, .3, 1)] for t in (0, 1)]), 'cello' if clear else 'gl#' + c, two=True) for q in (-1, 1)]
def heap_(n, a, b, h, seed, r=.012):
    """places for n things heaped on a dish a x b"""
    g = rng(seed); return [(x * a * .74, .006 + h * max(0, 1 - x * x - z * z) * (i % 3) / 2, z * b * .74, g.uniform(0, 360)) for i in range(n) for q, t in ((math.sqrt((i + .5) / n), i * 2.4),) for x, z in ((q * math.cos(t) + g.normal(0, .04), q * math.sin(t) + g.normal(0, .04)),)]
def napkin(k, seed, r=.055, h=.030):
    """a paper napkin crumpled and dropped"""
    g = rng(seed); n = 9; X, Z = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); e = np.maximum(abs(X), abs(Z)); k.net(np.stack([X * r * (1 + .15 * g.normal(0, 1, X.shape)), np.where(e > .95, .002, h * (1 - e ** 2) * (.45 + .75 * g.random(X.shape))), Z * r * .8 * (1 + .15 * g.normal(0, 1, X.shape))], 2)[::-1], 'pa#f1f2f2', two=True)
# ── 24/2/2008, the day of the tulips ──
def table08(k):
    at = k.at
    with at(-.025, 0, -.072, ry=-8, m=np.diag([.97, 1, .90, 1])):                           # the tin of biscuits, 17 x 30 cm: grey-green metal without, a gilt tray of twelve wells within
        X, Z, H = .090, .165, .056; t = .0015; m = 'me#a9b2a8'; [k.box(*q, m, lm=0) for q in ((-X, 0, -Z, -X + t, H, Z), (X - t, 0, -Z, X, H, Z), (-X, 0, -Z, X, H, -Z + t), (-X, 0, Z - t, X, H, Z))]; k.box(-X - .003, .004, -Z - .003, X + .003, .011, Z + .003, m, lm=0)
        gd = 'me#c2a552'; k.box(-X + t, .018, -Z + t, X - t, .020, Z - t, gd, lm=0); [k.box(x - .003, .020, -Z + t, x + .003, H - .012, Z - t, gd, lm=0) for x in (-X + .005, -.030, .030, X - .005)]; [k.box(-X + t, .020, z - .003, X - t, H - .012, z + .003, gd, lm=0) for z in np.linspace(-Z + .005, Z - .005, 5)]
        B = 'b57a42 b57a42 - 3c2216 d2a468 - c98f55 3c2216 5a3020 - d2a468 b06a38'.split()
        for i, c in enumerate(B):
            x, z = (i % 3 - 1) * .060, (i // 3 - 1.5) * .0785
            if c == '-': [k.box(x - .024, .020, z - .030 + j * .0105, x + .024, .026, z - .026 + j * .0105, gd, lm=0) for j in range(6)]
            elif i % 4 == 1:
                with at(x, .032, z, ry=30 * i): k.box(-.026, 0, -.011, .026, .016, .011, 'mt#' + c, r=.005)
            else:
                with at(x, .022, z): k.lathe([(.001, 0), (.024, 0), (.026, .006), (.024, .013), (.018, .0155), (.001, .0165)], 'mt#' + c, 14); (k.lathe([(.008, .0158), (.015, .0195), (.020, .0145)], 'mt#6a3a20', 12) if i % 3 == 0 else None)
    with at(.0605, 0, .269, s=.885): ovalplate(k, .121, .118); g = rng(82); [k.ball(x, y + .012, z, .0135, 'me#' + ('c9a23a', 'd9b44a', 'b08a2a', '4a2a1c')[i % 4], 6, 4, .8) for i, (x, y, z, a) in enumerate(heap_(34, .121, .118, .030, 81))]
    with at(.070, 0, -.361, ry=9, s=.89): ovalplate(k, .133, .100); [wrapped(k, x, y, z, a, ('dcc21e', 'e6cf34', 'd2b216')[i % 3], 1.25) for i, (x, y, z, a) in enumerate(heap_(27, .133, .100, .026, 83))]
    for x, z, a, i, j in ((.148, .142, 10, 0, 0), (.143, -.186, 18, 1, 0), (-.178, -.213, 14, 2, 0), (-.132, -.387, 6, 0, 1)):
        with at(x, 0, z, ry=a): foilbag(k, i, j)
    with at(.185, 0, .455): napkin(k, 5)
    with at(-.150, 0, .440): napkin(k, 6, .062, .036)
def shelf08(k):
    """on the shelf under the glass, 14/2/2009: a thin brown mat, a red tin of tea, a white enamel basin with a green rim turned over, a packet of paper tissues, newspapers"""
    k.box(-.205, .001, -.46, .235, .004, .46, 'mt#8a6a48', lm=20)
    with k.at(.150, .004, .262): k.lathe([(.001, 0), (.033, 0), (.033, .092), (.034, .096)], 'gl#c42a1e', 18); k.lathe([(.034, .094), (.034, .100), (.030, .1005), (.001, .098)], 'me#b99a4a', 18)
    with k.at(.050, .004, .090): k.lathe([(.150, 0), (.156, .004), (.152, .010)], 'gl#2f7a4a', 30); k.lathe([(.152, .009), (.146, .030), (.118, .062), (.085, .070), (.080, .066), (.001, .066)], 'gl#eceee8', 30)
    with k.at(.095, .004, -.150, ry=28): k.box(-.105, 0, -.058, .105, .055, .058, 'pl#e9e6ea', r=.018); k.box(-.106, .018, -.0592, .106, .046, .0592, 'pl#d8468a', r=.010, lm=0); napkin(k, 9, .030, .085)
    with k.at(.02, .004, -.335, ry=6): papers(k, .30, .22, .014, 4, 8)
# ── 23/2/2013, a birthday ──
def swirl(k, r, h, c='f4f1ec'):
    """a knob of whipped cream, turned"""
    A = np.linspace(0, 2 * np.pi, 25); f = lambda a, y: 1 + .15 * math.cos(a * 6 + y * 4.2); k.net(np.array([[(math.cos(a) * q * f(a, y), y * h, -math.sin(a) * q * f(a, y)) for a in A] for y, q in ((0, r * .94), (.26, r), (.55, r * .74), (.82, r * .36), (1., r * .02))]), 'pl#' + c, lm=0)
def flame(k, x, y, z, i=0, h=.036):
    """a candle's flame: its picture on three panes that cross"""
    w = h * .30
    with k.at(x, y - h * .22, z, ry=i * 37): [k.quad(*[(math.cos(a) * u, v, math.sin(a) * u) for u, v in ((-w, 0), (w, 0), (w, h), (-w, h))], 'flame', [[0, 0], [1, 0], [1, 1], [0, 1]], 0) for a in (0, 1.047, 2.094)]
def cherry(k, y): k.ball(0, y + .008, 0, .0095, 'gl#c8101c', 9, 6); k.tube([(0, y + .016, 0), (.003, y + .030, .002), (.009, y + .042, .004)], .0008, 'mt#6a3a24', n=3, caps=False)
def goldboard(k, r): k.lathe([(r * .98, 0), (r, .001), (r, .003), (.002, .0032)], 'me#c9a862', 34)
def cake13(k):
    """a cake rolled in stripes, its top glazed the colour of milk coffee; eight knobs of cream, a cherry on every other, blades of striped chocolate between, a ring of cream shells at its foot, thin candles alight"""
    goldboard(k, .124); R_, H = .098, .068; A = np.linspace(0, 2 * np.pi, 41); k.net(np.array([[(math.cos(a) * R_, y, -math.sin(a) * R_) for a in A] for y in (.004, H)]), 'tablethings', uv=np.array([[cell(2, 1, (i / 40 * 4) % 1.0001, v) for i in range(41)] for v in (0, 1)]), lm=0)
    k.lathe([(R_, H - .001), (R_ - .002, H + .002), (.002, H + .0022)], 'pl#bd9568', 40); [k.ball(math.cos(i / 24 * 6.2832) * .103, .010, math.sin(i / 24 * 6.2832) * .103, .0125, 'pl#f3f0ea', 7, 5, .8) for i in range(24)]
    for i in range(8):
        a = i / 8 * 6.2832 + .2
        with k.at(math.cos(a) * .078, H + .002, math.sin(a) * .078): swirl(k, .0175, .020); (cherry(k, .016) if i % 2 else None)
        if i % 2 == 0:
            with k.at(math.cos(a) * .066, H + .004, math.sin(a) * .066, ry=-math.degrees(a) + 90, rx=-12): k.add([(-.021, 0, 0), (.021, 0, 0), (.002, .050, 0)], [(0, 0, 1)] * 3, [cell(0, 2, *q) for q in ((0, 0), (1, 0), (.5, 1))], [[0, 1, 2]], 'tablethings', lm=0)
    for i, (a, r, c) in enumerate(((.5, .060, 'c9a23a'), (1.1, .086, 'b9bcc0'), (1.75, .070, 'c9a23a'), (2.4, .086, '2f4f9a'), (3.0, .062, 'b9bcc0'), (3.7, .086, 'c9a23a'), (4.3, .052, '2f4f9a'), (4.75, .084, 'c9a23a'), (5.3, .080, 'd86a8a'), (5.55, .086, 'd86a8a'), (6.0, .050, 'b9bcc0'))):
        x, z = math.cos(a) * r, math.sin(a) * r; L = .095 + .012 * (i % 3); q = .010 * math.sin(i * 2.1); k.tube([(x, H, z), (x + q, H + L, z + q * .5)], .0013, 'mt#' + c, n=4); flame(k, x + q * 1.04, H + L, z + q * .5, i)
def sweettray(k, w=.186, d=.240):
    """a tray of gilt plastic with sixteen sweets in red foil, two cherries on the paper of each"""
    m = 'gl#aea678'; X, Z = w / 2, d / 2; [k.box(-X + e, y, -Z + e, X - e, y + .003, Z - e, m, lm=0) for e, y in ((0, 0), (.004, .003), (.008, .006))]; x0, z0 = X - .018, Z - .020
    for i in range(5): t = -1 + i / 2; k.box(t * x0 - .0025, .009, -z0, t * x0 + .0025, .024, z0, m, lm=0); k.box(-x0, .009, t * z0 - .0025, x0, .024, t * z0 + .0025, m, lm=0)
    for i in range(4):
        for j in range(4): x, z = (i - 1.5) * x0 / 2, (j - 1.5) * z0 / 2; k.box(x - .0145, .009, z - .0165, x + .0145, .033, z + .0165, 'gl#8e121c', r=.004, lm=0); label(k, [(x + .011, .0333, z + .013), (x + .011, .0333, z - .013), (x - .011, .0333, z - .013), (x - .011, .0333, z + .013)], 1, 2)
def tumbler(k, x, z, h=.096, r=.034):
    with k.at(x, 0, z): k.lathe([(.001, .006), (r * .74, .006), (r * .78, .003), (r * .84, h * .35), (r, h), (r * .97, h)], 'glassjar', 16); k.lathe([(r * .99, h - .001), (r * 1.004, h), (r * .965, h + .0005)], 'gl#e3eaec', 16)
def waterbottle(k, cap='2f6fc4'):
    """a big bottle of water, a pale blue band of paper, a blue cap"""
    k.lathe([(.001, .004), (.034, .002), (.042, .012), (.042, .075), (.0395, .082), (.042, .090), (.042, .185), (.040, .210), (.030, .250), (.016, .282), (.0135, .300)], 'glassjar', 18); k.lathe([(.0423, .100), (.0427, .101), (.0427, .176), (.0423, .177)], 'pa#a9c4de', 18); k.lathe([(.0428, .122), (.0430, .123), (.0430, .150), (.0428, .151)], 'pa#e6ecf2', 18); k.lathe([(.0150, .296), (.0155, .298), (.0155, .316), (.0140, .320), (.001, .320)], 'pl#' + cap, 14)
def foildish(k):
    """a dish of sweets still in its silver foil and clear wrap, gathered at the top (16/2/2013)"""
    g = rng(161); A = np.linspace(0, 2 * np.pi, 25); k.net(np.array([[(math.cos(a) * r * (1 + .05 * math.sin(a * 9 + y * 60) + .03 * g.normal()), y, -math.sin(a) * r * (1 + .05 * math.sin(a * 9 + y * 60))) for a in A] for y, r in ((0, .062), (.020, .082), (.040, .080), (.060, .058), (.078, .022), (.090, .010))]), 'me#b9bcc6', two=True); [k.ball(math.cos(i * 2.4) * .066 * math.sqrt((i + .5) / 22), .046 - .022 * (i / 22), math.sin(i * 2.4) * .066 * math.sqrt((i + .5) / 22), .013, 'me#' + ('c9a23a', 'aeb6c6', '4a62b0', 'd9b44a')[i % 4], 6, 4, .8) for i in range(22)]
    k.net(np.array([[(math.cos(a) * r * 1.0, y, -math.sin(a) * r) for a in A] for y, r in ((.088, .010), (.104, .026), (.112, .044))]), 'cello', two=True)
def apple13(k, r=.045):
    A = np.linspace(0, 2 * np.pi, 21); V = [(-1., .10), (-.93, .42), (-.62, .80), (-.10, 1.), (.38, .97), (.74, .74), (.88, .42), (.84, .20), (.70, .03)]; k.net(np.array([[(math.cos(a) * r * w, r * .92 * (1 + y), -math.sin(a) * r * w) for a in A] for y, w in V]), 'tablethings', uv=np.array([[cell(1, 1, abs(i / 10 - 1), (y + 1) / 1.9) for i in range(21)] for y, w in V]), lm=0); k.tube([(0, r * 1.55, 0), (.003, r * 1.95, .002)], .0014, 'mt#5a4028', n=4)
def applepieces(k, r=.105):
    """five pieces of a pale apple on a plate with a border of small flowers"""
    A = np.linspace(0, 2 * np.pi, 31); k.lathe([(r * .55, 0), (r * .60, .003), (r, .016)], 'gl#efece2', 30); k.net(np.array([[(math.cos(a) * q, y, -math.sin(a) * q) for a in A] for q, y in ((r, .0175), (r * .70, .0085))]), 'tablethings', uv=np.array([[cell(2, 2, (i / 30 * 5) % 1.0001, .5 + .5 * v) for i in range(31)] for v in (1, 0)]), lm=0); k.disc(r * .70, .0085, 'gl#efece2', 30, lm=40)
    for x, z, a in ((-.040, -.040, 70), (.030, -.048, 20), (.045, .010, -30), (-.005, .040, 160), (-.060, .025, 115)):
        with k.at(x, .010, z, ry=a): U = np.linspace(-1, 1, 9); W_ = .018 * np.sqrt(np.clip(1 - U ** 2, 0, 1)); C = [(u * .042, 0, -.016 * (1 - u * u)) for u in U]; k.net(np.array([[(c[0], 0, c[2] - w) for c, w in zip(C, W_)], [(c[0], w * 1.25, c[2]) for c, w in zip(C, W_)], [(c[0], 0, c[2] + w) for c, w in zip(C, W_)]]), 'gl#ecdfb0', two=True, lm=0); k.net(np.array([[(c[0], .0004, c[2] - w * 1.03) for c, w in zip(C, W_)], [(c[0], w * .30, c[2] - w * .80) for c, w in zip(C, W_)]]), 'gl#dcc878', two=True, lm=0)
def gummies(k, r=.080):
    """jelly in sugar, cut like slices of fruit, leaning one on another"""
    k.lathe([(r * .55, 0), (r * .60, .003), (r * .93, .013), (r, .017), (r * .985, .0185)], 'gl#efeee8', 28); k.disc(r * .72, .0072, 'gl#efeee8', 28); china(k, [(r * .72, .0072), (r * .93, .0140), (r * .985, .0184)], 28, 4, True); g = rng(131)
    for i in range(21):
        a = i * 2.39996; q = r * .74 * math.sqrt((i + .5) / 21)
        with k.at(math.cos(a) * q, .011 + .020 * (1 - (i + .5) / 21), math.sin(a) * q, ry=g.uniform(0, 360), rx=g.uniform(8, 30)): lump(k, 0, 0, 0, .0185, .0062, .0150, 'gl#' + ('ecaa9e', 'f0cfa4', 'e4dca2', 'ecbab4', 'f2dcc0', 'e79c92')[i % 6], 131 + i, (11, 5), .11)
def spoons(k):
    """a small plate, four spoons and two knives laid over its edge"""
    plate(k, .053, 'f1efe8')
    for i, (a, dx) in enumerate(((172, 0), (180, .010), (188, -.008), (196, .004))):
        with k.at(.004 + dx, .010 + i * .002, .012 * (i - 1.5), ry=a + 90): k.tube([(0, 0, .016), (0, .004, .05), (0, .002, .155)], [.0016, .0020, .0032], 'steelm', n=4); TO.ell(k, (0, .001, 0), (.0135, .0035, .021), 'steelm', 8, 4)
    for i in (0, 1):
        with k.at(.018 - .030 * i, .004, -.060, ry=6 - 9 * i): k.box(-.007, 0, -.150, .007, .0018, .020, 'steelm', lm=0)
def table13(k):
    at = k.at
    with at(-.035, 0, .046): cake13(k)
    for x, z, a in ((.1145, -.210, 91), (.0525, .266, 84)):
        with at(x, 0, z, ry=a): sweettray(k)
    with at(.185, 0, .007): gummies(k)
    with at(.115, 0, .400): plate(k, .076, 'eceae4'); [mandarin(k, math.cos(a) * .040, .042, math.sin(a) * .040, i * 2, .033) for i, a in enumerate((.3, 1.56, 2.8, 4.1, 5.3))]; mandarin(k, .004, .088, .002, 0, .032)
    with at(-.165, 0, .325): bowl(k, .086, .032, 'e9e4d6', foot=.55); k.lathe([(.0835, .0295), (.0700, .0185)], 'gl#7a1c20', 28); k.lathe([(.0700, .0185), (.0660, .0165)], 'gl#c9a24a', 28); [k.ball(math.cos(i * 2.4) * .054 * math.sqrt((i % 8 + .5) / 8), .030 + (.034 if i > 7 else 0), math.sin(i * 2.4) * .054 * math.sqrt((i % 8 + .5) / 8), .0205, 'gl#' + ('86a63a', '94b248', '789834')[i % 3], 12, 8) for i in range(12)]
    with at(-.127, 0, -.205): applepieces(k)
    with at(.215, 0, .278): spoons(k)
    with at(.050, 0, -.385): apple13(k)
    mandarin(k, -.030, .030, -.415, 0, .033); mandarin(k, -.037, .030, -.348, 2, .033)
    with at(.205, 0, .450): [k.lathe([(.034, i * .0050), (.060, .012 + i * .0050), (.0585, .0135 + i * .0050)] + ([(.036, .0060 + i * .0050), (.001, .0055 + i * .0050)] if i == 8 else []), 'gl#eef0ee', 22) for i in range(9)]; k.lathe([(.0560, .0530), (.0535, .0518)], 'gl#3a4a8a', 22)
    with at(.190, 0, .515): waterbottle(k)
    [tumbler(k, x, z) for x, z in ((.045, .470), (-.030, .455), (-.026, .528), (.048, .515 + .025), (-.105, .462), (-.100, .532), (-.180, .455), (-.178, .526), (-.248, .490))]
    with at(.165, .001, -.450, ry=30): wrapped(k, 0, 0, 0, 0, '6fbf4a', .8)
# ── 21/2/2015, the same birthday two years on ──
def cake15(k):
    """white cream all round, its top glazed orange; a ring of small swirls, two white birds, chocolate rolled in curls, three blades of striped chocolate"""
    goldboard(k, .097); R_, H = .081, .060; k.lathe([(R_ + .004, .003), (R_ + .002, .020), (R_, .040), (R_ - .001, H)], 'pl#eceae8', 34); k.lathe([(R_ - .004, H), (R_ - .008, H + .0024), (.002, H + .0028)], 'gl#e0801a', 34)
    for i in range(26): a = i / 26 * 6.2832; k.ball(math.cos(a) * .074, H + .004, math.sin(a) * .074, .0092, 'pl#f1f0ee', 7, 5, .85); k.ball(math.cos(a) * (R_ + .002), .010, math.sin(a) * (R_ + .002), .0098, 'pl#f1f0ee', 6, 4, .8)
    for x, z in ((.040, -.022), (.002, -.034)):
        with k.at(x, H + .002, z): swirl(k, .0165, .020, 'f6f5f3'); k.ball(.007, .019, .002, .006, 'pl#f6f5f3', 7, 5)
    for x, z, a, c in ((-.018, .012, 20, '1c1210'), (-.028, .040, -30, '1c1210'), (.006, .022, 70, 'e6dcc0')):
        with k.at(x, H + .012, z, ry=a): k.cyl((-.012, 0, 0), (.012, 0, 0), .0115, 'pl#' + c, n=12); k.cyl((-.0122, 0, 0), (.0122, 0, 0), .006, 'mt#0e0908' if c[0] == '1' else 'mt#c9b98a', n=8)
    for x, z, a in ((-.010, -.006, 30), (.028, .042, 100), (-.050, .024, -20)):
        with k.at(x, H + .016, z, ry=a, rx=-35): label(k, [(-.013, -.012, 0), (.013, -.012, 0), (.013, .014, 0), (-.013, .014, 0)], 0, 2)
def table15(k):
    at = k.at
    with at(.000, 0, -.1735, ry=2): X, Z = .098, .066; [k.box(*q, lm=0) for q in ((-X, 0, -Z, X, .012, Z, 'pl#7a2030'), (-X, .012, -Z, X, .020, -Z + .016, 'pl#efeeec'), (-X, .012, Z - .016, X, .020, Z, 'pl#efeeec'), (-X, .012, -Z + .016, -X + .016, .020, Z - .016, 'pl#efeeec'), (X - .016, .012, -Z + .016, X, .020, Z - .016, 'pl#efeeec'))]; k.box(-X + .016, .012, -Z + .016, X - .016, .0125, Z - .016, 'mt#8a7a4a', lm=0); [wrapped(k, x, y + .010, z, a, ('6a2a8a', 'd8702a', '9ab42e', '8a1c3a', '7a2f96')[i % 5], .95, False) for i, (x, y, z, a) in enumerate(heap_(20, .105, .066, .018, 151))]
    with at(-.045, 0, .022):
        plate(k, .086, 'b0402e'); P = [(math.cos(a) * r, y, math.sin(a) * r) for y, r, n, o in ((.040, .060, 6, 0), (.040, .0, 1, 0), (.086, .034, 4, .5), (.124, .0, 1, 0)) for a in [i / n * 6.2832 + o for i in range(n)]]
        for i, (x, y, z) in enumerate(P): mandarin(k, x, y, z, i * 2, .036)
        for i in range(12): a = i * .85 + .4; y = .085 + .012 * (i % 4); r = .026 + .010 * (i % 3); p = np.array([math.cos(a) * r, y + .035, math.sin(a) * r]); blade(k, p, p + [math.cos(a) * .050, .012 * math.sin(i * 2.), math.sin(a) * .050], (0, .012, 0), .0135, 'leafy#' + ('4f7a34', '6a8f48', '3f6a2c')[i % 3], 3)
    with at(-.012, 0, .2065): cake15(k)
    with at(-.005, 0, .421): plate(k, .106, 'eeece6'); g = rng(7); [k.net(np.array([[(math.cos(a0) * r0 + u * .034 * math.cos(b) - w * .0115 * (1 - u * u) * math.sin(b), .010 + y0 + .016 * (1 - u * u) * (1 - abs(w)) , math.sin(a0) * r0 + u * .034 * math.sin(b) + w * .0115 * (1 - u * u) * math.cos(b)) for u in np.linspace(-1, 1, 7)] for w in (-1, 0, 1)]), 'gl#' + ('cfc48c', 'd8cf9e', 'c6b97e')[i % 3], two=True) for i in range(15) for a0, r0, b, y0 in ((i * 2.4, .070 * math.sqrt((i % 11 + .5) / 11), i * 2.4 + 1.2 + g.normal(0, .3), .012 * (i > 10) + .004),)]
    mandarin(k, .172, .034, .102, 1, .034)
    for x, z, a, y in ((-.158, -.107, 4, .003), (-.186, -.083, -8, .0005)):
        with at(x, y, z, ry=a): k.box(-.060, 0, -.064, .060, .0014, .064, 'pa#c8bca6', lm=0)
