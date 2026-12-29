"""python3 st_kit.py [names] : the shapes of what stands on the streets → ../kit/street-kit.bin, ../kit/street.json, ../kit/street.webp (the pictures: st_pics.py). Read by street.js.
Each shape is a function (k, q): q 1 as one sees it from near by, 0 from across the street. It stands on y 0 and looks to -z (heading 0), its right hand at +z's right, +x; what goes along a line (a railing, a hedge) runs along x.
Written down for every corner: where it is (mm), its way, its paint, how much of the light it gets (traced: a white sky over a grey ground, over what a bare face turned that way would get), what it is (KIND) and which limb it belongs to
(LIMB), and where on the sheet its picture lies. street.json: per shape its two sets of triangles [first corner, corners, first index, solid indices, cut-out indices], from how far the second does; the kit's own numbers for the house fronts: where a
number plate has room on each ground floor, and how far its things stand out (from mods.py)."""
import sys, os, json, gzip, struct, time; sys.path[:0] = ['/home/claude/vb/make', '/home/claude/vb/rt2']
import numpy as np; from kit import *; import mats, plants, st_people as SP, st_pics; from things_out import ell, wheel; from xe import limb; from glowpack import Place, lin
OPEN = dict(top=1, legs=2, skin=3, hair=4, acc=5); BURN = dict(glow=6, lampr=7, lampy=8, lampg=9, pedr=10, pedg=11); PIC, LEAF = 12, 13; LIMB = dict(legL=1, legR=2, armL=3, armR=4, body=5, load=6)
M = {**mats.M, **plants.MATS, **{n: dict(color='#8f8a84', rough=.9) for n in OPEN}, **{n: dict(color='#6a6a66', rough=.5) for n in BURN}, **{'pic:' + n: dict(color='#8a8a86', rough=.8) for n in st_pics.CELL}}
LOOK = {**M, 'top': dict(color='#5a7fa8', rough=.9), 'legs': dict(color='#2c3038', rough=.9), 'skin': dict(color='#b98a66', rough=.8), 'hair': dict(color='#15110f', rough=.6), 'acc': dict(color='#a83a34', rough=.8)}
SHAPES = {}
def shape(name, near=26., far=70., cut=False):
    def reg(f): SHAPES[name] = (f, near, far); return f
    return reg
def pic(k, a, b, c, d, n, two=False):
    """a picture on a sheet; two: on its back as well, a hair behind (the page draws every triangle from both sides)"""
    a, b, c, d = (np.asarray(p, float) for p in (a, b, c, d)); o = nrm(np.cross(b - a, d - a)) * .005; k.quad(a, b, c, d, 'pic:' + n, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); two and k.quad(b - o, a - o, d - o, c - o, 'pic:' + n, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def bar(k, p, q, r, mat, n=6): k.cyl(p, q, r, mat, n=n, caps=False)
# ─── the street's own ───
@shape('post', 30, 130)
def post(k, q): k.lathe([(.075, 0), (.075, .012), (.042, .02), (.040, .30), (.036, 2.50), (1e-3, 2.53)], 'me#8d989c', 10 if q else 4, sharp=(1, 2));
STEEL, BLACK = 'me#8f979a', 'pl#151617'
def signalhead(k, q, x, y, z, r, board=False):
    """three round lamps under their hoods, red on top; they look to +z: at whoever comes"""
    h = r * 2.75; w = r * 1.38; k.box(x - w, y - h * 1.18, z - .09, x + w, y + h * 1.18, z + .06, BLACK, r=.012 if q else 0, lm=0); board and k.box(x - w - .13, y - h * 1.18 - .13, z - .10, x + w + .13, y + h * 1.18 + .13, z - .088, BLACK, lm=0)
    for c, s in (('lampr', 1), ('lampy', 0), ('lampg', -1)):
        with k.at(x, y + s * h * .76, z + .062, rx=90): k.disc(r, 0, c, 14 if q else 6)
        if q:      # the hood: a half tube over the lamp
            a = np.linspace(-20, 200, 9); P = np.array([[(x + np.cos(np.radians(v)) * r * 1.12, y + s * h * .76 + np.sin(np.radians(v)) * r * 1.12, z + .06 + d * (.45 + .55 * max(0, np.sin(np.radians(v))))) for v in a] for d in (0, .20)]); N = np.array([[(np.cos(np.radians(v)), np.sin(np.radians(v)), 0) for v in a]] * 2); k.ring(P, N, BLACK, closed=False, lm=0)
def walkers(k, q):
    """the small lamps for those on foot, looking across the roadway"""
    k.box(-.20, 2.02, -.11, -.075, 2.50, .11, BLACK, r=.01 if q else 0, lm=0)
    for c, y in (('pedr', 2.375), ('pedg', 2.145)):
        with k.at(-.203, y, 0, rz=90): k.disc(.085, 0, c, 12 if q else 5)
@shape('signal', 34, 260)
def signal(k, q): k.lathe([(.11, 0), (.11, .02), (.060, .03), (.057, 3.62), (1e-3, 3.66)], STEEL, 10 if q else 5, sharp=(1, 2)); signalhead(k, q, 0, 3.02, .16, .105); walkers(k, q)
@shape('mast', 34, 260)
def mast(k, q): k.lathe([(.17, 0), (.17, .025), (.098, .04), (.092, 1.2), (.070, 6.25), (1e-3, 6.29)], STEEL, 12 if q else 5, sharp=(1, 2)); signalhead(k, q, 0, 3.02, .19, .105); walkers(k, q); q and k.box(-.055, .5, .085, .055, .85, .10, 'me#7c8487', lm=0)
@shape('arm', 34, 260)
def arm(k, q): bar(k, (0, 6.02, 0), (-1, 6.02, 0), .050, STEEL, 8 if q else 4); q and bar(k, (0, 5.55, 0), (-.30, 5.98, 0), .024, STEEL, 5)
@shape('head', 34, 260)
def head_(k, q): signalhead(k, q, 0, 5.62, .10, .145, True); k.box(-.03, 5.9, -.06, .03, 6.06, .06, STEEL, lm=0)
@shape('count', 60, 150)
def count(k, q): k.box(-.20, -.17, -.07, .20, .17, .07, BLACK, lm=0)
@shape('busstop', 26, 90)
def busstop(k, q): k.lathe([(.09, 0), (.09, .015), (.036, .025), (.034, 2.80), (1e-3, 2.82)], 'me#8fa0b4', 8 if q else 4, sharp=(1, 2)); k.box(-.30, 1.96, -.052, .30, 2.74, -.040, 'pl#17489c', lm=0, skip='zZ'); pic(k, (-.30, 1.96, -.040), (.30, 1.96, -.040), (.30, 2.74, -.040), (-.30, 2.74, -.040), 'bus'); pic(k, (.30, 1.96, -.052), (-.30, 1.96, -.052), (-.30, 2.74, -.052), (.30, 2.74, -.052), 'bus'); pic(k, (-.24, 1.14, -.040), (.24, 1.14, -.040), (.24, 1.80, -.040), (-.24, 1.80, -.040), 'routes', True)
@shape('shelter', 34, 150)
def shelter(k, q):
    """a roof over a bench, open to the roadway at -x; 4.2 m along the kerb. Its back is rails and the board with the map, on both its sides: whoever comes along the walk behind it sees the street through it"""
    L = 2.05; S = 'me#9aa3a8'; a = np.linspace(0, 1, 7 if q else 3); P = np.array([[(-.98 + 1.62 * t, 2.42 + .20 * np.sin(np.pi * (.18 + .72 * t)), z) for t in a] for z in (-L - .15, L + .15)]); N = np.array([[nrm((-np.cos(np.pi * (.18 + .72 * t)) * .45, 1, 0)) for t in a]] * 2); k.ring(P, N, 'pl#7fa6bd', closed=False, lm=0); k.ring(P - [0, .035, 0], -N, 'pl#aebfc6', closed=False, lm=0, flip=True)
    for z in (-L, -L * .33, L * .33, L): k.cyl((.50, 0, z), (.50, 2.50, z), .036, S, n=7 if q else 4, caps=False); q and bar(k, (.50, 2.40, z), (-.88, 2.44, z), .022, S, 5)
    for y, d in ((.42, .045), (2.08, .045), *(((.98, .03),) if q else ())): k.box(.488, y, -L, .52, y + d, L, S, lm=0)
    k.box(.499, .97, -.73, .513, 1.97, .73, 'me#8b979c', lm=0); pic(k, (.497, 1.02, -.68), (.497, 1.02, .68), (.497, 1.92, .68), (.497, 1.92, -.68), 'map'); q and pic(k, (.516, 1.02, .68), (.516, 1.02, -.68), (.516, 1.92, -.68), (.516, 1.92, .68), 'map'); k.box(-.36, .30, L - .02, .50, 2.18, L + .10, 'me#7f898e', lm=0); [pic(k, *(((-.32, .36, z), (.46, .36, z), (.46, 2.12, z), (-.32, 2.12, z)) if s > 0 else ((.46, .36, z), (-.32, .36, z), (-.32, 2.12, z), (.46, 2.12, z))), 'poster') for z, s in ((L + .103, 1), (L - .023, -1))]
    for i in range(3): k.box(.02 + i * .13, .43, -1.55, .12 + i * .13, .46, 1.55, 'me#b4babd', lm=0)
    [k.box(.05, 0, z, .36, .43, z + .05, S, lm=0) for z in (-1.3, 1.25)]
# ─── between roadways, along the water ───
@shape('rail', 30, 220)
def rail(k, q):
    """two metres of steel railing on its low concrete foot"""
    k.box(-1, 0, -.14, 1, .26, .14, 'concrete', lm=0, skip='yxX'); C = 'me#b9c0c2'
    if q: k.box(-.03, .26, -.025, .03, 1.12, .025, C, lm=0, skip='y'); [k.box(-1, y, -.017, 1, y + .034, .017, C, lm=0, skip='xX') for y in (.40, 1.05)]; [k.box(x - .009, .43, -.009, x + .009, 1.05, .009, C, lm=0, skip='yY') for x in np.arange(-.93, 1, .1333) if abs(x) > .05]
    else: pic(k, (-1, .30, 0), (1, .30, 0), (1, 1.10, 0), (-1, 1.10, 0), 'bars')
@shape('hedge', 15, 240)
def hedge(k, q):
    """two metres of a clipped hedge: its sides not quite straight, its edges broken by the shoots that have grown since; the picture of leaves is a metre wide on it, turned over at every metre"""
    w, h = .32, .66; g = np.random.default_rng(4); S = np.array([(-w, 0), (-w - .012, .30), (-w + .018, .545), (-w * .70, .640), (0, .665), (w * .70, .640), (w - .018, .545), (w + .012, .30), (w, 0)] if q else [(-w, 0), (-w, .56), (-w * .66, .65), (w * .66, .65), (w, .56), (w, 0)]); X = np.linspace(-1, 1, 9 if q else 3); s = np.r_[0, np.cumsum(np.hypot(*np.diff(S, axis=0).T))]
    o = nrm(np.gradient(S, axis=0)[:, ::-1] * [-1, 1]); wave = lambda x, c: .022 * np.sin(np.pi * (2 * x + c * 1.7)) + .016 * np.sin(np.pi * (3 * x + c * 2.9)); P = np.array([[(x, max(0., S[c, 1] + o[c, 1] * wave(x, c) * (c not in (0, len(S) - 1))), S[c, 0] + o[c, 0] * wave(x, c) * (c not in (0, len(S) - 1))) if q else (x, S[c, 1], S[c, 0]) for c in range(len(S))] for x in X])
    m = len(S); N = nrm(np.broadcast_to(np.stack([0 * o[:, 0], o[:, 1], o[:, 0]], 1), (len(X), m, 3))); v = 1 - abs((s / .66) % 2 - 1); uv = np.array([[(abs(x), y) for y in v] for x in X]).clip(.01, .99); k.add(P.reshape(-1, 3), N.reshape(-1, 3), uv.reshape(-1, 2), [t for a in range(len(X) - 1) for c in range(m - 1) for q_ in [a * m + c] for t in ((q_ + m, q_, q_ + 1), (q_ + m, q_ + 1, q_ + m + 1))], 'pic:carpet')
    [k.add(np.c_[np.full(m, x), S[:, 1], S[:, 0]], np.tile((x, 0, 0), (m, 1)), np.c_[(S[:, 0] + w) * .8 + .1, S[:, 1] / .7 + .02], [(0, c, c + 1) for c in range(1, m - 1)], 'pic:carpet', flip=x < 0) for x in (-1, 1)]                    # its two ends
    if q:
        side = lambda n: np.where(np.arange(n) % 2, 1., -1.); C = '#c3d6a4'; n = 54; e = side(n); x = (np.arange(n) + g.random(n)) / n * 2 - 1; plants.cards(k, np.stack([x, .590 + g.uniform(-.04, .05, n), e * (w - .05 + g.uniform(-.03, .02, n))], 1), np.stack([g.normal(0, .4, n), np.full(n, .9), e], 1), .27, 'fine', g, C)                      # along the upper edges
        n = 24; plants.cards(k, np.stack([g.uniform(-1, 1, n), .650 + g.uniform(-.03, .035, n), g.uniform(-.17, .17, n)], 1), np.stack([g.normal(0, .3, n), np.ones(n), g.normal(0, .3, n)], 1), .27, 'fine', g, C); n = 30; e = side(n); plants.cards(k, np.stack([g.uniform(-1, 1, n), g.uniform(.10, .52, n), e * (w - .005)], 1), np.stack([g.normal(0, .3, n), g.uniform(-.1, .5, n), e], 1), .25, 'fine', g, C)
@shape('fence', 30, 200)
def fence(k, q):
    """two metres of the railing round a lake: a concrete post, iron between, on the coping"""
    k.box(-1.07, 0, -.07, -.93, .90, .07, 'concrete#d9d4c8', lm=0, skip='y'); k.box(-1.09, .90, -.09, -.91, .95, .09, 'concrete#d9d4c8', lm=0); C = 'mt#4f6b5c'
    if q: [k.box(-.93, y, -.016, .93, y + .032, .016, C, lm=0, skip='xX') for y in (.12, .80)]; [k.box(x - .008, .15, -.008, x + .008, .80, .008, C, lm=0, skip='yY') for x in np.linspace(-.80, .80, 13)]
    else: pic(k, (-.93, .12, 0), (.93, .12, 0), (.93, .83, 0), (-.93, .83, 0), 'bars')
@shape('bench', 26, 80)
def bench(k, q):
    """the bench of cast stone that stands round every lake and in every courtyard; one sits looking to -z"""
    C = 'concrete#e3ded2'; k.box(-.62, .37, -.22, .62, .43, .17, C, r=.012 if q else 0, lm=0); [k.box(x - .05, 0, -.17, x + .05, .37, .15, C, lm=0, skip='yY') for x in (-.42, .42)]
    with k.at(0, .45, .17, rx=11): k.box(-.62, 0, 0, .62, .42, .055, C, r=.012 if q else 0, lm=0)
# ─── the pavement's things ───
@shape('pit', 24, 60)
def pit(k, q):
    """the square of earth a tree stands in, a metre wide in its kerb"""
    a, b, h = .5, .41, .07; C = 'concrete#d0c9bb'
    for i in range(4):
        with k.at(ry=90 * i): k.quad((-a, h, a), (a, h, a), (b, h, b), (-b, h, b), C, lm=0); k.quad((-a, 0, a), (a, 0, a), (a, h, a), (-a, h, a), C, lm=0); k.quad((b, .015, b), (-b, .015, b), (-b, h, b), (b, h, b), C, lm=0)
    pic(k, (-b, .016, b), (b, .016, b), (b, .016, -b), (-b, .016, -b), 'earth')
@shape('cab1', 22, 70)
def cab1(k, q): k.box(-.44, 0, -.20, .44, .16, .20, 'concrete', lm=0, skip='y'); k.box(-.41, .16, -.17, .41, 1.38, .17, 'pl#8f979a', lm=0, skip='yz'); pic(k, (.41, .16, -.17), (-.41, .16, -.17), (-.41, 1.38, -.17), (.41, 1.38, -.17), 'door'); k.box(-.45, 1.38, -.22, .45, 1.43, .21, 'pl#868e91', lm=0)
@shape('cab2', 22, 60)
def cab2(k, q): k.box(-.27, 0, -.15, .27, .12, .15, 'concrete', lm=0, skip='y'); k.box(-.25, .12, -.13, .25, .95, .13, 'pl#a3aaa9', lm=0, skip='yz'); pic(k, (.25, .12, -.13), (-.25, .12, -.13), (-.25, .95, -.13), (.25, .95, -.13), 'door'); k.box(-.28, .95, -.16, .28, .985, .15, 'pl#949b9b', lm=0)
@shape('horns', 40, 110)
def horns(k, q):
    """the ward's loudspeakers: two horns on their pole, 5.2 m up"""
    for a, y in ((38, 5.30), (-52, 5.12)):
        with k.at(0, y, 0, ry=a), k.at(0, 0, -.13, rx=-90): n = 12 if q else 6; k.lathe([(.055, -.10), (.060, .0), (.050, .08), (.075, .20), (.125, .31), (.205, .40)], 'pl#8fa3ad', n); k.lathe([(.198, .398), (.115, .30), (.045, .10), (1e-3, .09)], 'pl#74868f', n)
        with k.at(0, y, 0, ry=a): k.box(-.02, -.16, -.12, .02, .0, .0, 'me#7a8285', lm=0)
@shape('bin', 24, 70)
def bin_(k, q):
    """a green bin on two wheels"""
    G = 'pl#2f7a45'; P = lambda w, d, y, o: [(-w, y, d + o), (w, y, d + o), (w, y, -d + o), (-w, y, -d + o)]; a, b = P(.20, .24, .06, .02), P(.275, .34, .98, 0)
    for i in range(4): j = (i + 1) % 4; k.quad(a[i], a[j], b[j], b[i], G, lm=0)
    k.box(-.30, .98, -.38, .30, 1.04, .36, 'pl#276a3a', r=.02 if q else 0, lm=0); k.box(-.25, 1.0, .36, .25, 1.03, .42, 'pl#276a3a', lm=0); [k.cyl((x - .02, .10, .27), (x + .02, .10, .27), .10, 'mt#1a1a1c', n=10 if q else 6) for x in (-.24, .24)]
@shape('cart', 26, 80)
def cart(k, q):
    """the dustmen's handcart, heaped, as it goes round in the evening"""
    C = 'mt#3f6f78'; a = [(-.42, .42, .62), (.42, .42, .62), (.42, .42, -.62), (-.42, .42, -.62)]; b = [(-.52, 1.12, .82), (.52, 1.12, .82), (.52, 1.12, -.82), (-.52, 1.12, -.82)]
    for i in range(4): j = (i + 1) % 4; k.quad(a[i], a[j], b[j], b[i], C, lm=0); k.quad(np.array(b[j]) * [.97, 1, .97], np.array(b[i]) * [.97, 1, .97], np.array(b[i]) * [.93, .8, .93], np.array(b[j]) * [.93, .8, .93], 'mt#33585f', lm=0)
    [k.box(*np.minimum(b[i], b[(i + 1) % 4]) - .015, *np.maximum(b[i], b[(i + 1) % 4]) + .015, C, lm=0) for i in range(4)] if q else 0; g = np.random.default_rng(6)
    for i in range(10 if q else 4): ell(k, (g.uniform(-.33, .33), 1.06 + g.uniform(0, .16), g.uniform(-.6, .6)), (g.uniform(.12, .22), g.uniform(.10, .17), g.uniform(.13, .24)), 'mt' + ('#2b2d33', '#c9c6be', '#8a2f2c', '#3f7a4a', '#b9a47a', '#5a6f8a')[i % 6], 6, 4)
    for x in (-.56, .56): k.tube([(x, .33 + .31 * np.cos(v), .05 + .31 * np.sin(v)) for v in np.linspace(0, 2 * np.pi, 15 if q else 8, endpoint=False)], .022, 'mt#1a1a1c', n=5 if q else 3, closed=True, caps=False); q and [bar(k, (x, .33, .05), (x, .33 + .30 * np.cos(v), .05 + .30 * np.sin(v)), .006, 'me#8f9496', 3) for v in np.arange(6) * 1.047]
    bar(k, (-.60, .33, .05), (.60, .33, .05), .02, 'me#6a6f72', 5); [bar(k, (x, 1.05, .80), (x, 1.02, 1.18), .016, C, 5) for x in (-.36, .36)]; bar(k, (-.40, 1.02, 1.18), (.40, 1.02, 1.18), .018, C, 5); [bar(k, (x, .42, -.55), (x, .02, -.62), .02, C, 4) for x in (-.3, .3)]
    if q: bar(k, (.40, .55, .84), (.30, 1.75, .70), .013, 'mt#a5824c', 5); ell(k, (.415, .42, .855), (.13, .16, .05), 'mt#a08a4a', 8, 5)
@shape('stool', 18, 46)
def stool(k, q):
    """the low plastic stool"""
    h, a, b = .27, .125, .165; C = 'acc'
    if not q: k.box(-.14, 0, -.14, .14, h, .14, C, lm=0, skip='y'); return
    k.box(-a - .012, h - .022, -a - .012, a + .012, h, a + .012, C, r=.008, lm=0)
    for i in range(4):
        with k.at(ry=90 * i): k.quad((-b, 0, b), (-b + .065, 0, b), (-a + .05, h - .02, a), (-a, h - .02, a), C, lm=0); k.quad((b - .065, 0, b), (b, 0, b), (a, h - .02, a), (a - .05, h - .02, a), C, lm=0); k.quad((-a + .01, h - .085, a + .012), (a - .01, h - .085, a + .012), (a, h - .02, a + .006), (-a, h - .02, a + .006), C, lm=0)
@shape('tea', 18, 46)
def tea(k, q):
    """what a tea stall is: a low chest with a tray on it, jars of peanut and sesame sweets with red lids, the pot in its padded basket, glasses upside down, cigarettes; a jug of iced tea"""
    k.box(-.34, 0, -.21, .34, .36, .21, 'pine#8a5a3a', r=.01 if q else 0, lm=0); k.box(-.37, .36, -.24, .37, .378, .24, 'me#c6cacc', lm=0); J = [(-.25, -.10), (-.12, -.12), (.01, -.11)]
    for i, (x, z) in enumerate(J if q else J[:1]):
        with k.at(x, .378, z): k.lathe([(.052, 0), (.056, .02), (.056, .12), (.042, .145)], ('mt#c79a5a', 'mt#d8c08a', 'mt#8f5a34')[i], 8 if q else 5); k.lathe([(.046, .142), (.046, .175), (1e-3, .178)], 'pl#b8281f', 8 if q else 5, sharp=(1,))
    with k.at(.20, .378, .02): n = 12 if q else 7; k.lathe([(.11, 0), (.125, .05), (.12, .16), (.085, .20)], 'mt#a5804a', n); k.lathe([(.090, .19), (.07, .235), (1e-3, .245)], 'mt#7a2f2a', n)
    if q: [_glass(k, x, .378, z) for x in (-.28, -.21, -.14, -.07, .0) for z in (.06, .14)]; [k.box(.06 + i * .058, .378, -.20, .06 + i * .058 + .05, .463, -.175, ('pl#e9e6dc', 'pl#b8281f', 'pl#2f5fa0', 'pl#e0c25a')[i], lm=0) for i in range(4)]
    with k.at(-.52, 0, .02): n = 12 if q else 6; k.lathe([(.12, 0), (.13, .02), (.135, .30), (.10, .33), (1e-3, .335)], 'pl#2f62a8', n); q and k.lathe([(.05, .33), (.05, .37), (1e-3, .372)], 'pl#e8e6de', 8)
def _glass(k, x, y, z):
    with k.at(x, y, z): k.lathe([(.031, 0), (.025, .092), (1e-3, .093)], 'gl#b4c9ca', 6)
@shape('parasol', 30, 90)
def parasol(k, q):
    """a big parasol on its foot, the cloth in two colours"""
    n = 8; r, y0, y1 = 1.25, 1.98, 2.42; k.cyl((0, 0, 0), (0, 2.46, 0), .019, 'me#c4c8ca', n=6 if q else 4, caps=False); k.lathe([(.21, 0), (.21, .07), (.05, .10), (.03, .22)], 'concrete', 10 if q else 5, sharp=(1,)); a = [2 * np.pi * i / n for i in range(n + 1)]; ring = lambda R, y, t: np.array([np.cos(t) * R, y, np.sin(t) * R])
    for i in range(n):
        c = 'acc' if i % 2 else 'mt#e9e5d8'; A, B = a[i], a[i + 1]; ym = y0 + (y1 - y0) * .62; p = [ring(r, y0, A), ring(r, y0, B), ring(r * .5, ym, B), ring(r * .5, ym, A), (0, y1, 0)]
        k.quad(p[1], p[0], p[3], p[2], c, lm=0); T = np.array([p[2], p[3], p[4]]); N = nrm(np.cross(T[1] - T[0], T[2] - T[0])); T, N = (T, N) if N[1] > 0 else (T[::-1], -N); k.add(T, [N] * 3, np.zeros((3, 2)), [[0, 1, 2]], c); q and k.quad(p[1] - [0, .16, 0], p[0] - [0, .16, 0], p[0], p[1], c, lm=0)
@shape('ptable', 18, 46)
def ptable(k, q):
    """a low table with what goes with a bowl of noodles"""
    k.box(-.33, .47, -.27, .33, .495, .27, 'me#c4c8ca', lm=0); [k.box(x - .012, 0, z - .012, x + .012, .47, z + .012, 'me#9a9fa2', lm=0, skip='yY') for x in (-.29, .29) for z in (-.23, .23)]
    if q:
        with k.at(.0, .495, .0): k.lathe([(.036, 0), (.040, .13)], 'pl#3f7a4f', 8); [bar(k, (np.cos(i) * .02, .05, np.sin(i) * .02), (np.cos(i) * .035, .235, np.sin(i) * .035), .004, 'mt#c9a878', 3) for i in range(6)]
        [_jar(k, x, z, c) for x, z, c in ((.09, .03, 'mt#a8281f'), (.09, -.06, 'mt#5a2f1c'), (-.09, .04, 'mt#d8d2b8'))]
        with k.at(-.17, .495, -.13): k.lathe([(.035, 0), (.082, .058), (.086, .062), (.070, .048), (1e-3, .046)], 'gl#e4e6e2', 12, sharp=(2,)); k.disc(.074, .050, 'mt#b98a4a', 12)
        k.box(.14, .495, .10, .26, .555, .20, 'pa#d9e0dc', lm=0)
def _jar(k, x, z, c):
    with k.at(x, .495, z): k.lathe([(.024, 0), (.024, .075), (.012, .095), (1e-3, .11)], c, 7)
def leaves(k, P, N, size, g, tint): plants.cards(k, np.array(P), np.array(N), size, 'fine', g, tint)
def pot(k, q, r, h, c): k.lathe([(r * .68, 0), (r, h * .90), (r * 1.10, h * .92), (r * 1.10, h), (r * .90, h), (r * .86, h * .88), (1e-3, h * .88)], c, 12 if q else 6, sharp=(1, 3, 4))
@shape('pot1', 20, 60)
def pot1(k, q): g = np.random.default_rng(1); pot(k, q, .17, .30, 'pl#a2573a'); n = 34 if q else 9; a = g.uniform(0, 6.28, n); e = g.uniform(.0, 1.4, n); r = .30 * g.uniform(.7, 1.05, n); D = np.stack([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)], 1); k.tube([(0, .26, 0), (.02, .55, .01), (0, .72, 0)], .016, 'bark', n=5 if q else 3); leaves(k, np.array([0, .74, 0]) + D * r[:, None], D, .34 if q else .62, g, '#b4cf90')
@shape('pot2', 20, 60)
def pot2(k, q):
    """an areca in a glazed pot"""
    g = np.random.default_rng(2); pot(k, q, .19, .36, 'gl#3f5f7a'); N = 9 if q else 5
    for i in range(N): a = i * 2.4 + g.uniform(-.2, .2); L = g.uniform(.8, 1.15); d = np.array([np.cos(a), 0, np.sin(a)]); s = np.array([-d[2], 0, d[0]]); t = np.linspace(0, 1, 4 if q else 3); C = [np.array([0, .32, 0]) + d * L * .62 * v ** 1.2 + [0, L * (1.25 * v - .62 * v * v), 0] for v in t]; W = [.03, .13, .12, .015] if q else [.04, .15, .02]; [k.quad(p - s * w, p + s * w, r + s * x, r - s * x, 'mt#5f8a3f' if i % 2 else 'mt#4f7a35', lm=0) for p, r, w, x in zip(C[:-1], C[1:], W[:-1], W[1:])]
@shape('pot3', 20, 60)
def pot3(k, q):
    """a bonsai fig in a square trough, clipped into cushions"""
    g = np.random.default_rng(3); k.box(-.27, 0, -.17, .27, .24, .17, 'concrete#cfc8ba', r=.015 if q else 0, lm=0, skip='y'); k.tube([(0, .22, 0), (.06, .42, .02), (-.03, .62, 0), (.03, .86, .01)], (.045, .036, .028, .016), 'bark', n=6 if q else 4)
    for x, y, z, r in ((.17, .56, .02, .15), (-.18, .70, .0, .16), (.04, .92, .0, .19)): n = 13 if q else 4; a = g.uniform(0, 6.28, n); D = np.stack([np.cos(a), g.uniform(.1, 1., n), np.sin(a)], 1); leaves(k, np.array([x, y, z]) + nrm(D) * [r, r * .55, r], D, .24 if q else .42, g, '#8fae6a')
@shape('herbs', 20, 50)
def herbs(k, q): g = np.random.default_rng(5); k.box(-.29, 0, -.20, .29, .27, .20, 'pa#dcdcd4', r=.02 if q else 0, lm=0, skip='yY'); k.box(-.27, .22, -.18, .27, .23, .18, 'mt#4a3a28', lm=0, skip='yxXzZ'); n = 22 if q else 6; P = np.stack([g.uniform(-.24, .24, n), g.uniform(.27, .38, n), g.uniform(-.15, .15, n)], 1); leaves(k, P, np.stack([g.normal(0, .5, n), np.ones(n), g.normal(0, .5, n)], 1), .24 if q else .40, g, '#a8d080')
@shape('sugar', 26, 70)
def sugar(k, q):
    """a sugar-cane press on wheels, its glass case, the canes against it"""
    k.box(-.52, .28, -.30, .52, .86, .30, 'me#c2c7c9', lm=0); k.box(-.52, .86, -.30, .52, 1.42, -.29, 'gl#b9cccc', lm=0); [k.box(x, .86, z, x + .025, 1.44, z + .025, 'me#aab0b2', lm=0) for x in (-.52, .495) for z in (-.30, .275)]; k.box(-.56, 1.42, -.34, .56, 1.47, .34, 'acc', lm=0); pic(k, (.50, .50, -.303), (-.50, .50, -.303), (-.50, .80, -.303), (.50, .80, -.303), 'mia'); [k.cyl((-.30, y, 0), (.22, y, 0), .055, 'me#9aa0a3', n=10 if q else 6) for y in (1.0, 1.13)]; k.box(-.36, .88, -.10, -.30, 1.25, .10, 'mt#2f6a3f', lm=0)
    [k.cyl((x - .02, .15, z), (x + .02, .15, z), .15, 'mt#1c1c1e', n=10 if q else 6) for x in (-.44, .44) for z in (-.22, .22)]; g = np.random.default_rng(8); [bar(k, (.62 + g.uniform(-.03, .05), .02, g.uniform(-.16, .16)), (.55 + g.uniform(-.02, .02), 1.85 + g.uniform(-.2, .15), g.uniform(-.14, .14)), .016, 'mt#8a7a4a' if i % 2 else 'mt#6f7a45', 5 if q else 3) for i in range(9 if q else 4)]
@shape('pump', 22, 60)
def pump(k, q):
    """tyres mended here: an old tyre with a board in it, the pump, a basin, a box of tools"""
    k.tube([(.29 * np.cos(v), .31 + .29 * np.sin(v), 0) for v in np.linspace(0, 2 * np.pi, 18 if q else 9, endpoint=False)], .045, 'mt#1b1b1d', n=6 if q else 4, closed=True, caps=False); pic(k, (.17, .14, -.05), (-.17, .14, -.05), (-.17, .48, -.05), (.17, .48, -.05), 'bom')
    with k.at(.62, 0, .05): bar(k, (0, 0, 0), (0, .52, 0), .024, 'mt#7a2a24', 7); bar(k, (0, .5, 0), (0, .70, 0), .009, 'me#b9bdbf', 5); bar(k, (-.14, .70, 0), (.14, .70, 0), .013, 'mt#1b1b1d', 5); k.box(-.11, 0, -.03, .11, .02, .03, 'mt#4a4c4e', lm=0)
    with k.at(-.62, 0, .0): k.lathe([(.13, 0), (.20, .13), (.21, .135), (.185, .12), (1e-3, .115)], 'pl#5a86b8', 14 if q else 7, sharp=(2,));
    k.box(-.24, 0, .24, .20, .17, .46, 'mt#5f6f58', lm=0)
@shape('barber', 26, 70)
def barber(k, q):
    """a barber's chair before a wall, his mirror hung on it, a shelf: whoever sits there looks to -z, at the wall"""
    k.cyl((0, 0, 0), (0, .06, 0), .24, 'me#9ea4a7', n=12 if q else 6); bar(k, (0, .06, 0), (0, .42, 0), .035, 'me#9ea4a7', 6); k.box(-.24, .42, -.24, .24, .50, .22, 'gl#6a2f2a', r=.02 if q else 0, lm=0)
    with k.at(0, .50, .20, rx=10): k.box(-.22, 0, 0, .22, .52, .06, 'gl#6a2f2a', r=.02 if q else 0, lm=0)
    [k.box(x - .02, .50, -.18, x + .02, .68, .18, 'me#9ea4a7', lm=0) for x in (-.26, .26)]; k.box(-.30, 1.02, -1.02, .30, 1.78, -1.0, 'pine#7a5236', lm=0); k.box(-.27, 1.05, -.999, .27, 1.75, -.995, 'gl#a9bcc2', lm=0); k.box(-.34, .92, -1.03, .34, .95, -.86, 'pine#8a6038', lm=0); q and [k.cyl((x, .95, -.94), (x, .95 + h, -.94), .02, c, n=6) for x, h, c in ((-.2, .12, 'pl#3f78b0'), (-.1, .09, 'pl#e6e2d6'), (.05, .14, 'pl#c8463a'), (.18, .10, 'gl#8fa9a0'))]
@shape('bulb', 60, 130)
def bulb(k, q): k.cyl((0, 1.86, 0), (0, 1.98, 0), .012, 'mt#1b1b1d', n=4, caps=False); ell(k, (0, 1.80, 0), (.045, .06, .045), 'glow', 8 if q else 5, 6 if q else 4)
@shape('bike', 26, 80)
def bike(k, q):
    """a bicycle on its stand with a tray of flowers behind the saddle, as they come in from the villages; it looks to -z"""
    B = 'me#5a6a74'; R = 'me#a9aeb1'
    with k.at(ry=90):
        for x in (-.53, .55): n = 16 if q else 9; k.tube([(x + .315 * np.cos(v), .335 + .315 * np.sin(v), 0) for v in np.linspace(0, 2 * np.pi, n, endpoint=False)], .017, 'mt#1a1a1c', n=5 if q else 3, closed=True, caps=False); q and [bar(k, (x - .30 * np.cos(v), .335 - .30 * np.sin(v), 0), (x + .30 * np.cos(v), .335 + .30 * np.sin(v), 0), .003, R, 3) for v in np.arange(5) * .628]
        A, S, T, H = (-.06, .29, 0), (-.20, .86, 0), (.36, .80, 0), (.41, .66, 0); [k.tube(p, .017, B, n=5 if q else 3, caps=False) for p in ([A, S], [S, T], [A, H], [T, H], [(-.18, .80, 0), (-.53, .335, 0)], [A, (-.53, .335, 0)], [H, (.47, .56, 0), (.55, .335, 0)], [T, (.33, .99, 0)])]; k.tube([(.18, .97, -.27), (.32, .99, -.12), (.32, .99, .12), (.18, .97, .27)], .012, R, n=5 if q else 3); ell(k, (-.25, .90, 0), (.14, .035, .075), 'mt#2a1c16', 9 if q else 5, 5 if q else 3); bar(k, (-.10, .29, .05), (-.16, .02, .22), .012, R, 4)
        k.box(-.88, .70, -.14, -.36, .72, .14, R, lm=0); g = np.random.default_rng(3)
        with k.at(-.66, .72, 0): k.lathe([(.30, 0), (.40, .10), (.41, .105), (.385, .10), (1e-3, .06)], 'mt#b7925a', 18 if q else 8, sharp=(1, 2))
        for i in range(13 if q else 6):
            a = g.uniform(0, 6.283); r = .29 * g.random() ** .5; c = g.choice(['d9688a', 'f0b8c8', 'f3f0e6', 'e8c23a', 'c8324a']); d = nrm(np.array([np.cos(a) * r * 2.2, 1, np.sin(a) * r * 2.2])); b = np.array([-.66 + np.cos(a) * r * .6, .76, np.sin(a) * r * .6]); L = g.uniform(.26, .36); k.cyl(b, b + d * L * .8, .018, 'mt#4f7a3a', r1=.055, n=6 if q else 4, caps=False)
            for j in range(4 if q else 1): p = b + d * L * g.uniform(.85, 1.05) + g.normal(0, .034 if q else 0, 3); s = 1 if q else 2.4; ell(k, tuple(p), (.028 * s, .024 * s, .028 * s), 'mt#' + c, 5, 3)
def mound(k, c, r, mat, g, n, m):
    """a bush clipped flat: an upright box with round edges, its face uneven; its picture of leaves turned over at every quarter"""
    A = np.linspace(0, 2 * np.pi, n + 1); E = np.linspace(0, np.pi / 2, m + 1); se = lambda v, e: np.sign(v) * np.abs(v) ** e; o = g.uniform(.90, 1.08, (n + 1, m + 1)); o[-1] = o[0]; o[:, -1] = o[0, -1]
    P = np.array([[(c[0] + r[0] * se(np.cos(a), .62) * np.cos(e) ** .42 * o[i, j], c[1] + r[1] * np.sin(e) ** .62 * (.5 + .5 * o[i, j]), c[2] + r[2] * se(np.sin(a), .62) * np.cos(e) ** .42 * o[i, j]) for j, e in enumerate(E)] for i, a in enumerate(A)]); N = nrm(np.array([[(np.cos(a) * np.cos(e), np.sin(e) + .15, np.sin(a) * np.cos(e)) for e in E] for a in A]))
    U = np.array([[(1 - abs((a / (np.pi / 2)) % 2 - 1), .04 + .92 * j / m) for j in range(m + 1)] for a in A]); q = lambda i, j: i * (m + 1) + j; k.add(P.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2).clip(.01, .99), [t for i in range(n) for j in range(m) for t in ((q(i, j), q(i, j + 1), q(i + 1, j + 1)), (q(i, j), q(i + 1, j + 1), q(i + 1, j)))], mat)
def shrubs(seed, C):
    """two metres of a planted belt (Kim Mã 2017): low bushes close side by side, each sort in a stretch of its own, clipped flat once and grown out since; C: g yellow-green, r dark red, one letter a bush"""
    def f(k, q):
        g = np.random.default_rng(seed); n = len(C); x = np.linspace(-1, 1, n + 1)
        for i, c in enumerate(C):
            m, w = (x[i] + x[i + 1]) / 2 + g.uniform(-.04, .04), 1 / n + .11; h, d = g.uniform(.34, .50), g.uniform(.34, .44); z = g.uniform(-.04, .04); mound(k, (m, 0, z), (w, h, d), 'pic:leaf' + ('y' if c == 'g' else 'r'), g, 12 if q else 6, 4 if q else 2)
            if q: a = g.uniform(0, 6.283, 16); e = g.uniform(.5, 1.2, 16); D = np.stack([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)], 1); plants.cards(k, np.array([m, 0, z]) + D * [w * .95, h * 1.02, d * .95], nrm(D + [0, .5, 0]), .15, 'fine', g, '#dfe58c' if c == 'g' else '#a8584c')
    f.__doc__ = shrubs.__doc__; return f
SHAPES['shrub1'] = (shrubs(41, 'gggr'), 18., 170.); SHAPES['shrub2'] = (shrubs(47, 'gggg'), 18., 170.); SHAPES['shrub3'] = (shrubs(53, 'rrg'), 18., 170.)
@shape('bed', 18, 170)
def bed(k, q):
    """two metres of a row in a bed of dark red leaves (Liễu Giai, Văn Cao): planted so close that the rows stand into each other, clipped at the knee, never quite level"""
    g = np.random.default_rng(61); S = np.array([(-.52, 0), (-.54, .17), (-.43, .31), (-.16, .37), (.16, .37), (.43, .31), (.54, .17), (.52, 0)] if q else [(-.52, 0), (-.46, .30), (.46, .30), (.52, 0)]); X = np.linspace(-1, 1, 11 if q else 3); m = len(S); a = 2 * np.pi * (X[:, None] * np.array([1., 2., 3.]) / 2) + np.array([.4, 2., 4.]); b = np.arange(m)[:, None] * np.array([.9, 1.7, 2.6])
    W_ = np.array([[(np.sin(a[i] + b[c]) * [.030, .030, .022]).sum() for c in range(m)] for i in range(len(X))]) if q else np.zeros((len(X), m)); P = np.array([[(x, max(0., S[c, 1] * (1 + 1.6 * W_[i, c])), S[c, 0] * (1 + .6 * W_[i, c])) for c in range(m)] for i, x in enumerate(X)]); P[:, 0, 1] = P[:, -1, 1] = 0.
    o = nrm(np.gradient(S, axis=0)[:, ::-1] * [-1, 1]); N = nrm(np.broadcast_to(np.stack([0 * o[:, 0], o[:, 1] + .35, o[:, 0]], 1), (len(X), m, 3))); uv = np.array([[(.5 + x * .48, .04 + .92 * c / (m - 1)) for c in range(m)] for x in X]); k.add(P.reshape(-1, 3), N.reshape(-1, 3), uv.reshape(-1, 2), [t for i in range(len(X) - 1) for c in range(m - 1) for z in [i * m + c] for t in ((z + m, z, z + 1), (z + m, z + 1, z + m + 1))], 'pic:leafr#e6b4ae')
    [k.add(np.c_[np.full(m, x), S[:, 1], S[:, 0]], np.tile((x, 0, 0), (m, 1)), np.c_[S[:, 0] + .5, S[:, 1] * 2].clip(.02, .98), [(0, c, c + 1) for c in range(1, m - 1)], 'pic:leafr#e6b4ae', flip=x < 0) for x in (-1, 1)]
    if q: n = 64; z = g.uniform(-.50, .50, n); y = np.interp(abs(z), [0, .16, .43, .54], [.38, .37, .31, .18]); plants.cards(k, np.stack([g.uniform(-1, 1, n), y + g.uniform(-.02, .05, n), z], 1), np.stack([g.normal(0, .35, n), np.ones(n), z * 1.6], 1), .17, 'fine', g, '#ff8f84')
TINTED = {'hedgey'}                                                                  # (shapes whose pictures wear their paint; all others show a picture as it is)
@shape('hedgey', 18, 240)
def hedgey(k, q):
    """two metres of the hedge of yellow leaves between Kim Mã's roadways at Vạn Bảo, clipped square, knee-high and a stride wide (11/10/2014)"""
    g = np.random.default_rng(71); S = np.array([(-.46, 0), (-.49, .20), (-.46, .37), (-.34, .45), (0, .465), (.34, .45), (.46, .37), (.49, .20), (.46, 0)] if q else [(-.46, 0), (-.46, .42), (.46, .42), (.46, 0)]); X = np.linspace(-1, 1, 9 if q else 3); m = len(S); W_ = g.normal(0, .020, (len(X), m)) if q else np.zeros((len(X), m)); W_[-1] = W_[0]
    P = np.array([[(x, max(0., S[c, 1] * (1 + 1.2 * W_[i, c])), S[c, 0] * (1 + .5 * W_[i, c])) for c in range(m)] for i, x in enumerate(X)]); P[:, 0, 1] = P[:, -1, 1] = 0.; o = nrm(np.gradient(S, axis=0)[:, ::-1] * [-1, 1]); N = nrm(np.broadcast_to(np.stack([0 * o[:, 0], o[:, 1] + .2, o[:, 0]], 1), (len(X), m, 3))); uv = np.array([[(.5 + x * .48, .04 + .92 * c / (m - 1)) for c in range(m)] for x in X])
    k.add(P.reshape(-1, 3), N.reshape(-1, 3), uv.reshape(-1, 2), [t for i in range(len(X) - 1) for c in range(m - 1) for z in [i * m + c] for t in ((z + m, z, z + 1), (z + m, z + 1, z + m + 1))], 'pic:leafy#c9b98f')
    [k.add(np.c_[np.full(m, x), S[:, 1], S[:, 0]], np.tile((x, 0, 0), (m, 1)), np.c_[S[:, 0] + .5, S[:, 1] * 2].clip(.02, .98), [(0, c, c + 1) for c in range(1, m - 1)], 'pic:leafy#c9b98f', flip=x < 0) for x in (-1, 1)]
    if q: n = 58; z = g.uniform(-.46, .46, n); plants.cards(k, np.stack([g.uniform(-1, 1, n), np.interp(abs(z), [0, .34, .48], [.465, .45, .34]) + g.uniform(-.03, .03, n), z], 1), np.stack([g.normal(0, .35, n), np.ones(n), z * 1.2], 1), .15, 'fine', g, '#a39e3c')
@shape('bedg', 18, 170)
def bedg(k, q):
    """the same bed's rows of green between the red ones, red flowers standing over them (his picture of 8/2010)"""
    g = np.random.default_rng(67); S = np.array([(-.52, 0), (-.53, .16), (-.43, .29), (-.16, .34), (.16, .34), (.43, .29), (.53, .16), (.52, 0)] if q else [(-.52, 0), (-.46, .28), (.46, .28), (.52, 0)]); X = np.linspace(-1, 1, 11 if q else 3); m = len(S); W_ = g.normal(0, .035, (len(X), m)) if q else np.zeros((len(X), m)); W_[-1] = W_[0]
    P = np.array([[(x, max(0., S[c, 1] * (1 + 1.4 * W_[i, c])), S[c, 0] * (1 + .5 * W_[i, c])) for c in range(m)] for i, x in enumerate(X)]); P[:, 0, 1] = P[:, -1, 1] = 0.; o = nrm(np.gradient(S, axis=0)[:, ::-1] * [-1, 1]); N = nrm(np.broadcast_to(np.stack([0 * o[:, 0], o[:, 1] + .35, o[:, 0]], 1), (len(X), m, 3))); uv = np.array([[(.5 + x * .48, .04 + .92 * c / (m - 1)) for c in range(m)] for x in X])
    k.add(P.reshape(-1, 3), N.reshape(-1, 3), uv.reshape(-1, 2), [t for i in range(len(X) - 1) for c in range(m - 1) for z in [i * m + c] for t in ((z + m, z, z + 1), (z + m, z + 1, z + m + 1))], 'pic:carpet#c9dcae')
    if q: n = 40; z = g.uniform(-.48, .48, n); plants.cards(k, np.stack([g.uniform(-1, 1, n), .33 + g.uniform(-.03, .04, n), z], 1), np.stack([g.normal(0, .35, n), np.ones(n), z * 1.4], 1), .17, 'fine', g, '#b4d08a'); n = 34; x, z = g.uniform(-1, 1, n), g.uniform(-.46, .46, n); [k.cyl((a, .34, b), (a + g.normal(0, .01), .34 + h, b), .012, 'pl#b5322c', r1=.004, n=4, caps=False) for a, b, h in zip(x, z, g.uniform(.05, .12, n))]
def leafed(k, R, Y, n, mat, flip=False, wave=None):
    """a surface turned round the middle, of leaves: through the rings (radius, height), n pieces round; the picture of leaves is a metre wide on it and turned over at every piece"""
    a = np.arange(n + 1) / n * 2 * np.pi; R, Y = np.asarray(R, float), np.asarray(Y, float); s = np.r_[0, np.cumsum(np.hypot(np.diff(R), np.diff(Y)))]; d = nrm(np.stack([np.gradient(Y), -np.gradient(R)], 1)); d = -d if flip else d
    for j in range(len(R) - 1):
        P, N, U, T = [], [], [], []
        for i in range(n):
            v = len(P); u = (0., 1.) if i % 2 else (1., 0.)
            for e in (0, 1):
                for c in (0, 1): w = wave[(i + e) % n, j + c] if wave is not None else 0.; r = max(0., R[j + c] + d[j + c][0] * w); y = Y[j + c] + d[j + c][1] * w; b = a[i + e]; P.append((r * np.cos(b), y, r * np.sin(b))); N.append((d[j + c][0] * np.cos(b), d[j + c][1], d[j + c][0] * np.sin(b))); q0 = 1 - abs((s[j + c]) % 2 - 1); U.append((.5 + (u[e] - .5) * min(1., 2 * np.pi * max(R[j], R[j + 1]) / n) * .96, .02 + .96 * q0))
            T += [(v, v + 1, v + 3), (v, v + 3, v + 2)] if not flip else [(v, v + 3, v + 1), (v, v + 2, v + 3)]
        P, N, T = np.array(P), np.array(N), np.array(T); g_ = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T = np.where(((g_ * N[T[:, 0]]).sum(1) < 0)[:, None], T[:, ::-1], T); k.add(P, N, np.array(U), T, mat)
def spread(k, R, prof, step, mat, g=None, s=0.):
    """leaves laid over a round from above, a metre of them to a metre: a net of squares, its rim drawn in to the circle R; prof(radius): how high they stand there"""
    m = int(np.ceil(R / step)); u = np.arange(-m, m + 1) * step; X, Z = np.meshgrid(u, u, indexing='ij'); r = np.hypot(X, Z); c = np.minimum(1, R / np.maximum(r, 1e-6)); X, Z = X * c, Z * c; r = np.minimum(r, R); Y = prof(r) + (g.normal(0, s, r.shape) * (r < R - .01) if g is not None else 0); P = np.stack([X, Y, Z], -1); e = .01; N = np.stack([-(prof(r + e) - prof(r - e)) / (2 * e) * X / np.maximum(r, 1e-6), np.ones_like(r), -(prof(r + e) - prof(r - e)) / (2 * e) * Z / np.maximum(r, 1e-6)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    p_, n_, u_, T = [], [], [], []
    for i in range(2 * m):
        for j in range(2 * m):
            Q = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; c4 = np.array([P[q] for q in Q]); a = .5 * (np.cross(c4[1] - c4[0], c4[2] - c4[0])[1] + np.cross(c4[2] - c4[0], c4[3] - c4[0])[1])
            if abs(a) < .02 * step * step: continue
            v = len(p_); p_ += list(c4); n_ += [N[q] for q in Q]; u_ += [(.02 + .96 * (a_ % 2), .02 + .96 * (b_ % 2)) for a_, b_ in Q]; T += [(v, v + 1, v + 2), (v, v + 2, v + 3)]
    k.add(np.array(p_), np.array(n_), np.array(u_), T, mat)
def round_(k, q, R, high, mid, side, top, g, wild=0.):
    """a round of clipped bushes in the green of Liễu Giai, R out to its edge: a low hedge round it, inside a step the bushes themselves, upright at their side, their top drawn up to the middle"""
    n = 28 if q else 14; w = lambda m, s: g.normal(0, s, (n, m)) if q else None; leafed(k, [R, R + .02, R - .04, R - .34, R - .38, R - .36], [0, .24, .31, .31, .24, 0], n, side, wave=w(6, .010)); r = R - .52
    Q = np.r_[r, r + .02, r - .10, np.linspace(r - .75, 0, 5 if q else 3)]; Y = np.r_[0, high - .12, high, high + (mid - high) * np.sin(np.linspace(.22, 1, 5 if q else 3) * np.pi / 2)]; W_ = w(len(Q), .012 + .05 * wild); leafed(k, Q[:3], Y[:3], n, side, wave=None if W_ is None else W_[:, :3]); spread(k, r - .10, lambda z: np.interp(z, Q[2:][::-1], Y[2:][::-1]), 1. if q else 2., top, g if q else None, .012 + .05 * wild)
    if q:
        def along(m, r0, y, out, up, size, tint): a = (np.arange(m) + g.random(m)) / m * 2 * np.pi; plants.cards(k, np.stack([np.cos(a) * r0, y + g.uniform(-.03, .03, m), np.sin(a) * r0], 1), np.stack([np.cos(a) * out, np.full(m, up), np.sin(a) * out], 1), size, 'fine', g, tint)
        along(60, R - .02, .29, 1., .8, .20, '#a9bf86'); along(70, r - .04, high - .02, .8, 1., .24, '#b5cc8c'); m = int(70 + 110 * wild); a, z = g.uniform(0, 6.283, m), (r - .3) * np.sqrt(g.random(m)); plants.cards(k, np.stack([np.cos(a) * z, np.interp(z, Q[::-1], Y[::-1]) + .015 + .05 * wild * g.random(m), np.sin(a) * z], 1), np.stack([g.normal(0, .3, m), np.ones(m), g.normal(0, .3, m)], 1), .24 + .08 * wild, 'fine', g, '#bdd38f')
@shape('dome', 40, 260)
def dome(k, q): """one of the green rounds of Liễu Giai as his picture of 11/2013 has them: 8.4 m across, clipped smooth"""; round_(k, q, 4.2, .62, 1.02, 'pic:carpet#a9c088', 'pic:carpet#dfeeb0', np.random.default_rng(71))
@shape('thicket', 40, 260)
def thicket(k, q): """the same round as the street's pictures of 4/2017 have it: dark broad leaves, let grow"""; round_(k, q, 4.2, .78, .98, 'pic:carpet#8fa679', 'pic:carpet#a8bf8a', np.random.default_rng(73), 1.)
@shape('skirt', 16, 60)
def skirt(k, q):
    """what is planted round the foot of a royal palm: broad yellow-green leaves, a hand high"""
    g = np.random.default_rng(79); n = 46 if q else 14; a = np.arange(n) / n * 2 * np.pi * (3 if q else 1) + g.uniform(-.2, .2, n); r = g.uniform(.30, .56, n); plants.cards(k, np.stack([np.cos(a) * r, .10 + g.uniform(-.03, .06, n), np.sin(a) * r], 1), np.stack([np.cos(a), np.full(n, .7), np.sin(a)], 1), .26 if q else .42, 'fine', g, '#dfe88e')
BRICK = ('concrete#a87a68', 'concrete#9a6b5b', 'concrete#b58a76', 'concrete#8f6a5e')
def soil(k, X, Z, y):
    """earth trodden hard, inside these corners"""
    X, Z = np.asarray(X, float), np.asarray(Z, float); m = max(np.abs(X).max(), np.abs(Z).max()); n = len(X); k.add(np.c_[np.r_[X, 0], np.full(n + 1, y), np.r_[Z, 0]], np.tile((0, 1., 0), (n + 1, 1)), np.c_[np.r_[X, 0], np.r_[Z, 0]] / m * .49 + .5, [((i + 1) % n, i, n) for i in range(n)], 'pic:earth')
@shape('pitr', 24, 90)
def pitr(k, q):
    """where a tree stands on Kim Mã's upper walk (4/2017): a round of earth in a ring of bricks set on end, their ends to the middle, 1.6 m across"""
    g = np.random.default_rng(83); n = 30 if q else 10; a = np.arange(n + 1) / n * 2 * np.pi; r0, r1 = .60, .80; e = .012 if q else 0
    for i in range(n):
        h = .035 + (g.uniform(-.012, .016) if q else 0); c, d = a[i] + e, a[i + 1] - e; p = lambda r, b, y: (r * np.cos(b), y, r * np.sin(b)); m = BRICK[int(g.integers(4))]; k.quad(p(r0, d, h), p(r1, d, h), p(r1, c, h), p(r0, c, h), m, lm=0)
        q and [k.quad(*Q, m, lm=0) for Q in ((p(r1, c, 0), p(r1, c, h), p(r1, d, h), p(r1, d, 0)), (p(r0, d, 0), p(r0, d, h), p(r0, c, h), p(r0, c, 0)))]
    b = np.arange(16) / 16 * 2 * np.pi; soil(k, np.cos(b) * .61, np.sin(b) * .61, .014)
@shape('pitb', 24, 90)
def pitb(k, q):
    """where a tree stands on Vạn Bảo and on Đội Cấn (4/2017, laid out flat): a rectangle of earth, bricks laid flat round it with their ends to the tree, here and there one gone or trodden down"""
    g = np.random.default_rng(89); X, Z, L = .56, .46, .21
    for z, l, turn in ((Z, X, 0), (-Z, X, 0), (X, Z, 1), (-X, Z, 1)):
        n = round(2 * (l + (0 if turn else L)) / .108) if q else 2; l = l + (0 if turn else L); s = 1 if z > 0 else -1
        for i in range(n):
            if q and g.random() < .07: continue
            c, w = -l + 2 * l * (i + .5) / n, l / n - (.006 if q else 0); h = .026 + (g.uniform(-.016, .018) if q else 0); a, b = sorted((z + s * .004, z + s * (L + (g.uniform(-.02, .02) if q else 0)))); k.box(*((a, 0, c - w, b, h, c + w) if turn else (c - w, 0, a, c + w, h, b)), BRICK[int(g.integers(4))], lm=0, skip='y')
    soil(k, [-X, X, X, -X], [Z, Z, -Z, -Z], .010)
@shape('pitq', 24, 70)
def pitq(k, q):
    """where one stands on Liễu Giai (4 and 6/2017): a square left out of the tiles, 1.3 m, bare earth level with them"""
    a, b = .65, .61; [k.quad(*Q, 'concrete#8d877d', lm=0) for Q in (((-a, .012, a), (a, .012, a), (b, .012, b), (-b, .012, b)), ((a, .012, a), (a, .012, -a), (b, .012, -b), (b, .012, b)), ((a, .012, -a), (-a, .012, -a), (-b, .012, -b), (b, .012, -b)), ((-a, .012, -a), (-a, .012, a), (-b, .012, b), (-b, .012, -b)))]; soil(k, [-b, b, b, -b], [b, b, -b, -b], .010)
@shape('pitc', 24, 90)
def pitc(k, q):
    """on Vạn Phúc (4/2017): a ring of concrete a hand's breadth thick, 1.15 m across, red earth in it"""
    n = 20 if q else 9; a = np.arange(n) / n * 2 * np.pi; k.lathe([(.575, 0), (.575, .035), (.565, .045), (.505, .045), (.495, .010)], 'concrete#b4afa4', n, sharp=(1, 2, 3)); soil(k, np.cos(a) * .50, np.sin(a) * .50, .014)
@shape('pitg', 30, 110)
def pitg(k, q):
    """where the old sấu stand on Phan Đình Phùng (1/2017, 6/2022): a long bed of trodden earth, heaped a little toward the trunk, a single row of bricks laid end to end round it, sunk and shifted by the roots, some gone. 2.4 m along the kerb, 1.44 m deep"""
    g = np.random.default_rng(97); X, Z, w = 1.2, .72, .105
    for z, l, turn in ((Z, X, 0), (-Z, X, 0), (X, Z - w, 1), (-X, Z - w, 1)):
        n = round(2 * l / .215) if q else 1; s = 1 if z > 0 else -1
        for i in range(n):
            if q and g.random() < .10: continue
            c, h = -l + 2 * l * (i + .5) / n, .030 + (g.uniform(-.020, .022) if q else 0); d = l / n - (.004 if q else 0); o = g.uniform(-.012, .012) if q else 0; a, b = sorted((z + o, z + o - s * w)); k.box(*((a, 0, c - d, b, h, c + d) if turn else (c - d, 0, a, c + d, h, b)), BRICK[int(g.integers(4))], lm=0, skip='y')
    if not q: soil(k, [-X + w, X - w, X - w, -X + w], [Z - w, Z - w, -Z + w, -Z + w], .012); return
    n = 14; a = np.arange(n) / n * 2 * np.pi; rim = np.stack([np.clip(np.cos(a) * 1.45, -1, 1) * (X - w), np.clip(np.sin(a) * 1.45, -1, 1) * (Z - w)], 1); P = [(0, .085, 0)]; [P.append((x * f, y + (g.uniform(-.008, .012) if f < 1 else 0), z * f)) for f, y in ((.5, .058), (1., .008)) for x, z in rim]; P = np.array(P)
    k.add(P, np.tile((0, 1., 0), (len(P), 1)), np.c_[P[:, 0], P[:, 2]] / 1.2 * .49 + .5, [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)] + [t for i in range(n) for j in [(i + 1) % n] for t in ((1 + i, 1 + j, 1 + n + j), (1 + i, 1 + n + j, 1 + n + i))], 'pic:earth')
def pigeon(k, q, body, neck, pose=0):
    """a pigeon on the pavement, 30 cm from beak to tail, looking along +z; pose 1: it pecks"""
    n, m = (9, 6) if q else (5, 4); up = .115; hx = (.018, .205, .098) if not pose else (.0, .050, .150); ne = (0, .150, .062) if not pose else (0, .105, .085); legs = 'mt#a8574c'
    limb(k, [(0, up + .010, -.085), (0, up + .012, -.02), (0, up + .022, .045), ne], [.026, .056, .058, .036], body, n); limb(k, [ne, tuple((np.array(ne) + hx) / 2), hx], [.036, .025, .020], neck, n); ell(k, (hx[0], hx[1] + .008, hx[2] + .008), (.019, .020, .024), body, n, m)
    b = np.array([hx[0], hx[1] + .004, hx[2] + .028]); d = np.array([.012, -.004, .022]) if not pose else np.array([0, -.026, .012]); k.tube([tuple(b), tuple(b + d)], .0045, 'mt#4a4744', n=4 if q else 3)
    k.quad((-.030, up + .012, -.085), (.030, up + .012, -.085), (.036, up - .020, -.190), (-.036, up - .020, -.190), body, lm=0); k.quad((-.036, up - .022, -.190), (.036, up - .022, -.190), (.030, up - .006, -.085), (-.030, up - .006, -.085), body, lm=0)
    for s in (-1, 1): k.tube([(s * .020, up - .035, 0), (s * .021, .004, .006 * s)], .0045, legs, n=4 if q else 3, caps=False); q and k.box(s * .021 - .009, 0, -.012, s * .021 + .009, .005, .030, legs, lm=0, skip='y')
@shape('dove1', 12, 44)
def dove1(k, q): """one of the pigeons he photographed at the corner of Vạn Bảo and Kim Mã (24/11 and 1/12/2010): slate grey, standing"""; pigeon(k, q, 'mt#5d6168', 'mt#33403f')
@shape('dove2', 12, 44)
def dove2(k, q): """another, darker, pecking"""; pigeon(k, q, 'mt#3c3a3d', 'mt#2b3034', 1)
@shape('dove3', 12, 44)
def dove3(k, q): """the white one"""; pigeon(k, q, 'mt#e6e4de', 'mt#eceae5')
@shape('tuft', 22, 60)
def tuft(k, q):
    """the grass that is left standing close round the foot of a tree on a lawn, where no mower gets (his pictures of 23/11/2010)"""
    g = np.random.default_rng(31); n = 110 if q else 26; w = 1 if q else 2.1
    for i in range(n):
        a = (i + g.uniform(-.4, .4)) / n * 2 * np.pi; r = g.uniform(.38, .64); o = np.array([np.cos(a), 0, np.sin(a)]); b = o * r; s = a + g.uniform(-1.3, 1.3); p = np.array([-np.sin(s), 0, np.cos(s)]) * g.uniform(.006, .011) * w; h = g.uniform(.09, .24) * (1.15 - .8 * abs(r - .48) / .16 * .5); tip = b + o * g.uniform(-.02, .10) + np.array([g.normal(0, .03), h, g.normal(0, .03)]); c = ('mt#5f7a38', 'mt#75893f', 'mt#8a9350', 'mt#4f6b30')[int(g.integers(4))]
        k.quad(tuple(b - p), tuple(b + p), tuple(tip + p * .12), tuple(tip - p * .12), c, lm=0)
@shape('kerb2', 24, 260)
def kerb2(k, q):
    """two metres of a divider's kerbstones painted red and white, metre by metre"""
    q and k.box(-1, 0, -.128, 1, .245, .128, 'concrete#9c978c', lm=0, skip='yYxX')
    for x, c in ((-1, 'mt#a63c33'), (0, 'mt#d8d4c8')): k.box(x + (.010 if q else 0), 0, -.14, x + 1 - (.010 if q else 0), .26, .14, c, r=.018 if q else 0, lm=0, skip='y')
@shape('trans', 34, 260)
def trans(k, q):
    """a transformer hung between two poles over the pavement, as in every quarter: its steel floor and rail three metres up, the grey tank with its ribs, the bars with their insulators above, a box for the meters on one pole; the poles 2.6 m apart along x"""
    P, G, S = 'concrete#a9a49a', 'mt#8d9690', 'me#8c8f8d'; w = 1.3; n = 9 if q else 5
    for s in (-1, 1): k.cyl((s * w, 0, 0), (s * w, 10.2, 0), .17, P, r1=.10, n=n, caps=False)
    for z in (-.62, .62): k.box(-w - .30, 2.98, z - .05, w + .30, 3.10, z + .05, S, lm=0)
    k.box(-w - .1, 3.10, -.60, w + .1, 3.13, .60, 'mt#6f7672', lm=0); k.box(-.62, 3.13, -.34, .62, 4.12, .34, G, r=.03 if q else 0, lm=0); k.box(-.66, 4.12, -.38, .66, 4.17, .38, G, lm=0)
    if q:
        for s in (-1, 1): [k.box(x - .016, 3.26, s * .34, x + .016, 4.02, s * .50, G, lm=0) for x in np.arange(-.52, .53, .13)]
        k.cyl((-.52, 4.42, -.18), (.30, 4.42, -.18), .12, G, n=9); [k.cyl((x, 4.17, -.18), (x, 4.34, -.18), .03, G, n=5, caps=False) for x in (-.4, .2)]
        for x in (-.42, 0, .42): k.lathe([(.055, 4.17), (.075, 4.22), (.04, 4.27), (.07, 4.33), (.035, 4.38), (.012, 4.52)], 'pl#6a3f30', 7) if 0 else [k.cyl((x, 4.17 + j * .09, .14), (x, 4.23 + j * .09, .14), .062 - j * .008, 'pl#6a3f30', n=7) for j in range(4)]
        for z in (-.60, .60):
            for y in (3.55, 3.98): k.box(-w, y, z - .012, w, y + .026, z + .012, S, lm=0, skip='xX')
            for x in np.arange(-w + .1, w, .24): k.box(x - .009, 3.12, z - .009, x + .009, 3.98, z + .009, S, lm=0, skip='yY')
    for y, L in ((6.3, 1.75), (8.1, 1.75), (9.5, 1.75)):
        for z in ((-.13, .13) if q else (0,)): k.box(-L, y - .045, z - .035, L, y + .045, z + .035, S, lm=0)
        for x in (-1.55, -.02, 1.55): [k.cyl((x, y + .05 + j * .10, 0), (x, y + .12 + j * .10, 0), .075, 'pl#7a4a38', n=7 if q else 4) for j in range(3 if q else 1)]
    for x, X in ((-.9, -.42), (0, 0), (.9, .42)):
        q and bar(k, (x, 6.34, .10), (x + .02, 5.62, .34), .045, 'pl#8c5140', 6); bar(k, (x, 8.2, 0), (x, 6.3, .12), .012, 'pl#1c1c1e', 3); bar(k, (x + .02, 5.62, .34), (X, 4.5, .14), .012, 'pl#1c1c1e', 3)
    k.box(w - .30, 1.15, -.50, w + .30, 2.10, -.16, 'pl#a9aeac', lm=0); q and k.box(w - .33, 2.10, -.54, w + .33, 2.15, -.12, 'pl#8f9593', lm=0); bar(k, (w + .1, 2.1, -.2), (.45, 3.5, -.30), .035, 'pl#1c1c1e', 5 if q else 3)
@shape('noentry', 40, 180)
def noentry(k, q):
    """at the end of a low divider: a post in red and white, the round sign that forbids to go in, and under it the blue one whose arrow says which side to pass"""
    n = 8 if q else 4; Y = np.linspace(0, 2.9, 9); [k.cyl((0, a, 0), (0, b, 0), .042, 'pl#c4342e' if i % 2 else 'pl#e6e4de', n=n, caps=False) for i, (a, b) in enumerate(zip(Y[:-1], Y[1:]))]
    def disc(y, r, c, z):
        with k.at(0, y, z, rx=-90): k.disc(r, 0, c, 20 if q else 9)
    disc(2.55, .30, 'pl#b9241f', -.055); k.box(-.21, 2.50, -.062, .21, 2.60, -.058, 'pl#efeeea', lm=0, skip='Z'); disc(1.90, .30, 'pl#1a4a9c', -.055); u = np.array([.707, -.707]); v = np.array([.707, .707]); W_ = 'pl#efeeea'
    Q = lambda L: [k.quad(*[(-p[0], 1.90 + p[1], -.060) for p in q_], W_, lm=0) for q_ in L]; a, b = -u * .19, u * .05; Q([[a + v * .032, a - v * .032, b - v * .032, b + v * .032], [u * .20, b - v * .10, b - v * .001, b + v * .10]]); [k.cyl((0, y, -.053), (0, y, -.04), .30, 'pl#8d9296', n=12) for y in ((2.55, 1.90) if q else ())]
def pierced(k, q, x0, x1, top, holes, d, mat, sole=None, trim=None):
    """a wall that stands free, d thick, with round-headed openings through it (from, to, where the arch springs, how much it rises); top: its height, or a function of x. Its front looks to -z"""
    up = top if callable(top) else (lambda x: top); n = 9 if q else 4; arch = lambda x, h: h[2] + h[3] * math.sqrt(max(0., 1 - ((2 * x - h[0] - h[1]) / (h[1] - h[0])) ** 2)); X = sorted({x0, x1, *[x for h in holes for x in h[0] + (h[1] - h[0]) * (.5 - .5 * np.cos(np.linspace(0, np.pi, n)))], *(np.linspace(x0, x1, 9) if callable(top) else ())})
    for a, b in zip(X, X[1:]):
        if b - a < 1e-6: continue
        h = next((h for h in holes if h[0] - 1e-6 <= a and b <= h[1] + 1e-6), None); y0, y1 = (arch(a, h), arch(b, h)) if h else (0., 0.); w_ = lambda x, y: ((h[0] + h[1]) / 2 + (x - (h[0] + h[1]) / 2) * (1 + .26 / (h[1] - h[0])), y + .11 * (y > h[2])) if h and trim and q else (x, y)      # (over an arch with a moulding the wall begins at the moulding's outer edge: a corner hidden behind it would get no light, and all the wall above it would be black)
        f_ = lambda z, s: k.quad(*[(x, y, z) for x, y in (((*w_(b, y1),), (*w_(a, y0),), (a, up(a)), (b, up(b))) if s < 0 else ((*w_(a, y0),), (*w_(b, y1),), (b, up(b)), (a, up(a))))], mat); f_(-d / 2, -1); f_(d / 2, 1)
        if h: k.quad((a, y0, d / 2), (a, y0, -d / 2), (b, y1, -d / 2), (b, y1, d / 2), mat)
        k.quad((a, up(a), d / 2), (b, up(b), d / 2), (b, up(b), -d / 2), (a, up(a), -d / 2), sole or mat)
        if h and trim and q: o = lambda x, g=.13: (h[0] + h[1]) / 2 + (x - (h[0] + h[1]) / 2) * (1 + 2 * g / (h[1] - h[0])); [k.quad((o(b), y1 + .11 * (y1 > h[2]), z), (b, y1, z), (a, y0, z), (o(a), y0 + .11 * (y0 > h[2]), z), trim, lm=0) for z in (-d / 2 - .012,)]
    for h in holes: k.quad((h[0], 0, d / 2), (h[0], 0, -d / 2), (h[0], h[2], -d / 2), (h[0], h[2], d / 2), mat); k.quad((h[1], 0, -d / 2), (h[1], 0, d / 2), (h[1], h[2], d / 2), (h[1], h[2], -d / 2), mat)
    k.quad((x0, 0, -d / 2), (x0, 0, d / 2), (x0, up(x0), d / 2), (x0, up(x0), -d / 2), mat); k.quad((x1, 0, d / 2), (x1, 0, -d / 2), (x1, up(x1), -d / 2), (x1, up(x1), d / 2), mat)
def ironleaf(k, q, x0, x1, h, z, c): X = np.arange(x0 + .06, x1 - .03, .16 if q else .34); [k.box(x, .08, z - .012, x + .024, h, z + .012, c, lm=0, skip='y') for x in X]; [k.box(x0, y, z - .02, x1, y + .05, z + .02, c, lm=0) for y in (.06, h * .55, h - .05)]
@shape('arcade', 60, 240)
def arcade(k, q):
    """one bay of the white arcade beside the hotel's drive on Đội Cấn: a round arch on slender pillars, a plain wall over it, green behind"""
    W_ = 'pl#e9e6dc'; pierced(k, q, -1.34, 1.34, 5.3, [(-1.06, 1.06, 2.35, 1.05)], .34, W_, trim='pl#efeeea'); [k.box(s * 1.2 - .17, 0, -.24, s * 1.2 + .17, 2.35, -.16, W_, lm=0) for s in (-1, 1)]; [k.box(s * 1.2 - .21, 2.30, -.27, s * 1.2 + .21, 2.44, -.16, 'pl#efeeea', lm=0) for s in (-1, 1)]; k.box(-1.34, 5.16, -.26, 1.34, 5.32, .26, 'pl#efeeea', lm=0)
    k.quad((1.3, 0, 1.5), (-1.3, 0, 1.5), (-1.3, 4.9, 1.5), (1.3, 4.9, 1.5), 'pl#33402c', lm=0); q and [k.box(x - .3, 0, .5, x + .32, h, 1.1, 'pl#276a3a', lm=0) for x, h in ((-.7, .8), (.05, .95), (.75, .72))]
@shape('hotelarch', 70, 300)
def hotelarch(k, q):
    """the hotel's white gate: one great arch between two broad pillars under a heavy cornice"""
    W_ = 'pl#e8e6de'; pierced(k, q, -3.3, 3.3, 5.7, [(-1.75, 1.75, 2.9, 1.7)], .9, W_, trim='pl#eef0f0'); k.box(-3.5, 5.35, -.66, 3.5, 5.75, .66, 'pl#efeeea', lm=0); k.box(-3.42, 5.75, -.55, 3.42, 6.0, .55, W_, lm=0); [k.box(s * 2.5 - .62, 0, -.60, s * 2.5 + .62, .55, .60, 'pl#c9ccca', lm=0) for s in (-1, 1)]
    q and [k.box(x, 4.93, -.50, x + .30, 5.24, -.46, 'pl#e0c25a', lm=0) for x in np.arange(-2.0, 1.9, .42)]
@shape('archway', 70, 300)
def archway(k, q):
    """the ochre gate of the inspectorate on Đội Cấn: a broad arch between two small ones under a roof of old tiles that rises to a round gable; iron leaves stand open in it"""
    O = 'pl#d3a24a'; up = lambda x: 4.35 + .75 * max(0., math.cos(min(1., abs(x) / 2.6) * math.pi / 2)) ** 1.3; pierced(k, q, -4.1, 4.1, up, [(-3.45, -2.45, 2.3, .4), (-1.95, 1.95, 2.55, .75), (2.45, 3.45, 2.3, .4)], .62, O, sole='pl#6a3f30', trim='pl#e0c25a'); X = np.linspace(-4.35, 4.35, 13 if q else 7)
    for a, b in zip(X, X[1:]): ya, yb = up(a) + .02, up(b) + .02; [k.quad((b, yb + .16, 0), (a, ya + .16, 0), (a, ya - .14, s * .72), (b, yb - .14, s * .72), 'pl#6a3f30') if s < 0 else k.quad((a, ya + .16, 0), (b, yb + .16, 0), (b, yb - .14, s * .72), (a, ya - .14, s * .72), 'pl#6a3f30') for s in (-1, 1)]
    [k.box(x - .24, 0, -.38, x + .24, 4.2, -.30, 'pl#e0c25a', lm=0) for x in (-3.85, -2.2, 2.2, 3.85)]; ironleaf(k, q, -3.45, -2.45, 2.2, 0, 'pl#1c1e20'); ironleaf(k, q, 2.45, 3.45, 2.2, 0, 'pl#1c1e20')
    if q:
        with k.at(0, 4.42, -.33, rx=-90): k.disc(.26, 0, 'pl#b5322c', 14); k.disc(.13, .004, 'pl#e0c25a', 5)
@shape('brickgate', 70, 300)
def brickgate(k, q):
    """La Thành's gate on Đội Cấn: walls the red of old brick with an arched door in each, two tall posts between them, and the way in open"""
    B, Y = 'pl#6d3431', 'pl#d3a24a'
    for s in (-1, 1):
        a, b = sorted((s * 3.35, s * 6.2)); c = (a + b) / 2; pierced(k, q, a, b, 2.95, [(c - .52, c + .52, 1.95, .55)], .36, B, trim=Y); k.box(a - .05, 2.92, -.30, b + .05, 3.04, .30, 'pl#7a4a38', lm=0); ironleaf(k, q, c - .52, c + .52, 2.2, .1, 'pl#1c1e20')
        k.box(s * 2.7 - .62, 0, -.55, s * 2.7 + .62, 5.0, .55, B); k.box(s * 2.7 - .74, 5.0, -.67, s * 2.7 + .74, 5.22, .67, 'pl#8c5140', lm=0); k.box(s * 2.7 - .5, 5.22, -.43, s * 2.7 + .5, 5.5, .43, B, lm=0)
        q and k.box(s * 2.7 - .36, 1.5, -.575, s * 2.7 + .36, 2.0, -.55, 'pl#e6e2d6', lm=0)
@shape('xing', 40, 180)
def xing(k, q):
    """before a crossing without lights: a post in red and white, on it the blue square with a white triangle and somebody who walks (looking to -z: at whoever comes)"""
    n = 8 if q else 4; Y = np.linspace(0, 2.75, 9); [k.cyl((0, a, 0), (0, b, 0), .042, 'pl#c4342e' if i % 2 else 'pl#e6e4de', n=n, caps=False) for i, (a, b) in enumerate(zip(Y[:-1], Y[1:]))]
    k.box(-.31, 2.12, -.058, .31, 2.74, -.044, 'pl#17489c', lm=0); W_, D_ = 'pl#efeeea', 'pl#1c1e20'; y = 2.43; k.quad((.255, y - .22, -.061), (-.255, y - .22, -.061), (-.004, y + .225, -.061), (.004, y + .225, -.061), W_, lm=0)
    if q:
        L = lambda a, b, w: (lambda u: k.quad(*[(-p[0], y + p[1], -.064) for p in (np.array(a) + u, np.array(a) - u, np.array(b) - u, np.array(b) + u)], D_, lm=0))(np.array([-(b[1] - a[1]), b[0] - a[0]]) / math.hypot(b[0] - a[0], b[1] - a[1]) * w / 2)
        L((.0, -.05), (.012, .05), .045); L((.0, -.05), (-.06, -.19), .028); L((.004, -.05), (.07, -.18), .028); L((.01, .035), (-.055, -.03), .02); L((.012, .035), (.075, -.02), .02); L((.004, .072), (.026, .072), .036)
@shape('nopark', 40, 180)
def nopark(k, q):
    """a post in red and white with the round blue sign, red its rim and the one bar across it: nobody parks here (Hoàng Diệu 9/2014, a dozen of them; looking to -z)"""
    n = 8 if q else 4; Y = np.linspace(0, 2.62, 8); [k.cyl((0, a, 0), (0, b, 0), .042, 'pl#e6e4de' if i % 2 else 'pl#c4342e', n=n, caps=False) for i, (a, b) in enumerate(zip(Y[:-1], Y[1:]))]
    for r, c, z in ((.33, 'pl#b9241f', -.052), (.265, 'pl#1a4a9c', -.056)):
        with k.at(0, 2.30, z, rx=-90): k.disc(r, 0, c, 20 if q else 9)
    u, v = np.array([.707, -.707]) * .275, np.array([.707, .707]) * .030; k.quad(*[(-p_[0], 2.30 + p_[1], -.060) for p_ in (-u + v, -u - v, u - v, u + v)], 'pl#b9241f', lm=0); q and k.cyl((0, 2.30, -.050), (0, 2.30, -.04), .33, 'pl#8d9296', n=14)
@shape('wayboard', 44, 220)
def wayboard(k, q):
    """where the way to the next quarters is told: a blue board as wide as two arms on two posts in red and white, a white arrow, lines of white letters too small to read from here (left as strokes)"""
    n = 7 if q else 4
    for x in (-.98, .98): Y = np.linspace(0, 3.25, 9); [k.cyl((x, a, 0), (x, b, 0), .05, 'pl#e6e4de' if i % 2 else 'pl#c4342e', n=n, caps=False) for i, (a, b) in enumerate(zip(Y[:-1], Y[1:]))]
    k.box(-1.16, 2.02, -.088, 1.16, 3.18, -.055, 'pl#1a4a9c', lm=0); W_ = 'pl#eef0f0'
    if q:
        F = lambda x0, y0, x1, y1: k.quad((x1, y0, -.091), (x0, y0, -.091), (x0, y1, -.091), (x1, y1, -.091), W_, lm=0); F(-1.10, 2.06, 1.10, 2.08); F(-1.10, 3.12, 1.10, 3.14); F(-1.10, 2.08, -1.08, 3.12); F(1.08, 2.08, 1.10, 3.12)
        F(-.42, 2.86, .50, 2.91); k.quad((-.40, 2.885, -.091), (-.62, 2.885, -.091), (-.40, 2.99, -.091), (-.40, 2.98, -.091), W_, lm=0); k.quad((-.40, 2.885, -.091), (-.40, 2.78, -.091), (-.62, 2.885, -.091), (-.61, 2.885, -.091), W_, lm=0)
        for y, L in ((2.52, (.20, .26, .16, .22, .18)), (2.24, (.14, .24, .20, .26, .20))):
            x = .86
            for l in L: g = max(1, round(l / .07)); [F(x - .07 * (i + 1) + .016, y, x - .07 * i, y + .115) for i in range(g)]; x -= g * .07 + .07
@shape('wayboard0', 40, 190)
def wayboard0(k, q):
    """a small blue board on two posts in red and white, a white arrow and two lines of letters on it: at the first metres of a street (Vạn Bảo's, across from the embassy's wall: 11/10/2014, 10/3/2018; what it says is made up of strokes)"""
    n = 7 if q else 4; [banded(k, x, 2.95, .042, n) for x in (-.48, .48)]; k.box(-.66, 2.10, -.082, .66, 2.92, -.052, 'pl#1a4a9c', lm=0)
    if not q: return
    F = lambda a, b, c, d: k.quad((c, b, -.086), (a, b, -.086), (a, d, -.086), (c, d, -.086), 'pl#eef0f0', lm=0); F(-.62, 2.13, .62, 2.15); F(-.62, 2.87, .62, 2.89); F(-.62, 2.15, -.60, 2.87); F(.60, 2.15, .62, 2.87); strokes(k, -.18, .54, 2.24, 2.78, -.087, 2, 'pl#eef0f0', 15, .42)
    F(-.42, 2.26, -.37, 2.62); k.quad((-.52, 2.60, -.087), (-.27, 2.60, -.087), (-.39, 2.78, -.087), (-.40, 2.78, -.087), 'pl#eef0f0', lm=0)
@shape('stonegate', 80, 320)
def stonegate(k, q):
    """an embassy's gate on Hoàng Diệu (9/2014): pale stone, one round arch over closed leaves of pale iron, a roof of grey-green tiles whose corners turn up, walls beside it that come down in steps to a square pillar on either side, squares pierced through them"""
    W_, T_, R_, D_ = 'pl#e9e6dc', 'pl#efeeea', 'pl#8f9593', 'pl#8d9296'; pierced(k, q, -3.15, 3.15, 4.02, [(-1.65, 1.65, 2.05, 1.65)], .90, W_, trim=T_); k.box(-3.15, 4.14, -.45, 3.15, 4.95, .45, W_, lm=0); [k.box(-3.27, a, -.57, 3.27, b, .57, T_, lm=0) for a, b in ((4.02, 4.14), (4.95, 5.12))]
    k.quad((1.65, 0, .12), (-1.65, 0, .12), (-1.65, 2.05, .12), (1.65, 2.05, .12), 'pl#a9aeac', lm=0); t = np.linspace(0, np.pi, 13 if q else 6); k.add(np.array([(0, 2.05, .12)] + [(math.cos(a) * 1.65, 2.05 + math.sin(a) * 1.65, .12) for a in t]), np.tile((0, 0, -1.), (len(t) + 1, 1)), np.zeros((len(t) + 1, 2)), [(0, i + 1, i) for i in range(1, len(t))], 'pl#a9aeac')
    if q:
        with k.at(0, 1.72, .10, rx=-90): k.disc(.92, 0, 'pl#8d9296', 24); k.disc(.80, .004, 'pl#c9ccca', 24)
        k.box(-.03, 0, .06, .03, 3.6, .115, 'pl#8d9296', lm=0, skip='yY'); [k.box(-.62, y, .072, .62, y + .09, .088, 'pl#8d9296', lm=0) for y in (1.33, 1.68, 2.03)]; [k.box(x, 1.02, .072, x + .09, 2.44, .088, 'pl#8d9296', lm=0) for x in (-.42, .33)]; [k.box(x - .36, 4.30, -.475, x + .36, 4.80, -.45, T_, lm=0) for x in (-2.55, -1.65, -.75, .75, 1.65, 2.55)]
    n = 9 if q else 5; X = np.linspace(-3.62, 3.62, n); lift = np.abs(X / 3.62) ** 4 * .30                                                               # (the roof: two slopes that sag a little, their eaves rising toward the corners)
    for s in (-1, 1):
        P = [np.stack([X * w, y + lift * e, np.full(n, s * z)], 1) for w, y, e, z in ((1., 5.12, 1., 1.18), (.97, 5.46, .45, .62), (.93, 6.02, .20, .06))]
        for A, B in zip(P, P[1:]): [k.quad(*((A[i + 1], A[i], B[i], B[i + 1]) if s < 0 else (A[i], A[i + 1], B[i + 1], B[i])), R_, lm=0) for i in range(n - 1)]
        [k.quad(*((P[0][i], P[0][i + 1], (X[i + 1] * .9, 5.06, s * .5), (X[i] * .9, 5.06, s * .5))[::1 if s < 0 else -1]), T_, lm=0) for i in range(n - 1)]
    k.box(-3.36, 5.98, -.10, 3.36, 6.22, .10, D_, lm=0); [k.quad((x * 3.45, 5.10, z0), (x * 3.45, 5.10, z1), (x * 3.40, 6.02, 0), (x * 3.40, 6.01, 0), W_, lm=0) for x, z0, z1 in ((-1, -.8, .8), (1, .8, -.8))]
    for s in (-1, 1):
        for a, b, h in ((3.15, 3.75, 3.35), (3.75, 4.35, 2.95), (4.35, 4.92, 2.60)): x0, x1 = sorted((s * a, s * b)); k.box(x0, 0, -.22, x1, h, .22, W_, lm=0); k.box(x0 - .04, h, -.32, x1 + .04, h + .10, .32, R_, lm=0)
        k.box(s * 5.3 - .42, 0, -.42, s * 5.3 + .42, 3.75, .42, W_, lm=0); [k.box(s * 5.3 - w, y0, -w, s * 5.3 + w, y1, w, m, lm=0) for w, y0, y1, m in ((.54, 3.75, 3.90, T_), (.44, 3.90, 4.20, W_), (.56, 4.20, 4.32, R_), (.30, 4.32, 4.62, W_))]
        if q:
            for i in range(4):
                for j in range(3): x = s * (3.42 + i * .37); k.quad((x + .12, .95 + j * .40, -.226), (x - .12, .95 + j * .40, -.226), (x - .12, 1.21 + j * .40, -.226), (x + .12, 1.21 + j * .40, -.226), D_, lm=0)
@shape('barriers', 34, 170)
def barriers(k, q):
    """what stands round the foot of a mast in the middle of a crossing: blocks of concrete painted white, a blue board with an arrow on each, seven of them in a ring"""
    for i in range(7):
        a = 360 / 7 * i
        with k.at(ry=a), k.at(0, 0, -2.25):
            k.box(-.80, 0, -.24, .80, .16, .24, 'concrete#d9d7cf', lm=0, skip='y'); k.box(-.80, .16, -.13, .80, .52, .13, 'concrete#e2e0d8', lm=0, skip='y'); [k.box(x - .02, .52, -.02, x + .02, .72, .02, 'pl#8d9296', lm=0, skip='yY') for x in ((-.6, .6) if q else ())]; k.box(-.76, .66, -.035, .76, 1.08, .02, 'pl#1f4a94', lm=0)
            if q: k.quad((.42, .84, -.040), (-.20, .84, -.040), (-.20, .90, -.040), (.42, .90, -.040), 'pl#eef0f0', lm=0); k.quad((-.16, .76, -.040), (-.42, .87, -.040), (-.42, .875, -.040), (-.16, .985, -.040), 'pl#eef0f0', lm=0)
    k.cyl((0, 0, 0), (0, .30, 0), .85, 'concrete#a9a59a', n=14 if q else 7)
@shape('bollard', 30, 110)
def bollard(k, q):
    """a knee-high post in white and red along a kerb"""
    n = 8 if q else 4; [k.cyl((0, a, 0), (0, b, 0), .055, 'pl#' + c, n=n, caps=c == 'e6e4de' and a > .5) for a, b, c in ((0, .18, 'e6e4de'), (.18, .34, 'bd3a30'), (.34, .50, 'e6e4de'), (.50, .64, 'bd3a30'), (.64, .72, 'e6e4de'))]
@shape('adbox', 40, 200)
def adbox(k, q):
    """a lit box with a picture on either side, on two short legs in the green"""
    w, S = 1.0, 'pl#c9ccca'; [k.box(x - .10, 0, -.12, x + .10, .62, .12, S, lm=0, skip='y') for x in (-.62, .62)]; k.box(-w, .60, -.20, w, 2.95, .20, S, r=.03 if q else 0, lm=0); pic(k, (.90, .74, -.206), (-.90, .74, -.206), (-.90, 2.80, -.206), (.90, 2.80, -.206), 'poster'); pic(k, (-.90, .74, .206), (.90, .74, .206), (.90, 2.80, .206), (-.90, 2.80, .206), 'poster')
# ─── Kim Mã by the head of Vạn Bảo, as his pictures of 8/2010 to 1/2012 have it ───
@shape('pitk', 24, 90)
def pitk(k, q):
    """where a tree stands on Kim Mã's upper walk before that was laid anew (his pictures of 11/2010 and 5/2011; the same on 11/10/2014): a thin ring of old cement, all but level with the blocks, 1.6 m across, dark earth in it"""
    n = 26 if q else 10; k.lathe([(.80, 0), (.80, .012), (.79, .020), (.715, .019), (.70, .006)], 'concrete#8b877c', n, sharp=(1, 3)); a = np.arange(n) / n * 2 * np.pi; soil(k, np.cos(a) * .705, np.sin(a) * .705, .009)
def banded(k, x, h, r, n, low=None):
    """a post in red and white; low: only so far up, white above"""
    Y = np.linspace(0, low or h, 5 if low else 9); [k.cyl((x, a, 0), (x, b, 0), r, 'pl#e6e4de' if i % 2 else 'pl#c4342e', n=n, caps=False) for i, (a, b) in enumerate(zip(Y[:-1], Y[1:]))]; low and k.cyl((x, low, 0), (x, h, 0), r, 'pl#e6e4de', n=n, caps=False)
def strokes(k, x0, x1, y0, y1, z, rows, c, seed, h=.45):
    """lines of writing nobody can read from there: words as strokes, seen from -z (x runs to the left there)"""
    g = np.random.default_rng(seed); d = (y1 - y0) / rows
    for i in range(rows):
        x = x1; y = y1 - d * (i + 1) + d * (1 - h) / 2
        while x > x0 + .06: w = min(x - x0, float(g.uniform(.05, .17)) * (1 + (x1 - x0) / 3)); k.quad((x, y, z), (x - w, y, z), (x - w, y + d * h, z), (x, y + d * h, z), c, lm=0); x -= w + .035 + (x1 - x0) / 60; x = x0 if g.random() < .06 else x
@shape('wayboard2', 60, 260)
def wayboard2(k, q):
    """the big blue board on the upper walk that tells the ways ahead (11/2010): two posts as tall as a storey, red and white to the hip, and a smaller board on a post of its own beside it; it looks to -z, at whoever comes"""
    n = 7 if q else 4; [banded(k, x, 3.85, .055, n, 1.75) for x in (-.95, .95)]; banded(k, 1.95, 3.45, .05, n, 1.75)
    for x0, x1, y0, y1, s in ((-1.35, 1.35, 2.55, 3.80, 3), (1.45, 2.45, 2.05, 3.40, 4)):
        k.box(x0, y0, -.095, x1, y1, -.060, 'pl#1a4a9c', lm=0)
        if not q: continue
        F = lambda a, b, c, d: k.quad((c, b, -.099), (a, b, -.099), (a, d, -.099), (c, d, -.099), 'pl#eef0f0', lm=0); F(x0 + .04, y0 + .04, x1 - .04, y0 + .06); F(x0 + .04, y1 - .06, x1 - .04, y1 - .04); F(x0 + .04, y0 + .06, x0 + .06, y1 - .06); F(x1 - .06, y0 + .06, x1 - .04, y1 - .06); strokes(k, x0 + .16, x1 - .16, y0 + .16, y1 - .14, -.099, 3 if s == 3 else 5, 'pl#eef0f0', s, .42)
@shape('stop10', 44, 170)
def stop10(k, q):
    """a bus stop's sign as it was in 2010: on a steel post a yellow head with a red bus, under it the blue board with the lines and where they run"""
    k.lathe([(.10, 0), (.10, .015), (.040, .025), (.038, 3.05), (1e-3, 3.07)], 'me#8d979b', 8 if q else 4, sharp=(1, 2)); k.box(-.33, 1.80, -.062, .33, 2.72, -.045, 'pl#1c4fa3', lm=0); k.box(-.33, 2.72, -.062, .33, 3.00, -.045, 'pl#e9b81e', lm=0)
    if q:
        k.quad((.27, 2.79, -.066), (.09, 2.79, -.066), (.09, 2.92, -.066), (.27, 2.92, -.066), 'pl#b5281f', lm=0); strokes(k, -.27, .03, 2.76, 2.96, -.066, 2, 'pl#b5281f', 5, .6); strokes(k, -.27, .27, 1.86, 2.68, -.066, 8, 'pl#e9edf2', 6, .42)
        with k.at(ry=180): strokes(k, -.27, .27, 1.86, 2.68, .041, 8, 'pl#e9edf2', 7, .42)
@shape('shelter10', 50, 200)
def shelter10(k, q):
    """where one waited for the bus on Kim Mã's south walk (17/8/2010, 23/11/2010, 10/2014): seven metres along the kerb, open to the roadway at -x; a roof of blue-green panes between steel ribs, its rim of pale tin, higher at the front; behind the bench of tubes a long case with pictures"""
    L = 3.45; S, R = 'me#7d868a', 'me#a9a79c'; X0, X1, Y0, Y1 = -1.25, .62, 2.78, 2.50; y = lambda x: Y0 + (Y1 - Y0) * (x - X0) / (X1 - X0)
    for s in (1, -1): Q = [(X0, y(X0), L), (X1, y(X1), L), (X1, y(X1), -L), (X0, y(X0), -L)]; k.quad(*[(a, b + .012 * s, c) for a, b, c in (Q if s > 0 else Q[::-1])], 'pl#3f9aa0' if s > 0 else 'pl#2c7f88', lm=0)
    for x0, x1, z0, z1 in ((X0 - .04, X0, -L - .04, L + .04), (X1, X1 + .04, -L - .04, L + .04), (X0, X1, -L - .04, -L), (X0, X1, L, L + .04)): k.quad((x0, y(x0) - .05, z1), (x1, y(x1) - .05, z1), (x1, y(x1) + .15, z1), (x0, y(x0) + .15, z1), R, lm=0); k.quad((x1, y(x1) - .05, z0), (x0, y(x0) - .05, z0), (x0, y(x0) + .15, z0), (x1, y(x1) + .15, z0), R, lm=0); k.quad((x0, y(x0) - .05, z0), (x0, y(x0) - .05, z1), (x0, y(x0) + .15, z1), (x0, y(x0) + .15, z0), R, lm=0); k.quad((x1, y(x1) - .05, z1), (x1, y(x1) - .05, z0), (x1, y(x1) + .15, z0), (x1, y(x1) + .15, z1), R, lm=0); k.quad((x0, y(x0) + .15, z1), (x1, y(x1) + .15, z1), (x1, y(x1) + .15, z0), (x0, y(x0) + .15, z0), R, lm=0)
    for z in np.linspace(-L, L, 8 if q else 4)[1:-1]: k.box(X0, 0, z - .022, X1, .07, z + .022, S, lm=0) if False else bar(k, (X0, y(X0) - .035, z), (X1, y(X1) - .035, z), .026, S, 5 if q else 3)
    q and [bar(k, (x, y(x) - .03, -L), (x, y(x) - .03, L), .016, S, 4) for x in (-.75, -.2)]
    for z in (-2.9, -.97, .97, 2.9): k.cyl((.46, 0, z), (.46, 2.52, z), .045, S, n=8 if q else 4, caps=False); q and bar(k, (.46, 2.05, z), (-.35, y(-.35) - .03, z), .022, S, 5)
    k.box(.43, .72, -2.55, .52, 2.18, 1.35, 'me#6f787c', lm=0); [pic(k, (.426, .80, z), (.426, .80, z + 1.2), (.426, 2.10, z + 1.2), (.426, 2.10, z), 'poster') for z in (-2.48, -1.2, .08)]; q and [pic(k, (.524, .80, z + 1.2), (.524, .80, z), (.524, 2.10, z), (.524, 2.10, z + 1.2), 'poster') for z in (-2.48, -1.2, .08)]
    for i in range(3 if q else 1): (k.cyl((.06 + i * .13, .44, -2.7), (.06 + i * .13, .44, 2.7), .028, 'me#b0b6b9', n=6, caps=False) if q else k.box(.02, .42, -2.7, .36, .46, 2.7, 'me#b0b6b9', lm=0))
    [k.box(.05, 0, z, .36, .42, z + .05, S, lm=0) for z in (-2.3, -.02, 2.25)]
@shape('shelter14', 50, 200)
def shelter14(k, q):
    """where one waited for the bus on the upper walk by the head of Vạn Bảo (6 and 9/2012 from the air, 11/10/2014): on a plinth of concrete, open to the roadway at -x, a flat dark roof on grey posts, a long picture for its back, a bench, a lit box with a picture across the end that looks towards Vạn Bảo (-z)"""
    L, S = 2.25, 'me#6f7678'; k.box(-1.05, 0, -L - .25, .95, .15, L + .25, 'concrete#a8a49a', lm=0, skip='y'); k.box(-1.30, 2.60, -L - .20, .95, 2.70, L + .20, 'pl#3a3f41', lm=0); q and k.box(-1.26, 2.57, -L - .16, .91, 2.60, L + .16, 'pl#777d7e', lm=0, skip='Y')
    for z in (-L, -.05, L): k.box(.66, .15, z - .045, .75, 2.60, z + .045, S, lm=0, skip='yY')
    for z in (-L, L): k.box(-.95, .15, z - .04, -.87, 2.60, z + .04, S, lm=0, skip='yY')
    k.box(.68, .62, -L + .06, .74, 2.20, L - .06, 'me#565d60', lm=0); [pic(k, (.676, .70, z), (.676, .70, z + 1.35), (.676, 2.12, z + 1.35), (.676, 2.12, z), 'poster') for z in (-2.05, -.62, .75)]; q and [pic(k, (.744, .70, z + 1.35), (.744, .70, z), (.744, 2.12, z), (.744, 2.12, z + 1.35), 'poster') for z in (-2.05, -.62, .75)]
    k.box(-.62, .15, -L - .16, .60, 2.45, -L + .06, 'pl#d9dbd8', r=.03 if q else 0, lm=0); pic(k, (.50, .42, -L - .166), (-.52, .42, -L - .166), (-.52, 2.30, -L - .166), (.50, 2.30, -L - .166), 'poster'); q and pic(k, (-.52, .42, -L + .066), (.50, .42, -L + .066), (.50, 2.30, -L + .066), (-.52, 2.30, -L + .066), 'poster')
    k.box(.10, .56, -1.9, .50, .60, 1.95, 'me#8f9698', lm=0); [k.box(.14, .15, z, .46, .56, z + .05, S, lm=0) for z in (-1.7, 0., 1.7)]
@shape('wayarm', 40, 200)
def wayarm(k, q):
    """a grey mast by the kerb that bends over the roadway at its head, a blue board with white writing hung on it (1/12/2010, 11/10/2014)"""
    G_, n = 'me#8b9294', 8 if q else 4; k.lathe([(.13, 0), (.13, .02), (.066, .035), (.058, 4.55)], G_, 10 if q else 5, sharp=(1, 2)); A = [(-.55 * (1 - math.cos(a)), 4.55 + .55 * math.sin(a), 0) for a in np.linspace(0, np.pi / 2, 5 if q else 3)] + [(-1.75, 5.12, 0)]; [bar(k, a, b, .050, G_, n) for a, b in zip(A[:-1], A[1:])]
    k.box(-1.78, 4.32, -.02, -.72, 5.00, .02, 'pl#1b4b95', lm=0); q and strokes(k, -1.68, -.82, 4.42, 4.92, -.026, 2, 'pl#e8ecef', 12, .5)
    if q:
        with k.at(ry=180): strokes(k, .82, 1.68, 4.42, 4.92, -.026, 2, 'pl#e8ecef', 13, .5)
@shape('adcab', 44, 180)
def adcab(k, q):
    """a cabinet for the lamps' switches that carries a lit picture on its upper half, green (11/2010)"""
    k.box(-.62, 0, -.26, .62, .16, .26, 'concrete', lm=0, skip='y'); k.box(-.60, .16, -.24, .60, 2.45, .24, 'pl#8f9893', lm=0); [k.quad(*Q, 'pl#2f7a4c', lm=0) for Q in (((.50, 1.18, -.246), (-.50, 1.18, -.246), (-.50, 2.32, -.246), (.50, 2.32, -.246)), ((-.50, 1.18, .246), (.50, 1.18, .246), (.50, 2.32, .246), (-.50, 2.32, .246)))]
    if q: strokes(k, -.34, .34, 1.92, 2.22, -.250, 2, 'pl#dfe9d4', 8, .55); [k.quad((x + .44, .26, -.246), (x, .26, -.246), (x, 1.06, -.246), (x + .44, 1.06, -.246), 'pl#7f8883', lm=0) for x in (-.50, .06)]
@shape('hydrant', 26, 90)
def hydrant(k, q):
    """a red hydrant at the kerb"""
    n = 10 if q else 5; k.lathe([(.13, 0), (.13, .05), (.085, .07), (.08, .52), (.115, .55), (.115, .60), (.09, .66), (.045, .73), (.03, .80), (1e-3, .81)], 'pl#a3211c', n, sharp=(1, 2)); [k.cyl((0, .44, 0), (s * .17, .44, 0), .045, 'pl#a3211c', n=6) for s in (-1, 1)]
@shape('binor', 28, 100)
def binor(k, q):
    """an orange bin that hangs on a post by the kerb"""
    k.cyl((0, 0, .17), (0, 1.35, .17), .028, 'me#8d979b', n=6 if q else 3, caps=False); k.box(-.20, .62, -.16, .20, 1.10, .15, 'pl#d9591c', r=.03 if q else 0, lm=0); k.box(-.22, 1.06, -.18, .22, 1.14, .16, 'pl#c24c14', lm=0); q and k.box(-.13, .90, -.165, .13, .99, -.158, 'pl#3a2418', lm=0)
@shape('rules', 40, 170)
def rules(k, q):
    """a red board of rules on a post in red and white: lines of white writing"""
    banded(k, 0, 3.0, .042, 8 if q else 4); k.box(-.50, 2.18, -.060, .50, 2.96, -.046, 'pl#a3241e', lm=0); q and strokes(k, -.42, .42, 2.24, 2.92, -.064, 4, 'pl#efe9e0', 9, .5)
@shape('noentry1', 40, 180)
def noentry1(k, q):
    """the round sign that forbids to go in, alone on its post in red and white (the two ends of Kim Mã's divider: 1/5/2011, 11/10/2014)"""
    n = 8 if q else 4; banded(k, 0, 2.95, .045, n)
    with k.at(0, 2.66, -.056, rx=-90): k.disc(.36, 0, 'pl#b9241f', 20 if q else 9)
    k.box(-.25, 2.60, -.064, .25, 2.72, -.058, 'pl#efeeea', lm=0, skip='Z')
    if q: k.cyl((0, 2.66, -.054), (0, 2.66, -.04), .36, 'pl#8d9296', n=14)
@shape('noturn', 40, 180)
def noturn(k, q):
    """on a post in red and white a white round with a red rim, a bent black arrow and a red bar across it: nobody turns right here; under it a white plate with the hours it holds (11/10/2014)"""
    k.box(-.30, 1.66, -.062, .30, 2.02, -.050, 'pl#efeeea', lm=0); q and strokes(k, -.24, .24, 1.70, 1.98, -.066, 2, 'pl#1c1e20', 21, .5)
    n = 8 if q else 4; banded(k, 0, 2.75, .042, n)
    for r, c, z in ((.33, 'pl#b9241f', -.052), (.265, 'pl#efeeea', -.056)):
        with k.at(0, 2.42, z, rx=-90): k.disc(r, 0, c, 20 if q else 9)
    if q:
        D = lambda *Q: k.quad(*[(-a, 2.42 + b, -.060) for a, b in Q], 'pl#1c1e20', lm=0); D((-.09, -.17), (-.05, -.17), (-.05, .06), (-.09, .06)); D((-.09, .02), (.06, .02), (.06, .06), (-.09, .06)); D((.05, -.05), (.17, .04), (.17, .045), (.05, .13)); u, v = np.array([.707, -.707]) * .275, np.array([.707, .707]) * .026; k.quad(*[(-a, 2.42 + b, -.063) for a, b in (-u + v, -u - v, u - v, u + v)], 'pl#b9241f', lm=0); k.cyl((0, 2.42, -.050), (0, 2.42, -.04), .33, 'pl#8d9296', n=14)
@shape('signal0', 34, 120)
def signal0(k, q):
    """a traffic light nobody has switched on again: its post, three dark lamps under their hoods (the corner before the embassy, 1/12/2010)"""
    k.lathe([(.11, 0), (.11, .02), (.060, .03), (.057, 3.62), (1e-3, 3.66)], 'me#5f666a', 10 if q else 5, sharp=(1, 2)); r = .125; h = r * 2.75; w = r * 1.38; y, z = 3.02, .16; k.box(-w, y - h * 1.18, z - .09, w, y + h * 1.18, z + .06, BLACK, lm=0)
    for s in (1, 0, -1):
        with k.at(0, y + s * h * .76, z + .062, rx=90): k.disc(r, 0, 'pl#1c1e20', 12 if q else 6)
        if q: a = np.linspace(-20, 200, 9); P = np.array([[(np.cos(np.radians(v)) * r * 1.12, y + s * h * .76 + np.sin(np.radians(v)) * r * 1.12, z + .06 + d * (.45 + .55 * max(0, np.sin(np.radians(v))))) for v in a] for d in (0, .24)]); N = np.array([[(np.cos(np.radians(v)), np.sin(np.radians(v)), 0) for v in a]] * 2); k.ring(P, N, BLACK, closed=False, lm=0)
@shape('mast0', 34, 260)
def mast0(k, q):
    """a traffic light of the crossing at Vạn Bảo, dark since the crossing was shut in 6/2009 and left standing for years: its mast in the strip between the roadways, an arm out over the lanes on the right of whoever comes, a board on it, a dark head at its end and another beside the mast (11/10/2014)"""
    G_ = 'me#8e918c'; k.lathe([(.17, 0), (.17, .025), (.100, .04), (.095, 1.2), (.070, 6.82), (1e-3, 6.87)], G_, 10 if q else 5, sharp=(1, 2)); bar(k, (0, 6.46, 0), (4.95, 6.56, 0), .045, G_, 8 if q else 4); k.box(2.95, 6.22, .046, 4.0, 6.84, .062, 'pl#94854c', lm=0); k.box(2.95, 6.22, .030, 4.0, 6.84, .044, 'mt#4c4e4c', lm=0)
    for x, y, r in ((4.82, 6.42, .15), (-.40, 5.98, .13)):
        h, w = r * 2.75, r * 1.38; k.box(x - w, y - h * 1.18, -.03, x + w, y + h * 1.18, .12, BLACK, lm=0); x < 0 and bar(k, (0, y, .02), (x, y, .02), .022, G_, 4)
        for s in (1, 0, -1):
            with k.at(x, y + s * h * .76, .122, rx=90): k.disc(r, 0, 'pl#1b1d1f', 12 if q else 6)
            if q: a = np.linspace(-20, 200, 9); P = np.array([[(x + np.cos(np.radians(v)) * r * 1.12, y + s * h * .76 + np.sin(np.radians(v)) * r * 1.12, .12 + d * (.45 + .55 * max(0, np.sin(np.radians(v))))) for v in a] for d in (0, .22)]); N = np.array([[(np.cos(np.radians(v)), np.sin(np.radians(v)), 0) for v in a]] * 2); k.ring(P, N, BLACK, closed=False, lm=0)
@shape('bangron', 60, 260)
def bangron(k, q):
    """a red cloth with a line of white letters, hung across a roadway from a tree to a lamp post for some day of the state's (his pictures of 23/11/2010, 1 and 3/5/2011)"""
    X = np.linspace(-5.6, 5.6, 9 if q else 3); Y = 4.75 + .16 * (X / 5.6) ** 2; W_ = .05 * np.sin(X * 1.9)
    for s in (1, -1): [k.quad(*[(x, y + b, w) for x, y, w, b in ((X[i], Y[i], W_[i], 0), (X[i + 1], Y[i + 1], W_[i + 1], 0), (X[i + 1], Y[i + 1], W_[i + 1], .72), (X[i], Y[i], W_[i], .72))][::s], 'pl#c5261f', lm=0) for i in range(len(X) - 1)]
    if q:
        for a in (0, 180):
            with k.at(ry=a): strokes(k, -4.7, 4.7, 5.02, 5.36, -.075, 1, 'pl#f0e6d6', 14, .62)
    [bar(k, (s * 5.6, 4.93 + d, W_[0] * s), (s * 6.3, 5.1 + d, 0), .012, 'mt#6d665c', 3) for s in (-1, 1) for d in (.02, .66)]
@shape('standad', 60, 240)
def standad(k, q):
    """a tall yellow board that stood on the grass between the roadways in the spring of 2011, a round red device on it and lines of red writing"""
    k.box(-.80, 0, -.09, .80, 3.7, .09, 'pl#e0ac1c', lm=0)
    for s in (0, 180):
        with k.at(ry=s):
            with k.at(0, 3.05, -.094, rx=-90): k.disc(.40, 0, 'pl#b5281f', 18 if q else 8); q and k.disc(.31, .004, 'pl#e0ac1c', 18)
            q and strokes(k, -.62, .62, .9, 2.4, -.096, 5, 'pl#b5281f', 11, .5)
@shape('adpole', 44, 200)
def adpole(k, q):
    """a thin post on the walk that carries a tall lit picture on one side of its head, over the heads of those who pass (1/5/2011, 11/10/2014: before the flats on Kim Mã)"""
    n = 9 if q else 5; k.cyl((0, 0, 0), (0, 5.35, 0), .055, 'pl#8b9290', n=n); k.box(-.14, 0, -.14, .14, .05, .14, 'concrete#8b877c', lm=0); k.box(.10, 3.62, -.09, 1.22, 5.22, .09, 'pl#c3c7c6', lm=0)
    pic(k, (1.16, 3.68, -.096), (.16, 3.68, -.096), (.16, 5.16, -.096), (1.16, 5.16, -.096), 'poster'); pic(k, (.16, 3.68, .096), (1.16, 3.68, .096), (1.16, 5.16, .096), (.16, 5.16, .096), 'poster')
@shape('adcol', 50, 240)
def adcol(k, q):
    """a stout column that forks and bears a wide box with a picture on either side (1/5/2011, 11/10/2014: beside the way down to the flats' court)"""
    n = 12 if q else 6; C = 'pl#8b8d89'; k.cyl((0, 0, 0), (0, 2.0, 0), .24, C, n=n, caps=False) if q else k.box(-.21, 0, -.21, .21, 2.0, .21, C, lm=0, skip='yY'); k.box(-.26, 2.0, -.26, .26, 2.35, .26, C, lm=0); [k.box(s * .62 - .36, 2.35, -.12, s * .62 + .36, 2.98, .12, C, lm=0) for s in (-1, 1)]; k.box(-.98, 2.2, -.13, .98, 2.42, .13, C, lm=0); k.box(-1.75, 2.98, -.26, 1.75, 4.62, .26, 'pl#d3d5d2', lm=0)
    pic(k, (1.62, 3.10, -.268), (-1.62, 3.10, -.268), (-1.62, 4.50, -.268), (1.62, 4.50, -.268), 'poster'); pic(k, (-1.62, 3.10, .268), (1.62, 3.10, .268), (1.62, 4.50, .268), (-1.62, 4.50, .268), 'poster')
def turned(f):
    def g(k, q):
        with k.at(ry=90): f(k, q)
    g.__doc__ = f.__doc__; return g
for n_, f_ in {**SP.SIT, **SP.STAND, **SP.WALK}.items(): SHAPES[n_] = (turned(f_), 13., 75.)
WALKING = list(SP.WALK)
# ─── made ready ───
def bare(n): """what an open face turned that way gets of a white sky and a ground that gives back .3"""; u = n[:, 1]; return (1 + u) / 2 + .3 * (1 - u) / 2
def bake(name, q):
    """→ corners and triangles of one set: dict(P mm, N, C colour 0..1 linear, S share of light, K kind, U on the sheet, T solid, T2 cut out)"""
    f = SHAPES[name][0]; k = Kit(lm=0, seed=3, small=.1); k.step = 1.1 if q else 9.; f(k, q); n = sum(len(t) for t in k.T); k.quad((-60, -60, -60), (-59, -60, -60), (-59, -59, -60), (-60, -59, -60), 'mt', lm=8); m = k.done(); pl = Place(m, M, '/home/claude/vb/make/tex', 256, 64, .02, None); gr = Kit(lm=6); gr.quad((-60, 0, 60), (60, 0, 60), (60, 0, -60), (-60, 0, -60), 'mt#8a8780', lm=6)
    sky = np.ones((64, 128, 3), np.float32); sky[32:] = .3; pl.scene(None, sky, [], (), 0, others=[gr.done()] if name not in ('arm', 'head', 'count', 'horns', 'bulb') else []); _, V = pl.light(16, 40, 4)
    T = m['T'][:n]; mt = m['M'][:n]; tg = m['tag'][:n]; vs, inv = np.unique(T.ravel(), return_inverse=True); T = inv.reshape(-1, 3); mv = np.zeros(len(m['P']), int); mv[m['T'][:n].ravel()] = np.repeat(mt, 3); mv = mv[vs]; tv = np.empty(len(m['P']), object); tv[m['T'][:n].ravel()] = np.repeat(tg, 3); tv = tv[vs]
    nm = [str(x).split('#')[0] for x in m['mats']]; P, N, U = m['P'][vs], m['N'][vs], m['U'][vs]; alb = np.array([lin(M[str(x)].get('color', '#ffffff')) if x not in OPEN and x not in BURN and not str(x).startswith('pic:') else np.ones(3) for x in m['mats']])[mv]; met = np.array([.72 if M[str(x)].get('metal', 0) > .5 else 1. for x in m['mats']])[mv]; C = np.clip(alb * m['K'][vs] * met[:, None], 0, 1); S = np.clip((V[vs] @ [.3, .59, .11]) / np.maximum(bare(N), .05), 0, 1)
    if name.startswith(('shrub', 'bed')): S = np.maximum(S, np.clip(.42 + .5 * N[:, 1], 0, 1)) if not q else np.maximum(S, .30)                    # (bushes that stand into each other: a corner that lies inside its neighbour would be black)
    kind = np.array([OPEN.get(x, BURN.get(x, PIC if x.startswith('pic:') else LEAF if x == 'leaves' else 0)) for x in nm])[mv]; kind = kind | np.array([LIMB.get(t, 0) for t in tv]) << 4; kind = np.where((kind == PIC) & (name in TINTED), kind | 7 << 4, kind); uv = np.zeros((len(vs), 2)); W, H = st_pics.W, st_pics.H
    for i, x in enumerate(nm):
        on = mv == i
        if x.startswith('pic:') and on.any(): a, b, w, h = st_pics.CELL[x[4:]]; u = np.clip(U[on], 0, 1); uv[on] = np.stack([(a + .75 + u[:, 0] * (w - 1.5)) / W, (b + h - .75 - u[:, 1] * (h - 1.5)) / H], 1)
        elif x == 'leaves' and on.any(): a, b, w, h = st_pics.CELL['spray']; u = np.clip((U[on] - .5) * 2, 0, 1); uv[on] = np.stack([(a + 1 + u[:, 0] * (w - 2)) / W, (b + h - 1 - u[:, 1] * (h - 2)) / H], 1)
    cut = np.isin(np.array(nm, object)[mt], ['leaves', 'pic:bars']); return dict(P=np.round(P * 1000).astype(np.int64), N=N, C=C, S=S, K=kind, U=uv, T=T[~cut], T2=T[cut])
def octa(n):
    """a way as two numbers -127..127"""
    n = n / np.maximum(np.abs(n).sum(1), 1e-9)[:, None]; o = n[:, [0, 2]].copy(); b = n[:, 1] < 0; s = np.where(o >= 0, 1., -1.); o[b] = ((1 - np.abs(o[:, ::-1])) * s)[b]; return np.round(o * 127).astype(np.int64)
def fronts():
    """the house fronts' ground floors (mods.py), looked at from straight before them: where a plate of 26 x 19 cm lies flat on the wall about the height of the door's head, and how far what belongs to them stands out below 1.6 m"""
    import mods; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh; o = {}
    for n, md in mods.MODS.items():
        if md['kind'] not in ('ground', 'floor'): continue
        k = Kit(lm=0, seed=3, small=.1); md['build'](k, md['w'], md['h']); m = k.done(); s = rtcs.EmbreeScene(); TriangleMesh(s, m['P'][m['T']].astype(np.float32)); d = .03; xs, ys = np.arange(d / 2, md['w'], d), np.arange(d / 2, min(md['h'], 3.6), d); X, Y = np.meshgrid(xs, ys); O = np.stack([X.ravel(), Y.ravel(), np.full(X.size, 6.)], 1).astype(np.float32); r = s.run(O, np.tile(np.array([0, 0, -1.], np.float32), (len(O), 1)), dists=np.full(len(O), 12., np.float32), output=1); z = np.where(r['primID'] >= 0, 6. - r['tfar'], -9.).reshape(X.shape); low = z[ys < 1.6]; out = float(np.clip(np.percentile(low.max(0), 90) if low.size else 0, 0, 2.5)); best = None; w, h = int(.27 / d), int(.20 / d)
        for i in range(int(1.85 / d), min(len(ys) - h, int(2.75 / d))):
            for j in range(1, len(xs) - w - 1):
                q = z[i:i + h, j:j + w]
                if q.max() - q.min() > .035 or q.max() < -.05 or q.max() > .9: continue
                c = abs(ys[i] + h * d / 2 - 2.25) * 1.2 + abs(xs[j] + w * d / 2 - md['w'] / 2) * .12 + max(0, q.max()) * .6
                if best is None or c < best[0]: best = (c, float(xs[j] + w * d / 2 - d / 2), float(ys[i] + h * d / 2 - d / 2), float(q.max()))
        if best is None and md['kind'] == 'ground': best = (0, .12, 2.3, float(np.clip(z[int(2.3 / d), 2:5].max(), 0, .3)))                       # (a shop open from side to side: on the pier it shares with its neighbour)
        o[n] = dict(out=round(out, 2), no=[round(v, 3) for v in best[1:]] if best else None)
    return o
def main(only=None):
    t0 = time.time(); D = '../kit/'; A = dict(pos=[], nor=[], col=[], share=[], kind=[], uv=[], idx=[]); info = {}; pal = {}; nv = ni = 0; tri = {}
    for name, (f, near, far) in SHAPES.items():
        if only and name not in only: continue
        L = []; n3 = []
        for q in (1, 0):
            b = bake(name, q); c = np.round(np.sqrt(b['C']) * 255).astype(int); st_ = 40 if name.startswith('dove') else 17 if name.startswith(('shrub', 'dome', 'thicket', 'skirt', 'bedg', 'tuft')) else 4; c = (c + st_ // 2) // st_ * st_; c = np.minimum(c, 255); ix = np.array([pal.setdefault(tuple(x), len(pal)) for x in c.tolist()]); T = np.concatenate([b['T'], b['T2']]); n3.append(len(T)); A['pos'].append(b['P']); A['nor'].append(octa(b['N'])); A['col'].append(ix); A['share'].append(np.round(np.sqrt(b['S']) * 255).astype(int)); A['kind'].append(b['K']); A['uv'].append(np.round(b['U'] * [st_pics.W * 4 - 1, st_pics.H * 4 - 1]).astype(int)); A['idx'].append(T.ravel()); L.append([nv, len(b['P']), ni, int(b['T'].size), int(b['T2'].size)]); nv += len(b['P']); ni += T.size
        info[name] = dict(at=L, near=near, far=far); tri[name] = n3
    if len(pal) > 255:                                                                             # (one byte says which paint: of more than 255 the two most alike become one, the rarer wearing the other's, until they are few enough)
        P_ = np.array(list(pal), float); n_ = np.bincount(np.concatenate(A['col']), minlength=len(P_)).astype(float); to = np.arange(len(P_)); D_ = np.linalg.norm(P_[:, None] - P_[None], axis=2); np.fill_diagonal(D_, 1e9); most = 0.
        for _ in range(len(P_) - 255): i, j = np.unravel_index(D_.argmin(), D_.shape); most = max(most, D_[i, j]); i, j = (i, j) if n_[i] >= n_[j] else (j, i); to[to == j] = i; n_[i] += n_[j]; D_[j] = D_[:, j] = 1e9
        left = np.unique(to); no_ = np.searchsorted(left, to); A['col'] = [no_[c] for c in A['col']]; pal = {tuple(int(v) for v in P_[i]): k for k, i in enumerate(left)}; print(f'{len(P_)} paints, those less than {most:.1f} apart made one')
    assert len(pal) < 256, len(pal); print({k: v for k, v in tri.items()}, len(pal), 'paints', nv, 'corners', round(time.time() - t0), 's'); body, at = bytearray(), {}; sz = {}
    def put(k, a, wide, step):
        a = np.concatenate(a).astype(np.int64); a = a.reshape(len(a), -1)
        if step: a = np.diff(a, axis=0, prepend=np.zeros((1, a.shape[1]), np.int64)); a = (a << 1) ^ (a >> 63)
        elif a.min() < 0: a = a & 255
        b = b''.join((a[:, c] >> (8 * w) & 255).astype(np.uint8).tobytes() for c in range(a.shape[1]) for w in range(2 if wide else 1)); assert a.max() < (65536 if wide else 256), k; at[k] = [len(body), len(a), a.shape[1], int(wide), int(step)]; body.extend(b); sz[k] = len(gzip.compress(b, 9))
    put('pos', A['pos'], 1, 1); put('nor', A['nor'], 0, 0); put('col', A['col'], 0, 0); put('share', A['share'], 0, 0); put('kind', A['kind'], 0, 0); put('uv', A['uv'], 1, 1); put('idx', A['idx'], 1, 1)
    j = json.dumps(dict(at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); r = gzip.compress(b'HNK2' + struct.pack('<I', len(j)) + j + bytes(body), 9, mtime=0); open(D + 'street-kit.bin', 'wb').write(r); st_pics.sheet().save(D + 'street.webp', quality=80, method=6, exact=True)
    json.dump(dict(shapes=info, paints=[list(p) for p in pal], cells=st_pics.CELL, sheet=[st_pics.W, st_pics.H], fronts=fronts(), walking=WALKING), open(D + 'street.json', 'w'), separators=(',', ':')); print({f: round(os.path.getsize(D + f) / 1e3, 1) for f in ('street-kit.bin', 'street.webp', 'street.json')}, 'kB', sz, round(time.time() - t0), 's')
if __name__ == '__main__': main(set(sys.argv[1].split(',')) if len(sys.argv) > 1 else None)
