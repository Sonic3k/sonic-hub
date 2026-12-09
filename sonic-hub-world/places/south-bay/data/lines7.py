"""(round 7, worker `streets`) the painted lines' and the planted things' audits, read off the tiles as the page draws
them (the survey's tools/w7_lines.py, made part of the bake): each kind a list of places, counted in index.json
`street_audit` over the whole map and the corridor of the two routes (60 m round their lines).
  loose end   — an end of a line not at another line (≤ 0.5 m), a limit line or a crosswalk (≤ 1.5 m), the edge of a
                crossing's or the street's paving (≤ 1.5 m), nor stopping where a crossing's paving begins (≤ 3 m on along it)
  jump        — two lines of one type whose ends meet along the street but stand 0.15–1.5 m apart sideways
  type change — (round 8) such a "jump" where a line of the same colour, another type, goes on at the end's own place
                (≤ 0.11 m sideways, ≤ 0.5 m along): no step is seen; jump + type change = the count before round 8
  off paving  — 1 m or more of a line on no street paving (0.2 m tolerance)
  on raised   — a line 2 m or more on a median, an island, a walk (0.2 m inside)
  crossing    — a white lane line crossing a yellow line or another lane line, not at their ends
  planted on a carriageway — a tree or a palm standing on a street's paving or a crossing's, no raised bed under it"""
import os, glob, json, math
from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree
T = 500.0
AHEAD = 3.0                                                                        # m (round 7, oneway): a line's end this short of a crossing's paving stops at the crossing
COLOUR = {0: 'y', 4: 'y', 6: 'y', 1: 'w', 2: 'w', 5: 'w'}                           # (round 8, lines2) the lines' types by colour (streets.py: YEL, WHT, WHT_LONG, BARS, YEL_LONG, WHT_DASH, YEL_DASH)
LINE_W = 0.11                                                                      # m: a painted line's width (streets.LINE_W)
XING = []                                                                          # (round 7, oneway) the crossings' own paving (tiles o), as load() last read it

def load(wd):
    L, paving, raised = [], [], []; XING.clear()
    for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
        t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
        for m in t.get('m', []):
            P = [(ox + m[2 + 2 * i] / 100, oz + m[3 + 2 * i] / 100) for i in range((len(m) - 2) >> 1)]
            if len(P) >= 2: L.append((m[0], m[1], LineString(P)))
        for k in t.get('k', []):
            kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
            for i in range(n):
                x += k[1 + 4 * i]; z += k[2 + 4 * i]; A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
            for i in range(n - 1):
                q = Polygon([A[i], B[i], B[i + 1], A[i + 1]]); q = q if q.is_valid else q.buffer(0)
                if q.area > 0.01: (paving if kind in (0, 1) else raised if kind in (3, 6, 7, 8) else []).append(q)
        for o in t.get('o', []):
            P = [(ox + o[1 + 2 * i] / 10, oz + o[2 + 2 * i] / 10) for i in range((len(o) - 1) >> 1)]
            if len(P) >= 3:
                q = Polygon(P); q = q if q.is_valid else q.buffer(0)
                if q.area > 0.01: paving.append(q); XING.append(q)
        for r in t.get('r', []):
            if r[1] == 2: continue
            P = [(ox + r[2 + 2 * i] / 10, oz + r[3 + 2 * i] / 10) for i in range((len(r) - 2) >> 1)]
            if len(P) >= 2: paving.append(LineString(P).buffer(r[0] / 10, cap_style=2))
        for c in t.get('c', []):
            n = (len(c) - 1) >> 1; P = []; x = z = 0
            for i in range(n): x += c[1 + 2 * i]; z += c[2 + 2 * i]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                q = Polygon(P); q = q if q.is_valid else q.buffer(0)
                if q.area > 0.01: raised.append(q)
        for w in t.get('w', []):
            if w[0] == 5: continue
            nr = w[1]; at0 = 2 + 2 * nr; n = (len(w) - at0) >> 1; P = []; x = z = 0
            for i in range(n): x += w[at0 + 2 * i]; z += w[at0 + 2 * i + 1]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                q = Polygon(P); q = q if q.is_valid else q.buffer(0)
                if q.area > 0.01: raised.append(q)
    return L, paving, raised


def overhead(wd):
    """(round 7) what stands over the ground more than 2 m up — a structure's deck (tiles f) or the light rail's (e):
    a line under it cannot be seen from above or from the seat as the rest; its places are kept apart, not counted"""
    out = []
    for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
        t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
        for fs in t.get('f', []):
            n = (len(fs) - 6) >> 2
            if n < 2: continue
            wl, wr = fs[2] / 10, fs[3] / 10
            X = [ox + fs[6 + 4 * i] / 10 for i in range(n)]; Z = [oz + fs[7 + 4 * i] / 10 for i in range(n)]
            H = [fs[8 + 4 * i] / 100 for i in range(n)]; F = [fs[9 + 4 * i] for i in range(n)]
            for i in range(n - 1):
                if min(H[i], H[i + 1]) < 2.0 or ((F[i] >> 24) & 1 and (F[i + 1] >> 24) & 1): continue
                l = math.hypot(X[i + 1] - X[i], Z[i + 1] - Z[i]) or 1; rx, rz = -(Z[i + 1] - Z[i]) / l, (X[i + 1] - X[i]) / l
                q = Polygon([(X[i] - rx * wl, Z[i] - rz * wl), (X[i + 1] - rx * wl, Z[i + 1] - rz * wl), (X[i + 1] + rx * wr, Z[i + 1] + rz * wr), (X[i] + rx * wr, Z[i] + rz * wr)])
                q = q if q.is_valid else q.buffer(0)
                if q.area > 0.01: out.append(q)
        for e in t.get('e', []):
            if e[1] < 20: continue
            P = [(ox + e[3 + 2 * i] / 10, oz + e[4 + 2 * i] / 10) for i in range((len(e) - 3) >> 1)]
            if len(P) >= 2: out.append(LineString(P).buffer(e[2] / 10, cap_style=2))
    return out

def audit(wd):
    L, paving, raised = load(wd)
    geoms = [g for _, _, g in L]; lt = STRtree(geoms); pt_ = STRtree(paving); rt = STRtree(raised)
    stops = [i for i, (ty, w, g) in enumerate(L) if ty == 3 or (ty == 1 and w >= 30)]     # crosswalk bars, limit lines (30 cm)
    st = STRtree([L[i][2] for i in stops])
    out = {'loose end': [], 'jump': [], 'type change': [], 'off paving': [], 'on raised': [], 'crossing': []}
    def on_paving(p): return any(paving[i].distance(p) <= 0.2 for i in pt_.query(p.buffer(0.2)))      # (0.2 m: a line at the kerb's face is on its paving)
    def on_raised(p): return any(raised[i].contains(p) and raised[i].exterior.distance(p) > 0.2 for i in rt.query(p) if raised[i].geom_type == 'Polygon')
    xt = STRtree(XING) if XING else None
    def stops_at_crossing(end, nxt):
        """(round 7, oneway) a lane line that stops where a crossing's paving begins: within AHEAD m on along its own
        direction lies the crossing's own paving (tiles o) — it ends at the crossing (California MUTCD 3B.04: lane lines
        are not carried through an intersection), where the kerb returns begin"""
        dx, dz = end[0] - nxt[0], end[1] - nxt[1]; l = math.hypot(dx, dz) or 1
        q = Point(end[0] + dx / l * AHEAD, end[1] + dz / l * AHEAD)
        return xt is not None and any(XING[i].contains(q) for i in xt.query(q))
    def paving_edge_near(p, d):
        for i in pt_.query(p.buffer(d)):
            if paving[i].exterior.distance(p) <= d if paving[i].geom_type == 'Polygon' else paving[i].boundary.distance(p) <= d: return True
        return False
    for idx, (ty, w, g) in enumerate(L):
        if ty == 3: continue
        P = list(g.coords)
        for end, nxt in (((P[0], P[1]), (P[-1], P[-2])) if w < 30 else ()):          # (a transverse line or a legend — 30 cm and more — has no ends to meet)
            p = Point(end)
            near = [j for j in lt.query(p.buffer(0.5)) if j != idx and L[j][0] != 3]
            if near:
                # a jump: the nearest other line of the same type, ends 0.15–1.5 m apart sideways
                pass
            at_other = any(geoms[j].distance(p) <= 0.5 for j in near)
            at_stop = any(L[stops[j]][2].distance(p) <= 1.5 for j in st.query(p.buffer(1.5)))
            if not (at_other or at_stop or paving_edge_near(p, 1.5) or stops_at_crossing(end, nxt)):
                out['loose end'].append((ty, round(end[0], 2), round(end[1], 2)))
            # jump: another line of the same type with an END within 1.5 m whose offset across this line's direction is 0.15–1.5 m
            dx, dz = end[0] - nxt[0], end[1] - nxt[1]; l = math.hypot(dx, dz) or 1; ux, uz = dx / l, dz / l
            cont = []
            for j in lt.query(p.buffer(1.6)):
                if j == idx or L[j][0] != ty: continue
                Q = list(geoms[j].coords)
                for e2, n2 in ((Q[0], Q[1]), (Q[-1], Q[-2])):
                    ax, az = e2[0] - end[0], e2[1] - end[1]; along = ax * ux + az * uz; across = abs(-ax * uz + az * ux)
                    d2x, d2z = n2[0] - e2[0], n2[1] - e2[1]; l2 = math.hypot(d2x, d2z) or 1
                    if -0.5 <= along <= 1.5 and across <= 1.5 and (d2x * ux + d2z * uz) / l2 > 0.95: cont.append(across)
            if cont and min(cont) > 0.15:
                # (round 8, lines2; the conductor 10/12 00:11) a line of the SAME colour but another type going on from this
                # end at its own place (≤ LINE_W sideways, ≤ 0.5 m along: a broken yellow going on as a solid one) is a
                # change of type, not a step — counted apart; jump + type change = the count as before
                col = COLOUR.get(ty); tc = False
                for j in lt.query(p.buffer(0.6)):
                    if j == idx or L[j][0] == ty or COLOUR.get(L[j][0]) != col or L[j][1] >= 30: continue
                    Q = list(geoms[j].coords)
                    for e2, n2 in ((Q[0], Q[1]), (Q[-1], Q[-2])):
                        ax, az = e2[0] - end[0], e2[1] - end[1]; along = ax * ux + az * uz; across = abs(-ax * uz + az * ux)
                        d2x, d2z = n2[0] - e2[0], n2[1] - e2[1]; l2 = math.hypot(d2x, d2z) or 1
                        if abs(along) <= 0.5 and across <= LINE_W and (d2x * ux + d2z * uz) / l2 > 0.95: tc = True
                out['type change' if tc else 'jump'].append((ty, round(end[0], 2), round(end[1], 2), round(min(cont), 2)))
        # paving: every 0.5 m along
        n = max(2, int(g.length / 0.5)); run = 0; first = None
        for k in range(n + 1):
            p = g.interpolate(k / n, normalized=True)
            if not on_paving(p):
                run += 1; first = first or (round(p.x, 2), round(p.y, 2))
            elif run:
                if run >= 2: out['off paving'].append((ty, *first, run * 0.5))
                run = 0; first = None
        if run >= 2: out['off paving'].append((ty, *first, run * 0.5))
        n2 = max(1, int(g.length / 1.0))
        hits = [g.interpolate(k / n2, normalized=True) for k in range(n2 + 1)]
        hr = [p for p in hits if on_raised(p)]
        if len(hr) >= 2: out['on raised'].append((ty, round(hr[0].x, 2), round(hr[0].y, 2), len(hr)))
        if ty in (1, 2, 5):
            for j in lt.query(g):
                if j <= idx or L[j][0] not in (0, 4, 6, 1, 2, 5): continue
                if L[j][0] in (1, 2, 5) and ty in (1, 2, 5) and (L[j][1] >= 30 or w >= 30): continue     # a limit line meets lane lines by design
                x = g.intersection(geoms[j])
                if x.is_empty or x.geom_type not in ('Point', 'MultiPoint'): continue
                for q in (getattr(x, 'geoms', None) or [x]):
                    if min(Point(c).distance(q) for c in (g.coords[0], g.coords[-1], geoms[j].coords[0], geoms[j].coords[-1])) > 0.6:
                        out['crossing'].append((ty, L[j][0], round(q.x, 2), round(q.y, 2)))
    # planted things on a carriageway
    pv = [g for g in paving if g.geom_type == 'Polygon']; pt2 = STRtree(pv) if pv else None; out['planted on a carriageway'] = []
    for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
        t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
        for q in t.get('p', []):
            if q[0] not in (0, 1): continue
            p = Point(ox + q[1] / 10, oz + q[2] / 10)
            if pt2 is not None and any(pv[i].contains(p) and pv[i].exterior.distance(p) > 0.3 for i in pt2.query(p)) and not any(raised[i].distance(p) < 0.05 for i in rt.query(p.buffer(0.05))): out['planted on a carriageway'].append((q[0], round(p.x, 2), round(p.y, 2)))
    OV = overhead(wd); ot = STRtree(OV) if OV else None
    def under(x, z): return ot is not None and any(OV[i].contains(Point(x, z)) for i in ot.query(Point(x, z)))
    res = {}
    for k, v in out.items():
        pts = [(e[2], e[3]) if k == 'crossing' else (e[1], e[2]) for e in v]
        res[k] = [q for q in pts if not under(*q)]
        if k != 'planted on a carriageway': res[k + ' (under a deck: not counted)'] = [q for q in pts if under(*q)]
    return res
