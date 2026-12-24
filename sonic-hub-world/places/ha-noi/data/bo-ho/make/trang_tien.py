"""python3 trang_tien.py out [name…] : the two houses across from the ice-cream hall on Phố Tràng Tiền, the theatre of Rạp Công Nhân at number 42 and the bookshop at number 44, and the street's green lamps. Outlines from the map, the rest
counted and measured off pictures of the street of 2014, 2017, 2018 and 2019; how they were before 2014 no picture was found: they stand as they were then (EVIDENCE.md)"""
from west import *
M.update(r_bills=dict(map='r_bills', color='#ffffff', tile=[1, 1], clamp=True, rough=.5, emi=(.9, .85, .8), flood=True), r_frame=dict(color='#1f7a6a', rough=.5), r_glass=dict(map='m_pane', color='#9fe0d4', tile=[3.3, 3.3], rough=.1, emi=(.55, .55, .45), flood=True), r_shell=dict(map='tin', color='#2a8a76', tile=[1., 1.], rough=.5, two=True), r_wall=dict(map='limewash', color='#f6ebd0', tile=[3., 3.], rough=.9), r_stone=dict(map='g_kerb', color='#d8b98a', tile=[1.6, 1.6], rough=.8), r_step=dict(map='g_flag', color='#a84a3a', tile=[1.6, 1.6], rough=.8), r_ochre=dict(map='limewash', color='#e8c470', tile=[3., 3.], rough=.9))
A0, B0, C0_ = np.array([3919.6, -864.0]), np.array([3936.8, -867.0]), np.array([3957.4, -870.6]); OUT = np.array([.172, .985])                 # the bookshop from A0 to B0, the theatre on to C0_; out to the street
def panes(g, x0, x1, y0, y1, nx, ny, z, glass='r_glass', frame='r_frame', w=.07):
    """glass in green frames"""
    g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), glass); [g.box(x - w / 2, y0, z, x + w / 2, y1, z + .06, frame, skip='z') for x in np.linspace(x0 + w / 2, x1 - w / 2, nx + 1)]; [g.box(x0, y - w / 2, z, x1, y + w / 2, z + .05, frame, skip='z') for y in np.linspace(y0 + w / 2, y1 - w / 2, ny + 1)]
def bill(g, i, x0, x1, y0, y1, z): g.box(x0 - .06, y0 - .06, z - .08, x1 + .06, y1 + .06, z - .01, 'm_dark'); g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'r_bills', uv=[[i / 4 + .002, 0], [(i + 1) / 4 - .002, 0], [(i + 1) / 4 - .002, 1], [i / 4 + .002, 1]])
def theatre():
    """two towers with slits of green glass, a great fan of a window between them over a wall of glass, a shell of green iron over the door, playbills on the granite at its foot"""
    g = Kit(lm=0); L = length(B0, C0_); m = 'r_wall'; c = L / 2; T = 5.6; P = 6.7                       # a tower's width, where the arch begins
    with on(g, *facing(B0, C0_, B0 + OUT * 20)):
        for s in (0, 1):
            fr = (lambda a, b: (a, b)) if s == 0 else (lambda a, b: (L - b, L - a)); x0, x1 = fr(0, T); sx = (x0 + x1) / 2
            with g.at(x0, 0, .55):
                w = x1 - x0; g.box(0, 0, -.6, w, 1.35, .08, 'r_stone'); g.box(-.08, 1.35, -.6, w + .08, 1.6, .22, 'w_white'); g.box(0, 1.6, -.6, w, 4.0, 0, m, skip='zyY'); g.box(-.08, 4.0, -.6, w + .08, 4.3, .22, 'w_white'); g.box(w / 2 - .28, 3.85, 0, w / 2 + .28, 4.75, .3, 'w_white'); g.box(w / 2 - .22, .7, .05, w / 2 + .22, 1.45, .26, 'w_white'); bill(g, 0 if s == 0 else 3, .45, w - .45, 1.72, 3.85, .1)
                with g.at(0, 4.3, 0): h = hole(w / 2, .55, .85, 6.0, 'flat'); wall(g, w, 7.9, [h], .4, m, back=False); panes(g, w / 2 - .42, w / 2 + .42, .55, 6.55, 1, 6, -.25)
                g.box(-.14, 11.4, -.6, w + .14, 11.62, .2, m); g.box(w / 2 - .26, 11.75, 0, w / 2 + .26, 12.1, .03, 'r_frame'); g.box(-.22, 12.2, -3, w + .22, 12.55, .32, m); g.box(-.36, 12.55, -3.2, w + .36, 12.85, .48, m)
                for y0, y1, a, b in ((12.85, 14.9, .35, .95),):                                      # its cap, drawn in towards the top
                    q0 = [(a, -.1), (w - a, -.1), (w - a, -4.2), (a, -4.2)]; q1 = [(b, -.7), (w - b, -.7), (w - b, -3.6), (b, -3.6)]
                    for i in range(4): (ax, az), (bx, bz), (cx, cz), (dx, dz) = q0[i], q0[(i + 1) % 4], q1[(i + 1) % 4], q1[i]; l = math.hypot(bx - ax, bz - az); g.quad((ax, y0, az), (bx, y0, bz), (cx, y1, cz), (dx, y1, dz), 'm_conc', uv=[[0, 0], [l, 0], [l, y1 - y0], [0, y1 - y0]])
                    g.box(b, y1 - .02, -3.6, w - b, y1 + .3, -.7, 'm_conc'); g.box(w / 2 - .3, 13.4, -.6, w / 2 + .3, 14.1, -.3, 'm_dark')
                [g.quad((e, 0, -.55 + 0), (e, 0, 0), (e, 12.2, 0), (e, 12.2, -.55), m) if e else g.quad((e, 0, 0), (e, 0, -.55), (e, 12.2, -.55), (e, 12.2, 0), m) for e in (0, w)]
            p0, p1 = fr(T, P)                                                                         # the pier between a tower and the arch: a slit, a small console, a narrow bill
            with g.at(p0, 0, 0): w = p1 - p0; g.box(0, 0, -.6, w, 1.35, .06, 'r_stone'); g.box(0, 1.35, -.6, w, 1.6, .16, 'w_white'); g.box(0, 1.6, -.6, w, 4.0, 0, m, skip='zyY'); g.box(0, 4.0, -.6, w, 4.3, .16, 'w_white'); bill(g, 1 if s == 0 else 2, .12, w - .12, 1.75, 3.85, .1); wall(g, w, 10.0, [hole(w / 2, 5.6, .55, 3.7, 'flat')], .4, m, y0=4.3, back=False); panes(g, w / 2 - .27, w / 2 + .27, 5.6, 9.3, 1, 4, -.25); g.box(w / 2 - .34, 5.35, 0, w / 2 + .34, 5.58, .22, 'w_white'); g.box(-.05, 9.85, -.5, w + .05, 10.15, .2, m)
        R = (L - 2 * P) / 2; y0 = 10.1; o = [(P, 8.9), (L - P, 8.9), (L - P, y0)] + [(c + R * math.cos(t), y0 + R * math.sin(t)) for t in np.linspace(0, math.pi, 25)][1:-1] + [(P, y0)]; r1 = R - .55; fan = [(c - r1, y0 + .05), (c + r1, y0 + .05)] + [(c + r1 * math.cos(t), y0 + .05 + r1 * math.sin(t)) for t in np.linspace(0, math.pi, 25)][1:-1]
        with g.at(0, 0, -.2):
            face(g, o, [fan], m); reveal(g, fan, 0, -.5, m); face(g, fan, [], 'r_glass', -.45); [g.tube([(c + r_ * math.cos(t), y0 + .05 + r_ * math.sin(t), -.4) for r_ in (1.35, r1)], .05, 'w_white', n=4) for t in np.linspace(.22, math.pi - .22, 8)]; [g.tube([(c + r_ * math.cos(t), y0 + .05 + r_ * math.sin(t), -.4) for t in np.linspace(0, math.pi, 17)], .07, 'w_white', n=5) for r_ in (1.35, 1.0)]; [g.tube([(c + r_ * math.cos(t), y0 + r_ * math.sin(t), z_) for t in np.linspace(0, math.pi, 25)], w_, m, n=5) for r_, z_, w_ in ((R - .02, .12, .16), (R - .38, .08, .10))]
            letters(g, c - 2.3, c + 2.3, 9.15, .55, 0, .04, 'l_tt'); g.box(P, 8.7, -.4, L - P, 8.92, .22, m)
        with g.at(0, 0, -1.3): panes(g, P, L - P, 4.6, 8.75, 9, 6, 0); [g.box(x - .2, 4.6, 0, x + .2, 8.75, .45, m) for x in (c - 1.75, c + 1.75)]; g.box(P, 4.2, -.2, L - P, 4.65, .3, 'r_frame'); BIGG(g, P, L - P, .75, 4.2, 0)
        for x in (P, L - P): g.box(x - .02, 0, -1.3, x + .02, 8.9, .02, m)
        [column(g, x, -.2, .75, 4.2, .26, 'w_white', 14) for x in (c - 2.0, c + 2.0)]
        t = np.linspace(0, math.pi, 25); arc = lambda r_: np.stack([c + r_ * np.cos(t), .1 + r_ * np.sin(t)], 1)            # the shell
        strip(g, arc(2.7), 3.75, 4.45, 'r_shell'); shelf(g, arc(2.7), arc(.05), 3.76, 'w_white', up=False); strip(g, arc(2.7), 4.45, 5.55, 'r_shell', P1=arc(4.5)); strip(g, arc(4.5), 5.55, 5.85, 'r_frame'); shelf(g, arc(4.5), arc(.05), 5.84, 'r_shell'); [g.tube([(c + 2.7 * math.cos(q), 4.45, .1 + 2.7 * math.sin(q)), (c + 4.5 * math.cos(q), 5.55, .1 + 4.5 * math.sin(q))], .05, 'r_frame', n=4) for q in np.linspace(.08, math.pi - .08, 15)]; [g.box(c + 1.9 * math.cos(q) - .06, 3.735, .1 + 1.9 * math.sin(q) - .06, c + 1.9 * math.cos(q) + .06, 3.755, .1 + 1.9 * math.sin(q) + .06, 'p_lit') for q in np.linspace(.3, 2.84, 7)]
        [g.box(P + .2, 0, -1.3, L - P - .2, .75 - .15 * i, .5 + .34 * i, 'r_step') for i in range(5)]
        g.box(0, 0, -45, L, 12.2, -1.35, m, skip='z'); g.box(-.05, 12.1, -45, L + .05, 12.3, -.4, 'm_flat'); g.box(P - .4, 12.2, -45, L - P + .4, 14.2, -3.5, 'm_conc'); stop(g, [(0, .55), (P, .55)], .5); stop(g, [(L - P, .55), (L, .55)], .5); stop(g, [(P, -1.2), (L - P, -1.2)], .4)
    return g
def BIGG(g, x0, x1, y0, y1, z):
    """doors of glass in green frames, the hall behind"""
    n = max(1, round((x1 - x0) / 5)); X = np.linspace(x0, x1, n + 1); [g.quad((a, y0, z), (b, y0, z), (b, y1, z), (a, y1, z), 'w_inside', uv=[[.1, 0], [.6, 0], [.6, 1], [.1, 1]]) for a, b in zip(X, X[1:])]; [g.box(x - .05, y0, z, x + .05, y1, z + .08, 'r_frame') for x in np.linspace(x0 + .05, x1 - .05, 2 * n + 3)]; [g.box(x0, y - .05, z, x1, y + .05, z + .08, 'r_frame') for y in (y0 + .1, y0 + 2.35, y1 - .05)]
def books():
    """three storeys at the corner of Phố Nguyễn Xí: a door under a slab, a café's window beside it; blue boards round both streets till the end of 2017, then white ones in the window alone, the walls cream"""
    g = Kit(lm=0); L = length(A0, B0); back = np.array([3909.4, -908.9]); wid = length(back, A0)
    def storeys(l, m, foot_, main):
        n = max(1, round(l / 5.8)) if not main else 3; k = l / n; hs = []
        for i in range(n): hs.append(hole(k * (i + .5), .3 if main and i == 1 else .75, k - 1.3, 3.0 if main and i == 1 else 2.5, 'flat'))
        wall(g, l, 4.4, hs, .4, foot_, back=False)
        for i, h in enumerate(hs):
            X = np.array(h); a, b = X[:, 0].min(), X[:, 0].max()
            if main and i == 1: BIGG(g, a, b, .3, 3.3, -.3); under(g, a + .06, .35, b - .06, 2.65, 'book', -.28)
            elif main and i == 2: under(g, a, .75, b, 3.25, 'book', -.3); g.box(a + .3, 1.0, -.28, b - .3, 2.2, -.24, 'p#e8e8e4'); letters(g, a + .5, b - .5, 1.7, .3, 7, -.23, 'l_tt')
            else: g.quad((a, .75, -.3), (b, .75, -.3), (b, 3.25, -.3), (a, 3.25, -.3), 'w_inside', uv=[[.2, 0], [.7, 0], [.7, 1], [.2, 1]]); g.quad((a - .1, 3.0, .9), (b + .1, 3.0, .9), (b + .1, 3.6, .04), (a - .1, 3.6, .04), 'p#b83a40'); g.quad((b + .1, 2.98, .9), (a - .1, 2.98, .9), (a - .1, 3.58, .04), (b + .1, 3.58, .04), 'p#8a2a30'); g.quad((a - .1, 2.75, .91), (b + .1, 2.75, .91), (b + .1, 3.01, .91), (a - .1, 3.01, .91), 'p#b83a40'); (i == 0 or not main) and letters(g, a + .6, b - .6, 2.78, .2, 6, .93, 'l_tt')
            if not (main and i == 1): g.box(a - .3, 0, .02, b + .3, .5, .75, 'r_step'); [g.ball(x, .68, .42, .36, 'm_leaf', 6, 4, .85) for x in np.arange(a + .2, b, .7)]
        for x in (0, *[k * (i + 1) for i in range(n - 1)], l): g.box(max(x - .3, 0), 0, 0, min(x + .3, l), 4.4, .14, foot_, skip='zy')
        g.box(-.2, 4.3, -.2, l + .2, 4.55, .35, foot_); g.box(-.3, 4.55, -.2, l + .3, 4.72, .5, foot_)
        if main: g.box(k + .1, 3.55, 0, 2 * k - .1, 3.7, 1.5, 'r_frame'); [g.box(k + .2, 0, .02, 2 * k - .2, .3 - .15 * i, .5 + .35 * i, 'm_granite' if i else 'r_step') for i in range(2)]
        hs = []; bay = []
        for i in range(n):
            q = k * (i + .5)
            if main and i == 1: bay.append((q - 2.55, q + 2.55, .9, 7.0, 4, 6))
            elif main: bay.append((q + (1.5 if i == 0 else -1.5) - .42, q + (1.5 if i == 0 else -1.5) + .42, .9, 6.8, 1, 5))
            else: bay += [(q - 1.5, q + 1.5, y, y + 2.1, 3, 2) for y in (.9, 4.4)]
        with g.at(0, 4.7, 0):
            wall(g, l, 7.9, [hole((a + b) / 2, y, b - a, e - y, 'flat') for a, b, y, e, _, _ in bay], .35, m, back=False); [panes(g, a, b, y, e, nx, ny, -.22) for a, b, y, e, nx, ny in bay]
            for x in (0, *([k, 2 * k] if main else []), l): g.box(max(x - .22, 0), 0, 0, min(x + .22, l), 7.6, .12, m, skip='zy')
            g.box(-.15, 7.55, -.3, l + .15, 7.8, .35, m); g.box(-.3, 7.8, -.4, l + .3, 8.0, .55, m)
        [g.quad((x, 12.7, -.6), (min(x + 1, l), 12.7, -.6), (min(x + 1, l), 13.9, -.6), (x, 13.9, -.6), 'w_awn_t') for x in np.arange(0, l, 1.)]; g.box(0, 13.85, -.7, l, 13.95, -.5, 'r_frame')
        if main: letters(g, l * .3, l * .72, 12.75, .62, 4, -.5, 'l_tt')
        return k
    M.update(w_awn_t=dict(map='tin', color='#3a7a6e', tile=[1., 1.], rough=.6, two=True)); sides = [(facing(A0, B0, A0 + OUT * 20), True), (facing(back, A0, (3895, -885)), False)]
    for (p, q), main in sides:
        l = length(p, q)
        with on(g, p, q):
            with times(g, '1990-01-01', '2018-03-31', 'white'):
                storeys(l, 'w_white', 'r_ochre', main); z = .3; g.box(.05, 5.5, .12, min(l, 24) - .05 if main else l - .05, 7.4, z, 'p#2f6cb4'); g.box(.05, 9.0, .12, l - .05, 10.35, z, 'p#a82430')
                if main: letters(g, 5.5, 11.5, 6.6, .62, 1, z + .02, 'l_tt'); letters(g, 1.0, l - 1.0, 5.62, .95, 2, z + .02, 'l_tt'); letters(g, 1.6, l - 1.6, 9.25, .85, 3, z + .02, 'l_tt')
                else: [(letters(g, e - 7.6, e - .8, 5.75, .9, 2, z + .02, 'l_tt'), letters(g, e - 7.4, e - 1.0, 9.25, .8, 3, z + .02, 'l_tt')) for e in ((l, l - 16))]
            with times(g, '2018-04-01', None, 'cream'):
                k = storeys(l, 'r_wall', 'r_wall', main)
                if main: g.box(k + .5, 7.3, -.1, 2 * k - .5, 8.15, .2, 'p#f2f2ee'); letters(g, k + .7, 2 * k - .7, 7.42, .6, 5, .22, 'l_tt')
            stop(g, [(0, .3), (l, .3)], .6)
    R = [A0, B0, np.array([3929.5, -912.0]), back]; q = np.mean(R, 0); g.extrude([tuple(q + (p - q) * .955) for p in R], G + .2, G + 12.6, 'w_white', top=False); g.extrude([tuple(p) for p in R], G + 12.5, G + 12.7, 'm_flat')
    return g
def lamps():
    """the street's lamps of green cast iron, two lanterns on scrolls: there in 2014, taken to have come in 2010"""
    g = Kit(lm=0); col = 'p#1f4a3c'; d = (B0 - A0) / length(A0, B0)
    for a, o in ((-3, 3.2), (15.5, 4.1), (43, 3.7), (66, 3.4), (4, 12.9), (24, 12.7), (46.5, 12.3), (68, 12.1)):
        x, z = A0 + d * a + OUT * o
        with times(g, '2010-01-01', None, 'lamps'), g.at(x, G + .13, z, ry=math.degrees(math.atan2(-d[1], d[0]))):
            g.lathe([(.24, 0), (.24, .12), (.17, .2), (.19, .55), (.12, .72), (.09, 1.0), (.12, 1.05), (.075, 1.15), (.06, 3.1), (.10, 3.18), (.05, 3.3), (.045, 4.35), (.08, 4.42), (.02, 4.75)], col, 10)
            for s in (-1, 1):
                g.tube([(0, 3.45, 0), (s * .22, 3.95, 0), (s * .52, 4.25, 0), (s * .80, 4.12, 0), (s * .84, 3.86, 0)], [.03, .03, .028, .024, .02], col, n=5); g.tube([(s * .10, 3.62, 0), (s * .34, 3.66, 0), (s * .44, 3.86, 0), (s * .32, 3.98, 0), (s * .24, 3.86, 0)], .016, col, n=4)
                with g.at(s * .84, 3.2, 0): g.lathe([(.10, 0), (.20, .44)], 'm_globe', 6); g.lathe([(.05, -.06), (.11, .0)], col, 6); g.lathe([(.23, .44), (.17, .54), (.06, .62), (.02, .72)], col, 6); [g.tube([(.10 * math.cos(t), 0, .10 * math.sin(t)), (.20 * math.cos(t), .44, .20 * math.sin(t))], .010, col, n=3) for t in np.arange(6) * math.pi / 3]
            stop(g, [(-.1, 0), (.1, 0)], .4)
    return g
ALL = dict(rap_cong_nhan=(theatre, 4.5), sach_trang_tien=(books, 6.), den_trang_tien=(lamps, 9.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
