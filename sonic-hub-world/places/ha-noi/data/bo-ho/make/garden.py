"""python3 garden.py out [name…] : who is about on the square before the statue of Lý Thái Tổ since it was opened in October 2004: on a morning rows of women at their exercises, elders with fans, badminton without a net; at the end
of an afternoon a shuttlecock kicked in a ring, a ball, small bicycles, boards on wheels; in the evening those who dance to a loudspeaker and those who skate round cones; at the week's end on foot the small electric cars. That the
square is used so is widely told; who stood where, how many, what they wore are made up (EVIDENCE.md). They stand still: those who walk by are the street's own (strolls.py)"""
from evenings import *
FL = G + .145                                                                                                    # all in the statue's own frame (furniture.py: C0, TH, at_): +z towards the lake, +x to the south; the square runs from z 26 to 74, x from -16 to 16
free = lambda x, z, d=.75: np.hypot(*(TREES - at_(x, z)).T).min() > d
def pose(g, x, z, a, r, y=0., h=None, top=None, legs=None, R=None, L=None, leg=None, woman=None, long=None, hair='#17120f', lean=0., tilt=0., child=False, wide=0.):
    """the figure of furniture.py (folk) with both hands and both feet where one wants them: R, L: a hand (ahead, up, to its side); leg: (right, left), each a knee and a foot (ahead, up, to its side); lean: forward, tilt: to his right, degrees"""
    if not free(x, z): return
    f = r.random() < .5 if woman is None else woman; h = h or (r.uniform(1.05, 1.3) if child else r.uniform(1.50, 1.60) if f else r.uniform(1.62, 1.74)); long = (f and r.random() < .6) if long is None else long; T = 'p' + (top or TOPS[int(r.integers(12))]); l = 'p' + (legs or LEGS[int(r.integers(6))]); st = r.uniform(-.08, .10); hd = 1.22 if child else 1.
    with g.at(x, y, z, ry=a - 90, s=h / 1.66):
        for i, q in enumerate((1, -1)):
            k, ft = leg[i] if leg and leg[i] else ((.02 + q * st * .5, .48, .085 + wide * .5), (-.01 + q * st, .05, .09 + wide)); limb(g, [(.0, .92, q * .075), (k[0], k[1], q * k[2]), (ft[0], ft[1], q * ft[2])], (.084, .062, .042), l, 5, 1); g.box(-.06 + ft[0], ft[1] - .05, q * ft[2] - .04, .16 + ft[0], ft[1] + .02, q * ft[2] + .04, 'p#2a2320')
        with g.at(0, .9, 0, rz=-lean, rx=tilt), g.at(0, -.9, 0):
            trunk(g, [(.88, 0, .115, .172), (1.02, -.004, .095, .138), (1.22, .008, .108, .156), (1.35, .004, .094, .168), (1.44, -.004, .05, .06)], T, 8, 1); ell(g, (.018, 1.585, 0), (.080 * hd, .108 * hd, .072 * hd), 'p#c69a76', 7, 5); ell(g, (-.016, 1.612, 0), (.092 * hd, .100 * hd, .082 * hd), 'p' + hair, 7, 5); ell(g, (.004, 1.475, 0), (.046, .075, .046), 'p#c69a76', 6, 3); long and g.box(-.10, 1.30, -.07, -.045, 1.60, .07, 'p' + hair, r=.02)
            for q, H in ((1, R), (-1, L)):
                S = (0, 1.345, q * .165); H = (.05 - q * st, .84, .21) if H is None else H; H = (H[0], H[1], q * H[2]); up = H[1] > 1.4; E = tuple(np.array(S) * .5 + np.array(H) * .5 + ((.02, .02, q * .06) if up else (-.03, -.04, q * .03))); limb(g, [S, E, H], (.050, .044, .030), T, 5, 1); ell(g, H, (.034, .036, .03), 'p#c69a76', 5, 3)
def keep(g, x0, z0, x1, z1):
    """a patch those who stroll go round (flat: it does not stop him)"""
    P = np.array([at_(x, z) for x in (x0, x1) for z in (z0, z1)]); n = max(1, round(max(x1 - x0, z1 - z0) / 1.5))                 # (in small squares: the patch lies askew)
    for i in range(n + 1):
        for j in range(n + 1): p = at_(x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * j / n); g.solids.append([p[0] - .7, G - .1, p[1] - .7, p[0] + .7, G + .01, p[1] + .7])
def on_square(fn, seed):
    def make():
        g = Kit(lm=0); r = np.random.default_rng(seed)
        with g.at(C0[0], FL, C0[1], ry=TH): fn(g, r)
        return g
    return make
GREY = ('#b9b4ac', '#8f8a84', '#d8d4cc', '#4a4644'); LAKEWARD, KING = 0., 180.                                       # the ways one looks in that frame
def loud(g, x, z, a):
    with g.at(x, 0, z, ry=a): g.box(-.22, 0, -.18, .22, .72, .18, 'p#17181a', r=.03); g.lathe([(.02, 0), (.13, .02)], 'p#2c2f33', 8); g.box(-.16, .08, .181, .16, .40, .186, 'p#33363a'); g.box(-.12, .46, .181, .12, .66, .186, 'p#33363a')
def fan_(g, H, col):
    """an open fan in a hand at H, its sticks spread upwards"""
    P = [(H[0], H[1] + .02 + .34 * math.cos(t), H[2] + .34 * math.sin(t)) for t in np.linspace(-1.35, 1.35, 9)]; [g.quad((H[0], H[1], H[2]), p, q, (H[0], H[1], H[2]), 'p' + col, two=True) for p, q in zip(P, P[1:])]
def morning(g, r):
    # a class: five by four, one who shows it before them, all with their arms up to the same side
    for i in range(4):
        for j in range(5):
            x, z = -8.8 + j * 2.3 + r.uniform(-.18, .18), 38.0 + i * 2.5 + r.uniform(-.18, .18); t = r.uniform(-.06, .06)
            pose(g, x, z, KING + r.uniform(-5, 5), r, top=('#d84a7a', '#e8e2ea', '#3a9a8a', '#8a4ab0', '#e8a03a', '#d8283a', '#3a6ab0')[int(r.integers(7))], legs=('#17181a', '#2a2d44', '#3a2a3a')[int(r.integers(3))], woman=True, long=False, hair=('#17120f', '#17120f', '#3a302a', '#6a625c')[int(r.integers(4))], R=(.10 + t, 1.86 + t, .34), L=(.12, 1.78 + t, .06 - t), leg=(None, ((.10, .50, .24), (.04, .05, .46))), tilt=9 + 40 * t)
    pose(g, -4.2, 34.6, LAKEWARD, r, top='#f2f2ee', legs='#c8283a', woman=True, long=True, R=(.10, 1.80, .06), L=(.12, 1.90, .34), leg=(((.10, .50, .24), (.04, .05, .46)), None), tilt=-9); loud(g, -6.0, 34.2, LAKEWARD); keep(g, -9.8, 33.8, 1.4, 46.6)
    # elders in white, slow, a red fan in the right hand
    for i in range(6):
        x, z = 5.0 + (i % 3) * 2.7, 46.5 + (i // 3) * 3.0; H = (.42, 1.52, .20); a = -60 + r.uniform(-7, 7)
        pose(g, x, z, a, r, top='#f0eee6', legs='#f0eee6', woman=i % 2 == 0, long=False, hair=GREY[int(r.integers(4))], R=H, L=(-.18, 1.12, .52), leg=(((.34, .50, .10), (.40, .05, .12)), ((-.18, .46, .12), (-.46, .05, .16))))
        h = 1.55 / 1.66
        with g.at(x, 0, z, ry=a - 90, s=h): fan_(g, (H[0] + .03, H[1] + .02, H[2]), '#c8202a')
    keep(g, 3.8, 45.2, 11.6, 51.2)
    # badminton, no net
    for x, z, k in ((5.5, 33.5, 0), (10.5, 39.0, 1)):
        a = way(x, z, *((10.5, 39.0) if k == 0 else (5.5, 33.5))); H = ((.10, 1.86, .22), (.42, 1.10, .28))[k]; pose(g, x, z, a, r, top=('#f2d23a', '#3a8ad8')[k], legs='#24262a', woman=k == 1, R=H, leg=(((.20, .50, .10), (.26, .05, .12)), ((-.12, .48, .10), (-.30, .05, .14))))
        with g.at(x, 0, z, ry=a - 90, s=1.0): e = np.array(H) + ((.10, .52, .05) if k == 0 else (.46, .20, .05)); g.tube([H, tuple(e - (e - np.array(H)) * .30)], .008, 'p#d8dade', n=4); ring_(g, tuple(e), .115, .008, 'p#c83a3a', 10, 'z')
    with g.at(8.0, 0, 36.2): g.lathe([(.012, 2.9), (.034, 2.98)], 'p#f6f6f2', 6)
    # who walks fast round the square stops to stretch; two on the kerb with their tea
    pose(g, 13.2, 55.0, 200, r, top='#6a7a5a', legs='#3a3a40', woman=False, hair=GREY[1], R=(.52, 1.05, .10), L=(.50, 1.02, .10), lean=34); pose(g, -12.8, 58.0, 150, r, top='#8a8f98', legs='#2a2d33', woman=False, hair=GREY[0], R=(.02, 1.42, .55), L=(.02, 1.42, .55))
def way(x, z, X, Z): return math.degrees(math.atan2(X - x, Z - z))
def kidbike(g, x, z, a, col, r):
    """a child on a small bicycle, two little wheels beside the hind one"""
    with g.at(x, 0, z, ry=a):
        [ring_(g, (0, .20, w), .18, .02, 'p#1c1d1f', 10) for w in (-.36, .36)]; [ring_(g, (q * .16, .08, -.36), .06, .015, 'p#1c1d1f', 7) for q in (-1, 1)]; g.tube([(0, .20, -.36), (0, .44, -.16), (0, .42, .20), (0, .20, .36)], .018, 'p' + col, n=5); g.tube([(0, .42, .20), (0, .66, .16)], .014, 'p#c8ccd0', n=4); g.tube([(-.19, .66, .14), (.19, .66, .14)], .014, 'p#1a1a1c', n=4); g.box(-.06, .44, -.24, .06, .49, -.06, 'p#1a1a1c', r=.015)
    with g.at(x, 0, z, ry=a): folk(g, 0, -.14, 0, r, h=1.08, child=True, sit=True, y=.22, arm=(.32, 1.0, .10))
def board_(g, x, z, a, r, col):
    """a board on four wheels, somebody on it with bent knees"""
    with g.at(x, 0, z, ry=a): g.box(-.10, .085, -.38, .10, .10, .38, 'p' + col, r=.01); [g.cyl((-.10, .035, w), (.10, .035, w), .03, 'p#e8e4da', n=7) for w in (-.24, .24)]
    pose(g, x, z, a + 82, r, y=.10, top=('#24262a', '#c83a3a', '#f2f2ee', '#3a5a3a')[int(r.integers(4))], legs='#3a4a6a', woman=False, R=(.10, 1.22, .62), L=(.16, 1.30, .60), leg=(((.22, .42, .24), (.0, .05, .24)), ((.22, .42, .24), (.0, .05, .24))), lean=14)
def ring_of(g, r, x, z, n, R, lift=1, fly=2.2):
    """a shuttlecock kicked in a ring"""
    for i in range(n):
        t = 2 * math.pi * (i + r.uniform(-.12, .12)) / n; X, Z = x + R * math.sin(t), z + R * math.cos(t); k = i == lift; pose(g, X, Z, way(X, Z, x, z) + r.uniform(-8, 8), r, R=(.12, 1.10, .48) if k else None, L=(.10, 1.12, .50) if k else None, leg=(((.30, .74, .10), (.46, .42, .0)), None) if k else None)
    with g.at(x + .4, 0, z): g.lathe([(.012, fly), (.03, fly + .09)], 'p#f2f2ee', 6); g.lathe([(.03, fly + .09), (.035, fly + .14)], 'p#e83a4a', 6)
    keep(g, x - R - .3, z - R - .3, x + R + .3, z + R + .3)
def perch(g, x, z, a, r, y):
    """somebody who sits on a low step, his feet on the one below"""
    pose(g, x, z, a, r, y=y - .80 * .97, R=(.30, 1.02, .10), L=(.28, 1.0, .10), leg=(((.38, 1.03, .10), (.50, .69, .11)), ((.38, 1.01, .10), (.52, .69, .11))), lean=8)
def steps(g, r, n, x0=-12., x1=12.):
    """friends along the edge of the lower flight, two and three together"""
    x = x0
    for i in range(n): x += r.choice([.62, .66, .70, 2.6], p=[.3, .25, .2, .25]); x < x1 and perch(g, x, 24.05, r.uniform(-22, 22), r, .5)
def balloons(g, x, z, r):
    pose(g, x, z, r.uniform(-30, 30), r, top='#6a7a5a', R=(.20, 1.50, .10), woman=True)
    for i in range(18): a, h = i * 2.4, 2.4 + .9 * (i / 18) + .2 * (i % 3); q = .16 * math.sqrt(i + .5); c = (x + .2 + q * math.cos(a), h, z + q * math.sin(a)); g.ball(*c, .15, 'p' + ('#e83a4a', '#f0c83a', '#3a8ad8', '#f6f0f0', '#e86aa8', '#4ab05a')[i % 6], 7, 5, 1.15); g.tube([c, (x + .2, 1.5, z)], .004, 'p#d8dade', n=3, caps=False)
def family(g, r, x, z, a):
    """father, mother, a child between them"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); pose(g, x - .55 * c, z + .55 * s, a + 6, r, woman=False, L=(.06, .86, .30)); pose(g, x + .55 * c, z - .55 * s, a - 6, r, woman=True, R=(.06, .86, .26)); pose(g, x, z, a, r, child=True, R=(.02, 1.36, .36), L=(.02, 1.36, .36))
def afternoon(g, r):
    ring_of(g, r, 6.5, 50.0, 5, 2.3); [kidbike(g, x, z, a, c, r) for x, z, a, c in ((-6.0, 50.5, 70, '#e83a4a'), (-2.6, 45.6, 215, '#3a8ad8'), (-9.6, 44.6, 140, '#f0a83a'))]; keep(g, -10.6, 43.6, -1.6, 51.6)
    # a ball, four boys
    for x, z, k in ((-9.0, 33.6, 1), (-3.6, 31.4, 0), (-2.2, 37.6, 0), (-8.2, 38.6, 0)): pose(g, x, z, way(x, z, -6.0, 35.2), r, child=True, h=1.42, top=('#d8283a', '#f2f2ee', '#3a8ad8', '#f0c83a')[int(r.integers(4))], legs='#24262a', leg=(((.20, .56, .10), (.42, .22, .10)), None) if k else (((.12, .48, .12), (.06, .05, .14)), ((-.04, .46, .12), (-.20, .06, .14))), R=(.10, 1.05, .36), L=(-.06, 1.02, .34))
    g.ball(-7.9, .12, 34.2, .115, 'p#f2f2ee', 9, 6); keep(g, -9.8, 30.8, -1.6, 39.4)
    [board_(g, x, z, a, r, c) for x, z, a, c in ((6.0, 32.2, 80, '#c83a3a'), (9.8, 36.0, 40, '#24262a'), (4.0, 38.4, 120, '#e8c23a'))]; keep(g, 3.0, 31.2, 10.8, 39.4)
    pose(g, 12.6, 34.0, 250, r, woman=False, R=(.30, 1.12, .02), L=(.30, 1.08, .02)); pose(g, 12.9, 35.2, 262, r, woman=False); family(g, r, 12.0, 52.5, 262); pose(g, -12.6, 47.0, 95, r, woman=True, R=(.30, 1.10, .04), L=(.28, 1.06, .04)); pose(g, -12.9, 48.1, 85, r, woman=False)
    balloons(g, -6.6, 61.5, r); family(g, r, -5.0, 62.4, 250); keep(g, -7.6, 60.4, -3.6, 63.6); steps(g, r, 13)
def crew(g, r, x, z, a, rows=3, cols=3):
    """who dances to a loudspeaker: all in the one step"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    for i in range(rows):
        for j in range(cols):
            u, v = (j - (cols - 1) / 2) * 1.7 + (.4 if i % 2 else 0), -i * 1.6; X, Z = x + u * c + v * s, z - u * s + v * c
            pose(g, X, Z, a + r.uniform(-8, 8), r, top=('#17181a', '#f2f2ee', '#c8283a', '#3a3f4c')[int(r.integers(4))], legs=('#17181a', '#4a5a78', '#6a6a5a')[int(r.integers(3))], R=(.18, 1.62, .42), L=(.28, 1.02, .10), leg=(((.20, .48, .20), (.10, .05, .30)), ((.10, .46, .20), (-.14, .05, .30))), lean=10, tilt=-7)
def evening_(g, r):
    crew(g, r, -5.5, 41.0, LAKEWARD); loud(g, -8.6, 42.6, LAKEWARD); [pose(g, x, z, way(x, z, -5.5, 39.5) + r.uniform(-10, 10), r, R=(.26, 1.10, .04) if k else None, L=(.24, 1.06, .04) if k else None) for x, z, k in ((-10.4, 42.6, 1), (-10.6, 38.8, 0), (-10.4, 37.4, 0), (-.4, 41.8, 1), (.2, 40.4, 0), (.0, 38.8, 0), (-9.4, 45.4, 0), (-8.2, 46.2, 1), (-2.0, 46.0, 0), (-.8, 45.2, 0))]; keep(g, -12.0, 36.4, .8, 47.2)
    for i in range(9):
        with g.at(7.6, 0, 34.0 + i * 1.5): g.lathe([(.075, 0), (.012, .17)], 'p' + ('#e8602a', '#f0c83a')[i % 2], 7)
    for x, z, a in ((7.2, 47.0, 172), (8.1, 42.2, 190), (7.1, 37.6, 175)):                                # on skates, in and out of the cones
        pose(g, x, z, a, r, y=.09, top=('#3a8ad8', '#f2f2ee', '#e83a4a')[int(r.integers(3))], legs='#24262a', R=(.05, 1.12, .52), L=(.10, 1.10, .50), leg=(((.24, .50, .10), (.16, .05, .12)), ((.04, .46, .14), (-.26, .12, .22))), lean=16)
        with g.at(x, 0, z, ry=a - 90): [g.box(-.12 + f, .0, q * w - .02, .16 + f, .05, q * w + .02, 'p#d8dade') for q, f, w in ((1, .16, .12), (-1, -.26, .22))]
    keep(g, 6.0, 33.0, 9.2, 49.6); family(g, r, 12.2, 44.0, 262); pose(g, 12.6, 40.4, 262, r, woman=True); pose(g, 12.4, 39.3, 275, r, woman=False)
    # lights that fly: who sells them, three in the air
    pose(g, -7.0, 60.0, 30, r, woman=False, R=(.30, 1.62, .10)); g.box(-7.6, 0, 60.5, -7.0, .3, 60.9, 'p#3a6ab0', r=.03); [g.ball(-7.3 + .5 * math.sin(i * 2.4) * .5, .34, 60.7 + .3 * math.cos(i * 2.4) * .5, .035, 'p_neon' + ('#5aa8ff', '#ff6ad0', '#6aff9a')[i % 3], 5, 3) for i in range(8)]
    for x, y, z, c in ((-5.4, 6.2, 56.0, '#5aa8ff'), (1.6, 9.0, 50.0, '#ff6ad0'), (-1.2, 4.4, 62.0, '#6aff9a')): g.ball(x, y, z, .05, 'p_neon' + c, 6, 4); [g.quad((x, y, z), (x + .26 * math.cos(t), y + .03, z + .26 * math.sin(t)), (x + .26 * math.cos(t + .5), y + .03, z + .26 * math.sin(t + .5)), (x, y, z), 'p_neon' + c, two=True) for t in (0, 2.1, 4.2)]
    family(g, r, -4.6, 61.4, 230); keep(g, -8.4, 58.8, -3.2, 62.8); steps(g, r, 17)
def weekend(g, r):
    """the streets are closed: small electric cars for hire all over the square, whoever brought the children stands about"""
    P = [(-9.5, 38.0), (-3.0, 34.5), (4.0, 33.0), (9.6, 38.0), (-6.5, 45.0), (1.0, 41.0), (6.5, 45.5), (-11.0, 51.0), (-1.0, 51.5), (5.0, 54.0)]; COL = ('#d8283a', '#f0c83a', '#3a7ad8', '#e86aa8', '#4ab05a', '#f2f2ee', '#e8802a')
    def car(x, z, a, col, kid=True):
        with g.at(x, 0, z, ry=a): g.box(-.34, .12, -.60, .34, .42, .62, 'p' + col, r=.08); g.box(-.28, .42, -.52, .28, .60, -.34, 'p' + col, r=.05); g.box(-.27, .42, .20, .27, .52, .56, 'p' + col, r=.05); [ring_(g, (q * .34, .15, w), .11, .05, 'p#1c1d1f', 8) for q in (-1, 1) for w in (-.40, .40)]
        if kid: folk(g, x - .10 * math.sin(math.radians(a)), z - .10 * math.cos(math.radians(a)), a, r, y=-.18, child=True, sit=True, arm=(.30, 1.05, .10))
    for i, (x, z) in enumerate(P): a = r.uniform(0, 360); car(x, z, a, COL[i % 7]); i % 2 == 0 and pose(g, x + 1.3 * math.cos(math.radians(a)), z - 1.3 * math.sin(math.radians(a)), a + r.uniform(-30, 10), r, R=(.40, 1.0, .10) if i % 4 == 0 else None, lean=12 if i % 4 == 0 else 0)
    for i in range(6): car(-13.0 + (i % 2) * .2, 55.0 + i * 1.15, 96, COL[(i * 3) % 7], False)                 # the ones that wait to be hired, who hires them out on a low stool
    folk(g, -11.4, 58.0, 80, r, sit=True, arm=(.40, 1.12, 0)); g.box(-11.6, 0, 57.8, -11.2, .40, 58.2, 'p#c83a3a', r=.03); keep(g, -14.0, 54.0, -10.8, 62.0)
    ring_of(g, r, 9.4, 59.0, 5, 2.1); balloons(g, 10.6, 65.4, r); family(g, r, 9.0, 66.4, 60); keep(g, 7.6, 64.2, 12.0, 67.6); [keep(g, x - 1, z - 1, x + 1, z + 1) for x, z in P]
    family(g, r, -13.0, 42.0, 80); family(g, r, 12.6, 49.0, 262); pose(g, 12.8, 34.6, 250, r, R=(.30, 1.46, .04), L=(.30, 1.46, .04)); steps(g, r, 20)
ALL = dict(vuon_hoa_sang=(on_square(morning, 71), 3.), vuon_hoa_chieu=(on_square(afternoon, 72), 3.), vuon_hoa_toi=(on_square(evening_, 73), 3.), vuon_hoa_nghi=(on_square(weekend, 74), 3.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut, spp=80)
