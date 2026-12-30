"""The cross-section of a carriageway (round 7, worker `freeway`; notes/w7-freeway.md). One rule for every one-way
freeway and ramp of the map, read from the map's tags and from freeway.json (facts marked seen / guess):

- its lanes: `lanes` × 3.66 m (HDM 301.1), placed across the map's line as its `placement` says (OSM: the line lies in
  the middle of, left of or right of lane k, counted from the left); `transition` or no placement: the position that
  keeps the carriageway's edge running on from the way it joins end to end — the edge away from a third way at that
  node (a ramp), else the left edge (a lane is added or dropped on the right) — so that no edge and no lane line steps
  sideways where two ways of one road meet;
- its shoulders: HDM Table 302.1 (read), by kind: a freeway by its lanes, a freeway-to-freeway connector, a ramp;
- the two directions of one road (one-way motorways of one ref, opposite in direction, their lines within
  `median_near`): kept at least the median's width apart (DATA: `seen` 5 m for I-405, else HDM 305.1's 22 ft as a
  guess) — each direction moved outward by half of what is missing, eased at 50:1 along the road (HDM 504.2(3)) where
  the other direction ends —; where the median is no wider than `median_paved_max` it is paved (each direction's left
  shoulder reaches the middle) with a concrete barrier down its middle.
Everything is a shift of the travelled way's centre to the RIGHT of the map's line (metres) and the shoulders' widths,
as functions of the distance along the way — world.py's structure() writes the deck about the shifted line and the
route builder drives the lanes there."""
import re
import os, json, math, bisect, collections

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'freeway.json')))
L = DATA['lane']['w']
MAIN = DATA.get('mainlines', {}).get('rows', [])
CAR = ('motorway', 'motorway_link', 'trunk_link')
STEP = 5.0                                     # m: the median's field is worked out every this along a way
NEAR = DATA['median_near']['w']; PAVED = DATA['median_paved_max']['w']; BARRIER = DATA['median_barrier']['w']
RATIO = DATA['taper']['ratio']
ON = os.environ.get('XSEC_ON', '1') == '1'     # (xsec, round 7: the rule OFF as delivered — XSEC_ON=1 turns it on, for the bench and a bake; with it on the last whole bake (9/12, scratch bake-final3) held 26 routes against 8: the S12 merge's sideways jerk, notes/w7-xsec.md)
SHIFTS = ON                                    # (bake 7: no carriageway is moved — see plan())
TABLE = ON                                     # (bake 7: the old shoulders, not Table 302.1's)
AUX = ON and os.environ.get('XSEC_AUX', '1') == '1'   # (xsec: a ramp's lanes beside its freeway's outer lanes at a terminal — `aux` below — kept with the rule on)
OLD_SH = {'motorway': (2.4, 3.0), 'motorway_link': (1.2, 2.4), 'trunk_link': (1.2, 2.4)}
AUX_HOLD, AUX_SIGMA = float(os.environ.get('XSEC_HOLD', 30.0)), float(os.environ.get('XSEC_SIGMA', 50.0))                # m (xsec): the aux lane's move held this far past its need either way, then eased by a Gaussian of this (GUESSED; the bench: σ 35 m left 3.10 m/s³ of sideways jerk at the Inglewood exit, 50 m none over the limit)
# (xsec2) AUX_SIDE, the ramp's lane exactly beside the freeway's outer lane from the node before its blend begins: per terminal, from the lane change's need (below); XSEC_SIDE=<m> overrides it, for the bench
BELL = os.environ.get('XSEC_BELL', '0') == '1'; REFLECT = os.environ.get('XSEC_REFLECT', '1') == '1'   # (xsec's bell and its variant (c), the reflection past the node: for the bench's proof only)
AUX_J = float(os.environ.get('XSEC_J', 2.5))   # m/s³ (xsec2): the sideways jerk a blend is laid for — under route-feel.json's 3 (the gate), a margin (XSEC_J: the bench's try)
TERM_BLEND = []                                # (xsec2) each terminal's blend: ramp, end, node, d, v, L — for the notes and the bench
AUX_REACH = 400.0                              # m from the node: how far along a ramp (and the ramps before or after it) its lanes are kept beside its freeway's outer lanes (GUESSED: beyond any terminal's side-by-side stretch on the map)
AUDIT = collections.Counter()
BY_ID = {}
PART_EASE, LINE_EASE, LINE_SIGMA = 80.0, 25.0, 6.0   # m
NOTAPER = set()                                 # (road id, 0 / 1): a join at a sharp bend, no lane tapers into it
JIDX = {}                                      # (road id, 0 its start / 1 its end) → [(the other way, keep, a third way there)]
JOINS = []                                     # (a, b, keep, node, a third way there, a terminal: the mainline through a node a ramp meets)


PAVING = {w: k for k, v in json.load(open(os.path.join(HERE, 'paving_read.json'))).items() if k != 'note' for w in v}


def main_row(tg):
    """(w28) the row of a freeway whose lanes were seen and measured (freeway.json `mainlines`), or None"""
    if tg.get('highway') != 'motorway': return None
    refs = set((tg.get('ref') or '').split(';')); return next((q for q in MAIN if q['ref'] in refs), None)


def paved_max(r):
    """how far apart the two directions' innermost lanes may lie and still share one paved median"""
    refs = set((r['tg'].get('ref') or '').split(';')); return next((m['paved_max'] for m in DATA['median'] if m['ref'] in refs and 'paved_max' in m), PAVED)


def lane_w(tg):
    """how wide a road's lanes are where it is a freeway or a ramp: as measured (`mainlines`), else 12 ft"""
    if tg.get('dive'): return DATA['dive']['lane']                                  # (w47: a street in its open cut and its tunnel, road_class.json: as measured there)
    q = main_row(tg); return q['w'] if q else L


def paved_with(r):
    """asphalt or concrete: as seen from the road (freeway.json `surface`), else as the aerial picture shows it (paving.py), else as the map says, else concrete"""
    w = re.split('[#~]', str(r['id']))[0]
    return 'asphalt' if (DATA['surface']['ways'].get(w, {}).get('surface') or PAVING.get(w) or r['tg'].get('surface')) == 'asphalt' else 'concrete'


def placement_pos(tg, n):
    """where the map's line lies, metres from the left edge of the lanes (None: the map does not say)"""
    p = tg.get('placement') or ''
    kind, _, k = p.partition(':')
    if not k.isdigit(): return None
    k = int(k); w = lane_w(tg)
    if not 1 <= k <= max(1, n) + 1: return None
    return {'middle_of': (k - 0.5) * w, 'left_of': (k - 1) * w, 'right_of': k * w}.get(kind)


def _dir_at(r, end, d=30.0):
    """unit vector along r's travel at its start (end 0) or end (end 1), over the first / last d metres"""
    p, cl = r['p'], r['cl']
    if end == 0:
        a = p[0]; k = min(len(p) - 1, max(1, bisect.bisect_left(cl, d))); b = p[k]
    else:
        b = p[-1]; k = max(0, min(len(p) - 2, bisect.bisect_right(cl, cl[-1] - d) - 1)); a = p[k]
    l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9; return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)


def _pt_from(r, n, d=30.0):
    """a point d metres into r from its node n (its start or end)"""
    p, cl = r['p'], r['cl']
    if r['nd'][0] == n: dd = min(d, cl[-1])
    elif r['nd'][-1] == n: dd = max(0.0, cl[-1] - d)
    else:
        i = r['nd'].index(n); dd = min(cl[-1], cl[i] + d) if True else 0.0
    k = min(len(p) - 2, max(0, bisect.bisect_right(cl, dd) - 1)); t = (dd - cl[k]) / ((cl[k + 1] - cl[k]) or 1e-9)
    return (p[k][0] + (p[k + 1][0] - p[k][0]) * t, p[k][1] + (p[k + 1][1] - p[k][1]) * t)


def _side(u, o, q):
    """> 0: q lies to the right of a line through o along u"""
    return (q[0] - o[0]) * -u[1] + (q[1] - o[1]) * u[0]


def plan(roads):
    """works out every one-way carriageway's cross-section: r['xs'] = dict(tw, c, shl, shr, conn, ...)"""
    AUDIT.clear(); TERM_BLEND.clear()
    car = [r for r in roads if r['cls'] in CAR and r['oneway'] and len(r['p']) >= 2]
    by_id = {r['id']: r for r in car}; BY_ID.clear(); BY_ID.update(by_id)
    ins, outs, through = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
    for r in car:
        outs[r['nd'][0]].append(r); ins[r['nd'][-1]].append(r)
        for n in r['nd']: through[n].append(r)
    for r in roads:
        if r['cls'] == 'motorway':
            for n in r['nd']: through.setdefault(n, through[n])
    # freeway-to-freeway connectors: links that leave one freeway and reach another of another ref by links only
    def reaches(r, fwd, seen):
        n = r['nd'][-1] if fwd else r['nd'][0]
        refs = {q['tg'].get('ref') for q in through[n] if q['cls'] == 'motorway'}
        if refs: return refs
        out = set()
        for q in (outs[n] if fwd else ins[n]):
            if q['cls'] != 'motorway' and q['id'] not in seen: seen.add(q['id']); out |= reaches(q, fwd, seen)
        return out
    SH = DATA['shoulders']
    def table(t, n):
        k = max(int(x) for x in t if int(x) <= max(1, n)) if any(int(x) <= max(1, n) for x in t) else min(int(x) for x in t)
        return tuple(t[str(k)])
    for r in car:
        n = r['lanes']; lw = lane_w(r['tg']); tw = n * lw
        if r['cls'] == 'motorway': kind, sh = 'motorway', table(SH['motorway'], n)
        else:
            a, b = reaches(r, False, {r['id']}), reaches(r, True, {r['id']})
            conn = bool(a and b and (a | b) - (a & b) or (a and b and len(a | b) > 1))
            kind, sh = ('connector', table(SH['connector'], n)) if conn else ('ramp', table(SH['ramp'], n))
        wk = DATA.get('widths', {}).get(str(r['id']).split('#')[0])
        if wk:                                                                    # (a width between the barriers seen: the shoulders are what is left, 1 : 2)
            room = max(0.6, wk['w'] - tw); sh = (room / 3, 2 * room / 3); AUDIT['carriageways: width between barriers seen'] += 1
        pos = placement_pos(r['tg'], n)
        r['xs'] = dict(tw=tw, lw=lw, kind=kind, shl=sh[0], shr=sh[1], c=None if pos is None else tw / 2 - pos, said=pos is not None,
                       surface=paved_with(r))
        AUDIT['carriageways'] += 1; AUDIT['carriageways: placement from the map'] += 1 if pos is not None else 0
        AUDIT['carriageways: ' + kind] += 1
    # joins of two ways of one road end to end: which edge runs on (keep: −1 the left, +1 the right)
    links = []
    for n in sorted(set(ins) | set(outs), key=str):                              # (xsec5: in one stated order — a set's order changes from process to process: index.json `xsec_steps` came out in another order from bake to bake)
        a_, b_ = ins.get(n, []), outs.get(n, [])
        for cls in ('motorway', 'link'):
            A = [r for r in a_ if (r['cls'] == 'motorway') == (cls == 'motorway')]; B = [r for r in b_ if (r['cls'] == 'motorway') == (cls == 'motorway')]
            if not A or not B or (len(A) > 1 and len(B) > 1): continue
            if len(A) == 1 and len(B) == 1:
                a, b = A[0], B[0]; u = _dir_at(a, 1); o = a['p'][-1]
                third = [q for q in through[n] if q is not a and q is not b]
                sides = [_side(u, o, _pt_from(q, n)) for q in third]
                keep = (-1 if sides[0] > 0 else 1) if sides else -1
                if not sides and any('merge_to_right' in (a['tg'].get('turn:lanes', '').split('|')[:1] + ['']) for _ in (0,)): keep = 1
                links.append((a, b, keep))
            elif len(A) == 1:                                                   # a parting of two of one class: each branch keeps its own outer edge
                a = A[0]; u = _dir_at(a, 1); o = a['p'][-1]
                Bs = sorted(B, key=lambda q: _side(u, o, _pt_from(q, n)))
                links.append((a, Bs[0], -1)); links.append((a, Bs[-1], 1))
            else:                                                                 # two joining into one
                b = B[0]; u = _dir_at(b, 0); o = b['p'][0]
                As = sorted(A, key=lambda q: _side(u, o, _pt_from(q, n, 30.0)))
                links.append((As[0], b, -1)); links.append((As[-1], b, 1))
    JOINS[:] = []
    for a, b, keep in links:
        n = a['nd'][-1]; third = [q for q in through[n] if q is not a and q is not b]
        JOINS.append((a['id'], b['id'], keep, n, bool(third), a['cls'] == b['cls'] == 'motorway' and any(q['cls'] != 'motorway' for q in third)))
    JIDX.clear(); NOTAPER.clear()
    for a, b, keep, n, third, term in JOINS:                                     # (a join at a bend sharper than 15°: no lane tapers into the bend — a car's arc cuts its inside —; the lane ends at the joint)
        ua, ub = _dir_at(by_id[a], 1, 20.0), _dir_at(by_id[b], 0, 20.0)
        if SHIFTS and ua[0] * ub[0] + ua[1] * ub[1] < math.cos(math.radians(15)): NOTAPER.add((a, 1)); NOTAPER.add((b, 0)); AUDIT['joins at a bend over 15°: no taper into it'] += 1
        JIDX.setdefault((a, 1), []).append((b, keep, third)); JIDX.setdefault((b, 0), []).append((a, keep, third))
    nb = collections.defaultdict(list)
    for a, b, keep in links: nb[a['id']].append((b, keep, 1)); nb[b['id']].append((a, keep, -1))
    def spread(start):
        todo = [start]
        while todo:
            r = todo.pop(); c = r['xs']['c']
            for q, keep, fwd in nb[r['id']]:
                if q['xs']['c'] is not None: continue
                # fwd: q follows r (c_q = c_r − keep·(n_q − n_r)·L/2); else r follows q (c_q = c_r + keep·(n_r − n_q)·L/2), the same form
                q['xs']['c'] = c - keep * (q['xs']['tw'] - r['xs']['tw']) / 2; q['xs']['from'] = r['id']; todo.append(q)
                AUDIT['carriageways: placement from the way it runs on from'] += 1
    for r in sorted(car, key=lambda r: str(r['id'])):
        if r['xs']['c'] is not None and r['xs']['said']: spread(r)
    for r in sorted(car, key=lambda r: str(r['id'])):
        if r['xs']['c'] is None: r['xs']['c'] = 0.0; AUDIT['carriageways: placement nowhere said (centred)'] += 1; spread(r)
    # a ramp's place handed on along a chain of ramps (each join keeping one edge) can wander off its own line: a ramp
    # whose map line would lie outside its own lanes is laid with its line at its lanes' edge, eased at 1 : RATIO from
    # the edge of the way it took its place from (no step there)
    for r in car:
        xs = r['xs']; lim = xs['tw'] / 2
        if r['cls'] == 'motorway' or xs['said'] or abs(xs['c']) <= lim or 'from' not in xs: continue
        D = xs['c'] - max(-lim, min(lim, xs['c'])); xs['c'] -= D; f = by_id.get(xs['from'])
        Lt = min(max(RATIO * abs(D), 60.0), r['cl'][-1])
        xs.setdefault('ease', []).append((D, Lt) if f is not None and f['nd'][-1] == r['nd'][0] else (D, -Lt)); AUDIT['ramps: place handed on along ramps brought back to its own line'] += 1
    # where both ways say their placement and the edge that runs on would still step (the map's line moves to another
    # lane at the node), the later way is eased from the earlier's edge to its own at 1 : RATIO (HDM 504.2(3)) — no step
    for a, b, keep in links:
        ea = a['xs']['c'] + keep * a['xs']['tw'] / 2; eb = b['xs']['c'] + keep * b['xs']['tw'] / 2; D = ea - eb
        if abs(D) <= 0.15: continue
        Lt = min(RATIO * abs(D), 0.8 * b['cl'][-1])
        b['xs'].setdefault('ease', []).append((D, Lt)); AUDIT['joins: an edge eased from the way before (the map\'s line moves lane)'] += 1
    # the median: the two directions of one road
    fw = [r for r in car if r['cls'] == 'motorway' and r['tg'].get('ref')]
    grid = collections.defaultdict(list)
    for r in fw:
        for k in range(len(r['p']) - 1):
            (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]
            for gx in range(int((min(ax, bx) - NEAR) // 50), int((max(ax, bx) + NEAR) // 50) + 1):
                for gz in range(int((min(az, bz) - NEAR) // 50), int((max(az, bz) + NEAR) // 50) + 1): grid[(gx, gz)].append((r, k))
    refs = lambda r: set(r['tg'].get('ref', '').split(';'))
    def median_w(r):
        for m in DATA['median']:
            if m['ref'] in refs(r): return m['w']
        return DATA['median_default']['w']
    def partner(r, x, z, u):
        """the other direction to the left of (x, z): (distance, it, its distance along)"""
        best = None
        for q, k in grid.get((int(x // 50), int(z // 50)), ()):
            if q is r or not (refs(q) & refs(r)): continue
            (ax, az), (bx, bz) = q['p'][k], q['p'][k + 1]; dx, dz = bx - ax, bz - az; Lq = math.hypot(dx, dz) or 1e-9
            if (dx * u[0] + dz * u[1]) / Lq > -0.9: continue
            t = max(0.0, min(1.0, ((x - ax) * dx + (z - az) * dz) / Lq ** 2)); px, pz = ax + dx * t, az + dz * t
            s = _side(u, (x, z), (px, pz))
            if s >= 0: continue
            d = math.hypot(px - x, pz - z)
            if d <= NEAR and (best is None or d < best[0]): best = (d, q, q['cl'][k] + Lq * t)
        return best
    def frame(r, d):
        p, cl = r['p'], r['cl']; k = min(len(p) - 2, max(0, bisect.bisect_right(cl, d) - 1)); t = (d - cl[k]) / ((cl[k + 1] - cl[k]) or 1e-9)
        u = ((p[k + 1][0] - p[k][0]) / ((cl[k + 1] - cl[k]) or 1e-9), (p[k + 1][1] - p[k][1]) / ((cl[k + 1] - cl[k]) or 1e-9))
        return p[k][0] + (p[k + 1][0] - p[k][0]) * t, p[k][1] + (p[k + 1][1] - p[k][1]) * t, u
    samples = {}
    for r in car:
        Lr = r['cl'][-1]; n = max(1, int(math.ceil(Lr / STEP))); ds = [Lr * i / n for i in range(n + 1)]
        if ON and r['cls'] != 'motorway' and os.environ.get('XSEC_DENSE', '1') == '1':                                      # (xsec2: a ramp's move is sampled every 2 m AND at the map's own vertices: the move E/cos θ makes up for a kink of the map's line only where it is sampled at the kink — between 5 m samples, linear, it left the kink in the lane, smoothed into a 0.5 m jog: 3.07 m/s³ at the Hawthorne Blvd exit)
            m2 = max(1, int(math.ceil(Lr / 2.0))); ds = sorted(set([round(Lr * i / m2, 3) for i in range(m2 + 1)] + [round(c, 3) for c in r['cl']]))
        ms, pt = [], []
        for d in ds:
            if r in fw:
                x, z, u = frame(r, d); b = partner(r, x, z, u)
            else: b = None
            if b is None: ms.append(0.0); pt.append(None); continue
            dist, q, qd = b
            gap0 = dist - (r['xs']['tw'] / 2 - shift_at(r, d)) - (q['xs']['tw'] / 2 - shift_at(q, qd))
            ms.append(max(0.0, median_w(r) - gap0) / 2); pt.append((q, qd, dist))
        samples[r['id']] = [ds, ms, pt]
    # eased along the road at 1 : RATIO, across the joins of its ways
    joins = [(a, b) for a, b, keep in links if a['cls'] == b['cls'] == 'motorway']
    for _ in range(60):
        moved = False
        for r in car:
            ds, ms, _ = samples[r['id']]
            for i in range(1, len(ds)):
                v = ms[i - 1] - (ds[i] - ds[i - 1]) / RATIO
                if v > ms[i] + 1e-6: ms[i] = v; moved = True
            for i in range(len(ds) - 2, -1, -1):
                v = ms[i + 1] - (ds[i + 1] - ds[i]) / RATIO
                if v > ms[i] + 1e-6: ms[i] = v; moved = True
        for a, b in joins:
            ma, mb = samples[a['id']][1], samples[b['id']][1]
            if abs(ma[-1] - mb[0]) > 1e-6: v = max(ma[-1], mb[0]); ma[-1] = mb[0] = v; moved = True
        if not moved: break
    for r in car:
        ds, ms, pt = samples[r['id']]
        r['xs']['ds'] = ds; r['xs']['m'] = ms
    # a ramp beside its freeway at a terminal (the map draws both lines through one node, the ramp's at a slant): its
    # lanes run beside the freeway's outer lanes — of the wider of the freeway's two ways there (an entrance's added lane,
    # an exit's dropped or option lane) — as an auxiliary lane, and leave them where the map's line has come out that
    # far: the ramp's lanes are moved out (aux) to no nearer the freeway's line than its outer lanes, along it and the
    # ramps before or after it within AUX_REACH of the node; eased over some 40 m (a Gaussian), no kink to drive
    raw = collections.defaultdict(dict)
    def lat_to(qs, x, z):
        best = None
        for q in qs:
            P = q['p']
            for k in range(len(P) - 1):
                (ax, az), (bx, bz) = P[k], P[k + 1]; dx, dz = bx - ax, bz - az; L2 = dx * dx + dz * dz or 1e-9; t = max(0.0, min(1.0, ((x - ax) * dx + (z - az) * dz) / L2))
                d = math.hypot(ax + dx * t - x, az + dz * t - z)
                if best is None or d < best[0]:
                    l = math.sqrt(L2); best = (d, ((x - ax) * -dz / l + (z - az) * dx / l), q, q['cl'][k] + l * t, (dx / l, dz / l))
        return best
    # (xsec2, round 7) THE RAMP'S LANE AT A TERMINAL IS AN OFFSET OF THE FREEWAY'S LINE, joined to the ramp's own map line
    # by ONE blend whose length comes from the sideways-jerk limit. From the node back (an entrance) or on (an exit)
    # along the ramp's chain for AUX_SIDE m the ramp's lanes' middle lies at T — beside the freeway's outer lanes — exactly:
    # the move E/cosθ (E: what is missing to T across the freeway, θ: the ramp's slant to it), so the lane is parallel to
    # the freeway by construction (value, slope and curvature: the freeway's). Beyond, the move is w·E/cosθ with w a
    # septic (1 − (35u⁴ − 84u⁵ + 70u⁶ − 20u⁷), u from 0 to 1 over the blend): its first three derivatives 0 at both ends —
    # no kink in the line, its curvature or the curvature's rate where the blend begins or ends. Its length: a septic that
    # takes up a sideways distance d at speed v has sideways jerk up to 52.5·d·v³/L³ → L = (52.5·d·v³/J)^(1/3) with
    # J = AUX_J (2.5 m/s³, under route-feel's 3), d the most the blend moves the line off the offset (|E| over the blend,
    # worked out again for the L found), v the ramp's speed (the map's maxspeed, else the class's — world.py ROAD; the
    # posted speed: no route is known when the cross-section is laid, and a route is never faster there). A chain shorter
    # than the blend needs: the blend runs to the chain's end and is counted (audit: blends shorter than the limit asks).
    # It replaces the bell added to the map's slant (xsec: σ 50 m, cut off at the node — at S12 the ramp's lane met the
    # freeway's at the map's slant: 4.1 m/s³).
    if BELL:                                                                      # (xsec's construction, kept for the bench's proof only: XSEC_BELL=1)
        for r in car:
            if r['cls'] == 'motorway': continue
            for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
                qs = [q for q in through[n] if q['cls'] == 'motorway' and q.get('xs')]
                if not qs: continue
                q = max(qs, key=lambda q: q['xs']['tw']); qd = q['cl'][q['nd'].index(n)]
                i = q['nd'].index(n); a_, b_ = q['p'][max(0, i - 1)], q['p'][min(len(q['p']) - 1, i + 1)]; l = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1e-9
                u = ((b_[0] - a_[0]) / l, (b_[1] - a_[1]) / l); sd = 1 if _side(u, q['p'][i], _pt_from(r, n)) > 0 else -1
                T = shift_at(q, qd) + sd * (q['xs']['tw'] / 2 - r['xs']['tw'] / 2)            # (the ramp's lanes' middle, q-right of q's line, as its outer lanes)
                AUDIT['ramps: beside their freeway at a terminal as an auxiliary lane'] += 1
                cur, along, fwd = r, 0.0, e == 0; seen = set(); chain = []
                while cur is not None and along < AUX_REACH and cur['id'] not in seen:
                    seen.add(cur['id']); ds = cur['xs']['ds']; Lc = cur['cl'][-1]; tw_ok = abs(cur['xs']['tw'] - r['xs']['tw']) < 0.05
                    for k, d in enumerate(ds):
                        a2 = along + (d if fwd else Lc - d)
                        x, z, uu = _frame(cur, d); b = lat_to(qs, x, z)
                        need = 0.0
                        if a2 <= AUX_REACH and b is not None and b[0] <= 40.0:
                            centre = b[1] + shift_at(cur, d) + (sd * (r['xs']['tw'] - cur['xs']['tw']) / 2 if not tw_ok else 0.0)
                            need = max(0.0, T - centre) if sd > 0 else min(0.0, T - centre)
                        chain.append((a2, cur['id'], k, need))
                    along += Lc
                    nxt = [q2 for q2 in (outs[cur['nd'][-1]] if fwd else ins[cur['nd'][0]]) if q2['cls'] != 'motorway']
                    cur = nxt[0] if len(nxt) == 1 else None
                # (xsec, round 7) the move eased ALONG THE CHAIN, as one curve over the ways' joins: the need widened by
                # AUX_HOLD either way (a running max: the lane stays beside a little past where the map's line is out by
                # itself), then a Gaussian of AUX_SIGMA — smooth to every order, so the car's line has no kink in its
                # curvature: a kink is what sawed the wheel (freeway's bake 5: 4.97 m/s³ at the Hawthorne exit; the move
                # was eased way by way and held up to the need by a max(), both kinks)
                chain.sort(); A_ = [c[0] for c in chain]; V_ = [c[3] for c in chain]
                if not any(abs(v) > 0.01 for v in V_): continue
                lo_, out_ = 0, []
                for i_, a in enumerate(A_):
                    w_ = [V_[j] for j in range(len(A_)) if abs(A_[j] - a) <= AUX_HOLD]
                    out_.append(max(w_, key=abs))
                for i_, a in enumerate(A_):
                    w_ = [(math.exp(-0.5 * ((A_[j] - a) / AUX_SIGMA) ** 2), out_[j]) for j in range(len(A_)) if abs(A_[j] - a) < 3 * AUX_SIGMA]
                    w_ += [(math.exp(-0.5 * ((-A_[j] - a) / AUX_SIGMA) ** 2), 2 * out_[0] - out_[j]) for j in range(1, len(A_)) if e == 1 and REFLECT and abs(-A_[j] - a) < 3 * AUX_SIGMA]   # (an entrance's: the curve run on past the node by its own point reflection: the eased move keeps the need's value AND slope there — the ramp's lane parallel to the freeway's outer lane at the node; cut off one-sided it flattened, and the lane met the freeway's at the map's slant: a kink, the wheel sawn at 4 m/s³ at the S12 merge)
                    g = sum(p * q for p, q in w_) / sum(p for p, _ in w_)
                    old = raw[chain[i_][1]].get(chain[i_][2], 0.0)
                    if abs(g) > abs(old): raw[chain[i_][1]][chain[i_][2]] = g
    else:
        sept = lambda u: 1.0 - (lambda u: u ** 4 * (35 - 84 * u + 70 * u * u - 20 * u ** 3))(min(1.0, max(0.0, u)))
        for r in car:
            if r['cls'] == 'motorway': continue
            for e, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
                qs = [q for q in through[n] if q['cls'] == 'motorway' and q.get('xs')]
                if not qs: continue
                if (r.get('laid') or {}).get(e):                                  # (w41: it lies on its lane as seen, freeway.json `terminal`: nothing to move, no stretch beside the freeway's lanes; the car stays in the through lane until its S)
                    r['xs'].setdefault('laid', {})[e] = True; r['xs'].setdefault('side', {})[e] = 0.0; r['xs'].setdefault('skip', {})[e] = True; AUDIT['ramps: on their own lane as seen at their freeway'] += 1
                    r['xs']['shr'] = max(r['xs']['shr'], max(q['xs']['shr'] for q in qs)); continue   # (its outer shoulder goes on from the freeway's, as wide; to its own width it comes at its far end, where the ramp's next way begins)
                q = max(qs, key=lambda q: q['xs']['tw'])
                # (xsec2) the S's length here (below) and the freeway's own lane beside: where the map adds (an entrance) or
                # drops (an exit) a lane at the node for less than the S needs, that lane is no lane to change into — the
                # route keeps to the through lanes (world.py fwy_offsets: xs['skip']) and its S lies on the ramp's
                # side-by-side stretch (the Inglewood Ave entrance north: 6 lanes for 29 m; the route came onto the 6th
                # past the node and ran off the deck where it ends)
                v = r.get('v') or 18.0; sl = (60.0 * (r['xs']['tw'] / 2 + q['xs']['lw'] / 2) * v ** 3 / AUX_J) ** (1 / 3)
                up_, dn_ = [q2 for q2 in ins[n] if q2['cls'] == 'motorway'], [q2 for q2 in outs[n] if q2['cls'] == 'motorway']
                mine_, other_ = (dn_, up_) if e == 1 else (up_, dn_)
                qside = max(other_, key=lambda q2: q2['xs']['tw']) if other_ else None   # (xsec3: the freeway way the ramp's lanes run beside)
                fw_beside = 0.0; wider = bool(mine_ and other_ and mine_[0]['xs']['tw'] > max(q2['xs']['tw'] for q2 in other_) + 1.0 and not mine_[0]['tg'].get('accel'))   # (B3: not the lane to join on that world.accel_lanes lays where the map has none: there the lane change stays on the stretch before the point, the lane beyond it is the ramp's running out)
                if wider:
                    cur2, seen2 = mine_[0], set()
                    while cur2 is not None and cur2['id'] not in seen2 and cur2['xs']['tw'] >= mine_[0]['xs']['tw'] - 0.05 and fw_beside < sl and cur2['tg'].get('accel') != 'yes':   # (w25: the taper a short lane runs on over, accel 'end', is a lane to come over from: the car moves in faster than it narrows)
                        seen2.add(cur2['id']); fw_beside += cur2['cl'][-1]
                        nx2 = [q2 for q2 in (outs[cur2['nd'][-1]] if e == 1 else ins[cur2['nd'][0]]) if q2['cls'] == 'motorway']
                        cur2 = nx2[0] if len(nx2) == 1 else None
                    if fw_beside < sl: r['xs'].setdefault('skip', {})[e] = True; AUDIT['xsec: a lane the map adds or drops at the node shorter than the S: the route keeps to the through lanes'] += 1   # (tried: the ramp laid on the through lanes instead — bench n-d: its lane then crossed the gore's rail at the nose, 37 wheels on a parapet)
                qd = q['cl'][q['nd'].index(n)]
                i = q['nd'].index(n); a_, b_ = q['p'][max(0, i - 1)], q['p'][min(len(q['p']) - 1, i + 1)]; l = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1e-9
                u = ((b_[0] - a_[0]) / l, (b_[1] - a_[1]) / l); sd = 1 if _side(u, q['p'][i], _pt_from(r, n)) > 0 else -1
                T = shift_at(q, qd) + sd * (q['xs']['tw'] / 2 - r['xs']['tw'] / 2)            # (the ramp's lanes' middle, q-right of q's line, as its outer lanes)
                AUDIT['ramps: beside their freeway at a terminal as an auxiliary lane'] += 1
                # (xsec2) the chain walked along EVERY branch (where the ramp parts in two, or two join, the blend goes on along
                # each: the Hawthorne Blvd exit's ramp parts 111 m from the node, short of the blend it needs); each branch's
                # reach ends where its map line leaves the freeway's reach (90 m) or E jumps (the nearest freeway segment
                # changes); the blend fits the shortest
                fwd = e == 0; chain = []; ADJ = {}; reach_b = []; stack = [(r, 0.0, frozenset(), None)]; reach_b_inf = 1e9; part_at = reach_b_inf
                while stack:
                    cur, along, seen, prevE = stack.pop()
                    if cur['id'] in seen or along >= AUX_REACH: reach_b.append(along); continue
                    seen = seen | {cur['id']}; ds = cur['xs']['ds']; Lc = cur['cl'][-1]; tw_ok = abs(cur['xs']['tw'] - r['xs']['tw']) < 0.05; bad = None
                    for k, d in (enumerate(ds) if fwd else reversed(list(enumerate(ds)))):
                        a2 = along + (d if fwd else Lc - d)
                        x, z, uu = _frame(cur, d); b = lat_to(qs, x, z); E = None
                        if b is not None and b[0] <= 90.0:
                            # (xsec3, round 8) the ramp's map line's place across the freeway, WITHOUT the ramp's own shift_at: here
                            # it still holds the placement handed along the ramps (c, eases) that plan() takes away below ("ramps are
                            # laid centred") — the move was worked out for a line that then moved by −c: at the Inglewood Ave entrance
                            # north the ramp's lane lay 2.06 m off the freeway's lanes' edge all along its side-by-side stretch, and its
                            # deck's inner rail stood in the car's track (bench #34). XSEC_RAMPC=1 gives the old term back (bench). (The lanes' edges
                            # now meet; the freeway's outer rail under the ramp's lane past the nose goes by world.lane_rails.)
                            centre = b[1] + (shift_at(cur, d) if os.environ.get('XSEC_RAMPC', '0') == '1' else 0.0) + (sd * (r['xs']['tw'] - cur['xs']['tw']) / 2 if not tw_ok else 0.0)
                            # (xsec3, round 8: one description) the target is the freeway's lanes' edge AS LAID where this sample
                            # lies beside it — the nearest freeway way's own shift there (its placement, its median's ease) —, not
                            # T taken once at the node: at the Inglewood Ave entrance north the median eases 2 m along the side-by-
                            # side stretch and the ramp's lane ran 2 m off the edge its deck is drawn in to (terminal_sides reads
                            # the nearest way's edge, and so does the paint)
                            # … the way the ramp runs BESIDE: the one on the ramp's own side of the node (an entrance's way before it,
                            # an exit's after it) — the nearest by distance was at times the other (S12: the 7-lane way after the
                            # node, and "beside" it lay two lanes too far out: bench b2, #1 619 wheels on no deck)
                            bq = lat_to([qside], x, z) if qside is not None else b; bq = bq if bq is not None else b
                            # … and ONLY along the side-by-side stretch (side, below: where the ramp's lane IS beside the freeway's —
                            # the edge it runs on is the freeway's as laid); past it the blend starts from that edge where the stretch
                            # ends, held (no kink). Followed over the blend and at terminals with no stretch it moved S12, the I-105
                            # entrance, the Hawthorne Blvd exit (bench b2) — there the ramp's lane meets the freeway at the node only.
                            Ts = shift_at(bq[2], bq[3]) + sd * (bq[2]['xs']['tw'] / 2 + r['xs']['tw'] / 2)
                            cs_ = max(0.5, abs(uu[0] * b[4][0] + uu[1] * b[4][1])); E = (T - centre) / cs_; ADJ[(cur['id'], k)] = (Ts - T) / cs_
                        if bad is None and (E is None or (prevE is not None and abs(E - prevE) > 1.5 * STEP)): bad = max(0.0, a2 - STEP)
                        if bad is None: prevE = E
                        chain.append((a2, cur['id'], k, E if bad is None else None))
                    if bad is not None: reach_b.append(bad); AUDIT['xsec: blends cut where the freeway is out of reach'] += 1; continue
                    nxt = [q2 for q2 in (outs[cur['nd'][-1]] if fwd else ins[cur['nd'][0]]) if q2['cls'] != 'motorway']
                    if not nxt: reach_b.append(along + Lc)
                    if len(nxt) > 1: part_at = min(part_at, along + Lc)
                    for q2 in nxt: stack.append((q2, along + Lc, seen, prevE))
                chain.sort(key=lambda c: c[0])
                if not chain or chain[0][3] is None or abs(chain[0][3]) < 0.05: continue
                reach_ = min(reach_b) if reach_b else max(c[0] for c in chain); Lb = 60.0
                if part_at < reach_b_inf and reach_ < part_at: reach_ = part_at  # (… but never shorter than up to the first parting: there the blend ends as it did on one chain, and a branch beyond gets none — a branch that turns away at once does not shorten the ramp's own)
                # (xsec2) the side-by-side stretch: as long as the route's lane change between the freeway's lane and the
                # ramp's needs (a quintic S, as world.py blend() lays it: 60·d·v³/L³ ≤ AUX_J; d from the far lane of the
                # ramp to the freeway's lane beside, v the ramp's speed) — the S is laid THERE, on the ramp's side of the
                # node, where both lanes are paved side by side: the auxiliary (acceleration / deceleration) lane of HDM 504.2
                # … unless the freeway itself has that lane beside for as long (the map's added lane after an entrance, its
                # dropped lane before an exit: the way on the ramp's side of the node wider than the other, for at least
                # sl along the freeway): then the S lies there, on the freeway, and the ramp's lane meets it at the node
                # (side 0) — S12, I-405 S from 5 lanes to 7 for 166 m. (sl, fw_beside: above)
                AUX_SIDE = 0.0 if fw_beside >= sl else sl
                if os.environ.get('XSEC_SIDE'): AUX_SIDE = float(os.environ['XSEC_SIDE'])
                if AUX_SIDE:                                                      # (the blend keeps the length it needs first: the side-by-side stretch is what the chain has left, and the S is fitted to it — counted when shorter)
                    d0_ = abs(chain[0][3]); Lb0 = max(30.0, (52.5 * d0_ * v ** 3 / AUX_J) ** (1 / 3))
                    if reach_ - Lb0 < AUX_SIDE: AUDIT['xsec: side-by-side stretches shorter than the lane change asks'] += 1; AUX_SIDE = max(0.0, reach_ - Lb0)
                    if AUX_SIDE < 0.5 * sl: AUX_SIDE = 0.0; AUDIT['xsec: … under half of it: the S on the freeway after all'] += 1   # (a ramp too short for both: the S on the freeway, as xsec laid it — the Hawthorne Blvd exit, 111 m before two ramps part)
                if AUX_SIDE: AUDIT['xsec: S laid on the ramp\'s side-by-side stretch'] += 1
                else: AUDIT['xsec: S laid on the freeway\'s own lane beside'] += 1
                r['xs'].setdefault('side', {})[e] = AUX_SIDE
                if AUX_SIDE and os.environ.get('XSEC_TNODE') != '1':                # (xsec3: the stretch beside the freeway's laid edge, the blend from where it ends — above)
                    held_, out_ = 0.0, []
                    for c in chain:
                        if c[3] is None: out_.append(c); continue
                        dt_ = ADJ.get((c[1], c[2]), 0.0)
                        if c[0] <= AUX_SIDE + 1e-6: held_ = dt_
                        out_.append((c[0], c[1], c[2], c[3] + (dt_ if c[0] <= AUX_SIDE + 1e-6 else held_)))
                    chain = out_; AUDIT['xsec: side-by-side stretches beside the freeway\'s laid edge'] += 1
                # (xsec2) the blend begins where the map's line has come out to the offset (E changes sign), not before:
                # begun while the map's line still lay inside the freeway's lanes, (1 − w)·E pulled the lane IN first and
                # out after — a left-then-right at the Hawthorne Blvd exit, 3.07 m/s³ whatever the blend's length (bench:
                # J 2.0 → 3.03–3.09, samples every 2 m → 3.07). The S's own stretch (side) is not changed by it.
                sg0 = 1.0 if chain[0][3] > 0 else -1.0; a_out = next((c[0] for c in chain if c[3] is not None and c[3] * sg0 <= 0.0), None)
                BSTART = AUX_SIDE if a_out is None or os.environ.get('XSEC_BSTART') != '1' else max(AUX_SIDE, min(a_out, max(AUX_SIDE, reach_ - 30.0)))   # (tried, bench n-l: the Hawthorne Blvd exit 3.07 → 3.18 — its blend then too short for the chain; off unless XSEC_BSTART=1)
                if BSTART > AUX_SIDE + 1e-6: AUDIT['xsec: blends begun where the map\'s line has come out to the offset'] += 1
                e0 = [c[3] for c in chain if c[3] is not None and c[0] <= BSTART + 1e-6]; dd = abs(e0[-1] if e0 else chain[0][3])   # (d: what the blend takes up — the map's line's distance from the offset where the blend begins; beyond, the blend runs onto the map's own line, its bends the map's)
                Lb = max(30.0, (52.5 * dd * v ** 3 / AUX_J) ** (1 / 3))
                # (xsec2) … and what that formula leaves out: E is not constant over the blend — the map's line slants away
                # from (or into) the offset, E' ≠ 0 —, so the move w·E has (w·E)''' = w'''E + 3w''E' + 3w'E'' + wE''': at the
                # Hawthorne Blvd exit (E 10 → about −20 m over the blend) the slant's terms added half again to the d-only
                # estimate (bake n2: 3.02–3.07 m/s³ at 64 km/h where 2.46 was laid for). The blend is lengthened, 5 m at a
                # time, until the move's own third derivative — E smoothed by a quadratic over the blend, w exact — times
                # v³ is within AUX_J (or the chain ends: counted below)
                def move_jerk(Lx):
                    pts_ = [(c[0] - BSTART, c[3]) for c in chain if c[3] is not None and BSTART <= c[0] <= BSTART + Lx]
                    if len(pts_) < 4: return 0.0
                    n_ = len(pts_); sx = [sum(t ** p for t, _ in pts_) for p in range(5)]; sy = [sum(y * t ** p for t, y in pts_) for p in range(3)]
                    M = [[sx[i + j] for j in range(3)] for i in range(3)]
                    def det(A): return A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
                    D_ = det(M)
                    if abs(D_) < 1e-9: return 0.0
                    cf = [det([[sy[i] if j == c_ else M[i][j] for j in range(3)] for i in range(3)]) / D_ for c_ in range(3)]
                    h = 0.5; f = [sept(t / Lx) * (cf[0] + cf[1] * t + cf[2] * t * t) for t in [i * h for i in range(int(Lx / h) + 1)]]
                    return max((abs(f[i + 3] - 3 * f[i + 2] + 3 * f[i + 1] - f[i]) / h ** 3 for i in range(len(f) - 3)), default=0.0) * v ** 3
                while os.environ.get('XSEC_SLANT') == '1' and move_jerk(Lb) > AUX_J and Lb < 400.0: Lb += 5.0
                pre = 0.0
                if BSTART == 0.0 and Lb > reach_ + 1e-6 and os.environ.get('XSEC_PRE') == '1':
                    # (xsec2) a ramp whose chain is shorter than its blend, its S on the freeway: the blend is not cut short
                    # (a kink) — it begins before the node: at the node the ramp's lane is already part of the way out
                    # (w < 1), and the route's S on the freeway joins it there at its slant, as with the map's own line
                    # (the Hawthorne Blvd exit: its ramp leaves at 22° and parts in two 111 m on; cut to 111 m, 3.07 m/s³)
                    pre = Lb - reach_; AUDIT['xsec: blends begun before the node (the chain shorter than the blend)'] += 1
                elif BSTART + Lb > reach_ + 1e-6: AUDIT['xsec: blends shorter than the limit asks'] += 1; AUDIT['xsec: blends shorter than the limit asks (m short, most)'] = max(AUDIT['xsec: blends shorter than the limit asks (m short, most)'], int(round(BSTART + Lb - reach_))); Lb = max(10.0, reach_ - BSTART)
                AUDIT['xsec: blends laid'] += 1; AUDIT['xsec: blends laid (longest m)'] = max(AUDIT['xsec: blends laid (longest m)'], int(round(Lb)))
                for a, wid, k, E in chain:
                    if E is None or a >= BSTART + Lb - pre: continue
                    w = 1.0 if a < BSTART else sept((a - BSTART + pre) / Lb)
                    raw[wid][k] = raw[wid].get(k, 0.0) + w * E                       # (two terminals on one short chain: their moves added — smooth, as each is)
                TERM_BLEND.append(dict(ramp=r['id'], end=e, node=n, d=round(dd, 2), v=round(v, 1), L=round(Lb, 1), side=AUX_SIDE, start=round(BSTART, 1), pre=round(pre, 1)))
    for r in car:
        if r['id'] not in raw: continue
        ds = r['xs']['ds']; r['xs']['aux'] = [raw[r['id']].get(k, 0.0) for k in range(len(ds))]
    # PLACE OFF (round 7, bake 7): with SHIFTS False no carriageway is moved — the lanes stay centred on the map's line and
    # the median is not opened, Table 302.1's shoulders give way to the old ones (TABLE False): every rule above that
    # moved a deck moved the routes' lines and the heights' ties with it, and six bakes left 37 routes held against 8.
    # The plan is still made (it is what the audits compare with and what notes/w7-freeway.md describes); LEFT.
    if not SHIFTS:
        for r in car:
            xs = r['xs']; xs['c'] = 0.0; xs['m'] = [0.0] * len(xs.get('ds', [0.0])); xs.pop('ease', None); xs.pop('aux', None); xs['centred'] = True
            if not TABLE: xs['shl'], xs['shr'] = OLD_SH.get(r['cls'], (1.2, 2.4))
    # RAMPS (round 7, bake 6): the place rules above for ramps — placement handed along chains of ramps, the auxiliary
    # lane beside the freeway, the eases — moved the ramps' decks and their routes' lines, and five bakes did not bring
    # the routes' audits back (37 routes held against 8): ramps are laid centred on the map's line, as before, with
    # Table 302.1's shoulders; only the freeways' carriageways take the place rules. LEFT for the next round.
    for r in car:
        if r['cls'] == 'motorway': continue
        r['xs']['c'] = 0.0; r['xs'].pop('ease', None); r['xs']['centred'] = True
        if not AUX: r['xs'].pop('aux', None)
    # (w25) … but where a ramp parts in two, or two join into one, the branch with fewer lanes lies over the lanes it goes on from or
    # into: its outer edge is the wider's. Both centred on the one node, the exit lane off I-105's ramp to I-405 south began in the
    # middle of its two lanes, and the edge of the two bent in by 1.8 m before the parting and jumped out again past it (2262, 535).
    # It comes back to its own line within PART_EASE m
    for a, b, keep, n, third, term in JOINS:
        A, B = by_id[a], by_id[b]
        if not SHIFTS or not third or 'motorway' in (A['cls'], B['cls']) or abs(A['xs']['tw'] - B['xs']['tw']) < 0.05: continue
        r, q, e = (B, A, 0) if B['xs']['tw'] < A['xs']['tw'] else (A, B, 1); Lt = min(PART_EASE, 0.8 * r['cl'][-1])
        if Lt < 30.0 or (r['id'], e) in NOTAPER or abs(_interp(r['xs']['ds'], r['xs']['aux'], 0.0 if e == 0 else r['cl'][-1]) if r['xs'].get('aux') else 0.0) > 0.05: continue
        r['xs'].setdefault('ease', []).append((keep * (q['xs']['tw'] - r['xs']['tw']) / 2, Lt if e == 0 else -Lt)); AUDIT['ramps: a branch laid over the lanes it leaves or joins'] += 1
    # (w25) … and a ramp whose lanes were seen metres off the map's line (freeway.json `lines`) lies where they were seen, eased from and back to the map's line past both ends of what was seen
    for row in DATA.get('lines', {}).get('rows', []):
        if row.get('terminal'): continue                                          # (w41: those lie on their lanes already, world.py terminals_seen)
        P = row['line']
        for r in car:
            if re.split('[~#@]', str(r['id']))[0] not in row['ways']: continue
            ds, off = r['xs']['ds'], []
            for d in ds:
                x, z, u = _frame(r, d); best = None
                for (ax, az), (bx, bz) in zip(P, P[1:]):
                    ex, ez = bx - ax, bz - az; den = ex * u[0] + ez * u[1]
                    if den <= 1e-6: continue
                    t = ((x - ax) * u[0] + (z - az) * u[1]) / den; o = (ax + ex * t - x) * -u[1] + (az + ez * t - z) * u[0]
                    if -1e-6 <= t <= 1 + 1e-6 and abs(o) < 9.0 and (best is None or abs(o) < abs(best)): best = o
                off.append(None if best is None else best - shift_at(r, d))        # (w46: less what it is moved by already: a branch laid over the lanes it joins was moved twice — the ramp into the connector from I-105 to I-405 south came to its end 3.6 m to the right of its lane, its edge drawn in to nothing and out again)
            seen = [i for i, o in enumerate(off) if o is not None]
            if not seen: continue
            for i, o in enumerate(off):
                if o is None: j = min(seen, key=lambda q: abs(ds[q] - ds[i])); t = min(1.0, abs(ds[j] - ds[i]) / LINE_EASE); off[i] = off[j] * (1 - t * t * (3 - 2 * t))
            full = lambda i: off[i] if 0 <= i < len(off) else 2 * off[0] - off[min(-i, len(off) - 1)] if i < 0 else 2 * off[-1] - off[max(0, 2 * len(off) - 2 - i)]   # (run on past its ends by their point reflection: the value at a joint stays)
            wt = [math.exp(-0.5 * (k * (ds[1] - ds[0]) / LINE_SIGMA) ** 2) for k in range(-4, 5)] if len(ds) > 1 else [1.0]
            r['xs']['seen'] = [sum(w * full(i + k - 4) for k, w in enumerate(wt)) / sum(wt) for i in range(len(off))] if len(ds) > 1 else off
            AUDIT['ramps: laid where their lanes were seen'] += 1
    # the median's width after the move, and the left shoulder: paved to the middle where it is no wider than PAVED
    for r in car:
        ds, ms, pt = samples[r['id']]; gaps = []
        r['xs']['pq'] = [None if p_ is None else (p_[0]['id'], p_[1]) for p_ in pt]       # (xsec5: the other direction at each sample — median_at measures to it at any d)
        for i, d in enumerate(ds):
            if pt[i] is None: gaps.append(None); continue
            q, qd, dist = pt[i]
            g = dist - (r['xs']['tw'] / 2 - shift_at(r, d)) - (q['xs']['tw'] / 2 - shift_at(q, qd))
            gaps.append(g)
        r['xs']['gap'] = gaps
        if any(g is not None and g <= paved_max(r) for g in gaps): AUDIT['carriageways: with a paved median and its barrier'] += 1
        if max(ms) > 0.01: AUDIT['carriageways: moved apart from the other direction (most, cm)'] = max(AUDIT['carriageways: moved apart from the other direction (most, cm)'], int(round(max(ms) * 100)))
    return car


def _frame(r, d):
    p, cl = r['p'], r['cl']; k = min(len(p) - 2, max(0, bisect.bisect_right(cl, d) - 1)); L_ = (cl[k + 1] - cl[k]) or 1e-9; t = (d - cl[k]) / L_
    return p[k][0] + (p[k + 1][0] - p[k][0]) * t, p[k][1] + (p[k + 1][1] - p[k][1]) * t, ((p[k + 1][0] - p[k][0]) / L_, (p[k + 1][1] - p[k][1]) / L_)


def _interp(ds, vs, d):
    k = min(len(ds) - 2, max(0, bisect.bisect_right(ds, d) - 1)) if len(ds) > 1 else 0
    if len(ds) == 1: return vs[0]
    t = max(0.0, min(1.0, (d - ds[k]) / ((ds[k + 1] - ds[k]) or 1e-9))); return vs[k] + (vs[k + 1] - vs[k]) * t


def m_at(r, d):
    xs = r.get('xs')
    return _interp(xs['ds'], xs['m'], d) if xs and 'm' in xs else 0.0


def shift_at(r, d):
    """metres the travelled way's centre lies to the right of the map's line, d along it (0 for a road this rule leaves)"""
    xs = r.get('xs')
    if not xs: return 0.0
    Lr = r['cl'][-1]                                                            # (an ease from the way's start: Lt > 0; from its end: Lt < 0)
    ez = lambda t: 1.0 - (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, t)))      # (eased in and out — smoothstep —: no kink where an ease ends, which a car's line would feel)
    return xs['c'] + m_at(r, d) + (_interp(xs['ds'], xs['aux'], d) if xs.get('aux') else 0.0) + (_interp(xs['ds'], xs['seen'], d) if xs.get('seen') else 0.0) + sum(D * (ez(d / Lt) if Lt > 0 else ez((Lr - d) / -Lt)) for D, Lt in xs.get('ease', ()) if Lt)


def lane_in(r, d, ends=(0, 1)):
    """(left, right): how far its lanes' edges are drawn in at d along r, metres — a lane added or dropped where r runs on
    end to end from / into a narrower way tapers at 1 : RATIO on its own side (HDM 504.2(3)); with a third way at the
    node only the edge that runs on. THE one description of the lane taper: world.py structure() draws the lanes' edges
    from it (TLl, TRl) and median_at measures the median between the lanes AS DRAWN (xsec5)"""
    xs = r.get('xs')
    if not xs: return 0.0, 0.0
    Lr = r['cl'][-1]; t = xs['tw'] / 2; out = [0.0, 0.0]
    for e in ends:
        for qid, keep, third in JIDX.get((r['id'], e), ()):
            q = BY_ID.get(qid)
            if q is None or not q.get('xs'): continue
            dr_, dq_ = (0.0, q['cl'][-1]) if e == 0 else (Lr, 0.0)
            sr, sq, tq = shift_at(r, dr_), shift_at(q, dq_), q['xs']['tw'] / 2
            ll, lr = max(0.0, (t - sr) - (tq - sq)), max(0.0, (t + sr) - (tq + sq))
            if third and keep < 0: lr = 0.0
            if third and keep > 0: ll = 0.0
            if max(ll, lr) < 0.05: continue
            Lt = float(r['tg']['opens']) if e == 0 and r['tg'].get('opens') else min(RATIO * max(ll, lr), (0.97 if e and r['tg'].get('accel') == 'end' else 0.8) * Lr); s = d if e == 0 else Lr - d   # (w25, accel 'end': a way that is a lane's taper and nothing else, world.accel_lanes)
            if s < Lt: f = 1 - s / Lt; out[0] = max(out[0], ll * f); out[1] = max(out[1], lr * f)
    return out[0], out[1]


EDGES = [(q['side'], [tuple(p) for p in q['line']], (min(p[0] for p in q['line']) - 16, max(p[0] for p in q['line']) + 16, min(p[1] for p in q['line']) - 16, max(p[1] for p in q['line']) + 16), set(q['ways']), bool(q.get('barrier')), q.get('bare', 99.0)) for q in DATA.get('edges', {}).get('rows', ())]
def edge_seen(x, z, nx, nz, side, way, far=15.0):
    """(w43) how far from a point of the lanes' edge, straight out from it, the paving ends as the aerial picture has it (freeway.json `edges`: the foot of the wall, world
    metres, on the left 'L' or right 'R' of the row's `ways`), or None where nothing was read there: the shoulder is Table 302.1's then.
    → (metres, whether its barrier stands there though another deck lies beside it — `barrier` —, whether the lane's own edge line is left out: `bare`, from so many metres on)"""
    best = None
    for s, P, (x0, x1, z0, z1), ways, stands, bare in EDGES:
        if s != side or way not in ways or not (x0 < x < x1 and z0 < z < z1): continue
        for (ax, az), (bx, bz) in zip(P, P[1:]):
            ex, ez = bx - ax, bz - az; den = nx * ez - nz * ex
            if abs(den) < 1e-6: continue
            t, u = ((ax - x) * ez - (az - z) * ex) / den, ((ax - x) * nz - (az - z) * nx) / den
            if -1e-6 <= u <= 1 + 1e-6 and 0.1 < t < far and (best is None or t < best[0]): best = (t, stands, t > bare)
    return best


def _onto(q, x, z, d0, reach=60.0):
    """(distance, d along q) of q's line's nearest point to (x, z), looked for within reach of d0 along q; None where it
    falls at either end of q (the other direction runs on in another way there)"""
    p, cl = q['p'], q['cl']; best = None
    k0, k1 = max(0, bisect.bisect_left(cl, d0 - reach) - 1), min(len(p) - 1, bisect.bisect_right(cl, d0 + reach) + 1)
    for k in range(k0, k1):
        (ax, az), (bx, bz) = p[k], p[k + 1]; dx, dz = bx - ax, bz - az; L2 = dx * dx + dz * dz or 1e-9
        t = ((x - ax) * dx + (z - az) * dz) / L2
        if (k == 0 and t < -1e-6) or (k == len(p) - 2 and t > 1 + 1e-6): continue
        t = max(0.0, min(1.0, t)); dd = math.hypot(ax + dx * t - x, az + dz * t - z)
        if best is None or dd < best[0]: best = (dd, cl[k] + math.sqrt(L2) * t)
    return best


def median_at(r, d):
    """(the left shoulder's width, a median barrier at its edge?) at d along r. Paved to the middle (xsec5, round 9): the
    barrier's foot is the MIDDLE between the two directions' innermost lanes' edges AS DRAWN — the other direction's
    line measured at d itself (not held from the nearest 5 m sample), each direction's lanes drawn in where a lane is
    added or dropped on the median's side (lane_in) — so both directions reach the same line and the line runs on
    smoothly where a lane is added there (it stepped 1.6 m at the other direction's join and left a slit of up to 1.8 m
    between the two decks over ~60 m at (2383, 193): fill_open, notes/w9-xsec5.md §A)"""
    xs = r['xs']
    if 'gap' not in xs or xs.get('centred'): return xs['shl'], False
    k = min(len(xs['ds']) - 1, max(0, int(round(d / max(1e-9, xs['ds'][-1]) * (len(xs['ds']) - 1)))))
    g = xs['gap'][k]; kk = k
    if g is None:                                                               # (between two samples, one with the other direction: the nearer that has it)
        for dk in (1, -1):
            if 0 <= k + dk < len(xs['gap']) and xs['gap'][k + dk] is not None and abs(xs['ds'][k + dk] - d) < STEP * 0.75: g = xs['gap'][k + dk]; kk = k + dk
    if g is None or g > paved_max(r): return xs['shl'], False
    pq = xs.get('pq'); q = BY_ID.get(pq[kk][0]) if pq and pq[kk] else None
    if q is not None:
        x, z, u = _frame(r, d); got = None
        for w in [q] + [BY_ID.get(a) for e in (0, 1) for a, _, _ in JIDX.get((q['id'], e), ())]:
            if w is None or not w.get('xs'): continue
            b = _onto(w, x, z, pq[kk][1] if w is q else (w['cl'][-1] if w['nd'][-1] in q['nd'] else 0.0))
            if b is not None and (got is None or b[0] < got[0]): got = (b[0], b[1], w)
        if got is not None:
            dist, qd, w = got
            g2 = dist - (xs['tw'] / 2 - shift_at(r, d)) - (w['xs']['tw'] / 2 - shift_at(w, qd))
            if g2 <= paved_max(r) + 0.5: return max(0.3, (g2 + lane_in(w, qd)[0] - lane_in(r, d)[0]) / 2), True
    return max(0.3, g / 2), True


def usable(r, d):
    """(lo, hi): the middles of the leftmost and rightmost lanes a car may keep to at d along r — metres right of the
    map's line, the shift included —: a lane that ends where the way runs on into a narrower one with no third way
    there (a lane dropped), or that begins where it runs on from one (a lane added), tapers at 1 : RATIO on its side
    (world.py DECK_TAPER) and is no lane within its taper"""
    xs = r['xs']; s = shift_at(r, d); n = r['lanes']; dl = dr = 0; Lr = r['cl'][-1]; L = xs['lw']
    if xs.get('centred'):                                                          # (a ramp, centred: every lane — but B1: no nearer its edge than half a lane from where the edge IS DRAWN where a lane opens: it is not yet where it will be. Where one closes the car is in the lane that goes on)
        il, ir = lane_in(r, d, (0,)); lo, hi = s - xs['tw'] / 2 + 0.5 * L + il, s + xs['tw'] / 2 - 0.5 * L - ir
        return (lo, hi) if lo <= hi else ((lo + hi) / 2,) * 2
    for e, far in ((0, d), (1, Lr - d)):
        if (r['id'], e) in NOTAPER: continue
        for qid, keep, third in JIDX.get((r['id'], e), ()):
            q = BY_ID.get(qid)
            if q is None or third or q['xs']['tw'] >= xs['tw'] - 0.05: continue
            k = int(round((xs['tw'] - q['xs']['tw']) / L))
            if far < min(RATIO * k * L, 0.8 * Lr) + 30.0:
                if keep < 0: dr = max(dr, k)
                else: dl = max(dl, k)
    if r['tg'].get('accel') == 'end': dr = max(dr, 1)                             # (w25: nobody goes over into a lane that is ending)
    dl, dr = min(dl, n - 1), min(dr, n - 1 - min(dl, n - 1))
    return s - xs['tw'] / 2 + (dl + 0.5) * L, s + xs['tw'] / 2 - (dr + 0.5) * L


def reach(r):
    """how far its lanes reach either side of the map's line at most, and the margin a street's paving has (the routes'
    'outside the pavement' audit: world.py hw)"""
    xs = r['xs']; ds = xs.get('ds') or [0.0, r['cl'][-1]]
    return xs['tw'] / 2 + 0.4 + max(abs(shift_at(r, d)) for d in ds)


def widths(r):
    """(tw, left, right): the deck's reach either side of the MAP's line, on the mean shift (for the tests that take a
    deck as one width along its way: heights.py's ties, a fill beside, a parapet's place)"""
    xs = r['xs']; c = xs['c'] + (sum(xs['m']) / len(xs['m']) if xs.get('m') else 0.0)
    shl = max([xs['shl']] + [median_at(r, d)[0] for d in xs.get('ds', [])[::4]])
    return xs['tw'], xs['tw'] / 2 + shl - c, xs['tw'] / 2 + xs['shr'] + c
