#!/usr/bin/env python3
"""The lanes the other cars drive (A3): every lane of the streets and freeways as the bake lays them, from one crossing to the next.

    world.py calls lanes(roads, S, height) once everything is laid, and writes each tile's own (`tr`).
    python3 traffic.py <roads.pkl> <world dir>    the same over a built world's tiles (the roads kept by a tool), no bake

What a lane IS comes from the plan the streets are painted by (streets.py: lane_offsets — which lanes a road has, where their
middles are, which turns the map says are made from each —, the crossings' arms and their limit lines), so a car drives where the
paint says. A lane begins where a crossing's paving ends and ends at its limit line; from there it leads on by every turn it may
make into the lanes that leave the crossing. Where a street goes on as another of the map's ways a lane leads on into the nearest one,
and into a pocket that begins there; where a ramp leaves or joins, off the lane beside it some way back (HOOK).

A row of a tile's `tr`: [id, class, speed (dm/s), on a freeway which lane it is from the right (1, 2 …; else 0), 0, crossing, end, signal, group, how many it leads into, (id, turn) …, 1 if it has
heights, x, z of its first point (cm in the tile), dx, dz of each next one, (its heights: y, dy …, cm)]. class: 0 a home street 1 a
collector 2 an arterial 3 a ramp 4 a freeway. end: 0 it runs on 1 a signal 2 a stop sign 3 it gives way. turn: −1 left, 0 on, 1 right.
Not said by the map and so GUESSED: who gives way at a crossing with no sign (the lesser street); no turn of 180°."""
import sys, os, math, json, glob, collections, bisect

import streets as ST
import xsec as XS

T = 500.0
CLS = {'motorway': 4, 'motorway_link': 3, 'trunk': 2, 'trunk_link': 3, 'primary': 2, 'primary_link': 3, 'secondary': 2, 'secondary_link': 3, 'tertiary': 1, 'tertiary_link': 3, 'residential': 0, 'unclassified': 0, 'living_street': 0}
HOOK, TAPER, STAND = 45.0, 16.0, 9.0                                                # (STAND: a piece of street between two crossings a car may stand on, m)
lens = ST.lens; at = ST.at; sub = ST.sub; right = ST.right; unit = ST.unit

def offset(p, o):
    """a line moved o metres to its right (o: one number, or one for each of its points)"""
    n = len(p); out = []; o = o if isinstance(o, list) else [o] * n
    for i in range(n):
        a, b = p[max(0, i - 1)], p[min(n - 1, i + 1)]; f0 = unit(p[i][0] - a[0], p[i][1] - a[1]) if i else None; f1 = unit(b[0] - p[i][0], b[1] - p[i][1]) if i < n - 1 else None
        if f0 and f1:
            m = unit(f0[0] + f1[0], f0[1] + f1[1]); k = 1.0 / max(0.7, m[0] * f0[0] + m[1] * f0[1])
        else: m = f0 or f1; k = 1.0
        r = right(m); out.append((p[i][0] + r[0] * o[i] * k, p[i][1] + r[1] * o[i] * k))
    return out

def thin(P, tol=0.04):
    """the line with no more points than keep it within tol (Douglas–Peucker, in x, z and height)"""
    keep = [False] * len(P); keep[0] = keep[-1] = True; st = [(0, len(P) - 1)]
    while st:
        a, b = st.pop(); best = (tol, None); A, B = P[a], P[b]; L2 = (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2 or 1e-9
        for i in range(a + 1, b):
            t = max(0.0, min(1.0, ((P[i][0] - A[0]) * (B[0] - A[0]) + (P[i][1] - A[1]) * (B[1] - A[1])) / L2)); d = max(math.hypot(A[0] + (B[0] - A[0]) * t - P[i][0], A[1] + (B[1] - A[1]) * t - P[i][1]), abs(A[2] + (B[2] - A[2]) * t - P[i][2]))
            if d > best[0]: best = (d, i)
        if best[1] is not None: keep[best[1]] = True; st += [(a, best[1]), (best[1], b)]
    return [p for p, k in zip(P, keep) if k]

def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi

class Lane:
    __slots__ = ('p', 'cl', 'cls', 'v', 'road', 'fwd', 'idx', 'turns', 'start', 'end', 'next', 'J', 'kind', 'sig', 'group', 'id', 'o', 'came', 'over', 'past', 'aim', 'of')
    def __init__(s, p, **k):
        s.p = p; s.cl = None; s.next = []; s.J = 0; s.kind = 0; s.sig = 0; s.group = 0; s.id = 0; s.came = 0; s.turns = set(); s.start = s.end = None; s.idx = 0; s.o = 0.0; s.over = None; s.past = 0.0; s.aim = None; s.of = 0
        for a, b in k.items(): setattr(s, a, b)
        s.cl = lens([(q[0], q[1]) for q in p])
    @property
    def L(s): return s.cl[-1]
    def at(s, d):
        d = max(0.0, min(s.L, d)); i = min(len(s.p) - 2, max(0, bisect.bisect_right(s.cl, d) - 1)); a, b = s.p[i], s.p[i + 1]; t = (d - s.cl[i]) / max(1e-9, s.cl[i + 1] - s.cl[i]); return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t), math.atan2(b[1] - a[1], b[0] - a[0])
    def cut(s, a, b):
        P = [s.at(a)[0]] + [q for q, d in zip(s.p, s.cl) if a + 0.05 < d < b - 0.05] + [s.at(b)[0]]; return P

def lanes(roads, S, height, stats=None):
    """→ [Lane]"""
    stats = stats if stats is not None else collections.Counter(); arms = collections.defaultdict(list); L = []
    for (ri, k, sgn), l in S['legat'].items(): arms[ri].append((k, sgn, l))
    arriving, leaving = collections.defaultdict(list), collections.defaultdict(list); start_at, end_at = collections.defaultdict(list), collections.defaultdict(list)
    streets = collections.defaultdict(list)                                          # the streets (no ramp, no freeway) that pass a point of the map
    for r in roads:
        if r['cls'] in CLS and r['cls'] != 'motorway' and not r['cls'].endswith('_link'):
            for n in set(r['nd']): streets[n].append(r)
    for ri, r in enumerate(roads):
        if r['cls'] not in CLS or len(r['p']) < 2: continue
        A = sorted(arms.get(ri, []), key=lambda q: (r['cl'][q[0]], q[1])); Ltot = r['cl'][-1]
        # the stretches of the road outside its crossings: from an arm that goes out along it (or its beginning) to the next that goes back
        pts = [(r['cl'][k], sgn, l) for k, sgn, l in A]; st = []; cur = (0.0, None) if not pts or pts[0][1] < 0 else None
        for d, sgn, l in pts:
            if sgn < 0 and cur is not None: st.append((cur, (d, l))); cur = None
            elif sgn > 0: cur = (d, l)
        if cur is not None: st.append((cur, (Ltot, None)))
        for (d0, l0), (d1, l1) in st:
            def edge(l, arrives):
                if l is None: return 0.0
                out, own = max(l.get('pave') or 0.0, l.get('cut') or 0.0), off_street(l, r, streets); line = l.get('lineD') if arrives and r['cls'].endswith('_link') else None
                if r['cls'].endswith('_link') and own and out > own + 8.0:           # (it comes in at so small an angle that the corner of the two kerbs is far out: its own paving lies beside the street's from there. All of one was the crossing's but for its first two metres, and the cars stood on those)
                    stats['slip lanes that lie clear before the crossing\'s outline says so'] += 1; line = line if line and line > out + 0.5 else None; out = own
                pave = max(out, own) + 0.6
                if arrives and l.get('stopd') is not None: return l['stopd']
                return max(pave, line + 1.0) if line else pave                       # (a ramp's end has no limit line painted: before its crosswalk, where it has one)
            for fwd in ((True,) if r['oneway'] and not r.get('rev') else (False,) if r['oneway'] else (True, False)):
                a, b = d0 + edge(l0, not fwd), d1 - edge(l1, fwd); arr = l1 if fwd else l0; over = None if arr is None or b - a >= 3.0 else max(0.0, edge(arr, True) - (d1 - d0)); past = 0.0
                if b - a < 3.0:                                                      # (all of it within its crossings' paving: a short piece in the middle, so that the way goes on)
                    if l0 is not None and l1 is not None and l0['j'] is l1['j'] or d1 - d0 < 1.0: stats['stretches too short for a lane'] += 1; continue
                    line = None if arr is None else b if fwd else a; stats['short pieces within the paving'] += 1
                    if line is not None and 1.0 <= (line - d0 if fwd else d1 - line) <= d1 - d0: a, b = (max(d0 + 0.05, line - 3.0), line) if fwd else (line, min(d1 - 0.05, line + 3.0)); stats['short pieces that end at their own line'] += 1
                    else: m = min(max((a + b) / 2, d0 + min(1.5, (d1 - d0) / 2)), d1 - min(1.5, (d1 - d0) / 2)); k = min(1.5, (d1 - d0) / 2 - 0.05); past = 0.0 if line is None else (m + k) - line if fwd else line - (m - k); a, b = m - k, m + k
                P = sub(r['p'], r['cl'], a, b); y = lambda d: height(r['hp'], d) if r.get('hp') else 0.0
                cp = lens(P); P3 = [(q[0], q[1]) for q in P]; hs = [y(a + c) for c in cp]
                if r.get('hp') or r.get('xs'):                                       # (a deck's height bends between the map's points)
                    dd = [a + (b - a) * i / max(1, int((b - a) / 8)) for i in range(max(1, int((b - a) / 8)) + 1)]; P3 = [at(r['p'], r['cl'], d)[0] for d in dd]; hs = [y(d) for d in dd]
                if r.get('xs') and len(P3) > 1:                                      # (w28: a freeway's and a ramp's lanes lie where its deck is drawn, xsec.py: laid about the map's line, the cars drove astride the lines wherever the map has its line in another lane than the middle one)
                    P3 = offset(P3, [XS.shift_at(r, d) for d in dd])
                if not fwd: P3 = P3[::-1]; hs = hs[::-1]
                inn, out = (l0, l1) if fwd else (l1, l0); prof = r['prof']; mine = lane_list(r, fwd); aim = None
                if arr is not None and arr.get('lineD') and r['cls'].endswith('_link') and edge(arr, True) > edge(arr, False) + 0.5:      # (a ramp that waits before its crosswalk turns on the way from there: where it heads is where it comes to the street)
                    d = d1 - edge(arr, False) if fwd else d0 + edge(arr, False); (xa, za), (xb, zb) = at(r['p'], r['cl'], max(0.0, d - 1.0))[0], at(r['p'], r['cl'], min(Ltot, d))[0]; aim = math.atan2(zb - za, xb - xa) if fwd else math.atan2(za - zb, xa - xb)
                for i, (o, tn) in enumerate(mine):
                    Q = offset(P3, o); ln = Lane([(q[0], q[1], h) for q, h in zip(Q, hs)], cls=CLS[r['cls']], v=r['v'], road=ri, fwd=fwd, idx=i, turns=tn, start=inn, end=out, o=o, over=over, past=past, aim=aim, of=len(mine)); L.append(ln)
                    if out is not None: arriving[id(out['j'])].append((ln, out, len(mine)))
                    else: end_at[r['nd'][-1 if fwd else 0]].append(ln)
                    if inn is not None: leaving[id(inn['j'])].append((ln, inn, len(mine)))
                    else: start_at[r['nd'][0 if fwd else -1]].append(ln)
    # a freeway's innermost lane that lies on the other direction's (the map's two lines nearer to one another than their lanes are wide): nobody drives there
    shut = against(L); stats['freeway lanes lying on the other direction\'s'] = len(shut); on_ = under(L); stats['lanes of a street drawn within a greater one\'s paving'] = len(on_); shut |= on_; L = [ln for ln in L if id(ln) not in shut]
    for d in (arriving, leaving):
        for k in d: d[k] = [q for q in d[k] if id(q[0]) not in shut]
    for k in [k for k in arriving if not arriving[k]]: del arriving[k]
    for d in (start_at, end_at):
        for k in d: d[k] = [q for q in d[k] if id(q) not in shut]
    def middle(ln, J):
        """how long the lane is that begins here and ends at this same crossing again — the street in a divided road's middle, in as many of the map's ways as it is drawn —, or None"""
        d = ln.L
        for _ in range(6):
            if ln.end is not None: return d if ln.end['j'] is J else None
            r = roads[ln.road]; h = ln.at(ln.L)[1]; Q = [q for q in start_at.get(r['nd'][-1 if ln.fwd else 0], []) if q.road != ln.road and roads[q.road]['name'] == r['name'] and q.idx == ln.idx and abs(wrap(q.at(0.0)[1] - h)) < math.radians(40)]
            if len(Q) != 1: return None
            ln = Q[0]; d += ln.L
        return None
    # the crossings: every turn a lane may make
    for jk, arr in arriving.items():
        J = arr[0][1]['j']; rank = lambda l: -1 if l['r']['cls'].endswith('_link') else CLS.get(l['r']['cls'], 0); big = max(rank(l) for l in J['legs']); by = collections.defaultdict(list)
        for ln, l, n in leaving.get(jk, []): by[(l['ri'], l['k'], l['sgn'])].append((ln, l, n))
        for v in by.values(): v.sort(key=lambda q: q[0].idx)
        on_to = collections.defaultdict(list); pockets = []                          # (the slip lanes that come here to turn left out of a street: its name, which way they leave it)
        for l in {id(l): l for _, l, _ in arr}.values():
            if not l['r']['cls'].endswith('_link') or bend(l) > -BENDS: continue
            P_ = l['r']['p'] if l['sgn'] < 0 else l['r']['p'][::-1]; pockets += [(q['name'], math.atan2(P_[1][1] - P_[0][1], P_[1][0] - P_[0][0])) for q in streets.get(l['r']['nd'][0 if l['sgn'] < 0 else -1], []) if q['name']]
        for ln, l, n in arr:
            ln.J = J['sig'] + 1; h0 = ln.at(ln.L)[1] if ln.aim is None else ln.aim; ways = []
            for key, outs in by.items():
                o = outs[0][1]
                if o is l or o is l.get('pairL') or o is l.get('pairR'): continue
                q0, h1 = outs[0][0].at(min(2.0, outs[0][0].L)); far = math.atan2(q0[1] - ln.p[-1][1], q0[0] - ln.p[-1][0]); w = wrap(h1 - h0)
                if abs(w) > math.radians(150) or abs(wrap(far - h0)) > math.radians(110): continue
                same = o['r']['name'] and o['r']['name'] == l['r']['name']; ways.append([w, 0 if abs(w) < math.radians(75 if min(CLS[o['r']['cls']], ln.cls) >= 3 else 50 if same else 32) else (1 if w > 0 else -1), outs, same])
            # (a turn to the right begins on the right: the piece of street in a divided road's middle that leads back towards him, begun on its far side, is no turn of his — cars went over to it and turned round there, against who came out of it)
            sd = lambda q: -(q[2][0][0].p[0][0] - ln.p[-1][0]) * math.sin(h0) + (q[2][0][0].p[0][1] - ln.p[-1][1]) * math.cos(h0)
            def own_side(W): K = [q for q in W if not (q[1] > 0 and sd(q) < -4.0 or q[1] < 0 and sd(q) > 4.0)]; stats['turns that would begin on the other side'] += len(W) - len(K); return K
            ways = own_side(ways)
            # (a divided road's middle long enough to stand in, no signal there: its limit lines are painted, and who crosses goes into it and over the other roadway from there — what
            #  lies beyond it is reached from it alone. Led both ways, a car waited in the middle with others passing through it, or before the middle, in the first roadway's lanes)
            for m in [q for q in ways if not J['signal'] and (middle(q[2][0][0], J) or 0.0) >= STAND]:
                a = m[2][0][0]; (x, z, _), h = a.at(0.0); past_ = lambda q: (q[2][0][0].p[0][0] - x) * math.cos(h) + (q[2][0][0].p[0][1] - z) * math.sin(h) > middle(a, J) - 1.0; n0 = len(ways)
                if m in ways: ways = [q for q in ways if q is m or not past_(q)]; stats['ways over a middle to stand in, led into it'] += n0 - len(ways)
            on = [q for q in ways if q[1] == 0]
            if len(on) > 1:                                                          # (two ways on: the straightest is on, the others turns)
                on.sort(key=lambda q: (not q[3], abs(q[0])))
                for q in on[1:]: q[1] = 1 if q[0] > on[0][0] else -1
            ways = own_side(ways)
            if l['r']['cls'].endswith('_link'):                                      # (a slip lane that left a street for the one round the corner does not lead back into the first: at Hawthorne × Center Way it did, across all of its lanes)
                left_ = {q['name'] for q in streets.get(l['r']['nd'][0 if l['sgn'] < 0 else -1], []) if q['name']}; back = [q for q in ways if q[2][0][1]['r']['name'] in left_]
                if back and len(back) < len(ways): ways = [q for q in ways if q not in back]; stats['ways of a slip lane back into the street it left'] += len(back)
            if l['r']['cls'].endswith('_link') and len(ways) > 1:                    # (a slip lane that bends to one side before the street — the pocket of a wide median, the lane round a corner — is for turns to that side: no car goes from it across the lanes it ran beside)
                b_ = bend(l); side_ = [q for q in ways if q[1] == 0 or (q[1] > 0) == (b_ > 0)] if abs(b_) > BENDS else ways
                if len(side_) < len(ways) and any(q[1] for q in side_): stats['turns of a slip lane away from its own side'] += len(ways) - len(side_); ways = side_
            elif any(q[1] >= 0 for q in ways) and any(n == l['r']['name'] and math.cos(h - h0) > 0.7 for n, h in pockets): n0 = len(ways); ways = [q for q in ways if q[1] >= 0]; stats['left turns left to the pocket for them'] += n0 - len(ways)
            if J['signal']: ln.kind = 1; ln.sig = J['sig']; u = (math.cos(h0), math.sin(h0)); ln.group = 0 if abs(u[1]) >= abs(u[0]) else 1
            elif l.get('stop') is not None: ln.kind = 2
            elif rank(l) < big or not any(q[1] == 0 for q in ways): ln.kind = 3      # (a slip lane or a ramp gives way to any street it comes to)
            said = {t for t in (norm(t) for t in ln.turns) if t}; have = {q[1] for q in ways}
            may = {-1: 'left', 0: 'through', 1: 'right'}
            for w, t, outs, same in ways:
                if said: ok = may[t] in said
                elif t == 0: ok = True
                elif t < 0: ok = ln.idx == 0
                else: ok = ln.idx == n - 1
                if not ok: continue
                m = len(outs)
                if t == 0:
                    on_to[id(outs[0][1])].append((ln, outs)); stats['ways on'] += 1
                elif t < 0: ln.next.append((outs[0 if ln.idx == 0 or m == 1 else min(m - 1, ln.idx)][0], -1)); stats['left turns'] += 1
                else: ln.next.append((outs[m - 1 - min(m - 1, max(0, n - 1 - ln.idx))][0], 1)); stats['right turns'] += 1
            if not ln.next and ways and not any(e[0] is ln for v in on_to.values() for e in v):                                                 # (its painted turn leads nowhere here: it goes the way nearest to that)
                want = -1 if 'left' in said and 'through' not in said else 1 if 'right' in said and 'through' not in said else 0; q = min(ways, key=lambda q: abs(q[1] - want))
                if q[1] == 0: on_to[id(q[2][0][1])].append((ln, q[2]))
                else: ln.next.append((q[2][0 if q[1] < 0 else -1][0], q[1]))
                stats['lanes whose painted turn leads nowhere'] += 1
        for v in on_to.values():                                                     # (straight on, all of an arm's lanes at once: each into the one before it, none across another; more than there are, some two into one)
            outs = v[0][1]; (x, z, _), h = outs[0][0].at(0.0); side = lambda p: -(p[0] - x) * math.sin(h) + (p[1] - z) * math.cos(h); legs_ = collections.defaultdict(list)
            for k, (ln, _) in enumerate(v): legs_[id(ln.end)].append((ln.idx, side(ln.p[-1]), k))
            if len(legs_) > 1 and any(ln.cls == 3 for ln, _ in v) and outs[0][0].cls >= 3: onto([ln for ln, _ in v], [q[0] for q in outs], stats); continue   # (a ramp the map draws into the middle of what it joins)
            mid = {a: sum(e[1] for e in b) / len(b) for a, b in legs_.items()}; O = [side(q[0].p[0]) for q in outs]; shift = (sum(O) / len(O) - sum(mid.values())) if len(legs_) == 1 else 0.0   # (an arm that comes in askew: its lanes in their own order, set over by what the crossing is askew)
            I = [(e[1] + shift, e[2]) for a in sorted(legs_, key=lambda a: mid[a]) for e in sorted(legs_[a])]; best = {-1: (0.0, [])}
            for s, k in I:
                nx = {}
                for last, (c, pl) in best.items():
                    for j in range(max(0, last), len(O)):
                        cc = c + abs(O[j] - s) + (30.0 if j == last else 0.0)
                        if j not in nx or cc < nx[j][0]: nx[j] = (cc, pl + [j])
                best = nx
            for (s, k), j in zip(I, min(best.values(), key=lambda e: e[0])[1]): v[k][0].next.append((outs[j][0], 0))
    for ln in L:
        for q, _ in ln.next: q.came += 1
    # where a street goes on as another of the map's ways
    for nd, ends in end_at.items():
        starts = start_at.get(nd, []); ok = lambda e, q: not (q.road == e.road and q.fwd != e.fwd) and abs(wrap(q.at(0.0)[1] - e.at(e.L)[1])) < math.radians(60); left = list(ends)
        while left:                                                                  # (those that can lead into one another, all at once: a street's two directions are two such)
            E, Q = [left.pop()], []
            while True:
                q = [q for q in starts if q not in Q and any(ok(e, q) for e in E)]; Q += q; e = [e for e in left if any(ok(e, q) for q in Q)]; E += e; left = [k for k in left if k not in e]
                if not q and not e: break
            if Q: onto(E, Q, stats)
    return merges(alone(hooks(tapers(boxed(chained(alone(handed(alone(L, stats, 2), stats), stats, 2), stats), stats), stats), stats), stats, 4), stats)

BENDS = math.radians(20)
def bend(l, back=30.0):
    """how far a ramp turns over the last of it, on its way in to the crossing it arrives at: right positive"""
    P, cl, d = l['r']['p'], l['r']['cl'], l['r']['cl'][l['k']]
    def hd(s): a, b = (at(P, cl, max(0.0, min(cl[-1], q)))[0] for q in ((s + 1.0, s) if l['sgn'] > 0 else (s - 1.0, s))); return math.atan2(b[1] - a[1], b[0] - a[0])
    return wrap(hd(d + l['sgn'] * 0.5) - hd(d + l['sgn'] * min(back, cl[-1] - 2.0)))

def off_street(l, r, streets):
    """how far out along an arm of a crossing it is clear of the streets there (streets.py off_arm), where the crossing's own outline does not say it: a ramp's end, an arm on the side of a divided
    road's other roadway. Their lanes ended — and began — in the middle of the street, and who waited there for another's turn stood in everybody's way"""
    if r['cls'] == 'motorway' or not r['cls'].endswith('_link') and max(l.get('pave') or 0.0, l.get('cut') or 0.0) > 1.0: return 0.0
    return ST.off_arm(l, lambda n: streets.get(n, []))

def handed(L, stats):
    """the map's last way before a crossing may lie within the crossing's own paving, all of it: its limit line is on the way before. Who comes on that one stops at the line that is
    painted and goes on by the turns of the short piece (a lane was laid on the piece, three metres long in the middle of the crossing, and the cars stood there, in everybody's way)"""
    beside = collections.defaultdict(list); arms = {}
    for q in L: beside[(q.road, q.fwd, id(q.start), id(q.end))].append(q)
    while True:
        P = [p for p in L if not p.J and p.next and all(q.over is not None and q.J and q is not p for q, _ in p.next)]
        if not P: break
        for p in P:
            Q = p.next; q0 = max((q for q, _ in Q), key=lambda q: q.over); n = []
            for q, t in Q:
                for e, u in q.next:
                    if not any(e is f for f, _ in n): n.append((e, u))
            arms[id(p)] = (p, {(e.road, e.fwd, id(e.start)): (u, e) for q, _ in Q for k in beside[(q.road, q.fwd, id(q.start), id(q.end))] for e, u in k.next}, [q.idx for q, _ in Q])
            p.next = n; p.J, p.kind, p.sig, p.group, p.end = q0.J, q0.kind, q0.sig, q0.group, q0.end; back = q0.over
            if p.L - back >= 3.0: p.p = p.cut(0.0, p.L - back); p.cl = lens([(a[0], a[1]) for a in p.p])
            else: p.over = max(0.0, back - p.L); m = max(1.0, p.L - back); p.p = p.cut(0.0, m) if p.L > m + 0.2 else p.p; p.cl = lens([(a[0], a[1]) for a in p.p])
            stats['lanes that end at a line their own way does not reach'] += 1
    # (and by the arrows at that line: the short piece has fewer lanes than the approach, or others, and says nothing of who turns. W 190th St at Prairie Ave, two lanes for the left, three on,
    #  the piece two lanes: four of the five went to the left and four of them on, all into one, and stood in one another's way for two rounds of the lights)
    G = collections.defaultdict(list)
    for p, A, _ in arms.values(): G[(p.road, p.fwd, p.J, id(p.end))].append((p, A))
    for v in G.values():
        v.sort(key=lambda e: e[0].idx); n = len(v); A = {k: w for _, a in v for k, w in a.items()}; said = [{t for t in (norm(t) for t in p.turns) if t} for p, _ in v]; new = {id(p): [] for p, _ in v}; left_ = any('left' in t for t in said); right_ = any('right' in t for t in said)
        for (rd, fw, st), (t, e) in A.items():
            O = sorted((q for q in L if q.road == rd and q.fwd == fw and id(q.start) == st), key=lambda q: q.idx); may = {-1: 'left', 0: 'through', 1: 'right'}[t]
            W = [p for (p, _), w in zip(v, said) if (may in w if w else t == 0 or t < 0 and p is v[0][0] and not left_ or t > 0 and p is v[-1][0] and not right_)]
            if t < 0: J = [min(k, len(O) - 1) for k in range(len(W))]
            elif t > 0: J = [max(0, len(O) - len(W) + k) for k in range(len(W))]
            else: J = level(W, O)
            for p, j in zip(W, J): new[id(p)].append((O[j], t))
        for (p, _), w in zip(v, said):
            if not new[id(p)]: continue                                              # (its painted turn leads nowhere here: as the short piece says)
            if {(id(q), t) for q, t in new[id(p)]} != {(id(q), t) for q, t in p.next}: stats['lanes at such a line given the turns of their own arrows'] += 1
            p.next = new[id(p)]
    into = collections.defaultdict(list)                                             # (and where what comes before it is a crossing too: the piece itself is laid before its line, not behind it)
    for p in L:
        for q, _ in p.next: into[id(q)].append(p)
    for q in L:
        F = into[id(q)]
        if q.over is None or q.past < 0.5 or not q.J or not F or not all(p.J for p in F): continue
        (x, z, _), h = q.at(0.0); room = min((x - p.p[-1][0]) * math.cos(h) + (z - p.p[-1][1]) * math.sin(h) for p in F); k = min(q.past, room - 4.0)
        if k > 0.5: q.p = [(a[0] - math.cos(h) * k, a[1] - math.sin(h) * k, a[2]) for a in q.p]; q.past -= k; q.over = 0.0; stats['short pieces laid before their line'] += 1
        if q.past > 1.0: stats['short pieces left past their line'] += 1
    return L

def level(W, O):
    """lanes W that go straight on into lanes O, both from left to right: each into the one before it, none across another; more than there are, some two into one → the number in O of each"""
    if not W: return []
    (x, z, _), h = O[0].at(0.0); side = lambda p: -(p[0] - x) * math.sin(h) + (p[1] - z) * math.cos(h); I = [side(p.p[-1]) for p in W]; to = [side(q.p[0]) for q in O]; best = {-1: (0.0, [])}
    for s in I:
        nx = {}
        for last, (c, pl) in best.items():
            for j in range(max(0, last), len(to)):
                cc = c + abs(to[j] - s) + (30.0 if j == last else 0.0)
                if j not in nx or cc < nx[j][0]: nx[j] = (cc, pl + [j])
        best = nx
    return min(best.values(), key=lambda e: e[0])[1]

def abreast(G, x, z, h, end):
    """the lanes of the roads that meet at a point, from left to right, each with where it stands across the way: the greatest road where it lies, a ramp drawn to its middle beside it"""
    side = lambda p: -(p[0] - x) * math.sin(h) + (p[1] - z) * math.cos(h); by = collections.defaultdict(list)
    for ln in G: by[ln.road].append(ln)
    far = lambda ln: side(ln.at(ln.L - min(40.0, ln.L) if end else min(40.0, ln.L))[0]); arms = [sorted(v, key=lambda q: q.idx) for v in by.values()]; main = max(arms, key=lambda v: (v[0].cls, len(v)))
    P = [(side(ln.p[-1 if end else 0]), ln) for ln in main]; m = sum(far(q) for q in main) / len(main); rest = sorted((v for v in arms if v is not main), key=lambda v: abs(sum(far(q) for q in v) / len(v) - m))
    for v in rest:
        if sum(far(q) for q in v) / len(v) > m: k = P[-1][0]; P += [(k + 3.6 * (i + 1), ln) for i, ln in enumerate(v)]
        else: k = P[0][0]; P = [(k - 3.6 * (len(v) - i), ln) for i, ln in enumerate(v)] + P
    return P

def onto(E, Q, stats):
    """lanes that end where others begin, no crossing between: each into the one before it, none across another; more than there are, some two into one; fewer, a new one off the one beside it"""
    ref = max(E, key=lambda e: e.cls); (x, z, _), h = ref.at(ref.L); I = abreast(E, x, z, h, True); O = abreast(Q, x, z, h, False); best = {-1: (0.0, [])}
    if len(I) == len(O): J = list(range(len(I)))
    else:
        for s, _ in I:
            nx = {}
            for last, (c, pl) in best.items():
                for j in range(max(0, last), len(O)):
                    cc = c + abs(O[j][0] - s) + (30.0 if j == last else 0.0)
                    if j not in nx or cc < nx[j][0]: nx[j] = (cc, pl + [j])
            best = nx
        J = min(best.values(), key=lambda e: e[0])[1]
    for (_, e), j in zip(I, J): e.next.append((O[j][1], 0)); O[j][1].came += 1
    for j, (_, q) in enumerate(O):
        if j in J: continue
        k = min(range(len(J)), key=lambda k: (abs(J[k] - j), k)); I[k][1].next.append((q, 0 if q.road == O[J[k]][1].road else 1 if j > J[k] else -1)); q.came += 1

def chained(L, stats):
    """a lane that goes on as one other and that one alone from it, straight on in its line: one lane (the map cuts a street into many ways; what bends to one side needs the length)"""
    into = collections.Counter(id(q) for ln in L for q, _ in ln.next); gone = set()
    for ln in L:
        if id(ln) in gone: continue
        while len(ln.next) == 1 and not ln.J:
            q = ln.next[0][0]
            if q is ln or into[id(q)] != 1 or q.cls != ln.cls or abs(q.v - ln.v) > 0.5 or id(q) in gone: break
            (x, z, _), h = ln.at(ln.L); (a, b, _), h1 = q.at(0.0); off = abs(-(a - x) * math.sin(h) + (b - z) * math.cos(h)); on = (a - x) * math.cos(h) + (b - z) * math.sin(h)
            if off > 0.3 or on < -0.3 or on > 12 or abs(wrap(h1 - h)) > math.radians(12): break
            P = ln.p + (q.p if on > 0.05 else q.p[1:]); ln.p = P; ln.cl = lens([(p[0], p[1]) for p in P]); ln.next = q.next; ln.J, ln.kind, ln.sig, ln.group, ln.end = q.J, q.kind, q.sig, q.group, q.end; gone.add(id(q)); stats['pieces joined into one lane'] += 1
    return [ln for ln in L if id(ln) not in gone]

ROUND = math.radians(195)
def boxed(L, stats, least=STAND):
    """two crossings with a piece of street between them too short for a car to stand on: one crossing — nobody stops on such a piece, so no car waits in the
    one for the other. The ways lead over both at once."""
    boss, turned = {}, {}
    def top(j):
        while boss.get(j, j) != j: j = boss[j]
        return j
    def turn(p, q): return turned.get((id(p), id(q)), wrap(q.at(0.0)[1] - p.at(p.L)[1]))          # (all the way round, not the shorter: two turns to the left can be more than half a circle)
    while True:
        into = collections.defaultdict(list)
        for ln in L:
            for q, t in ln.next: into[id(q)].append(ln)
        Q = next((q for q in L if q.cls < 3 and q.L < least and q.J and q.kind != 1 and into[id(q)] and all(p.J and p is not q for p in into[id(q)]) and all(r is not q for r, _ in q.next)), None)
        if Q is None: break
        for p in into[id(Q)]:
            n, far = [], []; a0 = turn(p, Q) + wrap(Q.at(Q.L)[1] - Q.at(0.0)[1])
            for q, t in p.next:
                if q is not Q: n.append((q, t)); continue
                for r, u in Q.next:
                    if any(r is e for e, _ in p.next) or any(r is e for e, _ in n): continue
                    a1 = turned[(id(p), id(r))] = a0 + turn(Q, r); (far if abs(a1) > ROUND or r is p else n).append((r, t if t else u))
            if n: stats['ways over two crossings that turn more than half a circle'] += len(far)
            else: n = far
            p.next = n; a, b = top(p.J), top(Q.J)
            if a != b: boss[max(a, b)] = min(a, b)
            on = {id(r) for r, _ in n}; loop = [r for r, _ in n if r.cls == 3 and (id(p), id(r)) in turned and r.next and all(id(q) in on for q, _ in r.next)]      # (round the corner and by the slip lane to where it goes anyway)
            if loop: p.next = [e for e in n if e[0] not in loop]; stats['ways round by a slip lane to where they go anyway'] += len(loop)
        L = [q for q in L if q is not Q]; stats['pieces between two crossings too short to stand on'] += 1
    for ln in L:
        if ln.J: ln.J = top(ln.J)
    return L

def alone(L, stats, most):
    """without the short pieces nothing leads into (mostly those inside a crossing of two divided streets, where the ways over the crossing run): nobody drives there"""
    while True:
        into = {id(q) for ln in L for q, _ in ln.next}; out = {id(ln) for ln in L if id(ln) not in into and ln.cls <= most and ln.L < 45}
        if not out: return L
        stats['short pieces nothing leads into'] += len(out); L = [ln for ln in L if id(ln) not in out]

def against(L, room=2.9):
    G = collections.defaultdict(list); out = set(); F = [ln for ln in L if ln.cls >= 3]
    for q in F:
        n = max(1, int(q.L / 5.0))
        for k in range(n + 1): (x, z, y), h = q.at(q.L * k / n); G[(int(x // 6), int(z // 6))].append((q, x, z, y, h))
    for ln in F:
        n = max(1, int(ln.L / 10.0)); bad = 0
        for k in range(n + 1):
            (x, z, y), h = ln.at(ln.L * k / n)
            if any(abs(wrap(h1 - h)) > math.radians(140) and abs(y1 - y) < 2.5 and abs(-(a - x) * math.sin(h) + (b - z) * math.cos(h)) < room and math.hypot(a - x, b - z) < 6 for i in (-1, 0, 1) for j in (-1, 0, 1) for _, a, b, y1, h1 in G.get((int(x // 6) + i, int(z // 6) + j), ())): bad += 1
        if bad > 0.08 * (n + 1): out.add(id(ln))
    return out

def under(L, room=2.4, most=0.6):
    """the lanes of a street that lie, for the most of their length, on the lanes of a greater one going the same way: the map draws a frontage road beside an arterial, and the arterial is laid
    as wide as from its far kerb to that road's. Its cars drove in the arterial's right lane, beside those that were in it, and came to the crossing at its middle line (Carson Street Frontage
    Road at Madrona Ave: two stood in one another's way there for four minutes, and the lane behind them)"""
    G = collections.defaultdict(list); out = set(); lo = [ln for ln in L if ln.cls < 2 and ln.L > 30.0]
    for q in L:
        if q.cls == 2:
            n = max(1, int(q.L / 4.0))
            for k in range(n + 1): (x, z, y), h = q.at(q.L * k / n); G[(int(x // 6), int(z // 6))].append((q, x, z, y, h))
    for ln in lo:
        n = max(3, int(ln.L / 5.0)); on = 0
        for k in range(n + 1):
            (x, z, y), h = ln.at(ln.L * k / n)
            if any(q.road != ln.road and abs(wrap(h1 - h)) < math.radians(20) and abs(y1 - y) < 2.5 and abs(-(a - x) * math.sin(h) + (b - z) * math.cos(h)) < room and math.hypot(a - x, b - z) < 6 for i in (-1, 0, 1) for j in (-1, 0, 1) for q, a, b, y1, h1 in G.get((int(x // 6) + i, int(z // 6) + j), ())): on += 1
        if on > most * (n + 1): out.add(id(ln))
    return out

def clear_of(L, ln, at_end, most=140.0, room=3.1, any_way=False):
    """how far back from its end (on from its beginning) a lane first has another's edge clear of its own: what lies beside it there is where it is going"""
    G = clear_of.G
    if G is None:
        G = clear_of.G = collections.defaultdict(list)
        for q in L:
            for i in range(len(q.p) - 1):
                a, b = q.p[i], q.p[i + 1]; n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 20.0) + 1)
                for c in {(int((a[0] + (b[0] - a[0]) * k / n) // 20), int((a[1] + (b[1] - a[1]) * k / n) // 20)) for k in range(n + 1)}: G[c].append((q, a, b))
    d = 0.0
    while d <= min(most, ln.L - 15.0):
        (x, z, y), h = ln.at(ln.L - d if at_end else d); free = True
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for q, a, b in G.get((int(x // 20) + i, int(z // 20) + j), ()):
                    if q is ln or (q.road == ln.road): continue
                    L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / L2))
                    if math.hypot(a[0] + (b[0] - a[0]) * t - x, a[1] + (b[1] - a[1]) * t - z) < room and abs(a[2] + (b[2] - a[2]) * t - y) < 2.5 and (any_way or abs(wrap(math.atan2(b[1] - a[1], b[0] - a[0]) - h)) < math.radians(40)): free = False
        if free: return d
        d += 4.0
    return None
clear_of.G = None

def merges(L, stats):
    """two lanes that run into one with no crossing there: a place where one gives way — the one that comes from the side to the one that runs on"""
    into = collections.defaultdict(list); jn = 300000
    for ln in L:
        for q, t in ln.next: into[id(q)].append((ln, q))
    for v in into.values():
        if len(v) < 2 or any(ln.J for ln, _ in v): continue
        q = v[0][1]; (x, z, _), h = q.at(0.0); off = lambda ln: abs(-(ln.p[-1][0] - x) * math.sin(h) + (ln.p[-1][1] - z) * math.cos(h)); jn += 1; v = sorted(v, key=lambda e: (off(e[0]), -e[0].cls))
        for k, (ln, _) in enumerate(v):
            ln.J = jn; ln.kind = 3 if k else 0
        stats['lanes that end in the one beside'] += len(v) - 1
    for ln in L:                                                                     # (a ramp that leaves begins where it lies clear of the road it leaves)
        if ln.cls >= 3:
            for q, _ in ln.next:
                if q.cls == 3 and q.road != ln.road and not getattr(q, 'came', 0) < 0:
                    d = clear_of(L, q, False)
                    if d: q.p = q.cut(d, q.L); q.cl = lens([(p[0], p[1]) for p in q.p]); stats['ramps begun where they lie clear'] += 1
                    q.came = -1
    for ln in L:                                                                     # (a ramp that gives way waits where it still lies clear of what it joins)
        if ln.cls >= 3 and ln.J:
            d = clear_of(L, ln, True, any_way=ln.kind != 0)
            if d: ln.p = ln.cut(0.0, ln.L - d); ln.cl = lens([(p[0], p[1]) for p in ln.p]); stats['ramps cut back to where they lie clear'] += 1
    room_for(L)
    into = collections.defaultdict(list)                                             # (those that run into one at speed end side by side: the one that lay clear furthest back says where)
    for ln in L:
        for q, _ in ln.next:
            if ln.cls >= 3 and q.cls >= 3 and ln.kind in (0, 3): into[id(q)].append((ln, q))
    for v in into.values():
        if len(v) < 2: continue
        q = v[0][1]; gone = lambda ln: math.hypot(ln.p[-1][0] - q.p[0][0], ln.p[-1][1] - q.p[0][1]); D = max(gone(ln) for ln, _ in v)
        for ln, _ in v:
            k = min(D - gone(ln), 0.8 * ln.L, ln.L - 4.0)
            if k > 3: ln.p = ln.cut(0.0, ln.L - k); ln.cl = lens([(p[0], p[1]) for p in ln.p]); stats['lanes cut back beside the one they are joined by'] += 1
    return L

def room_for(L):
    """on a freeway and its ramps, to one side of itself: as long as the speed asks (the S of a change of lane, the push sideways 2 m/s²)"""
    for ln in L:
        for q, _ in ln.next:
            if ln.cls < 3 and q.cls < 3 or ln.kind in (1, 2): continue                # (from a light or a stop sign it starts from standing: a turn, not a change of lane at speed)
            (x, z, _), h = ln.at(ln.L); (a, b, _), h1 = q.at(0.0); off = abs(-(a - x) * math.sin(h) + (b - z) * math.cos(h)); d = math.hypot(a - x, b - z)
            if abs(wrap(h1 - h)) > math.radians(50) or off < 0.3: continue
            need = 1.8 * min(ln.v, q.v) * math.sqrt(min(off, 9.0)) - d
            if need <= 1: continue
            k = min(need * 0.6, 0.45 * ln.L)
            if len(ln.next) == 1 or ln.cls == 4: ln.p = ln.cut(0.0, ln.L - k); ln.cl = lens([(p[0], p[1]) for p in ln.p]); need -= k
            k = min(max(0.0, need), 0.4 * q.L)
            if k > 1: q.p = q.cut(k, q.L); q.cl = lens([(p[0], p[1]) for p in q.p])

def norm(t): return 'left' if t in ('left', 'reverse', 'slight_left', 'sharp_left') else 'right' if t in ('right', 'slight_right', 'sharp_right') else 'through' if t == 'through' else None

def lane_list(r, fwd):
    """a road's lanes one way, from the inside out: [(metres right of its own travel, the turns the map says)] — the middle lane for left turns left out"""
    e, P = ST.lane_edges(r), r['prof']; sh = r.get('sh', 0.0); I = [i for i in range(len(P)) if P[i][0] in (('f', 'x') if fwd else ('b', 'x'))]
    if r['oneway'] and not I: I = [i for i in range(len(P)) if P[i][0] in 'fbx']
    out = [((e[i] + e[i + 1]) / 2 + sh, P[i][1]) for i in I]
    if not fwd: out = [(-o, t) for o, t in out]
    return sorted(out, key=lambda q: q[0])

def aside(ln, q):
    """→ (how far q begins to one side of where ln ends, how far on, how far apart), metres"""
    (x, z, _), h = ln.at(ln.L); a, b, _ = q.p[0]; return abs(-(a - x) * math.sin(h) + (b - z) * math.cos(h)), (a - x) * math.cos(h) + (b - z) * math.sin(h), math.hypot(a - x, b - z)

class Oncoming:
    """(1/1/2027) the streets' lanes as they lie, a point a metre: how many metres of a way straight on (the curve the page draws between two lanes, engine/world/traffic.js joins) lie on one that comes the other way"""
    def __init__(s, L):
        s.G = collections.defaultdict(list)
        for q in L:
            if q.cls > 2: continue
            n = max(1, int(q.L))
            for k in range(n + 1): (x, z, y), h = q.at(q.L * k / n); s.G[(int(x // 4), int(z // 4))].append((x, z, y, math.cos(h), math.sin(h)))
    def on(s, a, b, back=0.0, fore=0.0):
        """a's end drawn back, b's beginning drawn forward by so much"""
        (x0, z0, y0), h0 = a.at(a.L - back); (x1, z1, y1), h1 = b.at(fore); d = math.hypot(x1 - x0, z1 - z0); n = max(2, int(d)); m = 0; c0, s0, c1, s1 = math.cos(h0), math.sin(h0), math.cos(h1), math.sin(h1); P = []
        for k in range(n + 1):
            t = k / n; w = 1 - t; u = (w * w * w, 3 * w * w * t, 3 * w * t * t, t * t * t); P.append((x0 * u[0] + (x0 + c0 * d / 3) * u[1] + (x1 - c1 * d / 3) * u[2] + x1 * u[3], z0 * u[0] + (z0 + s0 * d / 3) * u[1] + (z1 - s1 * d / 3) * u[2] + z1 * u[3]))
        for k in range(1, n):
            x, z = P[k]; h = math.atan2(P[k + 1][1] - P[k - 1][1], P[k + 1][0] - P[k - 1][0]); c, e = math.cos(h), math.sin(h); i, j = int(x // 4), int(z // 4)
            m += any(c * ch + e * sh < -0.9 and abs(y - y0) < 2.5 and abs(-(u - x) * e + (v - z) * c) < 1.9 and abs((u - x) * c + (v - z) * e) < 0.8 for p in (-1, 0, 1) for q in (-1, 0, 1) for u, v, y, ch, sh in s.G.get((i + p, j + q), ()))
        return m * d / n

def through(L, stats, least=40.0):
    """(31/12/2026) a short piece between two of the map's cuts, no crossing at its end, that begins or ends beside the lane it goes with: taken out, what leads into it led on into what
    it leads into. Drawn back as far as so short a piece lets them, the two curves were steps: a lane's width aside in three metres, 376 such places on the map, and whoever drove there
    braked from 45 mph to a walk for it in the middle of the block"""
    into = collections.defaultdict(list); gone = set(); G = Oncoming(L)
    for ln in L:
        for q, _ in ln.next: into[id(q)].append(ln)
    for b in sorted((b for b in L if b.L < least and not b.J and b.kind == 0 and b.next), key=lambda b: b.L):
        A = into[id(b)]
        if not A or any(a is b for a in A) or any(q is b or q in A for q, _ in b.next) or any(abs(wrap(q.at(0.0)[1] - a.at(a.L)[1])) > BENDS for a in A for q, _ in b.next): continue
        if max([aside(a, b)[0] for a in A] + [aside(b, q)[0] for q, _ in b.next]) < 0.8: continue
        if any(G.on(a, q) > 2.0 + G.on(a, b) + G.on(b, q) for a in A if a.cls < 3 for q, _ in b.next if q.cls < 3): stats['short pieces kept: the way without them lies on a lane that comes the other way'] += 1; continue   # (1/1/2027: two pockets to turn left from, back to back along the middle: led over to from the line before the crossing, the one's way ran through where the other's first car waits, and two stood nose to nose)
        for a in A:
            n = []
            for q, t in a.next:
                for r, u in ([(q, t)] if q is not b else [(r, t or u) for r, u in b.next]):
                    if all(r is not e for e, _ in n): n.append((r, u))
            a.next = n
        for q, _ in b.next: into[id(q)] = [a for a in into[id(q)] if a is not b] + [a for a in A if a not in into[id(q)]]; q.came = len(into[id(q)])
        gone.add(id(b)); stats['short pieces beside the lane they go with, taken out'] += 1
    return [ln for ln in L if id(ln) not in gone]

def tapers(L, stats):
    """where a lane leads on to one side of itself, room for the curve: both drawn back — with no crossing between, each by half, and what the one is too short for the other gives; and past a
    crossing too narrow for it (twelve metres from lane to lane at most) the one beyond it: what ends at a line keeps its end"""
    L = through(L, stats); back, fore = {}, {}; into = collections.defaultdict(list); G = Oncoming(L)
    room_ = lambda ln, q, d: 0.5 if d < 0.25 else max(4.0, 0.95 * max(ln.v, q.v) * math.sqrt(min(d, 4.0)))           # (so long that the lane's own speed is kept through the S)
    swing = lambda a, q: abs(wrap(q.at(0.0)[1] - a.at(a.L)[1]))
    for ln in L:
        for q, _ in ln.next: into[id(q)].append(ln)
    for ln in list(L):                                                               # (past a crossing where others turn into that lane too: they come into its first metres, what goes straight on comes over to it further on — begun later for all of them, the turns would cut the corner)
        if not ln.J: continue
        for k_, (q, t) in enumerate(ln.next):
            s_, on, d = aside(ln, q); k = room_(ln, q, d)
            if not (s_ > 0.5 and on < 12.0 and swing(ln, q) < BENDS) or q.L < 14.0 or not any(swing(a, q) > BENDS for a in into[id(q)] if a is not ln): continue
            f = min(max(8.0, 2 * k - max(0.0, on)), 0.6 * q.L); r = Lane(q.cut(f, q.L), cls=q.cls, v=q.v, road=q.road, fwd=q.fwd, idx=q.idx, turns=q.turns, end=q.end, J=q.J, kind=q.kind, sig=q.sig, group=q.group, o=q.o, over=q.over, past=q.past, aim=q.aim, of=q.of); r.next = q.next; r.start = None
            for n, _ in r.next: into[id(n)] = [r if e is q else e for e in into[id(n)]]
            q.p = q.cut(0.0, f); q.cl = lens([(e[0], e[1]) for e in q.p]); q.next = [(r, 0)]; q.J = q.kind = q.sig = q.group = 0; q.end = None; L.append(r); ln.next[k_] = (r, t); into[id(q)].remove(ln); into[id(r)] = [q, ln]; q.came = len(into[id(q)]); r.came = 2; stats['lanes come over to further on, past a crossing others turn at'] += 1
    for ln in L:
        for q, _ in ln.next:
            s_, on, d = aside(ln, q)
            if ln.J and not (s_ > 0.5 and on < 12.0 and abs(wrap(q.at(0.0)[1] - ln.at(ln.L)[1])) < BENDS): continue
            k = room_(ln, q, d)
            low = min(k, 0.4 * min(ln.L, q.L)); least = min([aside(ln, r)[0] for r, _ in ln.next])
            if ln.J: b, f = 0.0, min(max(0.5, 2 * k - max(0.0, on)), 0.45 * q.L)
            elif s_ > 0.8 and least < s_ - 0.5: b = low; f = min(2 * k - b, 0.8 * q.L)                                # (a lane that opens beside: from where it opens on, no sooner — what lies before it is a median's nose, or a kerb)
            elif s_ > 0.8 and q.came > 1: f = low; b = min(2 * k - f, 0.8 * ln.L)                                     # (one that ends in the one beside: over before it does)
            else: f = min(k, 0.45 * q.L); b = min(2 * k - f, 0.45 * ln.L); f = min(2 * k - b, 0.45 * q.L)
            if ln.cls < 3 and q.cls < 3:                                             # (no further than it keeps clear of the lanes that come the other way)
                for _ in range(4):
                    if b + f < 9.0 or G.on(ln, q, b, f) < 1.5 + G.on(ln, q): break
                    b *= 0.7; f *= 0.7; stats['lanes led over to one side: shorter, for those that come the other way'] += 1
            back[id(ln)] = max(back.get(id(ln), 0.0), b); fore[id(q)] = max(fore.get(id(q), 0.0), f); stats['lanes led over to one side past a crossing'] += bool(ln.J)
    for ln in L:
        a, b = fore.get(id(ln), 0.0), back.get(id(ln), 0.0)
        if a or b:
            if a + b > 0.8 * ln.L: k = 0.8 * ln.L / (a + b); a *= k; b *= k
            ln.p = ln.cut(a, ln.L - b); ln.cl = lens([(q[0], q[1]) for q in ln.p])
    return L

def hooks(L, stats):
    """a ramp's lane that no lane leads into, or that leads into none: off (onto) the lane that runs beside it"""
    G = collections.defaultdict(list); C = 25.0
    def file(ln):
        for i in range(len(ln.p) - 1):
            a, b = ln.p[i], ln.p[i + 1]; n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / C) + 1)
            for k in range(n + 1): G[(int((a[0] + (b[0] - a[0]) * k / n) // C), int((a[1] + (b[1] - a[1]) * k / n) // C))].append(ln)
    for ln in L: file(ln)
    into = collections.Counter(id(q) for ln in L for q, _ in ln.next); new = []
    def beside(x, z, y, h, own, cls):
        best = None; seen = set()
        for i in range(-1, 2):
            for j in range(-1, 2):
                for q in G.get((int(x // C) + i, int(z // C) + j), ()):
                    if id(q) in seen or q is own or q.road == own.road: continue
                    seen.add(id(q))
                    for k in range(len(q.p) - 1):
                        a, b = q.p[k], q.p[k + 1]; L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / L2)); d = math.hypot(a[0] + (b[0] - a[0]) * t - x, a[1] + (b[1] - a[1]) * t - z)
                        if d < 9.0 and abs(wrap(math.atan2(b[1] - a[1], b[0] - a[0]) - h)) < math.radians(28) and abs(a[2] + (b[2] - a[2]) * t - y) < 1.5 and (best is None or d < best[0]): best = (d, q, q.cl[k] + math.sqrt(L2) * t)
        return best
    def split(q, d):
        """q cut in two at d (a metre between): the second half → a new lane that leads where q led"""
        if d < 12 or q.L - d < 12: return None
        r = Lane(q.cut(d + 0.5, q.L), cls=q.cls, v=q.v, road=q.road, fwd=q.fwd, idx=q.idx, turns=q.turns, start=None, end=q.end, o=q.o, of=q.of); r.next = q.next; r.J, r.kind, r.sig, r.group = q.J, q.kind, q.sig, q.group
        q.p = q.cut(0.0, d - 0.5); q.cl = lens([(p[0], p[1]) for p in q.p]); q.next = [(r, 0)]; q.J = q.kind = q.sig = q.group = 0; new.append(r); file(r); return r
    jn = 200000
    for ln in list(L):
        if into[id(ln)] == 0 and ln.start is None and ln.cls >= 3:
            b = None
            for d in range(0, 165, 8):                                  # (a ramp the map draws from the freeway's middle: from where it lies beside the outer lane)
                if ln.L - d < 25: break
                (x, z, y), h = ln.at(d); b = beside(x, z, y, h, ln, 4)
                if b and b[0] > 3.1: break
            if not b: stats['ramps nothing leads into'] += 1; continue
            _, q, s = b; s0 = max(13.0, s - HOOK); r = split(q, s0) if s0 < q.L - 13 else None
            if r is None and q.L - 13 > 0 and s0 >= q.L - 13: q.next.append((ln, 1)); ok = True
            elif r is None: stats['ramps with no room to leave to'] += 1; continue
            else: q.next.append((ln, 1))
            if d: ln.p = ln.cut(d, ln.L); ln.cl = lens([(p[0], p[1]) for p in ln.p])
            into[id(ln)] += 1; stats['ramps left for'] += 1
    for ln in list(L):
        if not ln.next and ln.end is None and ln.cls >= 3:
            b = None
            for d in range(0, 165, 8):
                if ln.L - d < 25: break
                (x, z, y), h = ln.at(ln.L - d); b = beside(x, z, y, h, ln, 4)
                if b and b[0] > 3.1: break
            if not b: stats['ramps that lead into nothing'] += 1; continue
            _, q, s = b; s1 = s + HOOK
            if s1 > q.L - 13: s1 = q.L - 13
            r = split(q, s1) if s1 > 13 else None
            if r is None: stats['ramps with no room to join'] += 1; continue
            if d: ln.p = ln.cut(0.0, ln.L - d); ln.cl = lens([(p[0], p[1]) for p in ln.p])
            jn += 1; ln.next = [(r, -1)]; ln.kind = 3; ln.J = q.J = jn; stats['ramps joined'] += 1
    return L + new

def rows(L):
    """→ {(i, j): [row, …]}: each lane in the tile its first point lies in"""
    L = [ln for ln in L if ln.L >= 0.5]; live = {id(ln) for ln in L}; out = collections.defaultdict(list)
    for k, ln in enumerate(L): ln.id = k + 1
    for ln in L:
        P = thin(ln.p); i, j = int(P[0][0] // T), int(P[0][1] // T); q = [(int(round((x - i * T) * 100)), int(round((z - j * T) * 100)), int(round(y * 100))) for x, z, y in P]; up = any(p[2] for p in q)
        nx = [(n, t) for n, t in ln.next if id(n) in live]; row = [ln.id, ln.cls, int(round(ln.v * 10)), max(1, ln.of - ln.idx) if ln.cls == 4 and ln.of > 2 else 0, 0, ln.J, ln.kind, ln.sig, ln.group, len(nx)] + [v for n, t in nx for v in (n.id, t)] + [1 if up else 0]
        for a, b in zip([(0, 0, 0)] + q, q): row += [b[0] - a[0], b[1] - a[1]]
        if up:
            for a, b in zip([(0, 0, 0)] + q, q): row.append(b[2] - a[2])
        out[(i, j)].append(row)
    return out

KEEP = ('id', 'p', 'cl', 'nd', 'cls', 'name', 'oneway', 'rev', 'w', 'hw', 'v', 'hp', 'prof', 'lws', 'park', 'inset', 'mw', 'sw', 'sh', 'xs')
def plain(roads, S):
    """what lanes() reads of the bake's roads and crossings, with no loops in it: to be kept in a file (and whole() makes it what it was)"""
    key = lambda l: None if l is None else (l['ri'], l['k'], l['sgn'])
    return dict(roads=[{k: r[k] for k in KEEP if k in r} for r in roads], J=[dict(sig=j['sig'], signal=j['signal'], legs=[key(l) for l in j['legs']]) for j in S['junctions']],
                legs=[dict(ri=l['ri'], k=l['k'], sgn=l['sgn'], at=k, j=l['j']['ctl'], pairL=key(l['pairL']), pairR=key(l['pairR']), **{q: l.get(q) for q in ('stop', 'stopd', 'pave', 'cut', 'lineD', 'mouthL', 'mouthR')}) for k, l in S['legat'].items()])
def whole(D):
    legat = {l['at']: l for l in D['legs']}
    for j in D['J']: j['legs'] = [legat[k] for k in j['legs']]
    for l in legat.values(): l['j'] = D['J'][l['j']]; l['r'] = D['roads'][l['ri']]; l['pairL'] = legat.get(l['pairL']); l['pairR'] = legat.get(l['pairR'])
    return D['roads'], dict(legat=legat, junctions=D['J'])

def clear(world):
    """what of the lanes lies on a walk, a median, a building, a line of parked cars as the tiles draw them: struck out (tools/traffic-clear.mjs, which lays them as the page does)"""
    import subprocess
    print(subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'traffic-clear.mjs'), world], capture_output=True, text=True, check=True).stdout.strip(), flush=True)

if __name__ == '__main__':
    import pickle, heights as HT
    roads, S = whole(pickle.load(open(sys.argv[1], 'rb'))); st = collections.Counter(); L = lanes(roads, S, HT.height, st); R = rows(L); n = b = 0; world = sys.argv[2]
    ix = json.load(open(os.path.join(world, 'index.json'))) if os.path.exists(os.path.join(world, 'index.json')) else None; size = {}
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        old = open(f).read(); t = json.loads(old); t.pop('tr', None); t.pop('tx', None); r = R.get((t['i'], t['j']))
        if r: t['tr'] = r; n += len(r); b += len(json.dumps(r, separators=(',', ':')))
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[(t['i'], t['j'])] = len(body)      # (byte for byte as world.py writes it)
        if body != old: open(f, 'w').write(body)
    if ix:
        for q in ix['tiles']: q[2] = size[(q[0], q[1])]
        json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d lanes, %.0f km; %d of them in the tiles, %d kB' % (len(L), sum(l.L for l in L) / 1000, n, b // 1024), dict(st), {c: round(sum(l.L for l in L if l.cls == c) / 1000) for c in range(5)}, 'dead ends:', sum(1 for l in L if not l.next)); clear(world)
