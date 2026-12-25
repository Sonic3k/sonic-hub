"""What the school's rooms are put together from: walls, glass with its three stripes, doors, light fittings, blinds; the furniture; the plants. Metres; x east, y up,
z south. A thing stands on y 0 about x 0, its front to +z (at(ry=): 0 looks south, 90 east, 180 north, -90 west)."""
import base, math, numpy as np
from kit import Kit, nrm, rot
from things import beam, R, folds
P = .6 * 2 ** .5
# ── planes ──
def plane(k, x0, z0, x1, z1, mat, y=0, up=True, holes=(), lm=None, o=(0, 0), mirror=False, turn=False):
    """a level face; its picture lies in the place's own axes from o (u east, v north; mirror: u west), so that one floor runs on in the next. A ceiling's light changes slowly: it is written down coarser"""
    lm = 13 if lm is None and not up else lm
    xs = sorted({x0, x1, *[min(max(q, x0), x1) for h in holes for q in (h[0], h[2])]}); zs = sorted({z0, z1, *[min(max(q, z0), z1) for h in holes for q in (h[1], h[3])]}); pts = np.array([[x, y, z] for z in zs for x in xs]); nx = len(xs); T = []
    for j in range(len(zs) - 1):
        for i in range(nx - 1):
            x, z = (xs[i] + xs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
            if any(h[0] < x < h[2] and h[1] < z < h[3] for h in holes): continue
            a = j * nx + i; q = [[a, a + nx, a + nx + 1], [a, a + nx + 1, a + 1]]; T += q if up else [t[::-1] for t in q]
    if not T: return
    U = np.stack([(pts[:, 0] - o[0]) * (-1 if mirror else 1), o[1] - pts[:, 2]], 1); U = U[:, ::-1] if turn else U; L = np.stack([pts[:, 0] - x0, pts[:, 2] - z0], 1); k.add(pts, np.tile([0, 1 if up else -1, 0], (len(pts), 1)), U, T, mat, L, lm)
def face(k, side, c, a0, a1, mat, holes=(), y0=0, y1=3.14, lm=None, **o):
    """a wall's face in the plane c, from a0 to a1 along the wall, looking to 'S' 'N' 'E' 'W'; holes: (a0, a1, y0, y1)"""
    W, H = a1 - a0, y1 - y0
    if side == 'S': o_, u, f = (a0, y0, c), (1, 0, 0), lambda h: (h[0] - a0, h[1] - a0)
    if side == 'N': o_, u, f = (a1, y0, c), (-1, 0, 0), lambda h: (a1 - h[1], a1 - h[0])
    if side == 'E': o_, u, f = (c, y0, a1), (0, 0, -1), lambda h: (a1 - h[1], a1 - h[0])
    if side == 'W': o_, u, f = (c, y0, a0), (0, 0, 1), lambda h: (h[0] - a0, h[1] - a0)
    k.panel(o_, u, (0, 1, 0), W, H, mat, [(f(h)[0], h[2] - y0, f(h)[1], h[3] - y0) for h in holes], lm=lm, **o)
def bands(k, side, c, a0, a1, rows, holes=(), **o):
    """a wall in bands from the floor up: rows = [(y0, y1, material), …]"""
    for y0, y1, m in rows: face(k, side, c, a0, a1, m, [h for h in holes if h[3] > y0 and h[2] < y1], y0, y1, **o)
def along(k, side, a=0, c=0, y=0):
    """a frame on a wall looking to `side`: x runs to the right as one stands before it, z out of the wall; a: where along it, c: its plane"""
    return k.at(a, y, c, ry=0) if side == 'S' else k.at(a, y, c, ry=180) if side == 'N' else k.at(c, y, a, ry=90) if side == 'E' else k.at(c, y, a, ry=-90)
def block(k, x0, z0, x1, z1, mat, y0=0, y1=3.14, skip='', lm=None, solid=True, cap=False):
    """a pier or a piece of wall as a body: its four sides"""
    if 'N' not in skip: face(k, 'N', z0, x0, x1, mat, y0=y0, y1=y1, lm=lm)
    if 'S' not in skip: face(k, 'S', z1, x0, x1, mat, y0=y0, y1=y1, lm=lm)
    if 'W' not in skip: face(k, 'W', x0, z0, z1, mat, y0=y0, y1=y1, lm=lm)
    if 'E' not in skip: face(k, 'E', x1, z0, z1, mat, y0=y0, y1=y1, lm=lm)
    if cap: plane(k, x0, z0, x1, z1, mat, y1)
    if solid: k.solid((x0, y0, z0), (x1, y1, z1))
def wall(k, ax, c, t, a0, a1, m0, m1=None, holes=(), y0=0, y1=3.14, solid=True, ends='', reveal=None, lm=None):
    """a wall of thickness t about the plane c: ax 'x' runs east (m0: its south face, m1: its north), ax 'z' runs south (m0: east face, m1: west); m0, m1: a material or rows of bands; holes: (a0, a1, y0, y1)"""
    m1 = m0 if m1 is None else m1; f = lambda side, c_, m: bands(k, side, c_, a0, a1, m, holes, lm=lm) if isinstance(m, list) else face(k, side, c_, a0, a1, m, holes, y0, y1, lm)
    if m0: f('S' if ax == 'x' else 'E', c + t / 2, m0)
    if m1: f('N' if ax == 'x' else 'W', c - t / 2, m1)
    rm = reveal or (m0[-1][2] if isinstance(m0, list) else m0) or (m1[-1][2] if isinstance(m1, list) else m1)
    for h in holes:
        b0, b1, h0, h1 = h
        if ax == 'x': face(k, 'E', b0, c - t / 2, c + t / 2, rm, y0=h0, y1=h1); face(k, 'W', b1, c - t / 2, c + t / 2, rm, y0=h0, y1=h1); plane(k, b0, c - t / 2, b1, c + t / 2, rm, h1, up=False); h0 > y0 + .01 and plane(k, b0, c - t / 2, b1, c + t / 2, rm, h0)
        else: face(k, 'S', b0, c - t / 2, c + t / 2, rm, y0=h0, y1=h1); face(k, 'N', b1, c - t / 2, c + t / 2, rm, y0=h0, y1=h1); plane(k, c - t / 2, b0, c + t / 2, b1, rm, h1, up=False); h0 > y0 + .01 and plane(k, c - t / 2, b0, c + t / 2, b1, rm, h0)
    for e in ends:
        a = a0 if e == '0' else a1; s = ('W' if e == '0' else 'E') if ax == 'x' else ('N' if e == '0' else 'S'); face(k, s, a, c - t / 2, c + t / 2, rm, y0=y0, y1=y1)
    if solid:
        cur = a0
        for h in sorted(holes) + [(a1, a1, 0, 0)]:
            if h[0] - cur > .02: q = (cur, c - t / 2, h[0], c + t / 2) if ax == 'x' else (c - t / 2, cur, c + t / 2, h[0]); k.solid((q[0], y0, q[1]), (q[2], y1, q[3]))
            if h[1] > h[0] and h[2] > y0 + .3: q = (h[0], c - t / 2, h[1], c + t / 2) if ax == 'x' else (c - t / 2, h[0], c + t / 2, h[1]); k.solid((q[0], y0, q[1]), (q[2], h[2], q[3]))
            cur = max(cur, h[1])
def skirt(k, side, c, a0, a1, gaps=(), h=.1, t=.012, mat='skirt', y=0):
    cur = a0
    for g0, g1 in sorted(gaps) + [(a1, a1)]:
        if g0 - cur > .02:
            with along(k, side, 0, c, y): s = 1 if side in 'SW' else -1; a, b = sorted((s * cur, s * g0)); k.box(a, 0, 0, b, h, t, mat, r=.003, lm=24, skip='zy')
        cur = max(cur, g1)
# ── glass ──
ST = (1.17, 1.235, 1.30, 1.365)                                                      # the three stripes, from the floor (his pictures of the lobby)
def stripes(k, x0, x1, z=.0045, y=ST, up=0.):
    y = [q + up for q in y]
    for m, a, b in (('sgreen', y[0], y[1]), ('sorange', y[1], y[2]), ('sblue', y[2], y[3])): k.quad((x0, a, z), (x1, a, z), (x1, b, z), (x0, b, z), m, lm=0)
def handle(k, x, z=0, y0=.72, y1=1.32):
    for s in (1, -1): k.cyl((x, y0, z + s * .05), (x, y1, z + s * .05), .016, 'chrome', n=10); [k.cyl((x, y, z), (x, y, z + s * .05), .009, 'chrome', n=6, caps=False) for y in (y0 + .1, y1 - .1)]
def patch(k, x0, x1, y0, y1): k.box(x0, y0, -.017, x1, y1, .017, 'chrome', r=.003, lm=0)
def glass(k, side, c, a0, a1, joints=(), doors=(), y1=3.0, top=True, frost=None, stripe=True, solid=True, wide=1.2, edge=True, H=2.25, up=0.):
    """a wall of clear sheets from a0 to a1 in the plane c. doors: (a0, a1, swing in degrees of its leaf, or of its two), H high; up: how much higher than elsewhere the stripes run; joints: where the sheets meet, else evenly; frost: (y0, y1) covered by stuck-on squares"""
    J = sorted(set([a0, a1, *(joints or np.linspace(a0, a1, max(2, round((a1 - a0) / wide) + 1))[1:-1]), *[q for d in doors for q in d[:2]]])); flip = side in 'NE'; m = lambda a: -a if flip else a
    with along(k, side, 0, c):
        for a, b in zip(J, J[1:]):
            door = next((d for d in doors if d[0] <= a + 1e-6 and d[1] >= b - 1e-6), None); x0, x1 = sorted((m(a), m(b))); lo = H if door else .0
            k.quad((x0, lo, 0), (x1, lo, 0), (x1, y1, 0), (x0, y1, 0), 'pane', lm=0)
            if not door:
                if stripe: stripes(k, x0 + .004, x1 - .004, up=up)
                if frost: k.quad((x0, frost[0], .004), (x1, frost[0], .004), (x1, frost[1], .004), (x0, frost[1], .004), 'frost', uv=[[x0, frost[0]], [x1, frost[0]], [x1, frost[1]], [x0, frost[1]]], lm=0)
        if edge: [k.box(m(a) - .0035, 0, -.006, m(a) + .0035, y1, .006, 'panedge', lm=0, skip='yY') for a in J if not any(d[0] < a < d[1] for d in doors)]
        x0, x1 = sorted((m(a0), m(a1))); top and k.box(x0, y1, -.035, x1, y1 + .05, .035, 'bulk', lm=0, skip='Y')
        for d in doors:
            n = len(d) - 2; w = (d[1] - d[0]) / n; k.box(*sorted((m(d[0]), m(d[1])))[:1], H - .004, -.006, sorted((m(d[0]), m(d[1])))[1], H + .004, .006, 'panedge', lm=0)
            for i in range(n):
                hinge = d[0] if i == 0 else d[1]; s = (1 if i == 0 else -1) * (-1 if flip else 1); sw = d[2 + i]
                patch(k, m(hinge) - .09, m(hinge) + .09, H + .005, H + .055)
                with k.at(m(hinge), 0, 0, ry=(0 if s > 0 else 180) + sw * (1 if s > 0 else -1)):
                    q = lambda a, b, y0, y_, mat, z=0: k.quad((a, y0, z), (b, y0, z), (b, y_, z), (a, y_, z), mat, lm=0)
                    q(.012, w - .006, .012, H - .01, 'pane'); stripe and stripes(k, .012, w - .006, up=up); patch(k, .012, .17, .012, .062); patch(k, .012, .17, H - .06, H - .01); k.box(w - .012, .012, -.005, w - .006, H - .01, .005, 'panedge', lm=0, skip='yY'); handle(k, w - .09)
    if solid:
        cur = a0
        for d in sorted(d for d in doors if any(d[2:])) + [(a1, a1)]:                  # (a door that stands shut stops him like the wall)
            if d[0] - cur > .02: q = (cur, c - .04, d[0], c + .04) if side in 'SN' else (c - .04, cur, c + .04, d[0]); k.solid((q[0], 0, q[1]), (q[2], 3, q[3]))
            cur = max(cur, d[1])
# ── doors ──
def leaf2(k, w, h, mat, light, t=.04, glassm='wpane', lever=None, rim=None):
    """a flush leaf, its hinge at x 0: light = (x0, y0, x1, y1), a pane let in; lever: x of its handle"""
    x0, y0, x1, y1 = light; m = rim or mat
    for s in (1, -1):
        with k.at(m=np.eye(4) if s > 0 else np.array([[-1, 0, 0, w], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1.]])): h_ = light if s > 0 else (w - x1, y0, w - x0, y1); k.panel((0, 0, t / 2), (1, 0, 0), (0, 1, 0), w, h, mat, [h_], turn=1); q = .018; [k.box(a, b, t / 2, c, d, t / 2 + .009, m, lm=0, r=.002, skip='z') for a, b, c, d in ((h_[0] - q, h_[1] - q, h_[2] + q, h_[1]), (h_[0] - q, h_[3], h_[2] + q, h_[3] + q), (h_[0] - q, h_[1], h_[0], h_[3]), (h_[2], h_[1], h_[2] + q, h_[3]))]
    k.quad((x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), glassm, lm=0); k.box(0, 0, -t / 2, w, h, t / 2, mat, skip='zZ', lm=0)
    for a, b in ((x0, x0), (x1, x1)): k.quad((a, y0, -t / 2), (a, y0, t / 2), (a, y1, t / 2), (a, y1, -t / 2), m, lm=0, two=True)
    if lever is not None:
        for s in (1, -1): k.box(lever - .02, .93, s * t / 2, lever + .02, 1.15, s * (t / 2 + .008), 'tin2', r=.003, lm=0); d = -1 if lever > w / 2 else 1; k.cyl((lever, 1.07, s * t / 2), (lever, 1.07, s * (t / 2 + .05)), .008, 'tin2', n=8, caps=False); k.tube([(lever, 1.07, s * (t / 2 + .05)), (lever + d * .12, 1.068, s * (t / 2 + .052))], .008, 'tin2', n=8)
def door2(k, side, a, c, t=.2, w=1.3, h=2.12, kind='y', open_=(0, 0), number=None, note=False, ny=2.42):
    """a double door in a wall of thickness t whose near face is c: its frame, its two leaves (open_: degrees, away from him who stands before it), the plate with the room's number. kind: y the yellow ones downstairs, b brown, u the brown ones upstairs with two tall strips of glass, p plain, g green"""
    mat, fr = dict(y=('ydoor', 'ydoor'), b=('bdoor', 'bdoor'), g=('gdoor', 'bdoor'), p=('bdoor2', 'bdoor2'), u=('bdoor', 'bdoor'))[kind]; lw = (w - .1) / 2; L = (.36, .92, .47, 1.86) if kind == 'y' else (.2, 1.42, .44, 1.78)
    with along(k, side, a, c):
        for x0, x1, y0, y1 in ((-w / 2 - .02, -w / 2 + .05, 0, h + .05), (w / 2 - .05, w / 2 + .02, 0, h + .05), (-w / 2 + .05, w / 2 - .05, h - .0, h + .05)): k.box(x0, y0, -t - .012, x1, y1, .012, fr, r=.004, grain='y' if y1 - y0 > x1 - x0 else 'x', lm=24)
        for s, o in ((1, open_[0]), (-1, open_[1])):
            with k.at(-s * (w / 2 - .05), .006, -.05): 
                if kind == 'p':                                                      # (two plain leaves with round knobs)
                    with k.at(ry=0 if s > 0 else 180): k.box(0, 0, -.02, lw - .003, h - .01, .02, mat, lm=24, r=.003); [k.ball(lw - .06, .98, s_ * .05, .026, 'chrome', 12, 8) for s_ in (1, -1)]
                    continue
                with k.at(ry=(0 if s > 0 else 180) + s * o): leaf2(k, lw - .003, h - .01, mat, (lw - L[2], L[1], lw - L[0], L[3]) if kind == 'y' else (lw / 2 - .10, 1.03, lw / 2 + .10, 1.85) if kind == 'u' else (lw / 2 - .12, L[1], lw / 2 + .12, L[3]), lever=lw - .06)
        k.quad((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, -t), (-w / 2, 0, -t), 'stairstone', lm=0)                                                                                    # (the sill)
        if not any(open_): k.quad((-w / 2, 0, -t + .004), (w / 2, 0, -t + .004), (w / 2, h, -t + .004), (-w / 2, h, -t + .004), 'behind', lm=0)      # (nothing is built behind a door that stands shut)
        if note: k.quad((-w * .36, 1.25, .001), (-w * .36 + .2, 1.25, .001), (-w * .36 + .2, 1.53, .001), (-w * .36, 1.53, .001), 'pa#f4f4f0', lm=0) if not open_[0] else None
        if number: k.quad((-.11, ny - .075, .006), (.11, ny - .075, .006), (.11, ny + .075, .006), (-.11, ny + .075, .006), number, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def solid_leaves(k, side, a, c, w=1.3, open_=(0, 0)):
    """shut leaves stop him"""
    if not any(open_):
        with along(k, side, a, c): k.solid((-w / 2, 0, -.12), (w / 2, 2.1, 0))
# ── light ──
def fitting(k, x, z, y, w=.6, l=.6, name='panel', mat='panel'):
    """a recessed fitting of three tubes over a grid of bright sheet, w by l"""
    q = .012; plane(k, x - w / 2, z - l / 2, x + w / 2, z + l / 2, 'white', y - .001, up=False, lm=0, holes=[(x - w / 2 + q, z - l / 2 + q, x + w / 2 - q, z + l / 2 - q)]); a, b, c, d = (x - w / 2 + q, y - .004, z - l / 2 + q), (x + w / 2 - q, y - .004, z - l / 2 + q), (x + w / 2 - q, y - .004, z + l / 2 - q), (x - w / 2 + q, y - .004, z + l / 2 - q); r = l / w; k.quad(a, b, c, d, mat, [[0, 0], [1, 0], [1, r], [0, r]] if r <= 1.01 else [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); name and k.lamp(name, 1, (x - w / 2 + q, y - .006, z - l / 2 + q), (w - 2 * q, 0, 0), (0, 0, l - 2 * q))
def spot(k, x, z, y, name='spot', on=True):
    with k.at(x, 0, z): k.lathe([(.085, y - .003), (.082, y - .010), (.062, y - .006), (.060, y - .001)], 'acwhite', 20); k.disc(.06, y - .002, 'spot' if on else 'mt#c9c9c2', 16, up=False)
    if on: k.lamp(name, 1, (x - .05, y - .007, z - .05), (.1, 0, 0), (0, 0, .1))
def cassette(k, x, z, y):
    """an air conditioner let into the ceiling"""
    with k.at(x, y, z):
        k.box(-.42, -.03, -.42, .42, 0, .42, 'acwhite', r=.012, skip='Y', lm=30); k.box(-.26, -.036, -.26, .26, -.03, .26, 'pl#d3d6d4', r=.004, lm=0, skip='Y'); [k.box(-.24, -.0365, -.22 + i * .05, .24, -.036, -.2 + i * .05, 'pl#9da2a2', lm=0, skip='Y') for i in range(9)]
        for s in (1, -1): k.box(-.3, -.031, s * .33 - .03, .3, -.029, s * .33 + .03, 'dark', lm=0); k.box(s * .33 - .03, -.031, -.3, s * .33 + .03, -.029, .3, 'dark', lm=0)
def wallfan(k, yaw=0):
    """an orbit fan under the ceiling, y 0"""
    k.cyl((0, 0, 0), (0, -.12, 0), .02, 'acwhite', n=10); k.ball(0, -.17, 0, .055, 'acwhite', 12, 8)
    with k.at(0, -.24, 0, rx=62, ry=yaw):
        for r, z in ((.2, .05), (.2, -.05), (.15, .075), (.15, -.075), (.07, .085)): k.tube([(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], .0028, 'acwhite', n=5, closed=True)
        for a in np.linspace(0, 2 * math.pi, 25)[:-1]: k.tube([(.05 * math.cos(a), .05 * math.sin(a), .088), (.15 * math.cos(a), .15 * math.sin(a), .075), (.2 * math.cos(a), .2 * math.sin(a), .05), (.2 * math.cos(a), .2 * math.sin(a), -.05), (.15 * math.cos(a), .15 * math.sin(a), -.075)], .0016, 'acwhite', n=4, caps=False)
        k.cyl((0, 0, -.03), (0, 0, .05), .045, 'acwhite', n=12)
        for i in range(3):
            with k.at(rz=120 * i): k.sheet(lambda u, v: (.04 + .145 * u, (v - .5) * (.05 + .10 * u), .02 - .05 * (v - .5)), 3, 2, 'mt#c9d6da', lm=0, two=True)
def boxfan(k):
    """a wall fan in its square case, its back to z 0, its middle at y 0"""
    k.box(-.2, -.2, 0, .2, .2, .09, 'acwhite', r=.02, skip='z', lm=0)
    with k.at(0, 0, .092, rx=90): k.disc(.16, 0, 'mt#b9bfc0', 24)
    [k.tube([(r * math.cos(a), r * math.sin(a), .098) for a in np.linspace(0, 2 * math.pi, 29)[:-1]], .003, 'acwhite', n=4, closed=True) for r in (.05, .08, .11, .14, .165)]; [k.cyl((.04 * math.cos(a), .04 * math.sin(a), .099), (.165 * math.cos(a), .165 * math.sin(a), .099), .0025, 'acwhite', n=4, caps=False) for a in np.linspace(0, 2 * math.pi, 13)[:-1]]
def speaker(k): k.box(-.11, -.17, .04, .11, .17, .24, 'speaker', r=.012); [k.cyl((0, y, .238), (0, y, .246), r, 'pl#2c2d30', n=18) for y, r in ((-.05, .075), (.09, .04))]; k.box(-.03, -.03, 0, .03, .03, .05, 'blacksteel', lm=0)
def clock(k, r=.15, t=(8, 40)):
    with k.at(rx=90): k.lathe([(r, 0), (r * 1.06, .008), (r * 1.06, .03), (r * .98, .04), (r * .96, .03)], 'blacksteel', 32)
    a = np.linspace(0, 2 * math.pi, 33)[:-1]; c, s = np.cos(a), np.sin(a); k.add(np.stack([c * r * .97, s * r * .97, np.full(32, .028)], 1), np.tile([0, 0, 1], (32, 1)), np.stack([.5 + c * .485, .5 + s * .485], 1), [[0, i, i + 1] for i in range(1, 31)], 'dial', lm=0)
    for a, l, w in ((-(t[0] % 12 + t[1] / 60) * 30, .5, .009), (-t[1] * 6, .76, .006)):
        with k.at(0, 0, .031, rz=a): k.box(-w / 2, -r * .1, 0, w / 2, r * l, .002, 'blacksteel', lm=0)
def blinds(k, w, h, y=0, open_=0., seed=1, mat='blind', tw=18):
    """upright slats before a window: from x 0 to w, hung from y h down to y; open_: the share drawn aside"""
    g = R(seed); n = max(3, int(w * (1 - open_) / .085)); P_, N_, U_, T_ = [], [], [], []; xs = np.linspace(.045, w * (1 - open_) - .045, n)
    for i, x in enumerate(xs):
        a = math.radians(tw + g.normal(0, tw / 2)); d = np.array([math.cos(a), 0, math.sin(a)]) * (.0445 if tw > 10 else .049); q = len(P_); nn = np.array([-math.sin(a), 0, math.cos(a)]); sway = g.normal(0, .004); m = 5
        for j in range(m + 1): yy = y + (h - y) * j / m; P_ += [np.array([x, yy, sway * (1 - j / m)]) - d, np.array([x, yy, sway * (1 - j / m)]) + d]; N_ += [nn, nn]; U_ += [((i % 8 + .02) * .09, yy), ((i % 8 + .98) * .09, yy)]
        T_ += [t for j in range(m) for t in ([q + 2 * j, q + 2 * j + 1, q + 2 * j + 3], [q + 2 * j, q + 2 * j + 3, q + 2 * j + 2])]
    k.add(P_, N_, U_, T_, mat, lm=0); k.box(0, h, -.02, w, h + .035, .02, 'alu', lm=0)
def window(k, w, y0, y1, cols=3, trans=None, mat='aluw', t=.055, d=.06, ob='wpane'):
    """an outside window in its opening from x 0 to w, in the plane z 0"""
    b = lambda *q: k.box(*q, mat, lm=0); b(0, y0, -d / 2, t, y1, d / 2); b(w - t, y0, -d / 2, w, y1, d / 2); b(t, y1 - t, -d / 2, w - t, y1, d / 2); b(t, y0, -d / 2, w - t, y0 + t, d / 2); cw = (w - t) / cols; [b(i * cw, y0 + t, -d / 2, i * cw + t, y1 - t, d / 2) for i in range(1, cols)]
    if trans: b(t, trans - t / 2, -d / 2, w - t, trans + t / 2, d / 2)
    k.quad((t, y0 + t, 0), (w - t, y0 + t, 0), (w - t, y1 - t, 0), (t, y1 - t, 0), ob, lm=0)
def picture(k, w, h, pic, y=0, d=.02, frame='blacksteel', rim=.0):
    """a picture, a board: its middle at x 0, its foot at y"""
    k.box(-w / 2 - rim, y - rim, 0, w / 2 + rim, y + h + rim, d, frame, lm=0, skip='z', r=.003); k.quad((-w / 2, y, d + .001), (w / 2, y, d + .001), (w / 2, y + h, d + .001), (-w / 2, y + h, d + .001), pic, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=24)
def noticeboard(k, w=2.4, h=1.2, y=.95, pic='board1', panes=2):
    k.box(-w / 2 - .03, y - .03, 0, w / 2 + .03, y + h + .03, .05, 'tin2', r=.006, lm=0, skip='z'); k.quad((-w / 2, y, .0505), (w / 2, y, .0505), (w / 2, y + h, .0505), (-w / 2, y + h, .0505), pic, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=30); k.quad((-w / 2, y, .058), (w / 2, y, .058), (w / 2, y + h, .058), (-w / 2, y + h, .058), 'wpane', lm=0); [k.box(-w / 2 + i * w / panes - .012, y, .05, -w / 2 + i * w / panes + .012, y + h, .064, 'tin2', lm=0) for i in range(1, panes)]
def hung(k, w, h, y, pic, back=None, top=3.14, d=.012):
    """a sign on two wires from the ceiling: its middle at x 0, its foot at y; read from both sides"""
    k.box(-w / 2, y, -d / 2, w / 2, y + h, d / 2, 'pl#1d2c50', lm=0, skip='zZ'); [k.quad((-s * w / 2, y, s * d / 2), (s * w / 2, y, s * d / 2), (s * w / 2, y + h, s * d / 2), (-s * w / 2, y + h, s * d / 2), pic, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0) for s in (1, -1)]; [k.cyl((x, y + h, 0), (x, top, 0), .0018, 'blacksteel', n=4, caps=False) for x in (-w * .36, w * .36)]
def extinguisher(k, h=.5, r=.075, c='extinguisher'):
    k.lathe([(r * .9, 0), (r, .02), (r, h * .74), (r * .72, h * .86), (r * .3, h * .9), (r * .3, h * .94)], c, 16); k.box(-.02, h * .92, -.03, .03, h, .03, 'blacksteel', lm=0); k.tube([(.02, h * .93, .02), (r * 1.2, h * .8, .04), (r * 1.25, h * .45, .04), (r * 1.1, h * .2, .05)], .009, 'blacksteel', n=6); k.lathe([(r * 1.01, h * .28), (r * 1.01, h * .55)], 'pa#e8c23a', 16, a0=-160, a1=-20)
