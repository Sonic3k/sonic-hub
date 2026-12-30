"""The carving on the head of the great mirror, as a height for every spot: read off three photographs (23/1/2012 twice, 16/2/2014). A leaf at the north, 15 cm wide and 4 cm high; a round bunch, 32 cm wide and 11 cm high, a flower in its middle, pointed lobes to the north of it, a broad leaf bent over it to the south, two curls
under it with daylight in them; another leaf at the south; beyond that the frame is plain. Metres; x along the frame from its middle toward the south, y up from its top edge. pics_feast.py draws it, house_set.py bends a net after it."""
import math, numpy as np
X0, X1, Y0, Y1 = -.350, .280, -.032, .126; TALL = .026
def heights(w=1260):
    """(height above the frame's face in metres, how much of each spot is wood), w dots wide, y down"""
    h = int(round(w * (Y1 - Y0) / (X1 - X0))); x, y = np.meshgrid(X0 + (np.arange(w) + .5) * (X1 - X0) / w, Y1 - (np.arange(h) + .5) * (Y1 - Y0) / h); H = np.full((h, w), -1.)
    def lump(cx, cy, a, b, t, base, amp, p=.55):
        c, s = math.cos(t), math.sin(t); u, v = (x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c; d = 1 - (u / a) ** 2 - (v / b) ** 2; on = d > 0; H[on] = np.maximum(H[on], base + amp * d[on] ** p - .0022 * np.exp(-(v[on] / (b * .13)) ** 2) * (d[on] > .12))      # (a rib's groove down its middle)
    def blade(cx, cy, L, wd, t, base, amp, bend=0.):
        """a lobe with a point: a row of lumps that narrows to its tip"""
        for q in np.linspace(0, 1, 9): k = wd * (1 - q ** 3.2) * (.80 + .50 * math.sin(math.pi * min(q * 1.15, 1))) + .0022; a = t + bend * q; lump(cx + math.cos(t + bend * q * .5) * L * q, cy + math.sin(t + bend * q * .5) * L * q, L * .13 + k * .5, k, a, base + .003 * math.sin(q * 3), amp * (1 - .45 * q))
    def leaf(cx, cy, L, t, base, n=4, side=1):
        """an acanthus: lobes that fan out from a stem, each lying over the next"""
        for i in range(n): f = i / (n - 1); a = t + side * (f - .5) * 1.75; blade(cx + math.cos(a) * L * .10, cy + math.sin(a) * L * .10, L * (.92 - .30 * abs(f - .45) * 2), L * .150, a, base + .002 * (n - i), .008, side * .25 * (f - .5))
        lump(cx, cy, L * .30, L * .24, t, base + .003, .008)
    def flower(cx, cy, r, base, n=6, t=.3):
        for m, f, e in ((n, .62, 0.), (n - 1, .34, .003)):
            for i in range(m): a = t + i / m * 6.283 + (.5 if m < n else 0); lump(cx + math.cos(a) * r * f, cy + math.sin(a) * r * f, r * .42, r * .33, a, base + e, .0065)
        lump(cx, cy, r * .20, r * .20, 0, base + .007, .005)
    def curl(cx, cy, R, r, a0, a1, base, amp=.008):
        for a in np.linspace(a0, a1, 22): lump(cx + math.cos(a) * R, cy + math.sin(a) * R, r * 1.25, r, a + 1.571, base, amp)
    leaf(-.235, .004, .062, 2.35, .002); [blade(-.215 + .012 * i, -.004, .042, .008, a, .003, .006) for i, a in enumerate((3.35, -.5, -.2))]; blade(-.190, .002, .050, .0085, .10, .003, .006, -.4)          # the northern leaf
    curl(-.150, .010, .013, .0062, -.6, 4.4, .003); curl(.006, .0125, .0145, .0058, -.4, 4.3, .004); curl(.052, .0115, .0130, .0056, -1.0, 3.7, .004); blade(-.145, -.006, .075, .010, -.12, .002, .006); blade(-.020, -.008, .12, .009, .02, .002, .006)
    leaf(-.118, .050, .082, 2.75, .006, 5); leaf(-.085, .070, .060, 1.95, .007, 4); [blade(-.095 + .020 * i, .020, .050, .011, a, .005, .008) for i, a in enumerate((3.5, 2.9, 4.4, -.4, .1))]                       # the bunch, its lobes to the north
    for q in np.linspace(0, 1, 15): a = 1.75 - q * 1.95; lump(-.035 + math.cos(a) * .088, .024 + math.sin(a) * .080, .026, .021 * (1 - .35 * abs(q - .4)), a - 1.571, .008, .009)                                     # the broad leaf bent over it
    lump(-.045, .050, .072, .040, .2, .001, .004); lump(-.105, .030, .040, .022, .3, .001, .004); lump(.030, .044, .036, .020, 1.2, .001, .004)                    # (what lies behind them)
    flower(-.045, .052, .042, .012); flower(.022, .046, .026, .010, 5, .8); flower(-.100, .034, .024, .010, 5, .1); [lump(-.045 + math.cos(a) * .052, .050 + math.sin(a) * .046, .011, .008, a, .009, .007) for a in np.arange(9) * .698]
    leaf(.150, .004, .070, 2.30, .003, 4); blade(.165, .006, .080, .013, .02, .003, .008, -.25); blade(.150, -.006, .060, .010, -.30, .002, .006); [lump(.120 + .02 * i, .000, .014, .009, .4 * i, .003, .006) for i in range(4)]            # the southern leaf
    return np.maximum(H, 0.), (H > -.5).astype(np.float32)
