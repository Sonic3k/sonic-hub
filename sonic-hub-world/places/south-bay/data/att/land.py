"""Ground for a kit: pieces cut along a net so that they follow the land, bars that lean, strips along a line.
    from land import drape; drape(g, polygon, 'grass', h)          # h(x, z) → the ground's height, arrays in, arrays out"""
import numpy as np, math
from shapely.geometry import Polygon, LineString, box as Box
from shapely import prepared
import mapbox_earcut as E
def tri(p):
    """a polygon with holes → its points and triangles, seen from above"""
    p = p if isinstance(p, Polygon) else Polygon(p); R = [np.array(p.exterior.coords)[:-1, :2]] + [np.array(r.coords)[:-1, :2] for r in p.interiors]; V = np.concatenate(R); T = E.triangulate_float64(V, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int)
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s > 0] = T[s > 0][:, ::-1]; return V, T
def cut(poly, cell):
    """the polygon in pieces no larger than a cell of the net, its points shared → points (n, 2), triangles"""
    poly = poly if hasattr(poly, 'geom_type') else Polygon(poly); poly = poly.buffer(0); V, T, key = [], [], {}
    if poly.is_empty: return np.zeros((0, 2)), np.zeros((0, 3), int)
    X0, Z0, X1, Z1 = poly.bounds; pr = prepared.prep(poly)
    for i in range(int(X0 // cell), int(X1 // cell) + 1):
        for j in range(int(Z0 // cell), int(Z1 // cell) + 1):
            c = Box(i * cell, j * cell, (i + 1) * cell, (j + 1) * cell)
            if not pr.intersects(c): continue
            k = c if pr.contains(c) else poly.intersection(c)
            for a in (k.geoms if hasattr(k, 'geoms') else [k]):
                if a.geom_type != 'Polygon' or a.area < 1e-5: continue
                v, t = tri(a); ids = []
                for x, z in v:
                    q = (round(x, 3), round(z, 3))
                    if q not in key: key[q] = len(V); V.append((x, z))
                    ids.append(key[q])
                T += [[ids[n] for n in r] for r in t]
    return np.array(V, float), np.array(T, int)
def drape(g, poly, mat, h, dy=0., cell=3., lm=6, uv=None, tint=None, chart=60.):
    """a piece of ground over the land; charts no wider than `chart` metres (a map page holds 2048 dots). tint(x, z) → (n, 3) or (n,): how much lighter each point is"""
    poly = poly if hasattr(poly, 'geom_type') else Polygon(poly); X0, Z0, X1, Z1 = poly.bounds; nx, nz = max(1, int(math.ceil((X1 - X0) / chart))), max(1, int(math.ceil((Z1 - Z0) / chart)))
    for i in range(nx):
        for j in range(nz):
            q = poly if nx * nz == 1 else poly.intersection(Box(*(cell * round(v / cell) if 0 < k < n else v + (-1 if k == 0 else 1) for v, k, n in ((X0 + (X1 - X0) * i / nx, i, nx), (Z0 + (Z1 - Z0) * j / nz, j, nz), (X0 + (X1 - X0) * (i + 1) / nx, i + 1, nx), (Z0 + (Z1 - Z0) * (j + 1) / nz, j + 1, nz)))))
            V, T = cut(q, cell)
            if not len(T): continue
            x, z, e = V[:, 0], V[:, 1], .4; N = np.stack([-(h(x + e, z) - h(x - e, z)) / 2 / e, np.ones(len(V)), -(h(x, z + e) - h(x, z - e)) / 2 / e], 1); g.add(np.stack([x, h(x, z) + dy, z], 1), N, V if uv is None else uv(V), T, mat, V, lm)
            if tint is not None: t = np.asarray(tint(x, z), float); g.K[-1] = g.K[-1] * (t if t.ndim == 2 else t[:, None])
def bar(p, r, hw, hh):
    """a bar of four sides from p to r, its height upright, as kit.add's first arguments"""
    p, r = np.array(p, float), np.array(r, float); d = r - p; d /= np.linalg.norm(d); s = np.cross(d, [0, 1, 0]); s /= np.linalg.norm(s); u = np.cross(s, d); P, N, U, T = [], [], [], []
    for n, a in ((s, u), (u, -s), (-s, -u), (-u, s)):
        w, k = (hw, hh) if abs(n @ s) > .5 else (hh, hw); c = [p + n * w - a * k, r + n * w - a * k, r + n * w + a * k, p + n * w + a * k]
        if np.cross(c[1] - c[0], c[3] - c[0]) @ n < 0: c = [c[1], c[0], c[3], c[2]]
        i = len(P); P += c; N += [n] * 4; L = float(np.linalg.norm(r - p)); U += [(0, 0), (L, 0), (L, 2 * k), (0, 2 * k)]; T += [[i, i + 1, i + 2], [i, i + 2, i + 3]]
    return P, N, U, T
def along(pts, step):
    """points a step apart along a line → (n, 2), the way it runs there (n, 2)"""
    P = np.array(pts, float); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); n = max(1, int(round(s[-1] / step))); t = np.linspace(0, s[-1], n + 1); Q = np.stack([np.interp(t, s, P[:, k]) for k in (0, 1)], 1); d = np.gradient(Q, axis=0); return Q, d / np.maximum(np.hypot(*d.T), 1e-9)[:, None]
