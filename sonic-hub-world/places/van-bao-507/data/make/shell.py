"""The walls, floors, ceilings, doors and windows of the flat."""
from flat import *
def shell(k, y='2013'):
    L, O, N, P, A, C, K, B, G, w, e = D.LIV, D.LOB, D.NIC, D.PAR, D.ALC, D.WC, D.KIT, D.BIG, D.LOG, D.BW, D.BE; H, T = D.H, D.T; XE = B[2] + T; ZS = B[3] + T
    with k.light(88):
        # floors
        floor(k, (0, 0, O[2], L[3]), 'laminate'); floor(k, (N[0], 0, P[2], P[3]), 'laminate', holes=[(N[0], N[3], P[0], P[3])]); floor(k, (B[0], L[3], B[2], B[3]), 'laminate'); floor(k, (A[2], L[3], K[2], K[3]), 'terracotta'); floor(k, (0, A[1], A[2], C[3]), 'bathdark'); floor(k, (D.DL[0], K[3], D.DL[1], ZS), 'terracotta')
        floor(k, (0, L[3] - .001, D.KO[0], A[1]), 'laminate', y=-.02, lm=20)
        # ceilings: the living room's and the rooms'; the lobby's is lower
        ceil(k, L, 'ceil'); ceil(k, O, 'ceil', D.SOF); ceil(k, (N[0], 0, P[2], P[3]), 'ceil', holes=[(N[0], N[3], P[0], P[3])]); ceil(k, B, 'ceil'); ceil(k, (A[2], K[1], K[2], K[3]), 'ceil'); ceil(k, (0, A[1], A[2], A[3]), 'ceil'); ceil(k, C, 'ceil')
        # living room and lobby
        sx, sd = D.STEP; face(k, 'S', sd, 0, sx, 'wall', [D.MAIN]); face(k, 'E', sx, 0, sd, 'wall', lm=40); face(k, 'S', 0, sx, L[2], 'wall'); face(k, 'E', 0, sd, L[3], 'wall', [D.BALC]); face(k, 'N', L[3], 0, O[2], 'wall', [D.KO, D.D1]); face(k, 'W', L[2], 0, O[1], 'wall'); face(k, 'S', O[1], O[0], O[2], 'wall', y1=D.SOF); face(k, 'W', O[2], O[1], O[3], 'wall', [D.D2], y1=D.SOF); face(k, 'W', L[2], O[1], O[3], 'wall', y0=D.SOF)
        # the stub of the old front wall: the water stand is on its east side, the fish tank behind it
        u = D.STUB; face(k, 'E', u[2], u[1], u[3], 'wall'); face(k, 'W', u[0], u[1], u[3], 'wall'); face(k, 'N', u[1], u[0], u[2], 'wall', lm=60)
        reveal(k, 'x', L[3], A[1], D.KO, 'wall'); reveal(k, 'z', -T, 0, D.BALC, 'wall', lm=40)
        # the parents' room and the niche behind the television's wall
        face(k, 'S', 0, N[0], P[2], 'wall'); face(k, 'E', N[0], 0, N[3], 'wall'); face(k, 'N', N[3], N[0], P[0], 'wall'); face(k, 'E', P[0], N[3], P[3], 'wall', [D.D2]); face(k, 'N', P[3], P[0], P[2], 'wall'); face(k, 'W', P[2], 0, P[3], 'wall', [D.PD, D.PW]); reveal(k, 'z', P[2], P[2] + T, D.PD, 'wall', lm=40); reveal(k, 'z', P[2], P[2] + T, D.PW, 'wall', lm=40)
        # the big room, his corner in its west end
        face(k, 'S', B[1], B[0], B[2], 'wall', [D.D1]); face(k, 'E', B[0], B[1], B[3], 'wall'); face(k, 'W', B[2], B[1], B[3], 'wall', [D.BWIN]); face(k, 'N', B[3], B[0], B[2], 'wall', [D.SW, D.SE, D.SC]); reveal(k, 'z', B[2], XE, D.BWIN, 'wall', lm=40); reveal(k, 'x', B[3], ZS, D.SW, 'wall', lm=40); reveal(k, 'x', B[3], ZS, D.SE, 'wall', lm=40); reveal(k, 'x', B[3], ZS, D.SC, 'wall', lm=40)
        px = D.D1[0]; face(k, 'S', B[1] + .28, px - .22, px, 'wall'); face(k, 'W', px - .22, B[1], B[1] + .28, 'wall', lm=60); face(k, 'E', px, B[1], B[1] + .28, 'wall', lm=60)
        # the pier between the two bookshelves, the clock's place
        p0, p1, pz = D.PIER; face(k, 'S', B[1] + pz, p0, p1, 'wall'); face(k, 'W', p0, B[1], B[1] + pz, 'wall', lm=40); face(k, 'E', p1, B[1], B[1] + pz, 'wall', lm=40)
        # kitchen
        face(k, 'S', K[1], A[2], K[2], 'wall', [(D.KO[0], D.KO[1], 0, D.KO[3])]); face(k, 'W', K[2], K[1], K[3], 'wall'); face(k, 'E', K[0], D.MOUTH, K[3], 'wall'); face(k, 'N', K[3], K[0], K[2], 'wall', [D.DL]); face(k, 'N', D.MOUTH, A[2], K[0], 'wall'); reveal(k, 'x', K[3], ZS, D.DL, 'wall', lm=50)
        # the washing alcove
        face(k, 'S', A[1], 0, A[2], 'whitetile'); face(k, 'E', 0, A[1], A[3], 'whitetile'); face(k, 'N', A[3], 0, A[2], 'whitetile', [D.DW]); face(k, 'W', A[2], D.MOUTH, A[3], 'whitetile')
        # the bathroom: dark to waist height, white above
        for s, c, a, b, hs in (('S', C[1], 0, C[2], [D.DW]), ('E', 0, C[1], C[3], []), ('W', C[2], C[1], C[3], []), ('N', C[3], 0, C[2], [D.WW])):
            up = [(h[0], h[1], max(h[2], 1.12), h[3]) for h in hs]; lo = [h for h in hs if h[2] < 1.04]; face(k, s, c, a, b, 'bathdado', lo, y1=1.04); face(k, s, c, a, b, 'bathband', lo, y0=1.04, y1=1.12, uv0=(0, 0)); face(k, s, c, a, b, 'bathtile', up, y0=1.12)
        reveal(k, 'x', C[3], ZS, D.WW, 'bathtile', lm=40)
    k.box(D.KO[0], 0, L[3] - .005, D.KO[1], .004, L[3] + .035, 'brass', lm=0)
    # skirting, the living room's cornice
    skirt(k, 'S', sd, 0, sx, [(D.MAIN[0] - .04, D.MAIN[1] + .04)]); skirt(k, 'S', 0, sx, L[2]); skirt(k, 'N', L[3], 0, O[2], [(0, u[2]), D.KO[:2], (D.D1[0] - .05, D.D1[1])]); skirt(k, 'E', u[2], u[1] - .012, u[3]); skirt(k, 'N', u[1], u[0], u[2]); skirt(k, 'E', 0, sd, L[3], [D.BALC[:2]]); skirt(k, 'W', L[2], 0, O[1]); skirt(k, 'S', O[1], O[0], O[2]); skirt(k, 'W', O[2], O[1], O[3], [(D.D2[0] - .04, D.D2[1] + .04)])
    skirt(k, 'S', 0, N[0], P[2]); skirt(k, 'E', P[0], N[3], P[3], [(D.D2[0] - .04, D.D2[1] + .04)]); skirt(k, 'N', P[3], P[0], P[2]); skirt(k, 'W', P[2], 0, P[3], [(D.PD[0], D.PD[1])]); skirt(k, 'S', B[1], B[0], B[2], [(D.D1[0] - .22, D.D1[1] + .04)]); skirt(k, 'S', B[1] + .28, D.D1[0] - .22, D.D1[0]); skirt(k, 'S', B[1] + D.PIER[2], D.PIER[0], D.PIER[1]); skirt(k, 'N', B[3], B[0], B[2]); skirt(k, 'E', B[0], B[1], B[3]); skirt(k, 'W', B[2], B[1], B[3])
    crown(k, L)
    k.solid((u[0], 0, u[1]), (u[2], D.H, u[3]))
    # doors: his and the parents' stand open, the bathroom's ajar
    casing(k, 'x', L[3], B[1], D.D1); casing(k, 'z', O[2], P[0], D.D2); casing(k, 'x', A[3], C[1], D.DW)
    # his door slides along the big room's side of the wall and stands before the bare piece of it next to the bookshelf (video 1:19; photographs of 22/9/2012 and 25/5/2013): it stands open here
    with k.at(D.D1[0] + .62, .012, B[1] + .036): leaf(k, .74, D.D1[3] + .02, 'mah', [arch(.12, .98, .62, 1.86, .1), rect(.12, .17, .62, .82)], t=.036); [k.tube([(.045, .96, s * .018), (.045, .97, s * .05), (.045, 1.04, s * .062), (.045, 1.11, s * .05), (.045, 1.12, s * .018)], .007, 'steel', n=8) for s in (1,)]
    # the parents' swings in against their south wall; the bathroom's stands open inwards
    with k.at(P[0] + .01, .008, D.D2[1] - .055, ry=4): leaf(k, .62, 1.97, 'mah', [[(x * .886, y) for x, y in p] for p in DOOR], handle=(.56, 1.0))
    with k.at(D.DW[1] - .05, .008, C[1] + .01, ry=-97): leaf(k, .6, 1.95, 'mah', [[(x * .857, y) for x, y in p] for p in DOOR], handle=(.54, 1.0))
    k.box(D.D1[0] - .1, D.D1[3] + .055, B[1], 6.94, D.D1[3] + .085, B[1] + .19, 'mah', r=.004, grain='x'); k.box(D.D1[0] - .06, D.D1[3] + .035, B[1] + .014, 6.94, D.D1[3] + .055, B[1] + .06, 'mahd', lm=0)                 # the ledge over his door
    maindoor(k); balcony_door(k); others(k)
def maindoor(k):
    """the front door: two narrow leaves, each with one row of raised panels (video 1:50, 3:31, 4:51)"""
    a0, a1, y0, y1 = D.MAIN; z = D.STEP[1]; c = z - .05; t = .045; f = 'mahd'; k.box(a0, 0, -D.T, a0 + t, y1, z + .012, f, r=.005, grain='y'); k.box(a1 - t, 0, -D.T, a1, y1, z + .012, f, r=.005, grain='y'); k.box(a0 + t, y1 - t, -D.T, a1 - t, y1, z + .012, f, r=.005, grain='x')
    for b0, b1, q0, q1 in ((a0 - .035, a0, 0, y1 + .035), (a1, a1 + .035, 0, y1 + .035), (a0, a1, y1, y1 + .035)): k.box(b0, q0, z, b1, q1, z + .014, f, r=.004, lm=0)
    w = (a1 - a0 - 2 * t) / 2; hh = y1 - t - .008; ps = [rect(.085, r0, w - .085, r1) for r0, r1 in ((.12, .56), (.66, .9), (1.0, 1.42), (1.52, hh - .1))]
    with k.at(a0 + t, .004, c): leaf(k, w - .002, hh, 'mahd', ps, t=.04)
    with k.at(a0 + t + w, .004, c): leaf(k, w - .001, hh, 'mahd', ps, t=.04, handle=(.04, 1.0))
    k.solid((a0, 0, c - .03), (a1, 2.0, c + .03))
def balcony_door(k):
    """the way to the west balcony: four white leaves under a transom, the middle two slid open a little"""
    a0, a1, y0, y1 = D.BALC; c = -.11; tr = D.BALCT; w = a1 - a0
    with along(k, 'z', c):
        win(k, w, 0, y1, a0, cols=1, trans=tr, glass=False, t=.05, d=.09); q = (w - .1) / 4
        for i in range(1, 4): k.box(a0 + .05 + i * q - .02, tr + .02, -.03, a0 + .05 + i * q + .02, y1 - .05, .03, 'aluw', r=.004, lm=0)
        k.quad((a0 + .05, tr, 0), (a1 - .05, tr, 0), (a1 - .05, y1 - .05, 0), (a0 + .05, y1 - .05, 0), 'glass', lm=0)
        for i, (z, s) in enumerate(((.024, 0), (-.018, -.04), (-.018, .04), (.024, 0))):
            with k.at(a0 + .05 + i * q + s, 0, z): sash(k, q + .02, tr - .03, mid=(.92,), handle=(.03 if i == 2 else q - .01, 1.05) if i in (1, 2) else None)
    k.solid((c - .05, 0, a0), (c + .05, 2.2, a0 + .05 + q)); k.solid((c - .05, 0, a1 - .05 - q), (c + .05, 2.2, a1))
def bars(k, w, y0, y1, step=.13, mat='rust', t=.028, d=.012, posts=2, post=.03, x0=0):
    """a cage of flat bars laid level, screwed to posts: in the plane z 0"""
    for y in np.arange(y0, y1, step): k.box(x0, y, -d / 2, x0 + w, y + t, d / 2, mat, lm=0)
    for x in np.linspace(x0, x0 + w - post, posts): k.box(x, y0 - .03, -d / 2 - post, x + post, y1, -d / 2, mat, lm=0)
def others(k):
    B, P, K, G, C = D.BIG, D.PAR, D.KIT, D.LOG, D.WC; T = D.T
    # the big room's wide window to the east
    a0, a1, y0, y1 = D.BWIN
    with along(k, 'z', B[2] + .11): bigwin(k, a0, a1, y0, y1)
    k.box(B[2] - .03, y0 - .03, a0 - .03, B[2] + T + .03, y0, a1 + .03, 'wallwhite', r=.004)
    # the two halves of the south window
    for w in (D.SW, D.SE, D.SC):
        a0, a1, y0, y1 = w
        with along(k, 'x', B[3] + .12): win(k, a1 - a0, y0, y1, a0, cols=2, t=.045, d=.07)
        k.box(a0 - .04, y0 - .035, B[3] - .06, a1 + .04, y0, B[3] + T - .02, 'mah', r=.005, grain='x')
    # the parents' balcony door and window
    a0, a1, y0, y1 = D.PD
    with along(k, 'z', P[2] + .11):
        win(k, a1 - a0, 0, y1, a0, cols=1, trans=2.02, glass=False, t=.05, d=.08); win(k, D.PW[1] - D.PW[0], D.PW[2], D.PW[3], D.PW[0], cols=3, trans=D.PW[3] - .34, t=.045, d=.08)
        with k.at(a0 + .05, 0, 0): sash(k, a1 - a0 - .1, 2.0, mid=(.92,), handle=(a1 - a0 - .13, 1.05))
    k.box(P[2] - .05, D.PW[2] - .035, D.PW[0] - .04, P[2] + T, D.PW[2], D.PW[1] + .04, 'honey', r=.005, grain='z')
    # the bathroom's glass louvres
    a0, a1, y0, y1 = D.WW
    with along(k, 'x', C[3] + .11): win(k, a1 - a0, y0, y1, a0, cols=1, glass=False); [k.box(a0 + .05, y, -.02, a1 - .05, y + .085, -.014, 'frost', lm=0) for y in np.arange(y0 + .06, y1 - .06, .1)]
    # the kitchen's door to the loggia: two leaves folded back outside
    a0, a1, y0, y1 = D.DL
    with along(k, 'x', K[3] + .11): win(k, a1 - a0, 0, y1, a0, cols=1, glass=False, t=.05, d=.09)
    lw = (a1 - a0 - .1) / 2 - .01
    with k.at(a0 + .07, 0, K[3] + .16, ry=-92): sash(k, lw, 2.02, mid=(.92,))
    with k.at(a1 - .07, 0, K[3] + .16, ry=-88): sash(k, lw, 2.02, mid=(.92,))
def bigwin(k, a0, a1, y0, y1):
    """the wide window: a narrow light, a pair, another narrow one, between two broad posts; a rail across at 1.45 (video 1:04, 1:11)"""
    m = 'aluw'; b = lambda *q: k.box(*q, m, r=.004, lm=0); p1, p2 = 4.01, 5.24; b(a0, y0, -.04, a0 + .05, y1, .04); b(a1 - .05, y0, -.04, a1, y1, .04); b(a0 + .05, y1 - .05, -.04, a1 - .05, y1, .04); b(a0 + .05, y0, -.04, a1 - .05, y0 + .05, .04); [b(p - .045, y0 + .05, -.045, p + .045, y1 - .05, .045) for p in (p1, p2)]; c = (p1 + p2) / 2; b(c - .022, y0 + .05, -.03, c + .022, y1 - .05, .03)
    for q0, q1 in ((a0 + .05, p1 - .045), (p1 + .045, c - .022), (c + .022, p2 - .045), (p2 + .045, a1 - .05)): b(q0, 1.43, -.025, q1, 1.475, .025); [k.quad((q0, u, 0), (q1, u, 0), (q1, v, 0), (q0, v, 0), 'glass', lm=0) for u, v in ((y0 + .05, 1.43), (1.475, y1 - .05))]
