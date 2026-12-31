"""The paint of a freeway's entrances and exits and of the joins and partings of two ramps, and the freeway's signs
(round 7, worker `paint`; notes/w7-paint.md). Laid ONLY from the terminals' descriptions (world.py terminal_sides →
index.json `terminals`) and from the decks as the tiles draw them, so that it follows the decks wherever a later rule
lays them.

The standard (California MUTCD 2014 Part 3 = MUTCD 2009 Part 3 with California's changes; the federal text READ on
mutcd.fhwa.dot.gov, 8/12/2026):
- 3A.05: white lines separate traffic of one direction and mark the right edge; yellow the LEFT edge of the roadways
  of divided highways, one-way roads and ramps (read).
- 3A.06: a normal line 4–6 in wide (ours 0.15 m, the page's edge line); a wide line at least twice a normal one (ours
  0.30 m); a dotted line used as a lane line 3-ft segments, 9-ft gaps; a dotted line extension in a taper area 2-ft
  segments, 2–6-ft gaps (we take 6); a dotted extension at least as wide as the line it extends (all read).
- 3B.04 ¶06–¶10: a dotted white lane line separates a through lane from a deceleration or acceleration lane; at an
  entrance it runs from the theoretical gore at least half way to the end of the acceleration taper (read).
- 3B.05: a channelizing line is a wide or double solid white line (read).
- Figure 3B-8 B (tapered exit, read in its long description): an optional normal-width dotted extension of the right
  edge line along the taper; at the theoretical gore wide solid white channelizing lines, one along the through lane
  and one along the ramp's left edge, forming the neutral area ahead of the physical gore; optional white chevrons.
  Figure 3B-9 C (tapered entrance, read): the same in reverse — from the physical gore wide white channelizing lines to
  the theoretical gore, then a dotted white line along the through lane.
- 3B.24 ¶02, ¶05: white chevrons in a neutral area between traffic of one direction, the point of each chevron facing
  toward approaching traffic, at least 12 in wide at 45 mph and over (read); their spacing "by engineering judgment" —
  ours 9 m (GUESSED), their arms at 45° (GUESSED).
- Caltrans Standard Plans A20A–A20D (the line details) and A24A were NOT read (drawings): the 12-ft-in-48 broken lane
  line the page draws is Caltrans Detail 9 from memory, not read.

Our terminals are the map's (the ramp leaves or joins at a slant): the TAPERED type of the figures. On a terminal's
description (rows from the node outwards, every ~6 m): the TAPER's END is the first row where the ramp's outer lane
edge lies outside the main road's lanes, the THEORETICAL GORE the first where its near lane edge does (side_by_side),
the PHYSICAL NOSE the first where the two are NOSE_GAP apart (nose) — where the description stops short of it, the
neutral area runs to its last row (counted: `nose not described`).
"""
import math, collections
import xsec as XS
import decks as DK
from shapely.geometry import Polygon as SPolygon, Point as SPoint, LineString as SLine, MultiPolygon as SMulti
from shapely.strtree import STRtree
from shapely.ops import unary_union
import shapely

T = 500.0
W_NORMAL = 0.15            # the page's edge line (6 in: CA MUTCD 3A.06 "4 to 6 inches", read)
W_WIDE = 0.30              # a wide line: twice the normal (3A.06 "at least twice", read)
W_CHEV = 0.30              # a chevron's stroke (3B.24 ¶05: at least 12 in at 45 mph and over, read)
CHEV_EVERY = 4.85          # m between chevrons along the neutral area (seen 28/12/2026 in the aerial picture, NAIP: 4.8 m apart at the exit from I-405 north to Inglewood Avenue, 4.9 at the one from the south; their arms at 45°, the points towards the traffic. 9 m until then, GUESSED)
DOT_LANE = (0.914, 2.743)  # a dotted lane line: 3 ft on, 9 ft off (3A.06, 3B.04 ¶17, read)
DOT_EXT = (0.610, 1.829)   # a dotted extension in a taper: 2 ft on, 6 ft off (3A.06: 2–6 ft gaps, read; 6 taken)
NOSE_GAP = 7.0             # (world.py: the physical nose, HDM 504.2's 23-ft point)
LIFT = 0.004               # m: the terminal's paint over the deck's own lines (the page's lines lie 0.02 over the deck)
BIT_NOL, BIT_NOR = 1 << 51, 1 << 52   # a deck point's flags: no left / right edge line painted by the page at this point
BIT_NOLANE = 1 << 60                  # (only in this module: a segment whose lane lines the page leaves out — a ramp's, where they
                                      # lie on another road's lanes — goes to the tile as `fn` [piece, segment, …]: a flag above
                                      # bit 52 would not survive JSON into JavaScript's doubles)
                                      # (a segment with either end flagged: the bake paints what is left of its line, `fp`)
WHITE, YELLOW = 0, 1


# ── the decks as the page draws them ─────────────────────────────────────────────────────────────────────────────
class Piece:
    """one `f` entry of a tile, in world metres, with the cross-section the page draws (tilework.js structures)"""
    def __init__(self, ij, fi, F):
        self.ij, self.fi, self.F = ij, fi, F
        n = (len(F) - 6) // 4; ox, oz = ij[0] * T, ij[1] * T
        self.n = n; self.kind = F[0]; self.lanes = F[4]
        self.X = [F[6 + 4 * i] / 10 + ox for i in range(n)]; self.Z = [F[7 + 4 * i] / 10 + oz for i in range(n)]
        self.FL = [F[9 + 4 * i] for i in range(n)]
        self.H = [F[8 + 4 * i] / 100 + (0.03 if self.FL[i] & 4 else 0.0) for i in range(n)]      # (the deck's top less the page's Y.street + 0.012)
        wl, wr = F[2] / 10, F[3] / 10
        self.WL = [wl - ((f >> 8) & 255) / 10 for f in self.FL]; self.WR = [wr - ((f >> 16) & 255) / 10 for f in self.FL]
        self.lw = (F[1] >> 8) / 100 if F[1] >> 8 else 3.66                               # (w28: a deck's own lanes' width, world.py deck_lane)
        self.tw = self.lanes * self.lw if self.kind < 2 else wl + wr - 4.2
        LL = [((f >> 32) & 255) / 10 for f in self.FL]; LR = [((f >> 40) & 255) / 10 for f in self.FL]
        if self.kind < 2: self.EL = [-self.tw / 2 + a for a in LL]; self.ER = [self.tw / 2 - b for b in LR]
        else: self.EL = [-self.tw / 2 + (wl - a) for a in self.WL]; self.ER = [self.tw / 2 - (wr - b) for b in self.WR]
        self.R = []
        for i in range(n):
            a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(self.X[b] - self.X[a], self.Z[b] - self.Z[a]) or 1
            self.R.append((-(self.Z[b] - self.Z[a]) / l, (self.X[b] - self.X[a]) / l))
    def at(self, i, o): return (self.X[i] + self.R[i][0] * o, self.Z[i] + self.R[i][1] * o)
    def hidden(self, i): return bool(self.FL[i] & 8 and self.FL[i + 1] & 8)
    def h_at(self, i, x, z):
        dx, dz = self.X[i + 1] - self.X[i], self.Z[i + 1] - self.Z[i]; L2 = dx * dx + dz * dz or 1e-9
        t = max(0.0, min(1.0, ((x - self.X[i]) * dx + (z - self.Z[i]) * dz) / L2)); return self.H[i] + (self.H[i + 1] - self.H[i]) * t
    def quad(self, i, oa_i, ob_i, oa_j, ob_j):
        j = i + 1; return SPolygon([self.at(i, oa_i), self.at(j, oa_j), self.at(j, ob_j), self.at(i, ob_i)]).buffer(0)


class Apron:
    """(xsec5) a terminal's paved gore (world.py gore_aprons, a tile's `ga`) as paint's surface: the neutral area IS
    paving up to the physical nose and the chevrons lie on it (the conductor, 14/12 07:57) — 1 cm under the decks"""
    apron = True
    def __init__(self, ij, gi, G):
        ox, oz = ij[0] * T, ij[1] * T; self.ij, self.fi = ij, -1 - gi
        self.rows = [((G[1 + 6 * k] / 10 + ox, G[2 + 6 * k] / 10 + oz, G[3 + 6 * k] / 100), (G[4 + 6 * k] / 10 + ox, G[5 + 6 * k] / 10 + oz, G[6 + 6 * k] / 100)) for k in range(G[0])]
    def quad(self, i):
        (a, b), (c, d) = self.rows[i], self.rows[i + 1]; return SPolygon([a[:2], c[:2], d[:2], b[:2]]).buffer(0)
    def h_at(self, i, x, z):
        (a, b), (c, d) = self.rows[i], self.rows[i + 1]
        return DK.apron_h(a, c, d, b, x, z)


class Decks:
    def __init__(self, tiles):
        self.pieces = []
        for ij, t in sorted(tiles.items()):
            for fi, F in enumerate(t.get('f', ())):
                if (len(F) - 6) // 4 >= 2: self.pieces.append(Piece(ij, fi, F))
        self.deck, self.lanes = [], []                 # (polygon, piece, segment)
        for p in self.pieces:
            for i in range(p.n - 1):
                if not p.hidden(i):
                    g = p.quad(i, -p.WL[i], p.WR[i], -p.WL[i + 1], p.WR[i + 1])
                    if not g.is_empty: self.deck.append((g, p, i))
                g = p.quad(i, p.EL[i], p.ER[i], p.EL[i + 1], p.ER[i + 1])
                if not g.is_empty and g.area > 0.05: self.lanes.append((g, p, i))
        for ij, t in sorted(tiles.items()):                                            # (xsec5: the paved gores too — paint lies on them as on decks)
            for gi, G in enumerate(t.get('ga', ())):
                a = Apron(ij, gi, G)
                for i in range(len(a.rows) - 1):
                    g = a.quad(i)
                    if not g.is_empty: self.deck.append((g, a, i))
        self.dtree = STRtree([d[0] for d in self.deck]); self.ltree = STRtree([d[0] for d in self.lanes])
        self._in = [d[0].buffer(-0.3) for d in self.lanes]
    def surface(self, x, z, near=None, decks_only=False):
        """the height of the drawn deck at (x, z) — of the one nearest `near` where decks lie over one another — or None
        (decks_only: not a paved gore)"""
        best = None
        for k in self.dtree.query(SPoint(x, z), predicate='intersects'):
            g, p, i = self.deck[k]
            if decks_only and getattr(p, 'apron', False): continue
            h = p.h_at(i, x, z)
            if best is None or (near is not None and abs(h - near) < abs(best - near)) or (near is None and h > best): best = h
        return best
    def on_other_lanes(self, x, z, h, own):
        """is (x, z) at height h more than 0.3 m inside the lanes of another road's deck (not `own`, a Piece's road)"""
        for k in self.ltree.query(SPoint(x, z), predicate='intersects'):
            g, p, i = self.lanes[k]
            if p is own or abs(p.h_at(i, x, z) - h) > 0.5: continue
            if same_road(p, own) or opposite(p, i, own, x, z): continue
            if self._in[k].contains(SPoint(x, z)): return True
        return False


def opposite(p, i, q, x, z):
    """does q run against p here (the other direction of one freeway: where the two overlap it is the cross-section's
    fault — freeway's median —, not a terminal's)"""
    best = None
    for k in range(q.n - 1):
        dx, dz = q.X[k + 1] - q.X[k], q.Z[k + 1] - q.Z[k]; L2 = dx * dx + dz * dz or 1e-9
        t = max(0.0, min(1.0, ((x - q.X[k]) * dx + (z - q.Z[k]) * dz) / L2)); d = (q.X[k] + dx * t - x) ** 2 + (q.Z[k] + dz * t - z) ** 2
        if best is None or d < best[0]: best = (d, dx, dz)
    ux, uz = p.X[i + 1] - p.X[i], p.Z[i + 1] - p.Z[i]
    return ux * best[1] + uz * best[2] < -0.3 * math.hypot(ux, uz) * math.hypot(best[1], best[2])


def same_road(p, q):
    """two pieces of one road: one goes on from the other in the next tile (an end point shared, the same cross-section)"""
    if p.kind != q.kind or p.F[2:5] != q.F[2:5]: return False
    for a in ((p.X[0], p.Z[0]), (p.X[-1], p.Z[-1])):
        for b in ((q.X[0], q.Z[0]), (q.X[-1], q.Z[-1])):
            if math.hypot(a[0] - b[0], a[1] - b[1]) < 0.15: return True
    return False


def page_lines(p, bits=True):
    """the lines the page draws on a deck piece (tilework.js): [(colour, width, [(x, z), …], 'edge L'|'edge R'|'lane', seg)]"""
    out = []
    for i in range(p.n - 1):
        if p.hidden(i): continue
        j = i + 1
        for side, o_i, o_j, col, bit, open_ in (('L', p.EL[i], p.EL[j], YELLOW if p.kind < 2 else WHITE, BIT_NOL, 1), ('R', p.ER[i], p.ER[j], WHITE, BIT_NOR, 2)):
            if p.kind == 1 and not (p.FL[i] & open_ and p.FL[j] & open_) and not p.FL[i] & (1 << (27 + open_)): continue   # (xsec5: … nor a rail on its outer edge — RAIL_L / RAIL_R, bits 28, 29: along a paved gore the parapet bit went and the segment past the nose kept only its RAIL bit, its edge line lost — a loose end of ~5 m at 7 exits (bake b1); tilework.js reads the same)
            if bits and (p.FL[i] & bit or p.FL[j] & bit): continue
            out.append((col, W_NORMAL, [p.at(i, o_i), p.at(j, o_j)], 'edge ' + side, i))
        if p.kind < 2 and not (bits and (p.FL[i] & BIT_NOLANE and p.FL[j] & BIT_NOLANE)):
            for k in range(1, p.lanes):
                o = -p.tw / 2 + k * p.lw
                if o < max(p.EL[i], p.EL[j]) + 2 or o > min(p.ER[i], p.ER[j]) - 2: continue
                out.append((WHITE, 0.12, [p.at(i, o), p.at(j, o)], 'lane', i))
    return out


# ── geometry helpers ─────────────────────────────────────────────────────────────────────────────────────────────
def cum(P):
    c = [0.0]
    for a, b in zip(P, P[1:]): c.append(c[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return c
def point_at(P, C, s):
    s = max(0.0, min(C[-1], s))
    for k in range(len(P) - 1):
        if C[k + 1] >= s:
            L = (C[k + 1] - C[k]) or 1e-9; t = (s - C[k]) / L
            return (P[k][0] + (P[k + 1][0] - P[k][0]) * t, P[k][1] + (P[k + 1][1] - P[k][1]) * t)
    return P[-1]
def piece_of(P, C, s0, s1, step=1.0):
    if s1 - s0 < 1e-3: return []
    n = max(1, int(math.ceil((s1 - s0) / step))); return [point_at(P, C, s0 + (s1 - s0) * k / n) for k in range(n + 1)]
def ribbon(P, w):
    """a strip w wide along the polyline P → polygon"""
    if len(P) < 2: return None
    g = SLine(P).buffer(w / 2, cap_style='flat', join_style='mitre', mitre_limit=3.0)
    return None if g.is_empty else g
def dotted(P, on, off, w):
    C = cum(P); out = []; s = 0.0
    while s < C[-1] - 0.2:
        e = min(C[-1], s + on); g = ribbon(piece_of(P, C, s, e, 0.5), w)
        if g is not None: out.append(g)
        s += on + off
    return out
def solid(P, w): g = ribbon(P, w); return [g] if g is not None else []


# ── a description that stops short of the nose, carried on along the decks as drawn ─────────────────────────────────
def follow(D, P, kind, side, href, need):
    """P (a polyline of the description, from the node outwards) carried on along the drawn lane edge (`side` 'L' / 'R')
    of a deck of `kind` at about `href` that passes within 0.6 m of its last point, from piece to piece, every ~6 m, for
    `need` metres → the points added (and the same along that deck's other lane edge, for a ramp's outer edge)"""
    if len(P) < 2: return [], []
    (x1, z1), (x0, z0) = P[-1], P[-2]; dx, dz = x1 - x0, z1 - z0; l = math.hypot(dx, dz) or 1e-9; dx, dz = dx / l, dz / l
    add, other, got, used = [], [], 0.0, set()
    cur = (x1, z1)
    while got < need:
        best = None
        for p in D.pieces:
            if p.kind != kind or id(p) in used: continue
            E = p.ER if side == 'R' else p.EL
            for i in range(p.n):
                if abs(p.H[i] - href) > 1.5: continue
                x, z = p.at(i, E[i]); d = math.hypot(x - cur[0], z - cur[1])
                if d < 0.8 and (best is None or d < best[0]):
                    j = min(p.n - 1, i + 1); k = max(0, i - 1); ux, uz = p.X[j] - p.X[k], p.Z[j] - p.Z[k]; lu = math.hypot(ux, uz) or 1e-9
                    dot = (ux * dx + uz * dz) / lu
                    if abs(dot) > 0.6: best = (d, p, i, 1 if dot > 0 else -1)
        if best is None: break
        _, p, i, st = best; used.add(id(p))
        E = p.ER if side == 'R' else p.EL; O = p.EL if side == 'R' else p.ER
        pts = [(p.at(k, E[k]), p.at(k, O[k])) for k in (range(i, p.n) if st > 0 else range(i, -1, -1))]
        last = cur
        for (q, o) in pts[1:]:
            seg = math.hypot(q[0] - last[0], q[1] - last[1])
            if seg < 5.5: continue
            add.append([round(q[0], 1), round(q[1], 1)]); other.append([round(o[0], 1), round(o[1], 1)]); got += seg
            dx, dz = (q[0] - last[0]) / seg, (q[1] - last[1]) / seg; last = q
            if got >= need: break
        if last == cur: continue                                                       # (w45: a piece that ends here: the one that goes on is another, where its deck is wider — they are not written as one)
        cur = last
    return add, other


def carried_on(D, t, href):
    """a description whose nose is not reached: its main lane edge and its ramp's lane edges carried on along the decks
    (the description's own rows first, unchanged)"""
    t = dict(t); main_kind = 0 if t['kind'] in ('entrance', 'exit') else 1
    ms, rs = ('R', 'L') if t['side'] == 'right' else ('L', 'R')
    entry = t['kind'] in ('entrance', 'ramps join')
    if entry: ms, rs = ('L', 'R') if ms == 'L' else ('R', 'L')
    # (rows run from the node: at an entrance against the traffic — along a piece backwards; follow() walks either way,
    # but the sides are the piece's own: the main road's near edge is on the ramp's side in its travel, whichever way)
    ms = 'R' if t['side'] == 'right' else 'L'; rs = 'L' if t['side'] == 'right' else 'R'
    am, _ = follow(D, t['main_lane_edge'], main_kind, ms, href, 120.0)
    ar, ao = follow(D, t['ramp_lane_edge'], 1, rs, href, 120.0)
    n = min(len(am), len(ar))
    if n == 0: return None
    t['main_lane_edge'] = t['main_lane_edge'] + am[:n]; t['ramp_lane_edge'] = t['ramp_lane_edge'] + ar[:n]
    t['ramp_outer_edge'] = t['ramp_outer_edge'] + ao[:n]; t['line'] = t['line'] + [[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2] for a, b in zip(am[:n], ar[:n])]
    return t


# ── a terminal's paint ───────────────────────────────────────────────────────────────────────────────────────────
def describe(t):
    """→ dict of the rows' key places, or (None, why)"""
    M, R, RO = t['main_lane_edge'], t['ramp_lane_edge'], t['ramp_outer_edge']
    n = len(M)
    if n < 3: return None, 'fewer than 3 rows'
    entry = t['kind'] in ('entrance', 'ramps join')
    gap, gout = [], []
    for k in range(n):
        a, b = M[max(0, k - 1)], M[min(n - 1, k + 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1e-9
        dx, dz = dx / L, dz / L
        if entry: dx, dz = -dx, -dz                                                    # (the main road's travel: towards the node at an entrance)
        nx, nz = (-dz, dx) if t['side'] == 'right' else (dz, -dx)                       # (towards the ramp)
        gap.append((R[k][0] - M[k][0]) * nx + (R[k][1] - M[k][1]) * nz); gout.append((RO[k][0] - M[k][0]) * nx + (RO[k][1] - M[k][1]) * nz)
    ka = next((k for k in range(n) if gout[k] > 0.0), None)                             # the taper's end: the ramp's outer edge out of the main's lanes
    kb = next((k for k in range(n) if gap[k] >= 0.0), None)                             # the theoretical gore
    kn = next((k for k in range(n) if gap[k] >= NOSE_GAP), None)                        # the physical nose
    if t.get('nose') is not None:                                                      # (xsec5: … as the DESCRIPTION has it — world.py found it there (terminal_sides, terminals_whole: the first row whose lanes are NOSE_GAP apart, measured on r's normal) and stopped the rows at it; measured again here on the main edge's own normal from rows rounded to 0.1 m, the last row read 6.95–6.99 m and the nose "not described" at 6 terminals with the rule on)
        kd = next((k for k in range(n) if list(R[k]) == list(t['nose'])), None)
        if kd is not None and (kb is None or kd > kb): kn = kd                          # (… not where it falls at or before the theoretical gore as measured here: two links of the I 405 EXPR at (2453.7, −1517.1), (2444.7, −1504.9) lost their paint, replay of bake a3)
    if kb is None: return None, 'the ramp\'s lanes never come out of the main road\'s'
    if 'laid' in t:                                                                    # (w41: a ramp of I-405 laid as seen: painted as far as its last chevron was seen — where none was, the two lines to where they lie 3 m apart —, the flush paving beyond is bare)
        c_ = cum(M); kn = next((k for k in range(kb + 1, n) if (c_[k] - c_[kb] >= t['laid'] if t['laid'] else gap[k] >= 3.0)), n - 1); return (dict(ka=kb, kb=kb, kn=kn, gap=gap, entry=entry, short=False), None) if kn - kb >= 1 else (None, 'no neutral area described (the nose at the theoretical gore)')
    if ka is None or ka > kb: ka = kb
    short = kn is None
    if short: kn = n - 1
    if kn - kb < 1: return None, 'no neutral area described (the nose at the theoretical gore)'
    return dict(ka=ka, kb=kb, kn=kn, gap=gap, entry=entry, short=short), None


def gore_paint(t, d):
    """→ [(colour, polygon)] for one terminal, from its description"""
    M, R = [tuple(p) for p in t['main_lane_edge']], [tuple(p) for p in t['ramp_lane_edge']]
    ka, kb, kn = d['ka'], d['kb'], d['kn']
    out = []
    # the dotted line along the main road's lanes where the ramp's lane runs into or out of them (the taper): an exit's
    # dotted extension of the edge line (Fig. 3B-8 B), an entrance's dotted lane line (3B.04 ¶10, Fig. 3B-9 C)
    ka = max(0, ka - 1)                                                                   # (one row on: the page's edge line resumes at its next point)
    if kb > ka:
        P = M[ka:kb + 1]
        if d['entry']: P = P[::-1]                                                        # (the dashes counted from the theoretical gore)
        on, off = DOT_LANE if d['entry'] else DOT_EXT
        out += [(WHITE, g) for g in dotted(P if not d['entry'] else P, on, off, W_NORMAL)]
    # the two wide channelizing lines from the theoretical gore to the nose (3B.05; Fig. 3B-8 B, 3B-9 C)
    for E_ in (M, R): out += [(WHITE, g) for k in (range(kb, kn) if 'laid' in t else (None,)) for g in solid(E_[k:k + 2] if k is not None else E_[kb:kn + 1], W_WIDE)]   # (w41, `laid`: row by row, each at its own height)
    # the chevrons in the neutral area, each pointing at the traffic that comes (3B.24 ¶02)
    wedge = SPolygon(M[kb:kn + 1] + R[kb:kn + 1][::-1]).buffer(0)
    if not wedge.is_empty:
        inner = wedge.buffer(-W_WIDE / 2)
        mid = [((M[k][0] + R[k][0]) / 2, (M[k][1] + R[k][1]) / 2) for k in range(kb, kn + 1)]
        C = cum(mid); L = C[-1]
        s = CHEV_EVERY * 0.6
        while s < L - 1.0 and t.get('laid', 1):
            a = point_at(mid, C, s); b = point_at(mid, C, min(L, s + 0.5)); ux, uz = b[0] - a[0], b[1] - a[1]; l = math.hypot(ux, uz) or 1e-9; ux, uz = ux / l, uz / l
            if d['entry']: ux, uz = -ux, -uz                                             # (u: along the traffic's way; at an entrance the node side is downstream)
            # (rows run from the node: at an exit the traffic runs along the rows, at an entrance against them)
            nx, nz = -uz, ux
            arm = 25.0
            for sg in (1, -1):
                tip = (a[0] + (ux + sg * nx) * arm, a[1] + (uz + sg * nz) * arm)            # (45°: as far along as across)
                g = SLine([a, tip]).buffer(W_CHEV / 2, cap_style='flat').intersection(inner)
                if not g.is_empty: out.append((WHITE, g))
            s += CHEV_EVERY
        # (the apex: the point of the chevron faces the traffic that comes — the arms open downstream)
    if 'laid' in t:                                                                      # (w41: past the painted nose the ramp's own left edge line, yellow, beside the gore's paving: the page draws a ramp's edge line by its barrier, and there is none here)
        out += [(YELLOW, g) for k in range(kn, len(R) - 1) for g in solid(R[k:k + 2], W_NORMAL)]
    return out


def tri(g):
    """a polygon (or several) → triangles [(x, z) × 3]"""
    out = []
    for poly in (g.geoms if hasattr(g, 'geoms') else [g]):
        if poly.is_empty or poly.geom_type != 'Polygon' or poly.area < 1e-4: continue
        try: tr = shapely.constrained_delaunay_triangles(poly)
        except Exception: tr = None
        if tr is None: continue
        for q in tr.geoms:
            c = list(q.exterior.coords)[:3]
            if len(c) == 3: out.append(c)
    return out


def carpool_left(tg):
    """(D) the map gives the carpool lane as the leftmost: `hov:lanes` (left to right) begins with `designated`, and the
    road has another lane beside it"""
    v = tg.get('hov:lanes', '').split('|'); return len(v) > 1 and v[0] == 'designated'


def run(tiles, terminals, counts=None, ways=None, signs=None, hov=None):  # (signs: dict(roads, ntag, paved) — the freeway's signs too)
    """the bake's step: flags the deck points whose edge line the page leaves out, writes each tile's `fp` (the paint
    the bake lays: triangles) and returns the audits (index.json `paint`). `ways`: way id → its tags (for the signs)."""
    D = Decks(tiles); D0 = Decks(tiles)
    audit = collections.OrderedDict()
    before = lines_on_lanes(D, bits=False)
    audit['deck lines on another road\'s lanes, before the rule (m)'] = round(before[0], 1)
    audit['loose ends of lines at terminals, before'] = None
    # 1. the rule for every deck line: no edge line where it lies on another road's lanes (an edge line across a mouth,
    #    a ramp's line across its freeway's lane — SEEN.md A's yellow stub)
    nflag = 0
    for p in D.pieces:
        for i in range(p.n - 1):
            for oi, oj, bit in ((p.EL[i], p.EL[i + 1], BIT_NOL), (p.ER[i], p.ER[i + 1], BIT_NOR)):
                A, B = p.at(i, oi), p.at(i + 1, oj); n = max(2, int(math.hypot(B[0] - A[0], B[1] - A[1]) / 0.5))   # (w28: every half metre: a line of 3.9 m looked at in 4 places crossed a ramp's lane between two of them)
                if any(D.on_other_lanes(A[0] + (B[0] - A[0]) * k / n, A[1] + (B[1] - A[1]) * k / n, p.H[i] + (p.H[i + 1] - p.H[i]) * k / n, p) for k in range(n + 1)):
                    p.FL[i] |= bit; p.FL[i + 1] |= bit; nflag += 1
            if p.kind == 1 and p.lanes > 1:                                             # (a ramp's lane lines likewise)
                for k in range(1, p.lanes):
                    o = -p.tw / 2 + k * p.lw; A, B = p.at(i, o), p.at(i + 1, o); n = max(2, int(math.hypot(B[0] - A[0], B[1] - A[1]) / 0.5))   # (31/12/2026: every half metre too: a line of two metres looked at in its ends alone crossed Sepulveda's lanes between them, (-117.5, -1174))
                    if any(D.on_other_lanes(A[0] + (B[0] - A[0]) * m / n, A[1] + (B[1] - A[1]) * m / n, p.H[i] + (p.H[i + 1] - p.H[i]) * m / n, p) for m in range(n + 1)):
                        p.FL[i] |= BIT_NOLANE; p.FL[i + 1] |= BIT_NOLANE; nflag += 1; break
    # 2. each terminal: the gore's paint; its main road's near edge line from the theoretical gore to the nose and the
    #    ramp's near edge line from the node to the nose give way to the channelizing lines
    # (two ramps that join or part are described twice, each as the other's main road: painted once — the main road the
    # one with more lanes, else the one the other lies to the right of)
    pairs = collections.defaultdict(list)
    for t in terminals:
        if t['kind'].startswith('ramps'): pairs[(tuple(t['node']), t['kind'], frozenset((t['main']['way'], t['ramp']['way'])))].append(t)
    once = []
    for t in terminals:
        if t['kind'].startswith('ramps'):
            g = pairs[(tuple(t['node']), t['kind'], frozenset((t['main']['way'], t['ramp']['way'])))]
            if len(g) > 1 and max(g, key=lambda q: (q['main']['lanes'] - q['ramp']['lanes'], q['side'] == 'right')) is not t: continue
        once.append(t)
    audit['meetings of two ramps described twice (painted once)'] = len(terminals) - len(once)
    paint, painted, bad, bare = [], [], [], []
    for t in once:
        d, why = describe(t)
        if d is None or d['short']:                                                       # (carried on along the decks as drawn)
            h0 = None
            for q in (t['main_lane_edge'][-1] if t['main_lane_edge'] else None, t['node']):
                if q is not None: h0 = D.surface(q[0], q[1])
                if h0 is not None: break
            t2 = carried_on(D, t, h0) if h0 is not None and len(t['main_lane_edge']) >= 2 else None
            if t2 is not None:
                d2, why2 = describe(t2)
                if d2 is not None and (d is None or not d2['short'] or d2['kn'] > d['kn']):
                    t, d, why = t2, d2, None; audit['terminals carried on along the decks past their description'] = audit.get('terminals carried on along the decks past their description', 0) + 1
        if d is None: bad.append(dict(node=t['node'], kind=t['kind'], why=why)); continue
        if d['short']: audit['terminals whose nose is not described: neutral area to the description\'s end'] = audit.get('terminals whose nose is not described: neutral area to the description\'s end', 0) + 1
        M, R = t['main_lane_edge'], t['ramp_lane_edge']
        href = None
        for q in (M[d['kb']], M[0], t['node']):
            href = D.surface(q[0], q[1])
            if href is not None: break
        if href is None: bad.append(dict(node=t['node'], kind=t['kind'], why='no deck under its description')); continue
        gl = SLine(M[d['kb']:d['kn'] + 1]); rl = SLine(R[:d['kn'] + 1])
        if 'laid' in t and d['kb'] > 0: gl = SLine(M[:d['kn'] + 1]); g_ = ribbon(M[:d['kb'] + 1], 0.8); bare += [g_] if g_ is not None else []   # (w41: beside a lane that is still opening the freeway has no edge line: it goes out with the lane)
        side_main = BIT_NOR if t['side'] == 'right' else BIT_NOL; side_ramp = BIT_NOL if t['side'] == 'right' else BIT_NOR
        Hs = {}; h_ = href                                                             # (w41: the decks' height along the gore, row by row: over 110 m a freeway climbs 3 to 4 m, and what lay 2.5 m over the gore's beginning was cut away)
        for k in list(range(d['kb'], len(M))): h_ = next((v for v in (D.surface(M[k][0], M[k][1], near=h_),) if v is not None and abs(v - h_) < 1.5), h_); Hs[k] = h_
        near_h = lambda g: Hs[min(Hs, key=lambda k: (M[k][0] - g.centroid.x) ** 2 + (M[k][1] - g.centroid.y) ** 2)]
        for p in D.pieces:
            for i in range(p.n):
                if abs(p.H[i] - (href if 'laid' not in t else near_h(SPoint(p.X[i], p.Z[i])))) > 2.0: continue
                for o, bit, ln in ((p.ER[i] if side_main == BIT_NOR else p.EL[i], side_main, gl), (p.EL[i] if side_ramp == BIT_NOL else p.ER[i], side_ramp, rl)):
                    x, z = p.at(i, o)
                    if ln.distance(SPoint(x, z)) < 0.6: p.FL[i] |= bit; nflag += 1
        for col, g in gore_paint(t, d): paint.append((col, g, near_h(g) if 'laid' in t else href))
        painted.append(t['node'])
    # (E) the arrow in each lane of an on-ramp near its foot, where the map's `turn:lanes` on the ramp at the foot gives a
    # lane `through` (SEEN.md A: a white straight arrow near the foot). Caltrans A24A's freeway arrow NOT read: 8.0 m long,
    # its head 1.2 m across and 2.4 m long, its shaft 0.3 m (GUESSED); 15 m up from the foot (GUESSED).
    if signs is not None:
        nd0 = collections.defaultdict(list)
        for r in signs['roads']: nd0[r['nd'][0]].append(r); nd0[r['nd'][-1]].append(r)
        arrows = 0; other = 0
        for r in signs['roads']:
            if r['cls'] != 'motorway_link' or not any(q['cls'] not in ('motorway', 'motorway_link', 'trunk_link') and q is not r for q in nd0[r['nd'][0]]): continue
            tl = r['tg'].get('turn:lanes', '')
            if not tl: continue
            P = r['p']; C = cum(P)
            if C[-1] < 25.0: continue
            a0 = point_at(P, C, 15.0); a1 = point_at(P, C, 16.0); ux, uz = a1[0] - a0[0], a1[1] - a0[1]; l = math.hypot(ux, uz) or 1e-9; ux, uz = ux / l, uz / l
            o_ = XS.shift_at(r, 15.0 * r['cl'][-1] / C[-1]) if r.get('xs') else 0.0; a0 = (a0[0] - uz * o_, a0[1] + ux * o_)   # (its lanes as laid: xsec.py moves them off the map's line)
            lanes = tl.split('|'); tw = len(lanes) * 3.66
            for k, v in enumerate(lanes):
                if 'through' not in v.split(';') or v.split(';') != ['through']: other += 1; continue
                o = -tw / 2 + 3.66 * (k + 0.5); cx, cz = a0[0] - uz * o, a0[1] + ux * o
                F = lambda u, w: (cx + ux * u - uz * w, cz + uz * u + ux * w)
                g = SPolygon([F(-4.0, -0.15), F(1.6, -0.15), F(1.6, -0.6), F(4.0, 0.0), F(1.6, 0.6), F(1.6, 0.15), F(-4.0, 0.15)])
                h = D.surface(cx, cz)
                if h is None: other += 1; continue
                paint.append((WHITE, g, h)); arrows += 1
        audit['arrows at on-ramps\' feet (turn:lanes through)'] = arrows
        audit['lanes at on-ramps\' feet whose turn:lanes is not a plain through, or off the deck (no arrow)'] = other
    # 3. what is left of a flagged edge line: painted by the bake where it is neither on another road's lanes nor laid
    #    over by the terminal's own lines (the page leaves out a whole segment with a flagged end)
    covers = [g for _, g, _ in paint] + bare
    cover = STRtree(covers) if covers else None
    for p in D.pieces:
        for i in range(p.n - 1):
            if p.hidden(i): continue
            j = i + 1
            for side, o_i, o_j, col, bit, open_ in (('L', p.EL[i], p.EL[j], YELLOW if p.kind < 2 else WHITE, BIT_NOL, 1), ('R', p.ER[i], p.ER[j], WHITE, BIT_NOR, 2)):
                if p.kind == 1 and not (p.FL[i] & open_ and p.FL[j] & open_) and not p.FL[i] & (1 << (27 + open_)): continue   # (xsec5: … nor a rail on its outer edge — RAIL_L / RAIL_R, bits 28, 29: along a paved gore the parapet bit went and the segment past the nose kept only its RAIL bit, its edge line lost — a loose end of ~5 m at 7 exits (bake b1); tilework.js reads the same)
                if not (p.FL[i] & bit or p.FL[j] & bit): continue
                A, B = p.at(i, o_i), p.at(j, o_j); L = math.hypot(B[0] - A[0], B[1] - A[1]); n = max(1, int(L / 0.5)); run_ = []
                for k in range(n + 1):
                    x, z = A[0] + (B[0] - A[0]) * k / n, A[1] + (B[1] - A[1]) * k / n; h = p.H[i] + (p.H[j] - p.H[i]) * k / n
                    want = not D.on_other_lanes(x, z, h, p)
                    if want and cover is not None:
                        pt = SPoint(x, z)
                        if any(covers[m].distance(pt) < 0.35 for m in cover.query(pt.buffer(0.4))): want = False
                    if want: run_.append((x, z))
                    if (not want or k == n) and len(run_) >= 2:
                        g = ribbon(run_, W_NORMAL)
                        if g is not None: paint.append((col, g, p.H[i]))
                    if not want: run_ = []
    for t in tiles.values(): t.pop('fn', None)
    for p in D.pieces:
        for i in range(p.n): p.F[9 + 4 * i] = p.FL[i] & ~BIT_NOLANE
        for i in range(p.n - 1):
            if p.FL[i] & BIT_NOLANE and p.FL[i + 1] & BIT_NOLANE: tiles[p.ij].setdefault('fn', []).extend([p.fi, i])
    # 4. onto the decks: each polygon cut to the drawn deck at its height, in triangles, each point at the deck's height
    out = collections.defaultdict(list)
    def lay(col, tr_, hs, over):
        """a triangle of paint on a gore, a centimetre up where a deck lies over it there"""
        hs = [max([h] + [v for v in (q[1].h_at(q[2], x, z) for q in over if q[0].contains(SPoint(x, z))) if abs(v - h) < 0.12]) for (x, z), h in zip(tr_, hs)]
        cx = sum(x for x, _ in tr_) / 3; cz = sum(z for _, z in tr_) / 3; ij = (int(math.floor(cx / T)), int(math.floor(cz / T)))
        if ij in tiles:
            for (x, z), h in zip(tr_, hs): out[(ij, col)] += [int(round((x - ij[0] * T) * 100)), int(round((z - ij[1] * T) * 100)), int(round((h + 0.01) * 100))]
    off_area = 0.0; tris = 0; off_tris = 0; steep = 0; off_at, steep_at = [], []   # (xsec5: where — index.json, by 20 m)
    for col, g, href in paint:
        ds = [D.deck[k] for k in D.dtree.query(g, predicate='intersects')]
        c_ = {id(q): q[0].centroid.coords[0] for q in ds}; far_ = [q for q in ds if abs(q[1].h_at(q[2], *c_[id(q)]) - href) >= 2.5]; ds = [q for q in ds if abs(q[1].h_at(q[2], *c_[id(q)]) - href) < 2.5]      # (each deck at its own place: not one far below or above)
        while ds and far_:                                                          # (w46: … but the same deck further on: a line eighty metres long on a ramp of seven in a hundred lies six metres deeper at its other end — it was cut off where that came to 2.5 m, its last piece drawn up to the height it began at)
            on = [q for q in far_ if any(q[0].distance(d[0]) < 0.3 and abs(q[1].h_at(q[2], *c_[id(q)]) - d[1].h_at(d[2], *c_[id(q)])) < 0.9 for d in ds)]
            if not on: break
            ds += on; o_ = {id(q) for q in on}; far_ = [q for q in far_ if id(q) not in o_]
        if not ds: off_area += g.area; off_at.append((g.centroid.x, g.centroid.y, g.area)); continue
        for a in [q for q in ds if getattr(q[1], 'apron', False)]:                      # (w41: on a gore each stroke is cut to the two faces of every cell of it, and lies on them: in one piece over a cell that twists it went under)
            (p0, p1), (p2, p3) = a[1].rows[a[2]], a[1].rows[a[2] + 1]
            for F_ in (SPolygon([p0[:2], p2[:2], p3[:2]]), SPolygon([p0[:2], p3[:2], p1[:2]])):
                if F_.area < 1e-3: continue
                part = g.intersection(F_)
                if part.is_empty or part.area < 1e-3: continue
                for tr_ in tri(part): lay(col, tr_, [DK.apron_h(p0, p2, p3, p1, x, z) for x, z in tr_], [q for q in ds if not getattr(q[1], 'apron', False)])
                g = g.difference(F_)
        ds = [q for q in ds if not getattr(q[1], 'apron', False)]
        if g.is_empty or g.area < 1e-3: continue
        if not ds: off_area += g.area; off_at.append((g.centroid.x, g.centroid.y, g.area)); continue
        under = unary_union([q[0] for q in ds]); gi = g.intersection(under)
        off_area += max(0.0, g.area - gi.area)
        if g.area - gi.area > 0.05: off_at.append((g.centroid.x, g.centroid.y, g.area - gi.area))
        for tr_ in tri(gi):
            hs = []
            for x, z in tr_:
                pt_ = SPoint(x, z); q_ = min(ds, key=lambda q: q[0].distance(pt_)); n_ = q_[1].h_at(q_[2], x, z); h = D.surface(x, z, near=n_); h = n_ if h is None or abs(h - n_) > 0.8 else h
                hs.append(max([h] + [v for v in (q[1].h_at(q[2], x, z) for q in ds if q[0].distance(pt_) < 0.02) if abs(v - h) < 0.12]))   # (w46: where two decks overlap, the upper one's: the two halves of a line along their seam lay a centimetre apart, a dark thread down its middle)
            ex = max(math.hypot(tr_[a_][0] - tr_[b_][0], tr_[a_][1] - tr_[b_][1]) for a_, b_ in ((0, 1), (1, 2), (0, 2)))
            if max(hs) - min(hs) > 0.47 * max(ex, 1e-6): steep += 1; steep_at.append((sum(x for x, _ in tr_) / 3, sum(z for _, z in tr_) / 3)); continue                 # (steeper than 25°: it spans two decks at two heights — left out, counted)
            cx = sum(x for x, _ in tr_) / 3; cz = sum(z for _, z in tr_) / 3; ij = (int(math.floor(cx / T)), int(math.floor(cz / T)))
            if D.surface(cx, cz) is None: off_tris += 1
            if ij not in tiles: continue
            row = out[(ij, col)]
            for (x, z), h in zip(tr_, hs): row += [int(round((x - ij[0] * T) * 100)), int(round((z - ij[1] * T) * 100)), int(round(h * 100))]
            tris += 1
    for t in tiles.values(): t.pop('fp', None)
    for (ij, col), row in out.items(): tiles[ij].setdefault('fp', []).append([col] + row)
    after = lines_on_lanes(D, bits=True)
    audit['terminals'] = len(once)
    audit['terminals painted (channelizing lines and the neutral area)'] = len(painted)
    audit['terminals without their channelizing lines and neutral area'] = len(bad)
    audit['deck lines on another road\'s lanes (m)'] = round(after[0], 1)
    audit['edge lines across a ramp\'s mouth (m)'] = round(after[1], 1)
    audit['edge lines across a ramp\'s mouth, before the rule (m)'] = round(before[1], 1)
    audit['paint off the paving, cut away (m²)'] = round(off_area, 2)
    audit['triangles of paint off the drawn decks'] = off_tris
    audit['triangles of paint left out: they would span two decks at two heights'] = steep
    def by20(L, w):
        c = collections.defaultdict(float)
        for q in L: c[(round(q[0] / 20) * 20, round(q[1] / 20) * 20)] += w(q)
        return sorted([[k[0], k[1], round(v, 2)] for k, v in c.items()], key=lambda q: -q[2])
    audit['paint off the paving at (by 20 m: x, z, m²)'] = by20(off_at, lambda q: q[2])
    audit['triangles of paint that would span two decks, at (by 20 m: x, z, n)'] = by20(steep_at, lambda q: 1)
    audit['deck points whose edge line the page leaves out'] = nflag
    audit['triangles of paint'] = tris
    le = loose_ends(D, once, paint)
    audit['loose ends of lines at terminals'] = le[0]
    audit['loose ends of lines at terminals, before'] = loose_ends(D0, once, [], bits=False)[0]
    audit['not painted'] = bad
    audit['loose ends at'] = le[1][:40]
    if counts is not None: counts['paint: triangles of the terminals\' paint'] = tris
    # (D) the carpool lane's buffer: the pieces whose line between lanes 1 and 2 is a double wide solid white line — CA
    # MUTCD 2026 Table 3E-1 (read on a mirror of its text): buffer-separated, crossing prohibited, "a wide solid double
    # white line"; SEEN.md F: "set off by a double line". As one double line (no buffer space): GUESSED; its two lines
    # wide (0.30 m, as W_WIDE), 0.20 m apart (GUESSED). The page draws it (tilework.js, a tile's `fh`: piece indices).
    for t in tiles.values(): t.pop('fh', None)
    for ij, k in (hov or ()):
        if ij in tiles and k is not None: tiles[ij].setdefault('fh', []).append(k)
    audit['carpool lanes: deck pieces with the buffer\'s double line'] = sum(len(t.get('fh', ())) for t in tiles.values())
    if signs is not None:
        sg = collections.OrderedDict(); globals()['signs'](tiles, once, signs['roads'], ways, signs['ntag'], signs['paved'], sg, D); audit['signs'] = sg
    return audit


def lines_on_lanes(D, bits):
    """metres of the page's deck lines (edge lines, and a ramp's lane lines) lying more than 0.3 m inside another road's
    lanes at their height (not the other direction of one freeway; a freeway's lane lines where a ramp's lane runs into
    or out of its lanes are its own lanes' lines, not counted); and of those, the edge lines of a freeway across a ramp's lanes (a mouth)"""
    tot = mouth = 0.0
    for p in D.pieces:
        for col, w, (A, B), what, i in page_lines(p, bits):
            L = math.hypot(B[0] - A[0], B[1] - A[1]); n = max(1, int(L / 1.0))
            for k in range(n):
                x, z = A[0] + (B[0] - A[0]) * (k + 0.5) / n, A[1] + (B[1] - A[1]) * (k + 0.5) / n; h = p.H[i] + (p.H[i + 1] - p.H[i]) * (k + 0.5) / n
                if (p.kind == 1 or what.startswith('edge')) and D.on_other_lanes(x, z, h, p):
                    tot += L / n
                    if p.kind == 0 and what.startswith('edge'): mouth += L / n
    return tot, mouth


def loose_ends(D, terminals, paint, bits=True):
    """along each terminal's main lane edge (from the node to 30 m past the nose) and its ramp's lane edge (from the
    theoretical gore to 30 m past the nose): every stretch of more than 3.0 m (longer than a dotted line's gap, 9 ft) where no line is painted (the page's,
    with its flags, or the bake's) — a stretch is two loose ends"""
    segs = []
    for p in D.pieces:
        for col, w, P, what, i in page_lines(p, bits):
            if what.startswith('edge'): segs.append(SLine(P))
    segs += [g for _, g, _ in paint]
    tree = STRtree(segs) if segs else None; n = 0; at = []
    for t in terminals:
        d, why = describe(t)
        if d is None: continue
        for P, k0 in ((t['main_lane_edge'], 0), (t['ramp_lane_edge'], d['kb'])):
            P = [tuple(q) for q in P[k0:]]; C = cum(P); run_ = 0.0; s = 0.0
            # (only out to the description's end: beyond it the roads' own lines)
            while s <= C[-1]:
                x, z = point_at(P, C, s); pt = SPoint(x, z)
                hit = tree is not None and any(segs[m].distance(pt) < 0.5 for m in tree.query(pt.buffer(0.6)))
                if not hit: run_ += 0.5
                else:
                    if run_ > 3.0: n += 2; at.append([round(x, 1), round(z, 1), round(run_, 1)])
                    run_ = 0.0
                s += 0.5
            if run_ > 3.0: n += 2; at.append([round(P[-1][0], 1), round(P[-1][1], 1), round(run_, 1)])
    return n, at


# ── the freeway's signs (CA MUTCD 2014 Part 2: 2D.46 the freeway entrance package, Chapter 2E the guide signs of
#    freeways — NOT read: their sizes, heights and the structures' shapes are GUESSED; plain letters on plain panels: no
#    Interstate or state shield, which are emblems) ──────────────────────────────────────────────────────────────────
GORE_OFF = 0.6             # m: a gore EXIT panel's post from each deck's edge (guess: 2 ft lateral offset for a gore sign on a breakaway post, MUTCD from memory, not read — the conductor, 14/12 07:57; for this sign only)
POST_OFF = 1.8             # m: a post's face from the edge of a freeway's or ramp's paved shoulder (the brief; `poles`' rule)
KERB_OFF = 0.45            # m: from a kerb's face (AASHTO 1.5 ft lateral offset — as `poles`)
FOOT_ALONG = 10.0          # m along an on-ramp from its foot to its entrance package (GUESSED)
ABBR = [('Avenue', 'Ave'), ('Boulevard', 'Blvd'), ('Street', 'St'), ('Road', 'Rd'), ('Drive', 'Dr'), ('Highway', 'Hwy'),
        ('Freeway', 'Fwy'), ('Parkway', 'Pkwy'), ('North', 'N'), ('South', 'S'), ('East', 'E'), ('West', 'W'), ('Airport', 'Airport')]   # (CA MUTCD 1A.15's abbreviations, from memory, not read)
WORDS = {'north': 'NORTH', 'south': 'SOUTH', 'east': 'EAST', 'west': 'WEST', 'n': 'NORTH', 's': 'SOUTH', 'e': 'EAST', 'w': 'WEST'}


def short(s):
    out = []
    for w in s.split():
        out.append(next((b for a, b in ABBR if a == w), w))
    return ' '.join(out)


def route_number(ref):
    """'I 105 East' → ('105', 'EAST'); 'CA 107' → ('107', ''); plain numerals, no shield"""
    if not ref: return '', ''
    ref = ref.split(';')[0].strip(); parts = ref.split()
    num = next((p for p in parts if p.isdigit()), ''); word = next((WORDS[p.lower()] for p in parts if p.lower() in WORDS), '')
    return num, word


def miles(m):
    q = max(1, int(round(m / 1609.344 * 4)))                                           # (to a quarter mile)
    whole, frac = divmod(q, 4); f = ['', '1/4', '1/2', '3/4'][frac]
    s = (str(whole) if whole else '') + (' ' if whole and f else '') + f
    return s + (' MILES' if q > 4 else ' MILE')


def signs(tiles, terminals, roads, ways, ntag, paved, audit, D=None):
    """every on-ramp's foot: the entrance package; every exit: an overhead panel on one post (and the next exit's
    advance panel beside it), an EXIT panel in the gore. Each post stands off every paved and driven surface. → `fs`"""
    D = D or Decks(tiles)
    by_node = collections.defaultdict(list)
    for r in roads: by_node[r['nd'][0]].append(r); by_node[r['nd'][-1]].append(r)
    out = []; blocked = []
    def free(x, z, margin, deck_margin=POST_OFF):
        """no street's paving within `margin` (a kerb's face: 0.45 m) and no deck within `deck_margin` (a freeway's or
        ramp's shoulder edge: 1.8 m)"""
        return D.surface(x, z, decks_only=True) is None and not paved(x, z, margin) and not any(g.distance(SPoint(x, z)) < deck_margin for g in near_decks(x, z))
    def near_decks(x, z):                                                          # (the decks — not the paved gores, which only the gore's EXIT panel stands on)
        return [D.deck[k][0] for k in D.dtree.query(SPoint(x, z).buffer(POST_OFF + 0.5)) if not getattr(D.deck[k][1], 'apron', False)]
    def gore_free(x, z):
        """(xsec5; the conductor 14/12 07:57) the gore's EXIT panel: in the gore, on the ground or on the paved gore, its
        post GORE_OFF clear of each deck's edge, shoulder included — no street's paving within a kerb's offset"""
        return not paved(x, z, KERB_OFF) and not any(g.distance(SPoint(x, z)) < GORE_OFF for g in near_decks(x, z))
    def stand(P, C, s0, o0, steps, margin):
        """a place for a post: along P from s0, o0 m to its right, moved on (then out) until it is free"""
        for ds in steps:
            for do in (0.0, 1.0, 2.0, 3.0):
                (x, z) = point_at(P, C, s0 + ds); (x2, z2) = point_at(P, C, s0 + ds + 1.0); ux, uz = x2 - x, z2 - z; l = math.hypot(ux, uz) or 1e-9; ux, uz = ux / l, uz / l
                px, pz = x - uz * (o0 + do), z + ux * (o0 + do)
                if free(px, pz, margin): return px, pz, math.degrees(math.atan2(uz, ux))
        return None
    # 1. the entrance package at every on-ramp's foot (2D.46; SEEN.md A: green FREEWAY ENTRANCE, the route's number and
    #    direction, an arrow, on one post at the foot's right)
    feet = 0
    for r in roads:
        if r['cls'] != 'motorway_link': continue
        if not any(q['cls'] not in ('motorway', 'motorway_link', 'trunk_link') and q is not r for q in by_node[r['nd'][0]]): continue
        feet += 1
        tg = r['tg']; num, word = route_number(tg.get('destination:ref', ''))
        if not num:                                                                      # (the ramps it leads to, up to the freeway)
            q, seen = r, set()
            while q and not num and id(q) not in seen:
                seen.add(id(q)); nxt = [o for o in by_node[q['nd'][-1]] if o is not q and o['nd'][0] == q['nd'][-1] or (o['cls'] == 'motorway' and q['nd'][-1] in o['nd'])]
                for o in nxt:
                    num, word = route_number(o['tg'].get('destination:ref', '') or (o['tg'].get('ref', '') if o['cls'] == 'motorway' else ''))
                    if num: break
                q = nxt[0] if nxt else None
        P = r['p']; C = cum(P); xs = r.get('xs') or dict(tw=r['lanes'] * XS.lane_w(r['tg']), shr=2.4)
        at_ = stand(P, C, min(FOOT_ALONG, C[-1] * 0.4), xs['tw'] / 2 + xs['shr'] + KERB_OFF + 0.3, (0, -4, 4, 8, -8, 12), KERB_OFF)
        if at_ is None: blocked.append(['entrance', r['id'], [round(P[0][0], 1), round(P[0][1], 1)]]); continue
        out.append((0, at_[0], at_[1], 0.0, at_[2], 0.0, ['FREEWAY ENTRANCE', num, word]))
    # 2. every exit: an overhead panel on one post (a cantilever over the right-hand lanes) at the exit's start, the next
    #    exit's advance panel beside it; the EXIT panel in the gore beyond the nose (SEEN.md D; 2E — sizes GUESSED)
    exits = [t for t in terminals if t['kind'] == 'exit']
    def heading(t):
        M = t['main_lane_edge']; dx, dz = M[min(2, len(M) - 1)][0] - M[0][0], M[min(2, len(M) - 1)][1] - M[0][1]; l = math.hypot(dx, dz) or 1e-9; return dx / l, dz / l
    panels = 0
    for t in exits:
        rw = ways.get(t['ramp']['way'], ({}, []))[0] if ways else {}
        dest = short(rw.get('destination', '').split(';')[0]); dref = route_number(rw.get('destination:ref', ''))[0]
        jref = rw.get('junction:ref', '')
        if not jref and ways:
            nd = ways.get(t['ramp']['way'], ({}, []))[1]; jref = (ntag.get(nd[0], {}) if nd else {}).get('ref', '')
        if not dest and not dref: dest = short(t['main']['name']) or 'EXIT'
        ux, uz = heading(t); M = t['main_lane_edge'][0]; h = D.surface(M[0], M[1])
        if h is None: blocked.append(['exit panel', t['ramp']['way'], t['node']]); continue
        # the deck's edge beyond its lanes (where the drawn deck at its height ends), then the post off it
        side = 1 if t['side'] == 'right' else -1; nx, nz = -uz * side, ux * side; e = 0.0
        while e < 30.0:
            hh = D.surface(M[0] + nx * e, M[1] + nz * e, near=h)
            if hh is None or abs(hh - h) > 0.4: break
            e += 0.25
        ok = None
        for back in (0.0, -10.0, -20.0, -30.0, 10.0):
            for extra in (POST_OFF, POST_OFF + 1.5, POST_OFF + 3.0):
                px, pz = M[0] + ux * back + nx * (e + extra), M[1] + uz * back + nz * (e + extra)
                if free(px, pz, KERB_OFF): ok = (px, pz, e + extra); break
            if ok: break
        if ok is None: blocked.append(['exit panel', t['ramp']['way'], t['node']]); continue
        # the next exit of the same road ahead (within 5 km): its name and distance
        nxt = None
        for q in exits:
            if q is t or q['main']['ref'] != t['main']['ref'] or not t['main']['ref']: continue
            dx, dz = q['node'][0] - t['node'][0], q['node'][1] - t['node'][1]; a = dx * ux + dz * uz
            if a < 200 or a > 5000 or abs(dx * -uz + dz * ux) > 0.5 * a: continue
            qu = heading(q)
            if qu[0] * ux + qu[1] * uz < 0.3: continue
            if nxt is None or a < nxt[0]: nxt = (a, q)
        adv = ''
        if nxt:
            qw = ways.get(nxt[1]['ramp']['way'], ({}, []))[0] if ways else {}
            adv = short(qw.get('destination', '').split(';')[0]) or route_number(qw.get('destination:ref', ''))[0]
        # the arm: from the post over the outer lanes, to the main road's lanes' edge and two lanes in (GUESSED)
        out.append((1, ok[0], ok[1], h, math.degrees(math.atan2(uz, ux)), ok[2] + 3.66 * 1.5 * 1.0,
                    [('EXIT ' + jref) if jref else 'EXIT', dest, dref, 'adv:' + adv, miles(nxt[0]) if nxt else '', 'side:' + t['side']]))
        panels += 1
        # the gore's EXIT panel: 6 m beyond the nose (or the description's last row), between the two roads (GUESSED)
        d, _ = describe(t)
        if d:
            k = d['kn']; A, B = t['main_lane_edge'][k], t['ramp_lane_edge'][k]; hn_ = D.surface(A[0], A[1], decks_only=True)   # (the decks' height at the nose)
            spot = None
            for ahead in (3.0, 6.0, 9.0, 12.0, 15.0, 20.0, 25.0):                          # (the first free place beyond the nose)
                gx, gz = (A[0] + B[0]) / 2 + ux * ahead, (A[1] + B[1]) / 2 + uz * ahead
                hs_ = D.surface(gx, gz)                                                   # (on the paved gore at its height; on the ground only where the decks are at the ground's level — beside decks on fill or a bridge there is no ground at their height)
                if gore_free(gx, gz) and (hs_ is not None or (hn_ if hn_ is not None else h) <= 0.25): spot = (gx, gz); break
            if spot: out.append((2, spot[0], spot[1], D.surface(spot[0], spot[1]) or 0.0, math.degrees(math.atan2(uz, ux)), 0.0, ['EXIT', jref]))   # (on the paved gore at its height; else the ground)
            else: audit['exits whose gore EXIT panel has no free place (on paving or a deck)'] = audit.get('exits whose gore EXIT panel has no free place (on paving or a deck)', 0) + 1
    for t in tiles.values(): t.pop('fs', None)
    for kind, x, z, h, a, arm, words in out:
        ij = (int(math.floor(x / T)), int(math.floor(z / T)))
        if ij not in tiles: continue
        tiles[ij].setdefault('fs', []).append([kind, int(round((x - ij[0] * T) * 100)), int(round((z - ij[1] * T) * 100)), int(round(h * 100)), int(round(a * 10)), int(round(arm * 100))] + list(words))
    audit['on-ramps\' feet'] = feet
    audit['on-ramps\' feet with their entrance package'] = sum(1 for s in out if s[0] == 0)
    audit['on-ramps\' feet without their entrance package'] = feet - audit['on-ramps\' feet with their entrance package']
    audit['exits'] = len(exits)
    audit['exits with their overhead panel'] = panels
    audit['exits without their panel'] = len(exits) - panels
    audit['gore EXIT panels'] = sum(1 for s in out if s[0] == 2)
    audit['signs without a free place for their post'] = blocked
    return out
