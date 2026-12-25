"""the striped cloth at every window (photographs of 4/7/2014, the films of 12/2/2023): a scalloped head, and behind it the blind itself, drawn up or let down on its battens"""
from nhkitchen import *
BT = .385                                                                              # from batten to batten
def waves(s, c0, unit):
    """how low the head's edge hangs, 0 … 1: points at c0, c0 + unit, …, a hump at either side of each and a long dip between"""
    t = np.abs((s - c0) / unit - np.round((s - c0) / unit)); return np.where(t < .165, 1 - np.sin(np.pi / 2 * t / .165), (1 - np.cos(np.pi * np.clip((t - .165) / .30, 0, 1))) / 2)
def pelmet(k, to, L, top, c0, unit, u0=0., lo=.258, hi=.205, mat='stripes'):
    """to(s, y, d): the point s along the wall, y high, d before it; u0: where the cloth's navy stripe begins"""
    S = np.array(sorted({round(float(v), 4) for v in (*np.linspace(0, L, int(L / .035) + 2), *(c0 + i * unit + e for i in range(-6, 7) for e in (-.02, -.008, 0, .008, .02))) if 0 <= v <= L})); V = np.array([0, .10, .35, .68, 1.]); s, v = np.meshgrid(S, V); y = top - (hi + (lo - hi) * waves(s, c0, unit)) * (1 - v)
    k.net(to(s, y, .046 + .005 * np.sin(s * 17 + 1) * (1 - v) + .004 * (1 - v)), mat, lm=56, two=True, uv=np.stack([s - u0, y], 2)); e = top - (hi + (lo - hi) * waves(S, c0, unit)); q, v = np.meshgrid(S, np.array([0., 1.])); k.net(to(q, e[None] + .0045 * v - .001, .0525 + .005 * np.sin(q * 17 + 1)), 'cl#6f675f', lm=0, two=True); a, b = to(0., top, .0), to(L, top + .012, .050); k.box(*np.minimum(a, b), *np.maximum(a, b), 'white', r=.002, lm=0)
def drawnup(k, to, L, top, low, u0=0., mat='stripesv', tilt=0., lift=0.):
    """the blind gathered up behind its head: what shows of it is the last fold"""
    S = np.linspace(0, L, int(L / .06) + 2); P = np.array([(.030, -.03), (.033, -low + .075), (.030, -low + .046), (.041, -low + .043), (.040, -low), (.024, -low - .002), (.012, -low + .07)])[::-1] + [lift, 0.]; i, s = np.meshgrid(np.arange(len(P)), S, indexing='ij'); d, y = P[i, 0], top + P[i, 1] + .003 * np.sin(s * 9 + i) + tilt * (s / L - .5) * (P[i, 1] < -.05); k.net(to(s, y, d), mat, lm=40, two=True, uv=np.stack([s - u0, y], 2))
def letdown(k, to, L, top, f0, f1=None, u0=0., mat='stripesl', d=.030, slack=0., lm=48, rod='cl#40332f'):
    """let down before the glass: flat cloth, a batten sewn in every BT of its height; its foot at f0 (s = 0) and f1 (s = L); slack: how much it bellies between them"""
    f1 = f0 if f1 is None else f1; foot = lambda s: f0 + (f1 - f0) * s / L; S = np.linspace(0, L, max(6, int(L / .10))); h = top - max(f0, f1); V = np.array(sorted({*np.linspace(0, h, int(h / .055)), *(i * BT for i in range(int(h / BT) + 1))})); s, v = np.meshgrid(S, V); y = foot(s) + v * (top - foot(s)) / h; b = np.abs(np.sin(v / BT * np.pi)); k.net(to(s, y, d + (.004 + slack) * b * b + .003 * np.sin(s * 11 + 1) * (1 - v / h) + slack * .5 * np.sin(s * 7 + v * 5) * b), mat, lm=lm, two=True, uv=np.stack([s - u0, y], 2))
    for i in range(1, int((h - .05) / BT) + 1):
        a, b_ = (to(q, float(foot(q)) + i * BT * (top - float(foot(q))) / h, d + .006) for q in (.008, L - .008))
        if rod: k.cyl(a, b_, .0042, rod, n=6, caps=False)
def slack(k, to, L, top, h0, h1, u0=0., mat='stripesl', d=.030):
    """half drawn up and hanging in slack folds, one end lower: h0 below the top at s = 0, h1 at s = L"""
    s, v = np.meshgrid(np.linspace(0, L, 26), np.linspace(0, 1, 34)); h = h0 + (h1 - h0) * s / L; k.net(to(s, top - h * (1 - v) - .030 * np.sin(np.pi * s / L) * (1 - v) + .009 * np.sin(v * 24 + s * 5) * (1 - v), d + .026 * np.abs(np.sin(v * 11 + s * 1.3)) * (1 - .5 * v)), mat, lm=46, two=True, uv=np.stack([s - u0 + .012 * np.sin(v * 9), v * h], 2))
# where the head of each of the hall's two glass walls has its points, and its stripes (measured from the photographs): (first point, unit, navy) along the cloth from its end toward the sofa
HALL = {'dining': (3.93 - 3.36, .935, 3.93 - 3.77), 'living': (8.14 - 7.81, .80, 8.14 - 8.07)}
BAYS = {'dining': ((2.99, 3.91), (2.03, 2.97), (1.08, 2.01), (.13, 1.06)), 'living': ((7.35, 8.12), (6.53, 7.33), (5.71, 6.51), (4.95, 5.69))}      # each glass wall's four blinds, from the sofa's end on
def glass(z1): return lambda s, y, d: np.stack(np.broadcast_arrays(np.asarray(d, float), y, z1 - np.asarray(s)), -1)
