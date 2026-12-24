"""The ground of a square: carriageways with their corners rounded, the walks beside them out to the house fronts, what lies between two roadways, water, green; as outlines cut to the square"""
import numpy as np, shapely; from shapely.geometry import Polygon, LineString, box as sbox; from shapely.ops import unary_union
WALK = dict(big=(4.2, 9.), mid=(3., 6.5), small=(1.8, 4.5), alley=(0, 0))                 # a walk's width where no house says it, and the most it may have
def smooth(a, n):
    if len(a) < 3: return a
    k = min(n, len(a) - (1 - len(a) % 2)); k = max(1, k | 1); p = np.pad(a, k // 2, mode='edge'); w = np.lib.stride_tricks.sliding_window_view(p, k); m = np.median(w, 1); p = np.pad(m, k // 2, mode='edge'); return np.lib.stride_tricks.sliding_window_view(p, k).mean(1)
def widths(o, L, R):
    """the carriageway's half width and, metre by metre, how far the walk reaches on either side: from what stands there"""
    w = o['w0']; f = []
    for d, ix, c, dep, ot in (L, R): f.append(np.where(c == 0, d, np.nan))
    if o['kind'] in ('small', 'mid') and not o['one']:
        with np.errstate(all='ignore'): t = f[0] + f[1]; t = t[~np.isnan(t)]
        if len(t) > 12: C = np.percentile(t, 30); w = min(max(w, C * .62), C - 2.4, w * 1.35) if C > 6 else max(2.6, C - .8)
    if o['kind'] == 'alley':
        t = f[0] + f[1]; t = t[~np.isnan(t)]; w = float(np.clip(np.percentile(t, 25) if len(t) > 4 else w, 1.3, 7.)); return w / 2, None, None
    lo, hi = WALK[o['kind']]; ou = []
    for d in f: q = np.where(np.isnan(d), w / 2 + lo, np.clip(d + .15, w / 2 + .6, w / 2 + hi)); ou.append(smooth(q, 9))
    return w / 2, ou[0], ou[1]
def strip(q, t, a, b, side):
    """the band beside a way from a to b metres off its middle (numbers or one a point)"""
    n = np.stack([-t[:, 1], t[:, 0]], 1) * side; P = np.r_[q + n * np.broadcast_to(a, len(q))[:, None], (q + n * np.broadcast_to(b, len(q))[:, None])[::-1]]; g = Polygon(P); return g if g.is_valid else g.buffer(0)
def rings(g, tol=.06, least=.4):
    o = []
    for p in ([g] if g.geom_type == 'Polygon' else [x for x in getattr(g, 'geoms', []) if x.geom_type == 'Polygon']):
        p = p.simplify(tol)
        if p.is_empty or p.area < least or p.geom_type != 'Polygon': continue
        o.append([np.array(p.exterior.coords)[:-1]] + [np.array(r.coords)[:-1] for r in p.interiors if Polygon(r).area > .3])
    return o
def corners(u, r):
    """the inner corners where streets meet, rounded: what a closing fills, but for the long gaps between two roadways"""
    c = u.buffer(r, quad_segs=5).buffer(-r, quad_segs=5).difference(u.buffer(.01)); g = [p for p in ([c] if c.geom_type == 'Polygon' else getattr(c, 'geoms', [])) if p.geom_type == 'Polygon' and .15 < p.area < r * r * 1.1]; return unary_union([u] + [p.buffer(.03) for p in g]) if g else u
