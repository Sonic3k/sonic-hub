"""What stands along the streets — street lights, stop-sign posts, signal poles, trees and palms — placed from what is
DRAWN and tested against it (round 7, worker `poles`). world.py calls place() after the streets' sheet is laid, and
audit() on the tiles it writes; both read the same surfaces, out of the tiles themselves (`Ground`), so that what the
placing found legal is what the audit finds legal.

The rule, one for every kind:
  · From the kerb that is drawn: the walk's own strip (tiles `k` kind 3: its left edge the kerb's face, its right edge the
    walk's back) or a corner's walk (tiles `c`: its kerb arc and its back edge) — never a way's line plus a number. A
    thing is looked for on the kerb nearest the place the kind's own rule asks for (a light every so far along, a STOP
    sign at its limit line, a signal pole past the crossing on its approach's right).
  · Its face at least KERB_CLEAR (0.45 m, AASHTO's lateral offset of 1.5 ft from the face of a curb — Roadside Design
    Guide / Green Book; from memory, not read) behind the kerb's face; a kind that carries something over the walk
    at its side keeps that clear too (a sign's plate, a signal's head on its pole: `reach`, CA MUTCD 2014 4D.16 — read: a
    signal face at the roadside "not less than 2 feet from the face of a vertical curb").
  · On a walk it leaves WALK_CLEAR (1.2 m) clear beside it: the U.S. Access Board's PROWAG R302.3 — the continuous clear
    width of a pedestrian access route is 1.2 m (4 ft), exclusive of the curb (read). Where it cannot stand by the kerb
    and leave that, it stands at the walk's back edge; where the walk is too narrow even for that, behind the walk.
  · Then tested, at its height, against every surface a car is driven on: no roadway (a street's strip, the paving where
    streets meet, a service way, a lot's aisle) within KERB_CLEAR of its face, no deck lower than its top over it or
    within KERB_CLEAR of it, no building. A thing that finds no legal place within its reach is not built, and counted.
  · audit(): EVERY standing thing of every kind in the tiles against every driven surface at its height — the survey's
    test (tools/w7_standing.py, round 7), kept in index.json `standing`: IN a roadway, within 0.45 m of its edge (EDGE),
    on a walk leaving less than 1.2 m (WALK).
"""
import math, collections
from shapely.geometry import Polygon, Point, LineString, box
from shapely.strtree import STRtree
from shapely import affinity
from shapely.ops import unary_union, nearest_points

T = 500.0
KERB_CLEAR = 0.45          # m: a thing's face behind the kerb's face (AASHTO lateral offset 1.5 ft; from memory, not read)
WALK_CLEAR = 1.2           # m: what of a walk is left clear beside a thing on it (PROWAG R302.3, 4 ft; read)
Q = 0.08                   # m: the tiles keep a thing's point to the decimetre: the margin that keeps a test true of the tiles
# what stands, as the tiles hold it and tilework.js draws it: name, radius of its foot (m), height (m)
KIND = {0: ('tree', 0.2, 8.0), 1: ('palm', 0.25, 12.0), 2: ('street light', 0.08, 9.0), 4: ('sign post', 0.03, 2.25), 5: ('parked car', 0.9, 1.5)}
POLE_R, POLE_H = 0.14, 6.3 # a signal pole (tiles `s`)


def _quads(A, B):
    out = []
    for i in range(len(A) - 1):
        p = Polygon([A[i], B[i], B[i + 1], A[i + 1]])
        if not p.is_valid: p = p.buffer(0)
        if p.area > 0.01: out.append((i, p))
    return out

def _parts(g):
    """an outline's pieces: one, or, where it crosses itself or a way's ribbon folds over at a tight bend, several"""
    return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and q.area > 0.01] if g is not None else []


def _poly(P):
    if len(P) < 3: return None
    g = Polygon(P); g = g if g.is_valid else g.buffer(0)
    return g if g.area > 0.01 else None

def _right_normals(X, Z):
    n = len(X); R = []
    for i in range(n):
        a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1
        R.append((-(Z[b] - Z[a]) / l, (X[b] - X[a]) / l))
    return R


class Ground:
    """the surfaces of a set of tiles, as tilework.js draws them: roadways, decks (with their heights), walks (with their
    kerb and back edges), corners (the same), what is raised (medians, islands, corners, cut outlines), buildings"""
    def __init__(self, tiles, service=(), built=None):
        self.built = built                                               # (world.py's test of the map's buildings, where the tiles have none yet)
        self.have = {k for k, t in tiles.items() if t.get('k') or t.get('o') or t.get('b')}   # (the squares with ground built: beyond them nothing stands, nor is counted)
        self.roads, self.rkind, self.decks, self.walks, self.corners, self.raised, self.blds = [], [], [], [], [], [], []
        for (ti, tj), t in sorted(tiles.items()):
            ox, oz = ti * T, tj * T
            for k in t.get('k', []):
                kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
                for i in range(n):
                    x += k[1 + 4 * i]; z += k[2 + 4 * i]
                    A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
                if kind in (0, 1):
                    for _, q in _quads(A, B): self.roads.append(q); self.rkind.append('street')
                elif kind in (6, 7, 8):
                    self.raised.extend(q for _, q in _quads(A, B))
                elif kind == 3:
                    for i, q in _quads(A, B): self.walks.append((q, LineString(A[i:i + 2]), LineString(B[i:i + 2])))
            for c in t.get('c', []):
                n = (len(c) - 1) >> 1; P = []; x = z = 0
                for i in range(n): x += c[1 + 2 * i]; z += c[2 + 2 * i]; P.append((ox + x / 100, oz + z / 100))
                g = _poly(P)
                if g is not None:
                    self.raised.append(g); nk = c[0]
                    if 2 <= nk < len(P) - 1: self.corners.append((g, LineString(P[:nk]), LineString(P[nk:])))
            for w in t.get('w', []):
                if w[0] == 5: continue                                   # (an apron is driven over)
                nr = w[1]; at0 = 2 + 2 * nr; n = (len(w) - at0) >> 1; P = []; x = z = 0
                for i in range(n): x += w[at0 + 2 * i]; z += w[at0 + 2 * i + 1]; P.append((ox + x / 100, oz + z / 100))
                g = _poly(P)
                if g is not None: self.raised.append(g)
            for o in t.get('o', []):
                g = _poly([(ox + o[1 + 2 * i] / 10, oz + o[2 + 2 * i] / 10) for i in range((len(o) - 1) >> 1)])
                for q in _parts(g): self.roads.append(q); self.rkind.append('crossing')
            for r in t.get('r', []):
                if r[1] == 2: continue                                   # (a runway: no car)
                P = [(ox + r[2 + 2 * i] / 10, oz + r[3 + 2 * i] / 10) for i in range((len(r) - 2) >> 1)]
                if len(P) >= 2:
                    g = LineString(P).buffer(r[0] / 10, cap_style=2)
                    for q in _parts(g): self.roads.append(q); self.rkind.append('service/aisle' if r[1] else 'street ribbon')
            for fs in t.get('f', []):
                n = (len(fs) - 6) >> 2
                if n < 2: continue
                wl, wr = fs[2] / 10, fs[3] / 10
                X = [ox + fs[6 + 4 * i] / 10 for i in range(n)]; Z = [oz + fs[7 + 4 * i] / 10 for i in range(n)]
                H = [fs[8 + 4 * i] / 100 for i in range(n)]; F = [fs[9 + 4 * i] for i in range(n)]
                WL = [wl - ((F[i] >> 8) & 255) / 10 for i in range(n)]; WR = [wr - ((F[i] >> 16) & 255) / 10 for i in range(n)]
                R = _right_normals(X, Z)
                for i in range(n - 1):
                    if (F[i] >> 24) & 1 and (F[i + 1] >> 24) & 1: continue     # (covered: a tunnel below the ground)
                    A = [(X[j] - R[j][0] * WL[j], Z[j] - R[j][1] * WL[j]) for j in (i, i + 1)]
                    B = [(X[j] + R[j][0] * WR[j], Z[j] + R[j][1] * WR[j]) for j in (i, i + 1)]
                    q = _quads(A, B)
                    if q: self.decks.append((q[0][1], min(H[i], H[i + 1]), max(H[i], H[i + 1])))
            for b in t.get('b', []):
                g = _poly([(ox + b[2 + 2 * i] / 10, oz + b[3 + 2 * i] / 10) for i in range((len(b) - 2) >> 1)])
                if g is not None: self.blds.append(g)
        for sv in service:                                               # (the service ways and lots' aisles, laid into the tiles after the streets)
            if len(sv['p']) >= 2:
                g = LineString(sv['p']).buffer(sv['hw'], cap_style=2)
                for q in _parts(g): self.roads.append(q); self.rkind.append('service/aisle')
        self.rt = STRtree(self.roads); self.dt = STRtree([d[0] for d in self.decks]) if self.decks else None
        self.wt = STRtree([w[0] for w in self.walks]) if self.walks else None
        self.ct = STRtree([c[0] for c in self.corners]) if self.corners else None
        self.xt = STRtree(self.raised) if self.raised else None
        self.bt = STRtree(self.blds) if self.blds else None

    # ── the survey's test, of one thing ──
    def test(self, kind, x, z, r, h, a=None):
        """→ None, or (test, what, gap): IN a roadway / deck, EDGE within 0.45 m of a roadway, WALK leaving < 1.2 m"""
        pt = Point(x, z); foot = pt.buffer(r, resolution=4)
        if kind == 'parked car':
            foot = affinity.rotate(box(x - 2.3, z - 0.9, x + 2.3, z + 0.9), math.radians(a or 0), origin=(x, z), use_radians=True)
        raised = kind != 'parked car' and self.xt is not None and any(self.raised[i].contains(pt) for i in self.xt.query(pt))
        cand = self.rt.query(foot.buffer(KERB_CLEAR + 0.01)); dmin, kin, inside = 1e9, None, False
        for i in cand:
            g = self.roads[i]
            if kind == 'parked car':
                if g.contains(pt):
                    if self.rkind[i] == 'crossing': inside = True; kin = 'crossing'; break
                    loc = unary_union([self.roads[j] for j in cand])
                    gs = [loc] if loc.geom_type == 'Polygon' else [gg for gg in loc.geoms if gg.contains(pt)]
                    depth = gs[0].exterior.distance(pt) if gs else 0
                    if depth > 2.6: inside = True; kin = self.rkind[i] + ' (%.1f m in)' % depth
                    break
                continue
            if g.contains(pt) and not raised: inside = True; kin = self.rkind[i]; break
            if g.contains(pt): continue
            d = g.distance(pt)
            if d < dmin: dmin, kin = d, self.rkind[i]
        if inside: return ('IN', kin, 0.0)
        if kind != 'parked car' and dmin - r < KERB_CLEAR: return ('EDGE', kin, round(dmin - r, 2))
        if self.dt is not None:
            for i in self.dt.query(foot):
                g, h0, h1 = self.decks[i]
                if g.intersects(foot) and h0 < h + 0.3: return ('IN', 'deck at %.1f m' % h0 if h0 > 0.25 else 'deck on the ground', 0.0)
        if kind != 'parked car' and not kind.startswith('pier') and self.wt is not None:
            for i in self.wt.query(pt):
                g, A, B = self.walks[i]
                if g.contains(pt):
                    da, db = A.distance(pt) - r, B.distance(pt) - r
                    if max(da, db) < WALK_CLEAR: return ('WALK', 'walk left %.2f m' % max(da, db), round(max(da, db), 2))
                    break
        return None

    # ── the placing's own test: the same, with the tiles' decimetre as margin, and no building, no deck near ──
    def legal(self, x, z, r, h, deck_m=KERB_CLEAR, q=Q):
        pt = Point(x, z); foot = pt.buffer(r + KERB_CLEAR + q, resolution=4)
        for i in self.rt.query(foot):
            if self.roads[i].intersects(foot): return 'roadway'
        if self.dt is not None:
            near = pt.buffer(r + deck_m, resolution=4)
            for i in self.dt.query(near):
                g, h0, h1 = self.decks[i]
                if g.intersects(near) and h0 < h + 0.3: return 'deck'
        if self.wt is not None:
            for i in self.wt.query(pt.buffer(Q)):
                g, A, B = self.walks[i]
                if g.distance(pt) <= Q and max(A.distance(pt), B.distance(pt)) - r < WALK_CLEAR + Q: return 'walk'
        if self.in_building(x, z, r): return 'building'
        return None

    def here(self, x, z): return (int(math.floor(x / T)), int(math.floor(z / T))) in self.have

    def in_building(self, x, z, r):
        if self.built is not None and any(self.built(x + dx, z + dz) for dx, dz in ((0, 0), (r, 0), (-r, 0), (0, r), (0, -r))): return True
        if self.bt is None: return False
        b = Point(x, z).buffer(r + 0.1, resolution=4)
        return any(self.blds[i].intersects(b) for i in self.bt.query(b))

    def kerbs_near(self, x, z, reach, corners=True):
        """the drawn kerbs within reach of (x, z): [(distance, kerb line, back line)]"""
        pt = Point(x, z); out = []
        if self.wt is not None:
            for i in self.wt.query(pt.buffer(reach)):
                g, A, B = self.walks[i]; d = g.distance(pt)
                if d <= reach: out.append((d, A, B))
        if corners and self.ct is not None:
            for i in self.ct.query(pt.buffer(reach)):
                g, A, B = self.corners[i]; d = g.distance(pt)
                if d <= reach: out.append((d, A, B))
        return sorted(out, key=lambda q: q[0])

    def at_kerb(self, x, z, n, r, h, reach=4.0, side=0.0, corners=False, facing=0.5):
        """a legal place for a thing of radius r and height h, on the drawn kerb nearest (x, z) whose walk lies out
        towards n (its direction from the kerb to the walk's back within `facing` of n; n None: any): its face KERB_CLEAR
        + side behind the kerb's face where the walk then leaves WALK_CLEAR, else at the walk's back, else behind it.
        → (x, z, (ux, uz) from the kerb out, why not) — x None where no place is legal"""
        why = 'no kerb within %.0f m' % reach
        for d, A, B in self.kerbs_near(x, z, reach, corners):
            K = nearest_points(A, Point(x, z))[0]; Bk = nearest_points(B, K)[0]
            w = math.hypot(Bk.x - K.x, Bk.y - K.y)
            if w < 0.05: continue
            m = ((Bk.x - K.x) / w, (Bk.y - K.y) / w)
            if n is not None and m[0] * n[0] + m[1] * n[1] < facing: why = 'no kerb facing the way'; continue
            o1 = KERB_CLEAR + side + r + Q
            offs = []
            if w - o1 - r >= WALK_CLEAR + Q: offs.append(o1)
            o2 = w - r - Q
            if o2 >= o1 and o2 - r >= WALK_CLEAR + Q: offs.append(o2)
            offs.append(max(o1, w + r + Q))
            for o in offs:
                px, pz = K.x + m[0] * o, K.y + m[1] * o
                bad = self.legal(px, pz, r, h)
                if bad is None: return px, pz, m, None
                why = bad
        return None, None, None, why


LIGHT_R, LIGHT_H = 0.08, 9.0
SIGN_R, SIGN_H, SIGN_PLATE = 0.03, 2.25, 0.375    # a STOP sign: its post; its plate 30 in across (CA MUTCD R1-1, conventional road)
SIGN_EDGE = 0.61           # m: a sign's edge from the face of the curb (CA MUTCD 2014 2A.19, read in part: 2 ft where a 12-ft offset cannot be had; ¶11 allows 1 ft in business and residential areas — the 2 ft kept)
HEAD_REACH = 0.53          # m: a signal pole's own head (tilework.js: 0.34 out to the traffic's side, its housing 0.19 more)
HEAD_EDGE = 0.61           # m: a signal face at the roadside from the face of a vertical curb (CA MUTCD 2014 4D.16, read: "not less than 2 feet")
NEAR_MIN, FAR_MAX = 12.2, 54.9   # m: primary signal faces no less than 40 ft and no more than 180 ft beyond the stop line (CA MUTCD 2014 4D.14, read)
SLIDE = (0.0, 2.0, -2.0, 4.0, -4.0, 6.0, -6.0, 8.0, -8.0)                  # m along a light's run: where else it may stand
SIGN_SLIDE = (0.0, -1.0, -2.0, 1.0, -3.0, -4.0, 2.0, -6.0)                # m along a STOP sign's approach (− back from the crossing)

ON_POLE_ALONG, ON_POLE_BACK, UPOLE_R = 22.0, 5.0, 0.18   # m: a utility pole a light may hang on — within half a spacing along, up to 5 m behind the kerb; its radius (frontage: kind 3)
LIGHT_REACH = 3.5          # m: how far from where the rule asks a light's kerb may be
FAR_WIDE = 100.0           # m: the farthest a far-side face may hang where a near-side face is added (4D.14 ¶01A.2)
NEAR_SIDE = (-10.0, 6.0)   # m past the limit line: where a supplemental near-side face stands (by the line, its crosswalk between)
POLE_REACH = 20.0         # m: how far from where the search begins a signal pole's kerb may be
NOT_BUILT = []             # [kind, x, z]: where a thing found no legal place (index.json `standing.not_built`)

# a street-name blade on a mast arm: the cross street's name as the map has it, in plain capitals, its kind and side of
# town shortened as street signs shorten them (USPS Publication 28's abbreviations — from memory, not read)
SHORT = {'Street': 'ST', 'Avenue': 'AVE', 'Boulevard': 'BLVD', 'Drive': 'DR', 'Road': 'RD', 'Place': 'PL', 'Lane': 'LN',
         'Court': 'CT', 'Highway': 'HWY', 'Parkway': 'PKWY', 'Way': 'WAY', 'North': 'N', 'South': 'S', 'East': 'E', 'West': 'W'}
def blade_name(name): return ' '.join(SHORT.get(w, w.upper()) for w in name.split())

def _deg(v): return int(round(math.degrees(math.atan2(v[1], v[0]))))

def place(G, lights, signs, poles, A, upoles=()):
    """→ [(tile key, x, z, rest, head)] for world.py's point(): every light, STOP post and signal pole at a legal place
    found from the drawn kerb, or not built — counted in A (the streets' audit) by why. upoles: the utility poles (x, z)
    a light may hang on instead of standing on its own"""
    out = []
    ut = STRtree([Point(x, z) for x, z in upoles]) if upoles else None; taken = set()
    for kerb, kl, d, side, rid in lights:                                    # a light: on its side's kerb, its arm over the road
        done = None
        if ut is not None:
            # a wooden utility pole on its side of the street, behind the kerb, within half a spacing along: the light's
            # arm hangs on it (SEEN E, Inglewood Ave) — where the pole stands as the map has it and that place is legal
            i = max(0, min(len(kerb) - 2, next((k for k in range(len(kl) - 1) if kl[k + 1] >= d), len(kl) - 2)))
            t = (d - kl[i]) / max(1e-9, kl[i + 1] - kl[i]); x = kerb[i][0] + (kerb[i + 1][0] - kerb[i][0]) * t; z = kerb[i][1] + (kerb[i + 1][1] - kerb[i][1]) * t
            f = (kerb[i + 1][0] - kerb[i][0], kerb[i + 1][1] - kerb[i][1]); fl = math.hypot(*f) or 1.0; f = (f[0] / fl, f[1] / fl); n = (-f[1] * side, f[0] * side)
            best = None
            for k in ut.query(Point(x, z).buffer(ON_POLE_ALONG)):
                if k in taken: continue
                px, pz = upoles[k]; al = (px - x) * f[0] + (pz - z) * f[1]; ac = (px - x) * n[0] + (pz - z) * n[1]
                if abs(al) <= ON_POLE_ALONG and -1.0 <= ac <= ON_POLE_BACK and (best is None or abs(al) < best[0]) and G.legal(px, pz, UPOLE_R, LIGHT_H) is None: best = (abs(al), k, px, pz)
            if best is not None:
                _, k, px, pz = best; taken.add(k)
                kk = G.kerbs_near(px, pz, 8.0, corners=False); a = _deg((-n[0], -n[1]))
                if kk: K = nearest_points(kk[0][1], Point(px, pz))[0]; a = _deg((K.x - px, K.y - pz))
                out.append(('p', px, pz, [a, 0], [3])); A['standing: street lights hung on a utility pole'] += 1; continue
        whys = set()
        if not G.here(*kerb[min(len(kerb) - 1, max(0, next((k for k in range(len(kl)) if kl[k] >= d), len(kl) - 1)))]): continue
        for ds in SLIDE:
            dd = d + ds
            if not (0.0 <= dd <= kl[-1]): continue
            i = max(0, min(len(kerb) - 2, next((k for k in range(len(kl) - 1) if kl[k + 1] >= dd), len(kl) - 2)))
            t = (dd - kl[i]) / max(1e-9, kl[i + 1] - kl[i]); x = kerb[i][0] + (kerb[i + 1][0] - kerb[i][0]) * t; z = kerb[i][1] + (kerb[i + 1][1] - kerb[i][1]) * t
            f = (kerb[i + 1][0] - kerb[i][0], kerb[i + 1][1] - kerb[i][1]); fl = math.hypot(*f) or 1.0; n = (-f[1] / fl * side, f[0] / fl * side)
            px, pz, m, why = G.at_kerb(x, z, n, LIGHT_R, LIGHT_H, reach=LIGHT_REACH); whys.add(why)
            if px is not None: done = (px, pz, m); break
        if done is None: A['standing: street lights not built (no legal place within 8 m of where the rule asks)'] += 1; NOT_BUILT.append(['street light', round(x, 1), round(z, 1), ' / '.join(sorted(w for w in whys if w))]); continue
        px, pz, m = done; out.append(('p', px, pz, [_deg((-m[0], -m[1])), 0], [2])); A['standing: street lights'] += 1
    for sg in signs:                                                          # a STOP sign: the kerb on its approach's right, by its limit line
        x0, z0, a, rt, back = sg; done = None; whys = set()
        if not G.here(x0, z0): continue
        for ds in SIGN_SLIDE:
            x, z = x0 - back[0] * ds, z0 - back[1] * ds                       # (back: the arm's way out from the crossing: ds < 0 is further from it)
            px, pz, m, why = G.at_kerb(x, z, rt, SIGN_R, SIGN_H, reach=4.0, side=max(0.0, SIGN_EDGE + SIGN_PLATE - KERB_CLEAR), corners=True, facing=0.3); whys.add(why)
            if px is not None: done = (px, pz); break
        if done is None: A['standing: STOP signs not built (no legal place within 6 m)'] += 1; NOT_BUILT.append(['sign post', round(x0, 1), round(z0, 1), ' / '.join(sorted(w for w in whys if w))]); continue
        out.append(('p', done[0], done[1], [int(round(a)), 0], [4])); A['standing: STOP signs'] += 1
    for x0, z0, a, arm0, grp, sig, info in poles:                             # a signal pole: past the crossing, on its approach's right
        if not G.here(x0, z0): continue
        u, rt, (p0, p1), P = info['u'], info['rt'], info['line'], info['P']
        lat = sorted(((q[0] - P[0]) * rt[0] + (q[1] - P[1]) * rt[1]) for q in (p0, p1)); M = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        lo0 = (x0 - M[0]) * u[0] + (z0 - M[1]) * u[1]                     # (the old rule's place: how far past the limit line its heads hung)
        if not (NEAR_MIN <= lo0 <= FAR_MAX): A['standing: signal heads out of reach of their limit line, by the old rule (40–180 ft past it)'] += 1
        mr = (M[0] - P[0]) * rt[0] + (M[1] - P[1]) * rt[1]
        def find(along, lo_min, lo_max, left=False):
            """the legal place on the approach's right (left: on its left), lo_min…lo_max past its limit line, nearest the point `along` past it
            and 2 m right (left) of its lanes → (distance, x, z, how far right of the approach's line) or None"""
            aside = lat[0] - mr - 2.0 if left else lat[1] - mr + 2.0; x0, z0 = M[0] + u[0] * along + rt[0] * aside, M[1] + u[1] * along + rt[1] * aside
            best = None
            for dk, K, B in G.kerbs_near(x0, z0, POLE_REACH):
                L = K.length; k = 0.0
                while k <= L + 1e-6:
                    Kp = K.interpolate(k); Bk = nearest_points(B, Kp)[0]; w = math.hypot(Bk.x - Kp.x, Bk.y - Kp.y); k += 1.0
                    if w < 0.05: continue
                    m = ((Bk.x - Kp.x) / w, (Bk.y - Kp.y) / w)
                    o1 = KERB_CLEAR + max(0.0, HEAD_EDGE + HEAD_REACH - KERB_CLEAR) + POLE_R + Q
                    offs = [o for o in (o1, w - POLE_R - Q) if o >= o1 and (o == o1 and w - o1 - POLE_R >= WALK_CLEAR + Q or o != o1 and o - POLE_R >= WALK_CLEAR + Q)] + [max(o1, w + POLE_R + Q)]
                    for o in offs:
                        px, pz = Kp.x + m[0] * o, Kp.y + m[1] * o
                        la = (px - P[0]) * rt[0] + (pz - P[1]) * rt[1]; lo = (px - M[0]) * u[0] + (pz - M[1]) * u[1]
                        if (la > lat[0] - 0.3 if left else la < lat[1] + 0.3) or not (lo_min <= lo <= lo_max): continue
                        e = math.hypot(px - x0, pz - z0)
                        if best is not None and e >= best[0]: break
                        if G.legal(px, pz, POLE_R, POLE_H, q=Q + 0.06) is None: best = (e, px, pz, la); break   # (w25: a lot's lane is written to the decimetre, its width too)
            return best
        def put(best, blade=True, left=False):
            _, px, pz, la = best; arm = -max(2.0, min(15.0, lat[0] + 1.8 - la)) if left else max(2.0, min(15.0, la - (lat[0] + 1.8)))   # (on the left its arm reaches to that traffic's right: below nought)
            out.append(('s', px, pz, [int(round(a)), int(round(arm * 10)), grp, sig] + ([blade_name(info['cross'])] if blade and info.get('cross') else []), ()))
        # the far side: past the crossing as the old rule had it, but no further than the faces may hang (4D.14)
        best = find(max(NEAR_MIN + 1.0, min(FAR_MAX - 2.0, lo0)), NEAR_MIN, FAR_MAX)
        if best is not None: put(best); A['standing: signal poles'] += 1; continue
        # a crossing wider than that: the far-side pole where its kerb is (up to FAR_WIDE), and a supplemental near-side face
        # by the limit line (4D.14 ¶01A.2: "unless a supplemental near-side signal face is provided"; ¶03 as near as practical)
        far = find(max(NEAR_MIN + 1.0, min(FAR_WIDE - 2.0, lo0)), NEAR_MIN, FAR_WIDE); near = find(NEAR_SIDE[1] - 2.0, *NEAR_SIDE)
        if far is not None and near is not None:
            put(far); put(near, False); A['standing: signal poles'] += 2; A['standing: signal approaches wider than 180 ft: far pole and a near-side face'] += 1; continue
        # (w28) no place on the right: the far-left corner, or the median's nose, its arm the other way (GUESSED: where the poles of such a crossing stand nobody saw; the traffic must have a light before it)
        best = find(max(NEAR_MIN + 1.0, min(FAR_MAX - 2.0, lo0)), NEAR_MIN, FAR_MAX, left=True)
        if best is not None: put(best, left=True); A['standing: signal poles'] += 1; A['standing: signal poles on the far left (no legal place on the right)'] += 1; continue
        A['standing: signal poles not built (no legal place on the far right within %.0f m)' % POLE_REACH] += 1; NOT_BUILT.append(['signal pole', round(x0, 1), round(z0, 1), 'far' if far is None else 'near side'])
    return out


def settle(G, kind, x, z, r, h):
    """a tree or a palm that its own rule (world.py: along a street, in a median, in a lot) put where the audit finds it
    in or at a roadway, or narrowing a walk: moved straight away from the nearest roadway by up to 2 m to where it is legal
    (the same test), else not planted → (x, z, moved) or None"""
    if G.test(kind, x, z, r + Q, h) is None: return x, z, False                # (with the tiles' decimetre: true of the tiles too)
    pt = Point(x, z); best = None
    for i in G.rt.query(pt.buffer(3.0)):
        g = G.roads[i]; d = g.distance(pt) if not g.contains(pt) else -g.exterior.distance(pt)
        if best is None or d < best[0]: best = (d, g)
    dirs = []
    if best is not None:
        q = nearest_points(best[1].exterior, pt)[0]; dx, dz = x - q.x, z - q.y; l = math.hypot(dx, dz)
        if l > 1e-6: dirs.append((dx / l * (1 if best[0] >= 0 else -1), dz / l * (1 if best[0] >= 0 else -1)))
    for ux, uz in dirs:
        for k in range(1, 9):
            px, pz = x + ux * 0.25 * k, z + uz * 0.25 * k
            if G.test(kind, px, pz, r + Q, h) is None and not G.in_building(px, pz, r): return px, pz, True
    return None


def audit(tiles, routes=(), service=()):
    """every standing thing of the tiles against every surface a car is driven on, at its height (the survey's test) →
    the table by kind (whole map and the corridor: within 60 m of `routes`' lines) and every place found"""
    G = Ground(tiles, service)
    things = []
    for (ti, tj), t in sorted(tiles.items()):
        ox, oz = ti * T, tj * T
        for p in t.get('p', []):
            if p[0] in KIND:
                nm, r, h = KIND[p[0]]
                if p[0] in (0, 1): h = p[4] / 10 or h
                things.append((nm, ox + p[1] / 10, oz + p[2] / 10, r, h, p[3] if p[0] == 5 else None))
        for s in t.get('s', []): things.append(('signal pole', ox + s[0] / 10, oz + s[1] / 10, POLE_R, POLE_H, None))
        for q in t.get('q', []):
            x, z, ang, h = ox + q[0] / 10, oz + q[1] / 10, q[2] * math.pi / 180, q[3] / 10
            sx, cz = math.sin(ang), math.cos(ang)
            if q[4] == 2:
                w, c = q[5] / 10, q[6] / 10
                if len(q) > 7: offs = [v / 10 for v in q[7:]]
                else:
                    m = 1 if w <= 11 else 2 if w <= 24 else 3
                    offs = [c + (0 if m == 1 else (k / (m - 1) - 0.5) * w * 0.62) for k in range(m)]
                for o in offs: things.append(('pier column', x - sx * o, z + cz * o, 0.8, h - 1.6, None))
            elif q[4] == 0 and len(q) > 5:
                for o in [v / 10 for v in q[5:]]: things.append(('pier column (rail)', x - sx * o, z + cz * o, 0.85, h - 1.7, None))
            elif q[4] != 1: things.append(('pier column (rail)', x, z, 0.85, h - 1.7, None))
            else:
                for s_ in (-1, 1): things.append(('pier column (deck)', x - sx * s_ * 4.2, z + cz * s_ * 4.2, 0.8, h - 1.3, None))
    cor = None
    if routes:
        from shapely.prepared import prep
        cor = prep(unary_union([LineString([(p[i] / 1000, p[i + 1] / 1000) for i in range(0, len(p) - 1, 20)]).buffer(60.0, resolution=4) for p in (r['pts'] for r in routes) if len(p) >= 4]))
    tab = collections.OrderedDict(); at = []
    for nm, x, z, r, h, a in things:
        c = bool(cor is not None and cor.contains(Point(x, z)))
        row = tab.setdefault(nm, dict(n=[0, 0], IN=[0, 0], EDGE=[0, 0], WALK=[0, 0]))
        row['n'][0] += 1; row['n'][1] += c
        res = G.test(nm, x, z, r, h, a)
        if res:
            row[res[0]][0] += 1; row[res[0]][1] += c
            if nm != 'parked car': at.append([nm, res[0], res[1], round(x, 1), round(z, 1), int(c)])
    return dict(note='[whole map, corridor (60 m of the two routes)] — round 7 poles; parked cars as the survey counts them (lots: not this audit\'s to mend); `at`: every other place found',
                kinds={k: tab[k] for k in sorted(tab)}, at=at)
