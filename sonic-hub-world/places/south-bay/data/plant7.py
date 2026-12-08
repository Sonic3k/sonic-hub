"""(round 7, worker `streets`) Nothing planted stands on a carriageway: a tree or a palm (tiles p 0, 1) on a street's
paving (k 0/1 strips, o outlines where roads meet, r service ways and aisles) — 0.3 m and more inside it — with no
raised strip (a walk, a median, an island: k 3/6/7/8, c, w) within 5 cm of it is not planted. The streets' own rules
plant off the paving; what is left there came from a rule that did not know a street had been laid wider, a median
opened or a corner cut (the survey's 51, 17 in the corridor). → the places taken out, [(x, z)]"""
import math
from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree
T = 500.0

def unplant(tiles):
    paving, raised = [], []
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T
        for k in t.get('k', []):
            kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
            for q in range(n):
                x += k[1 + 4 * q]; z += k[2 + 4 * q]; A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * q]) / 100, oz + (z + k[4 + 4 * q]) / 100))
            for q in range(n - 1):
                g = Polygon([A[q], B[q], B[q + 1], A[q + 1]]); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: (paving if kind in (0, 1) else raised if kind in (3, 6, 7, 8) else []).append(g)
        for o in t.get('o', []):
            P = [(ox + o[1 + 2 * q] / 10, oz + o[2 + 2 * q] / 10) for q in range((len(o) - 1) >> 1)]
            if len(P) >= 3:
                g = Polygon(P); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: paving.append(g)
        for r in t.get('r', []):
            if r[1] == 2: continue
            P = [(ox + r[2 + 2 * q] / 10, oz + r[3 + 2 * q] / 10) for q in range((len(r) - 2) >> 1)]
            if len(P) >= 2: paving.append(LineString(P).buffer(r[0] / 10, cap_style=2))
        for c in t.get('c', []):
            n = (len(c) - 1) >> 1; P = []; x = z = 0
            for q in range(n): x += c[1 + 2 * q]; z += c[2 + 2 * q]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(P); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: raised.append(g)
        for w in t.get('w', []):
            if w[0] == 5: continue
            nr = w[1]; at0 = 2 + 2 * nr; n = (len(w) - at0) >> 1; P = []; x = z = 0
            for q in range(n): x += w[at0 + 2 * q]; z += w[at0 + 2 * q + 1]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(P); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: raised.append(g)
    paving = [g for g in paving if g.geom_type == 'Polygon']
    if not paving: return []
    pt, rt = STRtree(paving), (STRtree(raised) if raised else None); gone = []
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; keep = []
        for q in t.get('p', []):
            if q[0] in (0, 1):
                p = Point(ox + q[1] / 10, oz + q[2] / 10)
                if any(paving[k].contains(p) and paving[k].exterior.distance(p) > 0.3 for k in pt.query(p)) and not (rt is not None and any(raised[k].distance(p) < 0.05 for k in rt.query(p.buffer(0.05)))):
                    gone.append((round(p.x, 2), round(p.y, 2))); continue
            keep.append(q)
        if 'p' in t: t['p'] = keep
    return gone
