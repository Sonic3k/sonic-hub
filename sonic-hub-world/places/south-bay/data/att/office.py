"""The floor he worked on at 2230 E Imperial Hwy, El Segundo (the east one of the two dark towers), as it was on 29 April 2021: its shapes, for glowpack.py.
Metres of the floor's own: x east from the inner face of the west glass, z south from that of the north glass, y up from the floor. In the South Bay's world the west glass lies at x 820.65, the north one at z -842.15.

SEEN in his pictures of that day (IMG_6727 ... 6747; the cameras were worked out against the glass's own grid: 30 panes of 1.83 m and two narrow ones, 1.16 m, along; 16 of 1.80 across): the corner room, the room behind glass beside it,
the bars and the pantry by the west glass, the sofas before the lifts, the passage behind the desks on the south side, his desk by the south glass, the tables and the little room with a curtain in the east. The seat plan on an easel by the
lifts (IMG_6739) gave the rest its place, to half a metre or so. GUESSED: the rooms no picture shows (the large one on the north side, the small ones round the lifts, what stands by the east glass), how the pantry lies, which way the doors
hang, where each lamp and duct runs away from the pictures. Names, what is written on boards, screens and sheets, the company's mark on the glass, makers' names: left out."""
import numpy as np, math
from kit import Kit as Kit_, rot, nrm
from office_mats import one
class Kit(Kit_):
    """(a plain thing's name is a shared material and its own colour)"""
    def add(g, P, N, U, T, mat, *a, **k):
        n, _, h = mat.partition('#'); n = one.get(n, n); return super().add(P, N, U, T, n + ('#' + h if h else ''), *a, **k)
L_, W_, SLAB, SILL, HEAD = 57.3, 31.1, 3.95, .65, 2.75
MX = [1.16 + 1.8327 * k for k in range(31)]; MZ = [1.15 + 1.8 * k for k in range(17)]
CX = [6.66 + 7.33 * k for k in range(7)]; CZ = [8.2, 15.2, 22.6]                                      # the columns' middles along the long sides and the short ones; a corner has its own
CORNERS = [(.92, 1.15), (56.38, 1.15), (.92, 29.95), (56.38, 29.95)]
PODS = [24.4 + 6.1 * k for k in range(-3, 6)]; ROWS = (24.60, 26.65, 28.72)                             # the spines of the desks along the south glass (the fourth: his), and where each row of them begins; a row is 2.05 deep, the last, 2.38, ends at the glass
NPODS = (22.7, 41.3, 47.4, 53.5); NROWS = (.10, 2.10, 4.10)
HIS = 3
AT = (820.65, 13.6, -842.15)                                                                          # where its corner lies in the South Bay's world; the floor over the street: the fourth (GUESSED from how high his eye was over Imperial's lanes in IMG_6737: 13.5 to 14.0 m)
rng = np.random.default_rng(29)

# ── things ──
def tri(g, a, b, c, mat): a, b, c = (np.array(q, float) for q in (a, b, c)); g.add(np.stack([a, b, c]), np.tile(nrm(np.cross(b - a, c - a)), (3, 1)), np.zeros((3, 2)), [[0, 1, 2]], mat)
def star(g, h, r=.31, mat='alu', dark='plastic'):
    """a chair's foot: five arms on castors, the post"""
    for k in range(5):
        a = math.radians(72 * k + 18); c, s = math.cos(a), math.sin(a); p = np.array([[0, .115, 0], [r * c, .075, r * s]]); n = np.array([-s, 0, c]) * .5; w0, w1 = .052, .034
        P = [p[0] - n * w0, p[1] - n * w1, p[1] + n * w1, p[0] + n * w0]; lo = [q - [0, .03, 0] for q in P]
        g.quad(P[3], P[2], P[1], P[0], mat); g.quad(lo[0], lo[1], P[1], P[0], mat); g.quad(lo[2], lo[3], P[3], P[2], mat)
        with g.at(r * c, 0, r * s, ry=float(rng.uniform(0, 360))): g.box(-.022, .002, -.028, .022, .058, .028, dark, skip='y')
    g.cyl((0, .09, 0), (0, h, 0), .025, mat, n=6, caps=False)
def bow(w, h, d, tilt, y0, nu=5, nv=5, round_=.2, thick=0.):
    """a chair's back as a bent sheet: w wide, h high, bent d deep, leaning tilt; its corners rounded by drawing the edge rows in"""
    def f(u, v): e = np.maximum(np.abs(v - .5) * 2 - (1 - round_), 0) / round_; k = 1 - .16 * e ** 2; x = (u - .5) * w * k; return np.stack([x, y0 + v * h, -math.tan(math.radians(tilt)) * v * h - d * (1 - (2 * u - 1) ** 2) - .02 * np.sin(v * math.pi) - thick])
    return f
def task(g, seat='blueseat', frame='frame', back='net', h=.47):
    """the chair at every desk: a mesh back in a pale grey frame, arms of the same, a blue seat (6727)"""
    star(g, h - .06)
    with g.at(0, h - .055, .01): g.box(-.245, 0, -.24, .245, .014, .23, frame, skip='Y'); g.box(-.25, .012, -.245, .25, .07, .235, seat, r=.026, skip='y')
    f = bow(.43, .50, .055, 11, h + .13)
    with g.at(0, 0, -.235):
        g.sheet(lambda u, v: f(u, v), 4, 3, back, two=back != 'net', lm=0); edge = [(0, 0), (0, .35), (0, .7), (.06, .97), (.35, 1), (.65, 1), (.94, .97), (1, .7), (1, .35), (1, 0), (.66, -.02), (.33, -.02)]
        q = np.array([f(np.array(u), np.array(v)) for u, v in edge]).reshape(-1, 3); g.tube(q, .018, frame, n=4, closed=True); g.tube([(0, h - .05, .06), (0, h + .02, -.05), (0, h + .22, -.115)], .026, frame, n=4, caps=False)
    for s in (-1, 1): g.tube([(s * .235, h - .04, -.03), (s * .315, h + .05, -.05), (s * .325, h + .20, -.06), (s * .30, h + .215, .16)], .015, frame, n=4)
def shell(g, mat, y, w=.43, dep=.42, back=.40, two=True):
    """a seat and back of one bent sheet"""
    prof = np.array([(dep * .52, -.012), (dep * .40, .006), (dep * .1, -.012), (-dep * .28, -.012), (-dep * .43, .03), (-dep * .50, .12), (-dep * .56, back * .62), (-dep * .62, back)])
    def f(u, v): i = v * (len(prof) - 1); k = np.clip(i.astype(int), 0, len(prof) - 2); t = i - k; p = prof[k] * (1 - t)[..., None] + prof[k + 1] * t[..., None]; c = (2 * u - 1); ww = w * (1 - .10 * np.clip(v - .62, 0, 1) / .38 - .06 * np.clip(.18 - v, 0, 1) / .18); return np.stack([c * ww / 2, y + p[..., 1] + .022 * c ** 2 * (v < .7), p[..., 0] + .035 * c ** 2 * (v > .45)])
    g.sheet(lambda u, v: f(u, v)[:, ::-1], 4, 7, mat, two=two, lm=0)
def sled(g, y, w=.40, dep=.40, spread=.05, rail=True, r=.0065):
    """legs of thin bright bar: a loop on either side, a foot rail (6734)"""
    a, b = w / 2, dep / 2
    for s in (-1, 1): g.tube([(s * a * .8, y - .02, b * .7), (s * (a + spread * .4), .012, b + spread), (s * (a + spread * .4), .012, -b - spread), (s * a * .8, y - .02, -b * .7)], r, 'chrome', n=5, caps=False)
    if rail: q = y * .36; k = .8 + (1 - .36) * .25; g.cyl((-a * 1.0, q, b * k + .02), (a * 1.0, q, b * k + .02), r, 'chrome', n=5, caps=False); g.cyl((-a, q, -b * k - .02), (a, q, -b * k - .02), r, 'chrome', n=5, caps=False)
def barchair(g, mat='whitesh'): shell(g, mat, .765); sled(g, .765)
def cafe(g, mat='whitesh'): shell(g, mat, .455, w=.45, dep=.44, back=.38); sled(g, .455, .42, .42, .03, rail=False)
def lounge(g, m='orange', tray=True):
    """the orange chair in the corner room: a deep shell on a four-legged foot, a little tray on its arm (6736)"""
    for k in range(4):
        with g.at(ry=45 + 90 * k): g.tube([(.03, .20, 0), (.20, .10, 0), (.36, .025, 0)], .016, 'chrome', n=5)
    g.cyl((0, .16, 0), (0, .34, 0), .03, 'chrome', n=7); g.box(-.30, .33, -.24, .30, .44, .30, m, r=.045)
    f = bow(.62, .60, .16, 17, .42, round_=.35)
    with g.at(0, 0, -.16): g.sheet(lambda u, v: f(u, v), 6, 5, m, two=True, lm=0); g.net(np.moveaxis(f(*np.meshgrid(np.linspace(.22, .78, 4), np.linspace(.02, .34, 3))), 0, -1) + [0, 0, .012], 'mesh', 0)
    for s in (-1, 1): g.tube([(s * .30, .40, .22), (s * .345, .56, .16), (s * .34, .60, -.10), (s * .30, .66, -.26)], .026, m, n=6)
    if not tray: return
    g.cyl((.36, .56, .10), (.42, .66, .16), .012, 'chrome', n=5)
    with g.at(.44, .665, .20): g.lathe([(0.001, 0), (.165, 0), (.17, .008), (.165, .016), (.001, .016)], 'greytop', 14, sharp=(1, 3))
def monitor(g, w=.53, h=.31, y=.13, stand=True, on=False):
    g.box(-w / 2, y, -.022, w / 2, y + h, .0, 'plastic'); g.quad((-w / 2 + .012, y + .016, .0012), (w / 2 - .012, y + .016, .0012), (w / 2 - .012, y + h - .012, .0012), (-w / 2 + .012, y + h - .012, .0012), 'screen')
    if stand: g.box(-.03, .01, -.045, .03, y + .1, -.022, 'plastic'); g.box(-.115, 0, -.10, .115, .012, .07, 'plastic', skip='y')
def phone(g):
    with g.at(rx=-24): g.box(-.10, .035, -.09, .10, .055, .10, 'plastic'); g.box(-.095, .055, -.085, -.04, .082, .085, 'plastic', skip='y'); g.quad((-.02, .0565, -.03), (.085, .0565, -.03), (.085, .0565, -.08), (-.02, .0565, -.08), 'screen')
    g.box(-.09, 0, -.07, .09, .05, .02, 'plastic')
def pedestal(g):
    """the white drawers under a desk with a striped cushion to sit on (6727)"""
    g.box(-.20, .02, -.27, .20, .56, .27, 'lam', skip='yY'); g.box(-.196, .56, -.265, .196, .60, .265, 'cushion', skip='y')
    for y in (.30, .43): g.quad((-.19, y, .2712), (.19, y, .2712), (.19, y + .005, .2712), (-.19, y + .005, .2712), 'seam')
def bin_(g): g.lathe([(.14, 0), (.17, .36), (.175, .37), (.16, .37), (.13, .02), (.001, .02)], 'binm', 12, sharp=(1, 2, 3, 4))

def cubicle(g, dx, his=False, last=False, dep=2.05, w=2.5, seed=0):
    """one place among the desks. Here x runs from the spine (0) towards the way in (w), z along the row from 0 (the side towards the middle of the floor) to dep; at the glass if `last`. dx: which way it opens (1 east of the spine, -1 west)"""
    r = np.random.default_rng(900 + seed); s = dx; X = lambda a, b: (min(s * a, s * b), max(s * a, s * b)); T = .74
    def bx(a, y0, z0, b, y1, z1, m, **k): p, q = X(a, b); g.box(p, y0, z0, q, y1, z1, m, **k)
    # the low wall between one place and the next: white below, cloth above in pale cloth, here and there a yellow sheet; its end stands by the way in
    bx(.04, 0, -.03, 2.42, .98, .03, 'lam'); bx(.04, .98, -.025, 2.42, 1.33, .025, 'panel'); bx(.04, 1.33, -.032, 2.45, 1.35, .032, 'cap'); bx(2.42, 0, -.045, 2.455, 1.355, .045, 'endc')
    if r.random() < .55: a = r.uniform(.7, 1.5); bx(a, 1.0, -.028, a + .33, 1.32, .028, 'yellowcl')
    for lo, hi in (((.0, 0, -.04), (2.46, 1.35, .04)), ((.04, 0, .04), (.80, .75, dep - .06)), ((.79, 0, (dep - .67) if last else .04), (2.12, .75, (dep - .06) if last else .60))): p, q = X(lo[0], hi[0]); g.solid((p, lo[1], lo[2]), (q, hi[1], hi[2]))
    # the desk: along the spine and back along the glass (or the low wall), white
    bx(.04, T - .03, .04, .79, T, dep - .06, 'lam', r=.003, skip='')
    a, b = (dep - .67, dep - .06) if last else (.04, .60); bx(.79, T - .03, a, 2.12, T, b, 'lam', r=.003)
    # the open shelves that carry its end, by the way in (6728)
    p0, p1 = 1.22, 2.10
    for x in (p0, p1): bx(x - .012, .05, a + .02, x + .012, T - .03, b - .02, 'lam')
    for y in (.05, .29, .52): bx(p0, y, a + .02, p1, y + .02, b - .02, 'lam')
    bx(p0, .07, (b - .03) if last else (a + .02), p1, T - .03, (b - .02) if last else (a + .03), 'lam'); bx(p0 - .01, 0, a + .04, p1, .05, b - .04, 'kick')
    zc = .5 * dep if not last else .82; ry = 90 if s < 0 else -90                                       # (his face to the spine)
    with g.at(s * .42, 0, .34 if last else dep - .36, ry=ry): pedestal(g)
    if r.random() < .95 or his:
        with g.at(s * .27, T, zc + .05, ry=-ry + r.uniform(-9, 9)): monitor(g)
        if r.random() < .55 and not his:
            with g.at(s * .30, T, zc - .52, ry=-ry + 14 * s): monitor(g)
    if r.random() < .9 or his:
        with g.at(s * .25, T, zc + .52, ry=-ry - 12): phone(g)
    if r.random() < .8 or his: bx(.42, .02, dep - .34, .86, .42, dep - .15, 'pc', r=.004)
    with g.at(s * (1.18 + r.uniform(-.12, .35)), 0, zc + r.uniform(-.12, .12), ry=ry + 180 + r.uniform(-35, 35)): task(g)
    if r.random() < .5 and not his:                                                                 # (what lies about: files, a box, a cup)
        x = r.uniform(1.3, 1.9); z = (a + b) / 2; m = ('paper', 'kraft', 'binderb', 'redbox')[int(r.integers(4))]; bx(x, T, z - .1, x + r.uniform(.16, .3), T + r.uniform(.04, .22), z + .12, m, r=.003)
    if r.random() < .35:
        with g.at(s * r.uniform(.45, .7), T, zc - .3): g.lathe([(.032, 0), (.04, .1), (.036, .1), (.03, .008), (.001, .008)], ('mugw', 'mugr', 'steel')[int(r.integers(3))], 10)

def spine(g, z0, z1, x=0):
    g.solid((x - .05, 0, z0 - .05), (x + .05, 1.33, z1 + .05))
    """the wall the desks stand against: grey metal below, pale cloth, a rail for things that hang, its white cap (6727, 6744)"""
    g.box(x - .035, 0, z0, x + .035, .70, z1, 'steelgr'); g.box(x - .035, .70, z0, x + .035, 1.30, z1, 'panel'); g.box(x - .042, 1.30, z0 - .01, x + .042, 1.335, z1 + .01, 'cap'); g.box(x - .038, .04, z0, x + .038, .13, z1, 'cap'); g.box(x - .042, 0, z1, x + .042, 1.335, z1 + .05, 'cap'); g.box(x - .042, 0, z0 - .05, x + .042, 1.335, z0, 'cap')
    for z in np.arange(z0 + .9, z1, 1.0): g.box(x - .037, .70, z, x + .037, 1.30, z + .006, 'seam')

def duct(g, P, r, mat='duct', n=16, rings=1.2, lm=6):
    """a round duct along points; a dark band where two lengths meet"""
    P = np.asarray(P, float); g.tube(P, r, mat, n=n, lm=lm, caps=True)
    for a, b in zip(P, P[1:]):
        d = b - a; l = np.linalg.norm(d)
        if l < 1.6: continue
        for t in np.arange(rings, l - .4, rings * 1.7): p = a + d / l * t; g.cyl(p - d / l * .03, p + d / l * .03, r + .008, 'band', n=n, caps=False)
def diffuser(g, x, y, z, r=.30):
    """a round mouth of the air, a dish hung under a bent duct (6740)"""
    with g.at(x, y, z): g.lathe([(.001, 0), (r * .62, 0), (r * .66, .02), (r, .035), (r, .05), (r * .7, .09), (r * .6, .16)], 'greyp', 20, sharp=(1, 2, 3, 4))
def strip(g, x, y, z, l=1.22, along='x', on=True, name='strip'):
    """a lamp in a grey case hung on wires, its underside alight (6747, 6734)"""
    a, b = (l / 2, .075) if along == 'x' else (.075, l / 2); g.box(x - a, y, z - b, x + a, y + .06, z + b, 'greyp', skip='y'); g.quad((x - a, y, z - b), (x + a, y, z - b), (x + a, y, z + b), (x - a, y, z + b), 'stripl' if on else 'cap', lm=0)
    if on: g.lamp(name, 1, (x - a, y - .004, z - b), (2 * a, 0, 0), (0, 0, 2 * b))
    for s in (-1, 1): p = (x + s * a * .8, z) if along == 'x' else (x, z + s * b * .8); g.box(p[0] - .003, y + .06, p[1] - .003, p[0] + .003, SLAB, p[1] + .003, 'greyp', skip='yY')
def tray(g, x0, x1, y, z, w=.46):
    """the wires' basket under the slab, full of blue ones (6729, 6738)"""
    g.box(x0, y + .02, z - w / 2 + .04, x1, y + .10, z + w / 2 - .12, 'bluew'); g.box(x0, y + .02, z + w / 2 - .12, x1, y + .07, z + w / 2 - .03, 'palew')
    for zz in (-w / 2, -w / 4, 0, w / 4, w / 2): g.box(x0, y, z + zz - .003, x1, y + .006, z + zz + .003, 'zincd')
    for zz in (-w / 2, w / 2): g.box(x0, y + .10, z + zz - .003, x1, y + .106, z + zz + .003, 'zincd')
    for x in np.arange(x0, x1, .30): g.box(x - .003, y - .004, z - w / 2, x + .003, y, z + w / 2, 'zincd'); 
    for x in np.arange(x0 + .6, x1, 2.4): g.box(x - .02, y - .045, z - w / 2 - .1, x + .02, y - .005, z + w / 2 + .1, 'zinc'); [g.box(x - .005, y - .02, z + q - .005, x + .005, SLAB, z + q + .005, 'zinc') for q in (-w / 2 - .07, w / 2 + .07)]
def glassfront(g, x0, x1, z, side, y1=2.62, doors=(), step=1.25, frame='alul', head=.13, base=.0, mat='pane'):
    """a room's front of glass between floor and head, seen from both sides; doors: where a leaf's pull stands. side: 1 the passage lies to the south"""
    g.solid((x0, 0, z - .04), (x1, y1, z + .04)); g.box(x0, y1, z - .05, x1, y1 + head, z + .05, frame); g.box(x0, 0, z - .03, x1, .035, z + .03, frame); n = max(1, round((x1 - x0) / step)); X = np.linspace(x0, x1, n + 1)
    for x in X: g.box(x - (.022 if x in (X[0], X[-1]) else .004), .035, z - .022, x + (.022 if x in (X[0], X[-1]) else .004), y1, z + .022, frame if x in (X[0], X[-1]) else 'joint')
    g.quad((x0, .035, z), (x1, .035, z), (x1, y1, z), (x0, y1, z), mat, lm=0, two=True)
    for x in doors: g.cyl((x, .55, z + side * .055), (x, 1.75, z + side * .055), .013, 'steel', n=7); g.cyl((x, .55, z - side * .055), (x, 1.75, z - side * .055), .013, 'steel', n=7)
def wall(g, x0, z0, x1, z1, y1=SLAB, mat='white', t=.12, mats=None, holes=()):
    g.solid((min(x0, x1) - (t / 2 if x0 == x1 else 0), 0, min(z0, z1) - (t / 2 if z0 == z1 else 0)), (max(x0, x1) + (t / 2 if x0 == x1 else 0), y1, max(z0, z1) + (t / 2 if z0 == z1 else 0)))
    """a wall of plaster from (x0, z0) to (x1, z1), t thick, square to the glass"""
    if abs(x1 - x0) > abs(z1 - z0): g.box(x0, 0, z0 - t / 2, x1, y1, z0 + t / 2, mat, mats=mats)
    else: g.box(x0 - t / 2, 0, z0, x0 + t / 2, y1, z1, mat, mats=mats)
def screen_(g, w, h): g.box(-w / 2, -h / 2, 0, w / 2, h / 2, .05, 'plastic', mats={'Z': 'screen'})
def column(g, x, z, a=.76, b=.76, y1=SLAB):
    g.box(x - a / 2, 0, z - b / 2, x + a / 2, y1, z + b / 2, 'slab', r=.012, skip='yY', solid=True)
def ceilingtiles(g, x0, z0, x1, z1, y=2.92, step=1.22, lamps=True):
    """the closed ceilings of the rooms: white sheets, a dark line between them, round lamps let in (6736, 6738)"""
    g.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), 'tilec')
    for z in np.arange(z0 + step / 2, z1, step): g.box(x0, y - .003, z - .004, x1, y, z + .004, 'seam', skip='Y')
    for x in np.arange(x0 + step, x1, step * 2): g.box(x - .004, y - .003, z0, x + .004, y, z1, 'seam', skip='Y')
    if lamps:
        for x in np.arange(x0 + 1.2, x1 - .6, 2.4):
            for z in np.arange(z0 + 1.3, z1 - .6, 2.4):
                with g.at(x, y - .004, z): g.disc(.075, 0, 'downl', 14, up=False); g.lathe([(.075, -.004), (.095, -.004), (.095, .004)], 'cap', 14)
                g.lamp('down', 0, (x, y - .05, z), r=.05)

# ── the floor's shell: slab, beams, glass, sills, columns ──
def shell_(g):
    with g.light(9):
        # the floor: polished concrete where one walks, carpet among the desks and in the rooms
        for x0, z0, x1, z1, m in FLOORS: g.panel((x0, 0, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, m, uv0=(x0, -z1), step=4 if m == 'polished' else 6, turn=m == 'streaks')
    with g.light(6):
        g.panel((0, SLAB, 0), (1, 0, 0), (0, 0, 1), L_, W_, 'slab', uv0=(0, 0), step=5)
        for x in CX: g.box(x - .24, SLAB - .56, .1, x + .24, SLAB, W_ - .1, 'slab', skip='Y')                # beams across, on the columns, and one between each two
        for x in [3.0] + [a + 3.665 for a in CX]: g.box(x - .15, SLAB - .42, .1, x + .15, SLAB, W_ - .1, 'slab', skip='Y')
        for z in (.63, 30.47): g.box(0, SLAB - .62, z - .33, L_, SLAB - .001, z + .33, 'slab', skip='Y')
        for x in (.6, L_ - .6): g.box(x - .3, SLAB - .62, .96, x + .3, SLAB - .002, W_ - .96, 'slab', skip='Y')
    for x in CX: column(g, x, .68); column(g, x, W_ - .62)
    for z in CZ: column(g, .92, z); column(g, L_ - .92, z)
    for x, z in CORNERS: column(g, x, z)
    # the glass on its four sides: the sill's white board and black rail, the bronze bars, the white box of the blinds over it
    def side(o, u, n, W, M, blind):
        """o: the left lower corner of a side as one stands inside facing it, u to the right, n out of the room"""
        o, u, n = (np.array(q, float) for q in (o, u, n)); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = u, (0, 1, 0), -n, o
        with g.at(m=m):
            g.box(0, 0, -.02, W, SILL - .10, .06, 'white', skip='yz'); g.box(0, SILL - .10, -.10, W, SILL, .10, 'bronze', skip='z'); g.box(0, 0, .06, W, .10, .075, 'cap', skip='yz')
            g.box(0, HEAD, -.10, W, HEAD + .07, .08, 'bronze', skip='z'); g.box(0, HEAD + .07, -.02, W, HEAD + .42, .13, 'cap', skip='z'); g.box(0, HEAD + .42, -.08, W, SLAB, .02, 'slab', skip='zxX'); g.quad((0, SILL, -.06), (W, SILL, -.06), (W, HEAD, -.06), (0, HEAD, -.06), 'glass', lm=0)
            for x in M: g.box(x - .032, SILL, -.10, x + .032, HEAD, .05, 'bronze', skip='yY')
            for x in (0, W): g.box(x - .05, SILL, -.10, x + .05, HEAD, .05, 'bronze', skip='yY')
            E = [0, *M, W]
            for a, b, h in zip(E, E[1:], blind):
                if h > .05: g.quad((a + .012, HEAD - h, .06), (b - .012, HEAD - h, .06), (b - .012, HEAD + .02, .06), (a + .012, HEAD + .02, .06), 'shade', two=True); g.box(a + .012, HEAD - h - .03, .052, b - .012, HEAD - h, .068, 'shadebar')
    r = np.random.default_rng(4); south = [1.42 if r.random() < .75 else r.choice([.55, 1.0, 1.75]) for _ in range(32)]; south[13 + 1] = 1.42; south[13] = 1.30; south[12] = .62      # (6727: the blinds by his desk hang to 1.3 m, the next one west shorter)
    side((L_, 0, W_), (-1, 0, 0), (0, 0, 1), L_, [L_ - x for x in MX[::-1]], south[::-1])
    side((0, 0, 0), (1, 0, 0), (0, 0, -1), L_, MX, [.0] * 6 + [.35] * 10 + [.8 if r.random() < .4 else .3 for _ in range(16)])
    side((0, 0, W_), (0, 0, -1), (-1, 0, 0), W_, [W_ - z for z in MZ[::-1]], [0.] * 18)
    side((L_, 0, 0), (0, 0, 1), (1, 0, 0), W_, MZ, [.72 if r.random() < .8 else .3 for _ in range(18)])
FLOORS = [(0, 0, 17.3, 8.4, 'ribbed'), (17.3, 0, 25.6, 6.4, 'streaks'), (25.6, 0, 37.9, 6.4, 'greycar'), (37.9, 0, L_, 6.4, 'streaks'), (0, 8.4, 13.5, 24.6, 'polished'), (13.5, 8.4, 17.3, 12.02, 'polished'), (17.3, 6.4, 44.0, 12.02, 'polished'), (23.02, 12.02, 25.6, 17.7, 'polished'),
          (13.5, 18.4, 44.0, 24.6, 'polished'), (44.0, 6.4, L_, 11.7, 'polished'), (44.0, 11.7, 44.4, 17.0, 'polished'), (44.4, 11.7, 49.1, 17.0, 'greycar'), (49.1, 11.7, L_, 17.0, 'streaks'), (44.0, 17.0, L_, 24.6, 'polished'), (0, 24.6, L_, W_, 'streaks')]

# ── the rooms ──
def corner(g):
    """the room in the north-west corner (6736): lounge chairs by the west glass, a round low table, a desk to walk at, sheets of paper stuck on the glass"""
    Z = 8.42; ceilingtiles(g, .95, .95, 9.74, Z - .06, 2.92)
    for a in ((.0, 0, .95, Z), (.95, 0, 9.74, .95)): g.quad((a[0], 3.02, a[1]), (a[2], 3.02, a[1]), (a[2], 3.02, a[3]), (a[0], 3.02, a[3]), 'cap')
    g.box(.1, 0, 7.76, 1.34, 3.0, 8.60, 'white', skip='y', solid=True); wall(g, 5.40, Z, 9.8, Z); g.box(1.30, 2.84, Z - .06, 5.42, SLAB, Z + .06, 'white', skip='Y'); g.box(.1, 2.84, Z + .06, 5.42, 3.0, Z + .20, 'cap'); g.box(1.34, 2.60, Z - .06, 5.40, 2.84, Z + .08, 'alul')
    g.box(3.69, 3.02, Z + .06, 4.65, 3.38, Z + .075, 'cap'); [g.box(3.72, y, Z + .074, 4.62, y + .013, Z + .08, 'grille') for y in np.arange(3.045, 3.35, .027)]                # (the air's grille over the head)
    def leaf(m, w):
        """one leaf of the folding wall: a frame of pale metal round a pane, standing in the plane m"""
        with g.at(m=m): g.box(0, .01, -.022, .065, 2.59, .022, 'alul'); g.box(w - .065, .01, -.022, w, 2.59, .022, 'alul'); g.box(.065, .01, -.022, w - .065, .11, .022, 'alul'); g.box(.065, 2.50, -.022, w - .065, 2.59, .022, 'alul'); g.quad((.065, .11, 0), (w - .065, .11, 0), (w - .065, 2.50, 0), (.065, 2.50, 0), 'pane', two=True, lm=0)
    for k in range(4):                                                                                          # (four of them folded back at the west end, one shut in the east)
        m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = (0, 0, -1), (0, 1, 0), (1, 0, 0), (1.40 + .062 * k, 0, Z + .10); leaf(m, 1.05)
    m = np.eye(4); m[:3, 3] = (4.20, 0, Z); leaf(m, 1.18); g.solid((1.36, 0, 7.45), (1.64, 2.6, 8.55)); g.solid((4.20, 0, Z - .04), (5.40, 2.6, Z + .04)); g.box(4.225, .98, Z + .02, 4.245, 1.10, Z + .06, 'steel'); g.box(4.225, 1.03, Z + .05, 4.35, 1.05, Z + .065, 'steel')
    g.box(1.34, 0, Z - .04, 4.20, .012, Z + .04, 'steel')
    with g.at(.72, 2.04, 8.601): screen_(g, 1.12, .66)
    wall(g, 9.8, .1, 9.8, Z, mats={'x': 'white', 'X': 'white'})
    for x, z, ry in ((1.25, 4.45, 62), (1.55, 6.35, 100)):
        with g.at(x, 0, z, ry=ry): lounge(g)
    for x, z, ry in ((.72, 5.25, 95), (1.75, 7.35, 150), (4.5, 5.0, -70)):
        with g.at(x, 0, z, ry=ry): cafe(g)
    with g.at(1.70, 0, 5.12, ry=12):                                                                       # the bent metal side table
        g.box(-.26, .50, -.17, .26, .512, .17, 'alu', r=.004); g.box(-.262, 0, -.17, -.25, .512, .17, 'alu'); g.tube([(.24, .50, -.14), (.26, .03, -.14)], .010, 'alu', n=5); g.tube([(.24, .50, .14), (.26, .03, .14)], .010, 'alu', n=5)
    with g.at(3.26, 0, 4.18):                                                                              # the round table, low, on a bright foot
        g.lathe([(.001, .395), (.60, .395), (.625, .405), (.625, .415), (.60, .425), (.001, .425)], 'lam', 40, sharp=(1, 2, 3, 4), lm=12)
        for k in range(4):
            with g.at(ry=45 + 90 * k): g.tube([(.04, .37, 0), (.20, .30, 0), (.46, .02, 0)], .014, 'chrome', n=6)
        with g.at(.36, .425, .02, ry=-14): g.box(-.17, 0, -.14, .17, .012, .14, 'purple'); [g.box(*q, 'purple') for q in ((-.17, .012, -.14, .17, .24, -.13), (-.17, .012, .13, .17, .24, .14), (-.17, .012, -.13, -.16, .24, .13), (.16, .012, -.13, .17, .24, .13))]; g.box(-.12, .2, -.1, .1, .255, .08, 'kraft')
    with g.at(3.42, 0, 1.55):                                                                              # the desk to walk at
        g.box(-1.15, 1.10, -.42, 1.15, 1.13, .36, 'greytop', r=.006)
        for x in (-.42, .52): g.box(x - .04, 0, -.05, x + .04, 1.10, .03, 'alul'); g.box(x - .05, 0, -.42, x + .05, .06, .46, 'alul', r=.01)
        g.box(-.42, .50, -.03, .52, .60, .01, 'alul'); g.box(-.27, .02, -.55, .37, .13, .95, 'plastic', r=.01); g.box(-.22, .131, -.40, .32, .135, .92, 'belt'); g.box(-.27, .13, -.62, .37, .28, -.40, 'silverp', r=.01); g.box(-.75, 1.13, -.36, .20, 1.52, -.345, 'lam')
    with g.at(3.3, 2.92, 4.9): g.box(-.19, -.16, -.15, .19, -.05, .15, 'cap', r=.02); g.cyl((0, -.05, 0), (0, 0, 0), .03, 'cap', n=8)
    # sheets on the glass, on the column, what is stuck on them; what they say is not told
    r = np.random.default_rng(12)
    def sheet_(m, z0, w, y0, y1, notes=0, big=()):
        with g.at(m=m):
            g.quad((z0, y0, 0), (z0 + w, y0, 0), (z0 + w, y1, 0), (z0, y1, 0), 'sheetp', two=True)
            for k in range(notes): a, b = z0 + .05 + r.random() * (w - .16), y0 + .08 + (k // 4) * .125 + r.uniform(-.02, .02); g.quad((a, b, .004), (a + .076, b, .004), (a + .076, b + .076, .004), (a, b + .076, .004), 'note#' + ('d8d2c4', 'd8d2c4', 'd8d2c4', 'd8d2c4', 'c8372c', 'e9d53c', '3aa7dc')[int(r.integers(7))], lm=0)
    west = np.eye(4); west[:3, 0], west[:3, 1], west[:3, 2], west[:3, 3] = (0, 0, -1), (0, 1, 0), (1, 0, 0), (.12, 0, 0)
    for z, w, y0, y1, n_ in ((6.60, .62, 1.30, 2.22, 12), (5.55, .64, 1.28, 2.20, 14), (4.62, .62, 1.30, 2.24, 16), (3.55, .62, 1.32, 2.26, 18), (2.80, .60, 1.34, 2.22, 14)): sheet_(west, -z, w, y0, y1, n_)
    north = np.eye(4); north[:3, 3] = (0, 0, .13)
    for x, w, y0, y1, n_ in ((1.80, .58, 1.28, 2.06, 3), (2.55, .62, .92, 2.0, 4)): sheet_(north, x, w, y0, y1, n_)
    col = np.eye(4); col[:3, 3] = (0, 0, 1.535); sheet_(col, .62, .56, 1.12, 1.92, 3)
    # the other half of it, as the seat plan has it: a table with six chairs (GUESSED: their kind)
    table(g, 7.3, 3.3, 2.7, 1.15, 0)
    for x, z, ry in ((6.4, 2.35, 180), (7.3, 2.35, 176), (8.2, 2.35, 184), (6.4, 4.25, 0), (7.3, 4.25, 5), (8.2, 4.25, -4)):
        with g.at(x, 0, z, ry=ry + 180): task(g)
    with g.at(9.735, 1.55, 3.3, ry=-90): screen_(g, 1.65, .95)
def table(g, x, z, l, w, ry, top='darktop', y=.74):
    """a long table: a dark top on two white columns (6738)"""
    with g.at(x, 0, z, ry=ry):
        g.solid((-l / 2, 0, -w / 2), (l / 2, y, w / 2)); g.box(-l / 2, y - .03, -w / 2, l / 2, y, w / 2, top, r=.006); k = l / 2 - .62
        for s in (-k, k): g.box(s - .05, .05, -.17, s + .05, y - .03, .17, 'lam', r=.01); g.box(s - .045, 0, -w * .40, s + .045, .05, w * .40, 'lam', r=.012)
def glassroom(g):
    """the room behind glass beside it (6738): a yellow wall with a wide screen, a dark table, mesh chairs"""
    Z, X0, X1 = 7.86, 9.86, 17.24; ceilingtiles(g, X0, .95, X1, Z - .07, 2.92, 1.22); g.quad((X0, 3.02, 0), (X1, 3.02, 0), (X1, 3.02, .95), (X0, 3.02, .95), 'cap')
    glassfront(g, X0, X1, Z, 1, y1=2.70, doors=(11.72, 11.86), step=1.23, head=.16); g.box(X0, 2.86, Z - .06, X1, SLAB, Z + .06, 'white'); wall(g, 17.3, .1, 17.3, Z, mats={'x': 'yellow', 'X': 'white'}); g.box(17.225, .0, .2, 17.24, .10, Z - .1, 'cap')
    for y in (.95, 2.38): g.box(17.236, y, .2, 17.2405, y + .006, Z - .1, 'seam')
    with g.at(17.185, 1.62, 4.1, ry=-90): screen_(g, 2.35, .92)
    g.box(17.20, .98, 5.35, 17.24, 1.16, 5.65, 'cap')
    table(g, 13.35, 3.75, 3.7, 1.35, 0)
    for k, x in enumerate((12.0, 12.95, 13.9, 14.8)):
        for z, a in ((2.62, 0), (4.88, 180)):
            with g.at(x + .1 * math.sin(k * 5 + z), 0, z + .06 * math.cos(k * 3), ry=a + 14 * math.sin(k * 7 + z)): task(g, 'darkseat', 'frame')
    with g.at(11.0, 0, 3.75, ry=90): task(g, 'darkseat')
    with g.at(12.6, 2.92, 4.7): g.box(-.21, -.20, -.16, .21, -.07, .16, 'greyp', r=.02); g.cyl((0, -.07, 0), (0, 0, 0), .03, 'cap', n=8)
def lounge_(g):
    """the open side by the west glass (6734): the two long bars, white and dark, tables with white chairs, the screen on the column, blue and red ledges under the glass"""
    def bar(x0, z0, x1, z1, m, y=1.07): g.solid((x0, 0, z0), (x1, y, z1)); g.box(x0, y - .10, z0, x1, y, z1, m, r=.003); g.box(x0, 0, z0, x1, y - .10, z0 + .10, m); g.box(x0, 0, z1 - .10, x1, y - .10, z1, m)
    bar(3.22, 16.12, 4.12, 18.05, 'lam'); bar(3.16, 13.86, 4.10, 16.09, 'darkwood')
    for z, x, ry, m in ((17.40, 4.42, -90, 0), (16.62, 4.44, -84, 0), (15.35, 4.40, -92, 0), (14.45, 4.42, -88, 0), (17.5, 2.92, 86, 1), (16.7, 2.90, 95, 1), (15.4, 2.88, 90, 1), (14.4, 2.90, 84, 1)):
        with g.at(x, 0, z, ry=ry): barchair(g, 'whitesh' if not (m and z < 16) else 'tansh')
    def round_(x, z, r=.52, legs=()):
        g.solid((x - r * .8, 0, z - r * .8), (x + r * .8, .74, z + r * .8))
        with g.at(x, 0, z):
            g.lathe([(.001, .715), (r - .02, .715), (r, .728), (r - .01, .742), (.001, .742)], 'lam', 32, sharp=(1, 2, 3), lm=12); g.cyl((0, .02, 0), (0, .715, 0), .035, 'plastic', n=8); g.lathe([(.001, .0), (.26, .0), (.26, .012), (.05, .03), (.001, .03)], 'plastic', 20, sharp=(1, 2))
            for a in legs:
                with g.at(ry=a): 
                    with g.at(0, 0, r + .18, ry=180): cafe(g)
    round_(1.42, 17.55, .56, (105, 160, 20)); round_(1.45, 12.05, .5, (60, 175, 290)); round_(2.4, 22.0, .5, (30, 140, 260)); round_(5.7, 20.9, .5, (70, 190, 310)); round_(9.0, 18.4, .5, (10, 120, 240)); round_(9.1, 22.0, .5, (50, 170, 285)); round_(1.45, 9.9, .5, (80, 200, 320))
    with g.at(1.345, 1.62, 15.2, ry=90): g.box(-.62, -.62, -.04, .62, .52, 0, 'darkwood'); screen_(g, 1.18, .68)
    for z0, z1, m in ((8.7, 10.6, 'sky'), (10.6, 11.9, 'red'), (11.9, 13.6, 'sky'), (13.6, 14.7, 'red')): g.box(.09, SILL + .001, z0, .52, SILL + .035, z1, m); g.box(.10, .46, z0 + .02, .50, SILL, z1 - .02, 'white')
    for x, z in ((2.64, 12.2), (4.67, 11.87), (2.66, 16.47), (6.4, 16.3), (9.4, 19.4), (4.4, 21.2)): g.cyl((x, 2.62, z), (x, 2.92, z), .13, 'cap', n=18); g.cyl((x, 2.92, z), (x, SLAB, z), .008, 'greyp', n=5)   # (loudspeakers, hung)
def pantry(g):
    """the coffee corner (6732, 6733): two counters at a right angle against grey boards; GUESSED: that it lies here, between the bars and the core"""
    X0, X1, Z0, Z1 = 6.1, 13.02, 10.95, 14.95; g.box(X0, 0, Z0 - .12, X1 + .12, 3.0, Z0, 'greyboard', mats={'Z': 'greyboard', 'z': 'white', 'Y': 'white'}); g.box(X1, 0, Z0, X1 + .12, 3.0, Z1, 'greyboard', mats={'X': 'white', 'Z': 'white', 'Y': 'white'})
    for x in (7.4, 8.7, 10.0, 11.3): g.box(x, .95, Z0, x + .003, 3.0, Z0 + .002, 'seam')
    for z in (12.2, 13.5): g.box(X1 - .002, .95, z, X1, 3.0, z + .003, 'seam')
    for a in ((8.2, Z0, X1, Z0 + .66), (X1 - .66, Z0 + .66, X1, 13.95)): g.box(a[0], .10, a[1], a[2] - (.0 if a[3] == 13.95 else 0), .89, a[3] - (.03 if a[3] < 12 else 0), 'lam'); g.box(a[0] - (.02 if a[3] < 12 else .03), .89, a[1], a[2], .93, a[3] + (.0 if a[3] < 12 else .02), 'lam', r=.004)
    g.box(8.24, 0, Z0 + .02, X1 - .70, .10, Z0 + .56, 'kick'); g.box(X1 - .56, 0, Z0 + .6, X1 - .02, .10, 13.92, 'kick')
    for x in (9.15, 10.1, 11.05): g.box(x, .12, Z0 + .628, x + .004, .885, Z0 + .632, 'seam')
    for z in (12.35, 13.15): g.box(X1 - .662, .12, z, X1 - .658, .885, z + .004, 'seam')
    for x in (9.0, 9.95, 10.9, 11.85): g.box(x - .1, .865, Z0 + .63, x + .06, .885, Z0 + .645, 'alu')
    for z in (12.1, 12.9, 13.7): g.box(X1 - .675, .865, z - .1, X1 - .66, .885, z + .06, 'alu')
    for a in ((X0, Z0 - .12, X1 + .12, Z0, 3.0), (X1, Z0, X1 + .12, Z1, 3.0), (8.2, Z0, X1, Z0 + .66, .93), (X1 - .66, Z0, X1, 13.97, .93), (X1 - .76, 13.95, X1, 14.8, 1.92), (5.38, 12.45, 6.22, 13.4, 1.78), (6.1, Z0 - .12, 6.22, 13.4, 3.0)): g.solid((a[0], 0, a[1]), (a[2], a[4], a[3]))
    y = .93                                                                                         # what stands on it: the toaster, the cans, the two machines, packets in their drawers, a tower of cups — none with its maker's name
    g.box(8.5, y, Z0 + .22, 8.72, y + .20, Z0 + .52, 'cap', r=.02); g.box(9.1, y, Z0 + .25, 9.42, y + .06, Z0 + .52, 'plastic', r=.006); [g.box(9.12 + .1 * k, y + .06, Z0 + .30, 9.20 + .1 * k, y + .15, Z0 + .48, m) for k, m in enumerate(('redbox', 'yellowcl', 'paper'))]
    g.box(10.2, y, Z0 + .22, 10.72, y + .05, Z0 + .50, 'plastic', r=.006)
    for x in (10.33, 10.58):
        with g.at(x, y + .05, Z0 + .36): g.lathe([(.075, 0), (.078, .24), (.06, .29), (.001, .30)], 'steel', 14, sharp=(1,)); g.cyl((0, .29, 0), (0, .34, 0), .05, 'plastic', n=10); g.box(-.014, .33, .02, .014, .35, .12, 'plastic')
    with g.at(X1 - .36, y, 12.05, ry=-90): g.box(-.10, 0, -.20, .10, .025, .22, 'plastic'); g.box(-.10, .025, -.20, .10, .40, -.06, 'plastic', r=.006); g.box(-.10, .33, -.20, .10, .44, .20, 'silverp', r=.006); g.cyl((0, .24, .08), (0, .33, .08), .075, 'plastic', n=12, r1=.085); g.lathe([(.05, .44), (.085, .50)], 'paper', 14)
    with g.at(X1 - .36, y, 12.55, ry=-90): g.box(-.15, 0, -.20, .15, .42, .16, 'plastic', r=.01); g.box(-.145, .16, .16, .145, .26, .175, 'silverp'); g.box(-.10, .285, .161, .10, .385, .168, 'screen'); g.box(-.13, 0, .16, .13, .03, .24, 'silverp', r=.005)
    with g.at(X1 - .32, y, 13.48, ry=-90):
        g.box(-.34, 0, -.16, .34, .38, .14, 'plastic', r=.012)
        for i in range(6):
            for j in range(3): g.box(-.32 + .107 * i, .03 + .115 * j, .14, -.225 + .107 * i, .125 + .115 * j, .15, ('redbox', 'greenbx', 'binderb', 'yellowcl', 'paper', 'kraft')[(i * 5 + j * 7) % 6])
    with g.at(X1 - .30, y, 12.98): [g.cyl((0, .015 * k, 0), (0, .015 * k + .009, 0), .0425, 'cupg' if k % 3 else 'paper', n=12, caps=False) for k in range(31)]; g.cyl((0, 0, 0), (0, .47, 0), .040, 'paper', n=12)
    # the two cold boxes at its ends: the black one (6732) and the steel one the bars look at (6734)
    g.box(X1 - .74, 0, 14.0, X1, 1.92, 14.78, 'blackgl', r=.01); g.box(X1 - .76, .06, 14.38, X1 - .74, 1.90, 14.39, 'seam')
    g.box(5.42, 0, 12.45, 6.10, 1.78, 13.35, 'steelfr', r=.012); g.box(5.385, .75, 12.86, 5.41, 1.65, 12.885, 'steel'); g.box(5.385, .75, 12.93, 5.41, 1.65, 12.955, 'steel'); g.box(5.416, .06, 12.90, 5.422, 1.76, 12.915, 'seam'); g.box(6.1, 0, Z0 - .12, 6.22, 3.0, 13.40, 'white', mats={'X': 'greyboard'})
    for x, z in ((7.6, 12.9), (10.2, 12.9)): strip(g, x, 2.72, z)
    for x, z in ((8.7, 12.0), (11.3, 12.6)): g.lamp('down', 0, (x, 3.02, z), r=.05); g.cyl((x, 3.04, z), (x, 3.18, z), .05, 'plastic', n=12); g.cyl((x, 3.18, z), (x, SLAB, z), .006, 'plastic', n=4, caps=False)
    for x in (9.62, 10.57, 11.5):                                                                             # a round plate on each door (what it says left out), a sheet in a blue frame on the wall
        with g.at(x, .70, Z0 + .632, rx=90): g.disc(.047, 0, 'zincd' if x > 11 else 'silverp', 20)
    for z in (12.35 + .4, 13.15 + .4):
        with g.at(X1 - .664, .70, z, rz=90): g.disc(.047, 0, 'zincd', 20)
    g.box(X1 - .004, 1.52, 13.10, X1, 1.98, 13.45, 'binderb'); g.box(X1 - .006, 1.545, 13.125, X1 - .003, 1.955, 13.425, 'paper'); g.box(9.0, 1.62, Z0, 9.26, 1.82, Z0 + .003, 'paper')
def core(g):
    """the walls round the lifts and stairs, the lobby between them with its two doors and violet light (6739)"""
    for x0, x1 in ((13.5, 22.5), (25.55, 44.0)): g.box(x0, 0, 12.0, x1, SLAB, 18.5, 'white', skip='yY', solid=True)
    for a in ((22.5, 12.0, 23.10, 16.52), (24.75, 16.4, 25.55, 16.52), (23.1, 16.4, 23.62, 16.52), (23.6, 17.6, 24.8, 17.7), (24.95, 12.0, 25.55, 12.45), (22.15, 7.8, 22.27, 12.12), (23.2, 18.5, 27.0, 18.62), (13.5, 18.5, 15.2, 18.62)): g.solid((a[0], 0, a[1]), (a[2], 2.7, a[3]))
    # the doorway (worked out from 6739): its two white leaves stand open in a recess
    g.box(22.27, 0, 12.0, 23.12, SLAB, 12.12, 'white'); g.box(23.02, 0, 12.12, 23.12, SLAB, 12.5, 'white'); g.box(24.95, 0, 12.12, 25.05, SLAB, 12.5, 'white'); g.box(24.95, 0, 12.0, 25.56, SLAB, 12.12, 'white'); g.box(23.12, 2.56, 12.40, 24.95, SLAB, 12.50, 'white'); g.box(23.12, 2.50, 12.38, 24.95, 2.56, 12.52, 'alul')
    for x, a, s in ((23.15, 10, 1), (24.92, -2, -1)):
        g.solid((min(x, x - .16 * s) - .03, 0, 11.55), (max(x, x - .16 * s) + .03, 2.4, 12.42))
        with g.at(x, 0, 12.42, ry=a): g.box(-.022, .012, -.89, .022, 2.49, 0, 'cap'); g.box(-.0225, .012, -.893, .0225, 2.49, -.885, 'steel'); g.box(-.03, .86, -.84, .03, 1.10, -.79, 'steel'); g.cyl((-.075, 1.0, -.815), (.075, 1.0, -.815), .010, 'steel', n=6); g.box(-.085, .99, -.815, -.070, 1.012, -.70, 'steel'); g.box(.070, .99, -.815, .085, 1.012, -.70, 'steel')
    # the lobby: the lift in its west wall, a screen on two posts beside it, a striped rug, violet light from above, a warm line along the lift's wall; behind, a door to the stairs. GUESSED: the east wall (another lift), which nobody sees
    g.box(22.5, 0, 12.12, 23.10, SLAB, 16.4, 'shaft', skip='yYxz'); g.quad((24.05, 2.78, 12.5), (25.55, 2.78, 12.5), (25.55, 2.78, 16.4), (24.05, 2.78, 16.4), 'whitev'); g.box(23.10, 2.36, 12.5, 24.05, 2.80, 16.4, 'whitev', skip='xYzZ')
    g.box(22.5, 0, 16.4, 23.62, SLAB, 16.52, 'shaft', skip='Y'); g.box(24.62, 0, 16.4, 25.55, SLAB, 16.52, 'whitev', skip='Y'); g.box(23.62, 2.16, 16.4, 24.62, SLAB, 16.52, 'whitev', skip='Y'); g.box(25.53, 0, 12.12, 25.55, 2.78, 16.4, 'shaft', skip='yY')
    g.box(23.4, 0, 17.6, 25.0, 2.6, 17.7, 'boardc'); g.box(23.4, 0, 16.52, 23.5, 2.6, 17.6, 'boardc'); g.box(24.9, 0, 16.52, 25.0, 2.6, 17.6, 'boardc'); g.quad((23.4, 2.5, 16.5), (25.0, 2.5, 16.5), (25.0, 2.5, 17.7), (23.4, 2.5, 17.7), 'tilec'); g.lamp('down', 0, (24.2, 2.42, 17.05), r=.05); [g.box(23.5, y, 17.594, 24.9, y + .008, 17.6, 'seam') for y in (.6, 1.2, 1.8)]
    with g.at(24.18, 2.494, 17.05): g.disc(.075, 0, 'downl', 14, up=False)
    with g.at(23.62, 0, 16.40, ry=62): g.box(-.02, .01, -.86, .02, 2.12, 0, 'cap'); g.box(-.05, .96, -.80, .05, .99, -.72, 'steel')
    for z in (12.85, 14.98, 15.70): g.box(23.10, .02, z, 23.103, 2.36, z + .008, 'seam')
    for x, s in ((23.10, 1), (25.53, -1)):
        a = lambda d: x + s * d; q = lambda u, y0, z0, v, y1, z1, m: g.box(min(a(u), a(v)), y0, z0, max(a(u), a(v)), y1, z1, m)
        q(0, 0, 13.48, .035, 2.26, 13.56, 'steel'); q(0, 0, 14.60, .035, 2.26, 14.68, 'steel'); q(0, 2.17, 13.56, .035, 2.26, 14.60, 'steel'); q(0, 0, 13.56, .012, 2.17, 14.077, 'steelfr'); q(0, 0, 14.083, .012, 2.17, 14.60, 'steelfr'); q(0, 1.02, 14.80, .02, 1.26, 14.90, 'steel')
    for z in (13.17, 13.50): g.cyl((23.19, 0, z), (23.19, 2.36, z), .019, 'steel', n=10, caps=False)
    g.box(23.205, 1.10, 13.09, 23.245, 1.94, 13.58, 'cap'); g.box(23.245, 1.13, 13.11, 23.248, 1.91, 13.56, 'boardw')
    for k in range(13): g.box(23.26 + k * .16, .001, 12.62, 23.26 + (k + 1) * .16, .009, 16.15, 'stripea' if k % 2 else 'stripeb')
    for x in (24.25, 25.36): g.quad((x - .03, 2.772, 16.2), (x + .03, 2.772, 16.2), (x + .03, 2.772, 12.7), (x - .03, 2.772, 12.7), 'violet', lm=0); g.lamp('violet', 1, (x - .03, 2.765, 12.7), (.06, 0, 0), (0, 0, 3.5))
    g.quad((23.115, 2.352, 16.2), (23.15, 2.352, 16.2), (23.15, 2.352, 12.7), (23.115, 2.352, 12.7), 'stripl', lm=0); g.lamp('strip', 1, (23.115, 2.347, 12.7), (.035, 0, 0), (0, 0, 3.5))
    # before it the sofas on both sides of the way, blue seats with dark backs against them; a wall of square boards, navy and cream (their order as far as 6739 shows it: the four columns by the door); three white hoops under the slab
    def sofa(xb, s, z0, z1, joints):
        a = lambda d: xb + s * d; g.solid((min(a(0), a(.86)), 0, z0), (max(a(0), a(.86)), .82, z1)); q = lambda u, y0, z0_, v, y1, z1_, m, **k: g.box(min(a(u), a(v)), y0, z0_, max(a(u), a(v)), y1, z1_, m, **k)
        Z_ = [z0, *joints, z1]; q(.06, 0, z0 + .06, .80, .06, z1 - .06, 'kick')
        for u, v in zip(Z_, Z_[1:]):
            q(.30, .06, u + .004, .86, .43, v - .004, 'blueso', r=.02); P = [(0., .06), (0., .83), (.13, .83), (.33, .425), (.33, .06)]
            for k in range(4):
                (x0, y0), (x1, y1) = P[k], P[k + 1]; f = [(a(x0), y0, u + .004), (a(x0), y0, v - .004), (a(x1), y1, v - .004), (a(x1), y1, u + .004)]; g.quad(*(f if s > 0 else f[::-1]), 'sofab')
            for z, w in ((u + .004, -1), (v - .004, 1)):
                f = [(a(x), y, z) for x, y in P]; f = f if (w > 0) == (s > 0) else f[::-1]; f = f[::-1]; g.quad(f[0], f[1], f[2], f[3], 'sofab'); tri(g, f[0], f[3], f[4], 'sofab')
    sofa(22.30, 1, 7.90, 11.0, (9.45,)); sofa(26.58, -1, 7.60, 11.03, (9.37,))
    g.box(22.15, 0, 7.8, 22.27, SLAB, 12.0, 'white', skip='yY'); ZB = [11.82, 11.27, 10.64, 10.01, 9.38, 8.75, 8.12, 7.80]; YB = [.02, .35, .96, 1.58, 2.19, 2.80, 3.41]; g.box(22.27, .02, 7.80, 22.272, 3.41, 11.82, 'seam')
    for j, row in enumerate(('cccccccc', 'ccccncc', 'cnnncnc', 'cncnncn', 'nncncnc', 'cccnncn')):
        for i in range(7): g.box(22.272, YB[j] + .005, ZB[i + 1] + .005, 22.290, YB[j + 1] - .005, ZB[i] - .005, 'navyb' if row[i] == 'n' else 'boardc', skip='x', lm=8)
    for x, z, r_, y, h in ((24.55, 11.31, .49, 2.67, .19), (23.50, 9.30, .75, 2.60, .20), (25.06, 9.22, .49, 2.67, .19)):
        with g.at(x, y, z):
            g.lathe([(r_ - .07, 0), (r_, 0), (r_, h), (r_ - .07, h), (r_ - .07, 0)], 'cap', 44, sharp=(0, 1, 2, 3, 4))
            for k in range(3): b = math.radians(120 * k + 20); g.cyl(((r_ - .035) * math.cos(b), h, (r_ - .035) * math.sin(b)), ((r_ - .035) * math.cos(b), SLAB - y, (r_ - .035) * math.sin(b)), .004, 'greyp', n=4, caps=False)
    duct(g, [(24.3, 3.12, 6.6), (23.95, 3.12, 12.35)], .16); g.box(24.95, 3.05, 11.2, 25.85, SLAB, 12.0, 'slab', skip='YZ')
    for z in (8.9, 10.6): g.lamp('down', 0, (23.15, 3.25, z), r=.05); g.cyl((23.15, 3.27, z), (23.15, 3.40, z), .045, 'plastic', n=10); g.cyl((23.15, 3.40, z), (23.15, SLAB, z), .006, 'plastic', n=4, caps=False)
    with g.at(26.08, 0, 11.62):                                                                               # the easel with the seat plan (its sheet left blank)
        for x, z in ((-.30, -.22), (.30, -.22), (0, .24)): g.tube([(x, 0, z), (x * .28, 1.70, z * .12)], .011, 'easelb', n=6)
        g.box(-.26, .835, -.13, .26, .855, -.085, 'easelb'); g.box(-.035, 1.66, -.03, .035, 1.74, .03, 'easelb'); g.quad((-.33, .86, -.125), (.33, .86, -.125), (.33, 1.62, -.045), (-.33, 1.62, -.045), 'mugw', two=True)
        L = lambda u, v, d=.003: (u, .86 + v * .76, -.125 + v * .08 + (-d))
        def dot(u, v, r, m): g.quad(L(u + r, v - r), L(u - r, v - r), L(u - r, v + r), L(u + r, v + r), m, lm=0)
        [dot(u, v, .013, 'greenbx') for v in (.86, .79, .30, .23) for u in np.linspace(-.25, .25, 12)]; [dot(u, v, .013, 'greenbx') for u in (-.25, -.19, .19, .25) for v in (.42, .52, .62, .70)]; g.quad(L(.12, .42), L(-.12, .42), L(-.12, .68), L(.12, .68), 'greyp', lm=0)
    g.solid((25.8, 0, 11.4), (26.4, 1.6, 11.86))
    # the rooms north of the core, three small ones, and the six south of it, each behind glass (6729); GUESSED: what stands in them
    for x0, x1 in ((28.9, 32.8), (32.8, 36.7), (36.7, 40.6)): small(g, x0, x1, 9.0, 12.0, -1)
    for x0, x1 in ((15.2, 19.2), (19.2, 23.2), (27.0, 31.0), (31.0, 35.0), (35.0, 39.0), (39.0, 43.0)): small(g, x0, x1, 18.5, 23.0, 1)
    g.box(23.2, 0, 18.5, 27.0, 2.75, 18.62, 'white'); g.box(13.5, 0, 18.5, 15.2, SLAB, 18.62, 'white')
def small(g, x0, x1, z0, z1, side):
    """a small room behind a sliding pane: blue-grey walls inside, a round table and three chairs"""
    zf, zb = (z1, z0) if side > 0 else (z0, z1); wall(g, x0, z0, x0, z1, mat='white', mats={'X': 'bluegr'}); wall(g, x1, z0, x1, z1, mat='white', mats={'x': 'bluegr'}); a, b = sorted((zb, zb - side * -.03)); g.box(x0 + .06, 0, a, x1 - .06, 2.75, b, 'bluegr')
    g.quad((x0 + .06, 2.75, z0), (x1 - .06, 2.75, z0), (x1 - .06, 2.75, z1), (x0 + .06, 2.75, z1), 'tilec'); g.box(x0, 2.62, zf - .06, x1, SLAB, zf + .06, 'white'); glassfront(g, x0 + .62, x1 - .06, zf, side, y1=2.50, doors=(x0 + 1.72,), step=1.5, head=.12); g.box(x0 + .06, 0, zf - .06, x0 + .62, 2.62, zf + .06, 'white')
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2 - side * .25
    g.solid((cx - .4, 0, cz - .4), (cx + .4, .74, cz + .4)); g.solid((x0 + .06, 0, zf - .06), (x0 + .62, 2.6, zf + .06)); g.solid((x0, 0, min(zb, zb - side * -.03)), (x1, 2.7, max(zb, zb - side * -.03)))
    with g.at(cx, 0, cz): g.lathe([(.001, .712), (.50, .712), (.52, .725), (.50, .738), (.001, .738)], 'lam', 28, sharp=(1, 2, 3), lm=10); g.cyl((0, .02, 0), (0, .71, 0), .04, 'alul', n=8); g.lathe([(.001, 0), (.28, 0), (.28, .012), (.05, .03), (.001, .03)], 'alul', 18, sharp=(1, 2))
    for a in (25, 150, 270):
        with g.at(cx, 0, cz, ry=a + 11 * (x0 % 3)):
            with g.at(0, 0, .82, ry=180): task(g)
    with g.at(cx, 1.5, zb + side * .032, ry=0 if side > 0 else 180): screen_(g, 1.1, .64)
    g.lamp('down', 0, (cx, 2.66, cz), r=.05); 
    with g.at(cx, 2.746, cz): g.disc(.085, 0, 'downl', 14, up=False)
def low(g, x, z, r=.42, y=.40, m='lam'):
    """a low round table on one foot"""
    g.solid((x - r * .8, 0, z - r * .8), (x + r * .8, y, z + r * .8))
    with g.at(x, 0, z): g.lathe([(.001, y - .03), (r - .02, y - .03), (r, y - .015), (r - .01, y), (.001, y)], m, 28, sharp=(1, 2, 3), lm=10); g.cyl((0, .02, 0), (0, y - .03, 0), .03, 'alul', n=8); g.lathe([(.001, 0), (r * .55, 0), (r * .55, .012), (.05, .03), (.001, .03)], 'alul', 16, sharp=(1, 2))
def north(g):
    """the open side by the north glass, where the seat plan has nine places set loosely, and from whose near end he photographed the plan (6739): soft chairs round low tables. GUESSED: which chairs"""
    for x, z, ry, m in ((27.1, .95, 25, 'blueso'), (29.3, 1.65, -30, 'greych'), (31.4, .95, 15, 'orange'), (33.6, 1.65, -25, 'greych'), (36.0, 1.05, 10, 'blueso'), (27.4, 4.7, 150, 'greych'), (29.5, 4.75, 205, 'blueso'), (33.6, 4.8, 165, 'orange'), (35.9, 4.7, 200, 'greych')):
        with g.at(x, 0, z, ry=ry): lounge(g, m, False)
    for x, z in ((28.2, 3.0), (32.4, 3.0), (34.9, 2.9)): low(g, x, z)
    g.box(30.3, 0, 2.2, 31.2, .42, 3.9, 'blueso', r=.03, solid=True)
    for x in (28.6, 32.2, 35.8): strip(g, x, 2.66, 2.4); strip(g, x, 2.66, 4.9)
def east(g):
    """the tables and the little room with a curtain, the orange glass, the lamps like moons (6740, 6741)"""
    wall(g, 49.16, 11.7, 49.16, 17.75); wall(g, 49.16, 17.75, 49.16, 23.0); g.box(46.5, 2.55, 17.70, 49.1, SLAB, 17.82, 'white'); g.box(46.44, 0, 17.70, 46.56, 2.55, 17.92, 'white'); g.box(46.44, 0, 17.92, 46.56, 2.55, 22.0, 'orangegl', mats={'X': 'greyboard'}); g.box(46.44, 2.55, 17.82, 46.56, SLAB, 23.0, 'white'); g.box(46.44, 0, 22.0, 46.56, 2.55, 23.0, 'white')
    g.box(46.5, 0, 22.94, 49.1, SLAB, 23.06, 'white', mats={'z': 'greyboard'}); g.box(49.085, 0, 17.8, 49.10, 2.55, 22.9, 'greyboard'); g.panel((46.6, .006, 22.8), (1, 0, 0), (0, 0, -1), 2.4, 4.9, 'rug', uv0=(0, 0))
    with g.at(49.095, 1.62, 15.3, ry=-90): screen_(g, 1.42, .82)
    for a in ((46.44, 17.70, 46.56, 23.0), (46.5, 22.94, 49.1, 23.06)): g.solid((a[0], 0, a[1]), (a[2], 2.6, a[3]))
    def high(x, z, s=1.):
        g.solid((x - .3, 0, z - .3), (x + .3, 1.05, z + .3))
        with g.at(x, 0, z):
            q = [(math.copysign(abs(math.cos(t)) ** .55, math.cos(t)) * .36, math.copysign(abs(math.sin(t)) ** .55, math.sin(t)) * .36) for t in np.linspace(0, 2 * math.pi, 29)[:-1]]; g.extrude(q, 1.03, 1.05, 'lam', lm=12, bottom=True, smooth=True, side='seam'); g.cyl((0, .02, 0), (0, 1.03, 0), .035, 'cap', n=10); g.extrude([(a * .72, b * .72) for a, b in q], 0, .016, 'cap', smooth=True)
    for x, z, a in ((47.7, 13.3, (40, 130, 220, 315)), (47.75, 14.75, (60, 200, 300)), (47.7, 16.15, (30, 140, 230)), (45.85, 20.6, (10, 150, 265)), (47.8, 20.4, (30, 150, 270))):
        high(x, z)
        for b in a:
            with g.at(x, 0, z, ry=b):
                with g.at(0, 0, .62, ry=180): shell(g, 'brownwood', .74, w=.42, dep=.40, back=.30); sled(g, .74)
    with g.at(45.55, 0, 18.35): g.lathe([(.26, 0), (.27, .03), (.27, .40), (.245, .43), (.001, .435)], 'tealp', 24, sharp=(1,), lm=8)
    with g.at(46.95, 0, 21.9): g.ball(0, .28, 0, .36, 'plastic', 14, 9, sy=.8)
    bin2 = g.at(48.75, 0, 18.3)
    with bin2: bin_(g)
    # the curtain, drawn to the wall
    u = np.linspace(0, 1, 25); P = np.stack([np.stack([np.full(25, 48.30) + u * .78, np.full(25, y), 17.86 + .045 * np.sin(u * 2 * math.pi * 6.5)], 1) for y in (.03, 1.3, 2.52)]); g.net(P, 'curtain', two=True)
    g.lamp('down', 0, (47.75, 2.62, 21.3), r=.034); g.lamp('down', 0, (47.9, 2.62, 18.9), r=.028)
    # the black chandelier: a stem, two rings of arms
    with g.at(47.75, 2.02, 20.2):
        g.cyl((0, 0, 0), (0, .9, 0), .012, 'plastic', n=6); g.lathe([(.001, -.16), (.05, -.12), (.03, -.05), (.07, .02), (.025, .1), (.05, .2), (.02, .28)], 'plastic', 10)
        for n_, r_, y in ((8, .34, 0), (5, .20, .17)):
            for k in range(n_):
                with g.at(ry=360 / n_ * k): g.tube([(.03, y, 0), (r_ * .5, y - .09, 0), (r_ * .9, y - .05, 0), (r_, y + .05, 0)], .009, 'plastic', n=5); g.cyl((r_, y + .05, 0), (r_, y + .13, 0), .012, 'plastic', n=6); g.tube([(r_ * .6, y - .09, 0), (r_ * .75, y - .17, .02)], .012, 'plastic', n=5)
    for x, y, z, r_, on in ((47.6, 2.85, 12.35, .17, 1), (47.2, 2.72, 13.9, .15, 0), (46.6, 2.95, 14.9, .16, 0), (46.1, 2.75, 15.9, .15, 1), (47.1, 2.62, 16.6, .10, 0), (45.6, 2.9, 13.0, .18, 0)):
        with g.at(x, y, z): g.ball(0, 0, 0, r_, 'moon' if on else 'moonoff', 18, 12); g.cyl((0, r_, 0), (0, r_ + .04, 0), .03, 'plastic', n=8); g.cyl((0, r_ + .04, 0), (0, SLAB - y, 0), .004, 'plastic', n=4, caps=False)
        g.lamp('moon', 0, (x, y, z), r=r_) if on else None
    for x, y, z in ((48.6, 2.3, 12.6), (48.4, 2.1, 14.3), (48.7, 2.0, 15.9), (48.5, 2.2, 17.1)):
        with g.at(x, y, z): g.lathe([(.001, -.05), (.03, -.03), (.03, 0), (.014, .04), (.014, .10), (.001, .10)], 'bulbg', 10); g.cyl((0, .1, 0), (0, SLAB - y, 0), .003, 'plastic', n=4, caps=False)
    # by the east glass (GUESSED): two rows of desks, a round table
    for i, z in enumerate((9.2, 11.25, 13.3)):
        for s in (1, -1):
            with g.at(53.5 + s * .035, 0, z): cubicle(g, s, seed=300 + i * 2 + (s > 0))
    spine(g, 9.2, 15.35, 53.5)
    g.solid((52.75, 0, 19.95), (53.65, .74, 20.85))
    with g.at(53.2, 0, 20.4): g.lathe([(.001, .712), (.58, .712), (.60, .725), (.58, .738), (.001, .738)], 'lam', 32, sharp=(1, 2, 3), lm=12); g.cyl((0, .02, 0), (0, .71, 0), .04, 'alul', n=8); g.lathe([(.001, 0), (.3, 0), (.3, .012), (.05, .03), (.001, .03)], 'alul', 18, sharp=(1, 2))
    for a in (20, 115, 200, 290):
        with g.at(53.2, 0, 20.4, ry=a):
            with g.at(0, 0, .95, ry=180): task(g)
def desks(g):
    """the desks along the south glass, nine double rows of six; his is by the glass, west of the fourth spine (6727, 6747, 6728)"""
    for k, x in enumerate(PODS):
        spine(g, ROWS[0], W_ - .32, x)
        for i, z in enumerate(ROWS):
            for s in (-1, 1):
                with g.at(x + s * .035, 0, z): cubicle(g, s, his=(k == HIS and s < 0 and i == 2), last=i == 2, dep=2.38 if i == 2 else 2.05, seed=k * 10 + i * 2 + (s > 0))
    for k, x in enumerate(NPODS):
        spine(g, .32, 6.2, x)
        for i, z in enumerate(NROWS):
            for s in (-1, 1):
                with g.at(x + s * .035, 0, z):
                    m = np.diag([1., 1., -1., 1.]); m[2, 3] = 2.05                                       # (mirrored: these have the glass on the other hand)
                    with g.at(m=m): cubicle(g, s, last=i == 0, seed=100 + k * 10 + i * 2 + (s > 0))
    for x in PODS:
        for s in (-1, 1):
            for q in (0, .026, .044, .075): g.box(x + s * (1.84 + q) - .004, .0004, 24.7, x + s * (1.84 + q) + .004, .0016, W_ - .1, 'stripel', skip='yzZxX')
    x = PODS[HIS]                                                                                          # his own: the things that lie on it in the pictures
    with g.at(x - .035, .74, ROWS[2]):
        with g.at(-1.87, 0, 1.93, ry=171): g.box(-.29, .035, -.045, .29, .43, .0, 'plastic', r=.012); g.quad((-.275, .06, .0015), (.275, .06, .0015), (.275, .415, .0015), (-.275, .415, .0015), 'screen'); g.box(-.05, 0, -.09, .05, .16, -.045, 'plastic'); g.box(-.13, 0, -.12, .13, .012, .24, 'plastic', r=.004)
        g.box(-1.42, 0, 1.885, -1.0, .055, 2.165, 'plastic', r=.005); g.quad((-1.20, .0562, 2.12), (-1.06, .0562, 2.12), (-1.06, .0562, 2.06), (-1.20, .0562, 2.06), 'greenbx', lm=0); g.box(-.80, 0, 1.82, -.61, .034, 1.905, 'plastic', r=.005)
        for q in ([(-.61, .02, 1.86), (-.55, .006, 1.80), (-.46, .006, 1.86), (-.40, .03, 1.98)], [(-.80, .02, 1.86), (-.88, .006, 1.93), (-.95, .006, 1.90), (-1.0, .03, 1.95)], [(-1.1, .058, 1.95), (-1.16, .075, 2.0), (-1.23, .085, 1.96), (-1.30, .062, 2.02), (-1.24, .07, 2.08), (-1.15, .062, 2.05)], [(-.46, .02, 1.64), (-.53, .006, 1.55), (-.44, .006, 1.50), (-.36, .02, 1.56), (-.40, .012, 1.66)]): g.tube(q, .0045, 'plastic', n=5)
        with g.at(-.44, .012, 1.62): g.cyl((0, 0, 0), (0, .022, .012), .032, 'plastic', n=12)                      # (an earphone)
        with g.at(-.36, 0, .30): g.lathe([(.035, 0), (.045, .05), (.04, .11), (.036, .11), (.03, .01), (.001, .01)], 'steel', 14)
        with g.at(-.20, 0, .62): g.cyl((0, 0, 0), (0, .46, 0), .018, 'chrome', n=8); g.box(-.03, .28, -.03, .03, .34, .03, 'silverp'); g.box(-.05, .29, -.36, -.02, .33, .0, 'silverp'); g.box(-.03, .25, -.42, -.01, .36, -.32, 'plastic')
    with g.at(x - 1.74, .54, ROWS[2] + 1.90, ry=14): g.box(-.075, 0, -.035, .075, .062, .035, 'greenbx'); g.quad((-.03, .012, -.0355), (-.06, .012, -.0355), (-.06, .045, -.0355), (-.03, .045, -.0355), 'redbox', lm=0)
    with g.at(x - 1.86, .07, ROWS[2] + 1.46, ry=3): g.box(-.31, 0, -.10, .31, .10, .14, 'kraft'); g.box(-.29, .098, -.08, .29, .104, .12, 'plastic'); [g.ball(q, .11, .02, .075, 'pc', 10, 6, sy=.55) for q in (-.2, -.08, .05, .17)]
    with g.at(x - 2.36, 0, ROWS[2] + 1.42, ry=24): g.box(-.17, 0, -.2, .17, .26, .2, 'kraft'); g.box(-.17, .26, -.2, -.02, .27, .2, 'kraft'); g.box(-.10, .27, -.12, .16, .37, .10, 'pc', r=.01)
    with g.at(x - 2.42, 0, ROWS[2] + .98, ry=-12): g.box(-.14, 0, -.13, .14, .17, .13, 'kraft'); g.quad((-.14, .17, .13), (.14, .17, .13), (.17, .25, .22), (-.17, .25, .22), 'kraft', two=True)
    with g.at(x - 2.03, .54, ROWS[2] + 1.72): g.lathe([(.034, 0), (.042, .17), (.044, .19), (.001, .195)], 'steel', 14, sharp=(1,)); g.cyl((0, .165, 0), (0, .20, 0), .045, 'plastic', n=12)
    with g.at(x - 1.12, .47, ROWS[2] + .86, ry=-80):                                                      # the blue bag on the chair (6747)
        g.box(-.16, .02, -.19, .16, .50, -.03, 'bagb', r=.06); g.box(-.165, .0, -.195, .165, .13, -.02, 'bagd', r=.035); g.box(-.125, .14, -.04, .125, .36, .035, 'bagd', r=.03); g.box(-.05, .30, -.05, .05, .47, -.005, 'bagd', r=.02)
        for q in (-.09, .09): g.tube([(q, .47, -.18), (q * 1.1, .42, -.26), (q * 1.25, .25, -.27), (q * 1.4, .06, -.20)], .017, 'bagd', n=6)
        g.tube([(-.03, .49, -.16), (0, .535, -.17), (.03, .49, -.16)], .008, 'plastic', n=5)
    # the boards on the columns by the glass, boards on wheels in the ways between, bins, boxes (6728, 6742)
    for x in CX:
        for s in (-1, 1): g.box(x + s * .385 - .008, .62, W_ - 1.0, x + s * .385 + .008, 2.05, W_ - .24, 'boardw')
        g.box(x - .39, .62, W_ - 1.008, x + .39, 2.05, W_ - .998, 'boardw')
        for a in (-.34, .02):
            with g.at(x + a, 0, W_ - 1.24): bin_(g)
    for k, (x, z, ry) in enumerate(((20.3, 25.5, 12), (22.2, 25.35, -10), (8.9, 25.7, 4), (33.6, 25.6, -6), (45.6, 25.5, 9))):
        with g.at(x, 0, z, ry=ry): board(g)
    for x, z in ((20.0, 26.1), (20.35, 26.35), (22.35, 25.9), (22.75, 25.85)):
        with g.at(x, 0, z): bin_(g)
def board(g):
    """a white board on wheels (6728)"""
    g.box(-.46, .62, -.012, .46, 1.92, .012, 'boardw'); g.box(-.47, .60, -.02, .47, .63, .09, 'cap'); g.box(-.46, .42, -.01, .46, .60, .01, 'cap')
    for s in (-1, 1):
        g.tube([(s * .40, .62, 0), (s * .42, .06, .26)], .013, 'cap', n=5); g.tube([(s * .40, .62, 0), (s * .42, .06, -.24)], .013, 'cap', n=5)
        for z in (.26, -.24): g.cyl((s * .42 - .012, .035, z), (s * .42 + .012, .035, z), .035, 'plastic', n=8)
def services(g):
    """what hangs under the slab: round ducts and their mouths, ducts in foil, the wires' baskets, pipes, the lamps (6728, 6729, 6734, 6740, 6747)"""
    r = np.random.default_rng(6); y = SLAB - .62 - .30
    duct(g, [(1.75, y, 22.6), (1.75, y, 9.1)], .22)                                                                          # along the west glass, with boxes off it whose mouths are white grilles; one that crosses over to the pantry
    for z in (9.82, 12.70, 18.6, 21.8):
        g.box(2.27, 2.86, z - .33, 2.83, 3.36, z + .33, 'zinc'); g.cyl((1.75, y, z), (2.30, 3.10, z), .13, 'duct', n=12, caps=False); g.box(2.24, 2.845, z - .36, 2.86, 2.862, z + .36, 'cap'); [g.box(2.29, 2.842, q, 2.81, 2.846, q + .012, 'grille') for q in np.arange(z - .30, z + .30, .034)]
    g.box(2.25, 2.98, 14.7, 3.25, 3.30, 16.3, 'zinc'); duct(g, [(2.9, 3.34, 14.75), (4.65, 3.34, 13.85), (8.6, 3.34, 12.35)], .15)
    for a in ((2.2, 12.42, 12.8, 11.35), (2.2, 11.55, 12.8, 10.6)): g.cyl((a[0], 3.45, a[1]), (a[2], 3.45, a[3]), .019, 'zinc', n=7, caps=False)
    for x in (3.5, 4.86): g.box(x - .02, 3.49, 9.0, x + .02, 3.53, 24.2, 'zincd')
    g.cyl((3.5, 2.90, 12.0), (3.5, SLAB, 12.0), .014, 'zinc', n=8, caps=False)
    with g.at(3.5, 2.85, 12.0): g.lathe([(.001, 0), (.055, 0), (.06, .035), (.045, .06), (.001, .06)], 'cap', 16, sharp=(1, 2, 3))
    duct(g, [(5.2, 3.18, 23.9), (12.5, 3.18, 23.9)], .20); duct(g, [(6.8, 3.05, 9.3), (6.8, 3.05, 14.6), (9.2, 3.05, 16.8), (12.9, 3.05, 16.8)], .24)
    for x0, x1 in ((3.2, 20.6), (22.0, 41.0), (42.4, 55.5)):                                                                                    # over the desks: a big one with its boxes, thinner ones off it
        duct(g, [(x0, 3.02, 27.6), (x1, 3.02, 27.6)], .27)
        for x in np.arange(x0 + 1.8, x1 - 1, 3.66): g.box(x - .34, 2.84, 27.98, x + .34, 3.24, 28.62, 'zinc'); duct(g, [(x, 3.05, 28.6), (x, 3.05, 29.8)], .16, n=12); g.box(x - .30, 2.86, 26.55, x + .30, 3.20, 27.25, 'zinc'); g.quad((x - .24, 2.858, 26.62), (x + .24, 2.858, 26.62), (x + .24, 2.858, 27.18), (x - .24, 2.858, 27.18), 'grille')
    for x0, x1 in ((18.0, 25.2), (38.4, 56.2)):
        duct(g, [(x0, 3.02, 3.2), (x1, 3.02, 3.2)], .24)
        for x in np.arange(x0 + 1.5, x1 - 1, 3.66): g.box(x - .32, 2.84, 3.5, x + .32, 3.22, 4.1, 'zinc'); duct(g, [(x, 3.05, 1.2), (x, 3.05, 2.9)], .15, n=12)
    duct(g, [(13.4, 3.12, 24.95), (43.8, 3.12, 24.95)], .17, 'foil', rings=99); duct(g, [(14.2, 3.30, 23.35), (43.0, 3.30, 23.35)], .055, 'cap', n=8, rings=99); duct(g, [(14.2, 3.30, 23.55), (43.0, 3.30, 23.55)], .045, 'cap', n=8, rings=99)
    tray(g, 13.8, 45.6, 2.98, 24.15); tray(g, 10.2, 27.2, 3.02, 8.75, .5)
    for z in (6.75, 7.05): duct(g, [(18.2, 3.25, z), (56.0, 3.25, z)], .05, 'zinc', n=8, rings=99)
    # in the east (6740): the thick bends with dish mouths, the foil duct along the wall
    duct(g, [(44.6, 3.18, 11.2), (45.4, 3.18, 13.2), (46.6, 3.10, 13.4), (46.95, 2.86, 13.4)], .24); diffuser(g, 46.98, 2.64, 13.4); duct(g, [(45.0, 3.18, 16.9), (46.2, 3.12, 16.1), (46.9, 2.98, 16.1)], .20); diffuser(g, 47.0, 2.74, 16.1, .26); duct(g, [(48.8, 3.02, 11.9), (48.8, 3.02, 17.6)], .20, 'foil', rings=99)
    for z in (12.6, 12.75, 12.9, 13.05): g.cyl((44.5, 3.66, z), (49.1, 3.66, z), .017, 'zinc', n=6, caps=False)
    for x in CX: g.cyl((x + .33, 0, W_ - .98), (x + .33, SLAB - .62, W_ - .98), .014, 'zinc', n=6, caps=False)
    # thin pipes: the wires' on the screen's column, up and away under the slab (6734); the sprinklers', black iron, with their heads
    for z in (14.97, 15.04, 15.11, 15.27, 15.35): g.tube([(1.325, 2.16, z), (1.325, 3.20, z), (1.36, 3.31, z), (1.47, 3.345, z), (3.4 + (z - 15) * 2, 3.345, z)], .0125, 'zinc', n=6)
    for x, y in ((.72, 3.3), (.80, 3.3), (.90, 2.2), (1.02, 3.3)): g.cyl((x, 0, 15.60), (x, y, 15.60), .0125, 'zinc', n=6, caps=False); g.box(x - .025, y * .42, 15.585, x + .025, y * .42 + .02, 15.622, 'zincd')
    g.box(.86, 2.2, 15.585, .96, 2.32, 15.65, 'zincd')
    def pipes(a, b, m0, m1, along, y=3.33):
        """a main and, square to it every 3.66 m, a branch with two heads"""
        P = lambda u, v, h: (u, h, v) if along == 'x' else (v, h, u)
        g.cyl(P(a, (m0 + m1) / 2, y), P(b, (m0 + m1) / 2, y), .030, 'iron', n=8)
        for u in np.arange(a + 1.2, b, 3.66):
            g.cyl(P(u, m0, y - .03), P(u, m1, y - .03), .017, 'iron', n=6)
            for v in (m0 + .05, m1 - .05): g.cyl(P(u, v, y - .16), P(u, v, y - .03), .012, 'iron', n=6); g.cyl(P(u, v, y - .175), P(u, v, y - .16), .022, 'alu', n=8)
    pipes(9.0, 24.2, 3.0, 8.9, 'z'); pipes(3.0, 56.0, 25.4, 28.6, 'x', 3.36); pipes(18.0, 56.0, 1.9, 5.7, 'x', 3.36); pipes(14.0, 43.5, 20.2, 24.3, 'x', 3.48)
    # the green sign at the corner by the room behind glass (6738)
    g.box(11.925, 2.63, 8.62, 11.975, 2.69, 9.06, 'greyp'); [g.cyl((11.95, 2.69, z), (11.95, SLAB, z), .006, 'greyp', n=5, caps=False) for z in (8.72, 8.96)]; g.box(11.944, 2.41, 8.63, 11.956, 2.63, 9.05, 'signgr')
    for x, d, o in ((11.943, 1, 8.665), (11.957, -1, 9.015)):
        T = lambda u, v: (x, 2.445 + v, o + d * u)
        def stroke(p, q, w=.021):
            p, q = np.array(p, float), np.array(q, float); t = (q - p) / np.linalg.norm(q - p); m = np.array([-t[1], t[0]]) * w / 2; c = [T(*(p - m)), T(*(q - m)), T(*(q + m)), T(*(p + m))]; g.quad(*c, 'exitl', lm=0)
        for a, b in (((.0105, 0), (.0105, .15)), ((0, .0105), (.075, .0105)), ((0, .075), (.066, .075)), ((0, .1395), (.075, .1395)), ((.098, 0), (.178, .15)), ((.098, .15), (.178, 0)), ((.209, 0), (.209, .15)), ((.232, .1395), (.314, .1395)), ((.273, 0), (.273, .15)), ((.325, .045), (.345, .075)), ((.345, .075), (.325, .105))): stroke(a, b, .021 if a[0] < .32 else .011)
    # lamps: rows of them over the desks and the ways
    for k, x in enumerate(PODS):
        for z in (26.0, 28.9): strip(g, x - 1.45, 2.66, z); strip(g, x + 1.45, 2.66, z)
    for x in NPODS:
        for z in (1.6, 4.8): strip(g, x - 1.45, 2.66, z); strip(g, x + 1.45, 2.66, z)
    for x in np.arange(15.5, 44, 3.9): strip(g, x, 2.70, 23.75, 1.22)
    for x in (12.0, 19.5, 27.4, 31.0, 34.6, 38.2, 42.6, 46.5, 51.0): strip(g, x, 2.70, 7.55, 1.22)
    for x, z, on in ((4.60, 13.82, 1), (3.46, 11.6, 0), (4.87, 10.9, 0), (2.1, 15.1, 0), (4.60, 17.4, 1), (3.0, 19.6, 1), (7.2, 18.6, 1), (7.2, 21.6, 1), (11.0, 18.6, 1), (11.0, 21.6, 1), (3.0, 22.6, 1)): strip(g, x, 2.72, z, 1.22, 'z', on=bool(on))
    for x, z in ((51.8, 10.6), (51.8, 14.0), (55.2, 10.6), (55.2, 14.0), (52.0, 18.8), (54.8, 21.6), (45.2, 9.6), (49.6, 9.6)): strip(g, x, 2.70, z)
def made(lm=14):
    g = Kit(lm=lm, small=.10, seed=3)
    with g.at(*AT): shell_(g); corner(g); glassroom(g); lounge_(g); pantry(g); core(g); north(g); east(g); desks(g); services(g)
    return g
