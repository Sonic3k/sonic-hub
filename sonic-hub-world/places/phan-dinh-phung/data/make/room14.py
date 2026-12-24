"""Room 14 on the second floor, the class of 2005-2008's: its board on the east wall over a tiled platform, two windows on the north toward the school next door, dark boards underfoot (photographs of 8/3, 13/5 and 19/5/2008)"""
from sk import *; from nhaa import *; from smats import DK
Y = L2; a0, a1 = R14; RX0, RX1 = X0 + a0 * BAY + .15, X0 + (a1 + 1) * BAY - .15; RZ0, RZ1 = ZB, ZP - PT; RC = Y + 4.0
def shellr(k):
    W, D, H = RX1 - RX0, RZ1 - RZ0, RC - Y; lm = 26
    k.panel((RX0, Y, RZ1), (1, 0, 0), (0, 0, -1), W, D, 'plank', lm=lm); k.panel((RX0, RC, RZ0), (1, 0, 0), (0, 0, 1), W, D, 'roomup', lm=18)
    hd = 3.28                                                           # where the pale paint ends and the white begins
    def side(o, u, W, holes=()):
        k.panel((o[0], Y, o[2]), u, (0, 1, 0), W, hd, 'roomw', [(h[0], h[1], h[2], min(h[3], hd)) for h in holes], lm=lm); k.panel((o[0], Y + hd, o[2]), u, (0, 1, 0), W, H - hd, 'roomup', [(h[0], h[1] - hd, h[2], h[3] - hd) for h in holes if h[3] > hd], lm=lm)
    wn = [(ctr(i) - WW - RX0, Y2 - Y, ctr(i) + WW - RX0, Y2 + H2_ - Y) for i in R14]; side((RX0, 0, RZ0), (1, 0, 0), W, wn); side((RX1, 0, RZ1), (-1, 0, 0), W, [(RX1 - ctr(i) - .68, 0, RX1 - ctr(i) + .68, 3.06) for i in R14[::-1]]); side((RX0, 0, RZ1), (0, 0, -1), D); side((RX1, 0, RZ0), (0, 0, 1), D)
    # one beam across, three along
    xm = (RX0 + RX1) / 2; k.box(xm - .14, RC - .36, RZ0, xm + .14, RC, RZ1, 'roomup', skip='YzZ', lm=16)
    for z in (RZ0 + D * .25, RZ0 + D * .5, RZ0 + D * .75):
        for x0, x1 in ((RX0, xm - .14), (xm + .14, RX1)): k.box(x0, RC - .24, z - .09, x1, RC, z + .09, 'roomup', skip='YxX', lm=14)
    # the pilaster between the windows with its scroll; the plaster line over the board running down in scrolls at both ends
    k.box(xm - .17, Y, RZ0, xm + .17, RC - .36, RZ0 + .10, 'roomw', skip='zyY', lm=20); c = 'mt#e9e4c8'
    with k.at(xm, 0, RZ0 + .10): prism(k, [(0, RC - .95), (.05, RC - .93), (.07, RC - .70), (.16, RC - .50), (.20, RC - .37), (0, RC - .36)], -.13, .13, c); k.cyl((-.13, RC - .84, .07), (.13, RC - .84, .07), .055, c, n=12)
    with k.at(RX1, 0, 0, ry=-90):                                       # x runs south
        zA, zB, y = RZ0 + .62, RZ1 - .72, Y + 3.30; k.box(zA, y, 0, zB, y + .05, .035, c, skip='z', lm=0); k.box(zA + .02, y - .10, 0, zB - .02, y - .07, .02, c, skip='z', lm=0)
        for z, s in ((zA, 1), (zB, -1)):
            k.box(min(z, z + s * .05), Y + 2.55, 0, max(z, z + s * .05), y + .05, .035, c, skip='z', lm=0); q = [(z + s * (.10 + .075 * math.cos(t) * (1 - .10 * t)), Y + 2.50 + .075 * math.sin(t) * (1 - .10 * t), .025) for t in np.linspace(math.pi, math.pi * 3.4, 16)]; k.tube(q, .018, c, n=5)
    # dark skirting worn by brooms
    for p, q, n in (((RX0, RZ0), (RX1, RZ0), 1), ((RX0, RZ1), (RX0, RZ0), 1)): pass
def seat(k, x, z, rng):
    """a table for two and its bench, looking east: varnished boards on grey steel"""
    top = 'pine#ecc892'; st = 'me#7f858a'; 
    with k.at(x + rng.normal(0, .02), Y, z + rng.normal(0, .02), ry=rng.normal(0, 1.2)):
        k.box(-.20, .725, -.60, .20, .755, .60, top, r=.006, lm=26, grain='z'); k.box(-.18, .55, -.56, .14, .565, .56, 'pine#c99a62', lm=0, grain='z'); k.box(-.02, .06, -.55, .02, .09, .55, st, lm=0)
        for s in (-.54, .54): k.box(-.17, .69, s - .02, .17, .725, s + .02, st, lm=0); k.box(-.02, .03, s - .02, .02, .69, s + .02, st, lm=0); k.box(-.19, 0, s - .02, .19, .03, s + .02, st, lm=0)
    with k.at(x - .52 + rng.normal(0, .03), Y, z + rng.normal(0, .02), ry=rng.normal(0, 1.6)):
        k.box(-.13, .425, -.60, .13, .452, .60, top, r=.006, lm=20, grain='z')
        for s in (-.50, .50): k.box(-.02, .03, s - .018, .02, .425, s + .018, st, lm=0); k.box(-.15, 0, s - .018, .15, .03, s + .018, st, lm=0)
    k.solid((x - .68, Y, z - .62), (x + .22, Y + .8, z + .62))
def furnish(k, full=True):
    r = np.random.default_rng(14); D = 1.52; px = RX1 - D; zA, zB = RZ0 + .02, RZ1 - 1.35; h = .30
    # the platform: white tiles, a low step in the corner by the door
    k.box(px, Y, zA, RX1, Y + h, zB, 'whitefl', skip='yX', lm=20); k.box(px + .1, Y, zB, px + 1.0, Y + h / 2, zB + .34, 'whitefl', skip='yz', lm=16)
    # the board in its frame of aluminium, chalk's ledge
    with k.at(RX1 - .012, 0, 0, ry=-90):
        z0, z1 = RZ0 + 1.32, RZ0 + 4.92; y0, y1 = Y + h + .82, Y + h + 2.02; k.box(z0, y0, -.01, z1, y1, .012, 'boardp', skip='zZ', lm=0); pic(k, z0, y0, z1, y1, 'board', .013, 40); frame(k, z0 - .03, y0 - .03, z1 + .03, y1 + .03, .035, .03, 'me#b4b8ba', .03); k.box(z0 + .2, y0 - .05, .02, z1 - .2, y0 - .03, .09, 'me#b4b8ba', lm=0); [k.box(z0 + .5 + q, y0 - .03, .04, z0 + .56 + q, y0 - .018, .052, 'mt#efece2', lm=0) for q in (0, .11, 1.3)]; k.box(z0 + 2.4, y0 - .03, .03, z0 + 2.58, y0 + .02, .08, 'mt#7a4a2c', lm=0)
    # the teacher's desk by the window, its chair
    with k.at(RX1 - .95, Y + h, RZ0 + 1.30, ry=-90): k.box(-.66, .74, -.32, .66, .775, .32, 'pine#e0aa6a', r=.005, lm=26, grain='x'); k.box(-.62, .10, .27, .62, .74, .285, 'pine#cf8f3e', lm=22, grain='x'); [k.box(q - .016, .10, -.28, q + .016, .74, .285, 'pine#cf8f3e', lm=0) for q in (-.61, .61)]; [k.box(q - .018, 0, z - .018, q + .018, .74, z + .018, 'me#aeb2b5', lm=0) for q in (-.62, .62) for z in (-.28, .28)]; k.solid((-.68, 0, -.34), (.68, .8, .34)); k.box(.18, .776, -.12, .46, .80, .10, 'mt#7d2f2c', lm=0); k.box(-.40, .776, -.05, -.12, .786, .16, 'pa#f0ede2', lm=0)
    with k.at(RX1 - .42, Y + h, RZ0 + 1.34, ry=-90): k.box(-.21, .43, -.2, .21, .455, .2, 'pine#d9a466', r=.005, lm=0); [k.box(q - .015, 0, z - .015, q + .015, .43 if z > 0 else .9, z + .015, 'me#8f9498', lm=0) for q in (-.19, .19) for z in (-.18, .18)]; k.box(-.2, .62, -.195, .2, .86, -.175, 'pine#d9a466', lm=0)
    # the class's tables: four files, six rows
    for z in (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06):
        for i in range(6):
            x = px - .98 - i * 1.02
            if x > RX0 + .72: seat(k, x, z, r)
    # what they left on them the last morning
    if full:
        for x, z, c in ((px - 1.05, RZ0 + .7, '2f3a4a'), (px - 3.05, RZ0 + 2.5, '3a3c34'), (px - 2.0, RZ0 + 4.4, '1f2024')): ell_bag(k, x, Y + .755, z, c)
        for i in range(16): x = px - .98 - int(r.integers(6)) * 1.02 + r.uniform(-.1, .1); z = (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06)[int(r.integers(4))] + r.uniform(-.45, .45); 
        for i in range(12):
            x = px - .98 - int(r.integers(5)) * 1.02 + r.uniform(-.08, .08); z = (RZ0 + .82, RZ0 + 2.56, RZ0 + 4.30, RZ0 + 6.06)[int(r.integers(4))] + r.uniform(-.42, .42)
            with k.at(x, Y + .756, z, ry=r.uniform(-30, 30)): k.box(-.10, 0, -.075, .10, .012 + .02 * r.random(), .075, 'pa#' + ('e9e6da', '6f9ac0', 'd98a8a', 'e6d28a', '9ac09a')[int(r.integers(5))], lm=0)
    # over them: green fans, tubes on the beams, the wall fan by the board, the loudspeaker, the switch box, the timetable
    fans(k); xm = (RX0 + RX1) / 2
    for x in (RX0 + 2.1, RX1 - 2.1):
        for z in (RZ0 + 1.75, RZ0 + 5.25): k.box(x - .62, RC - .275, z - .03, x + .62, RC - .235, z + .03, 'pl#e9e9e4', lm=0); k.cyl((x - .59, RC - .30, z), (x + .59, RC - .30, z), .016, 'tubeb', n=8, caps=False); k.lamp('tubeb', 2, (x - .59, RC - .31, z), (1.18, 0, 0), r=.019)
    with k.at(RX1 - .02, Y + 2.62, RZ0 + .98, ry=-90): k.box(-.05, -.12, 0, .05, .12, .06, 'pl#33383a', r=.01, lm=0); k.cyl((0, 0, .05), (0, .02, .20), .03, 'pl#33383a', n=8); [k.tube([(.21 * q * math.cos(t), .02 + .21 * q * math.sin(t), .27 + dz) for t in np.linspace(0, 2 * np.pi, 21)[:-1]], .005, 'me#5a6064', n=4, closed=True, caps=False) for q, dz in ((1, -.04), (.72, .02), (.4, .035), (1, -.075))]; [k.tube([(0, .02, .31), (.15 * math.cos(t), .02 + .15 * math.sin(t), .29), (.21 * math.cos(t), .02 + .21 * math.sin(t), .23)], .003, 'me#5a6064', n=3, caps=False) for t in np.linspace(0, 2 * np.pi, 17)[:-1]]; [k.net(np.array([[(r_ * math.cos(b + u * .8), .02 + r_ * math.sin(b + u * .8), .235 + .02 * u) for u in (-.5, 0, .5)] for r_ in (.03, .11, .18)]), 'pl#7f8a90', two=True, lm=0) for b in (0, 2.09, 4.19)]
    k.box(xm - .16, Y + 2.72, RZ0 + .101, xm + .16, Y + 3.02, RZ0 + .30, 'pl#1b1c1e', r=.01, lm=0); k.box(RX0 + .001, Y + 1.5, RZ0 + 4.6, RX0 + .06, Y + 2.0, RZ0 + 4.98, 'pl#d9d6ca', lm=0); k.box(RX0 + .001, Y + 1.45, RZ0 + 2.2, RX0 + .006, Y + 1.95, RZ0 + 2.56, 'pa#efeade', lm=0)
    with k.at(RX1 - .32, Y, RZ1 - .30): k.lathe([(1e-3, 0), (.13, 0), (.15, .30), (.155, .31), (.14, .30), (.12, .02), (1e-3, .02)], 'pl#2f6fb0', 16)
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
