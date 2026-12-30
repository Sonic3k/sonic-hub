"""The carving on the front of the great black cabinet of 1998 to 2002, as a height for every spot: seen behind the feast of 2002, and measured there (its middle bay 47 cm wide, the row of drawers 1.02 to 1.11 m up, the niche 1.27 to 1.42 m, 1.60 m to the top).
What the boys and the woman hide is made like what shows on the other side. Metres; pics_feast.py draws it, house_things.py sets it on the cabinet."""
import math, numpy as np, cv2
PPM = 1000; W, H = 960, 800
CELL = dict(door=(0, 0, .205, .800), vine=(.210, 0, .170, .800), wide=(.384, 0, .440, .280), side=(.828, 0, .128, .250), strip=(.384, .290, .380, .054), drawer=(.384, .350, .330, .083), knob=(.720, .350, .088, .083), swag=(.384, .440, .420, .048))
def uv(n, u=0., v=0.): x, y, w, h = CELL[n]; return (x * PPM + 1 + u * (w * PPM - 2)) / W, 1 - (y * PPM + 1 + (1 - v) * (h * PPM - 2)) / H
class Carve:
    def __init__(s, w, h): s.w, s.h = w, h; s.x, s.y = np.meshgrid((np.arange(round(w * PPM)) + .5) / PPM, h - (np.arange(round(h * PPM)) + .5) / PPM); s.H = np.zeros(s.x.shape)
    def lump(s, cx, cy, a, b, t, base, amp, p=.55):
        r = max(a, b); i0, i1 = [int(np.clip(q * PPM, 0, s.H.shape[1])) for q in (cx - r, cx + r + .002)]; j0, j1 = [int(np.clip((s.h - q) * PPM, 0, s.H.shape[0])) for q in (cy + r + .002, cy - r)]
        if i1 <= i0 or j1 <= j0: return
        Z = np.s_[j0:j1, i0:i1]; c, n = math.cos(t), math.sin(t); u, v = (s.x[Z] - cx) * c + (s.y[Z] - cy) * n, -(s.x[Z] - cx) * n + (s.y[Z] - cy) * c; d = 1 - (u / a) ** 2 - (v / b) ** 2; on = d > 0; q = s.H[Z]; q[on] = np.maximum(q[on], base + amp * d[on] ** p)
    def blade(s, cx, cy, L, wd, t, base, amp, bend=0.):
        for q in np.linspace(0, 1, 11): k = wd * (1 - q ** 3.) * (.75 + .50 * math.sin(math.pi * min(q * 1.15, 1))) + .0012; a = t + bend * q * .5; s.lump(cx + math.cos(a) * L * q, cy + math.sin(a) * L * q, k * 1.3 + L / 22, k, t + bend * q, base, amp * (1 - .4 * q))
    def leaf(s, cx, cy, L, t, base=.001, n=5):
        for i in range(n): f = i / (n - 1) - .5; s.blade(cx, cy, L * (1 - .55 * abs(f) * 2), L * .13, t + f * 1.9, base, .0045, f * .8)
    def flower(s, cx, cy, r, n=6, t=.3, base=.003):
        for m, f, e, z in ((n, .64, 0., .40), (n, .34, .002, .30)): [s.lump(cx + math.cos(t + i / m * 6.283 + (.5 if e else 0)) * r * f, cy + math.sin(t + i / m * 6.283 + (.5 if e else 0)) * r * f, r * z, r * z * .82, t + i / m * 6.283 + (.5 if e else 0), base + e, .0045) for i in range(m)]
        s.lump(cx, cy, r * .20, r * .20, 0, base + .005, .003)
    def curl(s, cx, cy, R, wd, a0, turns, base=.001, amp=.0045, way=1):
        """a tendril wound into itself"""
        n = int(26 * abs(turns)) + 6
        for q in np.linspace(0, 1, n): r = R * (1 - .80 * q); a = a0 + way * turns * 6.283 * q; s.lump(cx + math.cos(a) * r, cy + math.sin(a) * r, wd * 1.3, wd * (1 - .25 * q), a + 1.571, base, amp)
        s.lump(cx, cy, wd * 1.5, wd * 1.5, 0, base, amp * 1.2)
    def rib(s, P, wd, base=0., amp=.0035):
        m = np.ones(s.H.shape, np.uint8); [cv2.line(m, (int(a[0] * PPM), int((s.h - a[1]) * PPM)), (int(b[0] * PPM), int((s.h - b[1]) * PPM)), 0, 1) for a, b in zip(P[:-1], P[1:])]; d = 1 - (cv2.distanceTransform(m, cv2.DIST_L2, 5) / (wd * PPM)) ** 2; on = d > 0; s.H[on] = np.maximum(s.H[on], base + amp * d[on] ** .45)
    def frame(s, e, wd=.0035, amp=.004): s.rib([(e, e), (s.w - e, e), (s.w - e, s.h - e), (e, s.h - e), (e, e)], wd, 0, amp)
    def key(s, x, y, a, fx=1, fy=1, wd=.0024):
        """a square key, wound inward"""
        s.rib([(x + fx * a * p, y + fy * a * q) for p, q in ((0, 0), (0, 1), (1, 1), (1, .28), (.34, .28), (.34, .68), (.66, .68), (.66, .50))], wd)
def heights():
    A = np.zeros((H, W)); put = lambda n, c: A.__setitem__(np.s_[round(CELL[n][1] * PPM):round(CELL[n][1] * PPM) + c.H.shape[0], round(CELL[n][0] * PPM):round(CELL[n][0] * PPM) + c.H.shape[1]], c.H); new = lambda n: Carve(*CELL[n][2:])
    c = new('door'); c.frame(.004); c.frame(.017, .0022, .0025)                                 # a leaf of the doors: its inner edge to the right; keys down the outer side, half a wreath of flowers above and one below
    for cy in (.635, .175):
        for i, a in enumerate(np.linspace(1.72, 4.56, 6)): c.flower(.186 + math.cos(a) * .098, cy + math.sin(a) * .098, .026 if i % 2 else .031, 6, a); c.leaf(.186 + math.cos(a + .26) * .110, cy + math.sin(a + .26) * .110, .034, a + .9); c.leaf(.186 + math.cos(a - .24) * .080, cy + math.sin(a - .24) * .080, .030, a - 2.2)
        c.flower(.186, cy, .044, 7, .2); [c.curl(.186 + math.cos(a) * .060, cy + math.sin(a) * .060, .012, .0032, a, 1.1) for a in (2.2, 3.14, 4.1)]
    for y, f in ((.735, 1), (.700, -1), (.545, 1), (.510, -1), (.405, 1), (.370, -1), (.290, 1), (.255, -1), (.100, 1), (.062, -1)): c.key(.030, y, .030, 1, f); c.rib([(.030, y), (.030, y - f * .018)], .0024)
    for x in (.078, .118): c.key(x, .772, .030, 1, -1); c.key(x, .030, .030, 1, 1)
    c.rib([(.074, .470), (.180, .470)], .0024); c.rib([(.074, .340), (.180, .340)], .0024); c.leaf(.140, .405, .046, .2); c.leaf(.140, .405, .046, 3.4); c.flower(.140, .405, .026); put('door', c)
    c = new('vine'); c.frame(.004); c.frame(.015, .0022, .0025); c.rib([(.085 + .030 * math.sin(q * 11), .04 + q * .70) for q in np.linspace(0, 1, 60)], .0036)      # a flowering bough climbing the side
    for i, y in enumerate((.085, .205, .325, .450, .575, .700)): s = 1 if i % 2 else -1; c.flower(.085 + s * .022, y, .041, 7, i); [c.leaf(.085 - s * .012, y + e, .046, (0 if s < 0 else 3.14) + t) for e, t in ((.050, .5), (-.036, -.5), (.012, 0.))]; c.curl(.085 + s * .042, y + .060, .014, .0030, 0, 1.3, way=s)
    put('vine', c)
    c = new('wide'); c.frame(.004); c.frame(.016, .0022, .0025)
    for x, y, r, t in ((.130, .150, .052, .2), (.312, .130, .058, .9), (.222, .205, .036, .4), (.060, .080, .030, .1), (.385, .215, .032, .7), (.205, .066, .032, .5)): c.flower(x, y, r, 7, t); [c.leaf(x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0, .042, a) for a in np.arange(4) * 1.571 + t]
    for x, y, w in ((.052, .222, 1), (.170, .245, -1), (.292, .238, 1), (.392, .060, -1), (.262, .050, 1), (.122, .048, -1)): c.curl(x, y, .021, .0036, 1.0, 1.4, way=w)
    put('wide', c)
    c = new('side'); c.frame(.004); c.frame(.013, .0020, .0025); cx, cy = .064, .140; c.lump(cx, cy, .034, .046, 0, 0, .0075, .25); d = 1 - ((c.x - cx) / .026) ** 2 - ((c.y - cy) / .038) ** 2; c.H[d > 0] = .0018 + .0030 * d[d > 0] ** .5      # a smooth oval in a rim, leaves over and under it
    for y, t in ((.206, 1.571), (.070, -1.571)): c.flower(cx, y, .022, 6, .3); [c.leaf(cx + s * .012, y, .040, t + s * .75) for s in (-1, 1)]; [c.curl(cx + s * .034, y - math.copysign(.016, t), .0115, .0028, 1.57 - s * 1.57, 1.2, way=s) for s in (-1, 1)]
    [c.leaf(.020 if s < 0 else .108, cy + e, .022, 1.571 * (1 if e > 0 else -1), n=3) for s in (-1, 1) for e in (.03, -.03)]; put('side', c)
    c = new('strip'); c.frame(.004, .0030); [c.lump(.030 + i * .0457, .027, .0165, .0155, 0, 0, .0055) or c.lump(.030 + i * .0457, .027, .0075, .0075, 0, .003, .005) for i in range(8)]; [c.lump(.053 + i * .0457, .027, .0055, .0120, 0, 0, .0050) for i in range(7)]; put('strip', c)
    c = new('drawer'); c.frame(.004, .0032); c.rib([(.022 + q * .286, .0415 + .012 * math.sin(q * 18.85)) for q in np.linspace(0, 1, 70)], .0030); [c.curl(.045 + i * .048, .0415 + (.010 if i % 2 else -.010), .0165, .0030, 0, 1.4, way=1 if i % 2 else -1) for i in range(6)]; c.flower(.165, .0415, .022, 6); [c.leaf(.069 + i * .048, .0415, .024, 1.571 if i % 2 else -1.571, n=3) for i in (0, 1, 3, 4)]; put('drawer', c)
    c = new('knob'); c.frame(.004, .0032); c.flower(.044, .0415, .026, 6); [c.leaf(.044 + math.cos(a) * .018, .0415 + math.sin(a) * .018, .022, a, n=3) for a in np.arange(4) * 1.571 + .785]; put('knob', c)
    c = new('swag')                                                                            # what hangs from the head of the niche: scrolls, longest in the middle and at the ends
    for x, w in ((.050, 1), (.120, -1), (.180, 1), (.240, -1), (.300, 1), (.370, -1)): c.curl(x, .026, .018, .0040, 1.57, 1.3, way=w)
    [c.leaf(x, .036, .034, -1.571, n=5) for x in (.012, .085, .210, .335, .408)]; c.rib([(0, .044), (.42, .044)], .0030); put('swag', c); return A
