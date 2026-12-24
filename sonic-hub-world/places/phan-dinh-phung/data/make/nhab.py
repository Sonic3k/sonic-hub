"""The other houses round the yard. B on the east (photographs of 2005 and 2008; the all-round picture of 2021), the old single-storey classrooms C on the south with the yellow wall beside them and the row along Cửa Bắc (photographs of 2005 to 2008), what was built in 2008-2009 in their place."""
import contextlib; from sk import *; from smats import DK, DK2; from nhaa import slope, pic, frame
# ── B ──
BL = (.30, 3.85, 7.56, 11.30)                                          # its floors, and the underside of its eaves
def baluster(k, x0, x1, y, h, mat='white'):
    k.box(x0, y, -.32, x1, y + .09, -.08, mat, lm=8); k.box(x0, y + h - .11, -.34, x1, y + h, -.06, mat, lm=8); n = max(2, int((x1 - x0) / .235)); w = (x1 - x0) / n
    for i in range(n): k.lathe_at = None; q = x0 + (i + .5) * w; vase(k, q, y + .09, -.20, h - .20, mat)
def vase(k, x, y, z, h, mat):
    with k.at(x, y, z): k.lathe([(.045, 0), (.045, .04), (.03, .07), (.062, h * .36), (.052, h * .5), (.026, h * .78), (.045, h * .92), (.045, h)], mat, 6)
def bays(k, n, w, floors=3, glazed=(), doors=(3, 4, 5), end=None, top4=False):
    """a front of n bays each w wide, from x 0 to the right; the walk behind it 2.1 m deep"""
    D = 2.1; W = n * w; P = .46; lv = BL; F = 4 if top4 else 3; H = []
    g = lambda i: (i + .5) * w
    H1 = [arch(g(i) - w / 2 + P, g(i) + w / 2 - P, BL[0] - .02, 2.78, 3.36, 10) for i in range(n)]
    H2 = [arch(g(i) - w / 2 + P * .82, g(i) + w / 2 - P * .82, 4.78, 6.55, 7.02, 8) for i in range(n)]; H3 = [arch(g(i) - w / 2 + P * .82, g(i) + w / 2 - P * .82, 8.50, 10.45, 10.92, 8) for i in range(n)]
    top = 15.25 if top4 else 11.42; H4 = [rect(g(i) - w / 2 + P * .7, 12.25, g(i) + w / 2 - P * .7, 14.35) for i in range(n)] if top4 else []
    wall(k, rect(0, 0, W, top), H1 + H2 + H3 + H4, 'cream', .34, None, 9, lmr=7); k.box(0, 3.66, 0, W, 3.78, .09, 'cream', skip='z', lm=6)
    for i in range(n):
        x = g(i); a, b = x - w / 2, x + w / 2
        band(k, arcpts(a + P - .02, b - P + .02, 2.80, 3.39, 10), .26, .03, 'brickr', side=1); k.box(x - .12, 3.28, 0, x + .12, 3.70, .12, 'white', skip='z', lm=0)
        l, r = a + P * .82, b - P * .82
        k.box(l, 3.92, 0, r, 4.66, .03, 'brickw', skip='z', lm=8); k.box(l - .03, 4.66, -.02, r + .03, 4.78, .10, 'white', skip='z', lm=0); k.box(l, 7.70, 0, r, 8.38, .03, 'brickw', skip='z', lm=8); k.box(l - .03, 8.38, -.02, r + .03, 8.50, .10, 'white', skip='z', lm=0); k.box(l, 7.54, 0, r, 7.66, .08, 'cream', skip='z', lm=0)
        if top4: k.box(l, 11.75, 0, r, 12.2, .03, 'brickw', skip='z', lm=6); k.box(a, 12.55, -.1, b, 12.60, -.05, 'white', lm=0); k.box(a, 12.35, -.1, b, 12.40, -.05, 'white', lm=0)
        for y0, y1, d in ((2.44, 2.54, .05), (2.54, 2.68, .09), (2.68, 2.78, .13), (.92, 1.02, .07)): k.box(max(0, a - P) if i else 0, y0, 0, a + P, y1, d, 'white', skip='z', lm=0); (i == n - 1 and k.box(b - P, y0, 0, b, y1, d, 'white', skip='z', lm=0))
        if i in doors: [k.box(a + P - .1, 0, -.02, b - P + .1, .30 - .1 * (j + 1), .32 * (j + 1), 'stept', skip='yz', lm=8) for j in range(2)]
        else: baluster(k, a + P, b - P, BL[0], .74); k.solid((a, 0, -.4), (b, 1.3, .1))
        k.solid((a - P if i else 0, 0, -.36), (a + P, 3, .1)); 
        if i in glazed:
            m = (r - l) / 4; [pic(k, l + j * m, 4.80, l + (j + 1) * m, 6.56, 'bwin', -.20, 0, True, ((0, 0), (1, 0), (1, .97), (0, .97))) for j in range(4)]; poly(k, arch(l, r, 6.55, 6.56, 7.02, 8), [], 'mt#1f2422', -.20, lm=0); [k.box(l + j * m - .025, 4.8, -.22, l + j * m + .025, 6.95 - .35 * abs(j - 2) / 2, -.16, 'mt#1c1615', lm=0) for j in range(5)]; k.box(l, 6.52, -.22, r, 6.60, -.16, 'mt#1c1615', lm=0)
    # behind the arches: floors, the inner wall with its doors and windows
    for f in range(F):
        y = (BL[0], BL[1], BL[2], 11.42)[f]; C = (3.70, 7.46, 11.28, 15.1)[f]; k.panel((0, y, -.0), (1, 0, 0), (0, 0, -1), W, D, 'whitefl' if f else 'patfl', lm=5); k.panel((0, C, -D), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=5); k.panel((0, y, -D), (1, 0, 0), (0, 1, 0), W, C - y, 'cream', lm=6)
        for i in range(n):
            x = g(i)
            with k.at(x, y, -D):
                if (i + f) % 2 == 0: frame(k, -.68, 0, .68, 2.55, .07, .05, DK2, .05, False); pic(k, -.61, 0, 0, 2.48, 'olddoor' if f else 'archdoor', .03, 0); pic(k, 0, 0, .61, 2.48, 'olddoor' if f else 'archdoor', .03, 0)
                else: frame(k, -.75, .9, .75, 2.45, .07, .05, DK2, .05); pic(k, -.68, .97, 0, 2.38, 'bwin', .03, 0); pic(k, 0, .97, .68, 2.38, 'bwin', .03, 0)
    k.solid((0, 0, -D - .3), (W, 3, -D))
    k.box(-.2, top, -.4, W + .2, top + .10, .85, 'ceilw', skip='z', lm=5); k.box(-.2, top - .05, .78, W + .2, top + .26, .90, 'cream', lm=5)
def B(k, new=False):
    with k.at(68.3, 0, 27.1, ry=-90): bays(k, 9, 3.333, glazed=(2, 3, 4, 5, 6), doors=(3, 4, 5), top4=new)
    with k.at(73.3, 0, 3.9, ry=-90): bays(k, 6, 3.53, doors=(2, 3))
    with k.at(73.3, 0, .1, ry=-90):                                    # the plain piece by the main building, its three pierced windows
        H = [rect(1.5, y, 2.3, y + 2.1) for y in (.75, 4.7, 8.4)]; wall(k, rect(0, 0, 3.8, 11.42), H, 'cream', .3, None, 8, lmr=6); [pic(k, 1.5, y, 2.3, y + 2.1, 'brickgrid', -.12, 0, True) for y in (.75, 4.7, 8.4)]; k.box(0, 11.42, -.4, 4, 11.52, .85, 'ceilw', skip='z', lm=5); k.box(0, 11.37, .78, 4, 11.68, .9, 'cream', lm=5); k.solid((0, 0, -.4), (3.8, 3, .1))
    T1 = 15.4 if new else 11.6
    k.quad((68.3, 0, 27.1), (73.3, 0, 27.1), (73.3, T1, 27.1), (68.3, T1, 27.1)[:3], 'cream', lm=5) if False else None
    with k.at(73.3, 0, 27.1, ry=180): poly(k, rect(0, 0, 5.0, T1), [], 'cream', 0, lm=6); [(frame(k, 2.0, y, 3.4, y + 1.9, .07, .06, DK2, .06), pic(k, 2.07, y + .07, 2.7, y + 1.83, 'bwin', .03, 0), pic(k, 2.7, y + .07, 3.33, y + 1.83, 'bwin', .03, 0)) for y in (1.0, 4.9, 8.6)]; k.solid((0, 0, -.3), (5, 3, .05))
    with k.at(76.2, 0, 57.1, ry=0): poly(k, rect(-7.9, 0, 0, T1), [], 'cream', 0, lm=5)
    # the bodies behind, their roofs
    k.box(70.4, 0, 27.1, 76.2, T1, 57.1, 'gflat', skip='yx', lm=3); k.box(75.4, 0, .1, 82.4, 11.6, 27.1, 'gflat', skip='yx', lm=3); m = 'roofsheet' if new else 'roofold'
    for x0, x1, z0, z1, y in ((67.4, 76.9, 26.3, 57.8, T1 + .15), (72.4, 83.2, -.2, 27.5, 11.68)):
        xm = (x0 + x1) / 2; yr = y + 1.55; q = 3.2; slope(k, [(x0, y, z0), (x0, y, z1), (xm, yr, z1 - q), (xm, yr, z0 + q)], m, 3); slope(k, [(x1, y, z1), (x1, y, z0), (xm, yr, z0 + q), (xm, yr, z1 - q)], m, 3); slope(k, [(x0, y, z1), (x1, y, z1), (xm, yr, z1 - q)], m, 3); slope(k, [(x1, y, z0), (x0, y, z0), (xm, yr, z0 + q)], m, 3)
# ── the old C: one storey, a walk behind flat arches ──
def Cold(k):
    n, w = 9, 3.78; W = n * w; D = 2.15; fl = .48
    with k.at(65.05, 0, 54.7, ry=180):                                 # (x runs west)
        H = [arch(i * w + .16, (i + 1) * w - .16, fl, 2.62, 3.16, 12) for i in range(n)]; wall(k, rect(0, fl, W, 3.42), H, 'yel', .32, 'yel', 10, lmr=8)
        for i in range(n): band(k, arcpts(i * w + .16, (i + 1) * w - .16, 2.62, 3.16, 12), .20, .012, 'white', side=1)
        k.panel((0, fl, .35), (1, 0, 0), (0, 0, -1), W, D + .35, 'drive', lm=8); k.panel((0, 3.34, -D), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=5); k.box(0, 0, 0, W, fl, .35, 'grey', skip='yz', lm=8); k.solid((0, 0, -D - .3), (W, 3, -D))
        with k.at(0, 0, -D):
            poly(k, rect(0, fl, W, 3.34), [], 'yel', 0, lm=9)
            for i in range(n):
                with k.at((i + .5) * w, fl, 0):
                    if i % 3 != 1: frame(k, -.62, 0, .62, 2.42, .06, .05, DK, .05, False); pic(k, -.56, 0, 0, 2.36, 'olddoor', .03, 0); pic(k, 0, 0, .56, 2.36, 'olddoor', .03, 0)
                    else: frame(k, -.95, .85, .95, 2.35, .06, .05, DK, .05); [pic(k, -.89 + j * .445, .91, -.89 + (j + 1) * .445, 2.29, 'dlouv#c9b48c', .03, 0) for j in range(4)]
        for i in range(n):
            a, b = i * w + .3, (i + 1) * w - .3
            if i % 3 != 1: [k.box(a + .3, 0, .35, b - .3, fl - .12 * (j + 1), .35 + .30 * (j + 1), 'stept', skip='yz', lm=8) for j in range(3)]
            else: k.box(a, 0, .35, b, .62, 1.05, 'grey', skip='yz', lm=8); k.box(a + .1, .55, .45, b - .1, .64, .95, 'earth', skip='y', lm=0); k.solid((a, 0, .3), (b, 1.2, 1.1))
            k.solid((i * w - .16, 0, -.34), (i * w + .16, 3, .02))
        # a heavy gutter, the old tiles over it
        k.box(-.4, 3.30, -.1, W + .4, 3.78, .62, 'oldyel', skip='z', lm=8); k.box(-.4, 3.78, -.1, W + .4, 3.82, .70, 'grey', lm=0)
        z0, z1, y0 = .66, -8.6, 3.80; zr = (z0 + z1) / 2; yr = y0 + (z0 - zr) * math.tan(math.radians(31)); slope(k, [(-.5, y0, z0), (W + .5, y0, z0), (W + .5, yr, zr), (-.5, yr, zr)], 'roofold', 7); slope(k, [(W + .5, y0, z1), (-.5, y0, z1), (-.5, yr, zr), (W + .5, yr, zr)], 'roofold', 4); k.tube([(-.5, yr + .03, zr), (W + .5, yr + .03, zr)], .12, 'mt#6d5f50', n=6)
        for x, s in ((0, -1), (W, 1)): poly_side(k, x, s, [(0, 0), (-8.2, 0), (-8.2, 3.6), (zr, yr - .15), (0, 3.6)], 'yel')
def poly_side(k, x, s, pts, mat, lm=6):
    """a gable: an outline in (z, y) at x, seen from the side s"""
    with k.at(x, 0, 0, ry=90 * s): poly(k, [((-z if s > 0 else z), y) for z, y in pts], [], mat, 0, lm=lm)
def vents(k, x, y, mat='xvent', n=3, s=.24, gap=.10, z=.02):
    w = n * s + (n - 1) * gap
    for i in range(n): a = x - w / 2 + i * (s + gap); k.box(a, y, z - .015, a + s, y + s, z - .01, 'dark', skip='xXyYz', lm=0); pic(k, a, y, a + s, y + s, mat, z, 0)
def southwall(k, tiles=True, rubble=False):
    """the yellow wall from the old classrooms to the sheds: panels between shallow piers, vents by threes; a tiled roof showing over it until it was pulled down"""
    x0, x1 = 31.0, 12.6; W = x0 - x1
    with k.at(x0, 0, 55.2, ry=180):
        poly(k, rect(0, 0, W, 2.72), [], 'oldyel', 0, lm=10); k.box(0, 2.72, -.25, W, 2.80, .05, 'grey', lm=4); poly(k, rect(0, 0, W, 2.72), [], 'oldyel', -.22, True, 4)
        for i in range(6): x = i * W / 5; k.box(max(0, x - .17), 0, 0, min(W, x + .17), 2.72, .10, 'oldyel', skip='z', lm=6)
        for i in range(5): vents(k, (i + .5) * W / 5, 1.86)
        k.solid((-.2, 0, -.3), (W, 2.8, .12))
        if tiles: slope(k, [(-.2, 3.02, -.7), (W + 2, 3.02, -.7), (W + 2, 5.35, -4.6), (-.2, 5.35, -4.6)], 'roofold', 6); k.box(-.2, 2.4, -.9, W + 2, 3.0, -.8, 'mt#4d4238', skip='z', lm=0); [vents(k, x, 2.55, n=4, s=.2, z=-.78) for x in np.arange(2, W, 4.6)]
        if rubble: heap(k, 1.0, W - 2, -5.6, -.9, 1.25, 520, 3)
def heap(k, x0, x1, z0, z1, h, n, seed, mats=('mt#b0664e', 'mt#c08a72', 'mt#a39a8c', 'mt#cdbfa8', 'mt#8d5240')):
    """broken bricks and plaster in a long heap"""
    r = np.random.default_rng(seed); f = lambda x, z: h * max(0, 1 - ((z - (z0 + z1) / 2) / ((z1 - z0) / 2)) ** 2) * min(1, (x - x0) * .6, (x1 - x) * .6) * (.75 + .3 * math.sin(x * 1.7 + seed) * math.sin(x * .6)); nx, nz = max(8, int((x1 - x0) * 1.6)), 8; X, Z = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(z1, z0, nz + 1)); Y = np.vectorize(f)(X, Z); k.net(np.stack([X, Y + .01, Z], 2), 'earth#a87a62', lm=5)
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1); y = f(x, z); s = r.uniform(.05, .16)
        with k.at(x, y, z, ry=r.uniform(0, 360), rx=r.uniform(-40, 40), rz=r.uniform(-40, 40)): k.box(-s, -s * .35, -s * .5, s, s * .35, s * .5, mats[int(r.integers(len(mats)))], lm=0)
def shed(k, x0, z0, x1, z1, h, mat, roof, pitch=27, facing='E', lm=8, over=.55):
    """a long low house with a gable at each end, its ridge along z"""
    k.box(x0, 0, z0, x1, h, z1, mat, skip='yY', lm=lm); xm = (x0 + x1) / 2; yr = h + (x1 - x0) / 2 * math.tan(math.radians(pitch)); t = math.tan(math.radians(pitch)); a, b = x0 - over, x1 + over; y = h - over * t + .10
    slope(k, [(b, y, z1 + .3), (b, y, z0 - .3), (xm, yr + .10, z0 - .3), (xm, yr + .10, z1 + .3)], roof, lm); slope(k, [(a, y, z0 - .3), (a, y, z1 + .3), (xm, yr + .10, z1 + .3), (xm, yr + .10, z0 - .3)], roof, lm); k.tube([(xm, yr + .12, z0 - .3), (xm, yr + .12, z1 + .3)], .11, 'mt#7a5a4a', n=6); k.box(b - .06, y - .14, z0 - .3, b, y + .01, z1 + .3, 'mt#54402f', lm=0)
    for z, s in ((z0, -1), (z1, 1)):
        with k.at(0, 0, z, ry=0 if s > 0 else 180): poly(k, [(x0 * s, h), (x1 * s, h), (xm * s, yr)] if s > 0 else [(-x1, h), (-x0, h), (-xm, yr)], [], mat, 0, lm=lm)
    k.solid((x0, 0, z0), (x1, h, z1))
def shutter(k, x0, x1, y0, y1, mat='roofgreen'):
    pic(k, x0, y0, x1, y1, mat, .05, 0, uv=((0, 0), ((x1 - x0), 0), ((x1 - x0), y1 - y0), (0, y1 - y0))); frame(k, x0 - .05, y0, x1 + .05, y1 + .05, .06, .05, 'mt#37463c', .07, False)
def row(k):
    """the row along Cửa Bắc: the newer half to the north, the mossy one to the south with its slipping tiles; stalls in it"""
    shed(k, -5.2, 4.6, 2.2, 21.6, 3.25, 'yel', 'roofred#e9cdbf'); shed(k, -6.4, 21.9, -.3, 41.6, 3.05, 'oldyel', 'roofold#d5cbb8')
    with k.at(2.2, 0, 21.6, ry=90):                                    # facing the yard; x runs north
        for x0, x1, y1, t in ((.8, 2.6, 2.2, 'g'), (4.2, 5.3, 2.15, 'd'), (6.2, 7.3, 2.15, 'd'), (9.6, 12.4, 2.3, 'o'), (13.6, 15.6, 2.2, 'g')):
            if t == 'g': shutter(k, x0, x1, .05, y1)
            elif t == 'd': frame(k, x0, 0, x1, y1, .06, .05, 'mt#3f6b58', .05, False); [pic(k, a, .02, a + (x1 - x0) / 2 - .05, y1 - .06, 'olddoor#7fae98', .03, 0) for a in (x0 + .05, (x0 + x1) / 2)]
            else: k.box(x0, .02, -.02, x1, y1, .015, 'mt#2a221c', skip='zxXyY', lm=0)
        for x in (3.4, 8.4, 13.0): vents(k, x, 2.62, n=4, s=.26)
        k.box(1.2, 2.35, .04, 3.3, 2.92, .10, 'mt#2c5ea8', skip='zZ', lm=0); pic(k, 1.2, 2.35, 3.3, 2.92, 'signvpp', .101, 0); canteen(k, 9.2, 12.8)
    with k.at(-.3, 0, 41.6, ry=90):
        for x0, x1, t in ((1.0, 3.6, 'w'), (6.4, 9.4, 'g'), (11.2, 12.4, 'd'), (14.8, 17.4, 'n')):
            if t == 'g': shutter(k, x0, x1, .05, 2.25)
            elif t == 'w': shutter(k, x0, x1, .05, 2.35, 'tin#dfe0da')
            elif t == 'n': frame(k, x0, 1.0, x1, 2.2, .06, .05, 'mt#2a2320', .05); k.box(x0 + .05, 1.05, 0, x1 - .05, 2.15, .02, 'mt#1c1a18', skip='zxXyY', lm=0); [k.box(x0 + .05 + i * .16, 1.05, .02, x0 + .065 + i * .16, 2.15, .035, 'mt#6f6a5a', lm=0) for i in range(16)]
            else: frame(k, x0, 0, x1, 2.2, .06, .05, 'mt#3f6b58', .05, False); [pic(k, a, .02, a + .54, 2.14, 'olddoor#7fae98', .03, 0) for a in (x0 + .05, x0 + .6)]
        for x in (4.8, 10.2, 13.6): vents(k, x, 2.45, n=4, s=.26)
        k.box(11.45, 2.28, .04, 12.25, 2.56, .07, 'mt#d8d4c8', skip='zZ', lm=0); pic(k, 11.45, 2.28, 12.25, 2.56, 'signtc', .071, 0); r = np.random.default_rng(9)
        for i in range(34): x = r.uniform(.6, 6.2); u = r.uniform(.1, .95); w = r.uniform(.3, .55); y0, z0, t = 3.05 - .55 * .51 + .10, .55, math.tan(math.radians(27)); z = z0 - u * 3.4; k.quad((x, y0 + (z0 - z) * t + .05 + r.uniform(0, .05), z + .28), (x + w, y0 + (z0 - z) * t + .05 + r.uniform(-.02, .07), z + .28), (x + w + r.uniform(-.1, .1), y0 + (z0 - z + .55) * t + .02, z - .27), (x + r.uniform(-.1, .1), y0 + (z0 - z + .55) * t + .02, z - .27), 'mt#5d5347', lm=0)      # boards and loose tiles where the roof gave way
def canteen(k, x0, x1):
    """the stall: a striped awning, a glass case of buns and sweets, a red ice box"""
    w = x1 - x0; n = 12
    for i in range(n): a = x0 + i * w / n; k.quad((a, 2.18, 1.75), (a + w / n, 2.18, 1.75), (a + w / n, 2.72, .04), (a, 2.72, .04), 'stripe1' if i % 2 else 'stripe2', lm=0, two=True); k.quad((a, 1.98, 1.76), (a + w / n, 1.98, 1.76), (a + w / n, 2.18, 1.75), (a, 2.18, 1.75), 'stripe1' if i % 2 else 'stripe2', lm=0, two=True)
    for x in (x0 + .05, x1 - .05): k.cyl((x, 0, 1.7), (x, 2.18, 1.7), .02, 'me#b9babb', n=6, caps=False)
    a, b = x0 + .9, x1 - .4; k.box(a, 0, .95, b, .62, 1.45, 'me#c4c6c8', lm=0); [k.box(a, y, .97, b, y + .015, 1.43, 'me#c4c6c8', lm=0) for y in (.86, 1.10)]; k.box(a, 1.34, .95, b, 1.38, 1.45, 'me#c4c6c8', lm=0); [k.box(x - .012, .62, z - .012, x + .012, 1.34, z + .012, 'me#c4c6c8', lm=0) for x in (a, (a + b) / 2, b) for z in (.96, 1.44)]; r = np.random.default_rng(3)
    for y in (.64, .88, 1.12):
        for i in range(13): x = a + .06 + i * (b - a - .1) / 13; c = ('d8a24a', 'c8322c', 'e8d27a', '3f8a4f', 'e07a3a', 'd9cdb8')[int(r.integers(6))]; k.box(x, y, 1.05, x + .11, y + r.uniform(.07, .17), 1.36, 'pl#' + c, lm=0, r=.01)
    k.box(x0 + .25, 0, 1.0, x0 + .8, .78, 1.5, 'pl#c4201c', r=.02, lm=0); k.box(x0 + .27, .78, 1.02, x0 + .78, .84, 1.48, 'pl#e9e6e0', r=.01, lm=0); k.solid((x0, 0, .9), (x1, 1.4, 1.55))
    for i in range(5): k.box(x0 + .4 + i * .62, 2.40, .10, x0 + .8 + i * .62, 2.62, .13, 'pl#c4201c' if i % 2 == 0 else 'pl#ddd2bd', lm=0)
def gate(k, new=False):
    """the way in from Cửa Bắc: two piers, leaves of iron, and inside it the blue arched roof over the bicycles' queue"""
    x = -7.1; z0, z1 = 43.6, 48.8
    for z in (z0, z1): k.box(x - .35, 0, z - .35, x + .35, 3.3, z + .35, 'yel', lm=9); k.box(x - .45, 3.3, z - .45, x + .45, 3.46, z + .45, 'white', lm=0); k.box(x - .3, 3.46, z - .3, x + .3, 3.7, z + .3, 'yel', lm=0); k.solid((x - .4, 0, z - .4), (x + .4, 3, z + .4))
    gm = 'mt#2f5546' if new else 'mt#54605a'; k.box(x - .05, 3.0, z0 + .35, x + .05, 3.1, z1 - .35, gm, lm=0)
    for s, zz, an in ((1, z0 + .36, 97), (-1, z1 - .36, -97)):           # both leaves swung in
        with k.at(x + .02, 0, zz, ry=-90 * s + an):
            w = (z1 - z0) / 2 - .4; frame(k, 0, .12, w, 2.55, .05, .04, gm, .02); k.box(0, .9, -.02, w, .95, .02, gm, lm=0); k.box(0, .14, -.01, w, .9, .005, gm, lm=0); [k.box(q, .95, -.009, q + .02, 2.75, .009, gm, lm=0) for q in np.arange(.1, w, .13)]
    if new: k.box(x - .12, 3.25, z0 + .3, x - .04, 4.55, z1 - .3, 'mt#1f4f96', lm=0); pic_x(k, x - .121, 3.25, z0 + .3, 4.55, z1 - .3, 'signgate', -1); [flagp(k, x, 4.5, z0 + .5 + i * .84, c) for i, c in enumerate(('c8201c', 'e3b52a', '2f6fb0', 'c8201c', 'e3b52a', 'c8201c'))]
    else: k.box(x - .10, 3.1, z0 + .3, x + .02, 3.85, z1 - .3, 'mt#1f4f96', lm=0); pic_x(k, x - .101, 3.1, z0 + .3, 3.85, z1 - .3, 'signgate', -1)
def flagp(k, x, y, z, c):
    k.cyl((x, y, z), (x, y + 1.3, z), .012, 'mt#c9c4b8', n=5, caps=False); r = np.random.default_rng(int(z * 100)); k.sheet(lambda u, v: np.array([x - .02 + .10 * np.sin(v * 3 + u * 4) * u, y + 1.28 - .62 * v - .25 * u * (1 - v), z + .52 * u * (1 - v * .9)]), 4, 4, 'redflag' if c == 'c8201c' else 'cl#' + c, lm=0, two=c != 'c8201c')
def pic_x(k, x, y0, z0, y1, z1, mat, s, lm=0):
    """a picture on a face that looks along x (s: which way)"""
    if s < 0: k.quad((x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0), mat, [(0, 0), (1, 0), (1, 1), (0, 1)], lm)
    else: k.quad((x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1), mat, [(0, 0), (1, 0), (1, 1), (0, 1)], lm)
def canopy(k, x0=-5.6, x1=-1.6, z0=44.4, z1=48.6):
    """a low vault of blue sheet on pipes"""
    n = 10; a = np.linspace(-1, 1, n + 1); h = lambda t: 2.45 + .75 * (1 - t * t); P = [[(x, h(t), (z0 + z1) / 2 + t * (z1 - z0) / 2) for t in a] for x in np.linspace(x0, x1, 5)]; k.net(np.array(P), 'blue', two=True, lm=6)
    for x in np.linspace(x0 + .05, x1 - .05, 3): k.tube([(x, h(t) - .03, (z0 + z1) / 2 + t * (z1 - z0) / 2) for t in a], .022, 'mt#3a4650', n=5); [k.cyl((x, 0, z), (x, 2.45, z), .03, 'mt#3a4650', n=6, caps=False) for z in (z0, z1)]; [k.solid((x - .05, 0, z - .05), (x + .05, 2.4, z + .05)) for z in (z0, z1)]
def westwall(k, x=-7.1, spans=((-14.6, 4.4), (41.6, 43.3), (49.1, 58)), new=False):
    for a, b in spans: k.box(x - .12, 0, a, x + .12, 2.5, b, 'oldyel', skip='y', lm=8); k.box(x - .2, 2.5, a, x + .2, 2.6, b, 'grey', lm=0); k.solid((x - .15, 0, a), (x + .15, 2.6, b))
def southwest(k):
    """the sheds in the corner by the gate, their wide green doors"""
    with k.at(12.6, 0, 55.4, ry=180): poly(k, rect(0, 0, 13.4, 2.9), [], 'oldyel', 0, lm=8); shutter(k, 1.2, 4.4, .05, 2.3, 'roofgreen#5f7f70'); shutter(k, 5.6, 8.8, .05, 2.3, 'roofgreen#5f7f70'); shutter(k, 10.2, 12.2, .05, 2.3, 'tin#b9b7ac'); slope(k, [(-.3, 2.75, .6), (13.8, 2.75, .6), (13.8, 4.7, -3.2), (-.3, 4.7, -3.2)], 'roofold', 6); [vents(k, x, 2.5, n=4, s=.2) for x in (.6, 5.0, 9.5)]; k.solid((0, 0, -.4), (13.4, 3, .05))
    k.box(12.5, 0, 55.08, 12.64, 2.8, 55.46, 'oldyel', skip='y', lm=5)                                       # (where the sheds meet the yellow wall)
    k.box(-.8, 0, 55.4, -.6, 2.6, 62, 'oldyel', skip='y', lm=5); k.box(-7.1, 0, 57.9, -.6, 2.6, 58.1, 'oldyel', skip='y', lm=6); k.solid((-7.1, 0, 57.8), (-.6, 2.6, 58.2))
# ── 2008 and after ──
def hoarding(k):
    """corrugated sheets round the works, from B's corner across to the sheds (photographs of 12/5 and 20/11/2008)"""
    P = [(67.9, 50.8), (30.6, 50.8), (30.6, 54.9)]
    for (x0, z0), (x1, z1) in zip(P[:-1], P[1:]):
        L = math.hypot(x1 - x0, z1 - z0); n = int(L / 1.05)
        with k.at(x0, 0, z0, ry=math.degrees(math.atan2(-(z1 - z0), x1 - x0))):
            r = np.random.default_rng(int(L)); 
            for i in range(n): a = i * L / n; h = 2.75 + r.uniform(-.05, .05); d = .02 * (i % 2); k.quad((a, 0, d), (a + L / n + .03, 0, d), (a + L / n + .03, h, d), (a, h, d), 'hoard', lm=8, two=True)
            for i in range(0, n, 3): k.box(i * L / n, 0, -.09, i * L / n + .05, 2.7, -.03, 'mt#4d463c', lm=0)
            k.solid((0, 0, -.12), (L, 2.8, .06))
def works(k):
    """behind the sheets: brick heaps, the first columns of the new house, and by the gate the footings of the hall (seen from the second floor; from the air on 13/10/2008)"""
    heap(k, 33, 64, 57.5, 64.5, 1.5, 700, 8); r = np.random.default_rng(2)
    for i in range(9):
        for z in (52.6, 56.0, 63.5): x = 65.2 - i * 4.29; h = 3.9 if i < 5 else 1.2; k.box(x - .22, 0, z - .22, x + .22, h, z + .22, 'grey', lm=0); [k.cyl((x + a, h, z + b), (x + a, h + .9, z + b), .012, 'mt#7a4a34', n=4, caps=False) for a in (-.14, .14) for b in (-.14, .14)]
    k.box(65.6, 3.7, 52.2, 47.6, 3.95, 64.0, 'grey', lm=4); [k.cyl((x, 0, z), (x, 3.7, z), .04, 'mt#a5793f', n=5, caps=False) for x in np.arange(48.5, 65, 1.5) for z in (54.2, 58.4, 61.5)]
    for x in (-2.4, 3.6, 9.6, 15.2): k.box(x - .3, 0, 60, x + .3, .45, 91.5, 'grey', skip='y', lm=3)
    for z in (60, 68, 76, 84, 91.2): k.box(-2.6, 0, z, 15.4, .45, z + .5, 'grey', skip='y', lm=3)
def Cnew(k):
    """four storeys on open arches, seven bays and a wing (laid straight out of the picture of 3/6/2021)"""
    w = 4.29; n = 8; W = n * w; LV = (.12, 3.95, 8.10, 12.20); D = 2.4; Yt = 16.2
    def block(n, W, D, wing=False):
        P = .48; H = [arch(i * w + P, (i + 1) * w - P, .0, 2.95, 3.55, 10) for i in range(n)]; U = []
        for i in range(n): x = (i + .5) * w; U += [rect(x - 1.16, 5.22, x + 1.16, 7.38), rect(x - 1.16, 8.95, x + 1.16, 11.45), arch(x - 1.16, x + 1.16, 13.05, 15.0, 15.62, 8)]
        wall(k, rect(0, 0, W, 3.86), H, 'yel', .55, 'yel', 9, lmr=7); wall(k, rect(0, 3.86, W, Yt), U, 'yel', .32, 'yel', 9, lmr=7); k.box(0, 3.84, 0, W, 3.98, .28, 'yel', skip='z', lm=6)
        for i in range(n):
            x = (i + .5) * w; vents(k, x, 4.42, n=3, s=.42, gap=.36, z=.012); k.box(x - 1.16, 5.12, -.05, x + 1.16, 5.17, .02, 'white', lm=0)
            for y0 in (7.62, 11.70): k.box(x - 1.16, y0, 0, x + 1.16, y0 + .56, .02, 'brickw', skip='z', lm=6); k.box(x - 1.32, y0 + .60, 0, x + 1.32, y0 + .74, .16, 'yel', skip='z', lm=0); k.box(x - 1.16, y0 + .78, 0, x + 1.16, y0 + 1.30, .02, 'brickw', skip='z', lm=6)
            for y0, y1 in ((8.95, 9.38), (13.05, 13.48)): k.box(x - 1.16, y1, -.14, x + 1.16, y1 + .05, -.08, 'white', lm=0); [k.box(x - 1.16 + j * .116, y0, -.13, x - 1.14 + j * .116, y1, -.10, 'white', skip='yY', lm=0) for j in range(21)]
            band(k, arcpts(x - 1.17, x + 1.17, 15.0, 15.64, 8), .20, .05, 'white', side=1)
        for i in range(n + 1):
            x = i * w; a, b = max(0, x - .42), min(W, x + .42); k.box(a, 3.98, 0, b, 13.2, .14, 'yel', skip='z', lm=6); k.box(a - .05, 13.2, 0, b + .05, 13.34, .20, 'yel', skip='z', lm=0); p0, p1 = max(0, x - P), min(W, x + P)
            for y0, y1, d in ((0, .42, .16), (.42, .54, .20), (.90, 1.10, .10), (2.75, 2.95, .12)): k.box(p0 - (.0 if x <= 0 else .06), y0, 0, p1 + (0 if x >= W else .06), y1, d, 'yel' if y0 != .42 else 'mt#c9702e', skip='z', lm=0)
            for q in (-.17, .17):
                if 0 < x + q < W: prism(k, [(0, 14.7), (.18, 14.66), (.24, 15.3), (.55, 15.95), (.55, Yt), (0, Yt)], x + q - .08, x + q + .08, 'mt#5d2722')
            k.solid((p0, 0, -.55), (p1, 3, .15))
        for f in range(4):
            y, C = LV[f], (3.8, 7.95, 12.05, 16.1)[f]; k.panel((0, y, 0), (1, 0, 0), (0, 0, -1), W, D if f else D, 'whitefl', lm=5); k.panel((0, C, -D), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=4)
            if f:
                k.panel((0, y, -D), (1, 0, 0), (0, 1, 0), W, C - y, 'yel', lm=5)
                for i in range(n):
                    with k.at((i + .5) * w, y, -D): frame(k, -1.1, .9, .2, 2.4, .06, .05, DK2, .05); pic(k, -1.04, .96, -.45, 2.34, 'bwin', .03, 0); pic(k, -.45, .96, .14, 2.34, 'bwin', .03, 0); frame(k, .45, 0, 1.35, 2.3, .06, .05, DK2, .05, False); pic(k, .5, 0, 1.3, 2.25, 'olddoor', .03, 0)
        k.box(-.6, Yt, -.4, W + .6, Yt + .10, .95, 'ceilw', skip='z', lm=4); k.box(-.6, Yt - .05, .88, W + .6, Yt + .34, 1.0, 'yel', lm=4)
    with k.at(63.72, 0, 55.06, ry=180): block(n, W, D)                  # (x runs west)
    with k.at(68.2, 0, 50.53, ry=180): block(1, 4.48, D)
    with k.at(63.72, 0, 50.53, ry=-90): poly(k, rect(0, 0, 4.53, Yt), [arch(.55, 4.0, 0, 2.95, 3.55, 8), rect(.7, 5.22, 3.8, 7.38), rect(.7, 8.95, 3.8, 11.45), arch(.7, 3.8, 13.05, 15.0, 15.62, 8)], 'yel', 0, lm=7)
    # open to the south yard on the ground; closed above
    x1, x0 = 63.72 + 4.48, 63.72 - W; k.panel((x0, .12, 57.4), (1, 0, 0), (0, 0, -1), x1 - x0, .01, 'whitefl', lm=2); k.panel((x0, .12, 65.6), (1, 0, 0), (0, 0, -1), x1 - x0, 8.2, 'whitefl', lm=4); k.panel((x0, 3.8, 57.4), (1, 0, 0), (0, 0, 1), x1 - x0, 8.2, 'ceilw', lm=3)
    with k.at(x0, 0, 65.6): U = [rect((i + .5) * w - 1.2, y, (i + .5) * w + 1.2, y + 1.7) for i in range(n) for y in (5.0, 9.1, 13.2)]; wall(k, rect(0, 3.8, W + 4.48, Yt), [], 'yel', .2, None, 5); [(pic(k, (i + .5) * w - 1.2 + j * .8, y, (i + .5) * w - 1.2 + (j + 1) * .8, y + 1.7, 'bwin', .02, 0)) for i in range(n + 1) for y in (5.0, 9.1, 13.2) for j in range(3)]
    for i in range(n + 2): x = min(x1 - .3, x0 + i * w); [k.box(x - .3, 0, z - .3, x + .3, 3.8, z + .3, 'yel', lm=5) for z in (60.5, 65.2)]; [k.solid((x - .3, 0, z - .3), (x + .3, 3, z + .3)) for z in (60.5, 65.2)]
    for x, s in ((x0, -1), (x1, 1)):
        with k.at(x, 0, 0, ry=90 * s): poly(k, [(-65.6, 3.8), (-55.06, 3.8), (-55.06, Yt), (-65.6, Yt)] if s > 0 else [(55.06, 3.8), (65.6, 3.8), (65.6, Yt), (55.06, Yt)], [], 'yel', 0, lm=5)
    y = Yt + .36; a, b, c, d = x0 - 1, x1 + .6, 54.0, 66.6; zr = (c + d) / 2; yr = y + 3.1; q = 5.; slope(k, [(b, y, c), (a, y, c), (a + q, yr, zr), (b - q, yr, zr)], 'roofred', 4); slope(k, [(a, y, d), (b, y, d), (b - q, yr, zr), (a + q, yr, zr)], 'roofred', 4); slope(k, [(a, y, c), (a, y, d), (a + q, yr, zr)], 'roofred', 4); slope(k, [(b, y, d), (b, y, c), (b - q, yr, zr)], 'roofred', 4); slope(k, [(68.8, y, 49.6), (63.2, y, 49.6), (63.2, y + 1.6, 54.2), (68.8, y + 1.6, 54.2)], 'roofred', 4)
@contextlib.contextmanager
def full(k):
    """what stands right on a street keeps its small parts there too (sets_out.py: Far leaves them out)"""
    if not hasattr(k, 'drop'): yield; return
    was = k.drop, k.least, k.thin; k.drop = k.drop - {'mt', 'white', 'grey'}; k.least, k.thin = .05, .008; yield; k.drop, k.least, k.thin = was
def hall(k):
    """the sports hall by the gate: cream walls, ochre arches round fan windows under a wine-red band, white brackets under flat eaves, a low annex along Cửa Bắc (street pictures of January 2017; from the air its roof is there on 5/12/2009)"""
    x0, x1, z0, z1, h, Y = -2.7, 15.4, 60., 91., 8.95, 6.0; ALONG, ACROSS = [67.2 + 5.03 * i for i in range(5)], [1.32, 6.35, 11.38]
    def side(a, b, C, low):
        poly(k, rect(a, 0, b, h - .3), [], 'cream', 0, lm=7); poly(k, rect(a, Y, b, h - .4), [], 'mt#5a2a30', .02, lm=5)
        for q in C:
            arc = lambda r, n=17: [(q + r * math.cos(t), Y + r * math.sin(t)) for t in np.linspace(0, math.pi, n)]; disc = lambda r, n=20: [(q + r * math.cos(t), Y + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]
            poly(k, arc(1.95), [], 'yel', .05, lm=0); poly(k, arc(1.42), [], 'mt#2b3a3c', .07, lm=0); poly(k, disc(.74), [], 'yel', .09, lm=0); poly(k, disc(.64), [], 'cream', .10, lm=0)
            [k.tube([(q + r * math.cos(t), Y + r * math.sin(t), .085) for r in (.72, 1.43)], .022, 'mt#d8d2bf', n=4, caps=False) for t in np.radians((22.5, 45, 67.5, 90, 112.5, 135, 157.5))]
        for q in [C[0] - 2.515 + 5.03 * i for i in range(len(C) + 1)]:       # between the arches a slim pier with its square, over it the bracket
            k.box(q - .14, 3.72, 0, q + .14, Y - .5, .07, 'cream', skip='zyY', lm=0); k.box(q - .34, Y - .5, 0, q + .34, Y - .02, .13, 'yel', skip='z', lm=0); k.box(q - .13, Y - .39, .13, q + .13, Y - .13, .155, 'white', skip='z', lm=0); k.box(q - .045, h - 1.55, .02, q + .045, h - .4, .10, 'white', skip='z', lm=0); k.box(q - .045, h - .52, .02, q + .045, h - .4, .86, 'white', skip='z', lm=0)
        k.box(a, 3.55, 0, b, 3.72, .10, 'yel', skip='z', lm=5); k.box(a - .95, h - .4, -.3, b + .95, h, .95, 'cream', lm=5)
        for q, y0, y1, w in low: frame(k, q - w, y0, q + w, y1, .07, .06, 'mt#4a5a50', .06); [pic(k, q - w + .06 + i * (2 * w - .12) / 3, y0 + .06, q - w + .06 + (i + 1) * (2 * w - .12) / 3, y1 - .06, 'bwin', .03, 0) for i in range(3)]
    with full(k):
        with k.at(x0, 0, 0, ry=-90): side(z0, z1, ALONG, [(62.2, 1.4, 3.4, 1.0), (88.6, 1.0, 2.9, .9)])
        with k.at(x1, 0, 0, ry=90): side(-z1, -z0, [-z for z in ALONG[::-1]], [(-z, 1.0, 2.9, .9) for z in [62.2] + ALONG])
        with k.at(0, 0, z1): side(x0, x1, ACROSS, [(q, 1.0, 2.9, .9) for q in (ACROSS[0], ACROSS[2])]); frame(k, 5.35, 0, 7.35, 2.6, .07, .05, 'mt#3f6b58', .05, False); pic(k, 5.42, 0, 6.35, 2.53, 'olddoor#7fae98', .03, 0); pic(k, 6.35, 0, 7.28, 2.53, 'olddoor#7fae98', .03, 0)
        with k.at(0, 0, z0, ry=180): side(-x1, -x0, [-q for q in ACROSS[::-1]], [])
        k.box(-4.9, 0, 64.5, x0, 3.7, 85.5, 'cream', skip='yYX', lm=6); k.box(-5.45, 3.7, 64.0, x0, 4.12, 86., 'cream', skip='X', lm=5)
        with k.at(-4.9, 0, 0, ry=-90):
            for z in np.arange(66.2, 85, 2.36): frame(k, z - .45, 1.9, z + .45, 3.05, .05, .05, 'mt#4a5a50', .05); pic(k, z - .41, 1.94, z, 3.01, 'bwin', .03, 0); pic(k, z, 1.94, z + .41, 3.01, 'bwin', .03, 0)
    a, b, c, d, y = x0 - .95, x1 + .95, z0 - .95, z1 + .95, h; xm = (a + b) / 2; yr = y + 2.4; q = 6; slope(k, [(b, y, d), (b, y, c), (xm, yr, c + q), (xm, yr, d - q)], 'tin#a3493b', 4); slope(k, [(a, y, c), (a, y, d), (xm, yr, d - q), (xm, yr, c + q)], 'tin#a3493b', 4); slope(k, [(b, y, c), (a, y, c), (xm, yr, c + q)], 'tin#a3493b', 4); slope(k, [(a, y, d), (b, y, d), (xm, yr, d - q)], 'tin#a3493b', 4); k.solid((-4.9, 0, z0), (x1, 5, z1))
# ── the walls on the streets ──
WEST = [(-7.2, 58.0), (-7.2, 61.6), (-7.8, 67.6), (-9.5, 78.4), (-11.5, 90.7), (-12.9, 99.4), (-13.8, 106.6), (-13.7, 110.6), (-12.4, 112.1)]; SOUTHW, SOUTHE = [(-12.4, 112.1), (.8, 111.6), (8., 110.5), (49.6, 110.5)], [(61.3, 110.6), (76.4, 110.7)]
def fence(k, path, h0, h1, gap, sheet=-1e9):
    """a cement foot, a band of ochre panels between little posts, iron bars between tall ones; its outside to the left of nobody's way: away from the yard. sheet: up to there (z) green tin stands behind the bars"""
    for m, ((xa, za), (xb, zb)) in enumerate(zip(path[:-1], path[1:])):
        L = math.hypot(xb - xa, zb - za); n = max(1, round(L / gap)); w = L / n
        with k.at(xa, 0, za, ry=math.degrees(math.atan2(-(zb - za), xb - xa))):
            k.box(0, 0, -.12, L, h0, .12, 'footing', skip='xXy', lm=4); k.box(0, h0, -.06, L, h1, .06, 'oldyel#e2cda0', skip='xXyY', lm=4); k.box(-.02, h1, -.13, L + .02, h1 + .08, .13, 'grey', skip='xX', lm=3)
            for i in range(n + (m == len(path) - 2)): k.box(i * w - .15, 0, -.17, i * w + .15, 2.74, .17, 'cream#d8ccb0', skip='y', lm=4)
            for i in range(n):
                x = i * w
                for j in range(1, 5): q = x + .15 + (w - .3) * j / 5; k.box(q - .05, h0, .06, q + .05, h1, .115, 'grey', skip='yYz', lm=0); k.box(q - .05, h0, -.115, q + .05, h1, -.06, 'grey', skip='yYZ', lm=0)
                for q in np.arange(x + .25, x + w - .2, .135): k.quad((q - .009, h1 + .08, 0), (q + .009, h1 + .08, 0), (q + .009, 2.42, 0), (q - .009, 2.42, 0), 'dark', lm=0, two=True)
                for y in (h1 + .18, 2.28): k.box(x + .15, y, -.012, x + w - .15, y + .028, .012, 'dark', skip='xX', lm=0)
                if za + (zb - za) * (i + .5) / n < sheet: k.quad((x + .15, h1 + .08, -.03), (x + w - .15, h1 + .08, -.03), (x + w - .15, 2.40, -.03), (x + .15, 2.40, -.03), 'hoard', lm=3, two=True)
            [k.solid((L * i / 4, 0, -.2), (L * (i + 1) / 4, 2.8, .2)) for i in range(4)]
def southgate(k):
    """the way in from Phan Đình Phùng, shut: two tall posts of pale blocks, the blue board over them, a side door, the guard's box (January 2017)"""
    z, a, b = 110.5, 50.0, 55.2; gm = 'mt#2f5546'
    for x in (a, b): k.box(x - .33, 0, z - .33, x + .33, 4.4, z + .33, 'white#e9dcbc', skip='y', lm=8); [k.box(x - .338, y, z - .338, x + .338, y + .025, z + .338, 'mt#8f8871', skip='yY', lm=0) for y in np.arange(.55, 4.3, .55)]; k.solid((x - .35, 0, z - .35), (x + .35, 4, z + .35))
    k.box(a - .1, 3.8, z + .34, b + .1, 5.1, z + .42, 'mt#1f5fa3', lm=0); pic(k, a - .1, 3.8, b + .1, 5.1, 'signgate', z + .425, 0); k.box(a + .33, 3.0, z - .04, b - .33, 3.08, z + .04, gm, lm=0)
    for x, s in ((a + .35, 1), (b - .35, -1)):
        w = (b - a) / 2 - .37; p, q = sorted((x, x + s * w)); frame(k, p, .1, q, 2.7, .06, .05, gm, z + .02); k.box(p, 1.0, z - .02, q, 1.06, z + .02, gm, lm=0); k.box(p, .12, z - .01, q, 1.0, z + .005, gm, lm=0); [k.box(t, 1.06, z - .009, t + .02, 2.66, z + .009, gm, lm=0) for t in np.arange(p + .14, q - .05, .14)]
    k.solid((a, 0, z - .2), (b, 3, z + .2)); k.box(b + .33, 0, z - .1, 56.5, 1.6, z + .1, 'oldyel', skip='yxX', lm=5); k.box(56.5, .05, z - .03, 57.5, 2.3, z + .03, gm, lm=0); k.box(57.5, 0, 107.3, 61.2, 2.9, 110.6, 'oldyel', skip='yY', lm=6); k.box(57.2, 2.9, 107.0, 61.6, 3.05, 111.0, 'grey', lm=4); k.solid((b, 0, z - .2), (61.3, 3, z + .2)); k.solid((57.5, 0, 107.3), (61.2, 3, 110.6))
def streetwall(k):
    """round the south of the grounds: along Cửa Bắc, where it follows the street and not the yard, the corner, and Phan Đình Phùng (measured in the street pictures of January 2017; that it stood so all those years is a guess)"""
    with full(k): fence(k, WEST, 1.14, 1.78, 2.75, 81.); fence(k, SOUTHW, .80, 1.46, 3.2); southgate(k); fence(k, SOUTHE, .80, 1.46, 3.2)
def southground(k):
    """bare earth between that wall and the yard's own line"""
    [k.quad((xb, .004, zb), (-7.2, .004, zb), (-7.2, .004, za), (xa, .004, za), 'earth', lm=3) for (xa, za), (xb, zb) in zip(WEST[:-1], WEST[1:])]
def bikeshed(k):
    """the green roof along Cửa Bắc where the row had stood (from the air on 30/9/2012; over the wall in 2017)"""
    x0, x1, z0, z1 = -6.8, -2.4, 3.5, 40.5; slope(k, [(x1, 2.55, z1), (x1, 2.55, z0), (x0, 3.05, z0), (x0, 3.05, z1)], 'roofgreen', 6, True)
    for z in np.arange(z0 + .2, z1, 4.05): k.cyl((x1 - .1, 0, z), (x1 - .1, 2.55, z), .04, 'mt#3a4640', n=6, caps=False); k.box(x0, 2.9, z - .03, x1, 2.5, z + .03, 'mt#3a4640', lm=0) if False else k.tube([(x0, 2.98, z), (x1, 2.50, z)], .03, 'mt#3a4640', n=5); k.solid((x1 - .16, 0, z - .06), (x1 - .04, 2.4, z + .06))
def pavilion(k):
    """the little lodge south of the gate: pale plaster drawn as ashlar, two arched windows on the street, a deep cornice, an old tiled roof (January 2017)"""
    x0, x1, z0, z1, H = -7.1, -2.2, 50.4, 57.2, 4.05; xm, zm, y = (x0 + x1) / 2, (z0 + z1) / 2, H + .42
    with full(k):
        k.box(x0, 0, z0, x1, H, z1, 'white', skip='yY', lm=9); k.box(x0 - .03, 0, z0 - .03, x1 + .03, .9, z1 + .03, 'cream', skip='yY', lm=6); [k.box(x0 - .012, q, z0 - .012, x1 + .012, q + .02, z1 + .012, 'mt#b5b0a2', skip='yY', lm=0) for q in np.arange(1.3, 3.5, .42)]
        k.box(x0 - .07, 3.58, z0 - .07, x1 + .07, 3.68, z1 + .07, 'white', lm=0); k.box(x0 - .28, H, z0 - .28, x1 + .28, y, z1 + .28, 'white', lm=6)
        with k.at(x0, 0, 0, ry=-90):
            for z in (52.4, 55.6): poly(k, arch(z - .66, z + .66, 1.45, 3.1, 3.52, 10), [], 'cream', .015, lm=0); poly(k, arch(z - .54, z + .54, 1.55, 3.02, 3.38, 10), [], 'mt#26382f', .03, lm=0); [k.box(z + q - .015, 1.55, .03, z + q + .015, 3.3, .05, 'mt#8d9a86', lm=0) for q in (-.27, 0, .27)]; [k.box(z - .54, q, .03, z + .54, q + .03, .05, 'mt#8d9a86', lm=0) for q in (2.1, 2.62, 3.02)]
        with k.at(x1, 0, zm, ry=90): frame(k, -.5, 0, .5, 2.3, .06, .05, 'mt#3f6b58', .05, False); pic(k, -.45, 0, 0, 2.25, 'olddoor#7fae98', .03, 0); pic(k, 0, 0, .45, 2.25, 'olddoor#7fae98', .03, 0)
    [slope(k, p, 'roofold', 5) for p in ([(x1 + .2, y, z1 + .2), (x1 + .2, y, z0 - .2), (xm, y + 1.2, zm - .9), (xm, y + 1.2, zm + .9)], [(x0 - .2, y, z0 - .2), (x0 - .2, y, z1 + .2), (xm, y + 1.2, zm + .9), (xm, y + 1.2, zm - .9)], [(x1 + .2, y, z0 - .2), (x0 - .2, y, z0 - .2), (xm, y + 1.2, zm - .9)], [(x0 - .2, y, z1 + .2), (x1 + .2, y, z1 + .2), (xm, y + 1.2, zm + .9)])]
    k.solid((x0, 0, z0), (x1, 4, z1))
def villa(k):
    """the villa on the Phan Đình Phùng side: pale lime wash, dark green joinery (the all-round picture of 2021)"""
    x0, x1, z0, z1 = 47.4, 60.4, 88.5, 99.5; W = x1 - x0
    for x, z, ry, L in ((x0, z1, 0, W), (x1, z1, 90, z1 - z0), (x1, z0, 180, W), (x0, z0, -90, z1 - z0)):
        with k.at(x, 0, z, ry=ry):
            poly(k, rect(0, 0, L, 7.8), [], 'white', 0, lm=7); k.box(0, 0, 0, L, .7, .08, 'grey', skip='z', lm=5); k.box(0, 3.95, 0, L, 4.25, .14, 'cream', skip='z', lm=5); k.box(0, 7.4, 0, L, 7.8, .18, 'cream', skip='z', lm=5); n = max(2, int(L / 3.4))
            for i in range(n):
                q = (i + .5) * L / n
                for y in (1.2, 5.0): frame(k, q - .7, y, q + .7, y + 2.1, .10, .05, 'mt#d9c27c', .05); [pic(k, a, y + .1, a + .6, y + 2.0, 'olddoor#6f9a86', .03, 0) for a in (q - .6, q)]
    y = 7.75; a, b, c, d = x0 - 1.1, x1 + 1.1, z0 - 1.1, z1 + 1.1; zr = (c + d) / 2; q = 5.5; yr = y + 4.2; slope(k, [(a, y, d), (b, y, d), (b - q, yr, zr), (a + q, yr, zr)], 'roofold', 5); slope(k, [(b, y, c), (a, y, c), (a + q, yr, zr), (b - q, yr, zr)], 'roofold', 5); slope(k, [(b, y, d), (b, y, c), (b - q, yr, zr)], 'roofold', 5); slope(k, [(a, y, c), (a, y, d), (a + q, yr, zr)], 'roofold', 5); k.box(a, y - .05, c, b, y, d, 'mt#6a5a48', skip='Y', lm=0); k.solid((x0, 0, z0), (x1, 6, z1))
def extension(k):
    """the piece added at the main building's east end in 2008-2009"""
    x0, x1 = 82.5, 90.4; k.box(x0, 0, -11.2, x1, 13.6, 0, 'yel', skip='yYx', lm=5); slope(k, [(x0, 13.9, 1.4), (x1 + .9, 13.9, 1.4), (x1 - 3.5, 17.2, -5.6), (x0, 17.2, -5.6)], 'roofred', 4); slope(k, [(x1 + .9, 13.9, -12.2), (x0, 13.9, -12.2), (x0, 17.2, -5.6), (x1 - 3.5, 17.2, -5.6)], 'roofred', 4); slope(k, [(x1 + .9, 13.9, 1.4), (x1 + .9, 13.9, -12.2), (x1 - 3.5, 17.2, -5.6)], 'roofred', 4)
    with k.at(x0, 0, 0): [(frame(k, q - .72, y, q + .72, y + 2.6, .08, .06, DK, .06), pic(k, q - .64, y + .08, q, y + 2.52, 'casement', .03, 0), pic(k, q, y + .08, q + .64, y + 2.52, 'casement', .03, 0)) for q in (2., 5.9) for y in (1.3, 5.98, 10.3)]
