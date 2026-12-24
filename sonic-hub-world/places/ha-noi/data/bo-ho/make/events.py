"""python3 events.py out [name…] : what was put up on the streets round the lake for a few days only: the street of flowers at the New Year of 2010, the thousand years of the city in October 2010, the streets given to those on foot
at the week's end since September 2016. What there was: his own pictures and the papers' of those days; where along the street each piece stood, its size and who stood by are guesses (EVIDENCE.md). They stand on the days bo-ho/days.js says"""
from furniture import *
R8 = np.random.default_rng(12); S1 = float(SAX[-1])
def on_street(g, s, off=0., turn=0.): x, z, a = along(s, off); return g.at(x, G, z, ry=a + turn)          # its frame: +z on along the street to the north, +x towards the lake
def ringed(g, W, L, h=1.4): stop(g, [(-W / 2, -L / 2), (W / 2, -L / 2), (W / 2, L / 2), (-W / 2, L / 2)], w=.3, y1=h, closed=True)
def mound(g, W, L, H, mat, rocks=True, crest=None, seed=1):
    """a bed of flowers heaped up, edged with stones; crest: tall stalks along its back, of that colour"""
    r = np.random.default_rng(seed); n = 18; f = lambda t: np.array([W / 2 * np.sign(math.cos(t)) * abs(math.cos(t)) ** .7, L / 2 * np.sign(math.sin(t)) * abs(math.sin(t)) ** .7]); A = [f(t) for t in np.linspace(2 * math.pi, 0, n + 1)]
    P = np.array([[(x * k, H * (1 - k ** 2.2) + .10 * (k < .98), z * k) for x, z in A] for k in (1., .82, .6, .36, .12)]); g.net(P, mat, uv=np.stack([P[..., 0], -P[..., 2]], 2).reshape(-1, 2) + r.uniform(0, 1, 2))
    if rocks: [ell(g, (x * 1.03, .06, z * 1.03), (r.uniform(.22, .4), r.uniform(.14, .26), r.uniform(.2, .36)), 'm_rock', 7, 4) for x, z in A[:-1]]
    for i in range(int(L * 3.4) if crest else 0):
        z = r.uniform(-.44, .44) * L; x = r.normal(0, .12) * W * .5; y = H * (1 - (abs(z) / (L / 2)) ** 2.2) * .9; t = y + r.uniform(.4, .75); g.tube([(x, y - .1, z), (x + r.uniform(-.1, .1), t, z)], .014, 'p#4f8a3a', n=3, caps=False); q = g.at(x, t, z, ry=r.uniform(0, 360), rx=r.uniform(-30, 30))
        with q: g.lathe([(.012, 0), (.05, .05), (.12, .12)], 'p' + crest[i % len(crest)], 6); g.lathe([(.10, .12), (.01, .03)], 'p#f0c8d0', 6)
def palm(g, x, z, h=1.7, n=9, seed=0):
    r = np.random.default_rng(seed); g.tube([(x, 0, z), (x, h * .35, z)], .05, 'p#6a5236', n=5)
    for i in range(n):
        a = i * 2.4 + r.uniform(-.2, .2); l = h * r.uniform(.55, .75); dx, dz = math.cos(a), math.sin(a); e = r.uniform(.5, .9); fn = lambda u, v: np.array([x + dx * l * v - dz * (u - .5) * .26 * np.sin(math.pi * np.clip(v * .9 + .1, 0, 1)), h * .35 + l * e * v * (1.5 - v) , z + dz * l * v + dx * (u - .5) * .26 * np.sin(math.pi * np.clip(v * .9 + .1, 0, 1))]); g.sheet(fn, 1, 5, 'p#4a7a38'); g.sheet(lambda u, v, f=fn: f(1 - u, v), 1, 5, 'p#3a6230')
def tram(g):
    """the old tram made again: red below, yellow above, flowers at every window"""
    for k in (-1, 1):
        with g.at(0, 0, k * 3.75):
            g.box(-1.02, .42, -3.2, 1.02, 1.18, 3.2, 'p#c0181e', r=.05); g.box(-1.04, 1.16, -3.22, 1.04, 1.26, 3.22, 'p#f0c83a'); g.box(-1.0, 2.08, -3.18, 1.0, 2.34, 3.18, 'p#e8b82a', r=.04); fn = lambda u, v: np.array([1.08 * np.cos(math.pi * u), 2.34 + .30 * np.sin(math.pi * u), 3.35 * (2 * v - 1)]); g.sheet(fn, 8, 1, 'p#d8d2c0')
            for z in np.linspace(-3.12, 3.12, 6): [g.box(x - .04, 1.26, z - .05, x + .04, 2.08, z + .05, 'p#e8b82a') for x in (-.97, .97)]
            for x in (-.98, .98): g.box(x - .10, 1.22, -3.0, x + .10, 1.50, 3.0, 't_mix', r=.06)
            [g.box(-.92, 1.26, z - .04, .92, 2.08, z + .04, 'p#6a5a4a') for z in (-3.12, 3.12)]; [ring_(g, (x, .36, z), .26, .06, 'p#2a2624', 10) for x in (-.8, .8) for z in (-1.9, 1.9)]
    g.tube([(0, 2.6, 0), (0, 3.6, -1.6)], .025, 'p#4a4640', n=4); g.box(-1.5, 0, -7.4, 1.5, .34, 7.4, 't_poin', r=.12)
    for x in (-1.95, 1.95): [g.tube([(x, 0, z), (x, .62, z)], .03, 'p#c4a85a', n=4) for z in np.linspace(-7.8, 7.8, 12)]; [g.tube([(x, y, -7.8), (x, y, 7.8)], .022, 'p#d0b46a', n=4) for y in (.24, .52)]
    ringed(g, 4.0, 15.8)
def jars(g):
    """brown jars with dragons round them, on white pebbles among flamingo flowers and red leaves"""
    g.box(-2.6, 0, -4.4, 2.6, .10, 4.4, 'p#e6e3da', r=.03); prof = [(.16, 0), (.30, .16), (.37, .42), (.33, .70), (.22, .84), (.20, .92), (.25, .98)]
    for i, (x, z, s) in enumerate(((-1.1, -2.9, 1.5), (.9, -1.7, 1.15), (-.6, -.2, 1.7), (1.3, .9, 1.35), (-1.3, 1.9, 1.2), (.5, 3.0, 1.55))):
        with g.at(x, .08, z, ry=i * 70, s=s): g.lathe(prof, 't_jar', 14); g.lathe([(.22, .98), (.17, .94), (.15, .7)], 'p#2a1a14', 10)
    for i, (x, z, r) in enumerate(((-1.9, -1.4, .55), (1.9, -3.4, .6), (1.9, -.4, .5), (-2.0, .5, .55), (1.7, 2.2, .6), (-.6, 3.8, .55), (.2, -3.8, .5), (-1.9, 3.3, .5))): ell(g, (x, .14, z), (r, r * .7, r), 't_poin', 9, 5)
    [palm(g, x, z, 1.9, 8, i) for i, (x, z) in enumerate(((-2.1, -3.8), (2.1, 3.9), (.1, 1.3)))]; ringed(g, 5.4, 9.0)
def bridge(g):
    """the Long Biên bridge, a couple of dozen paces long: three humps of grey girders over a bank of flowers"""
    mound(g, 5.2, 17.6, .7, 't_mix', True, None, 5); y0 = 1.5; n = 6; w = 2.75; T = lambda a, b, r=.045: g.tube([a, b], r, 'p#8a9094', n=4, caps=False)
    for x in (-.85, .85):
        top = []
        for i in range(3 * n + 1): h = [.55, 1.5, 2.15, 2.4, 2.15, 1.5][i % n]; top.append((x, y0 + h, (i / n - 1.5) * 2 * w))
        for a, b in zip(top[:-1], top[1:]): T(a, b, .06); T((x, y0, a[2]), (x, y0, b[2]), .06); T((x, y0, a[2]), a); T((x, y0, a[2]), b, .03); T(a, (x, y0, b[2]), .03)
        T((x, y0, top[-1][2]), top[-1])
    g.box(-.8, y0 - .06, -1.5 * 2 * w, .8, y0, 1.5 * 2 * w, 'p#6a6258'); [g.box(-.95, .2, q * w - .3, .95, y0 - .06, q * w + .3, 'p#a89a86') for q in (-3, -1, 1, 3)]; [T((-.85, y0 + 2.15, z), (.85, y0 + 2.15, z), .03) for z in ((i / n - 1.5) * 2 * w for i in range(3 * n) if i % n in (2, 3, 4))]; ringed(g, 5.2, 17.4)
def khue(g):
    """the pavilion of the Constellation of Literature, of flowers"""
    mound(g, 5.0, 5.0, .45, 't_red', True, None, 9); [g.box(x - .26, .2, z - .26, x + .26, 2.4, z + .26, 't_poin') for x in (-1.0, 1.0) for z in (-1.0, 1.0)]; g.box(-1.45, 2.4, -1.45, 1.45, 2.58, 1.45, 'm_lacq'); g.box(-1.0, 2.58, -1.0, 1.0, 4.1, 1.0, 'p#8a2a22')
    for a in (0, 90, 180, 270):
        with g.at(0, 3.32, 0, ry=a): P = [(.50 * math.cos(t), .50 * math.sin(t), 1.03) for t in np.linspace(0, 2 * math.pi, 19)]; g.tube(P, .05, 'p#f0c83a', n=4); [g.tube([(.10 * math.cos(t), .10 * math.sin(t), 1.03), (.5 * math.cos(t), .5 * math.sin(t), 1.03)], .025, 'p#f0c83a', n=3) for t in np.arange(12) * math.pi / 6]
    with g.at(0, 4.1, 0): hip(g, 3.3, 3.3, 0, .55, 2.0, .28, curl=.25, nu=6, nv=3); g.box(-.95, .55, -.95, .95, .95, .95, 'p#8a2a22'); 
    with g.at(0, 5.05, 0): hip(g, 2.8, 2.8, 0, .9, 1.2, .28, curl=.25, nu=6, nv=3)
    ringed(g, 5.0, 5.0)
def village(g):
    """a thatched house behind bamboo, a well, a row of areca"""
    mound(g, 5.0, 9.6, .28, 't_mix', False, None, 3); g.box(-1.3, .2, -2.2, 1.0, 1.75, 1.2, 'p#c8b48a', skip='y'); g.box(1.0, .25, -.9, 1.02, 1.5, .1, 'p#4a3626')
    for s in (-1, 1): fn = lambda u, v, s=s: np.array([-.15 + s * 1.75 * (1 - v) , 1.55 + 1.25 * v, 2.0 * (2 * u - 1) * (1 if s > 0 else -1) - .5]); g.sheet(fn, 3, 2, 'p#b89a5a')
    [g.net(np.array([[(-1.3, 1.7, z), (1.0, 1.7, z)], [(-.17, 2.75, z), (-.13, 2.75, z)]]) if q > 0 else np.array([[(1.0, 1.7, z), (-1.3, 1.7, z)], [(-.13, 2.75, z), (-.17, 2.75, z)]]), 'p#c8b48a') for q, z in ((1, 1.2), (-1, -2.2))]
    r = np.random.default_rng(3)
    for i in range(16):
        x, z, h = r.uniform(-1.9, 1.9), r.uniform(2.3, 4.4) * (1 if i % 4 else -1) , r.uniform(3.0, 4.6); b = r.uniform(-.5, .5, 2); P = [(x, .1, z), (x + b[0] * .3, h * .6, z + b[1] * .3), (x + b[0] * 1.6, h, z + b[1] * 1.6)]; g.tube(P, [.045, .035, .012], 'p#7a9a3e', n=4, caps=False)
        for q in range(7):
            t = r.uniform(.5, 1); c = np.array(P[1]) * (1 - t) + np.array(P[2]) * t; d = r.uniform(-1, 1, 3) * (.55, .3, .55); e = np.cross(d, (0, 1, 0)); e = e / (np.linalg.norm(e) + 1e-9) * .09; g.quad(c - e, c + e, c + d + e * .2, c + d - e * .2, 'p#6a9038'); g.quad(c + e, c - e, c + d - e * .2, c + d + e * .2, 'p#5a7e30')
    with g.at(1.5, .1, -3.5): g.lathe([(.55, 0), (.55, .62), (.42, .62), (.42, .1)], 'm_rock', 14, sharp=(1, 2))
    ringed(g, 5.0, 9.6)
def hats(g):
    """three conical hats wide as a room, leaning among the flowers"""
    mound(g, 5.2, 8.6, .5, 't_red', True, None, 7)
    for x, z, r, rx, rz in ((-.6, -2.4, 1.7, 14, 10), (.8, .4, 1.35, -12, -14), (-.7, 2.7, 1.5, 10, 16)):
        with g.at(x, .55, z, rx=rx, rz=rz): g.lathe([(r, 0), (r * .5, r * .42), (.02, r * .82)], 'p#e6d6a2', 22); [g.lathe([(r * (1 - k) + .012, r * .82 * k), (r * (1 - k - .02) + .012, r * .82 * (k + .02))], 'p#c8b070', 22) for k in (.12, .3, .48, .66)]
    ringed(g, 5.2, 8.6)
def wheels(g):
    """bicycles laden with flowers, two baskets on a pole, as at the market before dawn"""
    for i, (x, z, a, m) in enumerate(((-1.2, -2.2, 24, 't_mix'), (.9, -.4, -18, 't_poin'), (-.9, 1.6, 12, 't_red'))):
        with g.at(x, 0, z, ry=a):
            [ring_(g, (0, .34, q), .32, .022, 'p#2a2a2c') for q in (-.52, .52)]; T = lambda *p: g.tube(list(p), .018, 'p#3a5a48', n=4); T((0, .34, -.52), (0, .86, -.18), (0, .34, -.1), (0, .34, -.52)); T((0, .86, -.18), (0, .9, .36), (0, .34, -.1)); T((0, .34, .52), (0, 1.02, .32)); T((-.26, 1.04, .30), (.26, 1.04, .30)); g.box(-.07, .92, -.36, .07, .98, -.10, 'p#1a1a1c', r=.02); ell(g, (0, .98, -.62), (.52, .42, .42), m, 11, 7); ell(g, (.34, .62, -.56), (.24, .3, .34), m, 8, 5); ell(g, (-.34, .62, -.56), (.24, .3, .34), m, 8, 5); ell(g, (0, 1.14, .52), (.26, .24, .22), m, 8, 5)
    g.tube([(1.0, .92, 1.5), (1.1, 1.0, 2.4), (1.0, .92, 3.3)], .025, 'p#b8944a', n=5)
    for z in (1.5, 3.3): ell(g, (1.0, .40, z), (.42, .26, .42), 't_mix' if z < 2 else 't_poin', 11, 6); [g.tube([(1.0 + .36 * math.cos(t), .30, z + .36 * math.sin(t)), (1.0, .92, z)], .008, 'p#8a6a3a', n=3) for t in (0, 2.1, 4.2)]
    ringed(g, 4.0, 7.0)
def drum(g):
    mound(g, 4.6, 4.6, .5, 't_poin', True, None, 4)
    with g.at(0, .45, 0): g.lathe([(1.0, 0), (.86, .5), (.80, .9), (1.12, 1.25), (1.16, 1.5), (1.1, 1.56)], 'p#8a6e3a', 26, sharp=(5,)); g.lathe([(1.1, 1.56), (.02, 1.58)], 'p#a88a4a', 26); [g.lathe([(r + .03, 1.575), (r - .03, 1.585)], 'p#5a4422', 24) for r in (.98, .78, .5)]; [g.tube([(.10 * math.cos(t), 1.60, .10 * math.sin(t)), (.44 * math.cos(t), 1.60, .44 * math.sin(t))], [.05, .008], 'p#d8b85a', n=3) for t in np.arange(12) * math.pi / 6]
    ringed(g, 4.6, 4.6)
def phoenix(g):
    """a pair of phoenixes of flowers and leaves, face to face"""
    mound(g, 5.2, 11.5, .5, 't_mix', True, None, 6)
    for s in (-1, 1):
        with g.at(0, .4, s * 1.5, ry=0 if s > 0 else 180):
            ell(g, (0, 1.15, .9), (.55, .55, .95), 't_red', 12, 8); limb(g, [(0, 1.4, .2), (0, 2.1, -.25), (0, 2.65, -.15), (0, 2.8, -.5)], (.34, .2, .15, .13), 't_red', 9, 3); g.tube([(0, 2.8, -.55), (0, 2.72, -.85)], [.07, .01], 'p#e8b82a', n=5); [g.tube([(0, 2.9, -.45), (q * .1, 3.25, -.2 + q * .1)], [.03, .015], 'p#e8b82a', n=4) for q in (-1, 0, 1)]; [g.tube([(q * .2, .8, .9), (q * .22, 0, .8)], .05, 'p#c8962a', n=5) for q in (-1, 1)]
            for i in range(7): t = (i - 3) * .24; fn = lambda u, v, t=t, i=i: np.array([np.sin(t) * 2.5 * v + (u - .5) * (.16 + .30 * v), 1.2 + 2.0 * np.sin(v * 1.9) - .25 * abs(i - 3) * v, 1.5 + 2.3 * v]); m = ('t_poin', 't_mix', 'p#4f8a3a')[i % 3]; g.sheet(fn, 1, 6, m); g.sheet(lambda u, v, f=fn: f(1 - u, v), 1, 6, m)
    ringed(g, 5.2, 11.5)
def tower(g):
    """before the king's statue: a tower of flowers six metres high, nine dragons about it"""
    g.lathe([(2.3, 0), (2.1, .6), (1.75, .7), (1.6, 1.6), (1.3, 1.7), (1.15, 2.7), (.9, 2.8), (.75, 3.8), (.5, 3.9), (.35, 4.9), (.05, 5.6)], 't_mix', 20, sharp=(1, 2, 3, 4, 5, 6, 7, 8)); [g.lathe([(r + .06, y), (r + .10, y + .12), (r + .02, y + .2)], 't_poin', 20) for r, y in ((2.1, .55), (1.6, 1.55), (1.15, 2.65), (.75, 3.75), (.35, 4.85))]; g.ball(0, 5.8, 0, .28, 'p#f0c83a', 10, 7)
    for i in range(9):
        a = i * 2 * math.pi / 9; y = [.8, 1.7, 2.6][i % 3]; r = [2.0, 1.55, 1.15][i % 3]; P = [((r + .12 + .10 * math.sin(k * 1.4)) * math.cos(a + k * .10), y + .24 * k + .1 * math.sin(k * 2.), (r + .12 + .10 * math.sin(k * 1.4)) * math.sin(a + k * .10)) for k in range(6)]; P.append(((r + .75) * math.cos(a + .55), y + 1.35, (r + .75) * math.sin(a + .55))); g.tube(P, [.02, .06, .09, .11, .11, .12, .16], 'p#e0a82a', n=6); e = P[-1]; ell(g, (e[0] * 1.03, e[1], e[2] * 1.03), (.17, .13, .17), 'p#d8961e', 7, 5)
    ringed(g, 4.4, 4.4)
def vase(g):
    """a vase woven of rattan, lotuses in it"""
    g.lathe([(.7, 0), (.95, .7), (.8, 1.6), (.4, 2.1), (.5, 2.4)], 'p#b0884a', 16); [g.lathe([(r + .015, y), (r + .015, y + .06)], 'p#7a5a2c', 16) for r, y in ((.80, .3), (.94, .7), (.88, 1.2), (.62, 1.85))]
    for i in range(6):
        a = i * 1.05; h = 3.3 + .55 * (i % 3); x, z = .75 * math.cos(a), .75 * math.sin(a); g.tube([(0, 2.2, 0), (x * .6, h - .5, z * .6), (x, h, z)], .025, 'p#4f8a3a', n=4)
        with g.at(x, h, z, rx=12 * math.sin(a), rz=-12 * math.cos(a)):
            for q in range(7): t = q * .9; c, s = math.cos(t), math.sin(t); fn = lambda u, v, c=c, s=s: np.array([c * .34 * np.sin(v * 1.9) - s * (u - .5) * .30 * np.sin(math.pi * np.clip(v, .04, .98)), .52 * v, s * .34 * np.sin(v * 1.9) + c * (u - .5) * .30 * np.sin(math.pi * np.clip(v, .04, .98))]); g.sheet(fn, 1, 3, 'p#f0a8bc'); g.sheet(lambda u, v, f=fn: f(1 - u, v), 1, 3, 'p#e88aa6')
    ringed(g, 1.9, 1.9)
def fan(g):
    """a folding fan of wood, tall as two men"""
    for i in range(15):
        with g.at(0, .25, 0, rz=-78 + i * 156 / 14): g.box(-.05, 0, -.03 + .004 * i, .05, 1.2, .004 * i, 'p#7a4a26'); g.quad((-.12, 1.1, .02 + .003 * i), (.12, 1.1, .02 + .003 * i), (.33, 2.9, .02 + .003 * i), (-.33, 2.9, .02 + .003 * i), 'p#e8c88a' if i % 2 else 'p#d8b070'); g.quad((.12, 1.1, -.05), (-.12, 1.1, -.05), (-.33, 2.9, -.05), (.33, 2.9, -.05), 'p#c8a062')
    g.box(-1.6, 0, -.35, 1.6, .3, .35, 't_poin', r=.08); ringed(g, 3.4, .8)
def gate(g, W, i, h=5.2, mat='t_red'):
    """two posts of flowers and a banner across the street"""
    for q in (-1, 1): g.box(q * W - .28, 0, -.28, q * W + .28, h + .7, .28, mat); g.box(q * W - .5, 0, -.5, q * W + .5, .7, .5, 't_poin', r=.1); stop(g, [(q * W - .4, 0), (q * W + .4, 0)], w=.8, y1=2.)
    both(g, -W + .28, h - .65, W - .28, h + .65, i, .03)
def people(g, L, r, coat=True):
    """who stands about: (x, z, looks towards, what he does); 'photo': holds up a camera"""
    for x, z, a, k in L:
        with g.at(x, G, z): folk(g, 0, 0, a, r, coat=coat, child=k == 'child', arm=(.30, 1.42, .04) if k == 'photo' else (.25, 1.15, .22) if k == 'point' else None)
        if k == 'photo': q = math.radians(a); g.box(x + .36 * math.sin(q) - .05, G + 1.34, z + .36 * math.cos(q) - .05, x + .36 * math.sin(q) + .05, G + 1.42, z + .36 * math.cos(q) + .05, 'p#17181a')
STREET = [(44, tram), (86, lambda g: mound(g, 4.6, 12.5, 1.0, 't_red', True, ('#f6f0e6', '#f0a0b4', '#f6f0e6'), 2)), (118, hats), (152, bridge), (186, jars), (214, khue), (246, village), (282, lambda g: mound(g, 4.4, 11.0, .9, 't_poin', True, ('#f6f0e6', '#f0c83a'), 8)), (312, phoenix), (346, drum), (372, wheels), (404, lambda g: mound(g, 4.4, 12.0, .9, 't_mix', True, ('#f0a0b4', '#f6f0e6'), 10)), (436, hats), (468, wheels), (500, lambda g: mound(g, 3.8, 10.0, .8, 't_red', True, ('#f6f0e6',), 11))]
def half(s): x, z = along(s)[:2]; return float(np.interp(s, [0, 300, 380, 520, S1], [8.8, 8.8, 7.1, 7.1, 5.4]))
def flowers(k):
    """the street of flowers, its southern half or its northern"""
    g = Kit(lm=0); r = np.random.default_rng(20 + k); lo, hi = ((0, 262), (262, S1))[k]
    for s, fn in STREET:
        if lo <= s < hi:
            with on_street(g, s): fn(g)
            n = 5
            for i in range(n):
                q = 1 if (i + int(s)) % 2 else -1; o = q * r.uniform(3.6, half(s) - 1.0); t = s + r.uniform(-7, 7); x, z, a = along(t, -o); cx, cz, _ = along(s + r.uniform(-3, 3)); people(g, [(x, z, math.degrees(math.atan2(cx - x, cz - z)) + r.uniform(-15, 15), ('photo', '', 'point', 'child', '')[i])], r)
    for s, W in (((18, 8.6),) if k == 0 else ((S1 - 14, 5.9),)):
        with on_street(g, s): gate(g, W, 0)
    if k == 0:
        with g.at(3786.5, Y - .13 + .02, -1087.0, ry=0): tower(g)
        with g.at(3780.5, Y, -1098.5): vase(g)
        with g.at(3785.0, Y, -1073.5): vase(g)
    else:
        with g.at(3530.5, Y, -1391.0, ry=36): fan(g)
    # beds along both kerbs, a pot at each end; free where a street comes in
    for i, s in enumerate(np.arange(max(lo, 34), min(hi, S1 - 30), 13.)):
        for q in (-1, 1):
            if q > 0 and any(a < s + 6 and s - 6 < b for a, b in ((52, 78), (182, 212), (244, 274), (346, 372))): continue
            with on_street(g, s + 1.5 * q, -q * (half(s) - .75)):
                m = ('t_red', 't_mix', 't_poin', 't_mix')[(i + (q > 0)) % 4]; n = 8; f = lambda u, v: np.array([.62 * (2 * u - 1), .12 + .38 * np.sin(math.pi * u) ** .6 * (1 + .16 * np.sin(v * 23 + i)) * (1 - np.abs(2 * v - 1) ** 9), 9. * (.5 - v)]); g.sheet(f, 5, n + 4, m); g.box(-.70, 0, -4.6, .70, .17, 4.6, 'p#e8e4da', skip='Y')
            for e in (-6.2, 6.2):
                with on_street(g, s + 1.5 * q + e, -q * (half(s) - .6)): g.lathe([(.15, 0), (.21, .32)], 'p#a85a3a', 7); ell(g, (0, .46, 0), (.25, .22, .25), ('t_poin', 't_mix')[i % 2], 7, 5)
    return g
def lake_turtle(g):
    """a turtle of glazed tiles, large as a car, on the bank"""
    ell(g, (0, .95, 0), (1.5, .85, 2.0), 'p#4a7aa8', 16, 8); [g.lathe([(1.52 * k + .02, .95 + .85 * math.sqrt(max(0, 1 - k * k))), (1.52 * k - .04, .98 + .85 * math.sqrt(max(0, 1 - (k - .03) ** 2)))], 'p#e6ecec', 16) for k in (.35, .65)]; g.box(-1.35, .42, -1.85, 1.35, .72, 1.85, 'p#e6ecec', r=.14)
    limb(g, [(0, .8, 1.7), (0, 1.25, 2.4), (0, 1.55, 2.75)], (.34, .30, .30), 'p#7aa8c8', 9, 3); ell(g, (0, 1.66, 2.95), (.30, .27, .42), 'p#7aa8c8', 10, 7); [ell(g, (q * 1.35, .28, z), (.42, .28, .52), 'p#5a8ab4', 8, 5) for q in (-1, 1) for z in (-1.2, 1.2)]; g.box(-2.2, 0, -2.6, 2.2, .14, 3.4, 't_poin', r=.05); ringed(g, 4.4, 6.0)
def millennium():
    """October 2010: ten days for the thousand years"""
    g = Kit(lm=0); r = np.random.default_rng(33)
    # lights hung across Đinh Tiên Hoàng, a lotus in the middle of each
    for i, s in enumerate(np.arange(40, S1 - 40, 33)):
        W = half(s) + 1.1
        with on_street(g, s):
            for q in (-1, 1): g.tube([(q * W, 0, 0), (q * W, 6.6, 0)], .05, 'p#8f969a', n=5, caps=False)
            c = lambda t: (W * t, 6.5 - .9 * (1 - t * t), 0); g.tube([c(t) for t in np.linspace(-1, 1, 9)], .012, 'p#3a3a3a', n=3, caps=False); [g.ball(*c(t), .07, 'p_lit', 5, 3) for t in np.linspace(-.94, .94, 17)]
            for q in range(7): t = (q - 3) * .42; e = np.array([math.sin(t), math.cos(t)]); f = np.array([e[1], -e[0]]); a = np.array([0, 5.05]); P = [a, a + e * .42 + f * .17, a + e * .85, a + e * .42 - f * .17]; g.quad(*[(x, y, .02) for x, y in P], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc'); g.quad(*[(x, y, -.02) for x, y in P[::-1]], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc')
        for q in (-1, 1):
            with on_street(g, s + 16, q * (half(s) + 1.0)): g.tube([(0, 0, 0), (0, 5.2, 0)], .04, 'p#8f969a', n=5, caps=False); fl = lambda u, v, q=q: np.array([-q * (.1 + 1.25 * u), 5.0 - 1.0 * (1 - v) + .10 * np.sin(u * 4), .16 * np.sin(u * 5 + i)]); g.sheet(fl, 4, 1, 'p#d0181e'); g.sheet(lambda u, v, f=fl: f(1 - u, v), 4, 1, 'p#d0181e')
    # the stage before the statue: low, so that the king looks over it
    with g.at(3781.5, G + .13, -1086.5, ry=math.degrees(math.atan2(-.962, -.273))):
        g.box(-8, 0, -3.2, 8, .95, 3.2, 'p#a81c22', r=.03); g.box(-3, 0, 3.2, 3, .32, 4.4, 'p#a81c22'); g.box(-2.6, .32, 3.2, 2.6, .64, 3.9, 'p#a81c22'); stop(g, [(-8, 3.0), (-8, -3), (8, -3), (8, 3.0), (-8, 3.0)], y1=1.2)
        for q in (-1, 1):
            g.box(q * 6.2 - 2.9, .95, -2.9, q * 6.2 + 2.9, 3.9, -2.7, 'p#5a1016'); g.picture((q * 6.2 - 2.8, 1.25, -2.69), (q * 6.2 + 2.8, 1.25, -2.69), (q * 6.2 + 2.8, 3.5, -2.69), (q * 6.2 - 2.8, 3.5, -2.69), 't_stage'); [g.box(q * 8.4 - .35, .95 + .75 * k, .6, q * 8.4 + .35, 1.65 + .75 * k, 1.3, 'p#17181a', r=.03) for k in range(4)]
        for i in range(12): fx = -7.4 + i * 1.35; ell(g, (fx, 1.08, 2.8), (.3, .26, .24), 't_poin', 7, 5)
    with g.at(3577.0, Y, -1290.0, ry=70, s=.86): lake_turtle(g)
    # balloons over the water
    for i in range(26): x, z, h = 3648 + 9 * math.cos(i * 2.4) * math.sqrt(i / 26), -1118 + 9 * math.sin(i * 2.4) * math.sqrt(i / 26), 17 + 5 * math.sin(i * 1.7); g.ball(x, G + h, z, .55, 'p' + ('#d8181e', '#f0c83a', '#d8181e', '#e8605a')[i % 4], 8, 6)
    L = []
    for i in range(26): s = r.uniform(30, S1 - 40); q = r.choice([-1, 1]); x, z, a = along(s, q * (half(s) + r.uniform(1.6, 3.2))); L.append((x, z, a + r.uniform(0, 360), ('', 'photo', '', 'child')[i % 4]))
    people(g, [(x, z, a, k) for x, z, a, k in L if np.hypot(*(TREES - (x, z)).T).min() > .9 and not LAKE.buffer(.6).contains(Point(x, z))], r, coat=False); return g
def toycar(g, x, z, a, col, r):
    """a small electric car with a child in it"""
    with g.at(x, G, z, ry=a): g.box(-.34, .12, -.60, .34, .42, .62, 'p' + col, r=.08); g.box(-.28, .42, -.52, .28, .60, -.34, 'p' + col, r=.05); g.box(-.27, .42, .20, .27, .52, .56, 'p' + col, r=.05); [ring_(g, (q * .34, .15, w), .11, .05, 'p#1c1d1f', 8) for q in (-1, 1) for w in (-.40, .40)]
    with g.at(x, G - .18, z): folk(g, -.10 * math.sin(math.radians(a)), -.10 * math.cos(math.radians(a)), a, r, child=True, sit=True, arm=(.30, 1.05, .10))
def barrier(g, W, signs=1):
    """what closed the street: a row of low railings, a board on the first"""
    n = max(2, round(2 * W / 2.1)); w = 2 * W / n
    for i in range(n):
        if i == n // 2 and n > 2: continue                                                            # a gap to walk through
        x = -W + i * w + .08; g.tube([(x, 0, 0), (x, 1.05, 0), (x + w - .16, 1.05, 0), (x + w - .16, 0, 0)], .022, 'p#c8ccd0', n=4); g.tube([(x, .2, 0), (x + w - .16, .2, 0)], .015, 'p#c8ccd0', n=4); [g.tube([(x + k * (w - .16) / 6, .2, 0), (x + k * (w - .16) / 6, 1.05, 0)], .009, 'p#c8ccd0', n=3, caps=False) for k in range(1, 6)]; [g.box(x + q * (w - .16) - .03, 0, -.25, x + q * (w - .16) + .03, .04, .25, 'p#9a9ea2') for q in (0, 1)]; i in (0, n - 1) and both(g, x + .06, .50, x + w - .22, .84, 3, .03); stop(g, [(x, 0), (x + w - .16, 0)], w=.2, y1=1.1)
def bunch(g, x, z, r):
    """somebody who sells balloons"""
    with g.at(x, G, z): folk(g, 0, 0, r.uniform(0, 360), r, arm=(.20, 1.5, .1))
    for i in range(16): a, h = i * 2.4, 2.4 + .9 * (i / 16) + .2 * (i % 3); q = .16 * math.sqrt(i + .5); c = (x + .2 + q * math.cos(a), G + h, z + q * math.sin(a)); g.ball(*c, .15, 'p' + ('#e83a4a', '#f0c83a', '#3a8ad8', '#f6f0f0', '#e86aa8', '#4ab05a')[i % 6], 7, 5, 1.15); g.tube([c, (x + .2, G + 1.5, z)], .004, 'p#d8dade', n=3, caps=False)
def stroll(k):
    """the week's end on foot, two halves: railings at every way in, what people did there"""
    g = Kit(lm=0); r = np.random.default_rng(50 + k); W = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../on-foot.json'))
    for x, z, a, w in W['gates']:
        if (z < -1190) == (k == 0):
            with g.at(x, G, z, ry=a): barrier(g, w)
    if k == 1:
        for i in range(7): t = i * .9; x, z, a = along(222 + 13 * math.sin(t), 5.2 * math.cos(t)); toycar(g, x, z, r.uniform(0, 360), ('#d8283a', '#f0c83a', '#3a7ad8', '#e86aa8', '#4ab05a', '#f2f2ee', '#e8802a')[i], r)
        # a rope that is turned, who jumps it, who looks on
        x0, z0, a0 = along(168, 1.5); L = [(x0 + 3.4 * math.sin(math.radians(a0)), z0 + 3.4 * math.cos(math.radians(a0)), a0 + 180, 'point'), (x0 - 3.4 * math.sin(math.radians(a0)), z0 - 3.4 * math.cos(math.radians(a0)), a0, 'point')] + [(x0 + d * math.sin(math.radians(a0)), z0 + d * math.cos(math.radians(a0)), a0 + 90, q) for d, q in ((-1.0, 'child'), (.1, ''), (1.1, 'child'))] + [(*along(168 + d, 1.5 + o)[:2], along(168)[2] + (90 if o < 0 else 270), '') for d, o in ((-2.4, -4.2), (.4, -4.6), (2.2, -4.0), (-1.4, 4.2), (1.6, 4.5))]
        people(g, L, r, False); q = [np.array([x0 + 3.1 * t * math.sin(math.radians(a0)), G + 1.05 + 1.15 * (1 - t * t), z0 + 3.1 * t * math.cos(math.radians(a0))]) for t in np.linspace(-1, 1, 11)]; g.tube(q, .012, 'p#e8c23a', n=4)
        # a band on the road by the post office
        bx, bz, ba = along(96, -5.6); d = np.array([math.sin(math.radians(ba + 90)), math.cos(math.radians(ba + 90))]); e = np.array([d[1], -d[0]])
        for i in range(4):
            c = np.array([bx, bz]) + e * (i - 1.5) * 1.15
            with g.at(c[0], G, c[1]): folk(g, 0, 0, ba + 90, r, top='#24262a', arm=(.24, 1.02, -.10))
            if i < 3:
                with g.at(c[0] + d[0] * .20, G + 1.02, c[1] + d[1] * .20, ry=ba + 90, rz=62): g.lathe([(.02, -.5), (.02, .0), (.12, .06), (.09, .18), (.15, .30), (.10, .42), (.001, .43)], 'p' + ('#b8763a', '#7a3a1e', '#1a1a1c')[i], 9)
            else:
                with g.at(c[0] + d[0] * .32, G, c[1] + d[1] * .32): g.box(-.18, 0, -.18, .18, .5, .18, 'p#c89a5a', r=.02)
        for q in (-1, 1): c = np.array([bx, bz]) + e * q * 3.0; g.box(c[0] - .22, G, c[1] - .2, c[0] + .22, G + 1.15, c[1] + .2, 'p#17181a', r=.03)
        L = []
        for i in range(15): t = -1.15 + 2.3 * i / 14 + r.uniform(-.05, .05); R_ = 4.6 + r.uniform(0, 1.5); v = d * math.cos(t) + e * math.sin(t); c = np.array([bx, bz]) + v * R_; L.append((c[0], c[1], math.degrees(math.atan2(-v[0], -v[1])), ('', '', 'photo', 'child', '')[i % 5]))
        people(g, L, r, False); bunch(g, *along(196, -4.5)[:2], r)
        # a dance before the statue
        cx, cz, ca = along(248, -1.0)
        for i in range(12): x, z = cx + (i % 4 - 1.5) * 1.5 * math.cos(math.radians(ca)) + (i // 4 - 1) * 1.6 * math.sin(math.radians(ca)), cz - (i % 4 - 1.5) * 1.5 * math.sin(math.radians(ca)) + (i // 4 - 1) * 1.6 * math.cos(math.radians(ca)); q = g.at(x, G, z); q.__enter__(); folk(g, 0, 0, ca + 90, r, top='#d8283a' if i % 2 else '#f2f2ee', legs='#17181a', arm=(.32, 1.62, .30)); q.__exit__(None, None, None)
    else:
        # who draws faces by the water, their samples on a stand
        for i, (x, z, a) in enumerate((q for q in paved(bank(3.4, 120, 60)) if q[1] < -1200 and q[0] > 3530)):
            if i > 2: break
            with g.at(x, Y, z, ry=a + 180):
                g.box(-.5, .5, -.02, .5, 1.5, .02, 'p#f4f1e6'); WORD(g, -.5, 1.52, .5, 1.74, 7, .02); [g.box(q * .24 - .18, 1.0 - .44 * w, .021, q * .24 + .18, 1.44 - .44 * w, .026, 'p#c8c2b4') for q in (-1, 1) for w in (0, 1)]; [ell(g, (q * .24, 1.25 - .44 * w, .03), (.09, .12, .01), 'p#6a6258', 8, 5) for q in (-1, 1) for w in (0, 1)]; [g.tube([(q * .42, 0, .22), (q * .42, 1.74, -.02), (q * .42, 0, -.3)], .015, 'p#6a5a44', n=4) for q in (-1, 1)]
                folk(g, 1.0, .3, 60, r, sit=True, arm=(.40, 1.12, .0)); folk(g, 1.75, .95, 240, r, sit=True); g.box(.82, 0, .15, 1.18, .42, .48, 'p#3a6ab0', r=.02); g.box(1.58, 0, .8, 1.92, .42, 1.12, 'p#c83a3a', r=.02)
        for s in (470, 545): bunch(g, *along(s, 2.5)[:2], r)
        for i in range(4): x, z, a = along(505 + 4.5 * math.sin(i * 1.7), 3.4 * math.cos(i * 1.7)); toycar(g, x, z, r.uniform(0, 360), ('#e86aa8', '#3a7ad8', '#f0c83a', '#d8283a')[i], r)
        # shuttlecocks kicked in a ring
        c = np.array(along(430, 0)[:2]); people(g, [(c[0] + 2.3 * math.cos(t), c[1] + 2.3 * math.sin(t), math.degrees(math.atan2(-math.cos(t), -math.sin(t))), ('', '', 'point', '', '')[i]) for i, t in enumerate(np.arange(5) * 1.257)], r, False); g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
        with g.at(c[0], 0, c[1]): g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
    return g
ALL = dict(pho_hoa_1=(lambda: flowers(0), 3.), pho_hoa_2=(lambda: flowers(1), 3.), dai_le=(millennium, 3.), di_bo_1=(lambda: stroll(0), 3.), di_bo_2=(lambda: stroll(1), 3.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
