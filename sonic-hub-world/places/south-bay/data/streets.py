"""The streets of a world, laid out the way California lays its streets out — the California MUTCD's markings and what
its cities build — from what OpenStreetMap says of each road. world.py calls layout() and cuts the result into tiles.

What the map gives, and what is made of it:
  lanes, lanes:forward/backward/both_ways, turn:lanes…   → a road's lanes from kerb to kerb (lanes_of)
  nodes that roads share                                  → where roads meet; several such points close together on a
                                                            divided road are one crossing
  highway=traffic_signals, highway=stop                   → who must stop there, and where
    (one that says which way it faces — traffic_signals:direction, direction — is the next crossing's ahead of it, not the nearest's)
  footway=crossing ways (crossing, crossing:markings)     → the crosswalks, where they really are and how they are painted
  service ways that end on a road                         → driveways: the walk drops for them, the kerb opens

The rules (what is drawn where the map does not say otherwise):
  · Lines between lanes. Opposite ways: a double yellow line. A middle lane for left turns from both sides: a solid
    yellow line with a broken one inside it, on either side. Lanes going the same way: a broken white line (7 ft of
    line, 17 ft of gap; 12 and 36 where traffic is fast), solid for the last 30 m before a signal and beside a lane to
    turn from. A quiet street of two lanes has no lines at all.
  · Cars at the kerb. A street of one lane each way has a strip along each kerb where cars park (2.4 m; no line marks
    it) — where there is room for it between the buildings, and the map does not say parking is forbidden.
  · Islands. Where a place knows them (`islands`), the middle lane holds raised, planted islands; between an island's
    end and a crossing the lane is a pocket to turn left from, with a white line on its traffic's side and an arrow.
  · Where roads meet. The kerbs are joined by a round corner (4.5 m between quiet streets, 7.5 m between big ones); the
    lines stop for the crossing. At a signal: a crosswalk on each arm the map marks one on (two white lines 3 m apart,
    or bars where the map says so), a limit line 1.2 m before it across the lanes that arrive, an arrow in each lane
    to turn from. At a stop sign: a limit line and the word STOP, no crosswalk unless the map has one. Elsewhere nothing.
  · Kerb and walk. A kerb with a concrete gutter along every street, a sidewalk at the kerb (none where the map says
    there is none: then the kerb alone), carried round each corner, with a yellow pad where the kerb is cut for wheels;
    at a driveway the walk drops to the road and the kerb opens.
  · Medians. Between the two roadways of a divided road, a raised median (planted where it is 2.4 m wide or more). It
    is one thing: laid from one of the two roadways across the whole room between them, running on from one piece of
    a roadway to the next, open only where something crosses both roadways (a street, a way in, a crosswalk in
    mid-block) — a side street on one roadway's kerb side does not open it, nor do two streets that end on the two
    roadways opposite each other with no way across between them (one crossing for its signal and its corners; the
    median runs on between them) — and its ends are round. Where it is open the room between the roadways is paved.
  · Where a street's width changes from one piece to the next it tapers over 24 m.

Everything is in metres in the world's frame (x east, z south). Sides: +1 is the right of a line's own direction."""
import bisect, math, collections, heapq, hashlib
import shapely, shapely.ops
from shapely.geometry import Polygon, LineString, Point
from shapely.geometry.polygon import orient
from geom import lens, at, sub, keep, unit, right, offset, rdp

GUT, WALKW, KERBW, XW = 0.5, 1.8, 0.3, 3.0              # the gutter; a walk at the kerb; a kerb with no walk; a crosswalk
# A walk here lies AT the kerb (no planted strip between: his photographs of 2015 and Street View at seven spots of four
# kinds of street), and El Segundo builds such a walk 6 ft wide (ESMC 15-31-4 B 1: 5 ft behind a parkway, 6 ft where it
# adjoins the curb) — WALKW, measured from the kerb's face. The big roads' walks are wider: Sepulveda's is about 3 m
# (Street View by the shops), Douglas's about 2.4 m. A place that knows a street's walk says so (layout: walks).
WALK_BY = {'trunk': 3.0, 'primary': 3.0, 'secondary': 2.4}
PARK = 2.4                                             # the strip along a kerb where cars park
QUIETW, QUIETL = 11.0, 3.1                             # a quiet street with cars parked along both kerbs: 36 feet from kerb to kerb, and what is left to drive in each way
MEDW = 1.2                                             # a raised median, at the least
ONEWAY = __import__('os').environ.get('ONEWAY', '1') == '1'   # (round 7, oneway) the rule below on — ONEWAY=0: off, as ai/w7 had it (the bench's baseline)
SHIFT_MAX = 0.5                                        # (round 7, oneway) the most a roadway is laid out from its map line for the room its pockets need (the conductor, 9/12 10:50)
LANE_MIN, POCKET_MIN = 3.05, 3.0                       # (round 7, oneway) the narrowest a divided arterial's through lane / pocket is laid where room is short: 10 ft — GUESSED (Caltrans HDM 301.1 / AASHTO, from memory, not read)
SHORT = []                                             # (round 7, oneway) the roadways whose pockets lacked room: their shortfall and what was assumed (index.json street_audit)
STRETCH_UNIT = False                                   # (round 7, oneway) lanes narrowed per stretch between crossings (True) or over the roadway's ways one into the next (False): True tried on the bench (b10) — crosswalks and lines off the paving at the crossings where the width changes, +15 / +12 on 46 spots; left off
LEAD_MAX = float(__import__('os').environ.get('LEAD_MAX', '1.2'))                                         # (round 7, oneway) a line is led across no more than this (a bigger difference — a pocket's outer kerb pushed out by metres — is the shortfall the conductor is told of; leading it ran lines over corners and crosswalks: bench b11)
LEAD_NEAR = 1.65                                         # (w28) m: a lane line goes on as the next way's nearest one, if that is no more than half a lane away
SEEN_LEAD_MAX = 4.0                                     # (round 8, lines3) m: the most a line is led across where a seen pair's stretch ends (over the seen taper or 1:20, away from a crossing; GUESSED)
POCKET_ADDED = __import__('os').environ.get('POCKET_ADDED', '1') == '1'    # (round 8, lines2) lanes a pair's roadway gains before a crossing are a pocket at the median (layout, SEEN.md H)
TAPER_STEEP = float(__import__('os').environ.get('TAPER_STEEP', '0.2'))   # (round 8, lines2) the steepest a fitted taper may be (1:5; GUESSED)
POCKET_LEN_MAX = 100.0                                 # (round 8, lines2) m: the longest way whose gained lanes are taken for a pocket (SEEN.md H: the pocket opens about 47 m before the stop line; 100 GUESSED) — a longer way gains a lane, not a pocket (33rd St, 295 m)
TAPER_FIT = __import__('os').environ.get('TAPER_FIT', '1') == '1'          # (round 8, lines2) a way's tapers fitted inside it (layout, below) — 0: as round 7 (the bench's baseline)
INSET_LEAD = __import__('os').environ.get('INSET_LEAD', '1') == '1'        # (round 8, lines2) a left edge line led across a change of the median's inset (paint, below)
LEAD_FROM = __import__('os').environ.get('LEAD_FROM', 'right')                   # (round 8, lines2) a lane is one thing across a joint, its lanes counted from the median outward (the conductor, 9/12): a lane added or dropped is added or dropped at the kerb side, the through lanes run straight on — 'right': round 7's count from the outer kerb
LEAD_MIN, LEAD_RATE = 30.0, 20.0                       # (round 7, oneway) a lane line led sideways: over 30 m at least, 1:20 or flatter (GUESSED; CA MUTCD 3B, from memory)
NOSE_W = 0.6                                           # (round 7, oneway) a median's nose beside a left-turn pocket cut into it, at the least (2 ft: from memory, not read — Caltrans HDM 405.2 / Standard Plans; GUESSED)
TAPER = 12.0                                           # either side of the point where a street's width changes
EASE = 24.0                                            # … and of the point where its centre line moves sideways (a turn lane beginning: 1 in 28)
TWO_LEAD_MAX, TWO_LEAD_MIN = 2.4, 16.0                  # (w25) the same on a two-way street: the most a line is led across at a joint, the shortest stretch it takes on either side (GUESSED)
LINE_W = 0.11                                          # a painted line's width (11 cm, as the marks are drawn): a line within it of another lies on it
SLIP_APART = 18.0                                       # (w37) m: a turning lane that comes out farther than this from the crossing is not a part of it (nearer, the two outlines would run into each other)
STUB_M2 = 25.0                                         # … unless it is this wide a piece, m²: a lawn, no stub (GUESSED)
STUB = 8.0                                             # the shortest piece of median left between a crosswalk's gap and the next opening
PINCH = 6.0                                            # (w31) m: the shortest a pocket's taper is made, between two pockets back to back (GUESSED)
NOSE_IN = 2.0                                          # (w46) m: how far past the edge of a street that crosses a divided road its bed's nose stands (GUESSED: read off the aerial picture at a dozen of Hawthorne Boulevard's, 1 to 3 m)
NOSE = 1.5                                             # how far a median's nose runs from its tip to its full width
PAIRW = 80.0                                           # the widest room between the two roadways of a divided road that a street crosses as one crossing
VEE = 22.0                                             # how far out the map's two lines of a divided road have come apart to where its roadways really run
VEE_FAR, VEE_DONE, VEE_DENT = 60.0, 0.06, 0.5              # (B3) … at most, where the map draws them coming together more slowly; how fast they still come apart where they run side by side; how far in the outer kerb may stand there, m
MERGES = []                                            # (B3) the outer kerbs where a divided road becomes one: (from, to, the crossing's points, the two ways) — a route's line keeps its room from them
DENTS = []                                             # (B3) where an outer kerb was run on past VEE: (x, z, how far in it stood, how far out it now begins)
ARTERIAL = ('trunk', 'primary', 'secondary', 'tertiary')
QUIET = ('residential', 'living_street', 'unclassified')
NOKERB = ('motorway', 'motorway_link', 'trunk_link')
STREET, STREET_BOX, GUTTER, WALK, LAWN, APRON, MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH = range(9)    # bands and outlines
CROSS_READ = {}                                                                    # (w43) the crosswalks and limit lines beside his drives as the aerial picture has them (cross_read.json, stops.py), set by world.py
FIGS_READ = []                                                                     # (w43) {at: the lane's middle at its limit line, arrows: [metres behind it, …]}: the arrows in the lanes to turn from, off the same picture (cross_read.json `lanes`)
XWIDE = {}                                                                         # (w43) how wide a crosswalk read there is, by its first point
DUMP = None                                                                        # (w43: a dict with lists `stops` and `cross`: where every limit line and crosswalk is laid is written there, for stops.py)
PAINT_ROWS = []                                        # (run 4, sides) frontage_seen.json `paint` rows a junction's paint reads — `stop` (a limit line's place, its lanes, the word's distance), `figure` (an arrow, the word STOP), `mark` (a line) — set by world.py before layout
ISLAND_ROWS = []                                       # (w31) kerbs_seen.json `islands`: what an island between two roadways is paved with where it was seen ({box, ground: pavers}: its kind stays 6, and 16 is the bricks inside its kerb) — set by world.py before layout
STRIP_KIND = {'grass': LAWN, 'grasses': 9, 'earth': 10, 'red pavers': 11, 'dry grass': 12, 'paved': 13, 'slabs': 14}   # (run 9: 14 grass with white stepping slabs laid slantwise)   # (run 5: 13 the strip paved as the walk is — the walk at the kerb, tree wells in it)   # (run 4, sides) what a strip between kerb and walk is (a walks row's strip_kind): the tiles' `ks` kind — tilework.js draws each
STRIP_NAMES = {v: k for k, v in STRIP_KIND.items()}
def densed(P, step):
    """the polyline P with a point every step metres of it"""
    out = [tuple(P[0])]
    for a, b in zip(P, P[1:]):
        n = max(1, int(math.ceil(math.dist(a, b) / step))); out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return out

def proj_span(r, a, b):
    """(run 4) the part of road r's line between the projections of points a and b: (from, to) along it"""
    cl_ = lens(r['p']); out = []
    for q in (a, b):
        best = None
        for i in range(len(r['p']) - 1):
            d_, t_ = seg_dist(q, r['p'][i], r['p'][i + 1])
            if best is None or d_ < best[0]: best = (d_, cl_[i] + t_ * (cl_[i + 1] - cl_[i]))
        out.append(best[1])
    return min(out), max(out)
YEL, WHT, WHT_LONG, BARS, YEL_LONG, WHT_DASH, YEL_DASH, BARS_YEL = range(8)                               # painted lines
A_LEFT, A_THRU, A_RIGHT, A_LEFT_THRU, A_THRU_RIGHT, STOP, A_LEFT_RIGHT, ONLY, PAD, KEEP, CLEAR = range(11)    # painted figures

def turns_of(s):
    """'left|through;right|' → [{'left'}, {'through', 'right'}, set()]"""
    return [set(t for t in part.split(';') if t and t != 'none') for part in s.split('|')] if s else []

def lanes_of(tg, n, oneway):
    """A road's lanes from its left kerb to its right, looking along the way: [(which way, what turns)] — 'b' against
    the way, 'c' a middle lane for left turns from both sides, 'f' with it; turns as the map lists them (empty: none
    said). n: how many lanes it has where the map gives only that."""
    num = lambda k: int(tg[k]) if tg.get(k, '').isdigit() else None
    if oneway:
        t = turns_of(tg.get('turn:lanes', '')); return [('f', t[i] if i < len(t) else set()) for i in range(max(1, n))]
    f, b, c = num('lanes:forward'), num('lanes:backward'), num('lanes:both_ways') or 0
    if f is None and b is None:
        if n <= 1: return [('x', set())]
        c = 1 if n % 2 == 1 else 0; f = b = (n - c) // 2
    elif f is None: f = max(1, n - b - c)
    elif b is None: b = max(1, n - f - c)
    tf, tb = turns_of(tg.get('turn:lanes:forward', '')), turns_of(tg.get('turn:lanes:backward', ''))
    # the lanes against the way are listed as their own drivers see them, left to right: here that is right to left
    return [('b', tb[i] if i < len(tb) else set()) for i in range(b)][::-1] + [('c', set())] * c + [('f', tf[i] if i < len(tf) else set()) for i in range(f)]

def parks(tg, cls, prof, oneway):
    """does a street have a strip for parked cars along each kerb: one lane each way, no lanes to turn from, of a class
    that people park on, and the map not saying otherwise"""
    if oneway or cls not in QUIET + ('tertiary',) or [d for d, _ in prof] != ['b', 'f'] or any(t for _, t in prof): return False
    said = ' '.join(tg.get(k, '') for k in ('parking:both', 'parking:left', 'parking:right', 'parking:lane:both', 'parking:lane:left', 'parking:lane:right'))
    return 'no' not in said and 'separate' not in said

def strips_of(s, tg, turns=None):
    """(w31) a two-way street's strips from the left kerb to the right one, by their letters (b f: a lane against the way, along it; c: a middle lane; m: a painted median; q p: the strip at the kerb, cars or a cycle lane) → [(letter, the turns
    its lane has)]: those seen (turns: from the left), or the map's where it has as many lanes that way"""
    n = tg.get('lanes', '').split(';')[0]; L = lanes_of(tg, int(n), False) if n.isdigit() and int(n) else []; out = [(c, set()) for c in s]
    for d in 'bf':
        mine = [i for i, c in enumerate(s) if c == d]; theirs = [{v for v in t.split(';') if v} for t in turns[d]] if turns and d in turns else [set(t) for e, t in L if e == d]
        if len(mine) == len(theirs):
            for i, t in zip(mine, theirs): out[i] = (d, t)
    return out
def fit_lanes(prof, w, lines, cars=None):
    """(w25) a two-way street's strips from kerb to kerb, each way they could be: {'qbbcffp': (the strips, their widths or None, (a line painted beside the strip at the left kerb?, at the right?), what it costs)}. prof: its lanes as the map has them. lines: the lines that were READ on it (kerbs.py: kind 'y'
    or 'w', how far right of the middle, how much it stands out); cars: (metres looked at, cars standing along the left kerb, along the right one). The map says how many lanes; the lines, the width and the cars say what it does not: whether
    there is a middle lane, or a row of parked cars, and how wide each strip is. Each way the strips could be (the map's lanes; with a middle lane between two yellow lines; with cars parked along one kerb or both) is laid on the lines as
    well as it goes, in their order: a boundary between strips on a line of its kind, or on none and then midway; what is left over on either side costs, and so does a strip too narrow or too wide for what it is, a row for cars where
    none stand, none where they do. Where too little was read the width alone and the cars decide (its widths None: they share what there is)"""
    L = sorted((float(x), k, float(g), float(ye)) for k, x, g, ye in lines if abs(x) < w / 2 - 1.0)
    if not any(k == 'y' for _, k, _, _ in L) and sum(1 for _, k, _, _ in L if k == 'w') < 2: L = []
    base = [(d, set(t)) for d, t in prof if d not in 'pq']; dirs = [d for d, _ in base]
    if ('b' not in dirs or 'f' not in dirs) and set(dirs) != {'f'}: return {}
    n = max((i for i, d in enumerate(dirs) if d == 'b'), default=-1) + 1; pocket = 'left' in base[n - 1][1] or (n < len(base) and base[n][0] == 'f' and 'left' in base[n][1]); V = [(base, 0.0)]
    if 'c' not in dirs and not pocket: V.append((base[:n] + [('c', set())] + base[n:], 0.2))
    if 'c' in dirs: V.append(([q for q in base if q[0] != 'c'], 0.45))               # (an odd number of lanes, taken for a middle one)
    one = set(dirs) == {'f'}
    if one: V = [(base, 0.0)] + ([(base[:-1], 0.8)] if len(base) > 2 and not base[-1][1] - {'through'} else [])   # (w28: a divided street's roadway: cars stand at its outer kerb alone, and the map may have counted their row as a lane)
    def stand(side, row):                                                          # (what the cars seen along a kerb say of a row for them there)
        if not cars or cars[0] < 60: return 0.0
        v = 100.0 * cars[1 + side] / cars[0]; return max(0.0, 1 - v) * (0.8 if len(base) >= 4 else 0.4) * (0.15 if any(1.9 <= w / 2 + (x if side == 0 else -x) <= 3.9 for x, *_ in L) else 1.0) if row else min(1.2, 0.6 * v)   # (a line that far in from the kerb: a strip is there, cars or not — a shoulder, a cycle lane)
    Q, P_ = ('q', set()), ('p', set()); V = [(a + v + z, c + k + stand(0, bool(a)) + stand(1, bool(z))) for v, c in V for a, z, k in (([], [], 0.0), ([Q], [P_], 0.1), ([Q], [], 0.3), ([], [P_], 0.3)) if not one or not a and (z or len(v) == len(base))]
    def kind(a, c): return 'w' if a in 'pq' or c in 'pq' else 'y' if a != c else 'w'   # (yellow between the two directions, and on either side of a middle lane)
    def wide(d, x, edge):                                                          # what a strip x wide costs, being what it is (edge: it has the gutter in it)
        lo, hi = ((2.1, 3.4) if d in 'pq' else (1.8, 4.6) if d == 'c' else (3.0, 5.3) if edge else (2.7, 4.6)); return 0.0 if lo <= x <= hi else min(3.0, (lo - x) * 2.5 if x < lo else (x - hi) * 0.7)
    out = {}
    for P, c0 in V:
        m = len(P); sig = ''.join(d for d, _ in P); k = sum(1 for d in sig if d in 'pq'); lw = (w - 1.2 - 2.4 * k) / max(1, m - k)
        if not L: out[sig] = (P, None, (False, False), round(c0 + sum((3.0 - lw) * 2.5 if lw < 3.0 else max(0.0, lw - 3.75) * 0.6 for d in sig if d not in 'pq'), 2)); continue
        K = [None] + [kind(P[i - 1][0], P[i][0]) for i in range(1, m)] + [None]; weak = [P[i - 1][0] == 'q' or P[i][0] == 'p' for i in range(1, m)]; pts = [(-w / 2, None, 0.0, 0.0)] + L + [(w / 2, None, 0.0, 0.0)]; N = len(pts)
        left_ = [0.0]                                                              # what the lines passed over cost, summed
        for x, k, g, ye in L: left_.append(left_[-1] + (1.0 if k == 'y' else 0.5) * min(1.0, g / 7.0))
        def span(j0, j1, x0, x1):                                                  # the strips j0 … j1 − 1 between x0 and x1, no line on what parts them: a row of cars its 2.6 m, the lanes the rest
            D = [d for d, _ in P[j0:j1]]; k = sum(1 for d in D if d in 'pq'); r = (x1 - x0) - 2.6 * k
            if k == len(D): W_ = [(x1 - x0) / len(D)] * len(D)
            else: W_ = [2.6 if d in 'pq' else r / (len(D) - k) for d in D]
            return W_, sum(wide(d, v, j0 + i == 0 or j0 + i == m - 1) for i, (d, v) in enumerate(zip(D, W_))) + sum(0.1 if weak[j - 1] else 0.9 if K[j] == 'y' else 0.5 for j in range(j0 + 1, j1))
        T = {(0, 0): (c0, None, [])}
        for j in range(1, m + 1):
            for i in ([N - 1] if j == m else range(1, N - 1)):
                b_ = None
                for (j0, i0), (c, _, _) in list(T.items()):
                    if j0 >= j or i0 >= i or pts[i][0] - pts[i0][0] < 1.6 * (j - j0): continue
                    W_, cw = span(j0, j, pts[i0][0], pts[i][0]); t = c + cw + left_[min(i - 1, len(L))] - left_[min(i0, len(L))] + (0.0 if j == m or pts[i][1] == K[j] else 0.35 if weak[j - 1] else 0.9 - 0.8 * pts[i][3] if pts[i][1] == 'w' else 0.9)
                    if b_ is None or t < b_[0]: b_ = (t, (j0, i0), W_)
                if b_: T[(j, i)] = b_
        e = T.get((m, N - 1))
        if e is None: continue
        ws, at_, on_ = [], (m, N - 1), set()
        while at_ != (0, 0): ws = T[at_][2] + ws; on_.add(at_[0]); at_ = T[at_][1]
        out[sig] = (P, [round(v, 2) for v in ws], (P[0][0] == 'q' and 1 in on_, P[-1][0] == 'p' and m - 1 in on_), round(e[0], 2))   # (a line on what parts the lanes from the strip at the kerb: it is painted there)
    return out

def one_way_along(S, near=600.0, most=1.8):
    """(w25) the strips of one street are the same along it but where the map or the width changes: what each of its ways could be (S: [(way, its middle, its length, its width, its lanes as the map has them, fit_lanes' {…})]) is weighed
    with what the ways near it could be, of the same lanes and within 2 m of its width → {way: (the strips, their widths on the lines it has, or None where they share what there is, the lines beside the strips at its kerbs)}"""
    out = {}
    for w, c, L, wd, base, F in S:
        if not F: continue
        T = collections.Counter()
        for w2, c2, L2, wd2, base2, F2 in S:
            d = math.hypot(c2[0] - c[0], c2[1] - c[1])
            if not F2 or base2 != base or abs(wd2 - wd) > 2.0 or d > near: continue
            lo = min(v[3] for v in F2.values()); k = min(L2, 200.0) * (1 - 0.7 * d / near) * (2.0 if w2 == w else 1.0) * (1.0 if any(v[1] for v in F2.values()) else 0.5)
            for sig in F: T[sig] += k * min(2.5, F2[sig][3] - lo if sig in F2 else 2.5)
        sig = min(sorted(F), key=lambda q: T[q]); P, ws, mk, cost = F[sig]; out[w] = (P, ws, mk) if ws and cost <= most + 0.4 * (sig != min(F, key=lambda q: F[q][3])) else (P, None, (False, False))
    return out

def lines_along(S, near=700.0):
    """(w28) a divided street's roadway from way to way: the lines between its lanes run on in one place, though each way's were read by themselves (to a quarter of a metre), and on some none could be read. S: [(way, its middle, its length, its left kerb, its right
    one: metres from its line, its strips, their widths or None, the line beside the strip at its kerb?, how many of its lanes only turn left, only right)], one street, one direction → {way: (its strips, their widths, that line)}. The lanes are counted from the outer
    kerb, which runs straight: the first line, the second … each where the ways near by have it (the middle value; the longer, the nearer and those with as many lanes count for more). A pocket's own line is where the ways without it have their left kerb"""
    def mid(v):
        v = sorted(v); c = 0.0; h = sum(w for _, w in v) / 2
        for x, w in v:
            c += w
            if c >= h: return x
    R, out = [], {}
    for w, c, L, l, r, P, ws, mk, lp, rp in S:
        p = P[-1][0] == 'p'; n = len(P) - p - rp; E = {n: l}
        if ws:
            e = [l]
            for v in ws: e.append(e[-1] + v)
            E.update({j: e[n - j] for j in range(n)})
        elif not p and not rp: E[0] = r
        R.append((w, c, L, l, r, P, mk, lp, rp, p, n, E, bool(ws)))
    for w, c, L, l, r, P, mk, lp, rp, p, n, E, own in R:
        A = [(q, max(1.0, min(q[2], 120.0)) * (1 - .6 * d / near) * (3.0 if q[10] == n - lp else 1.0)) for q in R for d in (math.hypot(q[1][0] - c[0], q[1][1] - c[1]),) if d <= near and q[9] == p]
        at_ = lambda j: [(q[11][j], v) for q, v in A if j in q[11]]
        if not any(q[12] for q, _ in A) or any(not at_(j) for j in range(1, n)): out[w] = (P, None, (False, False)); continue
        T = [mid(at_(0)) if (p or rp) and at_(0) else r - (2.6 if p else 3.3 * rp)] + [mid(at_(j)) for j in range(1, n)] + [l]; ws = [u - v for u, v in zip(T, T[1:])][::-1] + [(r - T[0]) / (rp or 1)] * (rp or int(p))
        ok = len(ws) == len(P) and all(v >= (2.0 if d == 'p' else 2.45) for v, (d, _) in zip(ws, P)) and max(ws[:-1] or [0]) < 5.6 and ws[-1] < ((7.0 if r - l < 20 else 8.6) if P[-1][0] != 'p' else 5.6); out[w] = (P, [round(v, 2) for v in ws], mk) if ok else (P, None, (False, False))
    return out

def lines_read(S, near=260.0):
    """(w43) a divided street's roadway where its own lines were read (lanes.py): those, as they are; and where they were not — a crossing's few metres, a stretch under trees — as they lie on the read ways nearest before it and behind it, the nearer counting
    for more. S: [(way, its middle, its left kerb, its right one, its lanes as the map has them, how many of them only turn left, only right, what was read: [letters, widths, …] or None)], one street, one direction → {way: (strips, widths, a line beside the
    strip at either kerb)}. Counted from the outer kerb, as in lines_along: a pocket's own line is where the ways without it have their left kerb; a lane more at the outer kerb is one to turn right from"""
    M, SP = ('m', set()), ('p', set()); out, R = {}, []
    for w, c, l, r, P, lp, rp, q in S:
        if not q or q[0].count('f') != len(P): continue
        m, p = q[0][0] == 'm', q[0][-1] == 'p'; out[w] = (([M] if m else []) + P + ([SP] if p else []), list(q[1]), (False, p)); e = [l]
        for v in q[1]: e.append(e[-1] + v)
        n = len(P) - rp; k = 1 if m else 0; E = {j: e[k + n - j] - r for j in range(n + 1)}; R.append((c, n, E, p, rp, l - r, (q[1][0] if m else 0.0)))      # (each line's distance from the right kerb; line n the first lane's own left edge)
    for w, c, l, r, P, lp, rp, q in S:
        if w in out: continue
        A = sorted((math.hypot(a[0][0] - c[0], a[0][1] - c[1]), i) for i, a in enumerate(R)); A = [(d, R[i]) for d, i in A if d <= near][:4]
        if not A or not P: continue
        way = unit(A[0][1][0][0] - c[0], A[0][1][0][1] - c[1]); far = next((a for a in A[1:] if (a[1][0][0] - c[0]) * way[0] + (a[1][0][1] - c[1]) * way[1] < 0), None); N = [A[0]] + ([far] if far else []); W_ = [1.0 / (d + 8.0) for d, _ in N]; p = N[0][1][3] and rp == 0; n = len(P) - rp
        at = lambda j: (lambda v: sum(a * b for a, b in v) / sum(b for _, b in v) if v else None)([(a[2][j], k) for (d, a), k in zip(N, W_) if j in a[2]])
        T = [(r + at(j)) if at(j) is not None else None for j in range(1, n)]
        if any(t is None for t in T): continue
        T0 = r + at(0) if (p and at(0) is not None and N[0][1][3]) else r - 3.3 * rp if rp else r; L_ = [T0] + T + [l]; ws = [a - b for a, b in zip(L_, L_[1:])][::-1] + ([(r - T0) / rp] * rp if rp else [r - T0] if p else [])
        if len(ws) != len(P) + (1 if p else 0) or any(v < 2.45 for v in ws[:len(P)]) or max(ws[:len(P)]) > 6.2: continue
        out[w] = (P + ([SP] if p else []), [round(v, 2) for v in ws], (False, p))
    return out

def lane_edges(r):
    """the edges of a road's lanes: metres to the right of its line, from the left kerb's lane to the right kerb's
    (a roadway whose median stands in from its left edge — r['inset'] — has its lanes in what is left; a strip for
    parked cars — 'q' at the left kerb, 'p' at the right — is r['park'] wide, the lanes share the rest)"""
    P = r['prof']; pk = r.get('park', PARK); margin = 0.8 if r['oneway'] else 1.2; ins = r.get('inset', 0.0)
    if r.get('lws') and len(r['lws']) == len(P):                                   # (round 8, lines3) a seen roadway's lanes at their seen widths (between line centres), fitted to its width
        k = (r['w'] - ins) / sum(r['lws']); e = [-r['w'] / 2 + ins]                # (seen between line centres, kerb to kerb: no gutter margin taken off them)
        for v in r['lws']: e.append(e[-1] + v * k)
        return e
    fix = {'p': pk, 'q': pk}                                                       # (round 7: a painted strip of a one-way roadway laid at its stretch's width has its own width, r['mw'] at the left, r['sw'] at the right — the median standing in the left one first)
    if 'mw' in r: fix['m'] = max(0.0, r['mw'] - (min(ins, r['mw']) if P and P[0][0] == 'm' else 0.0))
    if 'sw' in r: fix['s'] = r['sw']
    nf = sum(1 for d, _ in P if d in fix); lw = (r['w'] - margin - ins - sum(fix[d] for d, _ in P if d in fix) + (min(ins, r['mw']) if 'mw' in r and P and P[0][0] == 'm' else 0.0)) / max(1, len(P) - nf)
    e = [-r['w'] / 2 + margin / 2 + ins]
    for d, _ in P: e.append(e[-1] + fix.get(d, lw))
    return e

def lane_offsets(r, fwd=True, to=None):
    """The middles of the lanes a car may drive going with the way (fwd) or against it, from the inside lane outwards:
    metres to the right of its own travel. to: the turn it will make at this way's end ('left', 'right'; None: none) —
    a lane to turn from is the car's only if it turns that way, and the middle lane only for a left turn."""
    e, P = lane_edges(r), r['prof']; sh = r.get('sh', 0.0); mid = lambda i: (e[i] + e[i + 1]) / 2 + sh   # (round 7, oneway: a roadway laid sh off its line)
    norm = lambda t: {'left' if v in ('reverse', 'slight_left', 'sharp_left') else 'right' if v in ('slight_right', 'sharp_right') else v for v in t}
    mine = [i for i in range(len(P)) if P[i][0] in (('f', 'x') if fwd else ('b', 'x'))] or list(range(len(P)))   # (a one-way driven against its way: the tool's own business)
    fit = [i for i in mine if not P[i][1] or 'through' in norm(P[i][1]) or to in norm(P[i][1])] or mine
    out = sorted(mid(i) for i in fit) if fwd else sorted(-mid(i) for i in fit)
    if to == 'left':
        c = [mid(i) for i in range(len(P)) if P[i][0] == 'c']
        if c: out = [c[0] if fwd else -c[0]] + out
    return out

# ── one width per stretch (round 7, worker `streets`) ──
# A street keeps its kerbs straight and parallel between real changes: a turn pocket, a two-way left-turn lane, a
# painted median are paint INSIDE the kerbs (the conductor's look at Inglewood Ave in Lawndale, W 190th St and
# Hawthorne Blvd, w7/ref/SEEN.md F; California MUTCD 2014 = MUTCD 2009 Part 3, read: 3B.03 ¶03 "a two-way left-turn
# lane … shall consist of a normal broken yellow line and a normal solid yellow line", ¶06 a flush median: "two sets of
# solid double yellow lines shall be used to form the island"; 3B.04 ¶25 "a solid white lane line marking should be
# used to separate a through lane from an added mandatory turn lane"; 3B.06 ¶03/¶04 left edge solid yellow, right
# edge solid white; Figure 3B-7, the two-way left-turn lane's lines and its opposing arrows). The map gives a way with
# a pocket one lane more than its neighbours, so a stretch — the ways of one street that go on one into the next, also
# across a crossing where its through lanes are the same both sides (and by no more than two lanes in all) — is laid
# as wide as its widest way, and each narrower way has the lanes it lacks PAINTED: a missing right-turn lane as a
# shoulder at that kerb ('s', bounded by a solid white edge line), the rest as a painted median in the middle ('m': a
# flush median between two double yellow lines on a two-way street; on a one-way roadway at its left, behind a solid
# yellow edge line). The lanes that go on keep their places: a through lane runs straight on past a pocket.
def _left_only(t): return bool(t) and 'through' not in t and bool(t & {'left', 'slight_left', 'sharp_left', 'reverse'})
def _right_only(t): return bool(t) and 'through' not in t and bool(t & {'right', 'slight_right', 'sharp_right'}) and not (t & {'left', 'slight_left', 'sharp_left'})
def lane_split(prof, oneway):
    """a way's lanes → (right-turn lanes at the b side's kerb, b's through lanes, the middle: left-turn lanes and the
    middle lane, f's through lanes, right-turn lanes at f's kerb)"""
    if oneway:
        L = [t for d, t in prof if d not in 'pqms']; lp = rp = 0
        while lp < len(L) and _left_only(L[lp]): lp += 1
        while rp < len(L) - lp and _right_only(L[len(L) - 1 - rp]): rp += 1
        return 0, 0, lp, len(L) - lp - rp, rp
    b = [t for d, t in prof if d == 'b']; f = [t for d, t in prof if d == 'f']; c = sum(1 for d, _ in prof if d == 'c'); lb = lf = rb = rf = 0
    while lb < len(b) and _left_only(b[len(b) - 1 - lb]): lb += 1                 # (b is listed from the left kerb: its inner lane is its last)
    while lf < len(f) and _left_only(f[lf]): lf += 1
    while rb < len(b) - lb and _right_only(b[rb]): rb += 1
    while rf < len(f) - lf and _right_only(f[len(f) - 1 - rf]): rf += 1
    return rb, len(b) - lb - rb, lb + c + lf, len(f) - lf - rf, rf

STRETCH_MAX = 2                                         # lanes: a street that grows by more across a crossing is another stretch there
def stretch_ways(roads, street):
    """the stretches: chains of ways of one street (name, class, one-way or not) that go on one into the next — where
    nothing else meets them, or across a crossing with the same through lanes either side → [[road index, …]]"""
    use = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        for n in (r['nd'][0], r['nd'][-1]): use[n].append(ri)
    def dirv(r, e):
        p = r['p']; return unit(p[1][0] - p[0][0], p[1][1] - p[0][1]) if e == 0 else unit(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1])
    nxt = {}
    for ri, r in enumerate(roads):
        if not street(r): continue
        for e in (0, 1):
            n = r['nd'][0 if e == 0 else -1]; others = sorted({x for x in use[n]} - {ri}); on = []
            for x in others:
                o = roads[x]
                if not street(o) or o['name'] != r['name'] or o['oneway'] != r['oneway'] or o['cls'] != r['cls']: continue
                e2 = 0 if o['nd'][0] == n else 1 if o['nd'][-1] == n else None
                if e2 is None or e2 == e: continue                                  # (a way's end meeting another's same end: the two run against each other)
                a, b = dirv(r, e), dirv(o, e2)
                if a[0] * b[0] + a[1] * b[1] >= 0.5: on.append(x)
            if len(on) != 1: continue
            x = on[0]
            if len(others) > 1:                                                  # (across a crossing)
                a, b = lane_split(r['prof'], r['oneway']), lane_split(roads[x]['prof'], r['oneway'])
                if (a[1], a[3]) != (b[1], b[3]) or abs(r['w'] - roads[x]['w']) > STRETCH_MAX * 3.4 + 0.1: continue
            nxt[(ri, e)] = x
    seen, out = set(), []
    for ri, r in enumerate(roads):
        if ri in seen or not street(r): continue
        a, n = ri, 0
        while (a, 0) in nxt and nxt[(a, 0)] != ri and n < len(roads): a = nxt[(a, 0)]; n += 1
        ch = [a]; seen.add(a)
        while (ch[-1], 1) in nxt and nxt[(ch[-1], 1)] not in seen: ch.append(nxt[(ch[-1], 1)]); seen.add(ch[-1])
        out.append(ch)
    return out

def stretch_widths(roads, street, lane):
    """lay every stretch at one width (above): a measured width where the stretch has one (WIDTHS, the hotel place's
    streets: `seen` — the nearest along the stretch; those ways are left as they are), else its widest way's (`map`
    where the map gives `width`, else `guess`: lanes × LANE); → the stretches and counts for the audit"""
    A = collections.Counter(); chains = stretch_ways(roads, street)
    for si, ch in enumerate(chains):
        for i in ch: roads[i]['stretch'] = si
        A['stretches'] += 1; A['stretches of more than one way'] += len(ch) > 1
        if len(ch) < 2: continue
        seen = [k for k, i in enumerate(ch) if roads[i].get('wsrc') == 'seen']
        free = [i for i in ch if roads[i].get('wsrc') != 'seen']
        if not free: continue
        Wmax = max(roads[i]['w'] for i in free); src = 'map' if any(roads[i].get('wsrc') == 'map' for i in free) else 'guess'
        S = {i: lane_split(roads[i]['prof'], roads[i]['oneway']) for i in free}
        RB = max(s[0] for s in S.values()); RF = max(s[4] for s in S.values())
        for k, i in enumerate(ch):
            r = roads[i]
            if r.get('wsrc') == 'seen': continue
            if seen: W = roads[ch[min(seen, key=lambda j: abs(j - k))]]['w']; ws = 'seen'
            else: W, ws = Wmax, src
            D = W - r['w']; s = S[i]; P = list(r['prof']); margin = 0.8 if r['oneway'] else 1.2
            if abs(D) < 0.05: continue
            nl = sum(1 for d, _ in P if d not in 'pq'); pk = sum(1 for d, _ in P if d in 'pq')
            if D < 0:                                                               # (narrower than its lanes: the measured width holds if they still fit 2.7 m each)
                if (W - margin - 2.0 - pk * r.get('park', PARK)) / max(1, nl) < 2.7: A['ways left wider than their measured stretch'] += 1; continue   # (2.0: the most a median may stand in from a roadway's edge)
                r['w'] = W; r['wsrc'] = ws; A['ways laid as wide as their stretch'] += 1; continue
            if r['cls'] in QUIET:                                                   # a quiet street: the room is the kerbs' parking, no paint
                if pk: r['park'] = r.get('park', PARK) + D / 2
                elif (W - margin - nl * QUIETL) / 2 >= 1.8: P = [('q', set())] + P + [('p', set())]; r['park'] = (W - margin - nl * QUIETL) / 2
                # (else the lanes are only wider: a quiet street has no lines)
                r['prof'] = P; r['w'] = W; r['wsrc'] = ws; A['ways laid as wide as their stretch'] += 1; A['quiet ways given parking to their stretch'] += 1; continue
            k_ = int(round(D / lane)) if D >= 0.6 * lane else 0
            sb = min(k_, RB - s[0]); k_ -= sb; sf = min(k_, RF - s[4]); k_ -= sf
            if r['oneway']:                                                         # (not reached while world.py keeps one-way roadways out of the stretches) a one-way roadway: its lanes keep their places — half the room painted at its left, half at its right
                if D >= 0.6:                                                        # (on a divided road the pocket is cut into the median and the outer kerb runs straight: a roadway laid about its line cannot, so the kerbs are straight and the lines jog)
                    q0 = 1 if P and P[0][0] == 'q' else 0; P = P[:q0] + [('m', set())] + P[q0:]; qe = len(P) - (1 if P[-1][0] == 'p' else 0); P = P[:qe] + [('s', set())] + P[qe:]
                    r['mw'] = r['sw'] = D / 2; A['one-way ways with half their room painted either side'] += 1
                r['prof'] = P; r['w'] = W; r['wsrc'] = ws; A['ways laid as wide as their stretch'] += 1; continue
            else:
                ib = max([j for j, (d, _) in enumerate(P) if d == 'b'], default=-1) + 1; P = P[:ib] + [('m', set())] * k_ + P[ib:]
                if sb: q0 = 1 if P[0][0] == 'q' else 0; P = P[:q0] + [('s', set())] * sb + P[q0:]
            if sf: qe = len(P) - (1 if P[-1][0] == 'p' else 0); P = P[:qe] + [('s', set())] * sf + P[qe:]
            A['ways laid as wide as their stretch'] += 1; A['lanes painted as a median'] += k_; A['lanes painted as a shoulder'] += sb + sf
            r['prof'] = P; r['w'] = W; r['wsrc'] = ws
    return chains, A

def side_of(r, s):
    """what stands along a road's side (+1 its right, −1 its left): (a kerb?, the width of what is behind the kerb)"""
    if r['bridge'] or r['cls'] in NOKERB: return (False, 0.0)
    if r['oneway'] and s < 0 and r.get('pair'): return (False, 0.0)                # the median's side
    tg = r['tg']; side = 'right' if s > 0 else 'left'; v = tg.get('sidewalk:' + side, tg.get('sidewalk:both', '')); sw = tg.get('sidewalk', '')
    no = v == 'no' or sw in ('no', 'none') or (sw == 'left' and s > 0) or (sw == 'right' and s < 0)
    return (True, KERBW if no or r['cls'].endswith('_link') else (r.get('walk') or {}).get(1 if s > 0 else -1, WALK_BY.get(r['cls'], WALKW)))

def seg_dist(q, a, b):
    dx, dz = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dz * dz or 1e-9
    t = max(0.0, min(1.0, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dz) / L2)); return math.hypot(a[0] + dx * t - q[0], a[1] + dz * t - q[1]), t
def line_dist(q, p):
    return min(seg_dist(q, a, b)[0] for a, b in zip(p, p[1:]))
def cross2(a, b): return a[0] * b[1] - a[1] * b[0]
def off_arm(l, streets_at, most=45.0):
    """how far out along an arm of a crossing it is clear of the paving of the streets it crosses there: the crossing gives a ramp no kerbs, nor an arm on the side where a divided road's
    other roadway lies (the street in the middle of such a crossing; the roadway where it comes to it from the far side), so its `cut` is 0. A ramp: clear of every street that passes a
    point of the crossing; a street: of those that cross it (more than 30° askew). streets_at(node) → the streets, no ramps, that pass it"""
    r = l['r']; link = r['cls'].endswith('_link'); P, cl, sgn, d0 = r['p'], r['cl'], l['sgn'], r['cl'][l['k']]; seg = []
    ahead = at(P, cl, max(0.0, min(cl[-1], d0 + sgn * 6.0)))[0]; here = P[l['k']]; f = unit(ahead[0] - here[0], ahead[1] - here[1])
    O = {id(q): q for m in l['j']['legs'] for q in ([m['r']] if not m['r']['cls'].endswith('_link') and m['r']['cls'] != 'motorway' else []) + streets_at(m['r']['nd'][m['k']]) if q is not r or not link}
    for q in O.values():
        for a, b in zip(q['p'], q['p'][1:]):
            if link or abs(f[0] * (b[1] - a[1]) - f[1] * (b[0] - a[0])) > 0.5 * math.hypot(b[0] - a[0], b[1] - a[1]): seg.append((a, b, q['hw'] + abs(q.get('sh', 0.0)) + 0.4))
    d = 0.0
    while d <= most and 0.0 <= d0 + sgn * d <= cl[-1]:
        c = at(P, cl, d0 + sgn * d)[0]
        if all(seg_dist(c, a, b)[0] > w for a, b, w in seg): return d
        d += 0.5
    return 0.0 if d > most else d
def simple(P):
    """does an outline keep clear of itself"""
    n = len(P)
    def hit(a, b, c, d):
        o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return o(a, b, c) * o(a, b, d) < -1e-9 and o(c, d, a) * o(c, d, b) < -1e-9
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1: continue
            if hit(P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]): return False
    return True

def hull(P):
    """the outline drawn tight round a set of points"""
    P = sorted(set(P))
    if len(P) < 3: return P
    def half(pts):
        h = []
        for p in pts:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(P), half(P[::-1]); return lo[:-1] + up[:-1]

WHERE = []
ISLE = set()                                            # (round 7) the bands that are a planted island's halves: an island is not roadway — its own street's paving does not cut it
DEBUG = {}                                              # (what a probe may want to look at after a layout)

def laid_edge(r, d, s):
    """(round 7, the merge) road r's edge on side s (+1 right, −1 left) d metres along it, in metres right of its MAP
    line — what layout's kedge gives, from the road's own fields, for readers outside the layout (world.py's audit of
    a street over a covered tunnel). A road the layout has not laid yet: its line ± its half width."""
    own = r.get('sh', 0.0) + s * r.get('hw', r.get('w', 6.0) / 2)
    if 'ee' not in r or 'tap' not in r or 'tz' not in r: return own
    L = r['cl'][-1]; ease = lambda t: t * t * (3 - 2 * t); k = 0 if s < 0 else 1; t0, t1 = r['tap']
    if k == 0 and r.get('xt'): return long_taper(r['xt'], d, own)
    e0, e1 = ((lambda t: t) if e in r.get('lin', ()) else ease for e in (0, 1))
    if d < t0 and r['tz'][0]: return r['ee'][0][k] + (own - r['ee'][0][k]) * e0(max(0.0, d) / t0)
    if d > L - t1 and r['tz'][1]: return r['ee'][1][k] + (own - r['ee'][1][k]) * e1(max(0.0, L - d) / t1)
    return own
def long_taper(xt, d, own):
    """(w31) the left edge of a way that a pocket's taper runs over: the pocket's way begins too near past a T for the taper to fit in the
    short way before it, so it begins in the way before that. xt: (where along this way it begins, how long it is, the edge it comes to, the
    edge it leaves)"""
    s0, T, to, frm = xt; t = max(0.0, min(1.0, (d - s0) / T)); return own if t <= 0.0 else frm + (to - frm) * t * t * (3 - 2 * t)
def layout(W, roads, service, drives=(), median_w=None, islands=None, crosswalks=(), walks=None, medians_known=None, decks=(), centres=None, drive_w=None):
    """→ what the streets are made of, and what the routes need to know of them:
      bands    [(kind, [(x, z, lx, lz, rx, rz)])]   strips: the road's own line under each point (to cut the strip into
                                            tiles by), then the strip's left and right edge there, looking along the
                                            list. A walk, an apron and a median have their kerb on the LEFT (the road
                                            lies to the left of it: the gutter is not in the strip)
      polys    [(kind, [(x, z)])]           outlines: the paving where roads meet
      corners  [(kerb, back)]               the round corners of the walks: the kerb from where one street's kerb ends,
                                            round the arc, to where the next one's begins; the walk's back edge from
                                            that street's back to the first one's (the outline is the two together)
      marks    [(type, width cm, [(x, z)])] painted lines
      figures  [(kind, x, z, degrees)]      arrows, the word STOP, the pads at the corners
      poles, signs                          signal masts and stop signs
      medians  [((x, z), name)]             spots down the middle of the planted medians, 22 m apart (or as the place knows:
                                            medians_known {street: {ground: 'mulch', every: metres}}), with the road's name
      junctions, jat, legat                 the crossings; which crossing a point belongs to; the arm of a crossing
                                            that a road forms at one of its points going one way (ri, k, sgn)
      sides    {(ri, side): [(d0, d1)]}     where a road has a kerb with a walk behind it (for trees and lights)
      audit    counts, for the checks
    drives: ways in that the map does not have [(the road's name, a point of the way in, its width)].
    median_w: {a road's name: how wide its median is, where the map's two roadways leave less}.
    islands: {a road's name: [(one end, the other end)]}: the raised islands in its middle lane, as two points each.
    crosswalks: [(one end, the other end)]: crosswalks the map does not have, each a line across a street."""
    use = collections.defaultdict(list); ISLE.clear(); PARKWAYS = []                  # (PARKWAYS, round 9 sides: the grass strips between kerb and walk, as bands)
    for ri, r in enumerate(roads):
        for k, n in enumerate(r['nd']): use[n].append((ri, k))
    bands, polys, corners, marks, figures, poles, signs, medians = [], [], [], [], [], [], [], []
    bsrc, psrc, csrc, fsrc, halves = [], [], [], [], {}                                        # whose each band, outline, corner, figure is (for the roadway's own rule at the end)
    # the walks a place knows: {street: width, or [((x from, x to, z from, z to; None: anywhere), width, side — 'n', 's',
    # 'e', 'w' or None: both)]}, a way taken by its middle point
    for r in roads:
        known = (walks or {}).get(r['name'])
        if known is None or len(r['p']) < 2: continue
        if not isinstance(known, (list, tuple)): known = [((None, None, None, None), known, None)]
        k = min(len(r['p']) - 2, len(r['p']) // 2); (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]; l = math.hypot(bx - ax, bz - az) or 1.0
        mx, mz = (ax + bx) / 2, (az + bz) / 2; nx, nz = -(bz - az) / l, (bx - ax) / l
        for row in known:
            (xa, xb, za, zb), w, side = row[:3]; gs = row[3] if len(row) > 3 else 0.0        # (round 9, sides) a fourth: the grass strip between kerb and walk, m
            if not ((xa is None or xa <= mx) and (xb is None or mx <= xb) and (za is None or za <= mz) and (zb is None or mz <= zb)): continue
            for s in (1, -1):
                ox, oz = nx * s, nz * s; faces = 'e' if ox > 0.7 else 'w' if ox < -0.7 else 's' if oz > 0.7 else 'n'
                if (side is None or side == faces) and s not in r.get('walk', {}):
                    r.setdefault('walk', {})[s] = w + gs                           # (what lies behind the kerb: strip and walk, one strip of the tiles — `k` 3 —, its left edge the kerb)
                    if gs > 0: r.setdefault('strip', {})[s] = gs
                    if gs > 0 and len(row) > 4: r.setdefault('strip_kind', {})[s] = row[4]   # (run 4: (its kind, [(from, to, another kind)]))
    for r in roads:                                                                # (w31) and what was read behind a kerb off the aerial picture (verges_read.json), where no row says anything and the map does not say there is no walk
        for s, q in zip((-1, 1), r.get('verge') or ()):
            if not q or q[0] < 0.6 or s in r.get('walk', {}) or side_of(r, s)[1] < 1.2: continue
            r.setdefault('walk', {})[s] = q[0] + q[1]; r.setdefault('strip', {})[s] = q[0]; r.setdefault('strip_kind', {})[s] = (q[2], ())

    # (round 9, sides) the middle lines a row asks for on a quiet street (frontage_seen.json `paint`): {street: [(box,
    # line)]}, a way taken by its middle point — 'yellow', 'double yellow', 'broken yellow'
    for r in roads:
        for row in (centres or {}).get(r['name'], ()):
            (xa, xb, za, zb), line = row[:2]; along = row[2] if len(row) > 2 else None
            if len(r['p']) < 2: continue
            if along:                                                              # (run 4) a stretch of line between two points: on each way of the street it lies along, the part between their projections
                cl_ = lens(r['p']); pr = []
                for q in along:
                    best = None
                    for i in range(len(r['p']) - 1):
                        d_, t_ = seg_dist(q, r['p'][i], r['p'][i + 1])
                        if best is None or d_ < best[0]: best = (d_, cl_[i] + t_ * (cl_[i + 1] - cl_[i]))
                    pr.append(best)
                a_, b_ = sorted((pr[0][1], pr[1][1]))
                m_ = (a_ + b_) / 2; (mx_, mz_), _ = at(r['p'], cl_, m_)
                if b_ - a_ > 1.0 and seg_dist((mx_, mz_), along[0], along[1])[0] < 4.0 and r.get('centre', line) == line:
                    r['centre'] = line; r.setdefault('centre_at', []).append((a_, b_))
                continue
            if 'centre' in r: continue
            k = min(len(r['p']) - 2, len(r['p']) // 2); mx, mz = (r['p'][k][0] + r['p'][k + 1][0]) / 2, (r['p'][k][1] + r['p'][k + 1][1]) / 2
            if (xa is None or xa <= mx) and (xb is None or mx <= xb) and (za is None or za <= mz) and (zb is None or mz <= zb): r['centre'] = line

    audit = collections.Counter()
    NOSES.clear(); MERGES.clear(); DENTS.clear()                                  # (round 8, lines2) the divided pairs' beginnings and ends met at a crossing's legs: (a, b, t, k, sgn, point)
    def gave_up(key, q): WHERE.append((key, round(q[0], 1), round(q[1], 1)))     # (where a rule gave up, for whoever looks at the list: STREETS_WHERE=<file> python3 world.py …)

    # ── the two roadways of a divided road: how far each one's left edge is from the other's ──
    CELL = 60.0; grid = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        r['pair'] = False; r['med'] = []
        if not r['oneway'] or not r['name'] or r['cls'] in NOKERB or r['cls'].endswith('_link'): continue   # (31/12/2026: those on a deck or in a cut too: see below)
        for k, (a, b) in enumerate(zip(r['p'], r['p'][1:])):
            for gx in range(int(min(a[0], b[0]) // CELL), int(max(a[0], b[0]) // CELL) + 1):
                for gz in range(int(min(a[1], b[1]) // CELL), int(max(a[1], b[1]) // CELL) + 1): grid[(gx, gz)].append((ri, k, a, b))
    for ri, r in enumerate(roads):
        if not r['oneway'] or r['bridge'] or not r['name'] or r['cls'] in NOKERB or r['cls'].endswith('_link'): continue
        L = r['cl'][-1]; got = 0; seen = 0
        for d in [4.0 * k for k in range(int(L / 4.0) + 1)] + ([L] if L - 4.0 * int(L / 4.0) > 0.3 else []):      # (every 4 m, and at its end)
            (x, z), i = at(r['p'], r['cl'], d); f = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); ln = (f[1], -f[0]); best = None
            for gx in range(int((x - 45) // CELL), int((x + 45) // CELL) + 1):
                for gz in range(int((z - 45) // CELL), int((z + 45) // CELL) + 1):
                    for rj, kk, a, b in grid.get((gx, gz), ()):
                        o = roads[rj]
                        if rj == ri or o['name'] != r['name']: continue
                        g = unit(b[0] - a[0], b[1] - a[1])
                        if g[0] * f[0] + g[1] * f[1] > -0.6: continue                  # the other roadway runs the other way
                        dist, t = seg_dist((x, z), a, b); px, pz = a[0] + (b[0] - a[0]) * t - x, a[1] + (b[1] - a[1]) * t - z
                        if dist > 45 or px * ln[0] + pz * ln[1] < 0.7 * dist: continue    # … and lies to the left
                        if best is None or dist < best[0]: best = (dist, o['hw'], rj, o['cl'][kk] + t * math.hypot(b[0] - a[0], b[1] - a[1]))
            if best and roads[best[2]]['bridge']: best = None; audit['m of a roadway beside the other one on a deck or in a cut: no raised median there'] += 4   # (its own rail or wall stands between the two. Left out of the search, the last point the other roadway has on the ground stood for it: the median beside Sepulveda Boulevard where the southbound side comes up out of the tunnel opened out to seven metres and lay over that side's inner lane, (-111, -1056))
            gap = best[0] - r['hw'] - best[1] if best else None
            r['med'].append((d, gap, best[2], best[3]) if best else (d, None, None, None)); seen += 1; got += best is not None
        r['pair'] = got >= max(2, 0.3 * seen)
        # The map's lane counts make many a divided road's two roadways as wide as the space between their lines, or
        # wider: the median then stands in from each roadway's left edge, and the lanes share what is left.
        gs = sorted(m[1] for m in r['med'] if m[1] is not None and m[1] > -4.0)
        if r['pair'] and gs:
            mw = (median_w or {}).get(r['name'], MEDW)
            if isinstance(mw, (list, tuple)):                                      # known stretch by stretch: [((x from, x to, z from, z to; None: anywhere), its width)]
                mx = sum(q[0] for q in r['p']) / len(r['p']); mz = sum(q[1] for q in r['p']) / len(r['p'])
                mw = next((w for (xa, xb, za, zb), w in mw if (xa is None or xa <= mx) and (xb is None or mx <= xb) and (za is None or za <= mz) and (zb is None or mz <= zb)), MEDW)
            r['medw'] = mw; r['inset'] = max(0.0, min(2.0, (r['medw'] - gs[len(gs) // 2]) / 2))

    # ── a street's half-width along it: where its width changes from one way to the next it tapers ──
    ends = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        ends[r['nd'][0]].append((ri, 0)); ends[r['nd'][-1]].append((ri, 1))
    for ri, r in enumerate(roads):
        r['hwe'] = [r['hw'], r['hw']]; r['on'] = [None, None]; r['onr'] = [None, None]   # its half-width at either end; which way it goes on from there; as which road, by which of that road's ends
        if r['bridge']: continue
        for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):                            # the same street going on from this end, as another way
            p = r['p']; mine = unit(p[1][0] - p[0][0], p[1][1] - p[0][1]) if e == 0 else unit(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]); on = []
            for x, e2 in ends[n]:
                o = roads[x]
                if x == ri or o['name'] != r['name'] or o['cls'] != r['cls'] or o['oneway'] != r['oneway'] or o['bridge']: continue
                q = o['p']; away = unit(q[1][0] - q[0][0], q[1][1] - q[0][1]) if e2 == 0 else unit(q[-2][0] - q[-1][0], q[-2][1] - q[-1][1])
                g = away if e == 1 else (-away[0], -away[1])                       # … along this road's own way
                if g[0] * mine[0] + g[1] * mine[1] >= 0.5: on.append((o, g, (x, e2)))   # (not the other roadway of a divided road, which ends on the same point coming back)
            if len(on) == 1 and (r['name'] or len(use[n]) == 2):
                r['on'][e] = on[0][1]; r['onr'][e] = on[0][2]; r['hwe'][e] = (r['hw'] + on[0][0]['hw']) / 2   # (… also across a crossing: the far kerb of a T runs on unbroken)
    # (the way a street goes on as, for where a crossing's kerbs, lines and paving reach past a way's end: also where the
    # map gives the next way of the same name another class — West 170th St, residential for its first 6 m east of
    # Inglewood Ave, tertiary on from there; its width does not taper for that)
    for ri, r in enumerate(roads):
        r['onx'] = list(r['onr'])
        if r['bridge'] or not r['name']: continue
        for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
            if r['onx'][e] is not None: continue
            p = r['p']; mine = unit(p[1][0] - p[0][0], p[1][1] - p[0][1]) if e == 0 else unit(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]); on = []
            for x, e2 in ends[n]:
                o = roads[x]
                if x == ri or o['name'] != r['name'] or o['oneway'] != r['oneway'] or o['bridge'] or o['layer'] != r['layer']: continue
                q = o['p']; away = unit(q[1][0] - q[0][0], q[1][1] - q[0][1]) if e2 == 0 else unit(q[-2][0] - q[-1][0], q[-2][1] - q[-1][1])
                g = away if e == 1 else (-away[0], -away[1])
                if g[0] * mine[0] + g[1] * mine[1] >= 0.5: on.append((x, e2))
            if len(on) == 1: r['onx'][e] = on[0]
    # ── (round 7, oneway) a one-way roadway's lanes off its line: a pocket at the median, the outer kerb straight ──
    # A roadway with lanes to turn left from (the map's turn:lanes: left-only lanes at its left) is laid with its THROUGH
    # lanes where its neighbours have theirs and the pocket beyond them on the left: the roadway lies r['sh'] to the left
    # of its line by half the pocket (and right by half a right-turn bay: lanes to turn right only, at the right). So the
    # outer kerb runs straight past a pocket and the pocket is cut into the median (SEEN.md F: Inglewood Ave, Hawthorne
    # Blvd, W 190th St — kerbs straight, pockets inside; the left-turn lanes of the divided roads cut into their medians).
    # On a divided road the median keeps at least NOSE_W beside the pocket (its nose). Where the map's two lines leave
    # less room than that (Inglewood Ave north of 147th St: lines 14.2 m apart, three lanes each way, a pocket of 3.4 m
    # in a room of 3.2 m), the whole roadway — every way of it that goes on one into the next, across crossings too
    # (onr) — is laid that much further out (up to SHIFT_MAX), so its outer kerb stays one straight line along it and
    # its through lanes keep one place.
    # (round 8, lines2; SEEN.md H — the conductor, 10/12 00:22) a lane that a one-way roadway of a divided street gains
    # between crossings, on its way into a crossing, is a POCKET AT THE MEDIAN (Hawthorne Blvd northbound at 162nd St: the
    # fifth lane opens on the left about 47 m before the stop line, behind a solid white line; the same at W 190th St and
    # on Inglewood Ave by 161st St): the through lanes keep their places, the outer kerb runs straight. Where the map
    # gives such a way more lanes than the way it comes from and says nothing of their turns, the lanes it has more are
    # left-turn lanes at its left — then laid as every pocket is (below). Only where the lane is gained between two
    # crossings (the joint it comes from is no crossing): across a crossing the lanes are another street's business.
    def xing0(n): return len({ri_ for ri_, _ in use[n]}) >= 2 and sum((k_ > 0) + (k_ < len(roads[ri_]['nd']) - 1) for ri_, k_ in use[n]) >= 3
    for ri, r in enumerate(roads):
        if not POCKET_ADDED or not ONEWAY or not r['oneway'] or not r.get('pair') or r['bridge'] or not r['name'] or r['cls'] in NOKERB or r['cls'].endswith('_link') or r.get('esa'): continue
        up, down = (1, 0) if r['rev'] else (0, 1)
        if r['cl'][-1] > POCKET_LEN_MAX or r['onr'][up] is None or xing0(r['nd'][0 if up == 0 else -1]) or not xing0(r['nd'][0 if down == 0 else -1]) or any(t - {'through'} for _, t in r['prof']): continue   # (only 'through' said — Hawthorne Blvd at 162nd St says its left lane is through: seen, it is the pocket)
        o = roads[r['onr'][up][0]]
        if not o['oneway'] or o['name'] != r['name']: continue
        n_r = sum(1 for d, _ in r['prof'] if d not in 'pqms'); n_o = sum(1 for d, _ in o['prof'] if d not in 'pqms' and not _left_only(_))
        add = n_r - n_o
        if not 1 <= add <= 2: continue
        idx = [i for i, (d, _) in enumerate(r['prof']) if d not in 'pqms']
        r['_gained'] = list(r['prof'])
        for i in idx[:add]: r['prof'][i] = (r['prof'][i][0], {'left'})
        audit['lanes gained before a crossing made a pocket at the median'] += add
    for ri, r in enumerate(roads):
        r['sh'] = 0.0; r['_need'] = 0.0
        if not ONEWAY or not r['oneway'] or r['bridge'] or not r['name'] or r['cls'] in NOKERB or r['cls'].endswith('_link') or r.get('esa'): continue
        if r.get('read1') and not r.get('seen_pair'): r['inset'] = 0.0; continue        # (w28) read off the aerial picture: laid below, no room of its chain reckoned with it
        if r.get('seen_pair'):                                                     # (round 8, lines3) a SEEN pair's roadway (kerb_widths.json `pairs`, SEEN.md G/I): its outer kerb at the middle between the map's two lines + half the seen kerb-to-kerb width, its seen width in from there — its lanes, pockets and median as seen, nothing guessed
            gq = sorted(m[1] + r['hw'] + roads[m[2]]['hw'] for m in r['med'] if m[1] is not None)
            if r.get('pair') and gq: r['seen_pair']['D'] = gq[len(gq) // 2]      # (laid after the room of its chain is reckoned, below — as the map's way it is reckoned like any other)
            else: audit["seen pairs' roadways NOT laid (no other roadway found beside)"] += 1; r.pop('seen_pair')
        P = r['prof']; e = lane_edges(r); idx = [i for i, (d, _) in enumerate(P) if d not in 'pqms']
        _, _, lp, th, rp = lane_split(P, True)
        if not th or not (lp or rp): continue
        PL = (e[idx[lp]] - e[idx[0]]) if lp else 0.0; PR = (e[idx[-1] + 1] - e[idx[len(idx) - rp]]) if rp else 0.0
        if r['pair'] and PL:
            gq = sorted(m[1] for m in r['med'] if m[1] is not None and m[1] > -4.0)
            if gq and r.get('_gained') and NOSE_W - (gq[len(gq) // 5] - PL / 2) > 0.01:   # (round 8, lines2) a gained lane made a pocket only where the median has the room for it: else the map's lanes stand as they were
                r['prof'] = r.pop('_gained'); audit['lanes gained before a crossing left as mapped (no room in the median)'] += 1; continue
            if gq: r['_need'] = max(0.0, NOSE_W - (gq[len(gq) // 5] - PL / 2)); audit['pockets cut into a median'] += 1
            r['inset'] = 0.0
        r['sh'] = PR / 2 - PL / 2
    # Where the room beside a pocket is short (the conductor, 9/12 10:50 — the OUTER kerb is the fact kept), the shortfall
    # is taken in this order: (1) the median beside the pocket down to its nose, NOSE_W — and where even that does not
    # fit, the median is PAINTED there (a flush median, the pocket inside it: Hawthorne Blvd near 185th St, SEEN E), so
    # down to no room at all; (2) the lanes' width, the same over the whole roadway (its ways one into the next, onr),
    # down to LANE_MIN for through lanes and POCKET_MIN for a pocket; (3) the roadway laid outward, by SHIFT_MAX at most.
    # What is still short bulges the outer kerb. Each roadway where (2) or (3) was needed is listed (SHORT: index.json
    # street_audit) with its shortfall — its kerb-to-kerb width is DATA to come (`seen`).
    old_hw = {ri: r['hw'] for ri, r in enumerate(roads)}
    def xing_(n): return len({ri_ for ri_, _ in use[n]}) >= 2 and sum((k_ > 0) + (k_ < len(roads[ri_]['nd']) - 1) for ri_, k_ in use[n]) >= 3   # (as at_crossing below)
    seen_ = set(); SHORT.clear()
    for ri, r in enumerate(roads):                                                 # (the roadway's ways, one into the next: onr)
        if ri in seen_ or not r['sh'] and not r['_need'] or not r['oneway']: continue
        ch, todo = set(), [ri]
        while todo:
            a = todo.pop()
            if a in ch: continue
            ch.add(a)
            for e in (0, 1):
                if roads[a]['onr'][e] is not None and (STRETCH_UNIT is False or not xing_(roads[a]['nd'][0 if e == 0 else -1])): todo.append(roads[a]['onr'][e][0])   # (the stretch between two crossings: the conductor, 11:46)
        seen_ |= ch
        need = {a: max(0.0, roads[a]['_need'] - NOSE_W) for a in ch}              # (1): a painted median takes the nose's room too
        D = max(need.values())
        if D <= 0.01: continue
        nl = lambda a: [d for d, _ in roads[a]['prof'] if d not in 'pqms']
        lw0 = min((roads[a]['w'] - 0.8 - roads[a].get('inset', 0.0)) / max(1, len(nl(a))) for a in ch)
        worst = max(ch, key=lambda a: need[a]); n_w = len(nl(worst))
        dl = max(0.0, min(D / max(1, n_w), lw0 - LANE_MIN))                        # (2) every lane of the roadway by dl
        for a in ch:
            k = len(nl(a)); cut = k * dl; q = roads[a]; rp_ = lane_split(q['prof'], True)[4]
            q['w'] -= cut; q['hw'] = q['w'] / 2; q['sh'] += cut / 2 - rp_ * dl    # (… its through lanes' outer edge where it was: the outer kerb, or a right-turn bay's a little in)
        rest = max(0.0, D - n_w * dl); D3 = min(SHIFT_MAX, rest)                     # (3)
        for a in ch: roads[a]['sh'] += D3
        left = rest - D3
        audit['roadways with lanes narrowed for their pockets'] += dl > 0.005; audit['roadways laid outward for their pockets'] += D3 > 0.005
        for a in ch:                                                               # (what is still short: that way's outer kerb gives it — a step the audit counts)
            more = need[a] - len(nl(a)) * dl - D3
            if more > 0.05: roads[a]['sh'] += more; audit['pockets that took part of their room from the outer kerb'] += 1
        w_ = roads[worst]; mid = at(w_['p'], w_['cl'], w_['cl'][-1] / 2)[0]
        SHORT.append(dict(at=[round(mid[0], 1), round(mid[1], 1)], street=w_['name'], ways=sorted(roads[a]['id'] for a in ch), short=round(D, 2), lanes_narrowed_by=round(dl, 2), lane=round(lw0 - dl, 2), outward=round(D3, 2), bulge=round(left, 2)))
    for r in roads:                                                                # (round 8, lines3) a SEEN pair's roadway laid: its outer kerb at the middle between the map's two lines (D apart) + half the seen kerb-to-kerb width, its seen width in from there, its lanes and their widths as seen. Laid after its chain's room is reckoned with the map's way, so that the rest of the street (its lanes narrowed over the chain) is as before
        sp = r.get('seen_pair')
        if not sp: continue
        r['prof'] = [(d, set(t)) for d, t in sp['prof']]; r['w'] = sp['w']; r['hw'] = sp['w'] / 2; r['lanes'] = sp['lanes']; r['inset'] = 0.0; r['_need'] = 0.0; r['wsrc'] = 'seen'; r.pop('park', None)
        if sp['lws']: r['lws'] = list(sp['lws'])
        r['sh'] = (sp['K'] - sp['D']) / 2 - r['hw']; audit["seen pairs' roadways laid about the middle of the map's two lines"] += 1
        if r.get('read1'): r['sh'] = r['read1']['r'] - r['hw']                    # (w28: its outer kerb where it was read)
    for r in roads:                                                                # (w28) a divided street's roadway as it was READ off the aerial picture (kerbs.py roadway): its two kerbs where they are, about its line, its lanes on the lines painted on it (fit_lanes) or, where too few were read, sharing what there is
        q = r.get('read1')
        if not q or r.get('seen_pair') or r['bridge'] or r['cls'] in NOKERB: continue
        T_ = [set(t) for d, t in r['prof'] if d not in 'pqms']; P, lws_, mk_ = q['fit'] or ([('f', t) for t in T_], None, (False, False)); P = [(d, set(t)) for d, t in P]; j = 0
        for i, (d, t) in enumerate(P):                                             # (what turns from each lane: the map's, and a pocket's found above)
            if d == 'f' and j < len(T_): P[i] = (d, T_[j]); j += 1
        r['prof'] = P; r['w'] = q['r'] - q['l']; r['hw'] = r['w'] / 2; r['sh'] = (q['l'] + q['r']) / 2; r['lanes'] = sum(1 for d, _ in P if d == 'f'); r['inset'] = 0.0; r['_need'] = 0.0; r['wsrc'] = 'seen'; r.pop('park', None); r.pop('lws', None)
        if any(d == 'p' for d, _ in P): r['park'] = lws_[-1] if lws_ else max(2.2, min(3.4, r['w'] - 0.8 - r['lanes'] * 3.4))
        if lws_: r['lws'] = list(lws_); r['edged'] = mk_
        audit["divided streets' roadways laid as read off the aerial picture"] += 1; audit["… their lanes on the lines read"] += bool(lws_)
    for ri, r in enumerate(roads):                                                 # (the room to the other roadway was noted with the old half-widths)
        if not r.get('med'): continue
        r['med'] = [(d, None if g is None else g + (old_hw[ri] - r['hw']) + (old_hw[o] - roads[o]['hw']), o, t) for d, g, o, t in r['med']]
    audit['one-way roadways laid off their line (pocket or bay)'] += sum(1 for r in roads if abs(r['sh']) > 0.01)
    # A short way between a crossing and the point where the street goes on at another width keeps its own width; the
    # longer way takes up the change over twice the length, from its end there — so that no taper bends a kerb where a
    # round corner meets it.
    def at_crossing(n): return len({ri_ for ri_, _ in use[n]}) >= 2 and sum((k_ > 0) + (k_ < len(roads[ri_]['nd']) - 1) for ri_, k_ in use[n]) >= 3
    for ri, r in enumerate(roads): r['tap'] = [TAPER, TAPER]
    # (w31) two roadways with paint between them, no kerb (`painted`), that the map brings together into the street's one line: each goes on
    # straight to its own half of that street — its left edge to the yellow line, its right one to the kerb —, evenly over the whole of the
    # way in which the map's line leads over; the street itself keeps its width
    for r in roads:
        if not (r.get('painted') and r['oneway']): continue
        for e in (0, 1):
            if r['onr'][e] is None: continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            if o['oneway'] or not o.get('lws'): continue
            k_ = next((i for i, (d, _) in enumerate(o['prof']) if d not in 'qb'), 0); y_ = o.get('sh', 0.0) - o['hw'] + sum(o['lws'][:k_]); q_ = o.get('sh', 0.0)
            r.setdefault('half', {})[e] = (y_, q_ + o['hw']) if e != e2 else (-y_, -q_ + o['hw']); r['hwe'][e] = r['hw']; o['hwe'][e2] = o['hw']; o.setdefault('halved', set()).add(e2); audit['painted roadways led to their half of the street'] = audit.get('painted roadways led to their half of the street', 0) + 1
    for ri, r in enumerate(roads):
        if r['bridge'] or r['cl'][-1] > 2 * TAPER + 12 or not any(at_crossing(n) for n in r['nd']): continue      # (a short way that carries a crossing, at its end or in it)
        for e in (0, 1):
            if r['onr'][e] is None or abs(r['hwe'][e] - r['hw']) < 0.05: continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            if o['cl'][-1] < 4 * TAPER or o['onr'][e2] is None or o['onr'][e2][0] != ri: continue
            r['hwe'][e] = r['hw']; o['hwe'][e2] = r['hw']; o['tap'][e2] = 2 * TAPER; audit['tapers moved off a crossing'] += 1
    # (round 7, oneway) each edge of a roadway on its own: in the map line's frame, left −, right +; r['ee'][e] = its two
    # edges (left, right) at its end e. A two-way street tapers both edges as its half-width (hwe); a one-way roadway laid
    # off its line (sh) tapers each edge from its own place to halfway to the next way's, where the street goes on between
    # crossings; at a crossing its edges stay its own (the step is inside the crossing: no kerb there)
    for ri, r in enumerate(roads):
        own = (r['sh'] - r['hw'], r['sh'] + r['hw']); r['ee'] = [own, own]
        for e in (0, 1):
            if e in r.get('halved', ()): continue
            if e in r.get('half', {}): r['ee'][e] = r['half'][e]; r['tap'][e] = r['cl'][-1]; r.setdefault('lin', set()).add(e); continue
            if r['onr'][e] is None: continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            if not r['sh'] and not o.get('sh'):
                r['ee'][e] = (-r['hwe'][e], r['hwe'][e]); continue
            oe = (o['sh'] - o['hw'], o['sh'] + o['hw']) if e != e2 else (-o['sh'] - o['hw'], -o['sh'] + o['hw'])
            n_ = r['nd'][0 if e == 0 else -1]
            if at_crossing(n_):                                                    # (at a crossing: the outer kerb's step is inside it; the median side's too where a street comes in from the median's side — else, a T on the outer side only, the median runs on past it and its kerb tapers as between two ways)
                p = r['p']; f = unit(p[1][0] - p[0][0], p[1][1] - p[0][1]) if e == 0 else unit(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]); rt = right(f)
                def away(q, k):
                    j = q['nd'].index(n_) if n_ in q['nd'] else None
                    if j is None: return []
                    out = []
                    for jj in (j - 1, j + 1):
                        if 0 <= jj < len(q['p']): out.append(unit(q['p'][jj][0] - q['p'][j][0], q['p'][jj][1] - q['p'][j][1]))
                    return out
                left_in = any(v[0] * rt[0] + v[1] * rt[1] < -0.3 for x, _ in use[n_] if roads[x]['name'] != r['name'] for v in away(roads[x], 0))
                r.setdefault('tee', {})[e] = not left_in and bool(r.get('pair'))          # (w31: a T on the outer side only)
                if left_in or not r.get('pair'): continue
                r['ee'][e] = ((own[0] + oe[0]) / 2, own[1]); continue
            r['ee'][e] = ((own[0] + oe[0]) / 2, (own[1] + oe[1]) / 2)
        r['tz'] = [abs(r['ee'][e][0] - own[0]) > 1e-6 or abs(r['ee'][e][1] - own[1]) > 1e-6 for e in (0, 1)]
    # (w28) a roadway READ off the aerial picture and wider than the next one on a side (a lane to turn from, into the median or
    # along the outer kerb): it has its width from the joint on — the map's way begins where the lane is there — and the narrower
    # one takes up the change before it, 1:7 (as seen on Hawthorne Blvd at z 5802, 7110, 7554, 7946 and Inglewood Ave at 5440)
    for ri, r in enumerate(roads):
        if not r.get('read1') or r.get('seen_pair'): continue
        own = (r['sh'] - r['hw'], r['sh'] + r['hw'])
        for e in (0, 1):
            tee = at_crossing(r['nd'][0 if e == 0 else -1])
            if r['onr'][e] is None or tee and not r.get('tee', {}).get(e): continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            if not o.get('read1') or o.get('seen_pair') or e == e2 or o['onr'][e2] is None or o['onr'][e2][0] != ri: continue
            oown = (o['sh'] - o['hw'], o['sh'] + o['hw']); out = (own[0] < oown[0] - 0.5, own[1] > oown[1] + 0.5 and not tee)   # (w31: past a T on the outer side the bed and its yellow line run on: a pocket that begins there opens as between two ways)
            if not any(out): continue
            r['ee'][e] = tuple(own[k] if out[k] else r['ee'][e][k] for k in (0, 1)); o['ee'][e2] = tuple(own[k] if out[k] else o['ee'][e2][k] for k in (0, 1))
            r['tz'][e] = max(abs(r['ee'][e][k] - own[k]) for k in (0, 1)) > 1e-6; o['tz'][e2] = True
            dd = max(abs(own[k] - oown[k]) for k in (0, 1) if out[k]); o['tap'][e2] = max(1.0, min(max(TAPER, 7.0 * dd), 36.0, o['cl'][-1] - (min(TAPER, 0.4 * o['cl'][-1]) if o['tz'][1 - e2] else 0.0))); audit['tapers taken up before a wider roadway'] += 1
            if out[0]: o.setdefault('left_taper', set()).add(e2)
            T = min(max(TAPER, 7.0 * (oown[0] - own[0])), 36.0); Lo = o['cl'][-1]
            if out[0] and e2 == 1 and o['oneway'] and T - o['tap'][1] > 2.0 and T > Lo - 1.0 and o['onr'][0] is not None and (not at_crossing(o['nd'][0]) or o.get('tee', {}).get(0)):
                p, e3 = roads[o['onr'][0][0]], o['onr'][0][1]
                if e3 == 1 and p['oneway'] and p.get('pair') and o.get('pair') and p['name'] == o['name'] and not p.get('seen_pair') and abs((p['sh'] - p['hw']) - oown[0]) < 0.6:
                    T = min(T, Lo + 0.6 * p['cl'][-1]); frm = p['sh'] - p['hw']
                    o['xt'] = (Lo - T, T, own[0], frm); p['xt'] = (p['cl'][-1] - (T - Lo), T, own[0], frm); audit['tapers begun in the way before a short one'] += 1
    # (w31) two pockets back to back — a lane to turn left on each side of the bed, the one beginning not far past the other: both
    # roadways grow at once between the two joints, and the bed keeps its breadth there, going over from the one side to the
    # other. So neither taper begins before the other roadway's pocket does (Inglewood Ave at z 5866-5881: the bed was pinched
    # out for two metres, with bare ground in its place)
    for r in roads:
        if not r.get('pair') or not r.get('left_taper'): continue
        L = r['cl'][-1]
        for e in r['left_taper']:
            t = r['tap'][e]; best = None
            for d, g, oi, u in r['med']:
                if g is None: continue
                o = roads[oi]; Lo = o['cl'][-1]
                for e2 in (0, 1):
                    if o['onr'][e2] is None or not (e2 in o.get('left_taper', ()) or roads[o['onr'][e2][0]].get('read1')): continue
                    p = roads[o['onr'][e2][0]]
                    if (p['hw'] - p['sh']) - (o['hw'] - o['sh']) < 0.5: continue             # (the next way of the other roadway is no wider on the bed's side: no pocket there)
                    dj = d + (u - (Lo if e2 else 0.0)); away = (L - dj) if e else dj          # (the other's joint, along this way; how far from this way's own)
                    if 0.0 < away < t and abs(d - dj) < 6.0 and (best is None or away < best): best = away
            if best is not None and best >= PINCH: r['tap'][e] = best; audit['tapers fitted between two pockets back to back'] += 1
            elif best is not None: audit['pockets back to back nearer than a taper can be fitted between'] += 1
    # (round 8, lines3) where a SEEN pair's stretch ends between two ways (not at a crossing), the seen way keeps its seen
    # edges to the joint and the next (unseen, guessed) way takes the change over the seen taper (SEEN.md I1: Hawthorne
    # Blvd, 60 → 95 m south of W 190th St) or, where none was seen, 1:20 (GUESSED) — up to its own length
    for ri, r in enumerate(roads):
        if not r.get('seen_pair'): continue
        own = (r['sh'] - r['hw'], r['sh'] + r['hw'])
        for e in (0, 1):
            if r['onr'][e] is None or at_crossing(r['nd'][0 if e == 0 else -1]): continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            if o.get('seen_pair'): continue
            mine = own if e != e2 else (-own[1], -own[0])                          # (this way's edges in the other's frame)
            oown = (o['sh'] - o['hw'], o['sh'] + o['hw'])
            dd = max(abs(mine[0] - oown[0]), abs(mine[1] - oown[1]))
            T = r['seen_pair'].get('taper') or 20.0 * dd
            r['ee'][e] = own; r['tz'][e] = False
            o['ee'][e2] = mine; o['tz'][e2] = dd > 1e-6; o['tap'][e2] = max(1.0, min(T, o['cl'][-1] - (o['tap'][1 - e2] if o['tz'][1 - e2] else 0.0)))
            audit["seen pairs' ends tapered into the next way (seen taper or 1:20)"] += 1
            if T > o['cl'][-1] + 0.5: audit["seen pairs' ends whose taper is longer than the next way (taken over its length)"] += 1
    # (round 8, lines2) a way shorter than its tapers: each taper is fitted inside it (both shortened in proportion
    # where both ends taper), so that its edges ARE the halfway places at both its ends — before, a 10 m way between a T
    # and a pocket's way began its 12 m taper short of its other end, and its edge (its yellow left edge line with it)
    # stood 0.16–0.8 m off the next way's at the joint (Inglewood Ave (3111.7, 4634.7), (3109, 3966.5); Hawthorne
    # Blvd (3922, 6422.6); Artesia Blvd (3080.6, 5529))
    for r in roads:
        if 'tz' not in r or not TAPER_FIT: continue
        L = r['cl'][-1]; a0 = r['tz'][0] or abs(r['hwe'][0] - r['hw']) > 1e-6; a1 = r['tz'][1] or abs(r['hwe'][1] - r['hw']) > 1e-6
        t0, t1 = r['tap']; own = (r['sh'] - r['hw'], r['sh'] + r['hw'])
        if a0 and a1 and t0 + t1 > L: k = L / (t0 + t1); n0, n1 = t0 * k, t1 * k
        elif a0 and not a1 and t0 > L: n0, n1 = L, t1
        elif a1 and not a0 and t1 > L: n0, n1 = t0, L
        else: continue
        dmax = max([abs(r['ee'][0][q] - own[q]) / max(n0, 0.1) for q in (0, 1)] * a0 + [abs(r['ee'][1][q] - own[q]) / max(n1, 0.1) for q in (0, 1)] * a1)
        if dmax > TAPER_STEEP: audit['short ways whose taper could not be fitted (steeper than 1:%g)' % (1 / TAPER_STEEP)] += 1; continue   # (a step of metres — a pocket's bulge — over a few metres would bend the kerb onto the median: left as before)
        r['tap'] = [n0, n1]; audit['tapers fitted into a short way'] += 1
        continue
        if a0 and a1 and t0 + t1 > L: k = L / (t0 + t1); r['tap'] = [t0 * k, t1 * k]; audit['tapers fitted into a short way'] += 1
        elif a0 and not a1 and t0 > L: r['tap'] = [L, t1]; audit['tapers fitted into a short way'] += 1
        elif a1 and not a0 and t1 > L: r['tap'] = [t0, L]; audit['tapers fitted into a short way'] += 1
    def kedge(r, d, s):
        """(round 7, oneway) road r's edge on side s (+1 right, −1 left) d metres along it: metres right of its map line"""
        L = r['cl'][-1]; own = r['sh'] + s * r['hw']; ease = lambda t: t * t * (3 - 2 * t); k = 0 if s < 0 else 1
        if k == 0 and r.get('xt'): return long_taper(r['xt'], d, own)
        t0, t1 = r['tap']
        e0, e1 = ((lambda t: t) if e in r.get('lin', ()) else ease for e in (0, 1))
        if d < t0 and r['tz'][0]: return r['ee'][0][k] + (own - r['ee'][0][k]) * e0(max(0.0, d) / t0)
        if d > L - t1 and r['tz'][1]: return r['ee'][1][k] + (own - r['ee'][1][k]) * e1(max(0.0, L - d) / t1)
        return own
    def hws(r, d, s):
        """how far road r's edge on side s lies out from the middle of its lanes (its line + sh), d metres along it"""
        return s * (kedge(r, d, s) - r['sh'])
    def frame(r, d):
        """the place d metres along road r, and the step that takes a line one metre further to its right there: across
        the road — where the road bends (and at an end where the same street goes on as another way), across the bend,
        so that edges kept at their distances on either side of the bend meet in one point"""
        p, cl = r['p'], r['cl']; (x, z), i = at(p, cl, d); f = unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]); g = None
        if abs(d - cl[i]) < 1e-6 or d <= 0: g = unit(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]) if i > 0 else r['on'][0]
        elif abs(d - cl[i + 1]) < 1e-6 or d >= cl[-1]: g = unit(p[i + 2][0] - p[i + 1][0], p[i + 2][1] - p[i + 1][1]) if i + 2 < len(p) else r['on'][1]
        if g is None or f[0] * g[0] + f[1] * g[1] < -0.6: n = right(f); sh = r.get('sh', 0.0); return (x + n[0] * sh, z + n[1] * sh), n
        m = unit(f[0] + g[0], f[1] + g[1]); k = 1.0 / max(0.45, m[0] * f[0] + m[1] * f[1]); n = right(m); sh = r.get('sh', 0.0) * k   # (round 7, oneway: the middle of its lanes, sh off its line)
        return (x + n[0] * sh, z + n[1] * sh), (n[0] * k, n[1] * k)
    def hwf(r, d):
        L = r['cl'][-1]; h = r['hw']; ease = lambda t: t * t * (3 - 2 * t)
        t0, t1 = r['tap']
        if d < t0 and r['hwe'][0] != h: return r['hwe'][0] + (h - r['hwe'][0]) * ease(max(0.0, d) / t0)
        if d > L - t1 and r['hwe'][1] != h: return r['hwe'][1] + (h - r['hwe'][1]) * ease(max(0.0, L - d) / t1)
        return h
    def mroom(r, d, q):
        """(round 7, oneway) the room between roadway r's left edge at d and the other roadway's beside it (q = beside(r, d)), as they are paved"""
        return q[0] - (hws(r, d, -1) - r['sh']) - (hws(q[1], q[2], -1) - q[1]['sh'])
    def flush(r, d):
        """(round 7, oneway) is the median beside a pocket painted here, not raised: narrower than its nose"""
        q = beside(r, d); return q is not None and (nosew(r, q, MEDW) < MEDW and mroom(r, d, q) < NOSE_W - 0.05 or bool(r.get('painted') and q[1].get('painted')))
    def nosew(r, q, mw):
        """(round 7, oneway) the narrowest the median is laid between r and the roadway beside it: its nose where a pocket is cut into it"""
        return min(mw, NOSE_W) if r['sh'] < -0.01 or (q is not None and q[1]['sh'] < -0.01) else mw

    # ── the islands in a road's middle lane: from where to where along each of its ways ──
    for r in roads:
        r['isl'] = []
        if r['bridge'] or r['oneway'] or not any(d == 'c' for d, _ in r['prof']): continue
        def where(q):
            best = (1e18, 0.0)
            for i, (a, b) in enumerate(zip(r['p'], r['p'][1:])):
                dist, t = seg_dist(q, a, b)
                if dist < best[0]: best = (dist, r['cl'][i] + (r['cl'][i + 1] - r['cl'][i]) * t)
            return best[1]
        for a, b, *how in (islands or {}).get(r['name'], ()):                     # (how: 'paved' (w31), a bare one of concrete)
            lo, hi = sorted((where(a), where(b)))
            if hi - lo >= 1.5 and seg_dist(at(r['p'], r['cl'], (lo + hi) / 2)[0], a, b)[0] < 4.0: r['isl'].append((lo, hi)); r.setdefault('isl_paved', set()).update([(lo, hi)] if how else [])
        r['isl'].sort()

    # ── where roads meet ──
    jnode = set()
    for n, us in use.items():
        if len({ri for ri, k in us}) >= 2 and sum((k > 0) + (k < len(roads[ri]['nd']) - 1) for ri, k in us) >= 3: jnode.add(n)
    parent = {n: n for n in jnode}
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    oneway_at = {n: any(roads[ri]['oneway'] for ri, k in use[n]) for n in jnode}
    # (where nothing but a slip road leaves or joins a roadway — the lane to turn left from, that runs down a wide middle
    # to the next crossing — that point is not part of a crossing: it made Hawthorne's crossings 30 m long, paved across)
    slip_end = {n for n in jnode if all(roads[ri]['cls'].endswith('_link') or roads[ri]['pair'] for ri, k in use[n])
                and sum(1 for ri, k in use[n] if roads[ri]['pair']) and any(roads[ri]['cls'].endswith('_link') for ri, k in use[n])}
    # (w37: and where the lane that turns right past a corner comes out on a two-way street, well before or past the crossing, that point is no part of it either: Grant Avenue at Inglewood, 24 m,
    # Beland Boulevard at Inglewood, 37 m, 177th Street at Hawthorne, 33 m, had the whole piece paved as the crossing, no crosswalk on that arm and its limit line beyond the lane's mouth)
    slip_mouth = {n for n in jnode if any(not roads[ri]['cls'].endswith('_link') for ri, k in use[n]) and any(roads[ri]['cls'].endswith('_link') for ri, k in use[n])
                  and all(roads[ri]['cls'].endswith('_link') and roads[ri]['cls'] not in ('motorway_link', 'trunk_link') for ri, k in use[n] if roads[ri]['oneway'])}
    for r in roads:                                                                # the points where a divided road is crossed are one crossing (and any two a street's width apart)
        last = None
        for k, n in enumerate(r['nd']):
            if n not in jnode or n in slip_end: continue
            if last is not None and SLIP_APART < r['cl'][k] - r['cl'][last[0]] <= 40 and oneway_at[n] and oneway_at[last[1]] and (n in slip_mouth) != (last[1] in slip_mouth):
                audit["turning lanes' mouths well off their crossing: not a part of it"] += 1; WHERE.append(('a turning lane\'s mouth well off its crossing', round(r['p'][k][0], 1), round(r['p'][k][1], 1)))
            elif last is not None and r['cl'][k] - r['cl'][last[0]] <= 40 and ((oneway_at[n] and oneway_at[last[1]]) or r['cl'][k] - r['cl'][last[0]] <= 6.0): parent[find(n)] = find(last[1])
            last = (k, n)
    # … and so are the points where a street crosses both roadways of a divided road, however wide the room between them
    # (up to PAIRW): the street's piece across that room is inside the crossing. Where the map has nothing across the
    # room — a street ends on the one roadway and another goes on from the other, opposite it — the two are one crossing
    # all the same, and the room between them is paved where the median opens for it.
    ACROSS = set()
    paired_at = lambda n: {roads[ri]['name'] for ri, k in use[n] if roads[ri]['pair'] and roads[ri]['name']}
    # (A link on the ground that runs across the middle — the turn from one roadway to the other between the two ramps
    # of a freeway's interchange, La Cienega Blvd at I-405 (2226, 350) — is such a way across, as a street's is: its two
    # ends are one crossing. Left out, its far end was a crossing of its own 15 m off, and the corners between it and
    # the near one's arms ran past each other: two outlines crossing themselves)
    for r in roads:
        if r['pair'] or r['bridge'] or (r['cls'] in NOKERB and not r['cls'].endswith('_link')): continue
        last = None
        for k, n in enumerate(r['nd']):
            if n not in jnode: continue
            if last is not None and r['cl'][k] - r['cl'][last[0]] <= PAIRW:
                a, b = paired_at(last[1]), paired_at(n)
                if a & b and {ri for ri, _ in use[n] if roads[ri]['pair']} != {ri for ri, _ in use[last[1]] if roads[ri]['pair']}:
                    if r['cls'].endswith('_link') and find(n) != find(last[1]): audit["links across a divided road's middle: their two ends one crossing"] += 1
                    parent[find(n)] = find(last[1]); ACROSS.add(frozenset((n, last[1])))
            last = (k, n)
    # A way across the middle: a street's way that runs from the one roadway to the other (through points of other ways
    # in the room between, a lot's aisle). Only there is the middle opened and paved; two streets that end on the two
    # roadways opposite each other are one crossing (its signal, its corners) but the middle between them stays.
    WAYX = set()
    adj = collections.defaultdict(list)                                            # (any way on the ground: a ramp's way at grade, a link, the other divided road's roadway; a way across in several pieces)
    for ri, r in enumerate(roads):
        if r['layer'] != 0: continue
        for k in range(len(r['nd']) - 1):
            w_ = r['cl'][k + 1] - r['cl'][k]; adj[r['nd'][k]].append((r['nd'][k + 1], w_, ri)); adj[r['nd'][k + 1]].append((r['nd'][k], w_, ri))
    def roadways(n, name): return {ri for ri, _ in use[n] if roads[ri]['pair'] and roads[ri]['name'] == name}
    def partners(rs): return {m[2] for ri in rs for m in roads[ri]['med'] if m[2] is not None}
    for n0 in sorted(m for m in jnode if paired_at(m)):
        for name in sorted(paired_at(n0)):
            mine = roadways(n0, name); far = partners(mine) - mine
            if mine & partners(mine) and any(not (roads[ri]['pair'] and roads[ri]['name'] == name) for ri, _ in use[n0]):
                WAYX.add(frozenset((n0,))); continue                                # (the point where the two roadways meet, a street through it: the map's V)
            best = {n0: 0.0}; todo = [(0.0, n0)]
            while todo:
                dd, n = heapq.heappop(todo)
                if dd > best.get(n, 9e9): continue
                if n != n0 and roadways(n, name):                                  # (a roadway of this road: the way stops here)
                    if roadways(n, name) & far and n in jnode: WAYX.add(frozenset((n0, n)))
                    continue
                for m, w_, ri in adj[n]:
                    if roads[ri]['pair'] and roads[ri]['name'] == name: continue
                    if dd + w_ <= PAIRW and dd + w_ < best.get(m, 9e9): best[m] = dd + w_; heapq.heappush(todo, (dd + w_, m))
    DEBUG['WAYX'] = WAYX; DEBUG['jnode'] = jnode
    for n in sorted(jnode):
        for ri, k in use[n]:
            X = roads[ri]
            if X['pair'] or X['bridge'] or X['cls'] in NOKERB or X['cls'].endswith('_link') or k not in (0, len(X['nd']) - 1): continue
            for pj, pk in use[n]:
                P = roads[pj]
                if not P['pair'] or not P['med']: continue
                d0 = P['cl'][pk]; m = min(P['med'], key=lambda q: abs(q[0] - d0))
                if m[2] is None or abs(m[0] - d0) > 6: continue
                Q = roads[m[2]]; op = at(Q['p'], Q['cl'], max(0.0, min(Q['cl'][-1], m[3])))[0]
                fP = unit(P['p'][min(pk + 1, len(P['p']) - 1)][0] - P['p'][max(pk - 1, 0)][0], P['p'][min(pk + 1, len(P['p']) - 1)][1] - P['p'][max(pk - 1, 0)][1])
                xo = X['p'][1] if k == 0 else X['p'][-2]; xout = unit(xo[0] - X['p'][k][0], xo[1] - X['p'][k][1])
                for qk, mm in enumerate(Q['nd']):
                    if mm not in jnode or mm == n or math.hypot(Q['p'][qk][0] - op[0], Q['p'][qk][1] - op[1]) > 12: continue
                    v = (Q['p'][qk][0] - X['p'][k][0], Q['p'][qk][1] - X['p'][k][1]); dist = math.hypot(*v)
                    if not 3 < dist <= PAIRW or abs(v[0] * fP[0] + v[1] * fP[1]) > 8 or xout[0] * v[0] + xout[1] * v[1] > 0: continue
                    for yi, yk in use[mm]:
                        Y = roads[yi]
                        if Y['pair'] or Y['bridge'] or Y['cls'] in NOKERB or Y['cls'].endswith('_link') or yi == ri or yk not in (0, len(Y['nd']) - 1): continue
                        yo = Y['p'][1] if yk == 0 else Y['p'][-2]
                        if (yo[0] - Y['p'][yk][0]) * v[0] + (yo[1] - Y['p'][yk][1]) * v[1] < 0: continue
                        if find(n) != find(mm): parent[find(mm)] = find(n); audit['streets joined across a divided road\'s middle'] += 1
                        ACROSS.add(frozenset((n, mm)))
    def near_junction(ri, k, reach):
        r = roads[ri]; best = None
        for kk, n in enumerate(r['nd']):
            if n in jnode and kk != k:
                d = abs(r['cl'][kk] - r['cl'][k])
                if d <= reach and (best is None or d < best[0]): best = (d, n, kk)
        return best
    def ahead(ri, k, reach, side):
        # the crossing a signal or a sign faces: the next one along its way the way it faces (traffic_signals:direction, direction) —
        # on into the way the street goes on as — and never the one behind it, however near. (Hawthorne Blvd's signals stand at
        # their limit lines, 15–40 m before their crossings: by the nearest crossing, the stop-controlled 160th and 167th St
        # just behind two of them had become signals, and signals with no crosswalk.)
        left = reach
        for _ in range(4):
            r = roads[ri]; nd = r['nd']; kk = k + side
            while 0 <= kk < len(nd):
                d = abs(r['cl'][kk] - r['cl'][k])
                if d > left: return None
                if nd[kk] in jnode: return None if any(roads[r2]['cls'] == 'motorway' for r2, _ in use[nd[kk]]) else (reach - left + d, nd[kk], kk, ri, side)   # (a freeway has no crossings: what faces it is a ramp's meter)
                kk += side
            end = len(nd) - 1 if side > 0 else 0; left -= abs(r['cl'][end] - r['cl'][k])
            on = [(r2, k2) for r2, k2 in use[nd[end]] if r2 != ri]
            if len(on) != 1 or on[0][1] not in (0, len(roads[on[0][0]]['nd']) - 1): return None
            ri, k = on[0]; side = 1 if k == 0 else -1
        return None
    def faces(tg, key):
        d = tg.get(key) or tg.get('direction'); return 1 if d == 'forward' else -1 if d == 'backward' else 0
    signal, stops = set(), {}
    for n, tg in W.ntag.items():
        if n not in use: continue
        hw = tg.get('highway')
        if hw == 'traffic_signals' and tg.get('traffic_signals') not in ('ramp_meter', 'blinker', 'emergency'):   # (w31: a flashing beacon, as on Inglewood Avenue at z 6156, and a fire station's light hold nobody)
            if n in jnode: signal.add(n)
            else:
                side = faces(tg, 'traffic_signals:direction')
                for ri, k in use[n]:
                    b = ahead(ri, k, 55, side) if side else near_junction(ri, k, 55)
                    if b: signal.add(b[1])
        elif hw == 'stop':
            if n in jnode: stops[('all', n)] = 0.0
            else:
                side = faces(tg, 'direction')
                for ri, k in use[n]:
                    b = ahead(ri, k, 45, side) if side else near_junction(ri, k, 45)
                    if b and side: stops[(b[3], b[2], -b[4])] = b[0]
                    elif b: stops[(ri, b[2], -1 if b[2] > k else 1)] = b[0]           # the arm, seen from the crossing, that the sign stands on
    sig = sorted(signal)
    for a in sig:                                                                  # signals that stand within 40 m of each other run as one
        for b in sig:
            if a < b and find(a) != find(b) and math.hypot(W.xz[a][0] - W.xz[b][0], W.xz[a][1] - W.xz[b][1]) < 40: parent[find(b)] = find(a)
    groups = collections.defaultdict(list)
    for n in sorted(jnode): groups[find(n)].append(n)

    junctions, jat, legat = [], {}, {}
    turns = []                                                                     # where a ramp at ground level meets a street: the room between the two arms a car turns in
    def radius(a, b):
        if a['cls'].endswith('_link') or b['cls'].endswith('_link'): return 10.0
        big = (a['cls'] in ARTERIAL) + (b['cls'] in ARTERIAL)
        return 7.5 if big == 2 else 6.0 if big == 1 else 4.5
    def along(l, d):
        """leg l's own line d metres out from its point: the place, and the way out"""
        r = l['r']; (x, z), i = at(r['p'], r['cl'], r['cl'][l['k']] + l['sgn'] * d)
        f = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); return (x, z), (f[0] * l['sgn'], f[1] * l['sgn'])
    def road_at(r, s, sd, depth=0):
        """(the way, s along it, the side sd of it) where s metres along road r lies — past an end, on the way the street goes on as"""
        L = r['cl'][-1]
        if depth < 4 and s > L + 1e-6 and r['onx'][1] is not None:
            o, e2 = roads[r['onx'][1][0]], r['onx'][1][1]
            return road_at(o, s - L, sd, depth + 1) if e2 == 0 else road_at(o, o['cl'][-1] - (s - L), -sd, depth + 1)
        if depth < 4 and s < -1e-6 and r['onx'][0] is not None:
            o, e2 = roads[r['onx'][0][0]], r['onx'][0][1]
            return road_at(o, o['cl'][-1] + s, sd, depth + 1) if e2 == 1 else road_at(o, -s, -sd, depth + 1)
        return r, s, sd
    def edge_at(r, s, sd, more, depth=0):
        """the point s metres along road r, on its side sd (+1 right) `more` metres beyond its kerb — past either end of the
        way, along the way the street goes on as there"""
        L = r['cl'][-1]
        if depth < 4 and s > L + 1e-6 and r['onx'][1] is not None:
            o, e2 = roads[r['onx'][1][0]], r['onx'][1][1]
            return edge_at(o, s - L, sd, more, depth + 1) if e2 == 0 else edge_at(o, o['cl'][-1] - (s - L), -sd, more, depth + 1)
        if depth < 4 and s < -1e-6 and r['onx'][0] is not None:
            o, e2 = roads[r['onx'][0][0]], r['onx'][0][1]
            return edge_at(o, o['cl'][-1] + s, sd, more, depth + 1) if e2 == 1 else edge_at(o, -s, -sd, more, depth + 1)
        (x, z), n = frame(r, s); h = (hws(r, s, sd) + more) * sd
        return (x + n[0] * h, z + n[1] * h)
    def hw_at(l, d, side=1):
        """how far leg l's street's edge on its side (+1 its right looking out) lies from its line d metres out — past its
        way's end, the way it goes on as (round 7, oneway: each edge its own, a roadway laid off its line)"""
        r2, s2, sd2 = road_at(l['r'], l['r']['cl'][l['k']] + l['sgn'] * d, 1); sr = l['sgn'] * side * sd2; return sr * kedge(r2, s2, sr)
    def kerb_fillet(A, B, R_):
        """the circle of radius R_ touching A's right kerb and B's left kerb as they run (each followed out to 60 m): its
        centre and how far out along each arm it touches — None where there is none"""
        ds = [k * 0.5 for k in range(121)]
        oa = [bedge(A, 1, d, R_) for d in ds]; ob = [bedge(B, -1, d, R_) for d in ds]
        X = LineString(oa).intersection(LineString(ob))
        pts = [X] if X.geom_type == 'Point' else [g for g in getattr(X, 'geoms', []) if g.geom_type == 'Point']
        if not pts: return None
        def d_on(line, p):                                                         # (how far out along the arm the offset kerb passes p)
            best = min(range(len(line) - 1), key=lambda i: seg_dist((p.x, p.y), line[i], line[i + 1])[0])
            a, b = line[best], line[best + 1]; L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
            u = 0.0 if L2 < 1e-12 else max(0.0, min(1.0, ((p.x - a[0]) * (b[0] - a[0]) + (p.y - a[1]) * (b[1] - a[1])) / L2))
            return ds[best] + u * (ds[best + 1] - ds[best])
        best = min(pts, key=lambda p: d_on(oa, p) + d_on(ob, p))
        ka = [bedge(A, 1, d) for d in ds]; kb = [bedge(B, -1, d) for d in ds]     # (where it touches each kerb: the kerb's point nearest its centre)
        mA_, mB_ = d_on(ka, best), d_on(kb, best)
        if not (0.3 < mA_ < 59.5 and 0.3 < mB_ < 59.5): return None
        return (best.x, best.y), mA_, mB_
    def bedge(l, side, d, more=0.0):
        """a point of leg l's edge: side +1 its right looking out, −1 its left; d metres out; `more` metres beyond the kerb"""
        r = l['r']; return edge_at(r, r['cl'][l['k']] + l['sgn'] * d, l['sgn'] * side, more)
    for root in sorted(groups):
        nodes = groups[root]; C = set(nodes); legs = []
        for n in nodes:
            for ri, k in use[n]:
                r = roads[ri]
                for sgn in (-1, 1):
                    if not 0 <= k + sgn < len(r['nd']): continue
                    j2, inner = k + sgn, False                                     # inside the crossing: the road comes to another of its points within 45 m
                    while 0 <= j2 < len(r['nd']) and abs(r['cl'][j2] - r['cl'][k]) <= 45:
                        if r['nd'][j2] in C: inner = True; break
                        j2 += sgn
                    j2 = k + sgn                                                   # (… or across a divided road's middle to its other roadway)
                    while not inner and 0 <= j2 < len(r['nd']) and abs(r['cl'][j2] - r['cl'][k]) <= PAIRW:
                        if frozenset((n, r['nd'][j2])) in ACROSS: inner = True
                        j2 += sgn
                    if inner or abs(r['cl'][-1 if sgn > 0 else 0] - r['cl'][k]) < 1.0: continue
                    out = abs(r['cl'][-1 if sgn > 0 else 0] - r['cl'][k])
                    q = at(r['p'], r['cl'], r['cl'][k] + sgn * 9.0)[0]; d = unit(q[0] - r['p'][k][0], q[1] - r['p'][k][1])
                    far = at(r['p'], r['cl'], r['cl'][k] + sgn * min(30.0, out))[0]      # where the arm lies, seen from the crossing's middle
                    arrives = not r['oneway'] or ((sgn < 0) != r['rev'])
                    legs.append(dict(ri=ri, k=k, sgn=sgn, node=n, P=r['p'][k], d=d, far=far, r=r, arrives=arrives, leaves=not r['oneway'] or not arrives, cP=r['p'][k], cd=d,
                                     mouthL=0.0, mouthR=0.0, xw=[], stop=None, stopd=None, pairL=None, pairR=None, next=('straight',)))
        if len(legs) < 3: continue
        cx = sum(W.xz[m][0] for m in nodes) / len(nodes); cz = sum(W.xz[m][1] for m in nodes) / len(nodes)
        for l in legs: l['th'] = math.atan2(l['far'][1] - cz, l['far'][0] - cx)
        legs.sort(key=lambda l: l['th']); n = len(legs)
        # the two roadways of a divided road make one arm — also where a slip road into the room between them (a link,
        # or a way with no name) comes in between the two: that one opens into the crossing's paving, inside the arm
        inside_ok = lambda m: m['r']['oneway'] and (m['r']['cls'].endswith('_link') or not m['r']['name']) and m['pairL'] is None and m['pairR'] is None
        # (… the two going the same way: here at the crossing, or a little further out where the map's V has opened — a
        # short sharp V points them apart at first)
        for i, A in enumerate(legs):
            for step in range(1, min(4, n)):
                B = legs[(i + step) % n]; mids = [legs[(i + q) % n] for q in range(1, step)]
                if not all(inside_ok(m) for m in mids): break
                if not (A['r']['oneway'] and B['r']['oneway'] and A['r']['name'] and A['r']['name'] == B['r']['name'] and A['arrives'] != B['arrives'] and max(A['d'][0] * B['d'][0] + A['d'][1] * B['d'][1], (lambda u, v: u[0] * v[0] + u[1] * v[1])(along(A, VEE)[1], along(B, VEE)[1])) > 0.5 and A['pairL'] is None and A['pairR'] is None and B['pairR'] is None and B['pairL'] is None): continue
                A['pairR'], B['pairL'] = B, A
                for m in mids: m['inside'] = True
                # The map brings the two roadways together in a V at the crossing; the road itself runs on straight, its
                # roadways side by side. The corners are worked out for that: both along the arm's own direction, each
                # where it lies VEE out — and from there in, the kerb follows that line and not the map's. Where the map
                # has them apart at the crossing already (as far apart there as VEE out), there is no V.
                qa_, qb_ = along(A, VEE)[0], along(B, VEE)[0]
                others = [m for m in legs if m is not A and m is not B and m not in mids and not (m['r']['oneway'] and m['r']['name'] == A['r']['name'])]   # (a street that crosses: a divided road that merely becomes one road keeps its V)
                fa, fb = along(A, 35.0)[1], along(B, 35.0)[1]; ax = unit(fa[0] + fb[0], fa[1] + fb[1])
                apart = lambda p_, q_: abs((q_[0] - p_[0]) * ax[1] - (q_[1] - p_[1]) * ax[0])     # (B4: how far apart ACROSS the road: at W Redondo Beach Blvd × Illinois Ct the one roadway comes to the crossing 20 m further along than the other, and they are 5 m apart there, 11 where they run on)
                if len(others) >= 2 and apart(A['P'], B['P']) >= 0.6 * apart(qa_, qb_): A['vee'] = B['vee'] = 0.0; break
                if len(others) >= 2 and math.hypot(A['P'][0] - B['P'][0], A['P'][1] - B['P'][1]) >= 0.6 * math.hypot(qa_[0] - qb_[0], qa_[1] - qb_[1]): audit['divided roads whose roadways come to the crossing one after the other'] += 1; print(' the V kept where the roadways come one after the other: (%.0f, %.0f)' % (cx, cz), A['r']['name'], 'across %.1f of %.1f' % (apart(A['P'], B['P']), apart(qa_, qb_)), flush=True)
                A['vee'] = B['vee'] = VEE
                for l in (A, B): q = along(l, VEE)[0]; l['cd'] = ax; l['cP'] = (q[0] - ax[0] * VEE, q[1] - ax[1] * VEE)
                break
        legs_all, legs = legs, [l for l in legs if not l.get('inside')]; n = len(legs)
        for A in legs_all:                                                         # (round 8, lines2) a divided pair that begins (or ends) here as one two-way street of its name
            B = A['pairR']
            if B is None or A.get('inside') or not NOSE_LINES: continue
            Ts = [m for m in legs_all if m is not A and m is not B and not m['r']['oneway'] and m['r']['name'] == A['r']['name'] and not m['r']['bridge']]
            if len(Ts) == 1: NOSES.append((A['ri'], B['ri'], Ts[0]['ri'], Ts[0]['k'], Ts[0]['sgn'], Ts[0]['P']))
        for i, A in enumerate(legs):                                               # the corner between each arm and the next one clockwise
            B = legs[(i + 1) % n]; dA, dB = A['cd'], B['cd']
            phi = (math.atan2(dB[1], dB[0]) - math.atan2(dA[1], dA[0])) % (2 * math.pi)
            if A['pairR'] is B: A['next'] = ('median',); continue
            if phi > math.radians(150) and (A.get('vee', 0.0) > 0) != (B.get('vee', 0.0) > 0) and not any(l['r']['cls'] in NOKERB or l['r']['bridge'] for l in (A, B)):
                A['next'] = ('merge',); continue                                       # (a divided road that becomes one road: its outer kerb runs straight on, below)
            if phi > math.radians(150) or phi < math.radians(8): continue
            # A ramp at ground level is a street where it meets one: a car turns from the one into the other round a kerb, so
            # the corner between them is laid as any other (radius() gives a link's). Only a freeway's own carriageway and a
            # deck have none. (Without it the walk of the arm beside the ramp began at the crossing's point and lay where cars
            # turn onto the ramp — Inglewood Ave × the I-405 on-ramp.)
            if any(l['r']['cls'] == 'motorway' or l['r']['bridge'] for l in (A, B)): continue
            def fit(cPA, dA, cPB, dB, mA=8.0, mB=8.0):
                phi = (math.atan2(dB[1], dB[0]) - math.atan2(dA[1], dA[0])) % (2 * math.pi)
                rnA, rnB = right(dA), right(dB); cr = cross2(dA, dB)
                for _ in range(3):                                                 # (each street's width is taken where the corner turns out to begin: a street may taper to its end)
                    hA = hw_at(A, max(0.0, mA), 1); hB = hw_at(B, max(0.0, mB), -1)
                    A0 = (cPA[0] + rnA[0] * hA, cPA[1] + rnA[1] * hA); B0 = (cPB[0] - rnB[0] * hB, cPB[1] - rnB[1] * hB)
                    e = (B0[0] - A0[0], B0[1] - A0[1])
                    sA, sB = cross2(e, dB) / cr, cross2(e, dA) / cr
                    R = radius(A['r'], B['r']); t = R / math.tan(phi / 2)
                    if t > 20: t = 20.0; R = t * math.tan(phi / 2)
                    mA, mB = sA + t, sB + t
                return phi, dA, dB, rnA, rnB, cr, hA, hB, A0, B0, sA, sB, R, t, mA, mB
            phi, dA, dB, rnA, rnB, cr, hA, hB, A0, B0, sA, sB, R, t, mA, mB = fit(A['cP'], dA, B['cP'], dB)
            if any(l['r']['cls'].endswith('_link') for l in (A, B)) and A['r']['layer'] == B['r']['layer'] and B['arrives'] and A['leaves']:
                # (the way a car turns round this corner, for the audit below: from the kerb lane of the arm it comes in by,
                # its middle 1.5 m in from the kerb as the routes drive it, to the kerb lane of the arm it leaves by — each
                # from 6 m past where the corner would end in to where it ends, along the arm's own curve)
                cB_, cA_ = max(mB, 0.0), max(mA, 0.0); eB, eA = cB_ + 6.0, cA_ + 6.0
                if eB < 60 and eA < 60:
                    def lane(l, d, sd):                                                   # (the kerb lane's middle d out along arm l, on its side sd, and the arm's way out there)
                        (x, z), f = along(l, d); h = hw_at(l, d, sd) - 1.5; return (x + sd * right(f)[0] * h, z + sd * right(f)[1] * h), f
                    inB = [lane(B, eB - k * (eB - cB_) / 6, -1)[0] for k in range(7)]; (p0, fb) = lane(B, cB_, -1)
                    outA = [lane(A, cA_ + k * (eA - cA_) / 6, 1)[0] for k in range(7)]; (p3, fa) = lane(A, cA_, 1)
                    ui = (-fb[0], -fb[1]); cr_ = cross2(ui, fa)                      # (the two lane lines, each along its arm's own curve to where the corner would end, then meeting;
                    if abs(cr_) > 0.05:                                                   #  the corner between them rounded at a car's turning radius, 7.3 m at its middle — AASHTO's passenger car)
                        e_ = (p3[0] - p0[0], p3[1] - p0[1]); s_ = cross2(e_, fa) / cr_; Cq = (p0[0] + ui[0] * s_, p0[1] + ui[1] * s_)
                        l0, l1 = math.hypot(Cq[0] - p0[0], Cq[1] - p0[1]), math.hypot(p3[0] - Cq[0], p3[1] - Cq[1])
                        th = math.acos(max(-1.0, min(1.0, ui[0] * fa[0] + ui[1] * fa[1]))); t2 = min(7.3 * math.tan(th / 2), l0, l1)
                        if s_ > 0 and (Cq[0] - p3[0]) * fa[0] + (Cq[1] - p3[1]) * fa[1] < 0 and l0 < 40 and l1 < 40:
                            T1q, T2q = (Cq[0] - ui[0] * t2, Cq[1] - ui[1] * t2), (Cq[0] + fa[0] * t2, Cq[1] + fa[1] * t2)
                            path = inB + [tuple((1 - u) ** 2 * T1q[i] + 2 * (1 - u) * u * Cq[i] + u * u * T2q[i] for i in (0, 1)) for u in (q / 12 for q in range(13))] + outA
                            turns.append(dict(P=(cx, cz), path=path, lay=A['r']['layer'], ri=(B['ri'], A['ri'])))
            # (where an arm's kerb does not lie on the line the corner supposed — the street bends a little before the
            # crossing — the corner is fitted again to the kerb where it really is at the corner's ends, so that its arc
            # runs into the kerb and does not end a metre to the side of it)
            def local(l, m):
                if l.get('vee', 0.0) > 0 or not 0.3 < m < 60: return l['cP'], l['cd']
                (x, z), f = along(l, m); return (x - f[0] * m, z - f[1] * m), f
            (pA_, dA_), (pB_, dB_) = local(A, mA), local(B, mB)
            off = lambda p, l: abs(cross2((p[0] - l['cP'][0], p[1] - l['cP'][1]), l['cd']))       # (how far to the side of the supposed line the kerb really lies)
            if max(off(pA_, A), off(pB_, B)) > 0.3 and abs(cross2(dA_, dB_)) > 0.05:
                F = fit(pA_, dA_, pB_, dB_, mA, mB)
                if abs(F[-2] - mA) <= 5.0 and abs(F[-1] - mB) <= 5.0: phi, dA, dB, rnA, rnB, cr, hA, hB, A0, B0, sA, sB, R, t, mA, mB = F   # (a refit that runs off along a bending street is no fit)
            # (an arm's own point may lie out past the corner — where the crossing takes in the next point of the street,
            # a slip road's end, the other roadway's street: the corner then begins behind it, on the street the arm
            # comes in along, and that is as good a corner)
            def behind(l): return max([0.0] + [(l['P'][0] - W.xz[m][0]) * l['d'][0] + (l['P'][1] - W.xz[m][1]) * l['d'][1] for m in nodes])
            if not (-behind(A) + 0.3 < mA < 60 and -behind(B) + 0.3 < mB < 60) or R < 1.0: continue          # no room for a corner
            if min(mA, mB) < 0.3 and max(mA, mB) > 20: continue                     # (… but not one that runs far out along the other arm to get there)
            # … and none where an arm has curved away from the line the corner supposes it on by the time its kerb would
            # begin (a slip road, a ramp's gore): there the two kerbs run on to the point
            paired = lambda l: l['pairL'] is not None or l['pairR'] is not None
            qa = bedge(A, 1, max(mA, A.get('vee', 0.0)), hA - hw_at(A, max(mA, A.get('vee', 0.0)), 1))
            qb = bedge(B, -1, max(mB, B.get('vee', 0.0)), hB - hw_at(B, max(mB, B.get('vee', 0.0)), -1))
            bent = abs(cross2((qa[0] - A0[0], qa[1] - A0[1]), dA)) > 2.5 or abs(cross2((qb[0] - B0[0], qb[1] - B0[1]), dB)) > 2.5
            # (… there the two kerbs run on to the point where it is a gore — two one-way roadways parting or joining, a
            # road parting into two of its own name; between two streets the corner is the smooth curve from the one kerb,
            # where the corner would begin, to the other's, each left along its own kerb)
            gore = (A['r']['oneway'] and B['r']['oneway']) or (A['r']['name'] and A['r']['name'] == B['r']['name'])
            if bent and gore: audit['corners left pointed (an arm curves away)'] += 1; gave_up('pointed', A0); continue
            if bent:
                # Between two streets where an arm bends within the corner's reach, the corner is the circle of the corner's own
                # radius (radius(): 4.5–7.5 m, a link's 10) that touches both kerbs as they really run: each kerb offset by
                # that radius into the land, the centre where the two meet, the kerb's ends where the circle touches them —
                # however far out along a street that bends and meets the other at a sharp angle that is (Lomax Ln into Ripley
                # Ave at 43°). Only where the two meet at less than 30° (a fork, not a corner: AASHTO and Caltrans HDM 403.3
                # ask 60–75° of a corner), or no such circle touches both kerbs within 60 m, do the kerbs run on to the point.
                # (… and the angle the two kerbs make where the circle touches them is what tells a corner from a fork: where
                # they run within 30° of one another there — Lomax Ln beside Ripley Ave, a slip road along its boulevard —
                # the circle would pave the long wedge between two streets that run side by side: a fork, pointed)
                Rk = radius(A['r'], B['r']); fk = kerb_fillet(A, B, Rk) if math.degrees(phi) >= 30.0 else None; why = 'a fork'
                if fk is None and math.degrees(phi) >= 30.0: why = 'no circle touches both kerbs within 60 m'
                if fk is not None:
                    O_, mA_, mB_ = fk; TA_, TB_ = bedge(A, 1, mA_), bedge(B, -1, mB_)
                    sweep = abs((math.atan2(TB_[1] - O_[1], TB_[0] - O_[0]) - math.atan2(TA_[1] - O_[1], TA_[0] - O_[0]) + math.pi) % (2 * math.pi) - math.pi)
                    if sweep > math.radians(150.0): fk = None; why = 'a fork'
                if fk is None: audit['corners left pointed: ' + why] += 1; gave_up('pointed: ' + why, A0); continue
                mA, mB = mA_, mB_; audit['corners where an arm bends, the circle on both kerbs as they run'] += 1
                A['mouthR'], B['mouthL'] = mA, mB
                A['next'] = ('corner', dict(O=O_, R=Rk, TA=TA_, TB=TB_, A0=A0, B0=B0, rnA=rnA, rnB=rnB, cr=cr, bent=False)); continue
            if (mA < 0.3 and abs(cross2((qa[0] - A0[0], qa[1] - A0[1]), dA)) > 0.5) or (mB < 0.3 and abs(cross2((qb[0] - B0[0], qb[1] - B0[1]), dB)) > 0.5): continue   # (behind its point the arm's street must run on along its line)
            Cx = (A0[0] + dA[0] * sA, A0[1] + dA[1] * sA); bis = unit(dA[0] + dB[0], dA[1] + dB[1]); kk = R / math.sin(phi / 2)
            A['mouthR'], B['mouthL'] = max(mA, 0.0), max(mB, 0.0)
            A['next'] = ('corner', dict(O=(Cx[0] + bis[0] * kk, Cx[1] + bis[1] * kk), R=R, TA=(Cx[0] + dA[0] * t, Cx[1] + dA[1] * t), TB=(Cx[0] + dB[0] * t, Cx[1] + dB[1] * t),
                                    A0=A0, B0=B0, rnA=rnA, rnB=rnB, cr=cr, bent=bent))
        legs = legs_all; n = len(legs)
        for l in legs: l['cut'] = max(l['mouthL'], l['mouthR'])
        for l in legs:
            if l['pairR'] is not None: l['cut'] = l['pairR']['cut'] = max(l['cut'], l['pairR']['cut'])
        for l in legs:                                                             # where the kerb along each side ends for the corner
            vee = l.get('vee', 0.0)
            l['kendL'] = max(l['mouthL'], vee) if l['mouthL'] > 0 else 0.0; l['kendR'] = max(l['mouthR'], vee) if l['mouthR'] > 0 else 0.0
        for i, A in enumerate([m for m in legs if not m.get('inside')]):
            if A['next'][0] != 'merge': continue
            outer = [m for m in legs if not m.get('inside')]; B = outer[(outer.index(A) + 1) % len(outer)]
            A['kendR'] = A.get('vee', 0.0); B['kendL'] = B.get('vee', 0.0)                 # (the roadway's kerb ends where the V begins; the single road's runs to the point)
        for l in legs: l['pave'] = max(l['cut'], l['kendL'], l['kendR'])           # … and how far out the crossing's own paving reaches along the arm
        for l in legs:
            if l['pairR'] is not None: l['pave'] = l['pairR']['pave'] = max(l['pave'], l['pairR']['pave'])
        # (B3) … and where the map draws a longer V — W 190th St west of Crenshaw Blvd: 32 m of slant — the roadway VEE out still lies in
        # towards the street's middle: the kerb laid from there to the single street's kerb had a dent where the two join, a walk where cars
        # go. The outer kerb runs straight on from where the V has opened (its roadways come apart by less than VEE_DONE a metre), if it
        # would stand in by more than VEE_DENT before it (outer kerbs only: the crossing's paving and the median's nose stay where they were).
        for i, A in enumerate([m for m in legs if not m.get('inside')]):
            if A['next'][0] != 'merge': continue
            outer = [m for m in legs if not m.get('inside')]; B = outer[(outer.index(A) + 1) % len(outer)]
            for l, o, sd, key in ((A, B, 1, 'kendR'), (B, A, -1, 'kendL')):
                m = l['pairR'] or l['pairL']; vee = l.get('vee', 0.0)
                if vee <= 0 or m is None: continue
                def on_(q, d): r2, s2, _ = road_at(q['r'], q['r']['cl'][q['k']] + q['sgn'] * d, 1); return at(r2['p'], r2['cl'], max(0.0, min(r2['cl'][-1], s2)))[0]
                twin = [on_(m, 3.0 * k_) for k_ in range(36)]; sep = lambda d: line_dist(on_(l, d), twin)
                D = next((d for d in range(int(vee), int(VEE_FAR) + 1, 2) if (sep(d + 10.0) - sep(d)) / 10.0 < VEE_DONE), None)
                if D is None or D <= vee + 1.0: continue
                P0, K0, K1 = bedge(o, -sd, 0.0), bedge(l, sd, vee), bedge(l, sd, float(D)); u_ = unit(K1[0] - P0[0], K1[1] - P0[1]); side_ = lambda q: cross2(u_, (q[0] - P0[0], q[1] - P0[1]))
                dent = side_(K0) * (1 if side_(on_(l, vee)) > 0 else -1)
                if dent > VEE_DENT: l[key] = float(D); audit["divided roads becoming one, the kerb run on to where a long V has opened"] += 1; DENTS.append((round(K0[0], 1), round(K0[1], 1), round(dent, 2), D))
        ji = len(junctions)
        # `ctl` is the crossing's place in this bake's list (for this file's own bookkeeping); `sig` is the number its
        # signals run by (tiles' `s`, routes' `ctl`: the page's phase is sig · 17.3 s) — taken from the crossing's own map
        # nodes, so that ground added anywhere else does not renumber, and so re-time, every light of the region
        sig = int(hashlib.md5(('junction|' + min(map(str, nodes))).encode()).hexdigest()[:8], 16) % 100000
        j = dict(nodes=nodes, p=(cx, cz), legs=legs, signal=any(m in signal for m in nodes), ctl=ji, sig=sig, mapped=False, outline=None,
                 across=any(p <= C for p in WAYX))
        allway = any(('all', m) in stops for m in nodes)
        for l in legs:
            legat[(l['ri'], l['k'], l['sgn'])] = l; l['j'] = j
            s = stops.get((l['ri'], l['k'], l['sgn']))
            if not j['signal'] and l['arrives'] and (s is not None or allway): l['stop'] = s if s is not None else 0.0
        for m in nodes: jat[m] = ji
        junctions.append(j)

    # ── where a crossing reaches past the end of an arm's own way, it reaches on into the way the street goes on as ──
    spill = collections.defaultdict(list)                                          # road → [(which: 1 / −1 its sides, 0 its lines; from, to)]
    def spill_on(r, end, excess, sd, which):
        """r's end `end` (0, 1): `excess` metres of cut on its side sd (which 'kerb') or of its lines (which 'lines') run on"""
        depth = 0
        while excess > 0.05 and r['onx'][end] is not None and depth < 4:
            o, e2 = roads[r['onx'][end][0]], r['onx'][end][1]; Lo = o['cl'][-1]
            if r['nd'][-1 if end else 0] in jnode: break                           # (the next way's own crossing takes it from there)
            osd = sd if e2 != end else -sd
            a, b = (0.0, min(Lo, excess)) if e2 == 0 else (max(0.0, Lo - excess), Lo)
            spill[o['ri']].append((osd if which == 'kerb' else 0, a, b))
            excess -= Lo; r, end, sd, depth = o, 1 - e2, osd, depth + 1
    
    # ── the crosswalks the map has ──
    def laid_in(q, p, r, tol):
        """is q on roadway r's paving as laid (within tol): its line ± hw — or, a roadway laid sh off its line (round 7's
        pockets, round 8's seen pairs), between its laid edges (lines3: a mapped crosswalk reached past the outer kerb)"""
        if abs(r.get('sh', 0.0)) < 0.01: return line_dist(q, p) <= r['hw'] + tol
        best = None
        for a, b in zip(p, p[1:]):
            dd, t = seg_dist(q, a, b)
            if best is None or dd < best[0]: best = (dd, a, b)
        if best is None: return False
        _, a, b = best; f = unit(b[0] - a[0], b[1] - a[1]); n = right(f); off = (q[0] - a[0]) * n[0] + (q[1] - a[1]) * n[1]
        return r['sh'] - r['hw'] - tol <= off <= r['sh'] + r['hw'] + tol
    for r in roads: r['mid'] = []
    xshift = {}
    xings, xleg, xwide, xseen = [], {}, {}, {}                                      # (w43: which arms a crosswalk lies across: [(the arm, which of its `xw`; None: its `synth`)]; how wide one is, where it was read; that row)
    for wid in sorted(W.ways):
        tg, nd = W.ways[wid]
        if tg.get('highway') != 'footway' or tg.get('footway') != 'crossing': continue
        nd = [m for m in nd if m in W.xz]; pts = [W.xz[m] for m in nd]
        on = [(m, ri, k) for m in nd for ri, k in use.get(m, ()) if not roads[ri]['bridge']]
        if len(pts) < 2 or not on: continue
        kind, mk = tg.get('crossing', ''), tg.get('crossing:markings', '')
        for m, _, _ in on:
            t2 = W.ntag.get(m, {}); kind = kind or t2.get('crossing', ''); mk = mk or t2.get('crossing:markings', '')
        marked = mk not in ('', 'no') or (mk == '' and kind in ('marked', 'traffic_signals', 'zebra'))
        style = 'bars' if mk.startswith('zebra') else 'ladder' if mk.startswith('ladder') else 'lines'
        near = {}                                                                  # each road it crosses: the stretch of it round the crossing
        for _, ri, k in on:
            r = roads[ri]; near.setdefault(ri, []).extend(sub(r['p'], r['cl'], r['cl'][k] - 50, r['cl'][k] + 50))
        cl = lens(pts); inside = []; s = 0.0
        while s <= cl[-1]:
            q = at(pts, cl, s)[0]
            if any(laid_in(q, p, roads[ri], 0.1) for ri, p in near.items()): inside.append(s)
            s += 0.25
        if not inside or inside[-1] - inside[0] < 2.0: continue
        # (one line drawn right round a crossing, over arm after arm — S Western Avenue at Francisco Street, with an unmarked slip lane first: all of it was taken for that one, and a
        # signal stood with no crosswalk. Where it turns so, each stretch of it on a roadway is a crosswalk of its own, marked as the point on it says)
        runs_ = [[inside[0], inside[0]]]
        for s in inside[1:]:
            if s - runs_[-1][1] > 0.6: runs_.append([s, s])
            else: runs_[-1][1] = s
        def bend_(q): h_ = [math.atan2(v[1] - u[1], v[0] - u[0]) for u, v in zip(q, q[1:]) if math.dist(u, v) > 0.5]; return sum(abs((b_ - a_ + math.pi) % (2 * math.pi) - math.pi) for a_, b_ in zip(h_, h_[1:]))
        own_ = [(sub(pts, cl, a_, b_), [(m, ri, k) for m, ri, k in on if a_ - 1.0 <= cl[nd.index(m)] <= b_ + 1.0]) for a_, b_ in runs_ if b_ - a_ >= 2.0] if len(runs_) > 1 and bend_(sub(pts, cl, inside[0], inside[-1])) > math.radians(75) else []
        if len([q for q in own_ if q[1]]) > 1:
            audit['crosswalks the map draws in one line round a crossing, taken apart'] += 1
            for line, on_ in own_:
                if not on_: continue
                tmp_ = []
                kd_ = [W.ntag.get(m, {}).get('crossing', '') for m, _, _ in on_]; mk_ = next((v for v in [tg.get('crossing:markings', '')] + [W.ntag.get(m, {}).get('crossing:markings', '') for m, _, _ in on_] if v), ''); took = False
                marked = mk_ not in ('', 'no') or (mk_ == '' and any(v in ('marked', 'traffic_signals', 'zebra') for v in ([tg['crossing']] if tg.get('crossing') else kd_)))
                for m, ri, k in on_:
                    b = near_junction(ri, k, 45) if m not in jnode else None; l = legat.get((ri, b[2], 1 if k > b[2] else -1)) if b else None
                    if l is None: continue
                    far = max([((q[0] - l['P'][0]) * l['d'][0] + (q[1] - l['P'][1]) * l['d'][1]) for q in line if line_dist(q, near[ri]) <= roads[ri]['hw'] + 0.3] or [b[0]])
                    l['xw'].append((max(far, b[0]), marked)); l['j']['mapped'] = True; took = True; tmp_.append((l, len(l['xw']) - 1))
                if took and marked: xleg[len(xings)] = tmp_; xings.append((line, 'bars' if mk_.startswith('zebra') else 'ladder' if mk_.startswith('ladder') else 'lines')); audit['crosswalks the map has'] += 1
            continue
        line = sub(pts, cl, inside[0], inside[-1]); took = False; tmp_ = []
        for m, ri, k in on:
            if m in jnode: continue
            b = near_junction(ri, k, 45)
            if not b: roads[ri]['mid'].append((roads[ri]['cl'][k], marked)); took = True; continue
            l = legat.get((ri, b[2], 1 if k > b[2] else -1))
            if l is None: continue                                                 # (inside the crossing itself)
            # how far out along the arm the crosswalk reaches, where it lies on this roadway
            far = max([((q[0] - l['P'][0]) * l['d'][0] + (q[1] - l['P'][1]) * l['d'][1]) for q in line if line_dist(q, near[ri]) <= roads[ri]['hw'] + 0.3] or [b[0]])
            l['xw'].append((max(far, b[0]), marked)); l['j']['mapped'] = True; took = True; tmp_.append((l, len(l['xw']) - 1))
        if took and marked: xleg[len(xings)] = tmp_; xings.append((line, style)); audit['crosswalks the map has'] += 1

    # ── … and those a place knows of that the map has not: each across the street it crosses, a pad at either kerb ──
    for a, b in crosswalks:
        for ri, r in enumerate(roads):
            if r['bridge']: continue
            for i, (u, v) in enumerate(zip(r['p'], r['p'][1:])):
                den = cross2((v[0] - u[0], v[1] - u[1]), (b[0] - a[0], b[1] - a[1]))
                if abs(den) < 1e-9: continue
                t = cross2((a[0] - u[0], a[1] - u[1]), (b[0] - a[0], b[1] - a[1])) / den; q = cross2((a[0] - u[0], a[1] - u[1]), (v[0] - u[0], v[1] - u[1])) / den
                if not (0 <= t <= 1 and 0 <= q <= 1): continue
                d = r['cl'][i] + (r['cl'][i + 1] - r['cl'][i]) * t; (x, z), n = frame(r, d); hl, hr = hws(r, d, -1), hws(r, d, 1)
                r['mid'].append((d, True)); xings.append(([(x - n[0] * (hl - GUT), z - n[1] * (hl - GUT)), (x + n[0] * (hr - GUT), z + n[1] * (hr - GUT))], 'lines')); audit['crosswalks a place knows'] += 1
                for sd in (-1, 1):
                    if side_of(r, sd)[0] and side_of(r, sd)[1] >= 1.2: figures.append((PAD, x + n[0] * sd * (hws(r, d, sd) + 0.62), z + n[1] * sd * (hws(r, d, sd) + 0.62), math.degrees(math.atan2(n[1] * sd, n[0] * sd)))); fsrc.append(ri)

    def arriving(r, sgn):
        """the lanes whose traffic comes to the crossing along the arm that leaves it sgn-wards: (their indices, the
        offsets of the stretch of road they take up, with the middle lane where there is one)"""
        P, e = r['prof'], lane_edges(r); own = 'b' if sgn > 0 else 'f'
        if r['oneway']: own = 'f'
        kerb = 'pqs' if r['oneway'] else 'qs' if own == 'b' else 'ps'                # (the strip where cars park on that traffic's side, a shoulder: the line reaches the kerb across it)
        idx = [i for i in range(len(P)) if P[i][0] in (own, 'x')]; span = [i for i in range(len(P)) if P[i][0] in (own, 'x', 'c') or P[i][0] in kerb]
        if not span: return [], (0.0, 0.0)
        lo, hi = e[span[0]], e[span[-1] + 1]
        if P[span[0]][0] != 'c' and span[0] == 0: lo = -r['hw'] + GUT
        if P[span[-1]][0] != 'c' and span[-1] == len(P) - 1: hi = r['hw'] - GUT
        if P[0][0] == 'x': lo, hi = (0.0, r['hw'] - GUT) if sgn < 0 else (-r['hw'] + GUT, 0.0)
        return idx, (lo, hi)
    def on_way(r, s, off):
        (x, z), i = at(r['p'], r['cl'], s); f = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); rn = right(f); off += r.get('sh', 0.0)   # (off: from the middle of its lanes)
        return (x + rn[0] * off, z + rn[1] * off), f

    # ── what each arm asks of the lines on it: where they stop for the crossing, where its traffic stops ──
    def crossable(l): return side_of(l['r'], 1)[0] or side_of(l['r'], -1)[0]
    for j in junctions:
        if not j['signal'] or j['mapped']: continue
        there = []
        for l in sorted(j['legs'], key=lambda l: l['pairR'] is not None):          # a signal the map has no crosswalks for: one on every arm (a single street's first)
            if l['pairL'] is not None or l.get('inside') or not crossable(l): continue
            other = l['pairR'] or l; x = max(l['cut'], other['cut']) + XW / 2 + 0.3; a, b = bedge(l, -1, x, -GUT), bedge(other, 1, x, -GUT)
            l['synth'] = other['synth'] = x
            # (A3e: where no street crosses — a ramp comes in at a signal, a kerb on neither side of its mouth — both arms begin at the crossing's own point and their crosswalks
            # lay on one another, askew: Imperial Highway at the ramp from I-105, (2641, -890). One there, then: which of the two is not known)
            if any(math.hypot(a[0] + (b[0] - a[0]) * t - c[0] - (d[0] - c[0]) * u, a[1] + (b[1] - a[1]) * t - c[1] - (d[1] - c[1]) * u) < XW + 0.5 for c, d in there for t in (0.1, 0.5, 0.9) for u in [min(1.0, max(0.0, ((a[0] + (b[0] - a[0]) * t - c[0]) * (d[0] - c[0]) + (a[1] + (b[1] - a[1]) * t - c[1]) * (d[1] - c[1])) / max(1e-9, (d[0] - c[0]) ** 2 + (d[1] - c[1]) ** 2)))]):
                audit['crosswalks by the rule: a second one over the first, left out'] += 1; gave_up('a second crosswalk over the first', ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)); continue
            there.append((a, b)); xleg[len(xings)] = [(q, None) for q in ([l] if other is l else [l, other])]; xings.append(([a, b], 'lines')); audit['crosswalks by the rule'] += 1
    # ── … as they are painted (w43: stops.py): each beside his drives where the aerial picture has it, as wide and as askew as it is there, lines or bars, white or yellow ──
    for j in junctions:
        for l in j['legs']: l['x0'] = max((d for d, mk in l['xw'] if mk), default=l.get('synth'))
    mid_ = lambda q: ((q[0][0] + q[-1][0]) / 2, (q[0][1] + q[-1][1]) / 2)
    byeye = [dict(at=q['at'], way='bars' if q.get('style') in ('bars', 'ladder') else 'lines', line=q['line'], wide=q['wide'], yellow=q.get('colour') == 'yellow', eye=True) for q in PAINT_ROWS if q.get('crosswalk') and q.get('line')]   # (a `paint` row that says where one lies, too, comes before what was read by a rule)
    for q in byeye + list(CROSS_READ.get('cross', ())):
        c = min(((math.dist(mid_(line), q['at']), k) for k, (line, _) in enumerate(xings) if k not in xseen), default=None)
        if c is None or c[0] > (9.0 if q.get('eye') else 2.5): audit['crosswalks read, none laid there'] += 1; continue
        k = c[1]; line = xings[k][0]
        if q['way'] != 'none' and not q.get('eye'):                                # (across a ramp's or a side street's mouth: what was found must not be the lines of the street it opens on)
            own_ = {l['r']['name'] for l, _ in xleg.get(k, ())}; m_ = mid_(q['line']); on_o = lambda p: any(r_['name'] and r_['name'] not in own_ and not r_['bridge'] and abs(p[0] - r_['p'][0][0]) < 900 and line_dist(p, r_['p']) < r_['hw'] - 1.0 for r_ in roads)
            if on_o(m_) and not on_o(mid_(line)): audit['crosswalks read on another street, left where they were'] += 1; continue
        xseen[k] = q
        if q['way'] == 'none':
            for l, i in xleg.get(k, ()):
                if i is None: l['synth'] = None
                else: l['xw'][i] = (l['xw'][i][0], False)
            audit['crosswalks not painted, as read'] += 1; continue
        new = [tuple(p) for p in q['line']]; xwide[k] = q['wide']; xshift[k] = math.dist(mid_(line), mid_(new)); f0, f1 = unit(line[-1][0] - line[0][0], line[-1][1] - line[0][1]), unit(new[-1][0] - new[0][0], new[-1][1] - new[0][1])
        for l, i in xleg.get(k, ()):                                               # (how far out along each arm its outer edge lies now; what follows reckons with XW / 2 from the middle on)
            r_ = l['r']; n_ = right(l['d']); mine = [p for p in densed(new, 1.0) if abs((p[0] - l['P'][0]) * n_[0] + (p[1] - l['P'][1]) * n_[1]) <= r_['hw'] + abs(r_.get('sh', 0.0)) + 0.3] or new
            was = [p for p in densed(line, 1.0) if abs((p[0] - l['P'][0]) * n_[0] + (p[1] - l['P'][1]) * n_[1]) <= r_['hw'] + abs(r_.get('sh', 0.0)) + 0.3] or line
            on_ = lambda P_: max((p[0] - l['P'][0]) * l['d'][0] + (p[1] - l['P'][1]) * l['d'][1] for p in P_)
            d_ = on_(mine) - on_(was) + (q['wide'] - XW) / 2
            if i is None: l['synth'] = max(0.5, l['synth'] + d_)
            else: l['xw'][i] = (max(0.5, l['xw'][i][0] + d_), True)
        XWIDE[new[0]] = q['wide']; xings[k] = (new, 'bars' if q['way'] == 'bars' else 'lines'); audit['crosswalks laid as they are painted'] += 1
    for k, L_ in xleg.items():                                                     # (w43: which kind the outermost one on each arm is)
        if (xseen.get(k) or {}).get('way') == 'none': continue
        for l, i in L_:
            if i is None or l['xw'][i][0] >= max(d for d, mk in l['xw'] if mk) - 1e-6: l['xst'] = xings[k][1]
    for j in junctions:
        for l in j['legs']:
            m = l['cut']; ctl = 'signal' if j['signal'] else 'stop' if l['stop'] is not None else None
            if max(m, l.get('pave') or 0.0) <= 1.0 and l['r']['cls'] != 'motorway' and not (l['r']['cls'].endswith('_link') and l['r']['oneway']):      # (an arm with no kerb on either side: its lines ran on into the middle of the street it crosses)
                m = max(m, off_arm(l, lambda n: [roads[q] for q, _ in use[n] if roads[q]['cls'] != 'motorway' and not roads[q]['cls'].endswith('_link')])); audit['arms with no kerb whose lines end clear of the street they cross'] += m > 1.0
            x = max((d for d, mk in l['xw'] if mk), default=l.get('synth'))
            l['lineD'] = m if x is None else max(m, x + XW / 2 + 0.2); l['lineA'] = l['lineD']
            if l['arrives'] and ctl and not l['r']['cls'].endswith('_link') and l['r']['cls'] != 'motorway':
                l['stopd'] = max(m + 0.6, x + XW / 2 + 1.2) if x is not None else max(m + 0.6, min(l['stop'] or 0.0, m + 8.0))
                if CROSS_READ and x is not None and ctl == 'signal' and l.get('xst'):     # (w43: as they are painted at the 122 signals where it can be told, stops.py: before bars a limit line, its middle 1.6 m from them, at 52 of 58; before two lines none, at 58 of 64: one stops at the first of the two)
                    two_ = l['xst'] == 'lines'; l['stopd'] = max(m + 0.6, x + XW / 2 + (0.4 if two_ else 1.6)); l['unpainted'] = two_
                r_ = l['r']; (bx_, bz_), _ = at(r_['p'], r_['cl'], r_['cl'][l['k']] + l['sgn'] * l['stopd'])
                for q in PAINT_ROWS:                                                # (run 4, sides) a row that places this arm's limit line where it was SEEN (its middle within 8 m of the rule's)
                    if q.get('stop') and q['street'] == r_['name'] and math.hypot(q['stop'][0] - bx_, q['stop'][1] - bz_) < q.get('within', 8.0):
                        sr, _ = proj_span(r_, q['stop'], q['stop']); l['stopd'] = max(m + 0.3, (sr - r_['cl'][l['k']]) * l['sgn']); l['stop_row'] = q; audit['limit lines a row places'] += 1; break
                else:                                                               # (w43: … and where the aerial picture shows it, askew where it is, or shows that there is none: stops.py, by where the rule alone had set it)
                    x0_ = l['x0']; s0_ = max(m + 0.6, x0_ + XW / 2 + 1.2) if x0_ is not None else max(m + 0.6, min(l['stop'] or 0.0, m + 8.0)); idx_, (lo_, hi_) = arriving(r_, l['sgn']); om_ = (lo_ + hi_) / 2; sk_ = r_['cl'][l['k']]
                    arm_ = lambda d_, off_: (lambda q_: on_way(q_[0], max(0.0, min(q_[0]['cl'][-1], q_[1])), off_ * q_[2])[0])(road_at(r_, sk_ + l['sgn'] * d_, 1))      # (so far out along the arm, over the end of its own way where that is short)
                    b_ = arm_(s0_, om_) if hi_ - lo_ >= 1.0 else None
                    q = min((q for q in CROSS_READ.get('stops', ()) if q['name'] == r_['name'] and math.dist(q['at'], b_) < 2.5), key=lambda q: math.dist(q['at'], b_), default=None) if b_ and CROSS_READ else None
                    if q is None and CROSS_READ and x is None and l['stopd'] - m < 0.65:       # (w43: neither crosswalk nor the map's own stop: at the 88 stops and 47 signals of that kind that can be told it lies 2 m and 2.5 m nearer the crossing than where the kerb begins to turn: half of them within 1.5 m of that)
                        l['stopd'] = max(1.0, m - (2.0 if ctl == 'stop' else 2.5)); audit['limit lines by the rule, where the kerb turns'] += 1
                    if q:
                        E_, A_ = [], [arm_(float(d_), 0.0) for d_ in range(0, int(max(s0_, m)) + 26)]
                        bars_ = bool(q.get('untold') and q.get('before') == 'bars')      # (not to be seen, but bars lie behind: a line there, along them, as at the others)
                        for p in q.get('line') or q.get('edge') or ():
                            bd_ = min(((*seg_dist(p, u_, v_), i_) for i_, (u_, v_) in enumerate(zip(A_, A_[1:])) if u_ != v_), key=lambda t_: t_[0]); u_, v_ = A_[bd_[2]], A_[bd_[2] + 1]; f_ = unit(v_[0] - u_[0], v_[1] - u_[1]); n_ = right(f_)
                            E_.append((bd_[2] + bd_[1], ((p[0] - u_[0]) * n_[0] + (p[1] - u_[1]) * n_[1]) * l['sgn']))
                        if len(E_) == 2 and abs(E_[1][1] - E_[0][1]) > 1.0:
                            k_ = (E_[1][0] - E_[0][0]) / (E_[1][1] - E_[0][1]); back_ = E_[0][0] + k_ * (om_ - E_[0][1]) + (0.0 if q.get('line') else 1.6 if bars_ else 0.4)
                            if back_ > max(1.0, m - 22.0):                        # (nearer than where the arm's kerbs end, too: where streets meet askew the line lies in the crossing's own paving)
                                l['stopd'] = back_; l['slant'] = k_; l['unpainted'] = not (q.get('line') or bars_); audit['limit lines as they are painted' if q.get('line') else 'limit lines along the bars behind them (they themselves not to be told)' if bars_ else 'no limit line, the crosswalk behind it two lines (not to be told)' if q.get('untold') else 'limit lines not painted, as read: one stops before the crosswalk'] += 1
                            else: audit['limit lines read inside the crossing, left to the rule'] += 1
                l['lineA'] = l['stopd']; l['ctl'] = ctl

    for j in junctions:
        for l in j['legs']:
            r = l['r']; end = 1 if l['sgn'] > 0 else 0; rem = (r['cl'][-1] - r['cl'][l['k']]) if l['sgn'] > 0 else r['cl'][l['k']]
            spill_on(r, end, l['kendR'] - rem, l['sgn'], 'kerb'); spill_on(r, end, l['kendL'] - rem, -l['sgn'], 'kerb')
            spill_on(r, end, (l['lineA'] if r['oneway'] and l['arrives'] and l['stopd'] is not None else max(l['lineA'], l['lineD'])) - rem, 0, 'lines')      # (w43: a roadway that only comes to the crossing: its lines run on to its limit line)
    audit['crossings reaching on into the next way'] = sum(len(v) for v in spill.values())

    # ── the paving where roads meet, the round corners, the corners of the walks ──
    for j in junctions:
        L = [l for l in j['legs'] if not l.get('inside')]; n = len(L); out = []
        blind = not j['across'] and any(l['pairR'] is not None for l in L)      # (two streets facing each other across a divided road's middle, no way across it)
        fills = [[bedge(l, -1, 0.0), bedge(l, -1, max(l['pave'], 0.5)), bedge(l, 1, max(l['pave'], 0.5)), bedge(l, 1, 0.0)] for l in L]   # (what is road there, piece by piece: each arm's roadway …)
        for i, A in enumerate(L):
            B = L[(i + 1) % n]; kind = A['next'][0]
            if A['pairL'] is None: out.append(bedge(A, -1, A['pave']))            # (between the two roadways of a divided road the outline runs straight across)
            if A['pairR'] is None: out.append(bedge(A, 1, A['pave']))
            if kind == 'median' and blind: continue                                 # (… there the middle is not paved: the median runs on between them)
            if kind == 'median':
                # across a divided road's middle the crossing is paved only as far as the median's nose: the crosswalk's
                # far line and half a metre (the limit line, or where the lines stop, where it has none); a V the map
                # draws is road all the way out
                if A.get('vee', 0.0) > 0: m = max(A['pave'], B['pave'])
                else:
                    def nose(l):
                        x = max((d for d, mk in l['xw'] if mk), default=l.get('synth'))
                        return x + XW / 2 + 0.5 if x is not None else (l['stopd'] + 0.5 if l['stopd'] is not None else l['cut'] + 0.5)
                    m = min(max(A['pave'], B['pave']), max(nose(A), nose(B)))
                    out.extend([bedge(A, 1, A['pave']), bedge(A, 1, m), bedge(B, -1, m), bedge(B, -1, B['pave'])])
                fills.append([bedge(A, 1, 0.0), bedge(A, 1, m), bedge(B, -1, m), bedge(B, -1, 0.0)]); continue   # (… the room between a divided road's roadways …)
            if kind == 'merge':                                                     # a divided road becoming one road: the outer kerb straight on, from where the V begins to the other street's kerb, and its walk with it
                pa, pb = bedge(A, 1, A['kendR']), bedge(B, -1, B['kendL']); out.extend([pa, pb])
                MERGES.append((pa, pb, tuple(j['nodes']), (A['ri'], B['ri'])))
                ra, _, sa = road_at(A['r'], A['r']['cl'][A['k']] + A['sgn'] * A['kendR'], A['sgn']); rb, _, sb = road_at(B['r'], B['r']['cl'][B['k']] + B['sgn'] * B['kendL'], -B['sgn'])
                (kA, wA), (kB, wB) = side_of(ra, sa), side_of(rb, sb)
                if kA or kB:
                    corners.append(([pa, pb], [bedge(B, -1, B['kendL'], wB if kB else KERBW), bedge(A, 1, A['kendR'], wA if kA else KERBW)])); csrc.append((A['ri'], j['ctl'])); audit['divided roads becoming one, the kerb straight on'] += 1
                continue
            if kind == 'straight': out.append(bedge(A, 1, 0.0)); out.append(bedge(B, -1, 0.0)); continue
            c = A['next'][1]; O, R = c['O'], c['R']; a0 = math.atan2(c['TA'][1] - O[1], c['TA'][0] - O[0]); a1 = math.atan2(c['TB'][1] - O[1], c['TB'][0] - O[0])
            da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi; steps = max(3, math.ceil(abs(da) * R / 1.2))
            near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) <= 1.2     # (a kerb's end that near the arc's is the arc's end: no jog of a hand's breadth)
            def between(p0, mid, p1):                                              # p0, the points of mid, p1 — without those of mid's ends that p0 and p1 already are
                return [p0] + mid[(1 if near(p0, mid[0]) else 0):(len(mid) - 1 if near(p1, mid[-1]) else len(mid))] + [p1]
            # the kerb: from where the one street's kerb ends, round the arc, to where the next one's begins
            pa, pb = bedge(A, 1, A['kendR']), bedge(B, -1, B['kendL'])
            def bez(p0, t0, p3, t3, n=12):
                k = 0.4 * math.hypot(p3[0] - p0[0], p3[1] - p0[1]); p1 = (p0[0] - t0[0] * k, p0[1] - t0[1] * k); p2 = (p3[0] - t3[0] * k, p3[1] - t3[1] * k)
                return [tuple(((1 - u) ** 3) * p0[i] + 3 * ((1 - u) ** 2) * u * p1[i] + 3 * (1 - u) * u * u * p2[i] + (u ** 3) * p3[i] for i in (0, 1)) for u in (q / n for q in range(n + 1))]
            kerb = between(pa, [(O[0] + R * math.cos(a0 + da * k / steps), O[1] + R * math.sin(a0 + da * k / steps)) for k in range(steps + 1)], pb)
            if c.get('bent'): kerb = bez(pa, along(A, A['kendR'])[1], pb, along(B, B['kendL'])[1])   # (an arm that bends: the arc fitted to its line would miss its kerb — the corner, and the crossing's outline and paving with it, is the smooth curve from kerb to kerb)
            k_at = len(out); k_n = len(kerb); out.extend(kerb); fills.append(kerb + [bedge(B, -1, 0.0), bedge(A, 1, 0.0)]); f_at = len(fills) - 1   # (… and what lies behind each round corner's kerb, back to the two arms' edges)
            ra, _, sa = road_at(A['r'], A['r']['cl'][A['k']] + A['sgn'] * A['kendR'], A['sgn']); rb, _, sb = road_at(B['r'], B['r']['cl'][B['k']] + B['sgn'] * B['kendL'], -B['sgn'])
            kA, wA = side_of(ra, sa); kB, wB = side_of(rb, sb)                      # (the walk of the way where the corner meets the kerb)
            if not (kA or kB): continue
            wA = wA if kA else KERBW; wB = wB if kB else KERBW
            # The walk's corner: behind the kerb's arc the walk keeps its width round the corner — from the one street's
            # width to the other's. (Where the corner is tighter than the walk is wide, the two back edges run on till
            # they meet.)
            ba, bb = bedge(A, 1, A['kendR'], wA), bedge(B, -1, B['kendL'], wB)
            if R >= max(wA, wB) + 0.4:
                m = max(2, math.ceil(abs(da) * (R - min(wA, wB)) / 1.5))
                mid = [(O[0] + (R - wB + (wB - wA) * k / m) * math.cos(a1 - da * k / m), O[1] + (R - wB + (wB - wA) * k / m) * math.sin(a1 - da * k / m)) for k in range(m + 1)]
            else:
                A0b = (c['A0'][0] + c['rnA'][0] * wA, c['A0'][1] + c['rnA'][1] * wA); B0b = (c['B0'][0] - c['rnB'][0] * wB, c['B0'][1] - c['rnB'][1] * wB)
                sq = cross2((B0b[0] - A0b[0], B0b[1] - A0b[1]), B['cd']) / c['cr']; Q = (A0b[0] + A['cd'][0] * sq, A0b[1] + A['cd'][1] * sq)
                if math.hypot(Q[0] - O[0], Q[1] - O[1]) > R + 12: Q = ((ba[0] + bb[0]) / 2, (ba[1] + bb[1]) / 2)
                mid = [(c['TB'][0] - c['rnB'][0] * wB, c['TB'][1] - c['rnB'][1] * wB), Q, (c['TA'][0] + c['rnA'][0] * wA, c['TA'][1] + c['rnA'][1] * wA)]
            back = between(bb, mid, ba)
            if c.get('bent'):
                tA, tB = along(A, A['kendR'])[1], along(B, B['kendL'])[1]
                kerb, back = bez(pa, tA, pb, tB), list(reversed(bez(ba, tA, bb, tB))); audit['corners joined to the kerbs where they really end'] += 1
                if not simple(kerb + back):
                    # (two arms so near one way that the smooth curve between their kerbs turns back on itself — Lomax Ln
                    # into Ripley Ave at 20°: the two kerbs run on to the point where they meet, as at a gore)
                    def meet(p, t, q, u):
                        cr_ = cross2(t, u)
                        if abs(cr_) < 1e-6: return None
                        k_ = cross2((q[0] - p[0], q[1] - p[1]), u) / cr_
                        return (p[0] + t[0] * k_, p[1] + t[1] * k_) if k_ < 0 and abs(k_) < 40 else None   # (ahead of each kerb's end: tA, tB point back along the arms)
                    X, Xb = meet(pa, tA, pb, tB), meet(ba, tA, bb, tB)
                    if X and Xb and simple([pa, X, pb] + [bb, Xb, ba]):
                        kerb, back = [pa, X, pb], [bb, Xb, ba]; out[k_at:k_at + k_n] = kerb; fills[f_at] = kerb + [bedge(B, -1, 0.0), bedge(A, 1, 0.0)]
                        audit['corners left pointed (the smooth curve would turn back on itself)'] += 1; gave_up('pointed: no room for a curve', O)
            elif abs(wA - wB) < 0.05 and len(kerb) >= 2:
                # where both walks are one width, the walk's back edge is the kerb's own offset at that width: it follows the
                # kerb round the corner, the straight bits at its ends too, with no ears — and on an acute corner the
                # offset's loop falls away, so the walk's back is round there and not a spike
                kl = LineString(kerb); mid_k = kl.interpolate(0.5, normalized=True); d_ = (kerb[-1][0] - kerb[0][0], kerb[-1][1] - kerb[0][1])
                sgn_ = 1.0 if cross2(d_, (O[0] - mid_k.x, O[1] - mid_k.y)) > 0 else -1.0
                oc = kl.offset_curve(sgn_ * wA, quad_segs=6, join_style='round')
                if oc.geom_type == 'MultiLineString': oc = max(oc.geoms, key=lambda g: g.length)
                pts_ = list(oc.coords) if not oc.is_empty else []
                if len(pts_) >= 2:
                    if math.hypot(pts_[0][0] - kerb[0][0], pts_[0][1] - kerb[0][1]) > math.hypot(pts_[-1][0] - kerb[0][0], pts_[-1][1] - kerb[0][1]): pts_ = pts_[::-1]
                    cand = [tuple(p) for p in reversed(pts_)]
                    if simple(kerb + cand): back = cand; audit['corners whose walk follows the kerb at its width'] += 1
            if not simple(kerb + back):
                # (the arc fitted to the lines the arms suppose does not meet the kerbs where they really end — a street that
                # bends, or narrows, by its crossing: then the corner is the smooth curve from the one kerb's end to the
                # other's, leaving each along its kerb, and the walk's back likewise from the one back edge to the other)
                tA, tB = along(A, A['kendR'])[1], along(B, B['kendL'])[1]
                k2 = bez(pa, tA, pb, tB); b2 = list(reversed(bez(ba, tA, bb, tB)))
                if simple(k2 + b2):
                    kerb, back = k2, b2; audit['corners joined to the kerbs where they really end'] += 1
            if not simple(kerb + back): back = [bb, ba]; audit['corners cut straight behind'] += 1; gave_up('cut straight', O)
            if not simple(kerb + back):
                # (two kerbs whose ends all but meet, no room for a curve between them: closed straight; and a corner of a crossing that lies on another street's roadway — a frontage road's, within
                #  the boulevard beside it — is no corner anybody could see: none is laid)
                m_ = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
                if math.hypot(pa[0] - pb[0], pa[1] - pb[1]) < 1.5:
                    q_ = next((q for q in ([pa, pb, bb, ba], [pa, pb, ba, bb]) if simple(q)), None)
                    if q_: kerb, back = q_[:2], q_[2:]; audit['corners whose two kerbs all but meet, closed straight'] += 1
                elif any(q is not A['r'] and q is not B['r'] and q['layer'] == A['r']['layer'] and line_dist(m_, q['p']) < q['hw'] - 0.25 for q in roads):
                    audit["corners that lie on another street's roadway, not laid"] += 1; continue
            if not simple(kerb + back):
                # (two arms so near one way that their walks lie over one another before the kerbs do — Torrance Boulevard and Van Ness Avenue, at 40°: the kerb runs straight from the one's end to the
                #  other's, and the walk behind it to the one point that lies furthest in)
                q_ = max((ba, bb), key=lambda q: abs(cross2((pb[0] - pa[0], pb[1] - pa[1]), (q[0] - pa[0], q[1] - pa[1]))))
                if simple([pa, pb, q_]):
                    kerb, back = [pa, pb], [q_]; out[k_at:k_at + k_n] = kerb; fills[f_at] = kerb + [bedge(B, -1, 0.0), bedge(A, 1, 0.0)]; c['bent'] = True
                    audit['corners whose two walks lie over one another, closed by one point'] += 1; gave_up('closed by one point', O)
            if not simple(kerb + back): audit['corners whose outline crosses itself'] += 1; gave_up('crosses itself', O)
            corners.append((kerb, back)); csrc.append((A['ri'], j['ctl'])); audit['corners'] += 1
            if wA >= 1.2 and wB >= 1.2 and R >= 3.0 and not c.get('bent'):                                # where the kerb is cut down for wheels: a yellow pad
                am = a0 + da / 2; figures.append((PAD, O[0] + (R - 0.62) * math.cos(am), O[1] + (R - 0.62) * math.sin(am), math.degrees(am))); fsrc.append(A['ri']); audit['pads'] += 1
        if not any(l['next'][0] in ('corner', 'merge') for l in L): continue        # nothing to fill: the roads' own strips cover it
        clean = []                                                                 # (to the decimetre, as the tiles keep it: no point twice)
        for q in out:
            if not clean or math.hypot(q[0] - clean[-1][0], q[1] - clean[-1][1]) > 0.15: clean.append(q)
        while len(clean) > 1 and math.hypot(clean[0][0] - clean[-1][0], clean[0][1] - clean[-1][1]) <= 0.15: clean.pop()
        if len(clean) < 3: continue
        j['raw'] = list(clean)
        twice = any(math.hypot(a[0] - b[0], a[1] - b[1]) <= 0.15 for i, a in enumerate(clean) for b in clean[i + 1:])       # (an outline that goes out along a line and back)
        box = all(l['r']['esa'] for l in L)
        if blind:                                                                  # what is paved is each street's own piece of the crossing, the room behind its corners
            U = shapely.union_all([p for q in fills for p in valid(q)])
            parts = [h for p in polys_of(U) for h in no_holes(orient(p.simplify(0.02), 1.0)) if h.area > 0.05]
            for h in parts: polys.append((STREET_BOX if box else STREET, list(h.exterior.coords)[:-1])); psrc.append(('j', j['ctl'], L[0]['r']['layer']))
            j['outline'] = [q for h in parts for q in list(h.exterior.coords)[:-1]]; audit['crossings of streets facing across a middle, paved each on its own'] += 1
            continue
        if twice or not simple(clean):
            # an outline that crosses itself (a tangle of ramps and roadways, skew arms): what is paved is what is road —
            # each arm's roadway up to where they meet, the room behind each round corner, the room between a divided
            # road's roadways — and not the hull of it all, which paved the lawns between the arms
            U = shapely.union_all([p for q in fills for p in valid(q)])
            parts = [h for p in polys_of(U) for h in no_holes(orient(p.simplify(0.02), 1.0)) if h.area > 0.05]
            if not parts: continue
            for h in parts: polys.append((STREET_BOX if box else STREET, list(h.exterior.coords)[:-1])); psrc.append(('j', j['ctl'], L[0]['r']['layer']))
            j['outline'] = [q for h in parts for q in list(h.exterior.coords)[:-1]]; audit['crossings paved as the union of their roadways'] += 1; gave_up('paved by union', clean[0])
            continue
        polys.append((STREET_BOX if box else STREET, clean)); psrc.append(('j', j['ctl'], L[0]['r']['layer'])); j['outline'] = clean

    # ── signal masts and stop signs, the limit lines, the word STOP ──
    LIMS, LIML = [], []
    for j in junctions:
        for l in j['legs']:
            if l['stopd'] is None: continue
            r = l['r']; s = r['cl'][l['k']] + l['sgn'] * l['stopd']; idx, (lo, hi) = arriving(r, l['sgn'])
            if hi - lo < 1.0: continue
            srow = l.get('stop_row') or {}
            if srow.get('lanes') == 'inner' and idx:                               # (run 4: the line across its traffic's lane only — the parking strip by the kerb left open, as seen)
                e_ = lane_edges(r); lo, hi = min(e_[i] for i in idx), max(e_[i + 1] for i in idx)
            def put(s_, off):                                                       # (past the arm's own way's end — a short way at the crossing: on the way the street goes on as — Phelan Ln at Artesia Blvd)
                r2, s2, sd2 = road_at(r, s_, 1); return on_way(r2, max(0.0, min(r2['cl'][-1], s2)), off * sd2)[0], r2['ri']
            k_ = l.get('slant', 0.0) * l['sgn'] * (hi - lo) / 2; (p0, _), (p1, _) = put(s - k_, lo), put(s + k_, hi); LIMS.append((p0, p1, l['d'], r['ri'], abs(l.get('slant', 0.0)) > 0.03, not l.get('unpainted') and not srow.get('painted'))); LIML.append(l)
            if srow.get('painted'): marks.extend((WHT, 30, [tuple(v) for v in seg]) for seg in srow['painted']); audit['limit lines painted piece by piece, as a row says'] += 1
            elif not l.get('unpainted'): marks.append((WHT, 30, [p0, p1])); audit['limit lines'] += 1
            if DUMP is not None: DUMP['stops'].append(dict(at=[[round(v, 2) for v in p0], [round(v, 2) for v in p1]], back=[round(v, 4) for v in l['d']], xk=sorted({k for k, L_ in xleg.items() for q_, _ in L_ if q_ is l}), way=r['id'], name=r['name'], ctl=l['ctl'], stopd=round(l['stopd'], 2), cut=round(l['cut'], 2), xw=[[round(d, 2), bool(mk)] for d, mk in l['xw']], synth=l.get('synth')))
            u = (-l['cd'][0], -l['cd'][1]); rt = right(u); e = lane_edges(r)
            if l['ctl'] == 'stop':
                for i in idx:
                    mid = (e[i] + e[i + 1]) / 2
                    if r['prof'][i][0] == 'x': mid = (lo + hi) / 2
                    q, own_ = put(s + l['sgn'] * srow.get('word', 2.7), mid); figures.append((STOP, q[0], q[1], math.degrees(math.atan2(u[1], u[0])))); fsrc.append(own_); audit['STOP on the road'] += 1
                # (where the sign is looked for: the kerb on the right at its limit line — world.py places it from the drawn
                # kerb, standing.py; the point here is only where the search begins)
                q, _ = put(s, 0.0); signs.append((q[0] + rt[0] * (r['hw'] + 1.0), q[1] + rt[1] * (r['hw'] + 1.0), math.degrees(math.atan2(l['d'][1], l['d'][0])), rt, l['d']))
            else:
                # a signal's approach: its traffic's way u, its right rt, its limit line (p0, p1) and the crossing's far
                # outline point along u. world.py stands its pole behind the drawn kerb on the far side, on its right
                # (CA MUTCD 2014 4D.11, 4D.13, 4D.14: standing.py); the point here is only where the search begins
                far = max([((q[0] - l['P'][0]) * u[0] + (q[1] - l['P'][1]) * u[1]) for q in (j['outline'] or [])] or [8.0])
                px, pz = l['P'][0] + u[0] * (far + 1.3) + rt[0] * (r['hw'] + 1.4), l['P'][1] + u[1] * (far + 1.3) + rt[1] * (r['hw'] + 1.4)
                poles.append((px, pz, math.degrees(math.atan2(u[1], u[0])), r['hw'] + 0.9, 0 if abs(u[1]) >= abs(u[0]) else 1, j['sig'],
                              dict(u=u, rt=rt, line=(p0, p1), P=l['P'], far=far, ctl=j['ctl'], legs=len(j['legs']), road=r['id'], name=r['name'], cls=r['cls'], v=r.get('v'),
                                   cross=next((l2['r']['name'] for l2 in j['legs'] if l2['r']['name'] and l2['r']['name'] != r['name'] and abs(l2['d'][0] * u[0] + l2['d'][1] * u[1]) < 0.7), ''))))

    # (run 4, sides) figures and lines a row places where they were SEEN (an arrow in a lane, a lane line): on the street's
    # way nearest the row's point; the figure faces the way its traffic goes (deg, x east, z south)
    FIG_KIND = {'left arrow': A_LEFT, 'through arrow': A_THRU, 'right arrow': A_RIGHT, 'STOP': STOP, 'KEEP': KEEP, 'CLEAR': CLEAR}
    for q in PAINT_ROWS:
        if q.get('figure') or q.get('mark'):
            near_ = [(line_dist(q['at'] if q.get('figure') else q['along'][0], r_['p']) - r_['hw'], ri_) for ri_, r_ in enumerate(roads) if r_['name'] == q['street'] and len(r_['p']) > 1 and not r_['bridge']]      # (w43: the roadway it lies on, not the one whose line is nearest)
            if not near_: audit['paint rows with no way near (left out)'] += 1; continue
            ri_ = min(near_)[1]
            if q.get('figure'): figures.append((FIG_KIND[q['figure']], q['at'][0], q['at'][1], float(q['facing']))); fsrc.append(ri_ if q['figure'] not in ('KEEP', 'CLEAR') else -1); audit['figures a row places'] += 1
            else: marks.append(({'white': WHT, 'yellow': YEL, 'bars': BARS, 'yellow bars': BARS_YEL}[q['mark']], int(q.get('w', 15)), [tuple(p_) for p_ in q['along']])); audit['lines a row places m'] += round(math.hypot(q['along'][1][0] - q['along'][0][0], q['along'][1][1] - q['along'][0][1]), 1)

    # ── the crosswalks, painted ──
    # (w18, the years) a `paint` row with `crosswalk` says how a crossing was SEEN painted: its `style` (lines, ladder, bars; none: nothing is painted there) and `colour` (yellow: by a school), the crossing whose line
    # passes nearest the row's `at` (w31: within 9 m — one within 4 m was asked for, and a crosswalk that turns at a median's nose lay further off: Hawthorne and 182nd's south one stood white)
    as_seen = {}
    for q in PAINT_ROWS:
        if not q.get('crosswalk'): continue
        c = min(((line_dist(q['at'], line), k) for k, (line, _) in enumerate(xings) if k not in as_seen), default=None)
        if c and c[0] < 9.0: as_seen[c[1]] = q
    if DUMP is not None: DUMP['cross'].extend(dict(line=[[round(v, 2) for v in q] for q in line], style=style, row=(as_seen.get(k_) or {}).get('style')) for k_, (line, style) in enumerate(xings))
    XM = []                                                                        # (w43: where among the marks those of a crosswalk laid as read stand)
    for k_, (line, style) in enumerate(xings):
        q = as_seen.get(k_); rd_ = xseen.get(k_); w_ = xwide.get(k_, XW); yel = bool(q and q.get('colour') == 'yellow') if q else bool(rd_ and rd_.get('yellow'))
        if rd_ and rd_['way'] == 'none' and not q: continue
        if q: style = q.get('style', style); audit['crosswalks painted as a row says'] += 1
        if rd_: XM.append((len(marks), {'lines': 2, 'bars': 1, 'ladder': 3}.get(style, 0), min(3.0, 0.3 + 0.9 * xshift.get(k_, 0.0))))
        if style in ('lines', 'ladder'):
            for o in (-(w_ / 2 - 0.15), w_ / 2 - 0.15): marks.append((YEL if yel else WHT, 30, offset(line, o)))
        if style in ('bars', 'ladder'): marks.append((BARS_YEL if yel else BARS, int(round((w_ - (0.6 if style == 'ladder' else 0.0)) * 100)), line))

    xings = [c for k_, c in enumerate(xings) if (xseen.get(k_) or {}).get('way') != 'none']

    # ── driveways: where the walk drops and the kerb opens ──
    aprons = collections.defaultdict(list)
    def side_at(ri, k, other):
        r = roads[ri]; i = min(k, len(r['p']) - 2); f = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); rn = right(f)
        return 1 if (other[0] - r['p'][k][0]) * rn[0] + (other[1] - r['p'][k][1]) * rn[1] > 0 else -1
    def over_walk_at(r, k, sd, q, w):
        """(E) where along road r the drive q (its points from the street's own on) goes over the walk on side sd, and how wide the walk opens there: a drive that leaves its street askew — W Redondo Beach
        Boulevard runs at 20° to its plazas' lanes — crosses the walk metres from where it meets the street's line"""
        d0 = r['cl'][k]; out_ = hws(r, d0, sd) + max(side_of(r, sd)[1], WALKW) / 2; cq = lens(q); u = 0.0; f = unit(r['p'][min(k + 1, len(r['p']) - 1)][0] - r['p'][max(k - 1, 0)][0], r['p'][min(k + 1, len(r['p']) - 1)][1] - r['p'][max(k - 1, 0)][1]); n = right(f); o = r['p'][k]
        while u <= min(cq[-1], 40.0):
            x, z = at(q, cq, u)[0]; far = ((x - o[0]) * n[0] + (z - o[1]) * n[1]) * sd
            if far >= out_:
                a_, b_ = at(q, cq, max(0.0, u - 1.5))[0], at(q, cq, min(cq[-1], u + 1.5))[0]; g = unit(b_[0] - a_[0], b_[1] - a_[1]); sk = abs(g[0] * n[0] + g[1] * n[1]); d = d0 + (x - o[0]) * f[0] + (z - o[1]) * f[1]
                return (min(max(d, 0.0), r['cl'][-1]), w / max(sk, 0.6)) if abs(d - d0) < 12.0 else (d0, w)
            u += 0.25
        return d0, w
    for sv in service:
        m = len(sv['nd'])
        for e, n in enumerate(sv['nd']):
            if n not in use: continue
            arms_ = [l_['d'] for l_ in junctions[jat[n]]['legs']] if n in jat else []
            for ri, k in use[n]:
                r = roads[ri]; w = (drive_w or {}).get(sv['id'], 2 * sv['hw'] + 1.4)        # (round 9, sides: a drives row's width wins over the way's default)
                for sp_ in ([sv['p'][e:]] if e < m - 1 else []) + ([sv['p'][e::-1]] if e > 0 else []):
                    if arms_:                                                      # (E: at a crossing where a street comes in from one side only the way into a plaza is its fourth arm — Denker Avenue at Pacific Square —: the walk opens there too; not where a street's own arm lies that way)
                        g_ = at(sp_, lens(sp_), 8.0)[0]; g_ = unit(g_[0] - sp_[0][0], g_[1] - sp_[0][1])
                        if any(v[0] * g_[0] + v[1] * g_[1] > 0.77 for v in arms_): continue
                        audit['driveways that are an arm of a crossing'] += 1
                    s_ = side_at(ri, k, sp_[1]); d_, w_ = over_walk_at(r, k, s_, sp_, w); aprons[(ri, s_)].append((d_ - w_ / 2, d_ + w_ / 2)); audit['driveways'] += 1; audit['driveways let through the walk where they cross it, not where they meet the street'] += abs(d_ - r['cl'][k]) > 0.5
    for name, (x, z), w in drives:                                                 # ways in that the map does not have
        best = None
        for ri, r in enumerate(roads):
            if r['name'] != name: continue
            for i, (a, b) in enumerate(zip(r['p'], r['p'][1:])):
                dist, t = seg_dist((x, z), a, b)
                if best is None or dist < best[0]: best = (dist, ri, r['cl'][i] + (r['cl'][i + 1] - r['cl'][i]) * t, i)
        if best:
            _, ri, d, i = best; r = roads[ri]; f = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); rn = right(f); (cx, cz), _ = at(r['p'], r['cl'], d)
            aprons[(ri, 1 if (x - cx) * rn[0] + (z - cz) * rn[1] > 0 else -1)].append((d - w / 2, d + w / 2)); audit['driveways'] += 1

    # ── each road: its paving, its lines, its kerbs and walks, its median ──
    sides = {}
    def band(kind, r, d0, d1, fa, fb, more=(), flip=False):
        """a strip along road r from d0 to d1 between the offsets fa(d) and fb(d) (more: further places along it to set a
        point at; flip: listed against the road's way, so that what lay on its right lies on its left)"""
        if d1 - d0 < 0.3: return
        L = r['cl'][-1]; ds = {d0, d1} | {c for c in more if d0 < c < d1}
        for k, c in enumerate(r['cl']):
            if d0 < c < d1: ds.add(c)
        if r['hwe'][0] != r['hw'] or r['hwe'][1] != r['hw'] or any(r.get('tz', ())):
            for t in range(0, int(max(r['tap'])) + 1, 2):
                for c in (float(t), L - t):
                    if d0 < c < d1: ds.add(c)
        if r.get('xt'):
            c = max(0.0, r['xt'][0])
            while c < min(L, r['xt'][0] + r['xt'][1]):
                if d0 < c < d1: ds.add(c)
                c += 2.0
        ds = sorted(ds); pts = []
        ds = [ds[0]] + [d for d in ds[1:-1] if d - ds[0] >= 0.05 and ds[-1] - d >= 0.05] + [ds[-1]]
        ds = [d for k, d in enumerate(ds) if k in (0, len(ds) - 1) or d - ds[k - 1] >= 0.05]
        for d in ds:
            (x, z), n = frame(r, d); a, b = fa(d), fb(d); lo, hi = min(a, b), max(a, b)
            pts.append([x, z, x + n[0] * lo, z + n[1] * lo, x + n[0] * hi, z + n[1] * hi])
        # Inside a bend an edge kept far from the line comes to its corner before the line does, and a point set just
        # past the bend would lie behind it: such points are brought together (the strip's two ends stay where they are —
        # the corners and the next strip start from them)
        own = set(r['cl']); rank = [2 if k in (0, len(ds) - 1) else 1 if d in own else 0 for k, d in enumerate(ds)]     # (… and of the others, the road's own points, where the edge's corner is)
        for o in (2, 4):
            for _ in range(12):
                moved = False
                for i in range(len(pts) - 1):
                    a, b = pts[i], pts[i + 1]; tx, tz = b[0] - a[0], b[1] - a[1]
                    ex, ez = b[o] - a[o], b[o + 1] - a[o + 1]
                    if ex * tx + ez * tz >= -1e-9 and (math.hypot(ex, ez) >= 0.2 or (ex == 0 and ez == 0)): continue      # (neither behind the one before nor all but upon it)
                    q = (a[o], a[o + 1]) if rank[i] > rank[i + 1] else (b[o], b[o + 1]) if rank[i + 1] > rank[i] else ((a[o] + b[o]) / 2, (a[o + 1] + b[o + 1]) / 2)
                    a[o], a[o + 1], b[o], b[o + 1] = q[0], q[1], q[0], q[1]; moved = True
                if not moved: break
        pts = [tuple(q) for q in pts]
        if flip: pts = [(x, z, rx, rz, lx, lz) for x, z, lx, lz, rx, rz in reversed(pts)]
        def thin(a):                                                               # as rdp, on both edges at once
            if len(a) < 3: return list(a)
            p0, p1 = a[0], a[-1]; worst, wi = 0.0, 0
            for i in range(1, len(a) - 1):
                e = max(seg_dist(a[i][2:4], p0[2:4], p1[2:4])[0], seg_dist(a[i][4:6], p0[4:6], p1[4:6])[0])
                if e > worst: worst, wi = e, i
            return thin(a[:wi + 1])[:-1] + thin(a[wi:]) if worst > 0.03 else [p0, p1]
        bands.append((kind, thin(pts))); bsrc.append(r['ri'])
    # ── (round 7) a railway across a street at grade: on each approach a stop line and the RXR legend in each lane ──
    # MUTCD 2009 = CA MUTCD 2014 Part 8, read (the figures' descriptions): Figure 8B-6 — the stop line about 15 ft (4.6 m)
    # from the track's outside edge (8 ft before a gate); the RXR symbol between two transverse lines 24 in wide, 50 ft
    # apart, at least 50 ft before the stop line; Figure 8B-7 example 1 — the X 20 ft long, its lines 16 in wide, 8 ft
    # across with the R's, the R's 6 ft high, 15 ft from each transverse line to the X. The R's stroke (30 cm) and width
    # (0.6 m): from memory, not read. The track's half-width to its outside edge: 0.75 m (standard gauge 1.435 m + rail).
    RAILS = {n for n, tg in W.ntag.items() if tg.get('railway') == 'level_crossing'}
    FT = 0.3048
    def legend(r, s, sgn, off, half):
        """the X and the R's of one lane: s where the X begins (its end nearer the track), the lane's middle off, its traffic
        travelling −sgn along the road"""
        u = -sgn; H, Lx = 6 * FT, 20 * FT
        def P(a, v):                                                              # a: across, to the traffic's right; v: along, towards the track
            (q, f) = on_way(r, s - sgn * 0 + u * v, off + a * u)
            return q
        hw_ = min(half, 4 * FT)
        marks.append((WHT, 40, [P(-hw_, 0), P(hw_, Lx)])); marks.append((WHT, 40, [P(hw_, 0), P(-hw_, Lx)]))
        for c in (-0.62 * hw_ - 0.3, 0.62 * hw_ - 0.3):                           # an R each side of the X, read by the traffic as it comes
            v0 = (Lx - H) / 2; Wd = 0.6
            R_ = [(0, 0), (0, H), (0.75 * Wd, H), (Wd, 0.88 * H), (Wd, 0.62 * H), (0.75 * Wd, 0.5 * H), (0, 0.5 * H)]
            marks.append((WHT, 30, [P(c + a, v0 + v) for a, v in R_])); marks.append((WHT, 30, [P(c + 0.35 * Wd, v0 + 0.5 * H), P(c + Wd, v0)]))
        audit['RXR legends'] += 1
    for ri, r in enumerate(roads):
        if r['bridge'] or r['cls'] in NOKERB or r['cls'].endswith('_link'): continue
        for k, n in enumerate(r['nd']):
            if n not in RAILS: continue
            audit['railways across a street at grade'] += 1; WHERE.append(('railway at grade', round(r['p'][k][0], 1), round(r['p'][k][1], 1)))
            for sgn in (1, -1):                                                   # the approach on the arm that leaves the track sgn-wards
                if r['oneway'] and sgn > 0: continue                              # (a one-way street has one: its traffic comes along the way)
                idx, _ = arriving(r, sgn); e_ = lane_edges(r)
                if not idx: continue
                u_ = (lambda f_: (-sgn * f_[0], -sgn * f_[1]))(on_way(r, r['cl'][k], 0.0)[1]); seen_ = next((q for q in PAINT_ROWS if q.get('rail') and q['street'] == r['name'] and math.dist(q['rail'], r['p'][k]) < 20 and q['travel'][0] * u_[0] + q['travel'][1] * u_[1] > 0.7), None)
                if seen_:                                                          # (w43: a row that says how far before the track they lie: `halt` the limit line, `bars` the two broad lines, `x` where the X begins; on the next way where this one is short)
                    def lay(d_, wide, only=None):
                        r2, s2, sd2 = road_at(r, r['cl'][k] + sgn * d_, 1); i2, (l2, h2) = arriving(r2, sgn * sd2); s2 = max(0.0, min(r2['cl'][-1], s2))
                        if only is None: marks.append((WHT, wide, [on_way(r2, s2, l2)[0], on_way(r2, s2, h2)[0]]))
                        else:
                            e2 = lane_edges(r2)
                            for i in i2: legend(r2, s2, sgn * sd2, (e2[i] + e2[i + 1]) / 2, (e2[i + 1] - e2[i]) / 2 - 0.25)
                    lay(seen_['halt'], 30); audit['stop lines before a railway'] += 1
                    for d_ in seen_.get('bars', ()): lay(d_, 61)
                    if seen_.get('x'): lay(seen_['x'], 0, True)
                    continue
                lo, hi = e_[min(idx)], e_[max(idx) + 1]                           # (across its own lanes: the lines end at the centre line)
                if min(idx) == 0: lo = -r['hw'] + GUT
                if max(idx) == len(r['prof']) - 1: hi = r['hw'] - GUT
                d_stop = r['cl'][k] + sgn * (0.75 + 15 * FT)
                if not 0.0 <= d_stop <= r['cl'][-1]: continue
                (p0, _), (p1, _) = on_way(r, d_stop, lo), on_way(r, d_stop, hi); marks.append((WHT, 30, [p0, p1])); audit['stop lines before a railway'] += 1
                near_ = d_stop + sgn * 50 * FT; far_ = near_ + sgn * 50 * FT
                if not 0.0 <= far_ <= r['cl'][-1]: continue                       # (no room on this way for the legend)
                for d_ in (near_, far_): (p0, _), (p1, _) = on_way(r, d_, lo), on_way(r, d_, hi); marks.append((WHT, 61, [p0, p1]))
                for i in idx: legend(r, far_ - sgn * 15 * FT, sgn, (e_[i] + e_[i + 1]) / 2, (e_[i + 1] - e_[i]) / 2 - 0.25)
    # Where a street goes on as another way between crossings and its yellow lines do not meet the next way's (the next has
    # a lane more on one side: a lane to turn from begins), the lines are not broken off and begun again a lane's width to
    # the side: over EASE metres either side they run across to each other, each way's by half; and a middle lane that the
    # next way has not opens out of its double line (and closes into it) the same way. At a crossing the lines stop
    # anyway — the two approaches' centre lines do stand a lane apart there, each side's turn lane facing the other's.
    def yellows(r, end=None):
        P, e = r['prof'], lane_edges(r)
        if end is not None and r.get('yellow') and any(d == 'c' for d, _ in P):          # (w46: a row's own yellow lines about a middle lane: those that reach this end; two that have come together there are one)
            Y = sorted(l_[0][1] if end == 0 else l_[-1][1] for l_ in r['yellow'] if (l_[0][0] < 0.6 if end == 0 else l_[-1][0] > r['cl'][-1] - 0.6))
            if Y: return Y if Y[-1] - Y[0] > 0.8 else [sum(Y) / len(Y)]
        for i, (d, _) in enumerate(P):
            if d == 'c': return [e[i], e[i + 1]]
        ms = [i for i, (d, _) in enumerate(P) if d == 'm']
        if ms and not r['oneway']: return [e[ms[0]], e[ms[-1] + 1]]
        return [e[i] for i in range(1, len(P)) if P[i - 1][0] == 'b' and P[i][0] == 'f'][:1]
    for r in roads: r['ease'] = []                                                  # [(from, to along it, the end the lines come in by, how far sideways there, a middle lane's middle and half-width, metres already run, of how many)]
    def joint(r, e):
        """at its end e road r goes on, between crossings, as a way whose yellow lines do not meet its own → (its lines,
        the next way's as they lie in r's frame), else None"""
        if r['onr'][e] is None or r['nd'][0 if e == 0 else -1] in jnode or r['bridge']: return None
        o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]; ya = yellows(r, e); yb = [y if e != e2 else -y for y in yellows(o, e2)]
        return None if not ya or not yb or o['bridge'] or any(abs(a - b) < 0.12 for a in ya for b in yb) else (ya, yb)   # (w28: 0.12, not 0.3: widths as read off the picture differ by a hand's breadth from way to way, and 61 centre lines stepped by it)
    def lead(r, e, delta, c, hc):
        """the lines of road r run sideways by delta at its end e (or its middle lane closes there), easing out over EASE
        metres along the street — through the ways it goes on as, where those are shorter; of a way whose other end has
        lines of its own to lead, it has half"""
        run, got = 0.0, []
        while True:
            L = r['cl'][-1]; far = 1 - e; half = joint(r, far) is not None; take = min(L / 2 if half else L, EASE - run); got.append((r, e, take, run, delta, c)); run += take
            if half or run >= EASE - 0.05 or r['onr'][far] is None or r['nd'][0 if far == 0 else -1] in jnode: break
            o, e2 = roads[r['onr'][far][0]], r['onr'][far][1]; same = far != e2
            if o['bridge'] or not yellows(o): break
            if not same: delta, c = -delta, -c
            r, e = o, e2
        for r, e, take, at0, delta, c in got: L = r['cl'][-1]; r['ease'].append((0.0, take, 0, delta, c, hc, at0, run) if e == 0 else (L - take, L, 1, delta, c, hc, at0, run))
    for r in list(roads):
        for e in (0, 1):
            j = joint(r, e)
            if not j: continue
            ya, yb = j; ca, cb = sum(ya) / len(ya), sum(yb) / len(yb)
            if len(ya) != len(yb) and abs(ca - cb) < 0.3:
                if len(ya) == 2: lead(r, e, cb - ca, ca, (ya[1] - ya[0]) / 2); audit['middle lanes opening out of a double line'] += 1   # (31/12/2026: closing on the double line where that one lies, not on its own middle: 0.16 m of a step on Manhattan Beach Boulevard and on Anza Avenue)
                continue
            a, b = min(((a, b) for a in ya for b in yb), key=lambda q: abs(q[0] - q[1]))
            lead(r, e, (b - a) / 2, 0.0, 0.0); audit['centre lines led across to the next way\'s'] += 1
    def led(r, d, off):
        """where a line kept `off` to the right of road r's own line really runs at d along it"""
        x = off
        for a, b, e, delta, c, hc, run, T in r['ease']:
            if not a - 1e-6 <= d <= b + 1e-6: continue
            k = max(0.0, min(1.0, (run + (d - a if e == 0 else b - d)) / T)); k = k * k * (3 - 2 * k)      # 0 where the two ways meet, 1 where the street is itself again
            if hc and abs(abs(off - c) - hc) < 0.3: x = c + math.copysign(max(0.12, abs(off - c) * k), off - c)
            x += delta * (1 - k)
        return x
    steps = []
    for ri, r in enumerate(roads):                                                 # what is left of the steps (for the checks: none)
        for e in (0, 1):
            if r['onr'][e] is None or r['onr'][e][0] < ri or r['nd'][0 if e == 0 else -1] in jnode or r['bridge']: continue
            o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
            ya = [led(r, 0.0 if e == 0 else r['cl'][-1], y) for y in yellows(r, e)]; yb = [(1 if e != e2 else -1) * led(o, 0.0 if e2 == 0 else o['cl'][-1], y) for y in yellows(o, e2)]
            if ya and yb and not o['bridge']:
                audit['ways joined between crossings'] += 1
                if min(abs(a - b) for a in ya for b in yb) > 0.15: audit['centre lines that step between two ways'] += 1; steps.append((r['p'][0 if e == 0 else -1], r['name'], ya, yb, ''.join(d for d, _ in r['prof']), ''.join(d for d, _ in o['prof']), r['cl'][-1], o['cl'][-1], r['ease'], o['ease']))
    audit['centre lines that step between two ways'] += 0
    # (B3) THE LINES WHERE A STREET OPENS INTO TWO ROADWAYS OR THE TWO CLOSE INTO ONE. The map draws both roadways to the one point in the
    # street's middle, and lines kept beside the map's line slanted in to it: the lanes' white lines ran across the lanes, each
    # roadway's yellow left edge across the other roadway (W 190th St west of Crenshaw Blvd, 32 m of it). A lane runs straight on: from
    # where the two have come apart (`D`: as split_runs in world.py takes the lanes there) each line keeps its distance from the
    # middle between them, and goes over from there to the point to the line of the street that is its own — the n-th lane line from the
    # median to the n-th from the middle, the yellow edge to the yellow line beside the street's inner lane on that side, never nearer
    # the middle than it lay (it stands off the median). Only where both outer kerbs run straight on too (MERGES). Where the V lies at a
    # crossing — the one street has less than 12 m of line of its own before it — each line keeps its distance from the middle between the two
    # as far in as that crossing lets lines come, and the street has none of its own on those metres (Torrance Blvd at Village Lane: the map's
    # slants were painted across the crosswalk).
    VL = collections.defaultdict(list)                                              # road → [how its lines run in a V: {e: its end at the point, base: how far out along the roadway it begins, D, h: half the distance between the two beyond, sep, left, to}]
    for a_, b_, t_, k_, sg_, P_ in (NOSES if ONEWAY else ()):
        if not all(any({q_, t_} == set(m_[3]) for m_ in MERGES) for q_ in (a_, b_)): continue
        T_ = roads[t_]; eT, pT = lane_edges(T_), T_['prof']; both_ = []; room_ = [(T_['cl'][kk] - T_['cl'][k_]) * sg_ - max(l['lineA'], l['lineD']) for (ri_, kk, ss), l in legat.items() if ri_ == t_ and ss == -sg_ and (T_['cl'][kk] - T_['cl'][k_]) * sg_ > 0.5]
        at_x = min(room_) if room_ and min(room_) < 12.0 else None                 # (the V lies at a crossing: no room to go over to the street's own lines)
        for ri_ in (a_, b_):
            r_ = roads[ri_]; e_ = 0 if math.dist(r_['p'][0], P_) < 1.0 else 1 if math.dist(r_['p'][-1], P_) < 1.0 else None; both_.append((r_, e_))
        if any(e_ is None or r_['rev'] or r_['bridge'] for r_, e_ in both_): continue
        def on_(q, d): r_, e_ = q; r2, s2, _ = road_at(r_, d if e_ == 0 else r_['cl'][-1] - d, 1); return at(r2['p'], r2['cl'], max(0.0, min(r2['cl'][-1], s2)))[0]
        led_ = False
        for me, twin in (both_, both_[::-1]):
            tw_ = [on_(twin, 3.0 * i_) for i_ in range(36)]; sep = [line_dist(on_(me, float(d)), tw_) for d in range(0, 81)]
            D = next((d for d in range(4, int(VEE_FAR) + 1) if (sep[d + 10] - sep[d]) / 10.0 < VEE_DONE), None)
            if D is None or D < 8 or sep[D] < 4.0: continue
            leaves_ = me[1] == 0; side_ = 'f' if leaves_ == (sg_ < 0) else 'b'; it_ = [i for i, (d_, _) in enumerate(pT) if d_ == side_]
            if not it_: continue
            if side_ == 'f': left_, lines_ = eT[it_[0]], [eT[i + 1] for i in it_[:-1]]; by_ = pT[it_[0] - 1][0] if it_[0] else ''
            else: left_, lines_ = -eT[it_[-1] + 1], [-eT[i] for i in it_[::-1][:-1]]; by_ = pT[it_[-1] + 1][0] if it_[-1] + 1 < len(pT) else ''
            left_ += 0.12 if by_ in 'bf' else 0.1; r_, e_ = me; base = 0.0; clear_ = 0.0 if at_x is None else max(0.0, -at_x) + 0.3
            M_ = [((q[0] + w_[0]) / 2, (q[1] + w_[1]) / 2) for q, w_ in ((on_(me, float(d)), on_(twin, float(d))) for d in range(0, 81))]     # (as far out along the one as along the other: in a V opened wide the nearest point of the other is the V's own, and the middle swung out)
            for _ in range(6): M_ = [M_[0]] + [((M_[i - 1][0] + 2 * M_[i][0] + M_[i + 1][0]) / 4, (M_[i - 1][1] + 2 * M_[i][1] + M_[i + 1][1]) / 4) for i in range(1, len(M_) - 1)] + [M_[-1]]
            N_ = []                                                                # (the middle between the two, and which way is out from it, on this roadway's side)
            for i in range(len(M_)): a__, b__ = M_[max(0, i - 4)], M_[min(len(M_) - 1, i + 4)]; f_ = unit(b__[0] - a__[0], b__[1] - a__[1]); n_ = right(f_); N_.append(n_ if e_ == 0 else (-n_[0], -n_[1]))
            while base < D and r_ is not None:                                      # (… and on along the next way, where the V is longer than this one)
                eR = lane_edges(r_); ix_ = [i for i, (d_, _) in enumerate(r_['prof']) if d_ not in 'pqms']; _, _, lp_, th_, _ = lane_split(r_['prof'], True)
                VL[r_['ri']].append(dict(e=e_, base=base, D=float(D), h=sep[D] / 2, sep=sep, left=left_ if at_x is None else None, M=M_, N=N_, to={} if at_x is not None else {round(eR[ix_[lp_ + j]], 2): lines_[j - 1] for j in range(1, th_) if j - 1 < len(lines_)}))
                if clear_ > base: c_ = min(clear_ - base, r_['cl'][-1]); spill[r_['ri']].append((0, 0.0, c_) if e_ == 0 else (0, r_['cl'][-1] - c_, r_['cl'][-1]))
                base += r_['cl'][-1]; nx_ = r_['onr'][1 - e_]
                if nx_ is None or nx_[1] == 1 - e_ or roads[nx_[0]]['rev']: break
                r_, e_ = roads[nx_[0]], nx_[1]
            audit['lines led straight on where a pair of roadways opens or closes'] += 1; led_ = True
        if led_ and at_x is not None:
            audit['… at a crossing: straight up to where its lines end'] += 1
            if at_x > 0.0: d_ = T_['cl'][k_]; spill[t_].append((0, *sorted((d_, d_ + sg_ * at_x))))
    msrc = {}                                                                      # a painted line's road and what line it is: {index in marks: (ri, role)}
    def anchor(q):
        """(round 7, oneway) a one-way roadway's through lanes: (the right edge of its rightmost through lane, metres right of its map line; a through lane's width)"""
        e = lane_edges(q); idx = [i for i, (d, _) in enumerate(q['prof']) if d not in 'pqms']; _, _, lp, th, rp = lane_split(q['prof'], True)
        if not th: return None
        if LEAD_FROM == 'left': return (e[idx[lp]] + q.get('sh', 0.0), -(e[idx[lp + th - 1] + 1] - e[idx[lp]]) / th)   # (round 8, lines2: counted from the median — the left edge of its leftmost through lane; the width negative so that the one formula below counts rightward)
        return (e[idx[lp + th - 1] + 1] + q.get('sh', 0.0), (e[idx[lp + th - 1] + 1] - e[idx[lp]]) / th)
    def twin1(r, A, o):
        """(w28) the same of a one-way roadway whose lanes lie where they were read, each as wide as it is: the line of the next way o that goes on from the one A metres right of way r's line → its place, metres right of o's line, or None. The nearest one,
        if this one is the nearest to it as well — not the one so many mean lanes from the outer through lane's edge: that left a step of up to half a metre at every other joint of Hawthorne Boulevard, and a lane's width where the outer lane goes on as
        a strip for parked cars"""
        er, eo = [v + r.get('sh', 0.0) for v in lane_edges(r)][1:-1], [v + o.get('sh', 0.0) for v in lane_edges(o)][1:-1]
        if not er or not eo: return None
        a = min(er, key=lambda v: abs(v - A)); b = min(eo, key=lambda v: abs(v - a))
        return b if abs(a - A) <= 0.06 and abs(b - a) <= LEAD_NEAR and min(er, key=lambda v: abs(v - b)) == a else None
    def twin(r, off, o, sgn):
        """(w25) the line of the next way o of a two-way street that goes on from the line `off` of way r (sgn: −1 where o is drawn the other way round) → its place in o's own frame, or None. Counted from the kerbs in: the outermost lane's
        line goes on into the outermost lane's; where both have as many lanes, line for line"""
        er, eo = lane_edges(r), lane_edges(o); Pr, Po = [d for d, _ in r['prof']], [d for d, _ in o['prof']]
        if sgn < 0: eo = [-v for v in reversed(eo)]; Po = [{'b': 'f', 'f': 'b', 'q': 'p', 'p': 'q'}.get(d, d) for d in reversed(Po)]
        i = min(range(1, len(Pr)), key=lambda k: abs(er[k] - off), default=None)
        if i is None or abs(er[i] - off) > 0.3: return None
        a, b = Pr[i - 1], Pr[i]
        if a == 'q' or b == 'p': k = 1 if a == 'q' else len(Po) - 1; return sgn * (eo[k] + off - er[i]) if (Po[0] == 'q' if a == 'q' else Po[-1] == 'p') else None
        lr, lo = int(Pr[0] == 'q'), int(Po[0] == 'q'); nr, no = len(Pr) - lr - int(Pr[-1] == 'p'), len(Po) - lo - int(Po[-1] == 'p'); j = i - lr
        if nr != no:
            if a in 'bs' and b in 'bs': pass
            elif a in 'fs' and b in 'fs': j = no - (nr - j)
            else: return None
            if not 0 < j < no or (Po[lo + j - 1] in 'fp' if a in 'bs' else Po[lo + j] in 'bq'): return None
        return sgn * (eo[lo + j] + off - er[i])
    def paint(ty, wcm, r, d0, d1, off, role='', beside=None, kerb=0):
        """beside: the offset of the solid line a middle lane's broken line runs inside of. Where the lane closes into a
        double line (led) the two converge; the broken line ends where it would lie within a line's width (LINE_W) of
        that solid — it is not painted on it (California MUTCD 3B.03: the two-way left-turn lane's broken line ends where
        the lane does; the solid goes on into the double line). kerb (round 7, oneway): an edge line on that side (−1
        left, +1 right) keeps its distance in from the roadway's edge where the edge tapers (a pocket opening into the
        median). off: from the middle of the road's lanes (its line + sh)."""
        if d1 - d0 < 0.6: return
        msrc[len(marks)] = (r['ri'], role)
        zs = [z for z in r['ease'] if z[0] < d1 and z[1] > d0]
        L_ = r['cl'][-1]
        kerb = kerb if ONEWAY else 0
        dsh = [0.0, 0.0]; tl = [r['tap'][0], r['tap'][1]]                       # (round 7, oneway) a one-way roadway whose lanes lie elsewhere than the next way's (laid off its line by another amount, lanes narrowed by another amount — a pocket short of room): each line leads across to the next way's over LEAD_MIN m or 1:LEAD_RATE, each way taking half — never a sideways step (CA MUTCD 3B lane-line transitions, from memory: GUESSED); across a crossing too (where lines run through it: a T on the outer side)
        if ONEWAY and r['oneway'] and not kerb:
            A = off + r['sh']; ar = anchor(r)
            for e in (0, 1):
                if r['onr'][e] is None: continue
                o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
                if e == e2 or not o['oneway']: continue
                ao = anchor(o)
                if ar is None or ao is None: full = o.get('sh', 0.0) - r['sh']
                else: full = (ao[0] - (ar[0] - A) / ar[1] * ao[1]) - A
                tw_ = twin1(r, A, o) if ty != YEL else None
                if tw_ is None and ty != YEL and (r.get('lws') or o.get('lws')): continue
                if tw_ is not None:                                                # (w28: lanes as they were read, line for line)
                    full = tw_ - A
                    if 0.02 < abs(full) and not (bool(r.get('seen_pair')) != bool(o.get('seen_pair')) and not at_crossing(r['nd'][0 if e == 0 else -1])): dsh[e] = full / 2; tl[e] = min(L_, max(LEAD_MIN, LEAD_RATE * abs(full) / 2)); continue
                if bool(r.get('seen_pair')) != bool(o.get('seen_pair')) and not at_crossing(r['nd'][0 if e == 0 else -1]):           # (round 8, lines3) where a seen pair's stretch ends: the seen way keeps its lines to the joint, the next way's lines are led to them over its taper (the seen taper or 1:20) — up to SEEN_LEAD_MAX
                    if r.get('seen_pair'): continue
                    if ar is not None and ao is not None:                          # (the seen lanes are of unequal widths: the line goes to the seen line counted from the through lanes' outer edge, not to a mean lane's place)
                        k_ = (ar[0] - A) / ar[1]; eo = lane_edges(o); io = [i for i, (d_, _) in enumerate(o['prof']) if d_ not in 'pqms']; _, _, lpo, tho, _ = lane_split(o['prof'], True)
                        if tho and abs(k_ - round(k_)) < 0.05 and 0 <= round(k_) <= tho: full = eo[io[lpo + tho - 1] + 1 - int(round(k_))] + o.get('sh', 0.0) - A
                    if 0.02 < abs(full) <= SEEN_LEAD_MAX: dsh[e] = full; tl[e] = min(L_, r['tap'][e] if r['tz'][e] else max(LEAD_MIN, 20.0 * abs(full)))
                    continue
                if 0.02 < abs(full) <= LEAD_MAX: dsh[e] = full / 2; tl[e] = min(L_, max(LEAD_MIN, LEAD_RATE * abs(full) / 2))
            zs += [z for z, e in (((0.0, tl[0]), 0), ((L_ - tl[1], L_), 1)) if dsh[e] and z[0] < d1 and z[1] > d0]
        elif not r['oneway'] and r['cls'] not in QUIET and r['cls'] not in NOKERB and not kerb:
            # (w25) a two-way street whose lanes lie elsewhere on the next way — each way's strips where they were read on it, to a quarter of a metre, a pocket opening —: each line leads across to the line it goes on as, half on either side of the joint
            for e in (0, 1):
                if r['onr'][e] is None: continue
                o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
                if o['oneway'] or o['bridge'] or o['cls'] in QUIET: continue
                sgn = 1 if e != e2 else -1; w_ = twin(r, off, o, sgn)
                if w_ is None: continue
                full = sgn * led(o, 0.0 if e2 == 0 else o['cl'][-1], w_) - led(r, 0.0 if e == 0 else L_, off)
                if 0.02 < abs(full) <= TWO_LEAD_MAX: dsh[e] = full / 2; tl[e] = min(L_, max(TWO_LEAD_MIN, LEAD_RATE * abs(full) / 2))
            zs += [z for z, e in (((0.0, tl[0]), 0), ((L_ - tl[1], L_), 1)) if dsh[e] and z[0] < d1 and z[1] > d0]
        elif ONEWAY and r['oneway'] and kerb == -1 and INSET_LEAD:
            # (round 8, lines2) a left edge line where the next way of the roadway has its median standing further in
            # (r['inset']: Artesia Blvd at (3080.6, 5529), 0.76 m): the line is led over to where the next way's is — on
            # this way's side of the joint only, so that it never runs onto the median that stands in on the other
            for e in (0, 1):
                if r['onr'][e] is None: continue
                o, e2 = roads[r['onr'][e][0]], r['onr'][e][1]
                if e == e2 or not o['oneway']: continue
                full = (kedge(o, 0.0 if e2 == 0 else o['cl'][-1], -1) + o.get('inset', 0.0)) - (kedge(r, 0.0 if e == 0 else L_, -1) + r.get('inset', 0.0))   # (where the next way's left edge line lies right of this one's at the joint — its median standing in, or a step left at a crossing the line runs on through, Inglewood Ave (3109, 3966.5): 0.16 m)
                if 0.02 < full <= LEAD_MAX: dsh[e] = full; tl[e] = min(L_, max(LEAD_MIN, LEAD_RATE * full))
            zs += [z for z, e in (((0.0, tl[0]), 0), ((L_ - tl[1], L_), 1)) if dsh[e] and z[0] < d1 and z[1] > d0]
        if kerb: zs += [z for z in ((0.0, r['tap'][0]) if r['tz'][0] else None, (L_ - r['tap'][1], L_) if r['tz'][1] else None) if z and z[0] < d1 and z[1] > d0]
        if kerb and r.get('xt'): z = (max(0.0, r['xt'][0]), min(L_, r['xt'][0] + r['xt'][1])); zs += [z] * (z[0] < d1 and z[1] > d0)
        vl = [(v, z) for v in VL.get(r['ri'], ()) for z in [(0.0, min(L_, v['D'] - v['base'])) if v['e'] == 0 else (max(0.0, L_ - v['D'] + v['base']), L_)] if z[0] < d1 and z[1] > d0]   # (B3: the V's stretch of this way)
        zs += [z for _, z in vl]
        if not zs:
            seg = sub(r['p'], r['cl'], d0, d1)
            if len(seg) >= 2: marks.append((ty, wcm, rdp(offset(seg, off + r.get('sh', 0.0)), 0.03)))
            return
        ds = {d0, d1} | {c for c in r['cl'] if d0 < c < d1}
        for a, b, *_ in zs:
            t = max(a, d0)
            while t < min(b, d1): ds.add(t); t += 2.0
            ds |= {c for c in (a, b) if d0 < c < d1}
        pts, runs = [], []
        for d in sorted(ds):
            (px, pz), n = frame(r, d); x = led(r, d, off) + (kerb * (hws(r, d, kerb) - r['hw']) if kerb else 0.0)
            if dsh[0] and d < tl[0]: x += dsh[0] * (1 - (lambda t: t * t * (3 - 2 * t))(max(0.0, d) / tl[0]))
            if dsh[1] and d > L_ - tl[1]: x += dsh[1] * (1 - (lambda t: t * t * (3 - 2 * t))(max(0.0, L_ - d) / tl[1]))
            got_ = None
            for v, (za, zb) in vl:
                if not za - 1e-6 <= d <= zb + 1e-6: continue
                t = min(v['base'] + (d if v['e'] == 0 else L_ - d), len(v['sep']) - 1.001); i_ = int(t); mix = lambda A_: tuple(p_ + (q_ - p_) * (t - i_) for p_, q_ in zip(A_[i_], A_[i_ + 1])); half = (v['sep'][i_] + (v['sep'][i_ + 1] - v['sep'][i_]) * (t - i_)) / 2; y1 = v['h'] + r['sh'] + x
                y0 = v['left'] if ty == YEL else v['to'].get(round(off, 2)); u = min(1.0, t / v['D']); y = y1 if y0 is None else y0 + (y1 - y0) * u * u * (3 - 2 * u)
                if ty == YEL: y = max(y, half + r['sh'] + x)
                (mx_, mz_), (nx_, nz_) = mix(v['M']), mix(v['N']); got_ = (mx_ + nx_ * y, mz_ + nz_ * y); break
            if beside is not None and abs(led(r, d, beside) - x) < LINE_W:              # (on its solid: the broken line has ended)
                if len(pts) >= 2: runs.append(pts)
                pts = []; continue
            pts.append(got_ or (px + n[0] * x, pz + n[1] * x))
        if len(pts) >= 2: runs.append(pts)
        for k, run in enumerate(runs):
            if k: msrc[len(marks)] = (r['ri'], role)
            marks.append((ty, wcm, rdp(run, 0.03)))
        if not runs: del msrc[len(marks)]
    PCELL = 30.0; pgrid = collections.defaultdict(list)                           # every road's pieces on the ground, by 30 m square
    for ri, r in enumerate(roads):
        if r['bridge']: continue
        for a_, b_ in zip(r['p'], r['p'][1:]):
            for gx in range(int(min(a_[0], b_[0]) // PCELL), int(max(a_[0], b_[0]) // PCELL) + 1):
                for gz in range(int(min(a_[1], b_[1]) // PCELL), int(max(a_[1], b_[1]) // PCELL) + 1): pgrid[(gx, gz)].append((ri, a_, b_))
    def paved_by_other(ri, q):
        """does q lie on the pavement of a road other than ri (a quarter metre inside its edge)"""
        gx, gz = int(q[0] // PCELL), int(q[1] // PCELL)
        for cell in [(gx + i, gz + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:
            for rj, a_, b_ in pgrid.get(cell, ()):
                if rj != ri and roads[rj]['layer'] == roads[ri]['layer'] and seg_dist(q, a_, b_)[0] < roads[rj]['hw'] - 0.25: return True
        return False
    # A way that runs across a divided road's middle from the one roadway to the other (a crossover: a lane to turn
    # through the median) lies in the median's opening, which is the crossing's own paving: no centre line on it
    # (California MUTCD 3B.01: a centre line is not carried through an intersection).
    pairs_of = lambda r: {m[2] for m in r['med'] if m[2] is not None}
    def crossover(r):
        if r['oneway'] or r['bridge'] or len(r['nd']) < 2: return False
        A = [roads[rj] for rj, _ in use[r['nd'][0]] if roads[rj]['pair'] and roads[rj] is not r]
        B = [roads[rj] for rj, _ in use[r['nd'][-1]] if roads[rj]['pair'] and roads[rj] is not r]
        return any(a['name'] == b['name'] and a['name'] != r['name'] and a is not b and (b['ri'] in pairs_of(a) or a['ri'] in pairs_of(b)) for a in A for b in B)
    edged = []                                                                     # the divided roads' roadways, whose left edges are painted after their medians' openings
    for ri, r in enumerate(roads):
        L = r['cl'][-1]; P, e = r['prof'], lane_edges(r); N = len(P); fast = r['v'] > 20.5
        if r['bridge']: continue
        band(STREET_BOX if r['esa'] else STREET, r, 0.0, L, lambda d: -hws(r, d, -1), lambda d: hws(r, d, 1))
        # what each crossing on this road takes away: from the lines with the way, against it, down the middle; from each side
        cutF, cutB, cutM, cutS, solidF, solidB = [], [], [], {1: [], -1: []}, [], []
        ks = [k for k, n in enumerate(r['nd']) if n in jat]
        for a, b in zip(ks, ks[1:]):
            if jat[r['nd'][a]] == jat[r['nd'][b]] and (r['cl'][b] - r['cl'][a] <= 45 or frozenset((r['nd'][a], r['nd'][b])) in ACROSS):
                for c in (cutF, cutB, cutM, cutS[1], cutS[-1]): c.append((r['cl'][a], r['cl'][b]))
        for k in ks:
            d0 = r['cl'][k]; lm, lp = legat.get((ri, k, -1)), legat.get((ri, k, 1)); sg = junctions[jat[r['nd'][k]]]['signal']
            A = lambda l, key: l[key] if l else 0.0
            cutF.append((d0 - A(lm, 'lineA'), d0 + A(lp, 'lineD'))); cutB.append((d0 - A(lm, 'lineD'), d0 + A(lp, 'lineA')))
            cutM.append((d0 - max(A(lm, 'lineA'), A(lm, 'lineD')), d0 + max(A(lp, 'lineA'), A(lp, 'lineD'))))
            cutS[1].append((d0 - A(lm, 'kendL'), d0 + A(lp, 'kendR'))); cutS[-1].append((d0 - A(lm, 'kendR'), d0 + A(lp, 'kendL')))
            if sg and lm and lm['stopd'] is not None: solidF.append((d0 - lm['lineA'] - 30.0, d0 - lm['lineA']))
            if sg and lp and lp['stopd'] is not None: solidB.append((d0 + lp['lineA'], d0 + lp['lineA'] + 30.0))
        if crossover(r): r['xover'] = True; cutM.append((0.0, L)); audit['ways across a divided road\'s middle, no centre line'] += 1
        for d, mk in r['mid']:
            if mk:
                for c in (cutF, cutB, cutM): c.append((d - XW / 2 - 0.2, d + XW / 2 + 0.2))
        for sd, a, b in spill.get(ri, ()):                                          # (a crossing at the next way's end that reaches into this one)
            for c in ((cutF, cutB, cutM) if sd == 0 else (cutS[sd],)): c.append((a, b))
        if r['oneway'] and r['rev']: cutF, cutB, solidF, solidB = cutB, cutF, solidB, solidF
        # where this roadway's median is open: at a crossing the other roadway is part of too (a street across both, a
        # way round), at a crosswalk in mid-block, where a way in crosses it. A side street on this roadway's kerb side
        # alone does not open the median.
        if r['pair']:
            def crossed_at(k, way=False):                                         # (a street that crosses comes in at this point — not only a slip road into the middle)
                n = r['nd'][k]                                                    # (way: as an arm of the crossing — or as the way across the middle, where the street's own arm begins at another point of the crossing: Center Way at Hawthorne Blvd)
                return any(l['node'] == n and not l.get('inside') and l['r']['name'] != r['name'] for l in junctions[jat[n]]['legs']) \
                    or (way and any(rj != ri and not roads[rj]['oneway'] and roads[rj]['name'] != r['name'] and not roads[rj]['cls'].endswith('_link') for rj, _ in use[n]))
            def both(k):
                o = {l['r']['ri'] for l in junctions[jat[r['nd'][k]]]['legs'] if l['r'] is not r and l['r']['oneway'] and l['r']['name'] == r['name']}
                return bool(o & {m[2] for m in r['med'] if m[2] is not None})
            A = lambda l, key: l[key] if l else 0.0
            # (only where a way runs across the middle from this roadway to the other: two streets ending on the two
            # roadways opposite each other are one crossing, but the middle between them stays — Hawthorne Blvd at 167th St)
            xend = lambda k: any(r['nd'][k] in p for p in WAYX)
            op = [(r['cl'][a] - 1.0, r['cl'][b] + 1.0) for a, b in zip(ks, ks[1:]) if jat[r['nd'][a]] == jat[r['nd'][b]] and junctions[jat[r['nd'][a]]]['across'] and (r['cl'][b] - r['cl'][a] <= 45 or frozenset((r['nd'][a], r['nd'][b])) in ACROSS) and crossed_at(a) and crossed_at(b)]
            for k in ks:
                if not both(k) or not crossed_at(k, True) or not xend(k): continue
                d0 = r['cl'][k]; lm, lp = legat.get((ri, k, -1)), legat.get((ri, k, 1))
                op.append((d0 - max(A(lm, 'lineA'), A(lm, 'lineD')) - 0.3, d0 + max(A(lp, 'lineA'), A(lp, 'lineD')) + 0.3))
                r.setdefault('xop', []).append((d0,) + op[-1])                       # (w46: … by itself, to be cut back to the crosswalks on its arms: below)
            op += [(d - XW / 2 - 1.2, d + XW / 2 + 1.2) for d, mk in r['mid'] if mk]
            # a way in from the middle (a lot between the roadways) opens the median for its own width; what is there is
            # the way's own paving, not the street's: the room between the roadways is not paved across for it
            r['drive_open'] = [(a, b) for a, b in aprons.get((ri, -1), ())]
            r['open'] = op + r['drive_open']
        taper = [(0.0, r['tap'][0])] * (abs(r['hwe'][0] - r['hw']) > 0.2) + [(L - r['tap'][1], L)] * (abs(r['hwe'][1] - r['hw']) > 0.2)
        if not r['oneway'] and r['cls'] not in QUIET and r['cls'] not in NOKERB: taper = [z for z, e in zip([(0.0, r['tap'][0]), (L - r['tap'][1], L)], (0, 1)) if z in taper and not (r['onr'][e] is not None and not roads[r['onr'][e][0]]['oneway'] and roads[r['onr'][e][0]]['cls'] not in QUIET)]   # (w25: each line leads across to the next way's: paint)
        if ONEWAY and r['oneway']:                                                 # (round 7, oneway) a one-way roadway laid off its line keeps its through lanes in their places past a pocket's taper and up to a crossing: its lines are not cut there
            laid = lambda e: r['sh'] or (r['onr'][e] is not None and roads[r['onr'][e][0]].get('sh'))
            taper = [z for z, e in zip([(0.0, r['tap'][0]), (L - r['tap'][1], L)], (0, 1)) if z in taper and not laid(e)]
        quiet = r['cls'] in QUIET and sum(1 for d, _ in P if d not in 'pqms') <= 2 and not any(t for _, t in P) and not any(d in 'ms' for d, _ in P)
        # between an island's end and a crossing the middle lane is a pocket for the traffic that comes to the crossing
        # there and has an arm to its left to turn into
        pockF, pockB = list(solidF), list(solidB)
        def left_turn(l):
            u = (-l['d'][0], -l['d'][1])
            return any(m is not l and m['leaves'] and cross2(u, m['d']) < -0.5 for m in l['j']['legs'])
        if r['isl']:                                                               # (… or the way's end, where the street goes on as another way that has the turn's own lane)
            if r['on'][0] is not None and 2.0 <= r['isl'][0][0] <= 45.0: pockB.append((0.0, r['isl'][0][0]))
            if r['on'][1] is not None and 2.0 <= L - r['isl'][-1][1] <= 45.0: pockF.append((r['isl'][-1][1], L))
        for k in ks:
            d0 = r['cl'][k]; lm, lp = legat.get((ri, k, -1)), legat.get((ri, k, 1))
            if lm and r['isl'] and left_turn(lm):
                tips = [b for a, b in r['isl'] if b < d0 - lm['lineA']]
                if tips and 6.0 <= d0 - lm['lineA'] - max(tips) <= 60.0: pockF.append((max(tips), d0 - lm['lineA'])); lm['pocket'] = d0 - lm['lineA'] - max(tips)
            if lp and r['isl'] and left_turn(lp):
                starts = [a for a, b in r['isl'] if a > d0 + lp['lineA']]
                if starts and 6.0 <= min(starts) - d0 - lp['lineA'] <= 60.0: pockB.append((d0 + lp['lineA'], min(starts))); lp['pocket'] = min(starts) - d0 - lp['lineA']
        def pieces(a, b, zones):
            """[a, b] cut where it crosses the zones → [(a, b, in a zone?)]"""
            cuts = sorted({a, b} | {c for z in zones for c in z if a < c < b}); out = []
            for c0, c1 in zip(cuts, cuts[1:]):
                mid = (c0 + c1) / 2; out.append((c0, c1, any(z[0] <= mid <= z[1] for z in zones)))
            return out
        if quiet and r.get('centre'):                                              # (round 9, sides) a quiet street whose row says it has a middle line: between its two ways (CA MUTCD 2014 3B.01, from memory, not read)
            for i in range(1, N):
                if P[i - 1][0] != 'b' or P[i][0] != 'f': continue
                for c0, c1 in [(max(c0, a_), min(c1, b_)) for c0, c1 in keep(L, cutM, 2.0) for a_, b_ in (r.get('centre_at') or [(0.0, L)]) if min(c1, b_) - max(c0, a_) >= 1.0]:   # (run 4: a row's stretch only, where it gives one)
                    if r['centre'] == 'double yellow': paint(YEL, 11, r, c0, c1, e[i] - 0.12, 'centre'); paint(YEL, 11, r, c0, c1, e[i] + 0.12, 'centre')
                    elif r['centre'] == 'broken yellow': paint(YEL_DASH, 11, r, c0, c1, e[i], 'centre')
                    else: paint(YEL, 11, r, c0, c1, e[i], 'centre')
                    audit['middle lines a row asks for on quiet streets m'] += round(c1 - c0, 1)
        if not quiet and r['cls'] != 'motorway_link':
            if r.get('yellow'):                                                    # (w31: the yellow lines where they were seen, bent round the lanes to turn left)
                mid_c = any(d == 'c' for d, _ in P)                                # (w46: they bound a middle lane both ways turn left from: solid outside, broken inside, as anywhere; where a line leaves its side to close the lane it is the one the other runs into)
                for nl_, l_ in enumerate(r['yellow']):
                    for sg_ in ((-0.1, 0.12) if nl_ == 0 else (-0.12, 0.1)) if mid_c else (-0.12, 0.12):
                        pts_ = []; d_ = l_[0][0]
                        while d_ <= min(L, l_[-1][0]) + 1e-6:
                            k_ = next((i_ for i_ in range(len(l_) - 1) if l_[i_][0] <= d_ <= l_[i_ + 1][0]), len(l_) - 2); u_ = (d_ - l_[k_][0]) / ((l_[k_ + 1][0] - l_[k_][0]) or 1.0); (px_, pz_), n_ = frame(r, min(L, d_)); o_ = l_[k_][1] + (l_[k_ + 1][1] - l_[k_][1]) * u_; o_ = (led(r, d_, o_) if mid_c else o_) + sg_; pts_.append((px_ + n_[0] * o_, pz_ + n_[1] * o_)); d_ += 0.5
                        for _ in range(3): pts_ = pts_[:1] + [((a_[0] + 2 * b_[0] + c_[0]) / 4, (a_[1] + 2 * b_[1] + c_[1]) / 4) for a_, b_, c_ in zip(pts_, pts_[1:], pts_[2:])] + pts_[-1:]
                        if len(pts_) > 1: marks.append((YEL_DASH if mid_c and abs(sg_) > 0.11 else YEL, 11, rdp(pts_, 0.03)))
                audit['yellow lines where they were seen'] = audit.get('yellow lines where they were seen', 0) + len(r['yellow'])
            for i in range(1, N):
                x = e[i]; a, b = P[i - 1], P[i]; da, db = a[0], b[0]
                if da in 'pq' or db in 'pq':                                       # beside the strip where cars park: no line, but where one was seen (w25: solid white — a cycle lane's or a shoulder's edge)
                    if (r.get('edged') or (False, False))[0 if da in 'pq' else 1]:
                        for c0, c1 in keep(L, cutM + taper, 2.0): paint(WHT, 15, r, c0, c1, x, 'edge')
                        audit['lines seen beside the strip at the kerb m'] += round(L, 1)
                    continue
                turner = lambda l: bool(l[1]) and 'through' not in l[1]
                if da == db == 'm' or da == db == 's': continue                    # (inside a painted median or shoulder)
                if 's' in (da, db):                                                # a shoulder where the stretch has a lane to turn right: the edge line, solid white (3B.06 ¶04)
                    for c0, c1 in keep(L, cutM if not r['oneway'] else cutF, 2.0): paint(WHT, 15, r, c0, c1, x, 'edge')
                    continue
                if 'm' in (da, db) and r.get('yellow'): continue                   # (w31: its yellow lines are drawn where they were seen, above)
                if 'm' in (da, db):                                                # a painted median: on a two-way street a double yellow each side (3B.03 ¶06); on a one-way roadway a solid yellow left edge (3B.06 ¶03)
                    for c0, c1 in keep(L, cutM if not r['oneway'] else cutF, 2.0):
                        if r['oneway'] or 'c' in (da, db): paint(YEL, 11, r, c0, c1, x, 'flush')
                        else:                                                  # (the inner line of each double runs beside the outer: where the median closes into the next way's double line — led — the two meet and the inner one ends, not drawn on the other)
                            o_, i_ = (x - 0.12, x + 0.12) if da == 'b' else (x + 0.12, x - 0.12)
                            paint(YEL, 11, r, c0, c1, o_, 'flush'); paint(YEL, 11, r, c0, c1, i_, 'flush', beside=o_)
                    continue
                if r.get('yellow') and ((da == 'b' and db == 'f') or 'c' in (da, db)): continue
                if da == 'b' and db == 'f':                                        # opposite ways: the double yellow
                    for c0, c1 in keep(L, cutM, 2.0):
                        paint(YEL, 11, r, c0, c1, x - 0.12, 'centre'); paint(YEL, 11, r, c0, c1, x + 0.12, 'centre')
                elif 'c' in (da, db):                                              # beside the middle lane: solid outside, broken inside; before a signal the lane is the arriving side's to turn left from
                    sgn = 1 if db == 'c' else -1                                   # the middle lane lies to this side of the line
                    mine, theirs = (pockF, pockB) if db == 'f' else (pockB, pockF)   # (the traffic whose lane this line bounds; the traffic on the lane's far side)
                    for c0, c1 in keep(L, cutM, 2.0):
                        for i0, i1, island in pieces(c0, c1, r['isl']):
                            if island: paint(YEL, 11, r, i0, i1, x - sgn * 0.1, 'island'); continue      # past an island: the solid line alone
                            for p0, p1, own in pieces(i0, i1, mine):
                                for q0, q1, other in pieces(p0, p1, theirs):
                                    if own: paint(WHT, 15, r, q0, q1, x)            # this side's own pocket: a white line beside it
                                    elif other: paint(YEL, 11, r, q0, q1, x - 0.12, 'twltl'); paint(YEL, 11, r, q0, q1, x + 0.12, 'twltl')
                                    else: paint(YEL, 11, r, q0, q1, x - sgn * 0.1, 'twltl'); paint(YEL_DASH, 11, r, q0, q1, x + sgn * 0.12, 'twltl', beside=x - sgn * 0.1)
                else:                                                              # the same way: broken white, solid before a signal and beside a lane to turn from
                    cuts, solid = (cutF, solidF) if da in ('f', 'x') else (cutB, solidB)
                    if r['cls'].endswith('_link') and r['cls'] != 'motorway_link' and L > 6.0:      # (w46: lanes to turn from that the map draws as a road of their own, leaving the street in the middle of its lanes: between them the line is solid, and it begins where they have left the street's paving — it ran aslant across all its lanes, Hawthorne Blvd by Artesia)
                        on_ = lambda d: (lambda q, n: paved_by_other(ri, (q[0] + n[0] * x, q[1] + n[1] * x)))(*frame(r, d)); u0 = next((d for d in range(0, int(min(L, 45.0))) if not on_(float(d))), None); u1 = next((d for d in range(0, int(min(L, 45.0))) if not on_(L - d)), None)
                        if u0 is None or u1 is None or u0 + u1 > L - 3.0: continue
                        cuts = cuts + [(-1.0, u0 + 0.0)] * (u0 > 0) + [(L - u1, L + 1.0)] * (u1 > 0); audit["a turning road's lines begun where it has left the street"] += (u0 > 0) + (u1 > 0)
                        if turner(a) and turner(b): solid = solid + [(0.0, L)]
                    hard = turner(a) != turner(b) or (turner(a) and a[1] != b[1])
                    for c0, c1 in keep(L, cuts + taper, 2.0):
                        for p0, p1, s in pieces(c0, c1, solid):
                            if hard or s: paint(WHT, 15, r, p0, p1, x)
                            else: paint(WHT_LONG if fast else WHT_DASH, 12, r, p0, p1, x)
        if r['oneway'] and r['cls'] == 'motorway' and not r['pair'] and not quiet:  # a freeway's left edge: yellow
            for c0, c1 in keep(L, cutM, 2.0): paint(YEL, 11, r, c0, c1, -r['hw'] + r.get('inset', 0.0) + 0.35, 'edge')
        if r['oneway'] and r['pair'] and not quiet: edged.append(ri); r['cutM'] = list(cutM)   # (a divided road's: once its median's openings are all known, below)
        if r['cls'] == 'motorway':
            for c0, c1 in keep(L, cutM, 2.0): paint(WHT, 12, r, c0, c1, r['hw'] - 0.35)
        # arrows in the lanes to turn from, where their traffic comes to a crossing
        for k in ks:
            for sgn in (-1, 1):
                l = legat.get((ri, k, sgn))
                if l is None or not l['arrives']: continue
                idx, _ = arriving(r, sgn); u = (-l['d'][0], -l['d'][1]); room = (r['cl'][k] if sgn < 0 else L - r['cl'][k]) - l['lineA']
                lanes = [(i, P[i][1]) for i in idx if P[i][1]]
                if ((l['j']['signal'] and l['stopd'] is not None) or l.get('pocket')) and not any(t for _, t in P): lanes += [(i, {'left'}) for i in range(N) if P[i][0] == 'c']
                for i, t in lanes:
                    t = {'left' if v in ('reverse', 'slight_left', 'sharp_left') else 'right' if v in ('slight_right', 'sharp_right') else v for v in t} & {'left', 'through', 'right'}
                    kind = {frozenset(['left']): A_LEFT, frozenset(['through']): A_THRU, frozenset(['right']): A_RIGHT, frozenset(['left', 'through']): A_LEFT_THRU,
                            frozenset(['through', 'right']): A_THRU_RIGHT, frozenset(['left', 'right']): A_LEFT_RIGHT, frozenset(['left', 'through', 'right']): A_THRU}.get(frozenset(t))
                    if kind is None: continue
                    def there(back):                                               # (so far behind its limit line in the middle of that lane, on the next way where this one is short: the lane at its own place there only if it has the same lanes)
                        r2, s2, sd2 = road_at(r, r['cl'][k] + sgn * (l['lineA'] + back), 1); same = r2 is r or len(r2['prof']) == N and sd2 == 1
                        e2 = lane_edges(r2) if same else None; return on_way(r2, max(0.0, min(r2['cl'][-1], s2)), (e2[i] + e2[i + 1]) / 2)[0] if same else None
                    full = room if not (P[i][0] == 'c' and l.get('pocket')) else min(room, l['pocket'] - 2.0)
                    if DUMP is not None: DUMP['lanes'].append(dict(p=[[round(v, 2) for v in q_] for d_ in range(0, 71) for q_ in [there(float(d_))] if q_ and (r['cl'][k] + sgn * (l['lineA'] + d_) >= 0 or d_ < full + 40)], t=sorted(t), way=r['id'], lane=i, name=r['name']))
                    st_ = there(0.0) if FIGS_READ else None                          # (w43: the arrows where the aerial picture has them in that lane, or none where the lane is plain to see and has none, stops.py. Where it is not told: 3.5 m behind the limit line and 29.5 m, as most of those have them; until then 6 m and 26 m)
                    row_ = min((q_ for q_ in FIGS_READ if abs(q_['at'][0] - st_[0]) < 1.6 and abs(q_['at'][1] - st_[1]) < 1.6), key=lambda q_: math.dist(q_['at'], st_), default=None) if st_ else None
                    if row_ is not None:
                        for back in row_['arrows']:
                            q = there(back)
                            if q: figures.append((kind, q[0], q[1], math.degrees(math.atan2(u[1], u[0])))); fsrc.append(ri); audit['arrows where they are painted'] += 1
                        audit['lanes to turn from with no arrow, as seen'] += not row_['arrows']; continue
                    for back in ((3.5, 29.5) if FIGS_READ else (6.0, 26.0)):
                        if room < back + 6 or (P[i][0] == 'c' and l.get('pocket') and back > l['pocket'] - 8.0): continue
                        (q, _) = on_way(r, r['cl'][k] + sgn * (l['lineA'] + back), (e[i] + e[i + 1]) / 2)
                        figures.append((kind, q[0], q[1], math.degrees(math.atan2(u[1], u[0])))); fsrc.append(ri); audit['arrows'] += 1
        # a ramp or link that runs into a road at a slant (Hawthorne Blvd where the ramp from I-405 joins it) has no kerb
        # where its edge lies on that road's pavement: there the two are one roadway, and the kerb ran across its lanes
        if r['cls'].endswith('_link'):
            for s in (1, -1):
                d = 0.5
                while d < L - 0.5:
                    (x, z), n = frame(r, d); o_ = s * (hws(r, d, s) + 0.15)
                    if paved_by_other(ri, (x + n[0] * o_, z + n[1] * o_)): cutS[s].append((d - 0.75, d + 0.75))
                    d += 1.0
        # kerb, gutter, walk
        for s in (1, -1):
            kerb, w = side_of(r, s)
            if not kerb: continue
            drops = sorted(aprons.get((ri, s), ())); runs = []
            for c0, c1 in keep(L, cutS[s], 0.6):
                for p0, p1, low in pieces(c0, c1, drops):
                    band(APRON if low else WALK, r, p0, p1, lambda d: s * hws(r, d, s), lambda d: s * (hws(r, d, s) + (w if not low else max(w, WALKW))), flip=s < 0)
                    if not low and w >= 1.2: runs.append((p0, p1))
                    gs = (r.get('strip') or {}).get(s, 0.0)
                    if not low and gs > 0 and len(bands) and bsrc[-1] == ri:          # (round 9, sides) the grass strip, from the kerb gs m in, laid on the walk's strip (the apron across a drive is concrete through it)
                        sk = (r.get('strip_kind') or {}).get(s)                        # (run 4: its kind, and where along it another — each piece its own)
                        zones = [(a_, b_, STRIP_KIND[k_.split('/')[0]] + (32 if k_.endswith('/round') else 0)) for (a_, b_), k_ in ((proj_span(r, f_, t_), k_) for f_, t_, k_ in (sk[1] if sk else ())) if b_ - a_ > 0.3]
                        for q0, q1, _ in pieces(p0, p1, [(a_, b_) for a_, b_, _ in zones]):
                            kd = next((k_ for a_, b_, k_ in zones if a_ <= (q0 + q1) / 2 <= b_), STRIP_KIND[sk[0]] if sk else LAWN)
                            nb = len(bands); band(LAWN, r, q0, q1, lambda d: s * hws(r, d, s), lambda d: s * (hws(r, d, s) + gs), flip=s < 0)
                            if len(bands) > nb: PARKWAYS.append((kd, bands.pop()[1])); bsrc.pop()
            sides[(ri, s)] = runs; audit['kerb m'] += sum(b - a for a, b in keep(L, cutS[s], 0.6))
        # the islands in the middle lane: raised, planted, their ends rounded; two halves, each with its kerb on the lane's side
        ic = next((i for i in range(N) if P[i][0] == 'c'), None)
        for d0, d1 in (r['isl'] if ic is not None else ()):
            mid = (e[ic] + e[ic + 1]) / 2; full = (e[ic + 1] - e[ic]) / 2 - 0.3
            def half(d):
                t = max(0.0, min(1.0, min(d - d0, d1 - d) / full)); return max(0.1, full * math.sqrt(1 - (1 - t) ** 2))
            nose = [d0 + full * k for k in (0.06, 0.2, 0.45, 0.72, 1.0)] + [d1 - full * k for k in (0.06, 0.2, 0.45, 0.72, 1.0)]
            bare = (d0, d1) in r.get('isl_paved', ()); kd_ = MEDIAN if bare else MEDIAN_GREEN
            band(kd_, r, d0, d1, lambda d: mid - half(d), lambda d: mid, nose)
            band(kd_, r, d0, d1, lambda d: mid, lambda d: mid + half(d), nose, flip=True)
            if len(bands) >= 2 and bsrc[-1] == bsrc[-2] == ri: halves[len(bands) - 1] = halves[len(bands) - 2] = len(bands) - 2; ISLE.update((len(bands) - 1, len(bands) - 2))
            audit['islands'] += 1; audit['island m'] += d1 - d0
            d = d0 + 4.5
            while d < d1 - 3.5 and not bare:                                       # … and what grows on them
                (x, z), n = frame(r, d); medians.append(((x + n[0] * mid, z + n[1] * mid), r['name'])); d += 11.0

    # ── the medians of divided roads ──
    # A median is one thing, though it lies between two roadways: it is laid from one of them (the one that runs east
    # or north where it is), across the whole room between the two roadways' left edges — or, where they leave less
    # than a median's width between them, that far into each. It is there as long as neither roadway has it open, its
    # ends are round, and where one way of a roadway is followed by the next it runs on.
    def beside(r, d):
        """the other roadway beside r at d metres along: (how far apart the two lines are, the other road, where along it)"""
        m = r['med']; i = max(0, min(len(m) - 2, bisect.bisect_right([q[0] for q in m], d) - 1)) if len(m) > 1 else 0
        a, b = m[i], m[min(i + 1, len(m) - 1)]
        if a[1] is None or b[1] is None or a[2] != b[2] or b[0] - a[0] < 1e-6:           # (no two samples of one roadway to go between: from the nearer one, the other roadway running the other way)
            q = a if (b[1] is None or (a[1] is not None and abs(d - a[0]) <= abs(d - b[0]))) else b
            return None if q[1] is None else (q[1] + r['hw'] + roads[q[2]]['hw'], roads[q[2]], q[3] - (d - q[0]))
        t = max(0.0, min(1.0, (d - a[0]) / (b[0] - a[0]))); o = roads[a[2]]
        return (a[1] + (b[1] - a[1]) * t + r['hw'] + o['hw'], o, a[3] + (b[3] - a[3]) * t)
    def shut(r, d):
        """is there a median beside r at d: the other roadway is there, and neither has it open"""
        q = beside(r, d)
        if q is None or q[0] - r['hw'] - q[1]['hw'] < -4.0 or any(a <= d <= b for a, b in r.get('open', ())): return False
        return not any(a <= q[2] <= b for a, b in q[1].get('open', ()))
    def leads(r, d):
        """is r the roadway its median is laid from, at d: of the two, the one that runs east or north there (judged by
        the way the pair runs — this roadway's heading less the other's — so that the two never both think so, nor neither)"""
        way = lambda o, c: (lambda i: unit(o['p'][i + 1][0] - o['p'][i][0], o['p'][i + 1][1] - o['p'][i][1]))(at(o['p'], o['cl'], max(0.0, min(o['cl'][-1], c)))[1])
        f = way(r, d); q = beside(r, d); g = way(q[1], q[2]) if q else (-f[0], -f[1])
        return (f[0] - g[0]) - (f[1] - g[1]) > 0
    xl = [LineString(line) for line, style in xings]; xtr = shapely.STRtree(xl) if xl else None
    # (w46) … and a crossing opens it no further than to the crosswalk on each of its arms: the bed comes up to it, its end as askew as the crosswalk lies. Where there is one on either roadway and none across the middle, the
    # line on from the end of the one stands for it (`nosegap`: cut and paved like a crosswalk's gap, no paint). (How far a crossing reaches is asked of its arms' kerbs, the slip roads' too: by Redondo Beach Boulevard,
    # which crosses askew, Hawthorne's planted middle ended 33 m short of the crosswalk it reaches in the picture, and 8 to 20 m short at most of its other lights.)
    nosegap = []; XFREE = {}                                                       # (XFREE: a divided road's name → the crossings whose own paving does not cut its bed: how far it opens there is known)
    for ri, r in enumerate(roads):
        if not r.get('xop') or r['bridge'] or len(r['med']) < 2 or xtr is None: continue
        L = r['cl'][-1]; mw = r.get('medw', MEDW); new_ = {}
        for d0, a, b in r['xop']:
            got = {}; k0 = min(range(len(r['cl'])), key=lambda i_: abs(r['cl'][i_] - d0))
            for sgn, far in ((-1, max(0.0, a)), (1, min(L, b))):
                M = []; d = d0
                while (far - d) * sgn >= 0.0:
                    q = beside(r, d) if 0.0 <= d <= L else None
                    if q is not None and q[0] - r['hw'] - q[1]['hw'] > -4.0: g = max(-4.0, min(30.0, mroom(r, d, q))); h = max(g, nosew(r, q, mw)) / 2; M.append((d, h, on_way(r, d, -hws(r, d, -1) - g / 2)[0], q))
                    d += sgn * 1.0
                if len(M) < 4: continue
                ml = LineString([m[2] for m in M]); best = None
                for xi in by_thing(xtr.query(ml.buffer(max(m[1] for m in M) + 4.0)), xl):
                    P0, P1 = xl[xi].coords[0], xl[xi].coords[-1]; v = unit(P1[0] - P0[0], P1[1] - P0[1]); hit_ = LineString([(P0[0] - v[0] * 14.0, P0[1] - v[1] * 14.0), (P1[0] + v[0] * 14.0, P1[1] + v[1] * 14.0)]).intersection(ml)
                    if hit_.is_empty or hit_.geom_type != 'Point': continue
                    m = M[min(len(M) - 1, int(round(ml.project(hit_) / max(ml.length, 1e-6) * (len(M) - 1))))]; f = on_way(r, m[0], 0.0)[1]; sn = abs(cross2(f, v)); mid2 = xl[xi].interpolate(0.5, normalized=True)
                    if sn < 0.55 or (m[0] - d0) * sgn < 2.0 or min(LineString(r['p']).distance(mid2) - r['hw'] - abs(r['sh']), LineString(m[3][1]['p']).distance(mid2) - m[3][1]['hw'] - abs(m[3][1]['sh'])) > m[1] + 1.0: continue
                    if best is None or (m[0] - best[0]) * sgn > 0: best = (m[0], m[1], (hit_.x, hit_.y), v, sn, XWIDE.get(tuple(xl[xi].coords[0]), XW), xl[xi])
                j_ = junctions[jat[r['nd'][k0]]]
                if best is None:                                                      # (no crosswalk on this arm: the bed's nose stands NOSE_IN past the edge of the street that crosses, run on over the middle — not where that street's corners end)
                    lim = None; fr = on_way(r, max(0.0, min(L, d0)), 0.0)
                    for l in j_['legs']:
                        q_ = l['r']; sn = abs(cross2(fr[1], l['d']))
                        if q_ is r or (q_['name'] == r['name'] and q_['oneway']) or q_['cls'].endswith('_link') or sn < 0.5: continue
                        den = cross2(fr[1], l['d']); w0 = (l['P'][0] - fr[0][0], l['P'][1] - fr[0][1]); d_ = cross2(w0, l['d']) / den          # (where its middle line, run on, crosses this roadway's)
                        lim = max(-9e9 if lim is None else lim, d_ * sgn + q_['hw'] / sn)
                    if lim is None: continue
                    e_ = d0 + sgn * (max(lim, 2.5) + NOSE_IN)
                    if (e_ - far) * sgn > -0.8: continue
                    got[sgn] = e_; XFREE.setdefault(r['name'], set()).add(j_['ctl']); audit['medians that come up to the street that crosses them'] += 1; audit['m of median between a crossing and the street across it'] += abs(far - e_); continue
                dx_, h, c_, v, sn, w_, line_ = best; tn = math.sqrt(max(0.0, 1 - sn * sn)) / sn; got[sgn] = dx_ - sgn * min(tn * h, abs(dx_ - d0) - 1.0)
                if (got[sgn] - far) * sgn > -0.8: got.pop(sgn); continue              # (nothing to speak of)
                XFREE.setdefault(r['name'], set()).add(j_['ctl'])
                e0, e1 = [(c_[0] + v[0] * t, c_[1] + v[1] * t) for t in (-(h / sn + 0.6), h / sn + 0.6)]
                if not (line_.distance(Point(e0)) < 0.7 and line_.distance(Point(e1)) < 0.7): nosegap.append([e0, e1]); XWIDE[e0] = w_
                s_ = 1.0 if (e0[0] - on_way(r, dx_, 0.0)[0][0]) ** 2 + (e0[1] - on_way(r, dx_, 0.0)[0][1]) ** 2 < (e1[0] - on_way(r, dx_, 0.0)[0][0]) ** 2 + (e1[1] - on_way(r, dx_, 0.0)[0][1]) ** 2 else -1.0   # (which of its two ends is on this roadway's side)
                rim = e0 if s_ > 0 else e1; dr = LineString(r['p']).project(Point(rim)); r.setdefault('xline', []).append(tuple(sorted((dr + sgn * (w_ / 2 / sn + 1.2), d0)))); audit['medians that come up to the crosswalk'] += 1; audit['m of median between a crossing and its crosswalk'] += abs(far - got[sgn])
            if got: new_[(a, b)] = (got.get(-1, a), got.get(1, b))
        if new_: r['open'] = [new_.get(iv, iv) for iv in r['open']]
    # A median is open, too, wherever it would lie on another street's roadway or on the paving where streets meet (a
    # street that crosses only the room between the roadways, a crossing's outline reaching across it, a ramp): it ends
    # in its round nose a metre and a half before that roadway's edge.
    xs, xo = [], []
    for (kind, pts), ri in zip(bands, bsrc):
        if kind not in (STREET, STREET_BOX): continue
        for a, b in zip(pts, pts[1:]):
            for q in valid([(a[2], a[3]), (b[2], b[3]), (b[4], b[5]), (a[4], a[5])]): xs.append(q.buffer(-TOL)); xo.append(roads[ri]['name'] or ri)
    blind_j = {j['ctl'] for j in junctions if not j['across'] and any(l['pairR'] is not None for l in j['legs'])}
    for pi_, ((kind, ring), src) in enumerate(zip(polys, psrc)):
        for q in valid(ring): xs.append(q.buffer(-TOL)); xo.append(('p', pi_) if src[0] == 'j' and src[1] in blind_j else ('j', src[1]) if src[0] == 'j' else None)
    keepx = [i for i, q in enumerate(xs) if not q.is_empty]; xtree = shapely.STRtree([xs[i] for i in keepx])
    for ri, r in enumerate(roads):
        if not r['pair'] or r['bridge'] or len(r['med']) < 2: continue
        L = r['cl'][-1]; mw = r.get('medw', MEDW); d = 0.5; extra = []
        while d < L:
            q = beside(r, d)
            if q is not None and q[0] - r['hw'] - q[1]['hw'] > -4.0:
                g = max(-4.0, min(30.0, mroom(r, d, q))); h = max(g, nosew(r, q, mw)) / 2; c = -hws(r, d, -1) - g / 2
                rims = [Point(on_way(r, d, c - h)[0]), Point(on_way(r, d, c + h)[0])]     # (across it: both its kerbs lie on that roadway — a way that runs along in the room between, a slip road, cuts it into islands instead: below)
                o0, o1 = ({xo[keepx[k]] for k in xtree.query(e, predicate='intersects')} for e in rims)
                free_ = XFREE.get(r['name'], ()); other = lambda o, there: (o[1] not in free_ if o[0] == 'j' else o in there) if isinstance(o, tuple) else (o is None or (o != r['name'] and o != ri))   # (a piece of two streets facing each other across the middle: only if it lies across both kerbs itself)
                if any(other(o, o1) for o in o0) and any(other(o, o0) for o in o1) and (h < 2.0 or any(o != r['name'] and not (isinstance(o, tuple) and o[0] == 'j' and o[1] in free_) for o in {xo[keepx[k]] for k in xtree.query(Point(on_way(r, d, c)[0]), predicate='intersects')})):   # (w46: … and across its middle: a lane to turn from on one side and a slip road on the other are no street across it)
                    if extra and extra[-1][1] >= d - 0.6: extra[-1][1] = d + 0.6
                    else: extra.append([d - 0.6, d + 0.6])
            d += 1.0
        if extra: r['open'] = r.get('open', []) + [tuple(e) for e in extra]; audit['medians opened where another roadway crosses them'] += len(extra)
    # A marked crosswalk that crosses a median — on a crossing's arm, in mid-block, by the map or by the rule — opens it
    # for its own width as one in mid-block does, asked of the median as it will be laid (both roadways' openings, and
    # those added above); and where that leaves a stub of median shorter than STUB between the gap and the next opening,
    # the stub goes too. (A T on a divided road whose crosswalk runs on across the middle: S Ocean Gate Ave.)
    for ri, r in enumerate(roads):
        if not r['pair'] or r['bridge'] or len(r['med']) < 2 or xtr is None: continue
        mw = r.get('medw', MEDW); rl = LineString(r['p']); L = r['cl'][-1]; add = []
        for xi in by_thing(xtr.query(rl.buffer(r['hw'] + 32.0)), xl):
            hitp = xl[xi].intersection(rl)
            for pt in [g for g in getattr(hitp, 'geoms', [hitp]) if g.geom_type == 'Point']:
                d = rl.project(pt); q = beside(r, d)
                if q is None or q[0] - r['hw'] - q[1]['hw'] < -4.0: continue
                g = max(-4.0, min(30.0, mroom(r, d, q))); h = max(g, nosew(r, q, mw)) / 2; c = -hws(r, d, -1) - g / 2
                (x, z), f = on_way(r, d, 0.0); rn = right(f)
                offs = [(px - x) * rn[0] + (pz - z) * rn[1] for px, pz in xl[xi].coords]
                if not (min(offs) < c - h + 0.3 and max(offs) > c + h - 0.3): continue          # (it runs across the median, kerb to kerb)
                if not any(shut(r, d + t) for t in (-XW / 2, 0.0, XW / 2)): continue           # (open there already: a crossing's opening, the other roadway's)
                a, b = d - XW / 2 - 1.2, d + XW / 2 + 1.2
                for sgn in (-1, 1):                                                 # (no stub shorter than STUB left between the gap and the next opening or the median's end)
                    e = a if sgn < 0 else b; t = 0.5
                    while t <= STUB:
                        if not 0.0 <= e + sgn * t <= L: t = 9e9; break                 # (on along the next way: not looked at)
                        if not shut(r, e + sgn * t): break
                        t += 0.5
                    if t <= STUB:
                        if sgn < 0: a = e - t
                        else: b = e + t
                add.append((a, b)); audit['medians opened for a crosswalk across them'] += 1
                qa, qb = beside(r, a), beside(r, b)                                 # (… on the other roadway too: whichever lays the median there paves the gap)
                if qa is not None and qb is not None and qa[1] is q[1] and qb[1] is q[1]: q[1]['open'] = q[1].get('open', []) + [tuple(sorted((qa[2], qb[2])))]
        if add: r['open'] = r.get('open', []) + add
    # A divided road's left edge line (yellow, California MUTCD 3B.06) runs along its median and ends at its nose: it is
    # open exactly where the median is — where either roadway has it open: a crossing, a way or another roadway across
    # it, a crosswalk — asked once all those openings are known; and at a crossing where the median is not there (the two
    # roadways come together into it, or part out of it) it stops for the crossing as the centre lines do.
    def over_link(ri, q):
        gx, gz = int(q[0] // PCELL), int(q[1] // PCELL)
        return any(rj != ri and roads[rj]['cls'].endswith('_link') and roads[rj]['layer'] == roads[ri]['layer'] and seg_dist(q, a_, b_)[0] < roads[rj]['hw'] for i in (-1, 0, 1) for j in (-1, 0, 1) for rj, a_, b_ in pgrid.get((gx + i, gz + j), ()))
    for ri in edged:
        r = roads[ri]; L = r['cl'][-1]; zs = list(r.get('open', ())) + list(r.get('xline', ())); d, o0 = 0.0, None
        zs += [(a, b) for a, b in r['cutM'] if not all(shut(r, max(0.0, min(L, a + (b - a) * t / 4))) for t in range(5))]
        while d <= L + 0.25:
            q = beside(r, min(d, L)); o = d <= L and q is not None and any(a <= q[2] <= b for a, b in q[1].get('open', ()))
            if o and o0 is None: o0 = d
            if not o and o0 is not None: zs.append((o0 - 0.25, d - 0.25)); o0 = None
            d += 0.5
        if r.get('painted'): zs = [(a, b) for a, b in r['cutM'] if b - a > 0.5]    # (w31: paint alone between the two: the line runs on to where the street is one again; only a crossing stops it)
        # (w46: nor where a lane to turn from that the map draws as a road of its own goes out over that edge, and runs beside it: the yellow line ran across its mouth, Hawthorne Boulevard's seven. Beside it a solid white line, once it has left)
        xe = -r['hw'] + r.get('inset', 0.0); d, was_, o0 = 0.0, 0, 0.0
        while d <= L + 0.25:
            o = 0 if d > L else 2 if over_link(ri, on_way(r, d, xe + 0.7)[0]) else 1 if over_link(ri, on_way(r, d, xe - 0.6)[0]) else 0
            if o != was_:
                if was_: zs.append((o0 - 0.5, d)); audit["m of a left edge open for a lane that turns off over it"] += round(d - o0, 1)
                if was_ == 1 and d - o0 >= 6.0:
                    for c0, c1 in keep(L, [(a, b) for a, b in r['cutM'] if b - a > 0.5] + [(-1.0, o0), (d, L + 1.0)], 2.0): paint(WHT, 15, r, c0, c1, xe + 0.1)
                was_, o0 = o, d
            d += 0.5
        for c0, c1 in keep(L, zs, 2.0): paint(YEL, 11, r, c0, c1, -r['hw'] + r.get('inset', 0.0) + 0.35, 'edge', kerb=-1)
    for ri, r in enumerate(roads):
        if not r['pair'] or r['bridge'] or len(r['med']) < 2: continue
        L = r['cl'][-1]; mw = r.get('medw', MEDW); ds = [m[0] for m in r['med']]; there = [shut(r, d) and not flush(r, d) for d in ds]; ok = [t and leads(r, d) for t, d in zip(there, ds)]; i = 0
        def edge(a, b, test):
            """between a (where the test holds) and b (where it does not): where it stops holding, to a few centimetres"""
            for _ in range(7):
                c = (a + b) / 2
                if test(c): a = c
                else: b = c
            return a
        def goes_on(end):
            """does the median run on past this end of the way (0 its start, 1 its end), along the roadway's next way"""
            for rj, e in ends[r['nd'][-1 if end else 0]]:
                o = roads[rj]
                if rj != ri and o['pair'] and o['oneway'] and o['name'] == r['name'] and len(o['med']) > 1 and shut(o, o['cl'][-1] if e else 0.0): return True
            return False
        def gt(d): q = beside(r, d); return max(-4.0, min(30.0, mroom(r, d, q))) if q else mw      # the room between the two roadways as they are paved
        def mid(d): return -hws(r, d, -1) - gt(d) / 2
        # where the median is open the room between the two roadways is road: paved across, from under the one round
        # end to under the other
        # (on under the median's round end: as far as its nose runs, NOSE — not half the room, which paved a wide
        # middle a whole lane's length past its nose)
        for a, b in r.get('open', ()):
            if (a, b) in r.get('drive_open', ()): continue
            a, b = max(0.0, a - min(NOSE, max(gt(max(0.0, a)), mw) / 2) - 0.5), min(L, b + min(NOSE, max(gt(min(L, b)), mw) / 2) + 0.5); run = []; d = a
            while d <= b + 1.0:
                c = min(d, b); q = beside(r, c)
                if q is not None and mroom(r, c, q) > 0.05 and leads(r, c): run.append(c)
                if (q is None or d >= b or run[-1:] != [c]) and run:
                    if len(run) >= 2:                                               # (an outline, not a strip: by a crossing the two roadways run together to a point)
                        out = [on_way(r, c, -hws(r, c, -1) - max(0.0, gt(c)) - 0.05)[0] for c in run] + [on_way(r, c, -hws(r, c, -1) + 0.05)[0] for c in reversed(run)]
                        clean = [p for k, p in enumerate(out) if math.hypot(p[0] - out[k - 1][0], p[1] - out[k - 1][1]) > 0.15]
                        if len(clean) >= 3: polys.append((STREET_BOX if r['esa'] else STREET, clean if simple(clean) else hull(clean))); psrc.append(('open', ri, r['layer']))
                    run = []
                d += 1.0
        # (w31) and where the bed is too narrow to be raised (flush) the room is road as well
        run = []; d = 0.0
        while d <= L + 0.5:
            c = min(d, L); q = beside(r, c); fl = q is not None and shut(r, c) and flush(r, c) and leads(r, c)
            if fl: run.append(c)
            if run and (not fl or d >= L):
                if len(run) >= 2:
                    a, b = max(0.0, run[0] - 0.6), min(L, run[-1] + 0.6); run = [a] + run + [b]
                    out = [on_way(r, c_, -hws(r, c_, -1) - max(0.0, gt(c_)) - 0.05)[0] for c_ in run] + [on_way(r, c_, -hws(r, c_, -1) + 0.05)[0] for c_ in reversed(run)]
                    clean = [p for k, p in enumerate(out) if math.hypot(p[0] - out[k - 1][0], p[1] - out[k - 1][1]) > 0.15]
                    if len(clean) >= 3: polys.append((STREET_BOX if r['esa'] else STREET, clean if simple(clean) else hull(clean))); psrc.append(('open', ri, r['layer'])); audit['beds too narrow to be raised, paved'] += 1
                run = []
            d += 0.5
        while i < len(ds):
            if not ok[i]: i += 1; continue
            j = i
            while j + 1 < len(ds) and ok[j + 1]: j += 1
            # an end is round where the median itself stops — not where the way ends and the median runs on along the
            # next, nor where the other roadway takes over the laying of it
            n0 = not there[i - 1] if i > 0 else not goes_on(0); n1 = not there[j + 1] if j + 1 < len(ds) else not goes_on(1)
            e0 = ds[i] if i == 0 else edge(ds[i], ds[i - 1], (lambda d: shut(r, d) and not flush(r, d)) if n0 else (lambda d: leads(r, d)))
            e1 = ds[j] if j + 1 == len(ds) else edge(ds[j], ds[j + 1], (lambda d: shut(r, d) and not flush(r, d)) if n1 else (lambda d: leads(r, d)))
            i = j + 1
            if e1 - e0 < 1.5: continue
            def half(d, e0=e0, e1=e1, n0=n0, n1=n1):
                h = max(gt(d), nosew(r, beside(r, d), mw)) / 2; t = min((d - e0) if n0 else 9e9, (e1 - d) if n1 else 9e9) / max(min(h, NOSE), 0.3)   # (its nose: blunt, its corners round)
                return h if t >= 1 else max(0.08, h * math.sqrt(1 - (1 - max(0.0, t)) ** 2))
            inside = [d for d in ds if e0 < d < e1]
            # (planted or paved by how wide the median is along the whole way — not stretch by stretch, so that where it
            # opens for a crossing does not change what it is)
            allw = [max(mw, gt(d)) for d, t in zip(ds, there) if t]; wide = (sum(allw) / len(allw) if allw else mw) >= 2.4
            h0, h1 = min(NOSE, max(gt(e0), mw) / 2), min(NOSE, max(gt(e1), mw) / 2)
            more = [d for d in inside + ([e0 + h0 * k for k in (0.06, 0.2, 0.45, 0.72, 1.0)] if n0 else []) + ([e1 - h1 * k for k in (0.06, 0.2, 0.45, 0.72, 1.0)] if n1 else []) if e0 < d < e1]
            known = (medians_known or {}).get(r['name']) or {}
            kind = (MEDIAN_MULCH if known.get('ground') == 'mulch' else MEDIAN_GREEN) if wide else MEDIAN
            band(kind, r, e0, e1, lambda d: mid(d) - half(d), lambda d: mid(d) + 0.02, more)                 # the far half: its kerb to the other roadway
            band(kind, r, e0, e1, lambda d: mid(d) - 0.02, lambda d: mid(d) + half(d), more, flip=True)      # the near half: its kerb to this one
            if len(bands) >= 2 and bsrc[-1] == bsrc[-2] == ri: halves[len(bands) - 1] = halves[len(bands) - 2] = len(bands) - 2
            audit['median m'] += e1 - e0
            if wide:                                                                # down the middle of a planted median, every 22 m (or as the place knows)
                d = e0 + 7.0
                while d < e1 - 4.0:
                    (x, z), n = frame(r, d); o = mid(d)
                    medians.append(((x + n[0] * o, z + n[1] * o), r['name']))
                    d += known.get('every', 22.0)

    # (median) a divided road's middle is opened at a crossing only where a way runs across it
    def opened_blind(j):
        if j['across']: return False
        for l in j['legs']:
            if l['pairR'] is None and l['pairL'] is None: continue
            r = l['r']; d0 = r['cl'][l['k']]
            if any(a - 1.0 <= d0 <= b + 1.0 for a, b in r.get('open', ()) if (a, b) not in r.get('drive_open', ())): return True
        return False
    audit['crossings whose middle is opened with no way across'] = sum(1 for j in junctions if opened_blind(j)); WHERE.extend(('opened, no way across', round(j['p'][0], 1), round(j['p'][1], 1)) for j in junctions if opened_blind(j))
    audit['crossings'] = len(junctions); audit['signals'] = sum(1 for j in junctions if j['signal'])
    audit['stops'] = sum(1 for j in junctions for l in j['legs'] if l.get('ctl') == 'stop')
    # what must hold of any street laid out by these rules
    audit['limit lines inside a crosswalk'] = sum(1 for j in junctions for l in j['legs'] if l['stopd'] is not None and not l.get('unpainted') and 'slant' not in l and any(mk and d + XW / 2 + 0.9 > l['stopd'] for d, mk in l['xw']))      # (w43: one that lies askew is measured where it lies, below)
    audit['crosswalks at a crossing nobody stops at'] = sum(1 for j in junctions if not j['signal'] and not j['mapped'] and any(l.get('synth') for l in j['legs']))
    bare_ = [j for j in junctions if j['signal'] and not any(l.get('synth') or any(mk for _, mk in l['xw']) for l in j['legs'])]; audit['signals without a crosswalk'] = len(bare_); audit['signals without a crosswalk, at'] = [[round(j['p'][0], 1), round(j['p'][1], 1)] for j in bare_]; WHERE.extend(('signal without a crosswalk', round(j['p'][0], 1), round(j['p'][1], 1)) for j in bare_)
    audit['corners whose outline crosses itself'] += 0; audit['corners joined to the kerbs where they really end'] += 0; audit['corners left pointed (an arm curves away)'] += 0; audit['crossings paved out to their outermost points'] += 0; audit['crossings paved as the union of their roadways'] += 0
    audit['islands'] += 0; audit['streets with cars at the kerb m'] = round(sum(r['cl'][-1] for r in roads if any(d in 'pq' for d, _ in r['prof']) and not r['bridge']))
    # Where the map has a surface lot between the two roadways of a divided road, the middle there is that lot: paved,
    # its aisles and stalls as any lot's, and the median only round it — kerbed where it meets the lot, its ends round
    # (Hawthorne Blvd through Lawndale). The lot's ground is its outline and the aisles that run in it.
    lots = []                                                                      # the map's surface lots
    for wid in sorted(W.ways):
        tg, nd = W.ways[wid]
        if tg.get('amenity') != 'parking' or tg.get('parking') in ('multi-storey', 'underground', 'rooftop') or len(nd) < 4 or nd[0] != nd[-1]: continue
        lots += valid([W.xz[m] for m in nd if m in W.xz])
    ltree = shapely.STRtree(lots) if lots else None; lotg = list(lots)
    for sv in service:
        if sv.get('kind') != 'parking_aisle' or len(sv['p']) < 2 or ltree is None: continue
        ln_ = LineString(sv['p']); ids = ltree.query(ln_.buffer(sv['hw'] + 5.1), predicate='intersects')
        if not len(ids): continue
        lotg.append(ln_.buffer(sv['hw'], cap_style='flat')); near_ = shapely.union_all([lots[i] for i in by_thing(ids, lots)])
        for sd in (1, -1):                                                         # (… and a row of stalls along it where that row lies mostly in the lot: world.py parks them hw + 2.55 out)
            zone = ln_.buffer(sd * (sv['hw'] + 5.1), single_sided=True, cap_style='flat')
            if zone.area > 0 and zone.intersection(near_).area > 0.3 * zone.area: lotg.append(zone)
    corner_ends(marks, msrc, roads, jat, audit)
    edges_meet(marks, msrc, roads, audit)
    nose_lines(marks, msrc, roads, audit)
    for kind, n, where in yellow_crossings(marks, msrc, roads, jat):
        audit['yellow lines that cross: ' + kind] += n; WHERE.extend(('yellow lines cross: ' + kind, round(q[0], 1), round(q[1], 1)) for q in where)
    for kind in YELLOW_FAULTS: audit['yellow lines that cross: ' + kind] += 0                     # (the faults: none; the checks hold them to it)
    RW = roadway_first(roads, bands, bsrc, polys, psrc, corners, csrc, figures, fsrc, audit, halves, decks, lotg, [line for line, style in xings] + nosegap, XFREE)   # (decks: a ramp's deck where it lies on the ground — world.py, bridges — is roadway too, not drawn here)
    clear_feet(turns, RW, polys, psrc, audit)
    ramp_foot(turns, RW, audit)
    if lotg:                                                                       # (no tree down the middle where the middle is a lot)
        LG = shapely.union_all(lotg).buffer(1.0); n0 = len(medians)
        medians[:] = [m for m in medians if not LG.contains(Point(*m[0]))]; audit['median trees left out of a lot'] += n0 - len(medians)
    # (median) what is laid in the middle of the divided roads, against the lots the map has and the crosswalks
    quad = lambda a, b: valid([(a[2], a[3]), (b[2], b[3]), (b[4], b[5]), (a[4], a[5])])
    beds = [q for kind, ring, runs in RW['walks'] if kind in (MEDIAN_GREEN + 10, MEDIAN_MULCH + 10) for q in valid(ring)] \
         + [q for kind, pts in RW['bands'] if kind in (MEDIAN_GREEN, MEDIAN_MULCH) for a, b in zip(pts, pts[1:]) for q in quad(a, b)]
    raised = [q for kind, ring, runs in RW['walks'] if kind in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH) for q in valid(ring)] \
           + [q for kind, pts in RW['bands'] if kind in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH) for a, b in zip(pts, pts[1:]) for q in quad(a, b)]
    if XM:                                                                         # (w43) a crosswalk laid as read goes from kerb to kerb where it lies now: near the crossing the round corners make the road wider, the more the further it lies from where the map has it, by three metres at most
        rq = [q for kind, pts in RW['bands'] if kind in (STREET, STREET_BOX) for a, b in zip(pts, pts[1:]) for q in quad(a, b)] + [q for kind, ring in polys for q in valid(ring)]; rt = shapely.STRtree(rq)
        for m0, n, R_ in XM:
            for mi in range(m0, m0 + n):
                kd, w, P_ = marks[mi]; f0, f1 = unit(P_[0][0] - P_[1][0], P_[0][1] - P_[1][1]), unit(P_[-1][0] - P_[-2][0], P_[-1][1] - P_[-2][1]); far_ = LineString([(P_[0][0] + f0[0] * R_, P_[0][1] + f0[1] * R_), *P_, (P_[-1][0] + f1[0] * R_, P_[-1][1] + f1[1] * R_)])
                g = far_.intersection(shapely.union_all([rq[i].buffer(0.12) for i in rt.query(far_, predicate='intersects')])); g = [h for h in getattr(g, 'geoms', [g]) if h.geom_type == 'LineString' and h.length > 1.0]; c_ = LineString(P_).interpolate(0.5, normalized=True)
                if not g: continue
                h = min(g, key=lambda h: h.distance(c_)); L_ = h.length; was = LineString(P_).length
                if L_ > 3.0 and abs(L_ - was) > 0.1: h = shapely.ops.substring(h, 0.2, L_ - 0.2); marks[mi] = (kd, w, [tuple(q) for q in h.coords]); audit['crosswalks laid as read, their ends brought to the kerb'] += 1
    xg_ = [LineString(line).buffer(XWIDE.get(tuple(line[0]), XW) / 2 - 0.05, cap_style='flat') for line, _ in xings]; xt_ = shapely.STRtree(xg_) if xg_ else None
    for li, (a, b, d, ri_, sl_, pt_) in enumerate(LIMS):
        if xt_ is None or not pt_ or not len(xt_.query(LineString([a, b]), predicate='intersects')): continue
        for room, step in [(q, 0.25 * k) for q in (0.9, 0.35) for k in range(1, 29)]:      # (w45: a limit line where the one was read and the other laid by the rule: the line goes back along its arm till it is clear of the crosswalk)
            a2, b2 = (a[0] + d[0] * step, a[1] + d[1] * step), (b[0] + d[0] * step, b[1] + d[1] * step)
            if len(xt_.query(LineString([a2, b2]).buffer(room, cap_style='flat'), predicate='intersects')): continue
            mi = next((i for i, m_ in enumerate(marks) if m_[0] == WHT and m_[1] == 30 and len(m_[2]) == 2 and m_[2][0] == a and m_[2][1] == b), None)
            if mi is None: continue
            marks[mi] = (WHT, 30, [a2, b2]); LIMS[li] = (a2, b2, d, ri_, sl_, pt_); LIML[li]['stopd'] += step; audit['limit lines set back out of a crosswalk'] += 1; break
        else: audit['limit lines inside a crosswalk'] += 1; WHERE.append(('limit line in a crosswalk', round((a[0] + b[0]) / 2, 1), round((a[1] + b[1]) / 2, 1)))
    askew = [q for q in LIMS if q[4]]                                              # (w43) where a limit line lies askew the lines between the lanes end at it, each at its own place
    if askew:
        G_ = collections.defaultdict(list)
        for q in askew:
            for x_ in range(int(min(q[0][0], q[1][0]) // 10) - 1, int(max(q[0][0], q[1][0]) // 10) + 2):
                for z_ in range(int(min(q[0][1], q[1][1]) // 10) - 1, int(max(q[0][1], q[1][1]) // 10) + 2): G_[(x_, z_)].append(q)
        for mi, (kd, w, P_) in enumerate(marks):
            if w >= 25 or kd in (BARS, BARS_YEL) or len(P_) < 2: continue
            for e_ in (0, 1):
                Q_ = P_ if e_ else P_[::-1]; p = Q_[-1]; f_ = unit(p[0] - Q_[-2][0], p[1] - Q_[-2][1]); best = None
                for a, b, d, _, _, _ in G_.get((int(p[0] // 10), int(p[1] // 10)), ()):
                    if f_[0] * d[0] + f_[1] * d[1] > -0.85: continue
                    v_ = (b[0] - a[0], b[1] - a[1]); den = cross2(f_, v_)
                    if abs(den) < 1e-6: continue
                    t_ = cross2((a[0] - p[0], a[1] - p[1]), v_) / den; u_ = cross2((a[0] - p[0], a[1] - p[1]), f_) / den
                    if -0.06 <= u_ <= 1.06 and -9.0 < t_ < 9.0 and (best is None or abs(t_) < abs(best)): best = t_
                if best is None or abs(best) < 0.1: continue
                if best > 0: Q_ = list(Q_[:-1]) + [(p[0] + f_[0] * best, p[1] + f_[1] * best)]
                else:
                    cq = lens(Q_)
                    if cq[-1] + best < 1.0: continue
                    Q_ = sub(Q_, cq, 0.0, cq[-1] + best)
                P_ = Q_ if e_ else Q_[::-1]; audit['lane lines ended at a limit line askew'] += 1
            marks[mi] = (kd, w, P_)
    yi = [i for i, m_ in enumerate(marks) if m_[0] in (YEL, YEL_LONG, YEL_DASH) and m_[1] < 25 and len(m_[2]) >= 2]; yl = [LineString(marks[i][2]) for i in yi]; yt = shapely.STRtree(yl) if yl else None; twice = set()   # (w46: a piece of a yellow line that lies all its length on another one — two ways' left edges, the one running on over the other's: drawn once)
    for i, g in enumerate(yl):
        if g.length < 12.0 and any(j != i and j not in twice and marks[yi[j]][0] == marks[yi[i]][0] and yl[j].length >= g.length and yl[j].buffer(0.07).covers(g) for j in yt.query(g, predicate='dwithin', distance=0.07)): twice.add(i)
    if twice: gone_ = {yi[i] for i in twice}; marks[:] = [m_ for i, m_ in enumerate(marks) if i not in gone_]; audit['yellow lines drawn twice, one of the two left out'] += len(gone_)
    for _ in range(3):                                                              # (w45) two yellow lines that cross within a few metres of an end of one of them — a double line's two, each read by itself, run together before a limit line —: that end is taken off, a hand short of the other
        yi = [i for i, m_ in enumerate(marks) if m_[0] in (YEL, YEL_LONG, YEL_DASH) and m_[1] < 25 and len(m_[2]) >= 2]; yl = [LineString(marks[i][2]) for i in yi]; yt = shapely.STRtree(yl) if yl else None; done = 0; touched = set()
        for i, g in enumerate(yl):
            for j in (yt.query(g, predicate='crosses') if yt is not None else ()):
                if j <= i or i in touched or j in touched: continue
                x_ = g.intersection(yl[j]); x_ = next((q for q in getattr(x_, 'geoms', [x_]) if q.geom_type == 'Point'), None)
                if x_ is None: continue
                c = [(min(d_, l_.length - d_), k, d_, l_) for k, l_ in ((i, g), (j, yl[j])) for d_ in (l_.project(x_),)]
                if min(c[0][0], c[1][0]) <= 0.25: continue
                tail, k, d_, l_ = min(c, key=lambda q: q[0])
                if tail > 9.0 or l_.length - tail < 1.0: continue
                h = shapely.ops.substring(l_, d_ + 0.15, l_.length) if d_ < l_.length / 2 else shapely.ops.substring(l_, 0.0, d_ - 0.15)
                if h.geom_type != 'LineString' or h.length < 0.5: continue
                kd, w, _p = marks[yi[k]]; marks[yi[k]] = (kd, w, [tuple(q) for q in h.coords]); touched.add(k); done += 1
        audit['yellow lines cut where they ran across another at their end'] += done
        if not done: break
    btree = shapely.STRtree(beds) if beds else None; rtree = shapely.STRtree(raised) if raised else None
    def on_bed(x, z, deg):
        """how much of a parked car (its middle, the way its nose points) stands on a planted bed, m²"""
        if btree is None: return 0.0
        c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg)); L, H = 2.35, 0.9
        g = Polygon([(x + c * u - s_ * v, z + s_ * u + c * v) for u, v in ((-L, -H), (L, -H), (L, H), (-L, H))])
        ids = btree.query(g, predicate='intersects')
        return g.intersection(shapely.union_all([beds[i] for i in ids])).area if len(ids) else 0.0
    if btree is not None and lots:
        audit['m2 of planted bed inside a mapped lot'] = round(sum(L_.intersection(shapely.union_all([beds[i] for i in btree.query(L_, predicate='intersects')])).area for L_ in lots if len(btree.query(L_, predicate='intersects'))), 1)
    blocked = []
    for line, style in xings:
        g = LineString(line).buffer(XWIDE.get(tuple(line[0]), XW) / 2, cap_style='flat')
        ids = rtree.query(g, predicate='intersects') if rtree is not None else []
        if len(ids) and g.intersection(shapely.union_all([raised[i] for i in ids])).area > 0.3: blocked.append(line)
    audit['marked crosswalks with a bed or a kerb across them'] = len(blocked)
    WHERE.extend(('crosswalk blocked by a median', round((l[0][0] + l[-1][0]) / 2, 1), round((l[0][1] + l[-1][1]) / 2, 1)) for l in blocked)
    # (round 7) what is planted down a median or on an island stands on its bed: a spot no raised outline holds any more
    bedless = [((x, z), nm) for (x, z), nm in medians if rtree is None or not any(raised[i].distance(Point(x, z)) < 0.05 for i in rtree.query(Point(x, z).buffer(0.05)))]   # (on the line between an island's two halves it is on both)
    if PARKWAYS:                                                                  # (round 9, sides) a piece of grass strip on a roadway (the walk there was cut by it) is left out, counted
        rq = [q for kind, pts in RW['bands'] if kind in (STREET, STREET_BOX) for a, b in zip(pts, pts[1:]) for q in quad(a, b)] + [q for kind, ring in polys for q in valid(ring)]
        rt = shapely.STRtree([q.buffer(-0.05) for q in rq]) if rq else None; kept = []
        for kd, pts in PARKWAYS:
            run = []
            for a, b in zip(pts, pts[1:]):
                qs = quad(a, b); bad = rt is not None and any(len(rt.query(q, predicate='intersects')) for q in qs)
                if bad:
                    audit['grass strips: pieces on a roadway left out'] += 1
                    if len(run) > 1: kept.append((kd, run))
                    run = []
                else: run = (run or [a]) + [b]
            if len(run) > 1: kept.append((kd, run))
        PARKWAYS[:] = kept; audit['grass strips m'] = round(sum(lens([(p[2], p[3]) for p in q])[-1] for _, q in kept), 1)
        for kd, q in kept:
            if kd != LAWN: audit['strips between kerb and walk, not grass (%s) m' % (STRIP_NAMES[kd & 31] + (', round ends' if kd & 32 else ''))] += round(lens([(p[2], p[3]) for p in q])[-1], 1)
    return dict(bands=RW['bands'], polys=polys, parkways=PARKWAYS, corners=RW['corners'], walks=RW['walks'], marks=marks, figures=RW['figures'], poles=poles, signs=signs, medians=medians, junctions=junctions, jat=jat, legat=legat, sides=sides, msrc=msrc, audit=audit, use=use, hwf=hwf, steps=steps, car_clear=RW['car_clear'], on_bed=on_bed, bedless=bedless)

def stretch_audit(roads, jnode_of):
    """(round 7) the stretch rule's audits, each a list of places [(x, z)]: a kerb that steps sideways by more than
    0.3 m where one way of a street goes on as the next away from a crossing (its drawn kerb: hw either side of the
    line, the taper between); a lane narrower than 2.7 m or wider than 4.5 m (Caltrans HDM 301.1, read: 12 ft lanes,
    11 ft allowed in town at 40 mph or less; 2.7 m = 9 ft, the narrowest the round's brief allows); a driven lane whose
    middle is not inside its roadway's paving"""
    use = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        for n in (r['nd'][0], r['nd'][-1]): use[n].append(ri)
    out = {'kerb steps > 0.3 m between two ways of one street away from a crossing': [], 'lanes narrower than 2.7 m or wider than 4.5 m': [],
           "driven lanes whose middle is not inside their roadway's paving": [], 'kerb steps at a seen widening': []}
    for ri, r in enumerate(roads):
        if r['bridge'] or r['cls'].startswith('motorway') or r['cls'].endswith('_link') or r.get('esa'): continue
        mid = at(r['p'], r['cl'], r['cl'][-1] / 2)[0]
        e = lane_edges(r); P = r['prof']
        for i, (d, _) in enumerate(P):
            if d in 'pqms': continue
            w = e[i + 1] - e[i]
            if not 2.7 <= w <= 4.5: out['lanes narrower than 2.7 m or wider than 4.5 m'].append(mid)
            if abs((e[i] + e[i + 1]) / 2) > r['hw'] - 0.3: out["driven lanes whose middle is not inside their roadway's paving"].append(mid)
        for e_, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
            if r['onr'][e_] is None or r['onr'][e_][0] < ri or n in jnode_of or not r['name']: continue
            o = roads[r['onr'][e_][0]]
            if o['bridge']: continue
            # (round 7, oneway) the kerbs as drawn, each edge on its own in this way's frame; a divided road's roadway has
            # its outer kerb only — its left edge is the median's, which narrows to a nose beside a pocket cut into it
            sr, so = r.get('sh', 0.0), o.get('sh', 0.0) if r['onr'][e_][1] != e_ else -o.get('sh', 0.0)
            dr = abs((sr + r['hw']) - (so + o['hw'])); dl = abs((sr - r['hw']) - (so - o['hw']))
            if max(dr, 0.0 if (ONEWAY and r.get('pair') and o.get('pair')) else dl) <= 0.3: continue
            sa, sb = lane_split(r['prof'], r['oneway']), lane_split(o['prof'], o['oneway'])
            if r.get('wsrc') == o.get('wsrc') == 'seen' or (sa[3] != sb[3] and (r['oneway'] or sa[1] != sb[1])): continue   # (a measured change; a real change of lanes on both sides — or, one-way, of its through lanes)
            if r.get('seen_pair') or o.get('seen_pair'):                           # (round 8, lines3) where a seen pair's stretch ends: the street really changes width there (tapered) — counted apart, not a fault
                out['kerb steps at a seen widening'].append(r['p'][0 if e_ == 0 else -1]); continue
            out['kerb steps > 0.3 m between two ways of one street away from a crossing'].append(r['p'][0 if e_ == 0 else -1])
    return out


def clear_feet(turns, RW, polys, psrc, audit):
    """An island the rules left in the middle of a crossing, most of it where a car turns onto a ramp at ground level or off it (ramp_foot's way), is roadway: Cabrillo Avenue's link into Cravens
    Avenue at Carson Street, 13 m² between the two."""
    rooms = [LineString(c['path']).buffer(0.9, cap_style='flat') for c in turns if c['lay'] == 0]
    if not rooms: return
    tree = shapely.STRtree(rooms); left = []
    for w in RW['walks']:
        if w[0] % 10 in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH):
            q = shapely.union_all(valid(w[1])); ids = tree.query(q, predicate='intersects') if not q.is_empty else []
            if len(ids) and q.intersection(shapely.union_all([rooms[i] for i in ids])).area > 0.5 * q.area:
                polys.append((STREET, list(w[1]))); psrc.append(('foot', len(polys), 0)); audit["islands under a turn onto or off a ramp, laid as roadway"] += 1; WHERE.append(("island under a ramp's turn", round(q.centroid.x, 1), round(q.centroid.y, 1))); continue
        left.append(w)
    RW['walks'][:] = left

RAMP_ROOMS = []                                                                    # (for whoever looks: each ramp's foot's room, what lay in it, where)
def ramp_foot(turns, RW, audit):
    """A ramp's foot is roadway: where a link meets a street at ground level, the way a car turns round the corner
    between them — from the kerb lane of the one to the kerb lane of the other, a car's width (0.9 m each side of its
    middle, 1.5 m in from the kerb) — crosses no walk, kerb, apron, median or island. Counted over the whole map."""
    quad = lambda a, b: valid([(a[2], a[3]), (b[2], b[3]), (b[4], b[5]), (a[4], a[5])])
    things = [q for kind, ring, runs in RW['walks'] for q in valid(ring)] + [q for kerb, back in RW['corners'] for q in valid(kerb + back)] \
           + [q for kind, pts in RW['bands'] if kind not in (STREET, STREET_BOX, GUTTER) for a, b in zip(pts, pts[1:]) for q in quad(a, b)]
    tree = shapely.STRtree(things) if things else None; n = 0; m2 = 0.0; seen = 0
    for c in turns:
        if c['lay'] != 0 or tree is None: continue                              # (at ground level: a deck's own ends are the bridges')
        seen += 1; room = LineString(c['path']).buffer(0.9, cap_style='flat')
        ids = tree.query(room, predicate='intersects')
        a = room.intersection(shapely.union_all([things[i] for i in ids])).area if len(ids) else 0.0
        RAMP_ROOMS.append((room, a, c['P']))
        if a > 0.1: n += 1; m2 += a; WHERE.append(("raised thing on a ramp's foot", round(c['P'][0], 1), round(c['P'][1], 1)))
    audit["turns onto or off a ramp at ground level that run over a walk, kerb or island"] = n
    audit["m2 of walk, kerb or island under a turn onto or off a ramp at ground level"] = round(m2, 1)
    audit["turns onto or off a ramp at ground level looked at"] = seen


# ── the roadway comes first ──
# Nothing that is not roadway lies on a roadway of its own layer: no walk, kerb, apron, median or island, no corner of a
# walk, no pad — of this street or another, nor a painted figure of another street, nor a parked car. The roadway is
# every street's paving (where a median stands in from a roadway's left edge, less that), the paving where streets meet
# and where a median is open. A strip that lies on it is cut there: what is left of that stretch goes to the tiles as an
# outline (`walks`) whose edges on the roadway are kerbs, the rest of the strip stays a strip.
TOL = 0.06                                              # what lies within this of a roadway's edge is on it only by the rounding of the lines
ISLE_CELL = 500.0                                       # m: the windows in which the room between two roadways that run close is looked for
ISLE_MARGIN = 200.0                                     # m: … each with the roadway's pieces this far round it
SLICE = 1.0                                             # a strip that lies on a roadway is looked at a metre at a time

# ── what the streets make depends on the things themselves, never on an order ──
# Wherever the streets' code merges, unions or walks the results of a spatial query, it does so in an order that
# depends only on the things themselves — their own geometry — never on a search index built over the whole map nor
# on a position in a list, both of which shift when something far away changes; and an outline is made canonical
# (where its ring starts) before it is simplified. What is worked out of the roadway as a whole (the room between two
# roadways that run close) is worked out window by window over the pieces near each, not over the whole map at once.
# (Order audit, round 6 worker `order`: a 2 m way cut off at Hawthorne Blvd × I-105 turned three medians by 169th St,
# 6 km away — the room between the roadways came out of one union and one buffer of the whole map's roadway, whose
# vertices there changed from 50 to 47 with nothing near them changed, and the median's ring started elsewhere.)
def gkey(g):
    """a key of a geometry that is the geometry's own: its box, then its coordinates"""
    return (g.bounds, g.wkb)

def by_thing(ids, geoms):
    """the indices a spatial query returned, in the order of the things themselves"""
    return sorted((int(i) for i in ids), key=lambda i: gkey(geoms[i]))

def canon(p):
    """an outline with its ring started where its own coordinates say (shapely.normalize), not where an operation left it"""
    return shapely.normalize(p)

def polys_of(g):
    """the polygons in a geometry"""
    if g is None or g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    if hasattr(g, 'geoms'): return [p for q in g.geoms for p in polys_of(q)]
    return []

def valid(ring):
    """the polygons of an outline, however it is drawn (an outline that crosses itself: the parts it encloses)"""
    if len(ring) < 3: return []
    g = Polygon(ring)
    return [p for p in polys_of(g if g.is_valid else shapely.make_valid(g)) if p.area > 1e-6]

def no_holes(p):
    """a polygon with holes cut into pieces without (the tiles' outlines have none): split across each hole's middle"""
    if not p.interiors: return [p]
    c = p.interiors[0].centroid; x0, z0, x1, z1 = p.bounds
    halves = [shapely.box(x0 - 1, z0 - 1, c.x, z1 + 1), shapely.box(c.x, z0 - 1, x1 + 1, z1 + 1)]
    parts = [part for h in halves for part in polys_of(p.intersection(h))]
    if any(part.area > p.area - 1e-6 for part in parts):                          # (a line through the hole's centroid that misses the hole: through a point inside it)
        c = Polygon(p.interiors[0]).representative_point()
        halves = [shapely.box(x0 - 1, z0 - 1, c.x, z1 + 1), shapely.box(c.x, z0 - 1, x1 + 1, z1 + 1)]
        parts = [part for h in halves for part in polys_of(p.intersection(h))]
        if any(part.area > p.area - 1e-6 for part in parts): return [Polygon(p.exterior)]
    return [q for part in parts for q in no_holes(part) if q.area > 1e-4]

YELLOW = (YEL, YEL_DASH, YEL_LONG)
YELLOW_FAULTS = ("a divided road's two left edges", "a crossover's centre line across a median's edge", 'a left edge across the centre line of the way it joins', 'other')
DOUBLE = 0.24                                          # the two lines of a double yellow line, middle to middle

NOSES = []
NOSE_LINES = __import__('os').environ.get('NOSE_LINES', '1') == '1'
NOSE_Z = 20.0                                           # m: along the two-way street, from the point where the map's ways part, over which its double yellow parts round the median's nose (GUESSED: CA MUTCD 2014 3B.10 / Figure 3B-15, approach markings for an obstruction — from memory, not read)
def nose_lines(marks, msrc, roads, audit):
    """(round 8, lines2; the conductor's direction, 9/12) Where a two-way street opens into the two one-way roadways of a
    divided pair round a median's nose (or the pair closes into one street), the centre line's two yellow lines PART
    round the nose: each runs on, in one smooth line, into the left edge line of its own roadway — the west line into
    the roadway on the west, and so on. What the rules before painted there (the two edge lines stopped at the point,
    short pieces past it, the two-way's double yellow fanning out over NOSE_Z) is taken away inside the zone: the
    two-way's strip from the point to NOSE_Z along it, and 3 m round the point. One rule for every such place."""
    for a, b, t, k, sgn, P in NOSES:
        if roads[a].get('painted') and roads[b].get('painted'): continue           # (w31: no nose there, and their lines run on into the street's two)
        keep_m, keep_s = list(marks), dict(msrc)                                   # (to put back if the parted lines would cross a line)
        T = roads[t]; d0 = T['cl'][k]; L = T['cl'][-1]
        Z = min(NOSE_Z, (L - d0) if sgn > 0 else d0)
        if Z < 6.0: audit['pair beginnings: two-way way too short to part the yellows'] += 1; continue
        seg = sub(T['p'], T['cl'], min(d0, d0 + sgn * Z), max(d0, d0 + sgn * Z))
        if len(seg) < 2: continue
        zone = LineString(seg).buffer(T['hw'] + 0.5, cap_style=2).union(Point(P).buffer(3.0))
        mine = [i for i in sorted(msrc) if msrc[i][0] in (a, b, t) and marks[i][0] in YELLOW and len(marks[i][2]) >= 2]
        for i in mine:
            g = LineString(marks[i][2])
            if not g.intersects(zone): continue
            rest = g.difference(zone); parts = [list(q.coords) for q in getattr(rest, 'geoms', [rest]) if not q.is_empty and q.geom_type == 'LineString' and q.length >= 0.6]
            ty, wcm, _ = marks[i]; marks[i] = (ty, wcm, parts[0] if parts else [])
            for u in parts[1:]: msrc[len(marks)] = msrc[i]; marks.append((ty, wcm, u))
        ends = lambda ri, role, lim: [(q, nb) for i in sorted(msrc) if msrc[i][0] == ri and msrc[i][1] == role and marks[i][0] == YEL and len(marks[i][2]) >= 2
                                      for q, nb in ((marks[i][2][0], marks[i][2][1]), (marks[i][2][-1], marks[i][2][-2])) if math.dist(q, P) <= lim]
        Pe = [min(ends(ri, 'edge', 8.0), key=lambda e: math.dist(e[0], P), default=None) for ri in (a, b)]
        Qe = sorted(ends(t, 'centre', Z + 4.0), key=lambda e: math.dist(e[0], P))[:2]
        if None in Pe or len(Qe) < 2: audit['pair beginnings: lines not found to part'] += 1; continue
        (fx, fz) = at(T['p'], T['cl'], d0 + sgn * min(Z, 2.0))[0]; dv = unit(fx - P[0], fz - P[1])     # (along the two-way street, away from the point)
        side = lambda q: (q[0] - P[0]) * dv[1] - (q[1] - P[1]) * dv[0]
        Pe.sort(key=lambda e: side(e[0])); Qe.sort(key=lambda e: side(e[0]))
        new = []
        for (p0, n0), (q1, n1) in zip(Pe, Qe):
            t0 = unit(p0[0] - n0[0], p0[1] - n0[1]); t1 = unit(n1[0] - q1[0], n1[1] - q1[1]); D = math.dist(p0, q1)
            m = max(4, int(D))
            pts = []
            for j in range(m + 1):
                u = j / m; h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
                pts.append((h00 * p0[0] + h10 * D * t0[0] + h01 * q1[0] + h11 * D * t1[0], h00 * p0[1] + h10 * D * t0[1] + h01 * q1[1] + h11 * D * t1[1]))
            new.append(rdp(pts, 0.03))
        G = [LineString(u) for u in new]; bad = G[0].distance(G[1]) < 0.15
        if not bad:                                                                # (no parted line may cross another line, except where it meets one at its ends)
            box_ = G[0].union(G[1]).buffer(0.5)
            for i in range(len(marks)):
                ty_, w_, P_ = marks[i]
                if len(P_) < 2 or ty_ in (BARS, BARS_YEL) or w_ >= 30: continue
                h = LineString(P_)
                if not h.intersects(box_): continue
                for g in G:
                    x = g.intersection(h)
                    if x.is_empty: continue
                    for q in (getattr(x, 'geoms', None) or [x]):
                        q = q.representative_point() if q.geom_type != 'Point' else q
                        if min(Point(c).distance(q) for c in (g.coords[0], g.coords[-1])) > 0.6: bad = True
        if bad:
            marks[:] = keep_m; msrc.clear(); msrc.update(keep_s); audit['pair beginnings: yellows not parted (they would cross a line)'] += 1; continue
        for u in new: msrc[len(marks)] = (t, 'centre'); marks.append((YEL, 11, u))
        audit['pair beginnings and ends: the double yellow parted round the nose'] += 1
    kept = [k for k in range(len(marks)) if len(marks[k][2]) >= 2]
    src = {n: msrc[k] for n, k in enumerate(kept) if k in msrc}; marks[:] = [marks[k] for k in kept]; msrc.clear(); msrc.update(src)

def edges_meet(marks, msrc, roads, audit):
    """Where the two roadways of a divided road come together, or run on touching, with no median between them (a V the
    map draws where its median has ended, two roadways laid over each other), their left edge lines — yellow, each on
    its own roadway's left — would pass each other. They never cross: where they come closer than a double line they
    run as one double yellow line down the middle between them (California MUTCD 3B.01: opposite traffic is parted by
    a double yellow line), and past the point where they would cross they end — each would lie on the other's lanes.
    An edge line that meets the centre line of the street it runs into (a roadway joining a two-way road) ends where it
    meets it. Each line is judged against the others as they were painted; the other roadway lies to its left."""
    idx = [i for i in sorted(msrc) if msrc[i][1] == 'edge' and marks[i][0] in YELLOW and len(marks[i][2]) >= 2]
    yel = [i for i in sorted(msrc) if marks[i][0] in YELLOW and len(marks[i][2]) >= 2]
    G = {i: LineString(marks[i][2]) for i in yel}; order = list(G); tree = shapely.STRtree([G[i] for i in order])
    new = {}
    for i in idx:
        r = roads[msrc[i][0]]; g = G[i]
        near = [order[k] for k in by_thing(tree.query(g, predicate='dwithin', distance=DOUBLE + 0.06), [G[i] for i in order])]
        near = [j for j in near if j != i and roads[msrc[j][0]]['name'] == r['name'] and msrc[j][0] != msrc[i][0] and msrc[j][1] in ('edge', 'centre', 'twltl', 'island')]
        if not near: continue
        # (the other lines as whole lines: one roadway's ways one after another are one line, so that where one way
        # follows the next nothing is taken for an end)
        groups = collections.defaultdict(list)
        for j in near: groups['edge' if msrc[j][1] == 'edge' else 'centre', round(roads[msrc[j][0]]['hw'], 1)].append(G[j])
        near = []
        for (role, hw), gs in groups.items():
            U = shapely.line_merge(shapely.union_all(gs)) if len(gs) > 1 else gs[0]
            near += [(role, hw, h) for h in getattr(U, 'geoms', [U])]
        n = max(2, int(math.ceil(g.length / 0.5))); pts = [g.interpolate(g.length * k / n) for k in range(n + 1)]
        out, runs, changed = [], [], False
        for k, p in enumerate(pts):
            a, b = pts[max(0, k - 1)], pts[min(n, k + 1)]; t = unit(b.x - a.x, b.y - a.y); lf = (t[1], -t[0])      # (its left: right() turned round)
            q, drop = (p.x, p.y), False
            for role, hw, h in near:
                tj = h.project(p); c = h.interpolate(tj); dist = c.distance(p); end = (tj < 1e-6 or tj > h.length - 1e-6) and not h.is_ring
                if dist > 3.0 or (end and (role != 'edge' or dist >= DOUBLE)): continue                           # (not beside it here: past its end — but an edge that ends right by this one is still met)
                sd = math.copysign(dist, (c.x - p.x) * lf[0] + (c.y - p.y) * lf[1])                            # how far the other line lies to its left
                if role == 'edge':
                    u, v = h.interpolate(max(0.0, tj - 1.0)), h.interpolate(min(h.length, tj + 1.0))
                    if (v.x - u.x) * t[0] + (v.y - u.y) * t[1] > 0.87 * math.hypot(v.x - u.x, v.y - u.y): continue   # (not one going on along the same way: the other roadway's, whose traffic comes the other way or turns back)
                    if -2 * hw < sd < -DOUBLE: drop = True                                                       # (past it: on the other roadway's lanes)
                    elif sd < DOUBLE and sd >= -DOUBLE: m = ((p.x + c.x) / 2, (p.y + c.y) / 2); q = (m[0] - lf[0] * DOUBLE / 2, m[1] - lf[1] * DOUBLE / 2)
                elif sd < DOUBLE / 2 and sd > -2 * hw: drop = True                                               # (into the centre line of the way it joins)
            changed = changed or drop or q != (p.x, p.y)
            if drop:
                if len(out) >= 2: runs.append(out)
                out = []
            else: out.append(q)
        if len(out) >= 2: runs.append(out)
        runs = [rdp(u, 0.03) for u in runs if sum(math.dist(u[m], u[m + 1]) for m in range(len(u) - 1)) >= 0.6]
        if not changed: continue                                                   # (untouched: kept as painted)
        new[i] = runs; audit['yellow edge lines led into a double line or ended where they meet'] += 1
    for i, runs in new.items():
        ty, wcm, _ = marks[i]
        if runs: marks[i] = (ty, wcm, runs[0])
        else: marks[i] = (ty, wcm, [])
        for u in runs[1:]: msrc[len(marks)] = msrc[i]; marks.append((ty, wcm, u))
    kept = [k for k in range(len(marks)) if len(marks[k][2]) >= 2]                    # (a line with nothing left of it goes)
    src = {n: msrc[k] for n, k in enumerate(kept) if k in msrc}; marks[:] = [marks[k] for k in kept]; msrc.clear(); msrc.update(src)

def corner_ends(marks, msrc, roads, jat, audit):
    """Where a street turns a corner and nothing crosses it — two ways that end in one point which is no crossing —, each way's yellow lines end where the other's side begins: the line that
    halves the corner. (Abalone Avenue has a middle lane, 214th Street round the corner none: its right-hand line began on the other's centre line.)"""
    ends_ = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        if r['bridge'] or r['cl'][-1] < 6.0: continue
        for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
            if n in jat: continue
            p = r['p'] if e == 0 else r['p'][::-1]; q = at(p, lens(p), min(6.0, r['cl'][-1]))[0]; ends_[n].append((ri, p[0], unit(q[0] - p[0][0], q[1] - p[0][1])))
    turn = {}
    for n, l in ends_.items():
        if len(l) == 2 and l[0][0] != l[1][0] and l[0][2][0] * l[1][2][0] + l[0][2][1] * l[1][2][1] > -0.87:
            for a, b in (l, l[::-1]): turn.setdefault(a[0], []).append((a[1], (a[2][0] - b[2][0], a[2][1] - b[2][1])))
    for i in sorted(msrc):
        if marks[i][0] not in YELLOW or msrc[i][0] not in turn or len(marks[i][2]) < 2: continue
        for N, h in turn[msrc[i][0]]:
            q = [tuple(v) for v in marks[i][2]]; side = lambda v: (v[0] - N[0]) * h[0] + (v[1] - N[1]) * h[1]
            back = math.dist(q[0], N) > math.dist(q[-1], N)
            if back: q = q[::-1]
            if math.dist(q[0], N) > 9.0 or side(q[0]) >= 0: continue
            k = next((k for k in range(1, len(q)) if side(q[k]) >= 0), None)
            if k is None: continue
            t = side(q[k - 1]) / (side(q[k - 1]) - side(q[k])); x = (q[k - 1][0] + (q[k][0] - q[k - 1][0]) * t, q[k - 1][1] + (q[k][1] - q[k - 1][1]) * t); cut = lens(q[:k] + [x])[-1]
            if not 0.3 < cut < 9.0: continue                                      # (a double line's own half width is nothing)
            new = [x] + q[k:]; marks[i] = marks[i][:2] + (new[::-1] if back else new,) + tuple(marks[i][3:]); audit['yellow lines ended at a corner nothing crosses'] += 1

def yellow_crossings(marks, msrc, roads, jat):
    """every place where two yellow lines touch other than one going on from the other — they cross (X), one ends on the
    other (T), or two meet end to end at an angle — by kind: [(kind, how many, where)]. The kinds that are faults are
    named for what they are; a street that turns a corner where nothing crosses it (two ways meeting at a point that is
    no crossing) has its centre line turn with it: that is right, and counted apart."""
    yel = [i for i in sorted(msrc) if marks[i][0] in YELLOW and len(marks[i][2]) >= 2]
    G = [LineString(marks[i][2]) for i in yel]; tree = shapely.STRtree(G)
    def outdir(g, t):
        a = g.interpolate(t); b = g.interpolate(min(g.length, t + 1.5)) if t < g.length / 2 else g.interpolate(max(0.0, t - 1.5))
        return math.atan2(b.y - a.y, b.x - a.x)
    got = collections.defaultdict(list)
    for a, g in enumerate(G):
        for b in tree.query(g, predicate='dwithin', distance=0.05):
            if b <= a: continue
            x = g.intersection(G[b]) if g.intersects(G[b]) else shapely.shortest_line(g, G[b]).centroid
            p = x if x.geom_type == 'Point' else x.centroid
            (ra, sa), (rb, sb) = msrc[yel[a]], msrc[yel[b]]; ta, tb = g.project(p), G[b].project(p)
            ea, eb = min(ta, g.length - ta) < 0.3, min(tb, G[b].length - tb) < 0.3
            if ra == rb and sa == sb and ea and eb: continue                                                    # (a line's own pieces)
            if ea and eb:
                ang = abs((outdir(g, ta) - outdir(G[b], tb) + math.pi) % (2 * math.pi) - math.pi)
                if ang > math.radians(150): continue                                                            # (one line going on from the other)
            A, B = roads[ra], roads[rb]; roles = {sa, sb}
            if A['name'] == B['name'] and min(ta, g.length - ta) < 1.5 and min(tb, G[b].length - tb) < 1.5 and abs((outdir(g, 0.0 if ta < g.length / 2 else g.length) - outdir(G[b], 0.0 if tb < G[b].length / 2 else G[b].length) + math.pi) % (2 * math.pi) - math.pi) < math.radians(15):
                got['right: the point where a turning lane between two yellow lines begins'].append((p.x, p.y)); continue      # (w46: both of one street, coming together at a flat angle at their ends)
            if roles == {'edge'} and A['name'] == B['name']: kind = "a divided road's two left edges"
            elif 'edge' in roles and (A.get('xover') or B.get('xover')): kind = "a crossover's centre line across a median's edge"
            elif 'edge' in roles and A['name'] == B['name']: kind = 'a left edge across the centre line of the way it joins'
            elif ea and eb and not roles & {'edge'} and set(A['nd'][::len(A['nd']) - 1]) & set(B['nd'][::len(B['nd']) - 1]) - set(jat): kind = 'right: a street turning a corner where nothing crosses it'
            else: kind = 'other'
            got[kind].append((p.x, p.y))
    out = []
    for kind, ps in got.items():
        places = []
        for q in ps:
            if not any(math.dist(q, w) < 3.0 for w in places): places.append(q)
        out.append((kind, len(places), places))
    return out

def roadway_first(roads, bands, bsrc, polys, psrc, corners, csrc, figures, fsrc, audit, halves, decks=(), lots=(), xwalks=(), xfree={}):
    pieces, owner, layer = [], [], []
    for (kind, pts), ri in zip(bands, bsrc):
        if kind not in (STREET, STREET_BOX): continue
        r = roads[ri]; ins = r.get('inset', 0.0) if r['pair'] else 0.0
        def lft(a):
            if ins <= 0: return (a[2], a[3])
            dx, dz = a[4] - a[2], a[5] - a[3]; l = math.hypot(dx, dz) or 1.0; k = min(ins, l / 2) / l
            return (a[2] + dx * k, a[3] + dz * k)
        for a, b in zip(pts, pts[1:]):
            for q in valid([lft(a), lft(b), (b[4], b[5]), (a[4], a[5])]): pieces.append(q); owner.append(('r', ri)); layer.append(r['layer'])
    for (kind, ring), src in zip(polys, psrc):
        for q in valid(ring): pieces.append(q); owner.append(src[:2]); layer.append(src[2])
    for k, (ring, lay) in enumerate(decks):
        for q in valid(ring): pieces.append(q); owner.append(('d', k)); layer.append(lay)
    full = shapely.STRtree(pieces)
    shrunk = [q.buffer(-TOL) for q in pieces]; si = [i for i, q in enumerate(shrunk) if not q.is_empty]
    tight = shapely.STRtree([shrunk[i] for i in si])
    def on(g, lay, keep=None):
        """the roadway of layer lay (less TOL) that g lies on: its pieces' indices"""
        return [si[k] for k in tight.query(g, predicate='intersects') if layer[si[k]] == lay and (keep is None or keep(owner[si[k]]))]
    def over(g, lay, skip=None):
        """how much of g lies on the roadway (less TOL), m² (skip: pieces that do not count, by their owner)"""
        ids = on(g, lay, (lambda o: not skip(o)) if skip else None)
        return g.intersection(shapely.union_all([shrunk[i] for i in ids])).area if ids else 0.0
    def road_near(g, lay, skip=None):
        ids = [i for i in by_thing(full.query(g), pieces) if layer[i] == lay and not (skip and skip(owner[i]))]
        return shapely.union_all([pieces[i] for i in ids]) if ids else None
    walks = []
    ltr = shapely.STRtree(list(lots)) if lots else None
    gaps = [LineString(l).buffer(XWIDE.get(tuple(l[0]), XW) / 2 + 1.2, cap_style='flat') for l in xwalks if len(l) >= 2]; gtr = shapely.STRtree(gaps) if gaps else None
    def lot_near(g, lay):
        if ltr is None or lay != 0: return None
        ids = by_thing(ltr.query(g), lots); return shapely.union_all([lots[i] for i in ids]) if len(ids) else None
    def round_ends(p, on=None):
        """(w31) a bed's outline with its corners rounded off (0.45 of its width, at the most 1.5 m) — not where it runs on into the next way's
        bed (`on`), and with its narrow parts kept: an opening by one radius alone took a bed's narrow end away with its corners (Inglewood
        Avenue at z 4625, Hawthorne Boulevard at z 8648: two or three metres of bare ground between two beds that are one)"""
        rr = min(1.5, 0.45 * 2 * p.area / max(p.length, 1e-6))
        if rr <= 0.1: return [p]
        op = lambda r: p.buffer(-r, quad_segs=4).buffer(r, quad_segs=4)
        got = op(rr); r = rr
        while r >= 0.5:                                                           # (nothing narrower than half a metre stays raised)
            r /= 2; more = [q for q in polys_of(op(r).difference(got)) if q.area > 0.35 * rr * rr or (on is not None and q.distance(on) < 0.02 and q.area > 0.05)]
            if more: got = shapely.union_all([got] + [q.buffer(0.01, join_style='mitre') for q in more]).buffer(0.12, quad_segs=2).buffer(-0.12, quad_segs=2).intersection(p)
        return polys_of(got)
    def out(kind, g, lay, skip=None, plant=False, nxt=None):
        """the part of g off the roadway, as outlines with their kerbs: → m² of it left on the roadway (less TOL). nxt: the beds of the next
        ways that g runs on into: no corner of g is rounded where it meets them"""
        R = road_near(g, lay, skip)
        if kind in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH):                          # (a median is cut by a lot in the middle too, and kerbed where it meets it)
            Lg = lot_near(g, lay)
            if Lg is not None: R = Lg if R is None else R.union(Lg)
        rest = g.difference(R) if R is not None else g; left = 0.0
        if kind in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH) and gtr is not None:     # a marked crosswalk across it: a gap as wide as one in mid-block, paved; no stub shorter than STUB beside it
            ids = by_thing(gtr.query(rest), gaps)
            if len(ids):
                G = shapely.union_all([gaps[i] for i in ids]); cut = rest.intersection(G)
                if cut.area > 0.3:
                    rest = rest.difference(G); keep_ = []
                    for p in polys_of(rest):
                        mr = p.minimum_rotated_rectangle; e_ = list(mr.exterior.coords)
                        if p.distance(G) < 0.1 and p.area < STUB_M2 and max(math.hypot(e_[k + 1][0] - e_[k][0], e_[k + 1][1] - e_[k][1]) for k in range(2)) < STUB: cut = cut.union(p)   # (w46: but not where the middle is wide: Hawthorne's lawns between its car parks and the crosswalks, eight metres square, were paved over)
                        else: keep_.append(p)
                    rest = shapely.union_all(keep_) if keep_ else Polygon()
                    for p in polys_of(cut.buffer(0.05)):
                        for h in no_holes(orient(canon(p).simplify(0.02), 1.0)):
                            if h.area > 0.05: polys.append((STREET, list(h.exterior.coords)[:-1])); psrc.append(('xw', -1, lay))
                    R = G if R is None else R.union(G); audit['medians and islands cut for a crosswalk across them'] += 1
        if kind in (MEDIAN, MEDIAN_GREEN, MEDIAN_MULCH):                          # a median cut by a roadway keeps round ends: its corners rounded off
            rp = []; whole = rest
            if nxt is not None and not nxt.is_empty and not rest.is_empty:
                Rn = road_near(nxt, lay, skip); ext = nxt.difference(Rn) if Rn is not None else nxt; Ln = lot_near(ext, lay)
                if Ln is not None: ext = ext.difference(Ln)
                if gtr is not None and len(ids_ := by_thing(gtr.query(ext), gaps)): ext = ext.difference(shapely.union_all([gaps[i] for i in ids_]))
                ext = shapely.union_all([q for q in polys_of(ext) if q.distance(rest) < 0.05]) if not ext.is_empty else ext
                if not ext.is_empty: whole = rest.buffer(0.02, join_style='mitre').union(ext.buffer(0.02, join_style='mitre')).buffer(-0.02, join_style='mitre'); audit["beds cut that run on into the next way's"] = audit.get("beds cut that run on into the next way's", 0) + 1
                for p in polys_of(whole): rp += [q for w in round_ends(p, ext if not ext.is_empty else None) for q in polys_of(w.intersection(g))]
            else:
                for p in polys_of(rest): rp += round_ends(p)
            was = rest; rest = shapely.union_all(rp) if rp else rest
            for p in polys_of(was.difference(rest.buffer(0.005))):                # (w31: what the rounding takes away is road, not bare ground: the room beside a nose, a tail too thin to be raised)
                if p.area < 0.03: continue
                for h in no_holes(orient(canon(p.buffer(0.03, join_style='mitre')).simplify(0.02), 1.0)):
                    if h.area > 0.03: polys.append((STREET, list(h.exterior.coords)[:-1])); psrc.append(('xw', -1, lay)); audit['m2 beside a cut bed\'s round ends, paved'] = audit.get('m2 beside a cut bed\'s round ends, paved', 0) + h.area
        for p in polys_of(rest):
            for q in no_holes(p):
                q = orient(canon(q).simplify(0.01), 1.0)
                if q.area < 0.05 or q.area / max(q.length, 1e-6) < 0.04: continue     # (a crumb, or a sliver a few centimetres thin)
                ring = list(q.exterior.coords)[:-1]; n = len(ring)
                if n < 3: continue
                kerb = [R is not None and R.distance(Point((ring[i][0] + ring[(i + 1) % n][0]) / 2, (ring[i][1] + ring[(i + 1) % n][1]) / 2)) < 0.08 for i in range(n)]
                runs = []
                if all(kerb): runs = [(0, n)]
                elif any(kerb):
                    s0 = next(i for i in range(n) if kerb[i] and not kerb[i - 1]); i = s0
                    while True:
                        if kerb[i] and not kerb[i - 1]:
                            c = 0
                            while kerb[(i + c) % n] and c < n: c += 1
                            runs.append((i, c))
                        i = (i + 1) % n
                        if i == s0: break
                c_ = q.centroid; seen_ = next((i_ for i_ in ISLAND_ROWS if i_['box'][0] <= c_.x <= i_['box'][1] and i_['box'][2] <= c_.y <= i_['box'][3]), None) if plant else None
                if kind == MEDIAN and plant and seen_ is None and 2 * q.area / max(q.length, 1e-6) >= 2.4: kind_q = MEDIAN_GREEN   # (an island between two roadways: planted by its width, as a median is)
                else: kind_q = kind
                walks.append((kind_q, ring, runs)); left += over(q, lay, skip)
                if kind_q in (MEDIAN_GREEN, MEDIAN_MULCH) or seen_ is not None:    # the bed inside its kerb (0.3 m), or the bricks inside it (w31: 0.2 m), wherever the median is 1.2 m or more between its kerbs' faces — concrete where it is narrower
                    lines = [LineString([ring[(a + k) % n] for k in range(c + 1)]) for a, c in runs]
                    bed = q.difference(shapely.union_all([ln.buffer(0.3 if seen_ is None else 0.2, cap_style='flat') for ln in lines])) if lines else q
                    bed = bed.buffer(-0.3, quad_segs=3).buffer(0.3, quad_segs=3).intersection(bed)
                    for b in polys_of(bed):
                        for h in no_holes(b):
                            h = orient(h, 1.0)
                            if h.area > 0.05: walks.append((kind_q + 10, list(h.exterior.coords)[:-1], []))
        return left
    found = left = 0.0; kept = []
    quad = lambda a, b: valid([(a[2], a[3]), (b[2], b[3]), (b[4], b[5]), (a[4], a[5])])
    def own_pair(ri):
        """a divided road's median lies between its own two roadways: their paving does not cut it (the lanes are laid beside it)"""
        r = roads[ri]
        if not r['pair'] or not r['name']: return None
        free_ = xfree.get(r['name'], ()); return lambda o: (o[0] == 'r' and roads[o[1]]['pair'] and roads[o[1]]['name'] == r['name']) or (o[0] == 'j' and o[1] in free_)   # (w46: nor does the paving of a crossing whose opening in it is known)
    def own_skip(bi, ri):
        """what of the roadway does not cut band bi: a median's own two roadways; an island's own street (round 7: Maple's
        seven islands were cut away whole by the paving of the lane they stand in, their palms left in the lane)"""
        if bi in ISLE: return lambda o, ri=ri: o == ('r', ri)
        return own_pair(ri) if bi in halves else None
    hit = {bi: [sum(over(q, roads[ri]['layer'], own_skip(bi, ri)) for q in quad(a, b)) > 0.002 for a, b in zip(pts, pts[1:])] for bi, ((kind, pts), ri) in enumerate(zip(bands, bsrc)) if kind not in (STREET, STREET_BOX)}
    bed_of = sorted(set(halves.values())); beds_ = [shapely.union_all([q for hb in (h0, h0 + 1) for a, b in zip(bands[hb][1], bands[hb][1][1:]) for q in quad(a, b)]) for h0 in bed_of]; btree = shapely.STRtree(beds_)   # (w31: every bed whole, to know what one runs on into)
    done = set()
    for bi, ((kind, pts), ri) in enumerate(zip(bands, bsrc)):
        if kind in (STREET, STREET_BOX): kept.append((kind, pts)); continue
        lay = roads[ri]['layer']; hits = hit[bi]
        if bi in halves:                                                          # a median: its two halves go together — whole, or as one outline
            h0 = halves[bi]
            if h0 in done: continue
            on_lot = False
            if ltr is not None and lay == 0:
                gq = shapely.union_all([q for hb in (h0, h0 + 1) for a, b in zip(bands[hb][1], bands[hb][1][1:]) for q in quad(a, b)]); Lg = lot_near(gq, lay)
                on_lot = Lg is not None and gq.intersection(Lg).area > 0.5
                if on_lot: audit['medians cut where a lot is in the middle'] += 1
            if gtr is not None and not on_lot:                                    # (… or a marked crosswalk runs across it)
                gq = shapely.union_all([q for hb in (h0, h0 + 1) for a, b in zip(bands[hb][1], bands[hb][1][1:]) for q in quad(a, b)]); ids = by_thing(gtr.query(gq), gaps)
                on_lot = bool(len(ids)) and gq.intersection(shapely.union_all([gaps[i] for i in ids])).area > 0.3
            if not any(hit[h0]) and not any(hit[h0 + 1]) and not on_lot: kept.append(bands[h0]); kept.append(bands[h0 + 1]); done.add(h0); continue
            done.add(h0); g = shapely.union_all([q for hb in (h0, h0 + 1) for a, b in zip(bands[hb][1], bands[hb][1][1:]) for q in quad(a, b)])
            nx = [beds_[k] for k in btree.query(g.buffer(0.3)) if bed_of[k] != h0 and roads[bsrc[bed_of[k]]]['name'] == roads[ri]['name'] and roads[bsrc[bed_of[k]]]['layer'] == lay and beds_[k].distance(g) < 0.3]
            found += over(g, lay, own_skip(h0, ri)); left += out(kind, g, lay, own_skip(h0, ri), nxt=shapely.union_all(nx).intersection(g.buffer(4.0)) if nx else None); audit['medians cut where they lay on a roadway'] += 1; continue
        if not any(hits): kept.append((kind, pts)); continue
        # a metre at a time where it lies on a roadway: the stretches clear of it stay a strip, the rest an outline
        sl = []                                                                   # [(a, b, on a roadway?)]
        for (a, b), h in zip(zip(pts, pts[1:]), hits):
            if not h: sl.append((a, b, False)); continue
            m = max(1, math.ceil(max(math.hypot(b[2] - a[2], b[3] - a[3]), math.hypot(b[4] - a[4], b[5] - a[5])) / SLICE))
            mid = [tuple(a[k] + (b[k] - a[k]) * t / m for k in range(6)) for t in range(m + 1)]
            for c, d in zip(mid, mid[1:]): sl.append((c, d, sum(over(q, lay) for q in quad(c, d)) > 0.002))
        runs, cur = [], None
        for a, b, h in sl:
            if cur and cur[2] == h: cur[1].append(b)
            else: cur = [None, [a, b], h]; runs.append(cur)
        for k, (_, ps, h) in enumerate(runs):                                     # (a stretch clear of the roadway too short to be a strip goes with the outline)
            if not h and math.hypot(ps[-1][2] - ps[0][2], ps[-1][3] - ps[0][3]) < 0.5 and len(runs) > 1: runs[k][2] = True
        merged = []
        for r_ in runs:
            if merged and merged[-1][2] == r_[2]: merged[-1][1].extend(r_[1][1:])
            else: merged.append(r_)
        for _, ps, h in merged:
            if not h: kept.append((kind, ps)); continue
            g = shapely.union_all([q for a, b in zip(ps, ps[1:]) for q in quad(a, b)])
            found += over(g, lay); left += out(kind, g, lay); audit['strips cut where they lay on a roadway'] += 1
    kc = []
    for (kerb, back), (ri, ji) in zip(corners, csrc):
        lay = roads[ri]['layer']; g = shapely.union_all(valid(kerb + back)) if valid(kerb + back) else None
        if g is None: continue
        o = over(g, lay)
        if o < 0.02: kc.append((kerb, back)); continue
        found += o; left += out(WALK, g, lay); audit['corners cut where they lay on a roadway'] += 1
    family = lambda ri: {ri} | {roads[ri]['onr'][e][0] for e in (0, 1) if roads[ri]['onr'][e] is not None}
    kf = []
    for f, ri in zip(figures, fsrc):
        if ri < 0: kf.append(f); continue                                          # (w43: a word that is painted in a crossing itself)
        lay = roads[ri]['layer']; p = Point(f[1], f[2])
        if f[0] == PAD: bad = bool(on(p, lay))
        else: fam = family(ri); bad = bool(on(p, lay, lambda o: o[0] == 'r' and o[1] not in fam))
        if bad:
            audit['figures that lay on another street (left out)'] += 1
            if f[0] == STOP: audit['STOP on the road'] -= 1
        else: kf.append(f)
    # Two roadways of a layer that run less than 3 m apart (a frontage road beside a boulevard, a ramp's gore) have one
    # raised separator between them, kerbed on both sides — not two kerbs with nothing between: what of the room
    # between them no walk, median or corner already covers is a paved island.
    things = []
    for kind, pts in kept:
        if kind not in (STREET, STREET_BOX): things += [q for a, b in zip(pts, pts[1:]) for q in quad(a, b)]
    things += [q for kerb, back in kc for q in valid(kerb + back)] + [q for kind, ring, runs in walks for q in valid(ring)]
    things += [q for (kind, ring), src in zip(polys, psrc) if src[0] == 'xw' for q in valid(ring)]      # (a crosswalk's gap, paved: no island again there)
    ttree = shapely.STRtree(things) if things else None
    # Where they run apart by more, up to 6 m, and nothing but their kerbs lies between them for 15 m and more, that room
    # is one separator too, planted or paved by its width as a median is (Hawthorne Blvd and its frontage road south of
    # 182nd St) — but not the lawn behind a crossing's corner, which is no long strip.
    # (window by window — ISLE_CELL squares, each with the roadway's pieces within ISLE_MARGIN of it: the room between
    # roadways is a thing of the roadway near it, and one union and buffer of the whole map's roadway made its vertices
    # depend on ways kilometres off; a room is laid by the window whose square holds its representative point, and only
    # if it lies whole inside that window, less what a closing of 3 m can reach from outside it — counted if not)
    audit['islands between roadways too long for their window (left out)'] += 0
    for lay in sorted(set(layer)):
        mine = [i for i in range(len(pieces)) if layer[i] == lay]
        if not mine: continue
        bx = shapely.total_bounds([pieces[i] for i in mine]); made = []
        cells = [(cx, cz) for cx in range(int(math.floor(bx[0] / ISLE_CELL)), int(math.floor(bx[2] / ISLE_CELL)) + 1) for cz in range(int(math.floor(bx[1] / ISLE_CELL)), int(math.floor(bx[3] / ISLE_CELL)) + 1)]
        for rad in (1.5, 3.0):
          mtree = shapely.STRtree(made) if made else None
          for cx, cz in cells:
            core = shapely.box(cx * ISLE_CELL, cz * ISLE_CELL, (cx + 1) * ISLE_CELL, (cz + 1) * ISLE_CELL); win = core.buffer(ISLE_MARGIN, join_style='mitre')
            def room(win):
                """the room between roadways that run close, within win less what a closing can reach from outside it"""
                ids = [i for i in by_thing(full.query(win), pieces) if layer[i] == lay]
                if not ids: return None, None
                U = shapely.union_all([pieces[i] for i in ids])
                G = U.buffer(rad, quad_segs=3).buffer(-rad, quad_segs=3).difference(U)
                if mtree is not None:
                    mids = by_thing(mtree.query(win), made)
                    if mids: G = G.difference(shapely.union_all([made[k] for k in mids]).buffer(0.02))   # (w31: 2 cm, was 5: the two are one strip, wide here and narrow there, and are rounded as one below)
                return G, win.buffer(-(2 * rad + 1.0), join_style='mitre')
            G, inner = room(win)
            if G is None: continue
            for p in sorted(polys_of(G), key=gkey):
                if not core.intersects(p) or (p.area < 2.0 and inner.contains(p)): continue   # (every room that reaches into the square: one cut off by the window's edge is grown below, and laid by the window that holds its whole self's point)
                grow = 0; inn = inner
                while not inn.contains(p) and grow < 8:                         # (a room longer than its window: looked at again in a window round it, grown till it holds it whole)
                    grow += 1; w2 = p.envelope.buffer(ISLE_MARGIN * grow, join_style='mitre'); G2, inn2 = room(w2); rp = p.representative_point()
                    if G2 is None: break
                    inn = inn2; p = next((p2 for p2 in polys_of(G2) if p2.contains(rp)), p)
                if not inn.contains(p): audit['islands between roadways too long for their window (left out)'] += 1; WHERE.append(('island too long for its window', round(p.centroid.x, 1), round(p.centroid.y, 1))); continue
                if p.area < 2.0 or not core.contains(p.representative_point()): continue   # (a room is the window's whose square holds its own representative point: once, whichever windows it runs through)
                p = canon(p)
                near = [things[k] for k in by_thing(ttree.query(p), things)] if ttree is not None else []
                rest = p.difference(shapely.union_all(near)) if near else p
                for q in polys_of(rest):
                    if q.area < 1.0 or q.area / max(q.length, 1e-6) < 0.15: continue
                    if rad > 1.5:
                        mr = q.minimum_rotated_rectangle; e_ = list(mr.exterior.coords); sides = sorted(math.hypot(e_[k + 1][0] - e_[k][0], e_[k + 1][1] - e_[k][1]) for k in range(2))
                        if sides[1] < 15.0 or 2 * q.area / max(q.length, 1e-6) > 6.5 or q.area < 0.6 * mr.area: continue
                    made.append(q)
        mtree = shapely.STRtree(made) if made else None                           # (w31: laid once all are known: where a strip goes on in another piece — it is wider there, or a joint of the ways cuts it — no end is rounded)
        for k, q in enumerate(made):
            nx = [made[i] for i in by_thing(mtree.query(q.buffer(0.1)), made) if i != k and made[i].distance(q) < 0.1]
            walks_before = len(walks); left += out(MEDIAN, q, lay, plant=True, nxt=shapely.union_all(nx).intersection(q.buffer(4.0)) if nx else None)
            if len(walks) > walks_before: audit['islands between roadways that run close'] += 1; audit['island between roadways m2'] += q.area
    audit['m2 of walk, kerb, median on a roadway, found'] = found; audit['m2 of walk, kerb, median on a roadway'] = left
    def car_clear(x, z, deg, own=None, lay=0):
        """does a parked car (its middle, the way its nose points) stand clear of every roadway but its own street's"""
        c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg)); L, H = 2.35, 0.9
        g = Polygon([(x + c * u - s_ * v, z + s_ * u + c * v) for u, v in ((-L, -H), (L, -H), (L, H), (-L, H))])
        fam = family(own) if own is not None else set()
        return over_any(g, lay, fam) < 0.05
    def over_any(g, lay, fam):
        ids = on(g, lay, lambda o: not (o[0] == 'r' and o[1] in fam))
        return g.intersection(shapely.union_all([shrunk[i] for i in ids])).area if ids else 0.0
    return dict(bands=kept, corners=kc, figures=kf, walks=walks, car_clear=car_clear)
