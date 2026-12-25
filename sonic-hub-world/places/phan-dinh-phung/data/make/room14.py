"""Room 14 on the second floor, the class of 2005-2008's: its board on the east wall over a tiled platform, two windows on the north toward the school next door, dark boards underfoot (photographs of 8/3, 13/5 and 19/5/2008)"""
from sk import *; from nhaa import *; from smats import DK
Y = L2; a0, a1 = R14; RX0, RX1 = X0 + a0 * BAY + .15, X0 + (a1 + 1) * BAY - .15; RZ0, RZ1 = ZB, ZP - PT; RC = Y + 4.0
def shellr(k):
    W, D, H = RX1 - RX0, RZ1 - RZ0, RC - Y; lm = 26
    k.panel((RX0, Y, RZ1), (1, 0, 0), (0, 0, -1), W, D, 'plank', lm=lm, uv0=(.3, .05)); k.panel((RX0, RC, RZ0), (1, 0, 0), (0, 0, 1), W, D, 'roomup', lm=18)
    hd = 3.28                                                           # where the pale paint ends and the white begins
    def side(o, u, W, holes=()):
        k.panel((o[0], Y, o[2]), u, (0, 1, 0), W, hd, 'roomw', [(h[0], h[1], h[2], min(h[3], hd)) for h in holes], lm=lm); k.panel((o[0], Y + hd, o[2]), u, (0, 1, 0), W, H - hd, 'roomup', [(h[0], h[1] - hd, h[2], h[3] - hd) for h in holes if h[3] > hd], lm=lm)
    wn = [(ctr(i) - WW - RX0, Y2 - Y, ctr(i) + WW - RX0, Y2 + H2_ - Y) for i in R14]; side((RX0, 0, RZ0), (1, 0, 0), W, wn); side((RX1, 0, RZ1), (-1, 0, 0), W, [(RX1 - ctr(i) - DW, 0, RX1 - ctr(i) + DW, DH) for i in R14[::-1]]); side((RX0, 0, RZ1), (0, 0, -1), D); side((RX1, 0, RZ0), (0, 0, 1), D)
    # one beam across, three along
    xm = (RX0 + RX1) / 2; k.box(xm - .14, RC - .36, RZ0, xm + .14, RC, RZ1, 'roomup', skip='YzZ', lm=16)
    for z in (RZ0 + D * .25, RZ0 + D * .5, RZ0 + D * .75):
        for x0, x1 in ((RX0, xm - .14), (xm + .14, RX1)): k.box(x0, RC - .24, z - .09, x1, RC, z + .09, 'roomup', skip='YxX', lm=14)
    # the pilaster between the windows and its scroll under the beam
    k.box(xm - .17, Y, RZ0, xm + .17, RC - .36, RZ0 + .10, 'roomw', skip='zyY', lm=20); c = 'roomup#f3ecd0'
    with k.at(xm, 0, RZ0 + .10): prism(k, [(0, RC - .95), (.05, RC - .93), (.07, RC - .70), (.16, RC - .50), (.20, RC - .37), (0, RC - .36)], -.13, .13, c); k.cyl((-.13, RC - .84, .07), (.13, RC - .84, .07), .055, c, n=14)
    # and its fellow between the doors, a little shallower
    k.box(xm - .17, Y, RZ1 - .08, xm + .17, RC - .36, RZ1, 'roomw', skip='ZyY', lm=20)
    with k.at(xm, 0, RZ1 - .08, ry=180): prism(k, [(0, RC - .95), (.05, RC - .93), (.07, RC - .70), (.16, RC - .50), (.20, RC - .37), (0, RC - .36)], -.13, .13, c); k.cyl((-.13, RC - .84, .07), (.13, RC - .84, .07), .055, c, n=14)
    # the plaster moulding over the board: a double line that ends in a scroll at either hand and runs down from it to the platform
    c = 'roomw#f6f0cf'
    with k.at(RX1, 0, 0, ry=-90):                                       # x runs south
        zA, zB, y = RZ0 + .62, RZ1 - .72, Y + 3.24; prism(k, [(0, y - .10), (.025, y - .10), (.03, y - .05), (.05, y - .03), (.055, y + .03), (.03, y + .05), (0, y + .05)], zA + .06, zB - .06, c)
        for z, s in ((zA, 1), (zB, -1)):
            S = [(.10, 3.26), (.02, 3.25), (-.02, 3.18), (-.01, 3.08), (.05, 3.00), (.07, 2.92), (.03, 2.86), (-.02, 2.80)]; k.tube([(z + s * a, Y + b, .03) for a, b in S], [.030, .034, .036, .034, .034, .032, .030, .026], c, n=8)
            for (a, b, r) in ((.045, 3.13, .050), (-.005, 2.90, .042)): q = [(z + s * (a + r * math.cos(t) * (1 - .11 * t)), Y + b + r * math.sin(t) * (1 - .11 * t), .045) for t in np.linspace(0, 6.6, 18)]; k.tube(q, .011, c, n=5)
            k.box(min(z - s * .045, z), Y + .31, 0, max(z - s * .045, z), Y + 2.82, .03, c, skip='z', lm=0)
    # a rubbed line at the foot of the walls, grey from brooms
    g = 'roomw#a9a48e'; k.box(RX0, Y, RZ0, xm - .17, Y + .10, RZ0 + .006, g, skip='zyxX', lm=0); k.box(xm + .17, Y, RZ0, RX1, Y + .10, RZ0 + .006, g, skip='zyxX', lm=0); k.box(RX0, Y, RZ0, RX0 + .006, Y + .10, RZ1, g, skip='xyzZ', lm=0)
def seat(k, x, z, rng, back=False):
    """a table for two and its bench, looking east: pale boards gone at the corners, on dark steel; under the top a shelf between two bent ends"""
    st = 'me#59605e'; w = .60
    with k.at(x + rng.normal(0, .02), Y, z + rng.normal(0, .02), ry=rng.normal(0, 1.2)):
        k.box(-.215, .728, -w, .215, .752, w, 'pine#dcb988', r=.007, lm=0, skip='Y', grain='z'); f = rng.random() < .5; q = [(0, 0), (1, 0), (1, 1), (0, 1)]; q = q if f else [q[2], q[3], q[0], q[1]]; k.quad((-.211, .7522, -w + .004), (-.211, .7522, w - .004), (.211, .7522, w - .004), (.211, .7522, -w + .004), 'desk', q, 26)
        k.box(-.17, .548, -.55, .13, .560, .55, 'pine#ab8a5e', lm=0, grain='z'); k.box(.035, .075, -.55, .065, .115, .55, st, lm=0); k.box(.12, .56, -.55, .128, .64, .55, 'pine#ab8a5e', lm=0, grain='z')
        for s in (-.54, .54):
            k.box(.03, .02, s - .016, .07, .728, s + .016, st, lm=0); k.box(-.20, 0, s - .018, .21, .028, s + .018, st, lm=0); k.box(-.19, .700, s - .014, .19, .728, s + .014, st, lm=0); k.tube([(-.195, .712, s), (-.215, .670, s), (-.205, .610, s), (-.165, .560, s), (-.110, .544, s), (.03, .543, s)], .013, st, n=6)
    with k.at(x - .53 + rng.normal(0, .03), Y, z + rng.normal(0, .02), ry=rng.normal(0, 1.6)):
        b = 'pine#dba548'; k.box(-.125, .425, -w, .125, .450, w, b, r=.007, lm=18, grain='z'); k.box(-.012, .10, -.50, .012, .13, .50, st, lm=0)
        for s in (-.50, .50): k.box(-.018, .02, s - .015, .018, .425, s + .015, st, lm=0); k.box(-.15, 0, s - .017, .15, .026, s + .017, st, lm=0); k.box(-.11, .402, s - .013, .11, .426, s + .013, st, lm=0); back and k.tube([(-.11, .41, s), (-.15, .56, s), (-.185, .80, s)], .012, st, n=6)
        if back: k.quad((-.150, .60, -w), (-.150, .60, w), (-.176, .80, w), (-.176, .80, -w), b, lm=10, two=True)
    k.solid((x - .68, Y, z - .62), (x + .22, Y + .8, z + .62))
def furnish(k, full=True):
    r = np.random.default_rng(14); D = 1.52; px = RX1 - D; zA, zB = RZ0 + .02, RZ1 - 1.35; h = .30
    # the platform: white tiles, a low step in the corner by the door
    k.box(px, Y, zA, RX1, Y + h, zB, 'tile30', skip='yX', lm=20); k.box(px + .1, Y, zB, px + 1.0, Y + h / 2, zB + .34, 'tile30', skip='yz', lm=16)
    # the board in its frame of aluminium, chalk's ledge
    with k.at(RX1 - .012, 0, 0, ry=-90):
        z0, z1 = RZ0 + 1.32, RZ0 + 4.92; y0, y1 = Y + h + .82, Y + h + 2.02; k.box(z0, y0, -.01, z1, y1, .012, 'boardp', skip='zZ', lm=0); pic(k, z0, y0, z1, y1, 'board', .013, 40); frame(k, z0 - .03, y0 - .03, z1 + .03, y1 + .03, .035, .03, 'me#b4b8ba', .03); k.box(z0 + .2, y0 - .05, .02, z0 + 1.1, y0 - .03, .09, 'me#b4b8ba', lm=0); [k.box(z0 + .5 + q, y0 - .03, .04, z0 + .56 + q, y0 - .018, .052, 'mt#efece2', lm=0) for q in (0, .11, .3)]; k.box(z0 + .84, y0 - .03, .03, z0 + 1.00, y0 + .02, .08, 'mt#7a4a2c', lm=0)
    # the teacher's desk by the window: a panel of orange plywood in pale steel; its chair
    with k.at(RX1 - .95, Y + h, RZ0 + 1.30, ry=-90): k.box(-.66, .74, -.32, .66, .775, .32, 'pine#d99a58', r=.005, lm=26, grain='x'); k.box(-.60, .12, .27, .60, .74, .285, 'pine#c8712e', lm=22, grain='x'); [k.box(q - .008, .12, -.28, q + .008, .74, .27, 'pine#c8712e', lm=8, grain='y') for q in (-.60, .60)]; [k.box(q - .018, 0, z - .018, q + .018, .74, z + .018, 'me#b9c4c6', lm=0) for q in (-.62, .62) for z in (-.28, .28)]; [k.box(-.62, .10, z - .012, .62, .125, z + .012, 'me#b9c4c6', lm=0) for z in (-.28, .28)]; k.solid((-.68, 0, -.34), (.68, .8, .34)); k.box(.18, .776, -.12, .46, .80, .10, 'mt#7d2f2c', lm=0); k.box(-.40, .776, -.05, -.12, .786, .16, 'pa#f0ede2', lm=0)
    with k.at(RX1 - .42, Y + h, RZ0 + 1.34, ry=-90): k.box(-.21, .43, -.2, .21, .455, .2, 'pine#d9a466', r=.005, lm=0); [k.box(q - .015, 0, z - .015, q + .015, .43 if z > 0 else .9, z + .015, 'me#8f9498', lm=0) for q in (-.19, .19) for z in (-.18, .18)]; k.box(-.2, .62, -.195, .2, .86, -.175, 'pine#d9a466', lm=0)
    # the class's tables: four files, six rows; a few of the benches have a back
    for z in (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06):
        for i in range(6):
            x = px - .98 - i * 1.02
            if x > RX0 + .72: seat(k, x, z, r, (i * 5 + int(z * 7)) % 4 == 0)
    # what they left on them the last morning
    if full:
        for x, z, c in ((px - 1.05, RZ0 + .7, '2f3a4a'), (px - 3.05, RZ0 + 2.5, '3a3c34'), (px - 2.0, RZ0 + 4.4, '1f2024')): ell_bag(k, x, Y + .755, z, c)
        for i in range(16): x = px - .98 - int(r.integers(6)) * 1.02 + r.uniform(-.1, .1); z = (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06)[int(r.integers(4))] + r.uniform(-.45, .45); 
        for i in range(13):
            x = px - .98 - int(r.integers(5)) * 1.02 + r.uniform(-.06, .06); z = (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06)[int(r.integers(4))] + r.uniform(-.42, .42); t = .010 + .02 * r.random(); c = ('e9e6da', '6f9ac0', 'd98a8a', 'e6d28a', '9ac09a')[int(r.integers(5))]
            with k.at(x, Y + .754, z, ry=r.uniform(-30, 30)): k.box(-.10, .001, -.075, .10, t, .075, 'pa#efece2', lm=0); k.box(-.103, t, -.078, .103, t + .0015, .078, 'pa#' + c, lm=0); r.random() < .45 and k.cyl((-.06, t + .006, -.10), (.08, t + .006, -.085), .004, 'pl#' + ('2a4aa0', '1c1c1e', 'c8302a')[int(r.integers(3))], n=6)
        for x, z, c in ((px - 1.92, RZ0 + 2.95, 'c98a1c'), (px - 4.05, RZ0 + .55, '8fc2d8')):       # a bottle of tea, one of water
            with k.at(x, Y + .754, z): k.lathe([(1e-3, 0), (.030, .002), (.033, .02), (.033, .13), (.026, .165), (.013, .195), (.013, .205)], 'gl#' + c, 14); k.cyl((0, .205, 0), (0, .222, 0), .015, 'pl#e9e6dc', n=10)
    # over them: green fans, tubes on the ceiling, the wall fan by the board, the loudspeaker, the switch box, the papers by the door
    fans(k); xm = (RX0 + RX1) / 2
    for x in (RX0 + 2.1, RX1 - 2.1):
        for z in (RZ0 + 1.75, RZ0 + 5.25): k.box(x - .62, RC - .275, z - .03, x + .62, RC - .235, z + .03, 'pl#e9e9e4', lm=0); k.cyl((x - .59, RC - .30, z), (x + .59, RC - .30, z), .016, 'tubeb', n=8, caps=False); k.lamp('tubeb', 2, (x - .59, RC - .31, z), (1.18, 0, 0), r=.019)
    with k.at(RX1 - .02, Y + 2.52, RZ0 + 1.02, ry=-90):                 # the black fan: its cage, its motor, the cord down the wall
        B = 'pl#202224'; k.box(-.05, -.16, 0, .05, .06, .05, B, r=.01, lm=0); k.tube([(0, -.05, .04), (0, .02, .12), (0, .03, .16)], .022, B, n=7); k.cyl((0, .03, .13), (0, .03, .23), .048, B, n=12); k.tube([(.03, -.16, .02), (.03, -.62, .02)], .003, B, n=3); G = 'me#4a4e50'
        [k.tube([(.215 * q * math.cos(t), .03 + .215 * q * math.sin(t), zz) for t in np.linspace(0, 2 * np.pi, 25)[:-1]], .0045, G, n=4, closed=True, caps=False) for q, zz in ((1, .27), (.62, .325), (.25, .335), (.62, .215))]; [k.tube([(.05 * math.cos(t), .03 + .05 * math.sin(t), .335), (.15 * math.cos(t), .03 + .15 * math.sin(t), .322), (.215 * math.cos(t), .03 + .215 * math.sin(t), .27), (.14 * math.cos(t), .03 + .14 * math.sin(t), .21), (.05 * math.cos(t), .03 + .05 * math.sin(t), .20)], .0024, G, n=3, caps=False) for t in np.linspace(0, 2 * np.pi, 25)[:-1]]
        [k.net(np.array([[(r_ * math.cos(b + u * .8), .03 + r_ * math.sin(b + u * .8), .265 + .02 * u) for u in (-.5, 0, .5)] for r_ in (.03, .11, .18)]), 'pl#2e3234', two=True, lm=0) for b in (0, 2.09, 4.19)]
    k.box(xm - .16, Y + 2.72, RZ0 + .101, xm + .16, Y + 3.02, RZ0 + .30, 'pl#1b1c1e', r=.01, lm=0); k.box(xm - .14, Y + 2.74, RZ0 + .30, xm + .14, Y + 3.0, RZ0 + .305, 'mt#2c2d2e', skip='z', lm=0); k.quad((RX0 + .003, Y + .98, RZ0 + 3.06), (RX0 + .003, Y + .98, RZ0 + 2.93), (RX0 + .003, Y + 1.11, RZ0 + 2.93), (RX0 + .003, Y + 1.11, RZ0 + 3.06), 'heart2', [(0, 0), (1, 0), (1, 1), (0, 1)], 60)      # the class's sign on the bare plaster at the back (the page shows it in the spring of 2008 only)
    with k.at(xm, 0, RZ1 - .08, ry=180): k.box(-.16, Y + 2.72, 0, .16, Y + 3.02, .20, 'pl#1b1c1e', r=.01, lm=0); k.box(-.14, Y + 2.74, .20, .14, Y + 3.0, .205, 'mt#2c2d2e', skip='z', lm=0); k.tube([(.10, Y + 2.72, .012), (.11, Y + 1.9, .010), (.10, Y + 1.0, .010), (.10, Y + .10, .010)], .004, 'pl#c9c4b4', n=4)
    with k.at(ctr(R14[1]) - 1.42, 0, RZ1, ry=180): frame(k, -.235, Y + 1.36, .235, Y + 1.94, .032, .014, 'mt#b4b1a6', .014); k.box(-.205, Y + 1.39, .004, .205, Y + 1.91, .018, 'mt#d8d6cc', skip='zZ', lm=0); pic(k, -.205, Y + 1.39, .205, Y + 1.91, 'fusebox', .018, 40)      # the steel cupboard of the fuses, let into the wall between that pilaster and the nearer door
    # the corner by the door: a barrel of drinking water on a stand of bent steel, a red bucket before it, a basket of wire on the wall for the cups (10/5/2008, 07:48; 14/5/2008)
    w = 'me#b9bcbc'
    with k.at(RX1, 0, RZ1 - .78, ry=-90):
        for y, z in ((1.78, .012), (1.78, .11), (1.87, .012), (1.87, .11), (1.825, .11)): k.tube([(-.27, Y + y, z), (.27, Y + y, z)], .0032, w, n=4)
        for x in np.linspace(-.27, .27, 19): k.tube([(x, Y + 1.87, .11), (x, Y + 1.78, .11), (x, Y + 1.78, .012), (x, Y + 1.87, .012)], .0018, w, n=3)
    with k.at(RX1 - .27, Y, RZ1 - .80):
        ring = lambda r, y, t: k.tube([(r * math.cos(a), y, r * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 19)[:-1]], t, w, n=5, closed=True, caps=False); ring(.150, .70, .008); ring(.150, .60, .005); ring(.158, .16, .005)
        for a in (.5, 2.07, 3.64, 5.21): c_, s_ = math.cos(a), math.sin(a); k.tube([(.150 * c_, .70, .150 * s_), (.150 * c_, .45, .150 * s_), (.165 * c_, .12, .165 * s_), (.205 * c_, .008, .205 * s_)], .008, w, n=6)
        k.lathe([(1e-3, .705), (.125, .712), (.133, .75), (.133, .99), (.122, 1.035), (.05, 1.095), (.028, 1.12), (.028, 1.17), (1e-3, 1.172)], 'bottle', 18)
    with k.at(RX1 - .50, Y, RZ1 - .97):
        k.lathe([(1e-3, 0), (.10, 0), (.135, .27), (.142, .275), (.142, .285), (.128, .28), (.095, .02), (1e-3, .02)], 'pl#c42f2a', 16); k.tube([(-.136 * math.cos(a), .27 + .13 * math.sin(a), .03 * math.sin(a)) for a in np.linspace(0, np.pi, 11)], .005, 'pl#d9b23a', n=5)
def ell_bag(k, x, y, z, c):
    """a school bag thrown on a table"""
    m = 'cl#' + c; d = 'cl#' + ''.join('%02x' % int(int(c[q:q + 2], 16) * .62) for q in (0, 2, 4))
    with k.at(x, y, z, ry=24): k.box(-.15, 0, -.20, .13, .20, .20, m, r=.05, lm=0); k.box(-.19, .02, -.15, -.13, .13, .15, d, r=.025, lm=0); k.box(-.16, .185, -.02, .06, .205, .02, d, r=.006, lm=0); k.tube([(.10, .19, -.09), (.20, .16, -.10), (.24, .05, -.12), (.17, .01, -.10)], .013, d, n=5); k.tube([(.10, .19, .09), (.20, .15, .10), (.25, .04, .11), (.18, .01, .13)], .013, d, n=5)
def fans(k):
    for i, (x, z) in enumerate(((RX0 + 2.1, RZ0 + 3.5), (RX1 - 2.1, RZ0 + 3.5))):
        g = 'mt#7fb0a6'; y = RC - .24; k.cyl((x, y, z), (x, y - .34, z), .012, g, n=6, caps=False); k.lathe_ = None
        with k.at(x, 0, z): k.lathe([(1e-3, y - .52), (.07, y - .515), (.115, y - .47), (.115, y - .40), (.06, y - .36), (1e-3, y - .355)], g, 16)
        with k.moving(f'fan{i}', x, y - .44, z, kind='fan', axis='y', speed=0):
            for b in range(3):
                with k.at(x, y - .44, z, ry=120 * b + 17): k.net(np.array([[(r_, .012 * s * (1 if r_ > .2 else .3), s * w) for s in (-1, 1)] for r_, w in ((.10, .035), (.22, .06), (.66, .072), (.70, .05))])[:, ::-1], g, two=True, lm=0, thick=.006)
