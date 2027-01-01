"""The heights of the roads that leave the ground as ONE system (heights.py's solve; NOTES.md "## heights",
"## heights2").

One unknown per sample of the map's graph (every node — one height whatever ways share it —, every crossing, every
≤ 10 m between), all the constraints at once, and among the profiles that keep them the one a road engineer draws:
as low as the crossings allow, not coming down between two raised parts close to each other only to climb again,
gentle where there is room. A linear programme (scipy's HiGHS), solved to its optimum per part of the graph that
touches nothing of another (so a wider map leaves the old ground alone). No chains, no order, no rounds.

The numbers are heights.py's, from Caltrans' Highway Design Manual (README, bridges): CLEAR 6.6 m surface to surface
over a road (16.5 ft + a 1.6 m deck), 8.2 over a track, a freeway's bridge over nothing known 5.2 (guessed); grades:
a freeway 3 % (its most 5 %), a ramp 5.5 % (8 %), a street 5 % (7.5 %), 15 % only where a crossing leaves no room
(each such place listed); a vertical curve no sharper than 1 m/s² at the way's design speed (a freeway 29 m/s, a ramp
20 m/s, a street 15 m/s — the street's guessed); where a ramp meets a street at grade it lies on the street across
the street's half width (the foot)."""
# (w25) What was measured comes before what is guessed: deck_heights.json (ground.py) has how high the freeways and their ramps lie over the streets round them, off the U.S. Geological Survey's height model where a way is on
# fill, in a cut or on the ground, and by Street View on the viaducts of his ways. A sample of such a way is held to it, W_SEEN a metre off beyond SEEN_TOL, under every limit above (a clearance, a grade, a curve, one surface) and over
# every wish (as low as may be, no rise and fall, few changes of grade); it may lie below the ground as far as was measured (an open cut).
import xsec as XS
import math, collections, bisect, json, os
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
import heights as H

FWY = H.FWY
def kappa(r):                                                                     # 1/m: the sharpest crest or sag, a / v²
    if r['tg'].get('dive') == 'own': return 1.0 / 225.0                            # (31/12/2026: a city street that goes down under a freeway, W 120th Street: 8 % within 18 m of the level, as the laser survey has it)
    v = 29.0 if r['cls'] in ('motorway', 'trunk') else 25.0 if r['cls'] == RAIL else 20.0 if r['cls'].endswith('_link') else 15.0   # (a track's 25 m/s: GUESSED, the Green Line's 55 mph)
    return 1.0 / (v * v)
# the objective's weights (per metre of way): height 1 (×10 on a street not tagged a bridge: streets lie on the ground
# unless a bridge needs them up); a metre of rise or fall FILL (650: a stretch between two raised parts shorter than
# 2 × 650 m stays up, as heights.py's FILL rule); a metre dropped beyond the gentle grade 200 (gentle wherever the
# height saved is less than 200 m² for each metre: a ramp comes down steeper only where the room is short); the
# limits broken (steepest grade, curve, clearance, one surface) cost more than anything else in the sum — one surface
# (1e7 a metre) over a clearance (1e5): two decks drawn over one another at two heights are a fault whatever is under them
# — and a grade over the steepest costs as a curve sharper than its limit does (1e8 each: both are a way the car cannot
# take as built). At 1e5 the LP broke the grade rather than the curve: the entry from Atwood Way to I-105 climbed at
# 12.7 % (its limit 8 %) and the car's slope check failed on every route over it (heights2)
W_H, W_STREET, W_V, W_G, W_STEEP, W_K, W_X, W_TIE = 1.0, 10.0, H.FILL, 200.0, 1e8, 1e8, 1e5, 1e7
# What yields where there is no room, in this order (conductor, 2/12 23:10): a clearance over or under a track (nothing
# rides it: W_XT), then a clearance between roads (W_X), then one surface beyond the gore (W_TIE), then a grade over
# the class's steepest or a curve sharper than its limit (W_STEEP, W_K); one surface before the gore (W_TIE_IN) only
# after those; the ORDER at a crossing (the upper's deck through the lower's) never (W_ORDER).
W_XT, W_TIE_IN, W_ORDER = 1e4, 1e9, 1e11
W_SEEN, SEEN_TOL, LOOK_TOL = 600.0, 0.25, 0.5                                       # (per metre off, for each 10 m of way; a look from Street View is given in whole metres)
W_GM, W_KM, KAPPA_M = 8000.0, 2e5, 1.0 / 2500.0                                      # a freeway's own carriageway, where it must leave what was measured (it clears a street that lies in a dip under it in reality, on the ground here): not
                                                                                    # over its gentle 3 %, and its crests and sags no sharper than 2500 m (at 29 m/s a third of a metre per second squared), or it would hop over each street
MAIN = (set(), set())                                                               # the edges and the triples of a freeway's carriageway
FLAT_UP = 0.6                                                                       # m: what lies nowhere higher than this over 60 m of way is no fill
CUT_MIN = 1.5                                                                       # m: what lies nowhere deeper than this is no cut
SEEN, LOOK = {}, set()                                                              # road id → [(d, h), …] measured, set by solve · the samples that a look from Street View gave
def _measured():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deck_heights.json')
    if not os.path.exists(f): return {}
    J = json.load(open(f)); L = J.get('laser', {}) if os.environ.get('LASER') != '0' else {}
    return {w: ([tuple(q) for q in (L.get(w) or J['model'].get(w, []))], [] if w in L else [tuple(q) for q in J['seen'].get(w, [])]) for w in set(J['model']) | set(J['seen']) | set(L)}   # (31/12/2026: the laser survey's decks go before a look at Street View's camera)
NOSE = 7.0                                                                          # m (xsec): the travelled ways' edges this far apart at a terminal's physical nose (world.NOSE_GAP; HDM 504.2, "the 23-foot point")
TIE_IN = set()                                                                     # samples tied before the gore: where the two travelled ways still overlap
W_LINK = 0.01                                                                      # a ramp's height counts for little: between its foot and its freeway it climbs at one grade (the fewest changes of grade), not hugging the ground and then climbing at its gentle grade
W_C = 2000.0                                                                       # each change of grade (a crest or a sag, summed): a ramp's 1.3 m drop from a crossing to a bridge's floor is spread over 150 m, not taken at its gentle grade and levelled off (the area it costs, ~80 m², is less than 2000 × the 9 % of grade change it saves)
FEET = {}                                                                           # road id → (its foot at its start, at its end), m: for world.py (a ramp held across its foot, not cut)
OVERS = []                                                                          # (sample, [(sample, weight)], +1: the sample's deck over the other's / −1: under it) — decks at two levels overlapping
RAIL = 'light_rail'                                                                 # a track: a way of the system like any other (its heights unknowns, its own grade and curve), not drawn as a road
SIDE = set()                                                                        # (road id, road id): decks at two layers side by side, their edges overlapping in plan — not one over the other
# A way the map calls a tunnel lies BELOW the ground (a depressed roadway: a cut-and-cover tunnel with open-cut
# approaches). Under what crosses it, it clears it by CLEAR (a road under a road: no new number); along its length it
# is covered — its surface CLEAR under the ground, so that a ceiling a deck's depth thick lies under the ground's
# surface. The cover yields first where there is no room (W_COVER per metre short per metre of tunnel: less than any
# clearance at one sample — W_XT —, more than a grade's gentle part — W_G —): there the tunnel is open to the sky. A
# ramp that leads into a tunnel may come down below 0 to it (an open cut): within the reach of its steepest grade from
# a tunnel at CLEAR under the ground (the envelope below); nothing else goes below 0. DEEP: the lowest a tunnel may
# lie (a bound that never binds here)
W_COVER, DEEP = 100.0, 30.0
RAILS = {}                                                                          # track id → [(d, h), …]: set by solve, for world.py to draw the track at
FAR = []                                                                            # (how far off, road id, d, what was measured, what it is): the measured samples the heights do not keep
NOROOM = []                                                                         # (kind, road id, d, x, z, by how much): every constraint the heights do not keep — the places with no room
TIE_ANG, TIE_MARGIN = 45.0, 0.3                                                    # ° and m: lines this near parallel, decks overlapping by this much: one surface

def _crossings(roads, rails, audit):
    lay = lambda r: r['layer'] if r['layer'] or not r['bridge'] else 1
    G = collections.defaultdict(list); CELL = 60.0
    segs = [(('r', ri), k, r['p'][k], r['p'][k + 1]) for ri, r in enumerate(roads) for k in range(len(r['p']) - 1)]
    segs += [(('t', ti), k, t[1][k], t[1][k + 1]) for ti, t in enumerate(rails) for k in range(len(t[1]) - 1)]
    for si, (w, k, a, b) in enumerate(segs):
        for gx in range(int(math.floor(min(a[0], b[0]) / CELL)), int(math.floor(max(a[0], b[0]) / CELL)) + 1):
            for gz in range(int(math.floor(min(a[1], b[1]) / CELL)), int(math.floor(max(a[1], b[1]) / CELL)) + 1): G[(gx, gz)].append(si)
    pairs = set(); cross = []
    for cell in G.values():
        for i in range(len(cell)):
            for j in range(i + 1, len(cell)):
                si, sj = min(cell[i], cell[j]), max(cell[i], cell[j])
                if (si, sj) in pairs: continue
                pairs.add((si, sj)); A, B = segs[si], segs[sj]
                if A[0] == B[0]: continue
                x = H._cross(A[2], A[3], B[2], B[3])
                if not x: continue
                ends = []
                for (w, k, a, b), t in ((A, x[0]), (B, x[1])):
                    if w[0] == 'r': r = roads[w[1]]; ends.append((w, r['cl'][k] + (r['cl'][k + 1] - r['cl'][k]) * t, lay(r), r['bridge']))
                    else: ends.append((w, 0.0, rails[w[1]][2], True))
                (wa, da, la, ba), (wb, db, lb, bb) = ends
                if la == lb and ba == bb: audit['crossings with no level between them'] += 1; continue
                up, lo = ((wa, da), (wb, db)) if (la, ba) > (lb, bb) else ((wb, db), (wa, da))
                if lo[0][0] == 'r' and roads[lo[0][1]]['tg'].get('tunnel') not in (None, 'no'):
                    audit['crossings over a tunnel (it passes under, below 0)'] += 1
                if up[0][0] == 't': cross.append((None, None, ('r', lo[0][1], lo[1]), rails[up[0][1]][3] - 1.7 - 5.0)); continue
                c = H.CLEAR_RAIL if lo[0][0] == 't' or roads[lo[0][1]]['cls'] == RAIL else TRACK_OVER if roads[up[0][1]]['cls'] == RAIL else H.CLEAR
                cross.append((up[0][1], up[1], (lo[0][0], lo[0][1], lo[1]), c))
    return cross

TRACK_OVER = 6.7                                                                    # m: a track's deck over a road's surface (its structure 1.7, then 5.0 clear: as the track's deck was drawn)
def _track(t):
    """a track (id, points, layer, …) as a way of the system: its nodes where its points are (tracks join end to end)"""
    wid, p, layer = t[0], [tuple(q) for q in t[1]], t[2]; cl = [0.0]
    for a, b in zip(p, p[1:]): cl.append(cl[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return dict(id='track:%s' % wid, nd=['track@%.2f,%.2f' % q for q in p], p=p, cl=cl, name='', cls=RAIL, lanes=1, oneway=False, w=4.0,
                bridge=True, layer=layer, esa=False, v=25.0, rev=False, tg={'railway': RAIL, 'bridge': 'yes', 'layer': str(layer)}, prof=[])

def solve(roads, rails=(), report=None, _above=None):
    audit = collections.Counter()
    if _above is None:                                                             # (what passes over a tunnel is laid first, as if the tunnel were not there; then the tunnel under it: nothing is lifted, or lowered, for a tunnel)
        _above = {}; solve(roads, rails, None, _above)
    # (the tracks are unknowns of the system like the roads, ordered against what they cross by the map's layer: no
    # fixed deck height — at the I-405/I-105 knot a guessed 9.0 m left I-405 no room between the Green Line and Imperial Hwy)
    SIDE.clear(); nroads = len(roads); roads = list(roads) + [_track(t) for t in rails if len(t[1]) > 1]; rails = ()
    cross = _crossings(roads, rails, audit); audit['crossings'] = len(cross)
    is_tun = lambda lo: lo[0] == 'r' and roads[lo[1]]['tg'].get('tunnel') not in (None, 'no')
    cross_all = cross                                                              # (the samples and the ties are the same in both passes: the samples' numbering is one)
    street = lambda r: r['cls'] not in FWY and not r['bridge']
    # ── the ground: where streets meet (heights.py's rule), and a ramp's foot across the street it meets ──
    names = collections.defaultdict(set); at = collections.defaultdict(list)
    for ri, r in enumerate(roads):
        for n in set(r['nd']): names[n].add(r['name'] or r['id']); at[n].append(ri)
    ground = set()
    for r in roads:
        if street(r): ground |= {n for n in r['nd'] if len(names[n]) > 1}
        if r['tg'].get('dive') == 'own': ground |= {r['nd'][0], r['nd'][-1]}                 # (31/12/2026: a street that goes down under a freeway by itself, world.py dive_pairs: it leaves the ground and comes back to it where it was measured to)
    MAP_MEAS = _measured(); MEAS = dict(MAP_MEAS)                                  # (w25)
    for r in roads:                                                                # (w41: a way cut elsewhere than the map cuts it, world.py slide_node: what was measured along what it is made of)
        if not r.get('recut'): continue
        got, s0 = ([], []), 0.0
        for o, u, v in r['recut']:
            for k_ in (0, 1): got[k_].extend((s0 + d - u, h) for d, h in MAP_MEAS.get(o, ((), ()))[k_] if u - 1e-6 <= d <= v + 1e-6)
            s0 += v - u
        if got[0] or got[1]: MEAS[r['id']] = got
    edge = {n for r in roads if r['cls'].endswith('_link') and not MEAS.get(r['id'], ((), ()))[0] for n in (r['nd'][0], r['nd'][-1]) if len(at[n]) == 1}   # (a measured one: at the height it has there)
    ground |= edge                                                                 # (a ramp that runs off the map's data: what is beyond is not known; a ramp comes down to a street — GUESSED: there on the ground)
    audit['ground: ramp ends at the edge of the data, guessed on the ground'] = len(edge)
    foot = {}                                                                      # (road, end) → metres of it that lie on the street
    for ri, r in enumerate(roads):
        if not r['cls'].endswith('_link') or r['bridge']: continue
        for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
            sts = [roads[q] for q in at[n] if q != ri and street(roads[q])]
            if n in ground and sts: foot[(ri, e)] = _foot(r, e, sts)
    walked = _walked(roads, at, foot, {(ur, ud) for ur, ud, lo, c in cross_all if ur is not None and not is_tun(lo)}, audit)
    for (ri, e), d in walked.items(): foot[(ri, e)] = max(foot.get((ri, e), 0.0), d)
    FEET.clear()
    for (ri, e), f in foot.items(): v = list(FEET.get(roads[ri]['id'], (0.0, 0.0))); v[e] = f; FEET[roads[ri]['id']] = tuple(v)
    # ── samples: every node (one per node), every crossing, every STEP between, a foot's edge ──
    extra = collections.defaultdict(set)
    for ur, ud, lo, c in cross_all:
        if ur is not None: extra[ur].add(ud)
        if lo[0] == 'r': extra[lo[1]].add(lo[2])
    for (ri, e), f in foot.items(): extra[ri].add(f if e == 0 else roads[ri]['cl'][-1] - f)
    pos, at_node, rs = [], {}, []
    for ri, r in enumerate(roads):
        ds = set(r['cl']) | extra.get(ri, set())
        for k in range(len(r['cl']) - 1):
            n = int((r['cl'][k + 1] - r['cl'][k]) // H.STEP)
            for q in range(1, n + 1): ds.add(r['cl'][k] + (r['cl'][k + 1] - r['cl'][k]) * q / (n + 1))
        row = []
        for d in sorted(ds):
            k = bisect.bisect_left(r['cl'], d - 1e-6)
            if k < len(r['cl']) and abs(r['cl'][k] - d) < 1e-6:
                n = r['nd'][k]
                if n not in at_node: at_node[n] = len(pos); pos.append((ri, d, n))
                row.append((d, at_node[n]))
            elif row and d - row[-1][0] < 0.05: continue                        # (a crossing or a foot's edge on top of another sample)
            else: row.append((d, len(pos))); pos.append((ri, d, None))
        rs.append(row)
    N = len(pos)
    def sample(ri, d):
        row = rs[ri]; k = bisect.bisect_left([q[0] for q in row], d - 1e-6); return row[min(k, len(row) - 1)][1]
    fixed = {}                                                                     # sample → its height, given
    for n in ground: fixed[at_node[n]] = 0.0
    for (ri, e), f in foot.items():
        for d, s in rs[ri]:
            if (d <= f + 1e-6) if e == 0 else (d >= roads[ri]['cl'][-1] - f - 1e-6): fixed[s] = 0.0
    # what was measured (w25): sample → (its height, how many ten metres of way it stands for)
    tgt = {}; SEEN.clear(); LOOK.clear()
    for ri, r in enumerate(roads):
        if r['cls'] not in FWY or r['id'] not in MEAS: continue
        mod, see = MEAS[r['id']]; row = rs[ri]; ds = [q[0] for q in mod]; SEEN[r['id']] = mod + see
        for k, (d, s) in enumerate(row):
            if s in fixed or not mod: continue
            i = bisect.bisect_left(ds, d); a, b = mod[max(0, i - 1)], mod[min(len(mod) - 1, i)]
            if min(abs(a[0] - d), abs(b[0] - d)) > 12.0: continue
            t = a[1] if b[0] - a[0] < 1e-6 or b[0] - a[0] > 40.0 else a[1] + (b[1] - a[1]) * min(1.0, max(0.0, (d - a[0]) / (b[0] - a[0])))
            half = ((row[k + 1][0] - d) if k + 1 < len(row) else 0.0) / 2 + ((d - row[k - 1][0]) if k else 0.0) / 2; o = tgt.get(s); tgt[s] = (t, half / 10.0) if o is None else ((o[0] + t) / 2, o[1] + half / 10.0)
        for d, t in see:
            s = min(row, key=lambda q: abs(q[0] - d))[1]
            if s not in fixed: tgt[s] = (t, 20.0); LOOK.add(s)                     # (a look at a viaduct stands for the two hundred metres round it)
    # (an open cut that a street goes over at the streets' own level — I-105 under Hawthorne Blvd — is left out whole: a street's deck that lies on the ground over a cut is not drawn yet. The freeway stays on the ground there and the street climbs over it)
    low = {s for s, (t, _) in tgt.items() if t < -0.3}; run = {s: s for s in low}
    def root(s):
        while run[s] != s: run[s] = run[run[s]]; s = run[s]
        return s
    for row in rs:
        for (_, a), (_, b) in zip(row, row[1:]):
            if a in low and b in low: run[root(a)] = root(b)
    under = {root(q) for ur, ud, lo, c in cross_all if ur is not None and lo[0] == 'r' and not is_tun(lo) and roads[ur]['cls'] not in FWY and roads[ur]['cls'] != RAIL for q in (sample(lo[1], lo[2]),) if q in low}
    deep = {}
    for q in low: deep[root(q)] = min(deep.get(root(q), 0.0), tgt[q][0])
    dips = set()                                                                   # (w28: runs that begin at a street which dips there itself — Sepulveda Boulevard before its tunnel under the airport —: the streets lie on the ground, so does what leaves them)
    for ri, row in enumerate(rs):
        mod = MEAS.get(roads[ri]['id'], ((), ()))[0] if roads[ri]['cls'] in FWY else ()
        for (da, a), (db, b) in list(zip(row, row[1:])) + [(v, u) for u, v in zip(row, row[1:])]:
            if mod and a in fixed and fixed[a] == 0.0 and b in low and min(mod, key=lambda q: abs(q[0] - da))[1] < -0.3: dips.add(root(b))
    for q in sorted(low):
        if root(q) in under: tgt[q] = (0.0, tgt[q][1]); audit['measured: samples of an open cut under a street, kept on the ground'] += 1
        elif deep[root(q)] > -(2 * CUT_MIN if root(q) in dips else CUT_MIN): tgt[q] = (0.0, tgt[q][1]); audit['measured: samples a little under the streets round them, kept on the ground'] += 1   # (ground that lies a little lower, no cut)
    # (w28: a stretch that runs on 60 m and more a little over the ground — nowhere more than FLAT_UP — lies on it: ground that is a little higher there, no fill; held up it was a deck a hand high with a stump of a barrier)
    flat = {s for s, (t, _) in tgt.items() if -0.3 <= t <= FLAT_UP}; run = {s: s for s in flat}; far_ = collections.defaultdict(float)
    for row in rs:
        for (d0, a), (d1, b) in zip(row, row[1:]):
            if a in flat and b in flat: run[root(a)] = root(b)
    for row in rs:
        for (d0, a), (d1, b) in zip(row, row[1:]):
            if a in flat and b in flat: far_[root(a)] += d1 - d0
    for q in sorted(flat):
        if far_[root(q)] >= 60.0 and tgt[q][0] != 0.0: tgt[q] = (0.0, tgt[q][1]); audit['measured: samples a little over the streets round them, kept on the ground'] += 1
    audit['measured: samples held to it'] = len(tgt)
    tun = 0; lo_b = [0.0] * N; hi_b = [math.inf] * N; cover = {}
    if _above is not None and not _above: cross = [q for q in cross if not is_tun(q[2])]; _above['?'] = True   # (the first pass: without the tunnels' crossings)
    tun = _below(roads, rs, fixed, lo_b, cover, audit)
    if _above and '?' not in _above:                                               # (the second pass: what is over a tunnel stays where the first pass laid it)
        for ur, ud, lo, c in cross:
            if ur is not None and is_tun(lo): s = sample(ur, ud); fixed[s] = _above[s]; audit['ground below 0: samples over a tunnel kept where they lie without it'] += 1
    audit['ground: tunnels, under the ground'] = tun
    for s, (t, _) in tgt.items():
        if t < -0.3 and s not in fixed: lo_b[s] = min(lo_b[s], t - 1.0)            # (an open cut, as deep as it was measured)
    for ur, ud, lo, c in cross:
        if ur is None: s = sample(lo[1], lo[2]); hi_b[s] = min(hi_b[s], c if lo_b[s] < 0 else max(0.0, c))
    # ── edges (grade), triples (curve), each road's length at each sample (the height's weight) ──
    edges, wlen = {}, [0.0] * N; MAIN[0].clear(); MAIN[1].clear()
    for ri, row in enumerate(rs):
        r = roads[ri]; ws = W_STREET if street(r) else W_LINK if r['cls'].endswith('_link') else 1.0
        for (d0, a), (d1, b) in zip(row, row[1:]):
            if a == b: continue
            key = (min(a, b), max(a, b)); g, G = H.grade(r), H.steep(r)
            if key in edges: g, G = max(g, edges[key][1]), max(G, edges[key][2])
            if r['cls'] == 'motorway': MAIN[0].add(key)
            edges[key] = (d1 - d0, g, G); wlen[a] += ws * (d1 - d0) / 2; wlen[b] += ws * (d1 - d0) / 2
    trip = {}
    for ri, row in enumerate(rs):
        k_ = kappa(roads[ri])
        for (d0, a), (d1, b), (d2, c) in zip(row, row[1:], row[2:]):
            trip[(a, b, c)] = (d1 - d0, d2 - d1, k_)
            if roads[ri]['cls'] == 'motorway': MAIN[1].add((a, b, c))
    def end_dir(ri, e):
        p = roads[ri]['p']; a, b = (p[1], p[0]) if e == 0 else (p[-2], p[-1]); L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9; return ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    for n, ris in at.items():                                                      # through a node: every pair of ways that go on one from the other (within 45°)
        if n in ground or n not in at_node: continue
        s = at_node[n]; ends = []
        for ri in ris:
            row = rs[ri]
            if len(row) < 2: continue
            if roads[ri]['nd'][0] == n: ends.append((ri, 0, row[1]))
            if roads[ri]['nd'][-1] == n: ends.append((ri, 1, row[-2]))
        for i in range(len(ends)):
            for j in range(i + 1, len(ends)):
                (ra, ea, (da, sa)), (rb, eb, (db, sb)) = ends[i], ends[j]
                if ra == rb: continue
                ua, ub = end_dir(ra, ea), end_dir(rb, eb)                          # (both out of the node: going on, they point apart)
                if ua[0] * ub[0] + ua[1] * ub[1] > -math.cos(math.radians(45)): continue
                d1 = da if ea == 0 else roads[ra]['cl'][-1] - da; d2 = db if eb == 0 else roads[rb]['cl'][-1] - db
                trip[(sa, s, sb)] = (d1, d2, max(kappa(roads[ra]), kappa(roads[rb])))
                if roads[ra]['cls'] == roads[rb]['cls'] == 'motorway': MAIN[1].add((sa, s, sb))
    # ── one surface: a ramp (or a carriageway) drawn over another's deck, lines within TIE_ANG ──
    ties = _ties(roads, rs, cross_all)
    # (B3) … but not where the ramp cannot be up there yet: it climbs from the street at its foot no faster than its class's steepest, and its
    # freeway lies as high as its bridge over that street has it (coming down from there at its gentle grade at most, not diving to meet a ramp). Beside each other, then,
    # each at its own height, as a ramp climbs along its freeway's bank — Crenshaw Boulevard onto I-405 south, 7 m from it 54 m from the street: tied there, the ramp
    # climbed at 15 %.
    up_ = _reach(N, {s: 0.0 for s, v in fixed.items() if v == 0.0}, {e: (d, G) for e, (d, g, G) in edges.items()})
    down_ = _reach(N, {sample(ur, ud): -c for ur, ud, lo, c in cross if ur is not None and lo[0] == 'r' and roads[ur]['cls'] == 'motorway' and street(roads[lo[1]])}, {e: (d, g) for e, (d, g, G) in edges.items()})
    NOTYET[:] = [(s, w) for s, w in ties if roads[pos[s][0]]['cls'].endswith('_link') and up_[s] - H.steep(roads[pos[s][0]]) ** 2 / (2 * kappa(roads[pos[s][0]])) < sum(cw * -down_[q] for q, cw in w) and all(down_[q] < 0 for q, _ in w)]
    if NOTYET: gone_ = {s for s, _ in NOTYET}; ties = [q for q in ties if q[0] not in gone_]; TIE_IN.difference_update(gone_); audit['one surface: not yet (a ramp still climbing beside its freeway)'] = len(NOTYET)
    # ── the lower bounds: a crossing's clearance, a freeway's bridge (not where a junction's gentle grade leaves no room) ──
    seeds = dict(fixed); seeds.update({s: v for s, v in enumerate(hi_b) if math.isfinite(v) and s not in fixed})   # (the ground, and what a track over a road leaves under it)
    Ug = _spread_up(N, seeds, edges)
    for ri, r in enumerate(roads):
        if r['bridge'] and (r['cls'] in FWY or r['cls'] == RAIL):
            if r.get('water') and max(Ug[s] for _, s in rs[ri]) < H.BRIDGE_MIN / 2: audit['bridges over a watercourse left level: a way on the ground too near'] += 1; continue   # (a hump of a metre and a half over a drain, 20 m from the light its freeway begins at: Gardena Freeway at S Vermont Ave)
            ends_ = [tgt[q][0] for q in (rs[ri][0][1], rs[ri][-1][1]) if q in tgt]; most = max(0.0, max(ends_)) if len(ends_) == 2 else H.BRIDGE_MIN   # (w25: between two banks that were measured a bridge lies as they do; what passes under it is a crossing's matter)
            for d, s in rs[ri]:
                if lo_b[s] < 0 and s in tgt: continue
                lo_b[s] = max(lo_b[s], min(H.BRIDGE_MIN, Ug[s], most))
    over_rail = [(sample(ur, ud), rails[lo[1]][3] + c) for ur, ud, lo, c in cross if ur is not None and lo[0] == 't']
    # ── parts that touch nothing of each other ──
    par = list(range(N))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def u(a, b):
        if (a in fixed and fixed[a] == 0.0) or (b in fixed and fixed[b] == 0.0): return   # (the ground splits the graph; a sample given off it — over a tunnel, by the first pass — does not)
        a, b = f(a), f(b)
        if a != b: par[max(a, b)] = min(a, b)
    for a, b in edges: u(a, b)
    for ur, ud, lo, c in cross:
        if ur is not None and lo[0] == 'r': u(sample(ur, ud), sample(lo[1], lo[2]))
    for s, row in ties: [u(s, q) for q, _ in row]
    for s, row, sg in OVERS: [u(s, q) for q, _ in row]
    raised = set()
    for ur, ud, lo, c in cross:
        if ur is not None: raised.add(f(sample(ur, ud)))
    for s in range(N):
        if (lo_b[s] > 0 or s in cover or (s in tgt and abs(tgt[s][0]) > SEEN_TOL)) and s not in fixed: raised.add(f(s))
    for (a, b) in edges:                                                           # (a sample given off the ground — what is over a tunnel, laid by the first pass — raises the parts it borders)
        for p, q in ((a, b), (b, a)):
            if p in fixed and abs(fixed[p]) > 1e-9 and q not in fixed: raised.add(f(q))
    h = [0.0] * N
    for s, v in fixed.items(): h[s] = v
    comps = collections.defaultdict(list)
    for s in range(N):
        if s not in fixed and f(s) in raised: comps[f(s)].append(s)
    key = lambda s: (roads[pos[s][0]]['id'], round(pos[s][1], 3)) if pos[s][2] is None else ('n', pos[s][2])
    stats = collections.Counter(); broken = collections.defaultdict(list)
    for root in sorted(comps, key=lambda r: min(key(s) for s in comps[r])):
        V = sorted(comps[root], key=key)
        _solve_part(V, over_rail, h, fixed, lo_b, hi_b, edges, trip, cross, ties, sample, wlen, stats, broken, pos, roads, cover, tgt)
    audit.update(stats)
    audit['parts solved'] = len(comps); audit['ground: nodes where streets meet'] = len(ground); audit['ground: ramp feet on the street'] = len(foot)
    audit['one surface: samples tied'] = len(ties); audit['one surface: samples tied before the gore'] = len(TIE_IN); audit['decks at two layers side by side (edges overlapping in plan, not stacked): pairs'] = len(SIDE)
    for k, v in broken.items(): audit['broken: ' + k] = len(v)
    # ── the audit, from the heights alone (not from the programme's slacks): each kind of constraint, how many broken ──
    tol = 0.002; A = collections.Counter(); NOROOM.clear()
    def nr(kind, s, v):
        ri, d, _ = pos[s]; r = roads[ri]; k = min(len(r['p']) - 2, max(0, bisect.bisect_right(r['cl'], d) - 1)); NOROOM.append((kind, r['id'], round(d, 1), round(r['p'][k][0]), round(r['p'][k][1]), round(v, 3)))
    for s, v in fixed.items():
        if abs(h[s] - v) > tol: A['on the ground, not there'] += 1; nr('ground', s, h[s] - v)
    for (a, b_), (d, g, G) in edges.items():
        gr = abs(h[b_] - h[a]) / max(d, 1e-6)
        if gr * d > G * d + tol: A['grade over the steepest of its class'] += 1; nr('grade %.3f > %.3f' % (gr, G), a, gr)
        if gr * d > 0.15 * d + tol: A['grade over 15 %'] += 1
    for (a, m, z), (d1, d2, k_) in trip.items():
        if d1 < 1e-3 or d2 < 1e-3: continue
        c_ = abs((h[z] - h[m]) / d2 - (h[m] - h[a]) / d1)
        if c_ > k_ * (d1 + d2) / 2 + 1e-4: A['vertical curve sharper than 1 m/s²'] += 1; nr('curve %.4f > %.4f' % (c_, k_ * (d1 + d2) / 2), m, c_)
    for ur, ud, lo, c in cross:                                                    # (the ORDER at a crossing of two layers: the upper's deck — its underside a deck's depth under it — over the lower's surface; else a deck through a deck. Where the order holds and only the clearance is short: listed apart)
        if ur is None: s = sample(lo[1], lo[2]); bad = h[s] > c + tol
        else: s = sample(ur, ud); below = h[sample(lo[1], lo[2])] if lo[0] == 'r' else rails[lo[1]][3]; bad = h[s] < below + c - tol
        if ur is not None and h[s] - below < H.DEPTH - tol:
            if s in fixed and lo[0] == 'r' and roads[lo[1]]['tg'].get('tunnel') not in (None, 'no'): A['over a tunnel on the ground at grade (a ramp\'s foot: no room below 0, set apart)'] += 1; nr('tunnel at grade', s, below + H.DEPTH - h[s]); continue
            A['order wrong at a crossing (the upper not over the lower)'] += 1; nr('order', s, below + H.DEPTH - h[s]); continue
        if bad: A['clearance short'] += 1; nr('clearance', s, (below + c - h[s]) if ur is not None else h[s] - c)
    for s, w in ties:
        dv = h[s] - sum(cw * h[q] for q, cw in w)
        if abs(dv) > 0.03: A['one surface at two heights (> 3 cm)'] += 1; nr('one surface', s, dv)
    loose = {s for s, _ in NOTYET}
    for s, w in BACK:                                                              # (between two samples ten metres apart a crest at its sharpest lies 1.5 cm over the line between them)
        dv = h[s] - sum(cw * h[q] for q, cw in w)
        if abs(dv) > 0.08 and s not in loose and not any(q in loose for q, _ in w): A['one surface at two heights, seen from the other way (> 8 cm)'] += 1; nr('one surface (back)', s, dv)
    for s, w, sg in OVERS:
        dv = sg * (h[s] - sum(cw * h[q] for q, cw in w))
        if dv < H.CLEAR - tol: A['clearance short where decks overlap'] += 1; nr('clearance (overlap)', s, H.CLEAR - dv)
    off_ = sorted(((abs(h[s] - t) - SEEN_TOL, s) for s, (t, _) in tgt.items()), reverse=True); audit['measured: samples more than half a metre off it'] = sum(1 for v, _ in off_ if v > 0.5); audit['measured: samples more than 1.5 m off it'] = sum(1 for v, _ in off_ if v > 1.5)
    FAR[:] = [(round(v + SEEN_TOL, 1), roads[pos[s][0]]['id'], round(pos[s][1]), round(tgt[s][0], 1), round(h[s], 1)) for v, s in off_[:400] if v > 0.5]
    for s in range(N):
        if h[s] < lo_b[s] - tol: A["under a bridge's floor"] += 1
    for ur, ud, lo, c in cross:                                                    # (a street on the ground over a tunnel whose clearance is not kept: none — the tunnel goes under it)
        if ur is not None and is_tun(lo) and roads[ur]['cls'] not in FWY and roads[ur]['cls'] != RAIL and not roads[ur]['bridge'] and h[sample(ur, ud)] - h[sample(lo[1], lo[2])] < c - tol: A['over a tunnel by a street on the ground (no room below 0, set apart)'] += 1
    for s in cover:
        if h[s] > -H.CLEAR + tol: A['tunnel: samples not covered (cover short: open to the sky)'] += 1; nr('cover', s, h[s] + H.CLEAR)
    for s in range(N):
        if h[s] < -tol and lo_b[s] >= 0: A['below 0 outside a tunnel and its approaches'] += 1
    for k in ('order wrong at a crossing (the upper not over the lower)', 'over a tunnel by a street on the ground (no room below 0, set apart)', 'over a tunnel on the ground at grade (a ramp\'s foot: no room below 0, set apart)', 'on the ground, not there', 'grade over the steepest of its class', 'grade over 15 %', 'vertical curve sharper than 1 m/s²', 'clearance short', 'one surface at two heights (> 3 cm)', 'one surface at two heights, seen from the other way (> 8 cm)', 'clearance short where decks overlap', "under a bridge's floor", 'tunnel: samples not covered (cover short: open to the sky)', 'below 0 outside a tunnel and its approaches'):
        audit['audit: ' + k] = A[k]
    if report is not None: report.update({'broken': dict(broken), 'pos': pos, 'rs': rs, 'h': h, 'fixed': fixed, 'ties': ties, 'cross': cross, 'trip': trip, 'edges': edges, 'lo': lo_b})
    if _above is not None and '?' in _above:
        _above.clear(); _above.update({s: h[s] for s in range(N)}); return None, audit
    prof = {}; RAILS.clear()
    for ri, r in enumerate(roads):
        row = rs[ri]
        if ri >= nroads: RAILS[r['id'][6:]] = [(d, max(0.0, h[s])) for d, s in row]; continue
        if max(abs(h[s]) for _, s in row) < 0.05: continue                        # (below 0 is kept: a tunnel and its open cuts)
        prof[r['id']] = [(d, h[s] if h[s] < -0.005 else max(0.0, h[s])) for d, s in row]
    audit['roads off the ground'] = len(prof); audit['highest m'] = round(max((v for p in prof.values() for _, v in p), default=0), 1)
    audit['lowest m'] = round(min((v for p in prof.values() for _, v in p), default=0), 1); audit['roads below the ground somewhere'] = sum(1 for p in prof.values() if min(v for _, v in p) < -0.05)
    return prof, audit

def _below(roads, rs, fixed, lo_b, cover, audit):
    """a tunnel lies under the ground: its samples free below 0 (to −DEEP), each with its cover (h ≤ −CLEAR,
    yielding first) weighted by the length it stands for; the ramps that lead into a tunnel may lie below 0 within the
    reach of their steepest grade from a tunnel CLEAR down (Dijkstra along ramps, not through a sample on the ground):
    the open cuts' envelope. → the number of tunnels"""
    import heapq
    tun = 0; tunnel = set()
    for ri, r in enumerate(roads):
        if r['tg'].get('tunnel') in (None, 'no'): continue
        tun += 1; row = rs[ri]
        for k, (d, s) in enumerate(row):
            tunnel.add(s); fixed.pop(s, None); lo_b[s] = -DEEP
            cover[s] = cover.get(s, 0.0) + ((row[k + 1][0] - d) / 2 if k + 1 < len(row) else 0.0) + ((d - row[k - 1][0]) / 2 if k else 0.0)
    adj = collections.defaultdict(list)
    for ri, row in enumerate(rs):
        r = roads[ri]
        if not r['cls'].endswith('_link') and not r['tg'].get('dive'): continue        # (w47: a street that dives, held as a freeway by road_class.json: Sepulveda Boulevard's open cuts)
        for (d0, a), (d1, b) in zip(row, row[1:]):
            if a in fixed or b in fixed: continue
            adj[a].append((b, H.steep(r) * (d1 - d0))); adj[b].append((a, H.steep(r) * (d1 - d0)))
    reach = {s: H.CLEAR for s in tunnel}; pq = [(-v, s) for s, v in reach.items()]; heapq.heapify(pq)
    while pq:
        v, s = heapq.heappop(pq); v = -v
        if v < reach.get(s, 0.0) - 1e-9: continue
        for t, dv in adj[s]:
            if v - dv > reach.get(t, 0.0) + 1e-9: reach[t] = v - dv; heapq.heappush(pq, (-(v - dv), t))
    for s, v in reach.items():
        if s not in tunnel: lo_b[s] = -v
    audit['ground below 0: samples that may lie below 0 (tunnels, and ramps within reach of one)'] = len(reach)
    return tun

CROSSED, MOUTH_MOST, CLIMBED = 2.5, 120.0, 15.0                                      # m: past a crosswalk's middle a ramp may begin to climb; a crosswalk further in than that is no mouth's; and nearer than that to where the climb begins the ramp has hardly risen
def _walked(roads, at, foot, over, audit):
    """(B3) a ramp's mouth goes on to where the map draws a crosswalk over it: who walks along the street walks over the ramp there, on the ground. (Crenshaw Blvd's
    entry to I-405 north runs beside the street for 36 m and only then turns off: it climbed from its first metre, a metre up at the crosswalk, a deck over the
    street's outer lane. A3e: Imperial Highway's two by I-105 — one 94 m in, one where the map's next way begins, 101 m in: 1.9 and 1.4 m up.)
    → {(road, end): metres from that end that lie on the ground}; not where the ramp passes over another way before it"""
    link = lambda r: r['cls'].endswith('_link') and not r['bridge'] and r['tg'].get('tunnel') in (None, 'no'); out = {}
    def walks(r, e): return [d if e == 0 else r['cl'][-1] - d for d in r.get('walkover', ())]
    def clear(ri, e, d): L = roads[ri]['cl'][-1]; return not any(u == ri and (ud if e == 0 else L - ud) <= d for u, ud in over)
    for (ri, e), f in sorted(foot.items()):
        r = roads[ri]; L = r['cl'][-1]; far = r['nd'][-1] if e == 0 else r['nd'][0]
        own = max((d for d in walks(r, e) if d - f > CLIMBED and d <= MOUTH_MOST), default=None); on = []
        if L < MOUTH_MOST:
            for q in at[far]:
                if q == ri or not link(roads[q]) or far not in (roads[q]['nd'][0], roads[q]['nd'][-1]): continue
                a = 0 if roads[q]['nd'][0] == far else 1; w = max((d for d in walks(roads[q], a) if L + d - f > CLIMBED and L + d <= MOUTH_MOST), default=None)
                if w is not None and clear(q, a, w): on.append((q, a, w))
        if not on and own is None or not clear(ri, e, L if on else own): continue
        out[(ri, e)] = L if on else min(L, own + CROSSED); audit['ground: ramps on the ground as far as the crosswalk over them'] += 1
        for q, a, w in on: out[(q, a)] = max(out.get((q, a), 0.0), min(roads[q]['cl'][-1], w + CROSSED))
    return out

def _foot(r, e, streets, beyond=1.0):
    """how far from its end at the street a ramp's line lies on the streets' pavement (within `beyond` of a street's
    edge: world.py's held_far measures it so), stepping 0.5 m, at most half the ramp"""
    p, cl = r['p'], r['cl']
    def off(s):
        d = s if e == 0 else cl[-1] - s; k = min(len(p) - 2, max(0, bisect.bisect_right(cl, d) - 1)); t = (d - cl[k]) / max(1e-9, cl[k + 1] - cl[k])
        x, z = p[k][0] + (p[k + 1][0] - p[k][0]) * t, p[k][1] + (p[k + 1][1] - p[k][1]) * t; best = 1e9
        for q in streets:
            for (ax, az), (bx, bz) in zip(q['p'], q['p'][1:]):
                L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9; u = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L2))
                best = min(best, math.hypot(ax + (bx - ax) * u - x, az + (bz - az) * u - z) - q['w'] / 2)
        return best
    f = 0.0
    cap = min(cl[-1] / 2, max(q['w'] for q in streets))                           # (a ramp that leaves along the street, its line within a metre of the kerb for 100 m — Inglewood Ave's entry to I-405 N —, lies on the street for no more than the street's width: GUESSED, as if it left at 30°)
    while f < cap and off(f) < beyond: f += 0.5
    return f

BACK = []                                                                           # (w25) the same surface seen from the other way of each pair: not tied, but audited
NOTYET = []                                                                         # (B3) ties left out: a ramp's samples beside its freeway that it cannot have climbed to
def _reach(N, seeds, edges):
    """as high as a sample may be from the seeds' heights, climbing at each edge's grade (edges: {(a, b): (length, grade)}) (Dijkstra)"""
    import heapq
    adj = collections.defaultdict(list)
    for (a, b), (d, G) in edges.items(): adj[a].append((b, G * d)); adj[b].append((a, G * d))
    val = [math.inf] * N; pq = [(v, s) for s, v in seeds.items()]
    for v, s in pq: val[s] = min(val[s], v)
    heapq.heapify(pq)
    while pq:
        v, s = heapq.heappop(pq)
        if v != val[s]: continue
        for t, w in adj[s]:
            if v + w < val[t] - 1e-9: val[t] = v + w; heapq.heappush(pq, (v + w, t))
    return val

def _spread_up(N, fixed, edges):
    """as high as a sample may be coming down to the ground at its gentle grade (Dijkstra: no order)"""
    import heapq
    adj = collections.defaultdict(list)
    for (a, b), (d, g, G) in edges.items(): adj[a].append((b, g * d)); adj[b].append((a, g * d))
    val = [math.inf] * N; pq = [(v, s) for s, v in fixed.items()]
    for v, s in pq: val[s] = v
    heapq.heapify(pq)
    while pq:
        v, s = heapq.heappop(pq)
        if v != val[s]: continue
        for t, w in adj[s]:
            if v + w < val[t] - 1e-9: val[t] = v + w; heapq.heappush(pq, (v + w, t))
    return val

def _ties(roads, rs, cross):
    """(sample, [(sample, weight), …]): a sample of a freeway's or a ramp's way whose deck lies over another's (a ramp
    beside its freeway, two ramps that split, the express lanes drawn over I-405's) — lines within TIE_ANG, decks
    overlapping by TIE_MARGIN, the two not crossing and at one level by the map — is at its height there (interpolated
    on the nearest such way)"""
    TIE_IN.clear()
    crossing = {(ur, lo[1]) for ur, ud, lo, c in cross if ur is not None and lo[0] == 'r'}
    lay = lambda r: (r['layer'] if r['layer'] or not r['bridge'] else 1, r['bridge'])
    crossing |= {(b, a) for a, b in crossing}
    CELL = 40.0; G = collections.defaultdict(list)
    for fi, r in enumerate(roads):
        if r['cls'] not in FWY or not r.get('deck'): continue
        for k in range(len(r['p']) - 1):
            a, b = r['p'][k], r['p'][k + 1]
            for gx in range(int(math.floor(min(a[0], b[0]) / CELL)), int(math.floor(max(a[0], b[0]) / CELL)) + 1):
                for gz in range(int(math.floor(min(a[1], b[1]) / CELL)), int(math.floor(max(a[1], b[1]) / CELL)) + 1): G[(gx, gz)].append((fi, k))
    out = []; over = []; ca = math.cos(math.radians(TIE_ANG)); BACK[:] = []
    # (w25) a pair is tied ONE way only, the later of the two in this order onto the earlier: tied both ways, each a mean of the other's two nearest samples, the two could only be straight lines along the whole of what they share
    # — I-405's two carriageways, 700 m side by side, lay level at 6.5 where they come down to a metre
    def interp(fi, fd):
        row = rs[fi]; ds = [q[0] for q in row]; k = bisect.bisect_left(ds, fd)
        if k <= 0: return [(row[0][1], 1.0)]
        if k >= len(row): return [(row[-1][1], 1.0)]
        (d0, s0), (d1, s1) = row[k - 1], row[k]; tt = (fd - d0) / max(1e-9, d1 - d0); return [(s0, 1 - tt), (s1, tt)]
    rank = lambda i: (roads[i]['cls'].endswith('_link'), i)
    for ri, r in enumerate(roads):
        if not r.get('deck') or r['cls'] not in ('motorway', 'trunk', 'motorway_link', 'trunk_link'): continue
        for d, s in rs[ri]:
            k = min(max(0, bisect.bisect_right(r['cl'], d) - 1), len(r['p']) - 2); a, b = r['p'][k], r['p'][k + 1]
            L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9; ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; t = (d - r['cl'][k]) / L
            x, z = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            best = back = None
            near_ = {q for gx in range(int(math.floor((x - 30) / CELL)), int(math.floor((x + 30) / CELL)) + 1) for gz in range(int(math.floor((z - 30) / CELL)), int(math.floor((z + 30) / CELL)) + 1) for q in G.get((gx, gz), ())}   # (every segment within 30 m: decks reach 14 + 6 m)
            for fi, j in sorted(near_):
                F = roads[fi]
                if fi == ri: continue
                two = F['layer'] != r['layer']                                          # (the map's layers differ: one over the other — the upper clears the lower where their decks overlap)
                if not two and lay(F) != lay(r): continue                             # (one layer, one a bridge and the other not: side by side at one level where the bridge begins — neither one surface nor one over the other)
                if two and (F['tg'].get('tunnel') not in (None, 'no') or r['tg'].get('tunnel') not in (None, 'no')): continue
                if two and (set(F['nd']) & set(r['nd']) or (F['cls'] == r['cls'] == 'motorway' and F['tg'].get('ref') == r['tg'].get('ref'))): continue   # (ways that join, or two carriageways of one freeway: side by side where one's bridge begins — never one over the other)
                if not two and (ri, fi) in crossing: continue
                if not two and F['cls'].endswith('_link') and not set(F['nd']) & set(r['nd']): continue   # (over another ramp only where the two split or merge — share a node —, as heights.py's pairs: two ramps that only pass side by side, an entry beside an exit, each keeps its own)     # (the map puts them at two levels: one over the other, not one surface)
                p, q = F['p'][j], F['p'][j + 1]; M = math.hypot(q[0] - p[0], q[1] - p[1]) or 1e-9; vx, vz = (q[0] - p[0]) / M, (q[1] - p[1]) / M
                cos = ux * vx + uz * vz
                if abs(cos) < ca: continue
                tt = ((x - p[0]) * vx + (z - p[1]) * vz) / M
                if not 0.0 <= tt <= 1.0: continue
                lat = (x - p[0]) * (-vz) + (z - p[1]) * vx                           # (+: to the freeway's RIGHT — x east, z south; geom.right)
                if r.get('xs') or F.get('xs'):                                          # (round 7, freeway: each deck about its lanes' middle — xsec.py's shift to the right of its line — and its 'deck' widths about that)
                    lat += (XS.shift_at(r, d) if r.get('xs') else 0.0) * (1 if cos > 0 else -1) - (XS.shift_at(F, F['cl'][j] + M * tt) if F.get('xs') else 0.0)   # (xsec: r's lanes' middle less F's, in F's frame, + to its right — the sign was the other way, wrong by twice the shifts: with the rule on a ramp beside a freeway moved towards it was not tied to it)
                fw = F['deck'][0] if lat > 0 else F['deck'][1]
                rw = (r['deck'][1] if lat > 0 else r['deck'][0]) if cos > 0 else (r['deck'][0] if lat > 0 else r['deck'][1])
                if abs(lat) > fw + rw - TIE_MARGIN: continue
                if two:                                                                  # (two layers: one over the other only where they are STACKED — the one's line over the other's deck. Side by side, only their edges overlapping in plan, they keep their own heights: a ramp beside a bridge of the next layer, 159601735 by 159604027 north of I-105, was lifted a whole clearance over it, and the chain from (2443, 199) with it, to 13.2 m — a third level no crossing of its own asks for)
                    if abs(lat) < fw - TIE_MARGIN or abs(lat) < rw - TIE_MARGIN: over.append((s, fi, F['cl'][j] + M * tt, 1 if r['layer'] > F['layer'] else -1))
                    else: SIDE.add((min(r['id'], F['id']), max(r['id'], F['id'])))
                    continue
                q_ = (abs(lat), fi, F['cl'][j] + M * tt, abs(lat) < (r['lanes'] + F['lanes']) * 3.66 / 2 + (NOSE if XS.ON else 0.0))   # (xsec, round 7: with the rule on, up to the physical nose — the travelled ways' edges NOSE apart, HDM 504.2's 23-ft point — the paved gore is one pavement with both: the ramp's surface IS the mainline's there)   # (… the gore: where the two lines are farther apart than their travelled ways' half widths together — the lanes have parted; before it the two are one pavement)
                if rank(fi) > rank(ri):
                    if back is None or q_[0] < back[0]: back = q_
                elif best is None or q_[0] < best[0]: best = q_
            for q_, to in ((best, out), (back, BACK)):
                if q_ is None or (to is BACK and best is not None and best[0] < q_[0]): continue
                _, fi, fd, inner = q_
                if inner and to is out: TIE_IN.add(s)
                w = [(q, c) for q, c in interp(fi, fd) if c > 1e-9]
                if any(q == s for q, _ in w): continue                                # (w41: the two share this very sample, the node they part or meet at: one height already. Its own share left out of the mean, the rest asked for a part of the next sample's height — and I-405 came down to the ground at every exit whose lane was laid beside its own)
                if w: to.append((s, w))
    overs = {}
    for s, fi, fd, sg in over: overs[(s, fi)] = (interp(fi, fd), sg)                 # (one per sample and way)
    OVERS[:] = [(s, w, sg) for (s, fi), (w, sg) in sorted(overs.items())]
    return out

def _solve_part(V, over_rail, h, fixed, lo_b, hi_b, edges, trip, cross, ties, sample, wlen, stats, broken, pos, roads, cover={}, tgt={}):
    idx = {s: i for i, s in enumerate(V)}; n = len(V)
    cols = [n]                                                                     # (the next free column)
    c = list(0.0 if s in tgt else W_H * wlen[s] for s in V); lb = [lo_b[s] for s in V]; ub = [hi_b[s] if math.isfinite(hi_b[s]) else None for s in V]
    rows, cs, vs, b = [], [], [], []
    def var(cost, lo=0.0, hi=None):
        c.append(cost); lb.append(lo); ub.append(hi); cols[0] += 1; return cols[0] - 1
    def row(terms, rhs):                                                           # Σ coef·x ≤ rhs; terms: [(sample or ('v', col), coef)]
        k = len(b); r_ = rhs
        for t, co in terms:
            if isinstance(t, tuple): rows.append(k); cs.append(t[1]); vs.append(co)
            elif t in idx: rows.append(k); cs.append(idx[t]); vs.append(co)
            else: r_ -= co * h[t]                                                  # (a given height: a constant)
        b.append(r_)
    tags = []                                                                      # (column, kind, where) of the limits that may break
    Vs = set(V)
    for s in V:                                                                    # (w25: held to what was measured)
        if s in tgt: t, w = tgt[s]; e = var(W_SEEN * max(0.2, w)); tol = LOOK_TOL if s in LOOK else SEEN_TOL; row([(s, 1), (('v', e), -1)], t + tol); row([(s, -1), (('v', e), -1)], tol - t)
    E = sorted((e for e in edges if e[0] in Vs or e[1] in Vs))
    for (a, bb) in E:
        d, g, G = edges[(a, bb)]
        t = var(W_V); o1 = var(W_GM if (a, bb) in MAIN[0] else W_G); o2 = var(W_STEEP); o3 = var(100 * W_STEEP)
        row([(bb, 1), (a, -1), (('v', t), -1)], 0.0); row([(a, 1), (bb, -1), (('v', t), -1)], 0.0)
        row([(('v', t), 1), (('v', o1), -1)], g * d); row([(("v", t), 1), (("v", o2), -1)], G * d); row([(("v", t), 1), (("v", o3), -1)], 0.15 * d); tags.append((o3, "grade over 15 %", (a, bb), d))
        tags.append((o2, 'grade over the steepest (to 15 %)', (a, bb), d))
    for (a, m, z) in sorted(k for k in trip if k[1] in Vs or k[0] in Vs or k[2] in Vs):
        d1, d2, k_ = trip[(a, m, z)]
        if d1 < 1e-3 or d2 < 1e-3: continue
        q = var(W_K); lim = k_ * (d1 + d2) / 2
        co = [(z, 1 / d2), (m, -1 / d2 - 1 / d1), (a, 1 / d1)]
        row(co + [(('v', q), -1)], lim); row([(s, -v) for s, v in co] + [(('v', q), -1)], lim)
        if (a, m, z) in MAIN[1]: q2 = var(W_KM); l2 = KAPPA_M * (d1 + d2) / 2; row(co + [(('v', q2), -1)], l2); row([(s, -v) for s, v in co] + [(('v', q2), -1)], l2)
        gc = var(W_C); row(co + [(('v', gc), -1)], 0.0); row([(s, -v) for s, v in co] + [(('v', gc), -1)], 0.0)
        tags.append((q, 'vertical curve sharper than 1 m/s²', m, 1.0))
    for ur, ud, lo, cl in cross:
        if ur is None or lo[0] != 'r': continue
        su, sl = sample(ur, ud), sample(lo[1], lo[2])
        if su not in Vs and sl not in Vs: continue
        track = roads[ur]['cls'] == RAIL or roads[lo[1]]['cls'] == RAIL
        x = var(W_XT if track else W_X, 0.0, max(0.0, cl - H.DEPTH)); xo = var(W_ORDER)                  # (the clearance yields down to a deck's depth; below that the order would be wrong: never, but for a place that cannot be otherwise — then it is counted)
        row([(sl, 1), (su, -1), (('v', x), -1), (('v', xo), -1)], -cl); tags.append((x, 'clearance short', su, 1.0)); tags.append((xo, 'order wrong at a crossing', su, 1.0))
    for su, need in over_rail:                                                     # (over a track: the track's deck is given)
        if su not in Vs: continue
        x = var(W_X); row([(su, -1), (('v', x), -1)], -need); tags.append((x, 'clearance short', su, 1.0))
    for s, w, sg in OVERS:                                                         # (decks at two levels overlapping: the upper clears the lower)
        if s not in Vs and not any(q in Vs for q, _ in w): continue
        x = var(W_X); co = [(s, -1.0)] + [(q, cw) for q, cw in w]
        row([(t_, sg * v) for t_, v in co] + [(('v', x), -1)], -H.CLEAR); tags.append((x, 'clearance short (decks overlapping)', s, 1.0))
    for s, w in ties:
        if s not in Vs and not any(q in Vs for q, _ in w): continue
        p = var(W_TIE_IN if s in TIE_IN else W_TIE); co = [(s, 1.0)] + [(q, -cw) for q, cw in w]
        row(co + [(('v', p), -1)], 0.0); row([(q, -v) for q, v in co] + [(('v', p), -1)], 0.0); tags.append((p, 'one surface at two heights', s, 1.0))
    for s in sorted(cover):                                                        # (a tunnel's cover: its surface CLEAR under the ground — yields first)
        if s not in Vs: continue
        cv = var(W_COVER * cover[s]); row([(s, 1.0), (('v', cv), -1)], -H.CLEAR); tags.append((cv, 'tunnel cover short (open to the sky)', s, 1.0))
    A = sp.csr_matrix((vs, (rows, cs)), shape=(len(b), cols[0]))
    res = linprog(np.array(c), A_ub=A, b_ub=np.array(b), bounds=list(zip(lb, ub)), method='highs', options={'presolve': True})
    stats['parts: optimal'] += res.status == 0
    if res.status != 0: stats["parts: NOT optimal"] += 1; print("LP:", res.status, res.message, n, cols[0], len(b)); return
    x = res.x
    for i, s in enumerate(V): h[s] = float(x[i])
    for col, kind, where, d in tags:
        if x[col] > 1e-4: broken[kind].append((where, round(float(x[col]) / d, 4)))
