"""The street of flowers on Đinh Tiên Hoàng, 31 December 2009 to 3 January 2010 (events.py writes it). His own pictures of the morning of 1 January, 9:22 to 10:24, show it from its northern end to Hàng Khay: what stood there, in which order
and about how big. s: metres from the foot of the street at Hàng Khay, o: from its middle, east positive (furniture.along). Two kits a half: what is solid, and the plants, cut out of one sheet (pics_flora.py), which stand upright, each side with its own light. At which step a thing stood is reckoned from the houses behind it; who stood by is made up."""
from furniture import *
from pics_flora import UV, CELL, SAY
M.update(t_flora=dict(map='t_flora', color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', rough=1.), t_turf=dict(map='t_sod', color='#ccd2c2', tile=[2.4, 2.4], rough=1.), t_pebble=dict(map='t_pebble', color='#dcdad2', tile=[1.1, 1.1], rough=.9), t_gravel=dict(map='t_gravel', color='#dcc4bc', tile=[1.3, 1.3], rough=1.), t_mumy=dict(map='t_mumy', color='#ffffff', tile=[1., 1.], rough=1.),
         t_mum=dict(map='t_mum', color='#ffffff', tile=[.5, .5], rough=1.), t_scroll=one('t_scroll'), t_drum=one('t_drum', alpha=None), t_say=one('t_say', two=True), t_flags=one('t_flags', two=True), t_stream=dict(map='t_stream', color='#ffffff', tile=[1, 1], rough=.9), t_pond=dict(map='t_pond', color='#ffffff', tile=[9., 9.], rough=.2), t_wood=dict(map='pine', color='#5c544e', tile=[.9, .22], rough=.95), m_weave=dict(map='t_weave', color='#ffffff', tile=[.8, .8], rough=.8))
M['t_drum'].pop('alpha', None)
half = lambda s: np.interp(s, [0, 300, 380, 520, 628], [8.8, 8.8, 7.1, 7.1, 5.4])
def pt(s, o):
    """(x, z) of many at once"""
    s, o = np.broadcast_arrays(np.asarray(s, float), np.asarray(o, float)); f = lambda t, i: np.interp(t, SAX, AX[:, i]); a, b = f(s + 3, 0) - f(s - 3, 0), f(s + 3, 1) - f(s - 3, 1); l = np.hypot(a, b); return f(s, 0) - b / l * o, f(s, 1) + a / l * o
way = lambda s: along(float(s))[2]                                                                                        # the heading north, in degrees
smooth = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); sm = lambda a, b, x: smooth((np.asarray(x, float) - a) / (b - a))
# ── beds of turf ──
class Bed:
    """ground heaped on the roadway from s0 to s1, between the lines W and E, its ends round; h(s, o): how high inside, `lip`: over how many metres it falls off to its rim"""
    def __init__(b, s0, s1, W, E, h, mat='t_turf', lip=.9, r=2.2, ds=1.5): b.s0, b.s1, b.h, b.mat, b.lip, b.r, b.ds = s0, s1, h, mat, lip, r, ds; b.W, b.E = (f if callable(f) else (lambda s, f=f: np.full(np.shape(s), float(f))) for f in (W, E))
    def rim(b, s):
        s = np.asarray(s, float); w, e = b.W(s), b.E(s); t = np.clip(np.minimum(s - b.s0, b.s1 - s) / b.r, 0, 1); k = np.sqrt(np.maximum(0, 1 - (1 - t) ** 2)); c = (w + e) / 2; return c + (w - c) * k, c + (e - c) * k
    def top(b, s, o):
        w, e = b.rim(s); d = np.minimum(o - w, e - o); return np.where((s > b.s0) & (s < b.s1) & (d > 0), .05 + b.h(s, o) * smooth(d / b.lip), 0.)
    def lay(b, g, cols=11):
        n = max(3, int(round((b.s1 - b.s0 - 2 * b.r) / b.ds))); S = np.r_[b.s0 + b.r * np.array([.0, .04, .16, .4, .7]), np.linspace(b.s0 + b.r, b.s1 - b.r, n + 1), b.s1 - b.r * np.array([.7, .4, .16, .04, 0.])]; w, e = b.rim(S); k = np.array([0, .10, .35, .75, 1.3]); W_ = (e - w)[:, None]; near = np.minimum(k[None] * 1., W_ * np.array([0, .06, .16, .28, .38])[None])
        O = np.concatenate([w[:, None] + near, w[:, None] + near[:, -1:] + (W_ - 2 * near[:, -1:]) * np.linspace(0, 1, cols - 6 + 2)[None, 1:-1], e[:, None] - near[:, ::-1]], 1); S2 = np.repeat(S[:, None], O.shape[1], 1); x, z = pt(S2, O); y = G + b.top(S2, O); y[:, [0, -1]] = G - .01; y[[0, -1]] = G - .01; g.net(np.stack([x, y, z], 2), b.mat, uv=np.stack([O, S2], 2).reshape(-1, 2))
    def outline(b, k=1.):
        S = np.r_[b.s0 + b.r * np.array([0, .1, .4]), np.linspace(b.s0 + b.r, b.s1 - b.r, max(2, int((b.s1 - b.s0) / 5))), b.s1 - b.r * np.array([.4, .1, 0])]; w, e = b.rim(S); return np.concatenate([np.stack([S, w], 1), np.stack([S, e], 1)[::-1][1:-1]])
flat = lambda h: (lambda s, o: np.full(np.shape(o), float(h)))
def knoll(sc, oc, a, b, h, p=1.5): return Bed(sc - a, sc + a, lambda s: oc - b * np.sqrt(np.maximum(0, 1 - ((np.asarray(s, float) - sc) / a) ** 2)), lambda s: oc + b * np.sqrt(np.maximum(0, 1 - ((np.asarray(s, float) - sc) / a) ** 2)), lambda s, o: h * np.maximum(0, 1 - (((s - sc) / a) ** 2 + ((o - oc) / b) ** 2) ** (p / 2 * 1.2)), lip=.35, r=.01, ds=1.1)
river = lambda s: 1.3 + 1.25 * np.sin((np.asarray(s, float) - 345) / 26.)                                                   # the pink gravel's middle line
def banks(s, o): d = np.abs(o - river(s)); k = sm(348, 358, s); return .20 + (.52 + .30 * (o > river(s)) + .10 * np.sin(s * .5) * np.sin(o * .9)) * np.maximum(sm(.85, 2.2, d), 1 - k)
def basin(s, o): e = np.hypot((s - 234) / 16.5, (o + .5) / 2.7); return .06 + (.42 + .08 * np.sin(s * .7) * np.cos(o)) * sm(.86, 1.22, e) + .62 * np.exp(-(((s - 226) / 2.1) ** 2 + ((o + 1.) / 1.2) ** 2) ** 1.4)
we = (lambda s: -half(s) + 3.6, lambda s: half(s) - .6)
BED = dict(tulip=knoll(541.5, 1.4, 12.6, 4.8, .85, 2.2), river=Bed(412.4, 521, *we, banks), south=Bed(321, 409.8, *we, banks), cyclo=Bed(279, 318.4, -3.0, 3.0, flat(.07), 't_gravel', .3), hill=knoll(267, .1, 8.6, 4.7, 3.0, 2.0), pond=Bed(214.4, 254.6, -4.9, 4.3, basin, lip=.8),
    pebble=Bed(160.4, 211.6, -4.9, 4.2, flat(.12), lip=.4), areca=Bed(137, 159, -5.1, -.5, flat(.34)), purple=knoll(130.4, 1.6, 3.6, 2.9, 1.1, 1.8), hut=knoll(120.4, .2, 3.8, 3.6, .35, 2.4), field=Bed(74.8, 114.6, -4.7, 6.4, flat(.17), lip=.5), stream=Bed(17.4, 42.6, -3.3, 3.3, lambda s, o: .12 + 1.2 * (1 - sm(20, 41, s)) * (1 - .12 * (np.abs(o) / 3.3) ** 2), lip=1.0), sign=knoll(6.6, 0, 3.0, 3.0, .12, 6))
def H(s, o): return float(max(b.top(np.array(float(s)), np.array(float(o))) for b in BED.values()))
SPLIT = 256.                                                                                                             # south of it one half, north of it the other
part = lambda b: 0 if (b.s0 + b.s1) / 2 < SPLIT else 1
# ── plants ──
WARM = dict(reed=(1., .84, .62), bamboo=(1., .92, .55), rice=(1., .88, .60), lily_r=(1., .95, .72), lily_m=(1., .96, .82), cab_w=(.96, .95, .74), cab_v=(.92, .90, .76), poin_c=(1., .97, .84), broad=(.82, .88, .60), areca=(.86, .90, .66), tulip_p=(1., .90, .92))   # (a morning's shade is blue: so much of each colour is kept)
def cut(p, s, o, w, h, what, turn=0., y=None, t=1., mirror=False, sink=.03, foot=.62):
    """one picture of a plant, upright at (s, o), w broad and h high, across the way `turn` (0: along the street); seen from both sides, darker at its foot"""
    x, z = pt(s, o); a = math.radians(way(s) + turn); d = np.array([math.sin(a), 0, math.cos(a)]) * w / 2; c = np.array([float(x), G + (H(s, o) if y is None else y) - sink, float(z)]); A, B, u = c - d, c + d, np.array([0, h, 0.]); u0, v0, u1, v1 = UV[what]; u0, u1 = (u1, u0) if mirror else (u0, u1); n = np.cross(d, u); n = n / np.linalg.norm(n)
    for P, U, q in (((A, B, B + u, A + u), ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), 1), ((B, A, A + u, B + u), ((u1, v0), (u0, v0), (u0, v1), (u1, v1)), -1)): N = q * n + [0, .55, 0]; p.add(P, [N / np.linalg.norm(N)] * 4, U, [[0, 1, 2], [0, 2, 3]], 't_flora', lm=0); p.K[-1] = p.K[-1] * np.array([foot, foot, 1, 1])[:, None] * t * WARM.get(what, 1.)
tang = lambda a, b, t: -math.degrees(math.atan2(b * math.cos(t), -a * math.sin(t)))                                      # which way an oval of half axes a (along the street) and b runs at the angle t, as `turn` has it
def rows(p, r, s0, s1, o, w, h, what, step=None, turn=0., jit=.08):
    """a row along the street; o: a number or a line o(s)"""
    step = step or w * .92; f = o if callable(o) else (lambda s: o)
    for s in np.arange(s0 + step / 2, s1, step): S = s + r.uniform(-jit, jit); O = float(f(S)); slope = math.degrees(math.atan2(float(f(S + .5)) - float(f(S - .5)), 1.)); cut(p, S, O + r.uniform(-jit, jit), w * r.uniform(.94, 1.08), h * r.uniform(.88, 1.1), what if isinstance(what, str) else what[int(r.integers(len(what)))], turn - slope, t=r.uniform(.86, 1.06), mirror=r.random() < .5)
def clump(p, r, s, o, n, w, h, what, spread=.35): [cut(p, s + r.uniform(-spread, spread), o + r.uniform(-spread, spread), w * r.uniform(.85, 1.12), h * r.uniform(.85, 1.12), what if isinstance(what, str) else what[i % len(what)], i * 180 / max(2, n) + r.uniform(-20, 20), t=r.uniform(.88, 1.06), mirror=i % 2 == 0) for i in range(n)]
# ── things ──
def spot(g, s, o=0., turn=0., y=None): x, z, a = along(s, o); return g.at(x, G + (H(s, o) if y is None else y), z, ry=a + turn)      # (+z on along the street to the north, +x to the lake)
def wall(g, P, y1=1.4, closed=True):
    """what stops him, along points (s, o)"""
    x, z = pt(*np.array(P, float).T); Q = np.stack([x, z], 1); Q = np.concatenate([Q, Q[:1]]) if closed else Q
    for a, b in zip(Q[:-1], Q[1:]):
        L = float(np.hypot(*(b - a))); n = max(1, int(round(L / .75)))
        for i in range(n): c = a + (b - a) * (i + .5) / n; h = max(.16, L / n * .40); g.solids.append([c[0] - h, G, c[1] - h, c[0] + h, G + y1, c[1] + h])
def stones(g, r, P, big=.24, every=.62, closed=False):
    """rounded stones laid along a line of points (s, o)"""
    P = np.array(P, float); P = np.concatenate([P, P[:1]]) if closed else P; L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for t in np.arange(0, L[-1], every):
        s, o = np.interp(t, L, P[:, 0]) + r.uniform(-.06, .06), np.interp(t, L, P[:, 1]) + r.uniform(-.09, .09); x, z = pt(s, o); q = big * r.uniform(.7, 1.25)
        with g.at(float(x), G + H(s, o) + q * .25, float(z), ry=r.uniform(0, 360)): g.lathe([(q * .90, -q * .35), (q, q * .12), (q * .66, q * .50), (q * .02, q * .58)], 'p' + ('#6e6a66', '#7f7a74', '#5f6066', '#8a7a70', '#74706a')[int(r.integers(5))], 5)
def ball_(g, r, s, o, R=.27, mat='t_mum', basket=True):
    """a round chrysanthemum in its basket"""
    x, z = pt(s, o); q = R * r.uniform(.9, 1.1); y = G + H(s, o)
    with g.at(float(x), y, float(z), ry=r.uniform(0, 360)):
        if basket: g.lathe([(q * .52, 0), (q * .66, .26)], 'p#8a6a44', 6)
        g.lathe([(q * .60, .22), (q * 1.0, .22 + q * .55), (q * .80, .22 + q * 1.15), (q * .02, .22 + q * 1.42)], mat, 7)
def pot(g, s, o, col):
    with spot(g, s, o): g.lathe([(.075, 0), (.10, .17)], 'p' + col, 5)
def tram(g, s0, s1, o):
    """the tram of old: red below and on its roof, yellow frames, clear windows, plants hung inside; two cars"""
    for a, b in ((s0, (s0 + s1) / 2 - .35), ((s0 + s1) / 2 + .35, s1)):
        with spot(g, (a + b) / 2, o, y=0.):
            L, W = (b - a) / 2, 1.18; g.box(-W, .42, -L, W, 1.22, L, 'p#c8161e', skip='Y'); g.box(-W - .02, 1.12, -L - .02, W + .02, 1.34, L + .02, 'p#eeb01c'); g.box(-W + .05, 1.0, -L + .05, W - .05, 1.04, L - .05, 'p#b9b4a8'); g.box(-W - .02, 2.86, -L - .02, W + .02, 3.04, L + .02, 'p#eeb01c')
            f = lambda u, v: np.array([(W + .05) * np.cos(math.pi * u) * (1 + 0 * v), 3.04 + .42 * np.sin(math.pi * u) ** .7, (L + .04) * (2 * v - 1)]); g.sheet(f, 8, 1, 'p#d01c24'); [g.add([(q * 0, 3.04, z)] + [((W + .05) * math.cos(t), 3.04 + .42 * math.sin(t) ** .7, z) for t in np.linspace(0, math.pi, 9)], [(0, 0, d)] * 10, np.zeros((10, 2)), [[0, i, i + 1] if d > 0 else [0, i + 1, i] for i in range(1, 9)], 'p#d01c24') for z, d, q in ((L + .04, 1, 1), (-L - .04, -1, 1))]
            for z in np.linspace(-L + .05, L - .05, 7): [g.box(q * W - .05, 1.34, z - .05, q * W + .05, 2.86, z + .05, 'p#eeb01c') for q in (-1, 1)]
            [g.box(q * W - .03, 2.36, -L, q * W + .03, 2.42, L, 'p#eeb01c') for q in (-1, 1)]; [g.box(-.06, 1.34, z - .05, .06, 2.86, z + .05, 'p#eeb01c') for z in (-L + .02, L - .02)]
            for z in np.linspace(-L + .8, L - .8, 5): [ell(g, (q * .62, 2.3 - .12 * q, z + .2 * q), (.20, .22, .20), 't_leafy', 6, 4) for q in (-1, 1)]; ell(g, (0, 1.16, z), (.34, .24, .34), 't_poin', 7, 4)
            g.box(-W + .25, 0, -L + .4, W - .25, .42, L - .4, 'p#3a3632')
    wall(g, [(s0 - .9, o - 1.9), (s0 - .9, o + 1.9), (s1 + .9, o + 1.9), (s1 + .9, o - 1.9)], 2.4)
def scroll(g, s, o):
    """the scroll, half unrolled on its mound of tulips: its roll stands up aslant, the sheet with a dragon runs down before it"""
    with spot(g, s, o, 24, y=H(s, o) + .22):
        with g.at(0, .42, .9, rz=-11):
            R = .60; f = lambda u, v: np.array([(v - .5) * 3.5, R * .55 + (R - .24 * u) * np.sin(-1.57 - u * 2 * math.pi * 1.45), (R - .24 * u) * np.cos(-1.57 - u * 2 * math.pi * 1.45)]); g.sheet(f, 30, 1, 'p#c8ac74'); g.sheet(lambda u, v: f(1 - u, v), 30, 1, 'p#d8c49a')
        g.picture((1.72, -.20, -2.6), (1.72, .06, .85), (-1.72, .62, .85), (-1.72, .42, -2.6), 't_scroll'); g.quad((1.72, -.22, -2.6), (-1.72, .40, -2.6), (-1.72, .60, .85), (1.72, .04, .85), 'p#b89c68'); g.box(-1.5, -.6, -2.2, 1.2, .05, .8, 't_turf', skip='y')
def longbien(g, s, o, turn, L):
    """the Long Biên bridge: two humps of grey girders and the ends of two more, on two piers in the gravel"""
    with spot(g, s, o, turn, y=0.):
        y0, w = 1.55, .72; n = 24; Z = np.linspace(-L / 2, L / 2, n + 1); up = lambda z: .52 + 1.30 * np.maximum(0, 1 - np.minimum(np.abs(z - L / 4 - .2), np.abs(z + L / 4 + .2)) / 2.5) ** 1.35; T = lambda a, b, r=.032: g.tube([a, b], r, 'p#7d8388', n=4, caps=False)
        for q in (-1, 1):
            t = [(q * w, y0 + up(z), z) for z in Z]; g.tube(t, .042, 'p#878d92', n=4, caps=False); g.tube([(q * w, y0, z) for z in (Z[0], Z[-1])], .05, 'p#878d92', n=4, caps=False)
            for i in range(n): T((q * w, y0, Z[i]), t[i]); T((q * w, y0, Z[i]) if i % 2 else t[i], t[i + 1] if i % 2 else (q * w, y0, Z[i + 1]), .024)
            g.box(min(q * w, q * (w + .42)), y0 - .06, -L / 2, max(q * w, q * (w + .42)), y0, L / 2, 'p#6f757a'); g.tube([(q * (w + .42), y0 + .30, -L / 2), (q * (w + .42), y0 + .30, L / 2)], .018, 'p#8a9095', n=3, caps=False); [g.box(q * (w + .42) - .012, y0, z - .012, q * (w + .42) + .012, y0 + .30, z + .012, 'p#8a9095', skip='yY') for z in np.linspace(-L / 2, L / 2, 40)]
        [T((-w, y0 + up(z), z), (w, y0 + up(z), z), .026) for z in Z[::3] if up(z) > 1.0]; g.box(-w, y0 - .10, -L / 2, w, y0, L / 2, 'p#646a6f')
        for z in (-L / 4 - .2, L / 4 + .2): g.box(-.95, 0, z - .36, .95, 1.46, z + .36, 'p#8f9092', r=.05); stop(g, [(-.7, z), (.7, z)], w=.8, y1=1.5)
def boat(g, r, s, o, turn, L=2.5):
    """a long basket boat on the pink river, blue and white china in it"""
    with spot(g, s, o, turn, y=H(s, o) - .02):
        f = lambda u, v: np.array([.46 * np.sin(math.pi * np.clip(v, .02, .98)) ** .8 * np.cos(math.pi * (1 + u)), .32 - .30 * np.sin(math.pi * u) * np.sin(math.pi * np.clip(v, .0, 1)) ** .5 + .22 * np.abs(2 * v - 1) ** 3, L * (v - .5)]); g.sheet(f, 6, 8, 'm_weave#8a6a4a'); g.sheet(lambda u, v: f(1 - u, v) + np.array([0 * u, .025 + 0 * u, 0 * u]), 6, 8, 'm_weave#6e523a')
        for i in range(6): R = r.uniform(.11, .17); z = (i - 2.5) * L * .13 + r.uniform(-.05, .05); ell(g, (r.uniform(-.08, .08), .12 + R, z), (R, R * .92, R), 'p' + ('#e9eef4', '#c8d6ea', '#f2f4f6', '#8fa8d4')[i % 4], 8, 5)
        with g.at(.02, .14, L * .30): g.lathe([(.08, 0), (.15, .14), (.10, .26), (.045, .33), (.055, .40)], 'p#dfe6f0', 9)
def rickshaw(g, r, s, o, turn, load):
    """a cyclo dressed for a wedding: a red canopy with a gold fringe, a red front with the sign of joy, a tower of gifts on its seat"""
    x, z, a = along(s, o); cyclo(g, x, z, a + turn, '#c01c24', None, G + H(s, o))
    with spot(g, s, o, turn):
        [g.tube([(q * .42, .62, zz), (q * .42, 1.96, zz)], .014, 'p#d8dadc', n=3, caps=False) for q in (-1, 1) for zz in (.12, .98)]; g.box(-.52, 1.95, -.08, .52, 2.08, 1.16, 'p#c8161c'); [g.quad(*P, 'p#e0801e', two=True) for P in (((-.53, 1.84, 1.17), (.53, 1.84, 1.17), (.53, 1.96, 1.17), (-.53, 1.96, 1.17)), ((.53, 1.84, 1.17), (.53, 1.84, -.09), (.53, 1.96, -.09), (.53, 1.96, 1.17)), ((-.53, 1.84, -.09), (-.53, 1.84, 1.17), (-.53, 1.96, 1.17), (-.53, 1.96, -.09)))]
        g.box(-.40, .30, 1.0, .40, .74, 1.05, 'p#d01820')
        with g.at(0, .52, 1.055): [g.box(-.13 + .13 * q - .05, .0, 0, -.13 + .13 * q + .05, .12, .01, 'p#f0c030') for q in (0, 2)]
        if load: g.lathe([(.24, .56), (.20, .80), (.21, .82), (.15, 1.04), (.16, 1.06), (.10, 1.24), (.11, 1.26), (.02, 1.46)], 'p#d8a22a', 9, sharp=(1, 2, 3, 4, 5, 6)); ell(g, (0, 1.50, 0), (.09, .08, .09), 'p#d01820', 6, 4)
        else: ell(g, (0, .92, .5), (.34, .36, .30), 't_mix', 8, 5)
        [ell(g, (q * .36, 1.72, 1.02), (.07, .09, .07), 'p#d01820', 6, 4) for q in (-1, 1)]
    wall(g, [(s - .95, o), (s + .95, o)], 1.7, False)
def root(g, r, s, o, h, turn=0.):
    """the root of an old tree, dug out and set upright: a few thick limbs that lean on one another over a hollow foot, stubs where the rest was cut"""
    with spot(g, s, o, turn, y=H(s, o) - .08):
        for i in range(3):                                                                                       # the tall ones
            a = i * 2.1 + r.uniform(-.3, .3); k = (1., .74, .56)[i]; c = np.array([.26 * math.cos(a), .20 * math.sin(a)]); P = [(c[0] * 2.4, 0, c[1] * 2.4), (c[0] * 1.3, h * k * .22, c[1] * 1.3)] + [(c[0] * (1 - .5 * t) + .13 * math.sin(3.1 * t * 2 + i * 2), h * k * (.22 + .78 * t), c[1] * (1 - .5 * t) + .10 * math.cos(2.7 * t * 2 + i)) for t in (.25, .5, .75, 1.)]; limb(g, P, np.array([.25, .19, .20, .15, .11, .045]) * (.75 + .2 * h / 2), 't_wood', 7, 2)
        for i in range(6):                                                                                       # what they stand on, arching out, and the stubs
            a = i * 1.047 + r.uniform(-.25, .25); d = r.uniform(.55, .92); u = np.array([math.cos(a), math.sin(a)]); y = h * r.uniform(.16, .30); limb(g, [(u[0] * .10, y, u[1] * .10), (u[0] * d * .55, y * r.uniform(.9, 1.3), u[1] * d * .55), (u[0] * d * .9, y * .5, u[1] * d * .9), (u[0] * d, -.02, u[1] * d)], (.17, .13, .11, .09), 't_wood', 6, 2)
            if i % 2: b = a + .5; q = h * r.uniform(.42, .72); limb(g, [(0, q, 0), (.24 * math.cos(b), q + .08, .24 * math.sin(b)), (.40 * math.cos(b), q + r.uniform(.12, .30), .40 * math.sin(b))], (.13, .10, .055), 't_wood', 6, 1)
    x, z = pt(s, o); g.solids.append([float(x) - .5, G, float(z) - .5, float(x) + .5, G + 1.6, float(z) + .5])
def pavilion(g, s, o):
    """the pavilion of the Constellation of Literature, all of woven bamboo: four square posts, a floor with a railing, a round window in each wall, two roofs"""
    with spot(g, s, o, 0, y=.10):
        W = 1.28; g.box(-W - .3, 0, -W - .3, W + .3, .16, W + .3, 'm_weave#d8b888')
        for x in (-1, 1): [g.box(x * W - .24, .16, z * W - .24, x * W + .24, 2.36, z * W + .24, 'm_weave') for z in (-1, 1)]
        g.box(-W - .34, 2.36, -W - .34, W + .34, 2.50, W + .34, 'm_weave#c8a878'); w = W - .28
        for x in (-1, 1): [g.box(x * w - .16, 2.50, z * w - .16, x * w + .16, 3.72, z * w + .16, 'm_weave#b88a5a') for z in (-1, 1)]
        for a in (0, 90, 180, 270):
            with g.at(0, 0, 0, ry=a):
                g.tube([(-W - .28, 2.92, W + .28), (W + .28, 2.92, W + .28)], .028, 'p#c8a060', n=4, caps=False); g.tube([(-W - .28, 2.70, W + .28), (W + .28, 2.70, W + .28)], .018, 'p#c8a060', n=3, caps=False); [g.box(x - .015, 2.50, W + .265, x + .015, 2.92, W + .295, 'p#c8a060', skip='yY') for x in np.linspace(-W - .26, W + .26, 11)]
                ring_(g, (0, 3.10, w + .02), .46, .035, 'p#c89a58', 14, 'z'); g.box(-w, 3.58, w - .06, w, 3.74, w + .06, 'm_weave#a87a4a'); [g.tube([(.0, 3.10, w + .02), (.44 * math.cos(t), 3.10 + .44 * math.sin(t), w + .02)], .014, 'p#c89a58', n=3, caps=False) for t in np.arange(8) * math.pi / 4]
        for y, R, r_, h in ((3.62, 2.15, 1.05, .62), (4.22, 1.72, .10, 1.0)):
            for a in (0, 90, 180, 270):
                with g.at(0, y, 0, ry=a): f = lambda u, v, R=R, r_=r_, h=h: np.array([(2 * u - 1) * (R + (r_ - R) * v), h * v ** .82 + .16 * np.abs(2 * u - 1) ** 4 * (1 - v), (R + (r_ - R) * v)]); g.sheet(f, 6, 3, 'm_weave#c09a68'); g.sheet(lambda u, v, f=f: f(1 - u, v) - np.array([0 * u, .05 + 0 * u, 0 * u]), 6, 3, 'm_weave#7a5a3a'); g.tube([(R, .16, R), (R + .16, .24, R + .16), (R + .22, .36, R + .18), (R + .14, .42, R + .12)], .018, 'p#c8a060', n=3)
        g.box(-.95, 4.02, -.95, .95, 4.34, .95, 'm_weave#a87a4a'); g.lathe([(.07, 5.14), (.10, 5.26), (.02, 5.42)], 'p#c8a060', 6); stop(g, [(-W, -W), (W, -W), (W, W), (-W, W)], .6, 0, 2.4, True)
def pot_tree(g, r, s, o, h=1.5):
    """an old small tree in a great earthen pot"""
    with spot(g, s, o, r.uniform(0, 360)):
        g.lathe([(.26, 0), (.22, .14), (.46, .42), (.52, .50), (.47, .50)], 'p#8a8478', 12); limb(g, [(0, .45, 0), (.18, .45 + h * .3, .05), (-.10, .45 + h * .6, -.06), (.12, .45 + h, .02)], (.09, .07, .05, .02), 'p#5a4a3c', 5, 2); [ell(g, (float(a), .45 + h * float(b), float(c)), (.34, .17, .30), 't_leafy', 7, 4) for a, b, c in ((.34, .42, .1), (-.36, .66, -.1), (.12, 1.0, .02), (.05, .72, .34), (0, .78, -.36))]
    x, z = pt(s, o); g.solids.append([float(x) - .4, G, float(z) - .4, float(x) + .4, G + 1.6, float(z) + .4])
def jar_(g, s, o, k, a):
    with spot(g, s, o, a, y=H(s, o)):
        with g.at(s=k): g.lathe([(.20, 0), (.36, .22), (.44, .55), (.40, .84), (.30, 1.0), (.27, 1.05), (.33, 1.12)], 't_jar', 16); g.lathe([(.29, 1.12), (.23, 1.05), (.20, .80)], 'p#2a1a14', 12)
    x, z = pt(s, o); q = .42 * k; g.solids.append([float(x) - q, G, float(z) - q, float(x) + q, G + 1.3, float(z) + q])
def palm_(g, p, r, s, o, h):
    """an areca palm: a ringed grey stem, green at its neck, a crown of fronds"""
    x, z = pt(s, o); y = G + H(s, o); b = r.uniform(-.18, .18, 2); g.tube([(float(x), y - .05, float(z)), (float(x) + b[0] * .4, y + h * .5, float(z) + b[1] * .4), (float(x) + b[0], y + h * .8, float(z) + b[1])], [.085, .066, .062], 'p#8c8878', n=7, caps=False); g.tube([(float(x) + b[0], y + h * .8, float(z) + b[1]), (float(x) + b[0] * 1.2, y + h, float(z) + b[1] * 1.2)], [.075, .05], 'p#5f8a42', n=7, caps=False)
    [cut(p, s, o, 2.9, 1.6, 'areca', a, y=H(s, o) + h - .20, foot=.8, t=r.uniform(.9, 1.05)) for a in (r.uniform(0, 60) + k * 60 for k in range(3))]; g.solids.append([float(x) - .16, G, float(z) - .16, float(x) + .16, G + 2.2, float(z) + .16])
def great_drum(g, s, o, R, L, y, face=0., foot=True, n=20):
    """a red drum on its side, its black face to the north, on a carved red stand; y: the height of its middle"""
    with spot(g, s, o, 0, y=0.):
        with g.at(0, y, 0, rx=90 + face):
            P = [(R * .88, -L / 2), (R * .985, -L * .28), (R * 1.03, 0), (R * .985, L * .28), (R * .88, L / 2)]; g.lathe(P, 'p#c2181f', n); [g.lathe([(R * .885, e), (R * .915, e + .05 * np.sign(e) * -1)] if e > 0 else [(R * .915, e + .05), (R * .885, e)][::-1], 'p#8f1218', n) for e in (-L / 2, L / 2)]
            for e, d in ((L / 2, 1), (-L / 2, -1)): t = np.linspace(0, 2 * math.pi, n, endpoint=False); q = R * .88; Q = [(q * math.cos(a), e, -q * math.sin(a)) for a in t]; U = [(.5 + .5 * math.cos(a), .5 + .5 * d * math.sin(a)) for a in t]; g.add([(0, e, 0)] + Q, [(0, d, 0)] * (n + 1), [(.5, .5)] + U, [[0, 1 + i, 1 + (i + 1) % n] if d > 0 else [0, 1 + (i + 1) % n, 1 + i] for i in range(n)], 't_drum')
        if foot:
            h = y - R * .80; [g.box(q * R * .62 - .07, H(s, o), -L * .34, q * R * .62 + .07, h + R * .28, L * .34, 'p#b8161c') for q in (-1, 1)]; g.box(-R * .66, h - .10, -L * .30, R * .66, h + .04, L * .30, 'p#c8202a'); g.box(-R * .86, H(s, o), -L * .42, R * .86, H(s, o) + .10, L * .42, 'p#a81218')
def person(g, r, x, z, a, y=0., brolly=False, child=False, band=False, flag=False, fine=False):
    """one of many, put together of little: a coat, a head, legs; fine: a rounder head of hair, where he can walk up to them"""
    h = (r.uniform(.62, .78) if child else r.uniform(.92, 1.05)); c = 'p' + ('#2a2d38 #3a3f4c #8a2430 #c4303c #4a5a78 #6a4c38 #c8bda8 #2f4a3c #e0d8cc #7a3a58 #4c4c50 #d8a83a #1f2a44 #a8544a #5a7a94 #b8b4ac'.split())[int(r.integers(16))]; l = 'p' + ('#23262f', '#2f3a52', '#1f1d20', '#4a4640', '#36405a')[int(r.integers(5))]; long = r.random() < .4
    with g.at(x, G + y, z, ry=a, s=h):
        g.add(*_coat, c, lm=0); g.add(*_legs, l, lm=0); g.add(*_head, 'p#c69a76', lm=0); g.add(*(_hair2 if fine else _hair)[int(long)], 'p#17120f', lm=0)
        snap = not brolly and not child and r.random() < .22                                                              # (a picture being taken)
        for q in (-1, 1):
            up = brolly and q > 0; g.tube([(q * .205, 1.355, 0), (q * .275, 1.12, .13), (q * .07, 1.55, .21)] if snap else [(q * .205, 1.355, 0), (q * (.17 if up else .245), 1.18 if up else .92 + r.uniform(0, .10), .22 if up else r.uniform(.02, .16))], [.052, .044, .034] if snap else [.054, .036], c, n=3, caps=False)
        if snap: g.box(-.07, 1.55, .18, .07, 1.64, .25, 'p#17181b')
        if band: g.lathe([(.118, 1.645), (.116, 1.69)], 'p#d8181e', 5)
        if flag: g.tube([(.24, .92, .16), (.27, 1.98, .24)], .008, 'p#d8d4c8', n=3, caps=False); g.quad((.27, 1.74, .24), (.57, 1.74, .27), (.57, 1.95, .27), (.27, 1.95, .24), 't_co', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
        if brolly:
            k = 'p' + ('#1f3a7a', '#7a4a9a', '#d8c23a', '#2a7a6a', '#b8283a', '#5a6a80', '#c86a9a', '#3a3a44')[int(r.integers(8))]; g.tube([(.16, 1.20, .22), (.12, 2.12, .10)], .010, 'p#8a8a8e', n=3, caps=False); f = [(.62, 1.84), (.40, 2.04), (.02, 2.14)]
            with g.at(.12, 0, .10): g.lathe(f, k, 8); g.lathe([(.02, 2.05), (.62, 1.835)], k, 8)
def _solid(prof, n, sq=1., back=0., turn=0.):
    """a turned body pressed flat, as numbers ready for Kit.add"""
    k = Kit(lm=0)
    with k.at(ry=turn): k.lathe(prof, 'p', n)
    P, N, U, T = k.P[0].copy(), k.N[0].copy(), k.U[0], k.T[0]; P[:, 2] = P[:, 2] * sq - back; N[:, 2] /= sq; return P, N, U, T
_coat = _solid([(.178, .70), (.214, 1.35), (.055, 1.47)], 6, .62); _leg = _solid([(.056, .02), (.098, .78)], 4, .86, 0, 45); _legs = tuple(np.concatenate([a, b + len(_leg[0])] if i == 3 else [a + ([-.082, 0, .03] if i == 0 else 0), b + ([.082, 0, -.03] if i == 0 else 0)]) for i, (a, b) in enumerate(zip(_leg, _leg))); _head = _solid([(.046, 1.44), (.050, 1.50), (.088, 1.545), (.097, 1.63), (.07, 1.73)], 5, 1., 0, 18); _hair = [_solid([(.108, 1.60), (.104, 1.73), (.01, 1.80)], 5, .96, .028, 18), _solid([(.10, 1.36), (.112, 1.70), (.01, 1.80)], 5, .92, .032, 18)]
_hair2 = [_solid([(.106, 1.575), (.119, 1.66), (.098, 1.745), (.05, 1.782), (.004, 1.79)], 7, .98, .022, 18), _solid([(.098, 1.36), (.112, 1.50), (.121, 1.665), (.098, 1.747), (.05, 1.782), (.004, 1.79)], 7, .94, .026, 18)]
GAPS = (43.8, 126.2, 213, 319.8, 411.1, 522.5, 563); free = lambda s, w=1.9: all(abs(s - q) > w for q in GAPS)
def crowd(g, r, lo, hi, side):
    """who came to see, behind a rail of bamboo along the kerb; free where one may cross"""
    s = lo
    while s < hi:
        if not free(s + 1.2, 2.6): s += .9; continue
        o = side * (float(half(s)) + .05); (x0, z0), (x1, z1) = pt(s, o), pt(s + 2.4, side * (float(half(s + 2.4)) + .05)); y = G + .56; g.tube([(float(x0), y, float(z0)), (float(x1), y + r.uniform(-.03, .03), float(z1))], .024, 'p#c0a264', n=3, caps=False); [g.tube([(float(x0) + q * .16, G, float(z0) + q * .16), (float(x0) - q * .10, y + .10, float(z0) - q * .10)], .018, 'p#b09458', n=3, caps=False) for q in (-1, 1)]; wall(g, [(s, o), (s + 2.4, o)], 1.0, False); s += 2.4
    s = lo + 1
    while s < hi:
        n = int(r.integers(3, 8))
        for i in range(n):
            if s < hi and free(s, 2.8): o = side * (float(half(s)) + .62 + r.uniform(0, .75) * (i % 2)); x, z = pt(s, o); person(g, r, float(x), float(z), way(s) + (90 if side > 0 else -90) + r.uniform(-28, 28), .13, r.random() < .15, r.random() < .10)
            s += r.uniform(.42, .85)
        s += r.uniform(.6, 4.2)
def band(g, s, row, y=6.0, h=1.05, k=1.):
    """a banner across the street on two ropes"""
    W = float(half(s)) * k
    with spot(g, s, 0, y=0.): f = lambda u, v: np.array([(2 * u - 1) * W, y - .35 * (1 - (2 * u - 1) ** 2) + h * v, .10 * np.sin(u * 9)]); v0 = 1 - (row + 1) / len(SAY); U = np.stack(np.meshgrid(np.linspace(0, 1, 9), [v0, v0 + 1 / len(SAY)]), 2).reshape(-1, 2); P = np.moveaxis(f(*np.meshgrid(np.linspace(0, 1, 9), [0, 1.])), 0, -1); g.net(P, 't_say', uv=U); P2 = P[:, ::-1] - [0, 0, .02]; g.net(P2, 't_say', uv=U); [g.tube([(q * W, y + e, 0), (q * (float(half(s)) + 2.), y + .5 + e * .4, 0)], .008, 'p#8a8a88', n=3, caps=False) for q in (-1, 1) for e in (0, h)]
def bunting(g, s, col, y=6.6):
    W = float(half(s)) + 1.2
    with spot(g, s, 0, y=0.): c = lambda t: y - .8 * (1 - t * t); g.tube([(t * W, c(t), 0) for t in np.linspace(-1, 1, 9)], .007, 'p#9a9a98', n=3, caps=False); [g.quad((t * W - .15, c(t) - .42, z), (t * W + .15, c(t) - .42, z), (t * W + .17, c(t), z), (t * W - .17, c(t), z), 'p' + col) if z > 0 else g.quad((t * W + .15, c(t) - .42, z), (t * W - .15, c(t) - .42, z), (t * W - .17, c(t), z), (t * W + .17, c(t), z), 'p' + col) for t in np.linspace(-.95, .95, 25) for z in (.004, -.004)]
POSTS = [(36.5, 9.2), (53, 8.8), (68.5, 8.9), (104, 9.1), (138, 9.3), (173, 9.3), (201, 9.2), (231.5, 9.2), (261, 9.2), (293.5, 9.3), (325.5, 9.1), (372.5, 7.5), (404.5, 7.2), (438.5, 7.3), (472.5, 7.3), (506.5, 7.5), (533, 6.9), (585.5, 5.9)]      # the street's own lamps on the lake's side (world/city)
def flags(g, r, i, s, o):
    """on a lamp: two swallow-tailed streamers, red or blue, and under them a sheet in three colours"""
    with spot(g, s, -o, 0, y=.13): streamers(g, i)
def streamers(g, i, pic='t_flags', third=True):
    k = (i % 2) / 3
    for q in (-1, 1):
        z = q * .52; W, y0, y1 = .34, 4.2, 6.7; P = [(0, y0 + .35, z), (0, y0, z - W), (0, y1, z - W), (0, y1, z), (0, y0, z + W), (0, y1, z + W)]; U = lambda t, v: (k + (.5 + .5 * t) / 3, v)
        for d in (1, -1): X = d * .012; g.add([(X, b, c) for a, b, c in P], [(d, 0, 0)] * 6, [U(0, .12), U(d, 0), U(d, 1), U(0, 1), U(-d, 0), U(-d, 1)], [t if d > 0 else t[::-1] for t in ([0, 1, 2], [0, 2, 3], [4, 0, 3], [4, 3, 5])], pic, lm=0)
    for d in (1, -1) if third else (): Z = [(.02 * d, 2.0, d * .42), (.02 * d, 2.0, -d * .42), (.02 * d, 4.0, -d * .42), (.02 * d, 4.0, d * .42)]; g.quad(*Z, 't_flags', uv=[(2 / 3, 0), (1, 0), (1, 1), (2 / 3, 1)])
def star_light(g, s, o, y=7.2, R=1.15):
    with spot(g, s, o, 90, y=y): [g.tube([(-R * math.cos(t), -R * math.sin(t), 0), (R * math.cos(t), R * math.sin(t), 0)], .022, 'p_lit', n=4, caps=False) for t in np.arange(4) * math.pi / 4]
    W = float(half(s)) + 1.; (x0, z0), (x1, z1) = pt(s, -W), pt(s, W); g.tube([(float(x0), G + y + .7, float(z0)), (float(x1), G + y + .7, float(z1))], .006, 'p#8a8a88', n=3, caps=False)
# ── the two halves ──
def north(g, p, r):
    """from the tram to the hill of lilies, as he came by them: 9:22 to 9:47"""
    tram(g, 566.2, 583.6, 1.1)
    for s in np.arange(565.4, 584.6, .62): [clump(p, r, s, 1.1 + q * 1.62, 1, .66, .62, 'poin_r', .06) for q in (-1, 1)]; [ball_(g, r, s, 1.1 + q * 2.05, .25) for q in (-1, 1)]
    # tulips by colour, in wedges about the scroll
    for o in np.arange(-3.1, 6.0, .47):
        for s in np.arange(529.5, 553.8, .86):
            e = math.hypot((s - 541.5) / 12.6, (o - 1.4) / 4.8); a = math.degrees(math.atan2(o - 1.4, (s - 541.5) * .38))
            if .30 < e < .94 and abs(((a + 180) % 90) - 45) > 4.5: cut(p, s + r.uniform(-.1, .1), o, .94, .50, 'tulip_y' if (90 < a < 180 and e > .6) else 'tulip_p' if -90 < a <= 0 or 45 < a <= 90 and e > .75 else 'tulip_r', r.uniform(-12, 12), t=r.uniform(.88, 1.06), mirror=r.random() < .5)
    for k, n in ((.955, 70), (.885, 65)):
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False): a = math.degrees(math.atan2(4.8 * math.sin(t), 12.6 * .38 * math.cos(t))); abs(((a + 180) % 90) - 45) > 4.5 and cut(p, 541.5 + 12.6 * k * math.cos(t), 1.4 + 4.8 * k * math.sin(t), .94, .50, 'tulip_y' if 90 < a < 180 else 'tulip_p' if -90 < a <= 0 else 'tulip_r', tang(12.6, 4.8, t), sink=-.05, t=r.uniform(.88, 1.06), mirror=r.random() < .5)
    for i, t in enumerate(np.linspace(0, 2 * math.pi, 230, endpoint=False)): pot(g, 541.5 + 12.6 * .957 * math.cos(t), 1.4 + 4.8 * .957 * math.sin(t), '#dfe0de' if (i * 7) % 11 > 2 else '#b0603c')
    scroll(g, 541.5, 1.6); wall(g, BED['tulip'].outline(), 1.2); wall(g, BED['river'].outline(), 1.2); wall(g, BED['south'].outline(), 1.2)
    # the river of pink gravel, the bridge over it, boats with china
    def gravel(s0, s1, W, lift=.05): S = np.arange(s0, s1 + .1, 1.); c = river(S); w = W * np.minimum(1, np.minimum(S - s0 + .3, s1 - S + .3) / 3) * (1 + .16 * np.sin(S * .9)); O = np.stack([c + w * t for t in (-1, -.5, 0, .5, 1)], 1); S2 = np.repeat(S[:, None], 5, 1); x, z = pt(S2, O); y = np.array([[max(b.top(np.array(a), np.array(c_)) for b in (BED['river'], BED['south'])) for a, c_ in zip(i, j)] for i, j in zip(S2, O)]); y[:, 1:-1] = np.maximum(y[:, 1:-1], .22); g.net(np.stack([x, G + y + lift, z], 2), 't_gravel', uv=np.stack([O, S2], 2).reshape(-1, 2))
    gravel(414.5, 519, 1.12); gravel(350, 407.6, 1.05); longbien(g, 498, 1.5, 62, 11.5)
    for s, t in ((487, 24), (468.5, -14), (452, 20), (433, -10), (421, 18)): boat(g, r, s, float(river(s)) + .1 * t / 20, t)
    for s, o in ((507.5, -1.6), (505, 5.2), (490.5, 5.0), (491.5, -2.2), (480, 5.2)): clump(p, r, s, o, 3, 1.5, 1.35, 'broad', .4)
    for s, o in ((510.5, -1.2), (509.6, -2.2), (508.4, -.6), (506, -2.6), (503.4, -2.6), (494, -2.5), (512, .4), (511, 1.6), (489, -2.4)): clump(p, r, s, o, 3, .95, .80, 'brom', .3)
    for i in range(96): s = r.uniform(414, 518); w, e = -float(half(s)) + 4.3, float(half(s)) - 1.6; o = r.uniform(w, float(river(s)) - 1.5) if i % 5 else r.uniform(float(river(s)) + 1.8, e); clump(p, r, s, o, 2, .66, .42, 'cactus', .1)
    rows(p, r, 414, 519, lambda s: float(half(s)) - 1.35, .95, .50, ('tulip_y', 'tulip_r', 'tulip_r', 'lily_r'))
    # reeds, poinsettias before them, lilies in waves
    e = lambda k: (lambda s: float(half(s)) - k)
    for k in (1.7, 2.3, 2.9): rows(p, r, 373.5, 407, e(k), 1.35, 2.75, 'reed', 1.05, jit=.2)
    [clump(p, r, s, e(3.55)(s), 2, .68, .64, ('poin_r', 'poin_r', 'poin_c', 'poin_r')[int(r.integers(4))], .12) for s in np.arange(374, 407, .62)]
    for k in (2.05, 2.5, 2.95): rows(p, r, 374, 408, lambda s, k=k: -float(half(s)) + 3.6 + k - .75 + .42 * math.sin(s * .55), .95, .46, 'lily_r')
    # kumquats, sprays of peach behind
    for i, s in enumerate(np.arange(346.8, 372.6, 2.75)):
        h = (1.55, 2.15, 1.45, 1.75, 1.95)[i % 5]; o = -float(half(s)) + 5.0; x, z = pt(s, o)
        with g.at(float(x), G + H(s, o), float(z), ry=i * 50): w = .40 * h; g.lathe([(w * .50, .12), (w * .84, h * .24), (w * .84, h * .40), (w * .60, h * .62), (w * .28, h * .82), (.03, h * .92)], 'p#2c5a2e', 8)
        [cut(p, s, o, h * .92, h * 1.08, 'quat', a + i * 17, foot=.7, mirror=a % 72 > 0) for a in (0, 36, 72, 108, 144)]
        clump(p, r, s + 1.3, o - .45, 2, .74, .52, 'calla' if i % 3 == 5 else 'cactus', .15); clump(p, r, s + .4, o + 3.9, 2, 1.7, 1.75, 'peach', .4)
    [clump(p, r, s, float(half(s)) - 2.2 + r.uniform(-.4, .4), 1, .7, .62, ('azalea', 'poin_r')[int(r.integers(2))], .1) for s in np.arange(347, 372, 1.1)]
    # bamboo, red and cream before it
    for k in (1.6, 2.5, 3.5, 4.6): rows(p, r, 323.5, 345, e(k), 2.1, r.uniform(4.9, 5.7), 'bamboo', 1.75, jit=.35)
    for i in range(16): s, o = r.uniform(324.5, 344), r.uniform(1.6, float(half(334)) - 1.4); (x, z), y = pt(s, o), G + H(s, o); b = r.uniform(-.9, .9, 2); l = r.uniform(4.2, 6.0); g.tube([(float(x), y - .05, float(z)), (float(x) + b[0] * .5, y + l * .55, float(z) + b[1] * .5), (float(x) + b[0] * 1.5, y + l, float(z) + b[1] * 1.5)], [.042, .034, .012], 'p' + ('#7f9a48', '#93a856', '#a8a45e')[i % 3], n=5, caps=False)
    for s in np.arange(323.4, 345.6, .60): o = -float(half(s)) + 4.75; clump(p, r, s, o, 2, .74, .70, ('poin_r', 'poin_r', 'poin_c')[int(r.integers(3))], .12); clump(p, r, s, o + 1.0, 2, .70, .66, ('poin_c', 'poin_r', 'azalea')[int(r.integers(3))], .2) if r.random() < .7 else None; clump(p, r, s, o - .62, 1, .46, .42, 'azalea', .1) if r.random() < .5 else None
    # cyclos on pink gravel before the city's hall
    for i, s in enumerate(np.linspace(283, 314.5, 8)): rickshaw(g, r, s, .25 * (-1) ** i, 4 * (-1) ** i, i % 3 != 1)
    for q in (-1, 1):
        stones(g, r, [(s, q * 3.0) for s in np.arange(281.4, 316.6, 1.)], .20, .55)
        for i, s in enumerate(np.arange(281.2, 316.6, .60)): clump(p, r, s, q * 2.45, 2, .80, .74, 'poin_r', .10) if i % 7 in (4, 5) else ball_(g, r, s, q * 2.5, .30)
    wall(g, BED['cyclo'].outline(), 1.1); band(g, 300.5, 0); star_light(g, 285.5, -2.); star_light(g, 262, -5.)
    # the hill of lilies
    ring = lambda k, n: [(267 + 8.6 * k * math.cos(t), .1 + 4.7 * k * math.sin(t), tang(8.6, 4.7, t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    for k in np.arange(.86, .07, -.062):
        for s, o, t in ring(k, max(8, int(50 * k))): cut(p, s, o, .98, .72 if k < .42 else .50, 'lily_m' if k < .42 else 'lily_r', t, t=r.uniform(.86, 1.06), mirror=r.random() < .5)
    stones(g, r, [q[:2] for q in ring(1., 30)], .24, .52, True); wall(g, BED['hill'].outline(), 1.6)
    band(g, 556, 3)
def south(g, p, r):
    """from the old roots by the pond to the city's sign: 9:47 to 10:24"""
    # old roots, a pond between turf banks, an islet
    T = np.linspace(0, 2 * math.pi, 41); P = []
    for k in (1.16, .8, .4, .02): x, z = pt(234 + 16.5 * k * np.cos(T), -.5 + 2.7 * k * np.sin(T)); P.append(np.stack([x, np.full(41, G + .30), z], 1))
    P = np.array(P); P = P[:, ::-1] if np.cross(P[0, 1] - P[0, 0], P[1, 0] - P[0, 0])[1] < 0 else P; g.net(P, 't_pond', uv=P[..., [0, 2]].reshape(-1, 2))
    for i in range(46): s, o = r.uniform(220, 248), r.uniform(-2.8, 1.8); x, z = pt(s, o); H(s, o) < .24 and pad(g, float(x), G + .315, float(z), r.uniform(.14, .27), i, r)
    for s, o, h, a in ((253.2, 2.6, 1.5, 0), (252.0, 3.4, 1.15, 70), (245.5, 3.0, 2.3, 30), (237.5, 3.1, 1.7, 100), (229.5, 3.2, 2.7, 10)): root(g, r, s, o, h, a)
    for s, o, L in ((246.8, 2.7, ('spike', 'calla', 'calla')), (244.0, 3.2, ('calla', 'calla', 'azalea')), (241.2, 3.3, ('spike', 'brom', 'moth')), (240.2, 3.0, ('spike', 'brom', 'brom')), (236.0, 3.2, ('moth', 'azalea', 'moth')), (234.6, 3.3, ('azalea', 'azalea', 'cactus')), (230.9, 3.0, ('spike', 'moth', 'spike')), (228.0, 3.2, ('spike', 'spike', 'azalea')), (224.4, 3.1, ('calla', 'azalea', 'calla')), (220.5, 2.6, ('spike', 'brom', 'moth')), (247, -3.9, ('spike', 'azalea', 'brom')), (238, -4.0, ('azalea', 'poin_r', 'moth')), (229, -4.0, ('spike', 'azalea', 'poin_r')), (221, -3.8, ('poin_r', 'moth', 'azalea')), (226.6, -.4, ('moth', 'spike', 'azalea')), (225.2, -1.6, ('calla', 'azalea', 'calla')), (249.5, 1.6, ('brom', 'brom', 'poin_r')), (252.4, -1.6, ('poin_r', 'azalea', 'poin_r')), (250.6, -3.4, ('brom', 'calla', 'calla')), (217.6, .6, ('spike', 'moth', 'azalea'))): clump(p, r, s, o, 6, .82, .88, L, .42)
    [cut(p, s, o, .9, .52, 'lotus', r.uniform(0, 180), y=.27, foot=.9) for s, o in ((243, -.9), (239.5, .6), (236, -1.6), (232, .8), (229.5, -1.9), (222.5, .4))]; [cut(p, s, q, 1.1, .34, 'mossy', r.uniform(-20, 20)) for s in np.arange(218, 251, 1.3) for q in (1.75 + r.uniform(-.2, .4), -3.2 + r.uniform(-.3, .3))]
    [clump(p, r, s, 3.62, 1, .44, .36, 'azalea', .1) for s in np.arange(217, 252, .8)]; [cut(p, 226.2, -1.0, 2.6, 1.7, 'areca', a, y=H(226.2, -1.0) - .1, foot=.85) for a in (10, 70, 130)]
    for s in np.arange(217, 252, 1.0): ball_(g, r, s, 3.55, .24, basket=False) if r.random() < .22 else None
    for q, o in ((.28, 4.18), (.22, 3.95), (.26, 4.42)): stones(g, r, [(s, o) for s in np.arange(217, 252.4, 1.)], q, .50)
    stones(g, r, [(s, -4.85) for s in np.arange(217, 252.4, 1.)], .22, .7); wall(g, BED['pond'].outline(), 1.3); star_light(g, 236, -5.); star_light(g, 210, -4.6)
    # white pebbles: the pavilion, lilies in a ring, claws, jars
    isle(g, 168.4, 0, 7.2, 4.3, .03, 't_pebble'); isle(g, 191.4, .3, 6.0, 4.35, .03, 't_pebble'); isle(g, 191.4, .5, 4.5, 3.25, .10); isle(g, 180.4, .4, 3.6, 3.5, .04, 't_pebble'); isle(g, 180.4, .7, 2.5, 2.2, .30)
    S = np.linspace(196, 210.6, 14); c = 1.7 + 1.1 * np.sin((S - 196) / 3.4); T = np.linspace(-1, 1, 5); O = c[:, None] + (.95 + .25 * np.sin(S * 1.3))[:, None] * T[None]; S2 = np.repeat(S[:, None], 5, 1); x, z = pt(S2, O); g.net(np.stack([x, np.full(x.shape, G + .215), z], 2), 't_pebble', uv=np.stack([O, S2], 2).reshape(-1, 2)); pavilion(g, 205, -2.6)
    for s in (201.6, 202.3, 207.7, 208.4): [clump(p, r, s, o, 2, .76, .70, 'poin_r', .16) for o in (-4.3, -3.6, -2.9, -1.4, -.8)]
    for s, o in ((200.6, 3.6), (197.6, -4.1), (184.8, 3.7), (207.4, 3.9)): pot_tree(g, r, s, o)
    for k in np.arange(.22, 1., .105): [cut(p, 191.4 + 2.75 * k * math.cos(t), .5 + 2.35 * k * math.sin(t), .84, .46, 'lily_r', tang(2.75, 2.35, t), t=r.uniform(.86, 1.06)) for t in np.arange(0, 6.28, .27 / k)]
    for i in range(22): t, q = i * 2.4, .9 * math.sqrt((i + .5) / 22); cut(p, 180.4 + q * 1.3 * math.cos(t), .7 + q * 1.3 * math.sin(t), 1.15, 1.45, 'claw', math.degrees(t) + 90, t=r.uniform(.9, 1.06), mirror=i % 2 == 0)
    [clump(p, r, 180.4 + 2.1 * math.cos(t), .7 + 1.85 * math.sin(t), 1, .56, .40, 'azalea', .05) for t in np.arange(0, 6.28, .30)]
    for i, (s, o, k) in enumerate(((174.4, 2.6, 1.12), (173.0, -1.2, 1.25), (170.6, 1.0, 1.35), (168.4, 3.0, 1.1), (167.6, -2.6, 1.2), (165.4, .4, 1.15), (163.4, 2.4, 1.0))): jar_(g, s, o, k, i * 70); clump(p, r, s + .8, o - .3, 3, .62, .46, ('cactus', 'azalea', 'cactus'), .4); clump(p, r, s - .7, o + .4, 2, .60, .44, ('azalea', 'cactus'), .3); stones(g, r, [(s + .95 * math.cos(t), o + .95 * math.sin(t)) for t in np.linspace(0, 6.28, 9)], .15, .62)
    for sc, oc, a, b in ((191.4, .5, 2.9, 2.5), (180.4, .7, 1.7, 1.6)): wall(g, [(sc + a * math.cos(t), oc + b * math.sin(t)) for t in np.linspace(0, 6.28, 13)[:-1]], 1.1)
    # arecas by the lake, a well of old bricks across from them
    for i, (s, o) in enumerate(((157, -3.9), (155.6, -1.7), (153, -3.0), (150.8, -1.4), (149.2, -4.0), (146.4, -2.2), (143.8, -3.7), (142.6, -1.5), (139.6, -3.0))): palm_(g, p, r, s, o, 3.6 + .5 * (i % 3)); clump(p, r, s + .7, o + .5, 3, .72, .66, ('calla', 'brom', 'calla'), .3)
    stones(g, r, [(s, -.55) for s in np.arange(139, 157.4, 1.)], .20, .55); wall(g, [(s, -.55) for s in np.arange(138.6, 157.9, 1.5)], .7, False); wall(g, [(s, -5.0) for s in np.arange(138.6, 157.9, 1.5)], .7, False)
    with spot(g, 147.6, 3.6, y=0.): g.box(-2.6, 0, -3.6, 2.6, .05, 3.6, 'p#b86a4c', skip='y'); g.lathe([(1.12, .05), (1.12, .80), (.80, .80), (.80, .10)], 'm_brick', 18, sharp=(1, 2)); stop(g, [(-.8, -.8), (.8, -.8), (.8, .8), (-.8, .8)], .5, 0, 1.2, True)
    jar_(g, 150.6, 5.4, .95, 20)
    # a mound, purple over red; reeds behind a wall under tiles
    for k, w in ((.86, 'poin_r'), (.62, 'poin_r'), (.38, 'azalea'), (.15, 'azalea')): [cut(p, 130.4 + 3.6 * k * math.cos(t), 1.6 + 2.9 * k * math.sin(t), .86, .78, w, tang(3.6, 2.9, t), t=r.uniform(.86, 1.06)) for t in np.arange(0, 6.28, .20 / k)]
    wall(g, BED['purple'].outline(), 1.2); wall(g, BED['hut'].outline(), 1.4)
    for i in range(15): t, q = i * 2.4, math.sqrt((i + .5) / 15); cut(p, 119.4 + 1.6 * q * math.cos(t), .2 + 2.4 * q * math.sin(t), 1.5, 3.0, 'reed', math.degrees(t), t=r.uniform(.88, 1.04))
    with spot(g, 121.8, .2): g.box(-1.6, -.1, -.10, 1.6, 1.25, .10, 'p#b8603e'); [g.box(-1.75, 1.25 + .09 * k, -.30 + .10 * k, 1.75, 1.34 + .09 * k, .30 - .10 * k, 'm_ngoi') for k in range(2)]; g.box(-1.1, .35, .10, .3, 1.15, .14, 'p#e6cf96')
    clump(p, r, 122.7, -1.4, 3, .8, .7, ('azalea', 'cactus', 'azalea'), .4); clump(p, r, 122.6, 1.7, 3, .8, .7, ('poin_r', 'azalea', 'cactus'), .4); band(g, 124.4, 1)
    # cabbages white and violet, a brook of pebbles, rice with egrets, chrysanthemums
    brook = lambda s: 1.55 + .45 * math.sin(s * .16)
    for i, o in enumerate(np.arange(-4.25, 1.4, .455)):
        for s in np.arange(77.4 + (i % 2) * .26, 112.4, .52):
            if o < brook(s) - .55: cabbage(p, r, s + r.uniform(-.05, .05), o + r.uniform(-.05, .05), 'cab_w' if o < -1.55 + .5 * math.sin(s * .21) else 'cab_v', r.uniform(.27, .34))
    S = np.arange(77, 113.1, 1.2); B = np.array([brook(s) for s in S]); O = np.stack([B + t for t in (-.42, 0, .42)], 1); S2 = np.repeat(S[:, None], 3, 1); x, z = pt(S2, O); g.net(np.stack([x, np.full(x.shape, G + .262), z], 2), 't_pebble', uv=np.stack([O, S2], 2).reshape(-1, 2)); stones(g, r, [(s, brook(s) + .55) for s in S], .14, .5)
    for o in np.arange(2.9, 5.7, .52): rows(p, r, 80.5 if o < 4 else 77.2, 112.8, o, 1.25, .84, 'rice', 1.02, jit=.12)
    S2, O = np.meshgrid(np.linspace(76.6, 80.2, 4), np.linspace(-1.2, 3.8, 6), indexing='ij'); x, z = pt(S2, O); g.net(np.stack([x, G + .40 + .06 * np.sin(S2 * 3 + O * 2), z], 2), 't_mumy')
    for i in range(9): s, o = r.uniform(80, 111), r.uniform(3.1, 5.5); egret(g, s, o, r.uniform(0, 360))
    wall(g, BED['field'].outline(), 1.0)
    for i in range(20): s, o = 72.6 + r.normal(0, .5), r.normal(0, 1.1); (x, z), l = pt(s, o), r.uniform(3.2, 5.8); g.tube([(float(x), G, float(z)), (float(x) + r.uniform(-.4, .4), G + l, float(z) + r.uniform(-.4, .4))], [.035, .012], 'p' + ('#8a7a4a', '#a8965c', '#6e6840')[i % 3], n=4, caps=False)
    wall(g, [(72.6, -1.8), (72.6, 1.8)], 1.6, False)
    # drums in two rows, chrysanthemums between
    for i in range(7):
        s = 48.6 + i * 3.35
        for q in (-1, 1): great_drum(g, s, q * 2.55, .58, 1.18, 1.42, -6); [ball_(g, r, s + d, q * 1.32, .31) for d in (-1.2, -.6, 0, .6, 1.2)]; [ball_(g, r, s + d, q * 1.85, .30) for d in (1.35, 1.9)]
    for q in (-1, 1): wall(g, [(s, q * 1.3) for s in np.arange(47.2, 70.8, 1.5)], 1.0, False); wall(g, [(s, q * 3.1) for s in np.arange(47.2, 70.8, 1.5)], 1.6, False); [clump(p, r, 71.0 + .3 * k, q * (1.2 + .7 * k), 3, 1.05, .95, 'brom', .1) for k in range(3)]
    great_drum(g, 45.4, 0, .42, .8, 1.35); wall(g, [(45.4, -.4), (45.4, .4)], 1.6, False)
    # the stream of flowers out of the great drum
    great_drum(g, 19.6, 0, 1.12, 1.7, 3.35, -10, n=26); S = np.r_[np.linspace(23.2, 41.4, 16)]; c = .7 * np.sin((S - 22) * .22); w = np.interp(S, [22, 28, 41], [.42, .85, 1.75]); T = np.linspace(-1, 1, 7); O = c[:, None] + w[:, None] * T[None]; S2 = np.repeat(S[:, None], 7, 1); x, z = pt(S2, O); y = G + BED['stream'].top(S2, O) + .07 + .05 * (1 - T[None] ** 2); g.net(np.stack([x, y, z], 2), 't_stream', uv=np.stack(np.meshgrid(np.linspace(.01, .99, 7), (S - 23) / 4.), 2).reshape(-1, 2))
    a, b = np.array([20.55, 3.45]), np.array([23.25, float(BED['stream'].top(np.array(23.25), np.array(0.))) + .10]); V = np.linspace(0, 1, 7); S = a[0] + (b[0] - a[0]) * V ** .8; Y_ = a[1] + (b[1] - a[1]) * V ** 1.5; O = np.stack([np.interp(V, [0, 1], [.30, .46]) * t + .18 * V for t in T], 1); S2 = np.repeat(S[:, None], 7, 1); x, z = pt(S2, O); g.net(np.stack([x, G + Y_[:, None] + .06 * (1 - T[None] ** 2), z], 2), 't_stream', uv=np.stack(np.meshgrid(np.linspace(.01, .99, 7), V * .8), 2).reshape(-1, 2)); g.net(np.stack([x, G + Y_[:, None] - .03 + 0 * x, z], 2)[:, ::-1], 'p#8aa07a')
    for q in (-1, 1): [clump(p, r, s, q * 2.45, 3, .98, .88, 'brom', .1) for s in np.arange(20.4, 41, 1.75)]; [ball_(g, r, s, q * 2.95, .30, basket=False) for s in np.arange(20, 41.4, .62)]
    wall(g, BED['stream'].outline(), 1.2); wall(g, [(19.6, -1.0), (19.6, 1.0)], 3.4, False); bunting(g, 63, '#2a86d8'); bunting(g, 57, '#d8202a'); bunting(g, 14.6, '#d8202a', 7.2)
    # the city's sign in yellow chrysanthemums, open to look through
    isle(g, 6.6, 0, 3.0, 3.0, .06, 't_gravel'); isle(g, 6.6, 0, 2.45, 2.45, .10, 't_pebble')
    for k in (1.75, 1.35, .95, .5): [cut(p, 6.6 + k * math.cos(t), k * math.sin(t), .80, .52, 'tulip_r', tang(1, 1, t), y=.14, t=r.uniform(.9, 1.06)) for t in np.arange(0, 6.28, .62 / k)]
    with spot(g, 6.6, 0, y=.0):
        g.box(-1.0, .10, -.28, 1.0, .86, .28, 'p#a8a8a4'); T_ = lambda P, q=.085: g.tube(P, q, 't_mumy', n=6); c = 2.42; g.tube([(1.55 * math.cos(t), c + 1.55 * math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 29)], .10, 't_mumy', n=6)
        T_([(-.34, c + .98, 0), (.34, c + .98, 0)]); T_([(-.70, c + .52, 0), (-.52, c + .66, 0), (.52, c + .66, 0), (.70, c + .52, 0)]); T_([(-1.0, c + .10, 0), (-.80, c + .28, 0), (.80, c + .28, 0), (1.0, c + .10, 0)]); [T_([(q * .46, c + .26, 0), (q * .46, c - .20, 0), (q * .70, c - .20, 0), (q * .70, c - 1.34, 0)]) for q in (-1, 1)]; T_([(-.46, c - .20, 0), (.46, c - .20, 0)])
    wall(g, [(6.6 + 2.2 * math.cos(t), 2.2 * math.sin(t)) for t in np.linspace(0, 6.28, 11)[:-1]], 1.4)
    square(g, p, r)
def pad(g, x, y, z, q, i, r):
    """a water lily's leaf, now and then its flower"""
    t = np.linspace(.25, 6.03, 9); a = r.uniform(0, 6.28); P = [(x, y, z)] + [(x + q * math.cos(b + a), y, z + q * math.sin(b + a)) for b in t]; g.add(P, [(0, 1, 0)] * 10, np.zeros((10, 2)), [[0, j + 1, j] for j in range(1, 9)], 'p' + ('#4a6a3a', '#6a5a44', '#587a42', '#7a5a4c')[i % 4], lm=0)
    if i % 6 == 0:
        with g.at(x + .1, y, z): g.lathe([(.03, 0), (.10, .07), (.12, .15)], 'p#e070a0', 7); g.lathe([(.12, .15), (.05, .06), (.01, .07)], 'p#f4b0cc', 7)
def egret(g, s, o, a):
    with spot(g, s, o, a, y=.95): ell(g, (0, 0, 0), (.10, .10, .19), 'p#f2f2ee', 7, 4); limb(g, [(0, .04, .14), (0, .20, .20), (0, .30, .16), (0, .31, .24)], (.035, .025, .03, .008), 'p#f2f2ee', 5, 1)
def isle(g, s, o, a, b, h, mat='t_turf'):
    """a low round of turf (or of pebbles) on what lies there"""
    T = np.linspace(0, 2 * math.pi, 21); K = (1., .93, .6, .2); y0 = H(s, o); P = []
    for k in K: x, z = pt(s + a * k * np.cos(T), o + b * k * np.sin(T)); P.append(np.stack([x, np.full(21, G + y0 + (h * (1 - k ** 6) + .05 * (k < .99)) - .02 * (k > .99)), z], 1))
    P = np.array(P); f = np.cross(P[0, 1] - P[0, 0], P[1, 0] - P[0, 0])[1] < 0; g.net(P[:, ::-1] if f else P, mat, uv=(P[:, ::-1] if f else P)[..., [0, 2]].reshape(-1, 2)); q = P[-1][:-1]; c = q.mean(0); I = [[0, 1 + i, 1 + (i + 1) % 20] for i in range(20)]; n = np.cross(q[0] - c, q[1] - c)[1] > 0; g.add(np.vstack([c, q]), [(0, 1, 0)] * 21, np.vstack([c, q])[:, [0, 2]], I if n else [t[::-1] for t in I], mat, lm=0)
def cabbage(p, r, s, o, what, q):
    """an ornamental cabbage: a cup of leaves, its picture seen from above"""
    x, z = pt(s, o); y = G + .20; a = r.uniform(0, 6.28); u0, v0, u1, v1 = UV[what]; t = np.arange(6) * math.pi / 3 + a; P = [(float(x), y + .10, float(z))] + [(float(x) + q * math.cos(b), y + .15 + .03 * (i % 2), float(z) + q * math.sin(b)) for i, b in enumerate(t)]; U = [((u0 + u1) / 2, (v0 + v1) / 2)] + [((u0 + u1) / 2 + (u1 - u0) * .5 * math.cos(b - a), (v0 + v1) / 2 + (v1 - v0) * .5 * math.sin(b - a)) for b in t]
    p.add(P, [(0, 1, 0)] + [(-.35 * math.cos(b), .94, -.35 * math.sin(b)) for b in t], U, [[0, 1 + (i + 1) % 6, 1 + i] for i in range(6)], 't_flora', lm=0); p.K[-1] = p.K[-1] * r.uniform(.84, 1.06) * WARM[what]
def balloon(g, x, z, h, k, c):
    """a striped balloon h metres up on its rope, a long streamer under it"""
    for j in range(8): f = lambda u, v: np.array([x + 1.05 * np.cos(math.pi * (v - .5)) * np.cos((j + u) * math.pi / 4), G + h + 1.05 * np.sin(math.pi * (v - .5)), z - 1.05 * np.cos(math.pi * (v - .5)) * np.sin((j + u) * math.pi / 4)]); g.sheet(f, 1, 7, 'p' + k[j % 2])
    g.tube([(x, G + h - 1.05, z), (x + 1.5, G + 6, z + 1)], .012, 'p#9a9a98', n=3, caps=False); fl = lambda u, v: np.array([x + .4 + (u - .5) * .95 + .7 * v + .25 * np.sin(v * 5), G + h - 1.6 - 7 * v, z + .5 * np.sin(v * 4 + 1)]); g.sheet(fl, 1, 8, 'p' + c); g.sheet(lambda u, v: fl(1 - u, v), 1, 8, 'p' + c)
def square(g, p, r):
    """before the king's statue: a carpet the colour of brick, dragons of gold flowers, tables with cut flowers and carved melons, balloons with streamers"""
    a, b = np.array([3737., -1072.6]), np.array([3780.4, -1085.1]); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); e = math.degrees(math.atan2(-d[0], -d[1])); q = [a - n * 1.3, b - n * 1.3, b + n * 1.3, a + n * 1.3]; P = [(v[0], Y + .09, v[1]) for v in q]; g.quad(*(P if np.cross(np.subtract(P[1], P[0]), np.subtract(P[3], P[0]))[1] > 0 else P[::-1]), 'p#8a3232')
    with g.at(3784.6, Y - .13 + .02, -1086.4, ry=e):                                                               # (its frame: +z to the street)
        g.box(-4.6, 0, -1.2, 4.6, .42, 1.6, 'p#5a7a3a'); g.box(-1.5, .42, .2, 1.5, .85, 1.5, 'p#d8a22a'); gold = ('#e8b02a', '#d8921e', '#f0c23c')
        for i in range(-4, 5):
            k = 1 if i >= 0 else -1; m = abs(i); h = 4.3 - .42 * m; Q = [(i * .42, .4, .1), (i * .95 + k * .35, 1.0, .5 - .1 * m), (i * .92 - k * .30, 1.0 + (h - 1) * .35, .25), (i * 1.05 + k * .28, 1.0 + (h - 1) * .68, .45), (i * 1.02, h, .35), (i * 1.08 + k * .22, h + .12, .85)]; limb(g, Q, (.20, .21, .19, .17, .15, .12), 'p' + gold[m % 3], 7, 3); c = np.array(Q[-1]); ell(g, tuple(c + [0, 0, .12]), (.19, .16, .27), 'p#e09a1e', 8, 5); [g.tube([tuple(c + [w * .08, .10, 0]), tuple(c + [w * .16, .34, -.16])], [.03, .008], 'p#d86a1e', n=4) for w in (-1, 1)]; [g.tube([tuple(np.array(Q[j]) + [0, .16, -.05]), tuple(np.array(Q[j]) + [0, .36, -.22])], [.05, .01], 'p#d8501e', n=4) for j in (2, 3, 4)]
        g.ball(0, 5.05, .35, .20, 'p#f0c83a', 9, 6); stop(g, [(-4.6, -1.2), (4.6, -1.2), (4.6, 1.6), (-4.6, 1.6)], .4, 0, 2.2, True); F = np.array(g.X[-1])
    def put(P, w, h, what, t):                                                                                       # a plant on the square, in that frame
        c = F @ np.array([*P, 1.]); x, y, z = c[:3]; al = math.radians(e + t); d_ = np.array([math.cos(al), 0, -math.sin(al)]) * w / 2; u0, v0, u1, v1 = UV[what]; A, B, u = c[:3] - d_, c[:3] + d_, np.array([0, h, 0.]); n_ = np.cross(d_, u); n_ = n_ / np.linalg.norm(n_)
        for V, U, q in (((A, B, B + u, A + u), ((u0, v0), (u1, v0), (u1, v1), (u0, v1)), 1), ((B, A, A + u, B + u), ((u1, v0), (u0, v0), (u0, v1), (u1, v1)), -1)): N = q * n_ + [0, .55, 0]; p.add(V, [N / np.linalg.norm(N)] * 4, U, [[0, 1, 2], [0, 2, 3]], 't_flora', lm=0); p.K[-1] = p.K[-1] * np.array([.7, .7, 1, 1])[:, None]
    for x in np.arange(-4.4, 4.5, .55): put((x, .40, 1.35), .72, .58, 'poin_r', r.uniform(-15, 15)); put((x + .2, .02, 1.85), .74, .60, ('azalea', 'poin_r')[int(r.integers(2))], r.uniform(-15, 15))
    for x in np.arange(-4.2, 4.3, .8): put((x, .42, -.2), .9, .95, ('spike', 'brom')[int(r.integers(2))], r.uniform(-20, 20))
    for i, (u, v) in enumerate([(9, 6.2), (13.5, 6.4), (18, 6.2), (22.5, 6.3), (9.5, -6.2), (14, -6.3), (18.5, -6.2), (23, -6.4)]):
        c = b - d * u + n * v
        with g.at(c[0], Y - .02, c[1], ry=e):
            g.box(-.95, .36, -.38, .95, .80, .38, 'p#f0f0ec', skip='y'); [g.tube([(q * .7, 0, w * .3), (q * .5, .5, -w * .3)], .014, 'p#a87a3a', n=3, caps=False) for q in (-1, 1) for w in (-1, 1)]; stop(g, [(-.8, 0), (.8, 0)], .7, 0, 1.2)
            if i in (1, 6): ell(g, (0, 1.12, 0), (.40, .33, .36), 'p#4a8a3a', 11, 7); limb(g, [(0, 1.40, .1), (.22, 1.62, .1), (-.18, 1.86, 0), (.12, 2.12, .05), (0, 2.34, .22)], (.09, .10, .09, .08, .06), 'p#f0b01e', 6, 3)
            F = np.array(g.X[-1])
        if i not in (1, 6): L = (('claw', 'spike', 'calla'), ('moth', 'poin_r', 'spike'), ('brom', 'calla', 'moth'))[i % 3]; [put((r.uniform(-.55, .55), .78, r.uniform(-.12, .12)), .95, r.uniform(.8, 1.15), L[j % 3], j * 45) for j in range(5)]
        else: [put((q, .78, 0), .6, .5, 'azalea', 20) for q in (-.7, .7)]
    for x, z, h, k, c in ((3752, -1106, 27, ('#d8302a', '#f0efe8'), '#e8c81e'), (3771, -1118, 24, ('#2a5ab0', '#e8c23a'), '#2a4a8a'), (3766, -1062, 30, ('#d8302a', '#f0efe8'), '#e8c81e'), (3798, -1101, 25, ('#c8303a', '#f0c8d0'), '#c8202a')): balloon(g, x, z, h, k, c)
def flowers(k):
    """(what is solid, the plants) of the southern half (0) or the northern (1)"""
    g, p, r = Kit(lm=0), Kit(lm=0), np.random.default_rng(70 + k)
    for b in BED.values():
        if part(b) == k: b.lay(g)
    (south, north)[k](g, p, r); lo, hi = ((26, SPLIT), (SPLIT, 600))[k]
    for i, (s, o) in enumerate(POSTS): lo <= s < hi and flags(g, r, i, s, o)
    return g, p
STANDS = (26, 141, SPLIT, 371, 486, 600)
def watching(k):
    """who stands behind the rails, a fifth of the street at a time: seen no farther than some two hundred metres (things.js), where one of them is six dots high"""
    g, r = Kit(lm=0), np.random.default_rng(170 + k); [crowd(g, r, STANDS[k], STANDS[k + 1], q) for q in (-1, 1)]; return g
