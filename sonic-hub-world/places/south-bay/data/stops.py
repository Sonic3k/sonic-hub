#!/usr/bin/env python3
"""The crosswalks and the limit lines as they are painted. The bake lays a crosswalk where the map has its footway (or, by a rule, before the crossing), three metres wide, and the limit line 1.2 m before it, square across the lanes. As painted they stand up
to fourteen metres from there, are up to six metres wide, lines or bars, white or, by a school, yellow, and lie askew where the streets meet askew (Hawthorne Boulevard at West 190th Street: seven metres from one end to the other). Each one beside a drive
is read off the aerial picture of 2022 (NAIP, U.S. Geological Survey, public domain, 0.6 m a point):
     python3 stops.py read <dump.json> <world>       in the folder that keeps the pictures (n_<i>_<j>.jpg) → cross_read.json, which streets.py lays (CROSS_READ); the dump: where the bake lays each one without it (streets.py DUMP, with CROSS_READ=0)
     python3 stops.py arrows <dump.json> <world>     then, on a dump made with it: the arrows in the lanes to turn from
   · the ground is laid out straight along the crosswalk, fourteen metres to either side; of all slants the one at which its paint stands sharpest across the road is its own
   · along the road then: a stretch much lighter (or yellower) than the asphalt round it, 2.7 to 7 m long: bars; two narrow ones 2 to 5.2 m apart: two lines; the crosswalk is that. A narrow one before it, on the arriving lanes: the limit line
   · where nothing stands out on a road that is plain to see, nothing is painted there. What cars, trees or worn paint hide keeps the bake's place
   · cross_seen.json: those that were read by eye on the same picture, where this could not tell them or told them wrongly: they come first"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); FILE = os.path.join(HERE, 'cross_read.json')
import lanes as L
ST, SO, FAR = .1, .25, 14.0
Tt = np.arange(-FAR - 6, FAR + 6.01, ST)


def ground(P, lo, hi):
    """the picture along the polyline P from lo to hi metres of it (o), and across it (t): how light, how yellow; o; (u, v): along, across"""
    s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; o = np.arange(lo, hi + 1e-6, SO); X, Z = np.interp(o, s, [p[0] for p in P]), np.interp(o, s, [p[1] for p in P]); n = math.dist(P[0], P[-1]) or 1.0
    u = ((P[-1][0] - P[0][0]) / n, (P[-1][1] - P[0][1]) / n); v = (-u[1], u[0]); A = L.sample(X[:, None] + v[0] * Tt[None], Z[:, None] + v[1] * Tt[None])
    if len(o) < 8 or not np.isfinite(A).all(): return None
    return A.mean(2), (A[:, :, 1] + A[:, :, 2]) / 2 - A[:, :, 0], o - (lo + hi) / 2, u, v


def paint(V, Y, o, slants):
    """(the slant at which what lies across the road stands sharpest, how light the road is along t there against the asphalt round it, the same for how yellow)"""
    y0 = float(np.median(Y)); C = V + np.clip(Y - y0, 0, 60); best = None; a = np.arange(len(Tt)); r = np.arange(len(o))[:, None]; K = np.array([.25, .5, .25]); keep = np.abs(Tt) <= FAR
    for b in slants:
        i = np.clip(np.round(a[None] + b * o[:, None] / ST).astype(int), 0, len(Tt) - 1); q = np.sort(C[r, i], 0); m = len(o) // 4; c = np.convolve(q[m:len(o) - m].mean(0), K, 'same'); g = np.diff(c[keep]); e = float((np.clip(np.abs(g), 0, 8) ** 2).sum()) * (1 - .25 * abs(b))
        if best is None or e > best[0]: best = (e, float(b), c, np.convolve(np.sort(Y[r, i], 0)[m:len(o) - m].mean(0), K, 'same') - y0)
    _, b, c, y = best; w = int(5.0 / ST); base = np.array([np.percentile(c[max(0, k - w):k + w + 1], 35) for k in range(0, len(c), 5)]); return b, c - np.interp(np.arange(len(c)), np.arange(0, len(c), 5), base), y


def runs(c, th):
    """the stretches of t where c is over th: (from, to, its height), each to where it falls to half its height"""
    out, k = [], 0
    while k < len(c):
        if c[k] < th: k += 1; continue
        j = k
        while j + 1 < len(c) and c[j + 1] >= th * .6: j += 1
        h = float(np.percentile(c[k:j + 1], 80)); i = [q for q in range(max(0, k - 6), min(len(c), j + 7)) if c[q] >= h / 2]; out.append((float(Tt[i[0]]), float(Tt[i[-1]]), h)); k = j + 1
    return out


def barred(V, Y, o, b):
    """how much what lies across the road changes from hand's breadth to hand's breadth along it, at each t: bars do, a gutter of concrete does not"""
    C = V + np.clip(Y - float(np.median(Y)), 0, 60); r, a = np.arange(len(o))[:, None], np.arange(len(Tt)); Q = C[r, np.clip(np.round(a[None] + b * o[:, None] / ST).astype(int), 0, len(Tt) - 1)]; w = int(1.0 / SO); K = np.ones(2 * w + 1) / (2 * w + 1)
    return np.median(np.abs(Q - np.apply_along_axis(lambda c: np.convolve(np.pad(c, w, mode='edge'), K, 'valid'), 0, Q)), 0)


def crosswalk(P):
    """a crosswalk laid along P → what is painted there: {way: 'bars' or 'lines' or 'none', t: how far its middle lies across P (at P's middle), slant, wide (outer edge to outer edge), yellow, clear}, or None: not to be told"""
    s = sum(math.dist(a, b) for a, b in zip(P, P[1:])); g = ground(P, .9, s - .9)
    if g is None: return None
    V, Y, o, u, v = g; b, c, y = paint(V, Y, o, np.arange(-.45, .451, .025)); q = [r for r in runs(c, 6.5) if abs((r[0] + r[1]) / 2) <= FAR - 1]; n = [r for r in q if r[1] - r[0] <= 2.8]; w = [r for r in q if 2.7 <= r[1] - r[0] <= 7.0 and r[2] >= 22]; f = []      # (narrower: the concrete gutter across a side street's mouth)
    B = barred(V, Y, o, b) if w else None
    for r in w:
        i = (Tt >= r[0]) & (Tt <= r[1]); h = float(np.percentile(y[i], 75))
        if h > 16:                                                                     # (yellow: as far as the yellow goes, not the pale gutter beside it)
            z = [k for k in np.flatnonzero(i) if y[k] >= h / 2]
            if Tt[z[-1]] - Tt[z[0]] >= 2.7: r = (float(Tt[z[0]]), float(Tt[z[-1]]), r[2])
        if r[1] - r[0] > 4.7:                                                          # (longer than one is painted: the concrete gutter lies against it, lighter still and without bars. It ends where the bars do)
            best = None
            for cut in np.arange(.7, r[1] - r[0] - 2.69, .1):
                for z in (((r[0] + cut, r[1]), (r[0], r[0] + cut)), ((r[0], r[1] - cut), (r[1] - cut, r[1]))):
                    i, j = ((Tt >= q_[0] + .15) & (Tt <= q_[1] - .15) for q_ in z); d = float(B[i].mean() - B[j].mean())
                    if B[i].mean() > 1.8 * B[j].mean() and np.median(c[j]) > 1.08 * np.median(c[i]) and (best is None or d > best[0]): best = (d, z[0], float(np.percentile(c[i], 80)))
            if best: r = (best[1][0], best[1][1], best[2])
            elif r[1] - r[0] > 6.2: continue
        i = (Tt >= r[0] + .5) & (Tt <= r[1] - .5)
        if s < 7.5 and (r[2] < 35 or B[i].mean() < 2.5) or 11 < np.percentile(y[i], 80) < 16 or B[i].mean() < 1.7 and r[2] < 34: continue      # (across one lane alone, neither white nor yellow, or no bar to be told in it: too little to go by, or that gutter)
        if np.percentile(c[i], 20) > .55 * r[2]: f.append((r[2] * 1.3 - .9 * abs((r[0] + r[1]) / 2), 'bars', r[0], r[1], r[2]))
    for a in n:                                                                         # (a run wider than one line: the limit line, or a concrete gutter, close behind the crosswalk's own, which is the one towards its middle)
        for z in n:
            t0, t1 = max(a[0], a[1] - 1.0) if a[1] - a[0] > 1.5 else a[0], min(z[1], z[0] + 1.0) if z[1] - z[0] > 1.5 else z[1]; d = t1 - t0 - .9
            if z[0] > a[1] and 2.0 <= d <= 5.2 and (s >= 7.5 or min(a[2], z[2]) >= 20 and abs(t0 + t1) / 2 <= 2.5): f.append((min(a[2], z[2]) * 1.5 + .1 * (a[2] + z[2]) - .9 * abs((t0 + t1) / 2) - 1.2 * abs(d - 3.1), 'lines', t0, t1, min(a[2], z[2])))
    if not f:                                                                            # (nothing there: only where the road is plain to see for eight metres to either side. On concrete, white as it is, a white line does not show)
        i = np.abs(Tt) <= 8; W = V[:, i]; return dict(way='none', t=0.0, slant=0.0, wide=0.0, yellow=False, clear=round(float(np.abs(c[i]).max()), 1)) if float(np.percentile(np.abs(W - np.median(W)), 85)) < 13 and float(np.median(W)) < 150 and float(np.percentile(c[i], 97)) < 6.0 else None
    _, way, t0, t1, h = max(f); i = (Tt >= t0) & (Tt <= t1); return dict(way=way, t=round(float(t0 + t1) / 2, 2), slant=round(b, 3), wide=round(float(t1 - t0), 2), yellow=bool(np.percentile(y[i], 80) > 11), clear=round(float(h), 1))


def limit(p0, p1, up, cw):
    """the limit line on the lanes from p0 to p1 (up: back along them): how far back of there it stands, its slant, how clear; 'none': the road is plain and none is there; None: not to be told. cw: the crosswalk of that arm, if one was read: (how far back its near edge is at the lanes' middle, its slant, how clear it is)"""
    n = math.dist(p0, p1); g = ground([p0, p1], .5, n - .5)
    if g is None: return None
    V, Y, o, u, v = g; back = v[0] * up[0] + v[1] * up[1] > 0; V, Y = (V, Y) if back else (V[:, ::-1], Y[:, ::-1]); b, c, y = paint(V, Y, o, np.arange(-.6, .601, .025) if cw is None else np.arange(cw[1] - .1, cw[1] + .101, .025)); lo = -FAR + 1 if cw is None else cw[0] + .45      # (the crosswalk's own line is not it)
    q = [r for r in runs(c, 9.0 if cw is None else max(9.0, .35 * cw[2])) if r[1] - r[0] <= 1.5 and lo <= (r[0] + r[1]) / 2 <= (FAR if cw is None else cw[0] + 9.0)]
    if cw is not None:                                                                  # (close before the crosswalk the two run together: the limit line is what of that lies further back)
        q += [(r[1] - .9, r[1], r[2]) for r in runs(c, max(9.0, .35 * cw[2])) if r[0] < cw[0] + .2 and (r[0] + r[1]) / 2 < lo and cw[0] + .75 < r[1] < cw[0] + 3.0]
    if not q:
        i = (Tt >= lo) & (Tt <= (4.0 if cw is None else cw[0] + 7.0)); return 'none' if cw is not None and float(np.percentile(np.abs(V[:, i] - np.median(V[:, i])), 80)) < 14 and float(np.median(V)) < 152 else None
    y0 = float(np.median(Y)); C_ = V + np.clip(Y - y0, 0, 60); a = np.arange(len(o))      # (it goes across the lanes, not only one: an arrow's head does not)
    def on(r):
        k = np.clip(np.round(((r[0] + r[1]) / 2 + b * o - Tt[0]) / ST).astype(int), 12, len(Tt) - 13); z = np.maximum(np.maximum(C_[a, k], C_[a, k - 2]), C_[a, k + 2]) - np.maximum(C_[a, k - 11], C_[a, k + 11]); return float((z > .35 * r[2]).mean())
    q = [r for r in q if on(r) >= .55]
    if not q: return None
    if cw is None:                                                                      # (no crosswalk: the clearest, two metres nearer the crossing than the rule has it if there is a choice; far behind that a car's roof or a shadow's edge must not pass for it)
        r = max(q, key=lambda r: r[2] - 1.3 * abs((r[0] + r[1]) / 2 + 2.0))
        if (r[0] + r[1]) / 2 > 3.0 and r[2] < 20: return None
    else: top = max(r[2] for r in q); r = min((r for r in q if r[2] >= .55 * top), key=lambda r: r[0])
    return dict(back=round((r[0] + r[1]) / 2, 2), slant=round(b, 3), clear=round(r[2], 1))


def read(dump, world):
    import collections
    import lines as LN
    near = LN.beside_drives(world); D = json.load(open(dump)); C = collections.Counter(); cross, stops, seen = [], [], []; mid = lambda P: ((P[0][0] + P[-1][0]) / 2, (P[0][1] + P[-1][1]) / 2)
    EYE = json.load(open(os.path.join(HERE, 'cross_seen.json')))['rows'] if os.path.exists(os.path.join(HERE, 'cross_seen.json')) else []; eye = {}
    for e in EYE:                                                                       # (each to the crosswalk the rule lays nearest the place it was read at)
        c = min(((math.dist(mid(c_['line']), e['at']), k) for k, c_ in enumerate(D['cross']) if k not in eye), default=None)
        if c and c[0] < 6.0: eye[c[1]] = e
        else: C['crosswalks read by eye, none laid there'] += 1
    for ci, c in enumerate(D['cross']):
        P = c['line']; n = math.dist(P[0], P[-1]) if len(P) > 1 else 0
        if ci in eye:
            e = eye[ci]; m = mid(P); C['crosswalks read by eye: ' + e['way']] += 1
            if e['way'] == 'rule': seen.append((P, dict(way='lines' if c['style'] == 'lines' else 'bars', wide=3.0, clear=0.0, blind=True), ci)); continue
            seen.append((e.get('line', P), dict(way=e['way'], wide=e.get('wide', 3.0), clear=99.0), ci))
            cross.append(dict(at=[round(x, 1) for x in m], way='none') if e['way'] == 'none' else dict(at=[round(x, 1) for x in m], way=e['way'], line=e['line'], wide=e['wide'], yellow=e['yellow'], clear=99.0)); continue
        if n < 5 or not near(*mid(P)) or c.get('row') == 'none': continue
        q = crosswalk(P); C['crosswalks: ' + ('not to be told' if q is None else q['way'])] += 1; m = mid(P); u = ((P[-1][0] - P[0][0]) / n, (P[-1][1] - P[0][1]) / n); v = (-u[1], u[0]); e = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; e = e - e[-1] / 2
        new = P if q is None else [[round(p[k] + v[k] * (q['t'] + q['slant'] * float(o)), 2) for k in (0, 1)] for p, o in zip(P, e)]; seen.append((new, q or dict(way='lines' if c['style'] == 'lines' else 'bars', wide=3.0, clear=0.0, blind=True), ci))      # (where it is not to be told: the bake's own, so that the limit line lies along it)
        if q is None: continue
        cross.append(dict(at=[round(x, 1) for x in m], way='none') if q['way'] == 'none' else dict(at=[round(x, 1) for x in m], way=q['way'], line=new, wide=q['wide'], yellow=q['yellow'], clear=q['clear']))
    for l in D['stops']:
        p0, p1 = l['at']; m = mid(l['at']); n = math.dist(p0, p1); up = l['back']
        if n < 2.2 or not near(*m): continue
        e = next((eye[k]['stop'] for k in l['xk'] if k in eye and eye[k].get('stop') and abs((mid(eye[k]['stop'])[0] - m[0]) * up[1] - (mid(eye[k]['stop'])[1] - m[1]) * up[0]) < n / 2 + 1.0), None)
        if e: stops.append(dict(at=[round(x, 1) for x in m], name=l['name'], ctl=l['ctl'], line=e, clear=99.0)); C['limit lines read by eye'] += 1; continue
        cw = None
        def reach(p, L_):                                                               # (how far back along the lanes from p a crosswalk's middle line lies)
            best = None
            for k, (a, b) in enumerate(zip(L_, L_[1:])):
                w = (b[0] - a[0], b[1] - a[1]); den = up[0] * w[1] - up[1] * w[0]; ln = math.hypot(*w)
                if abs(den) < .35 * ln: continue
                t = ((a[0] - p[0]) * w[1] - (a[1] - p[1]) * w[0]) / den; f = ((a[0] - p[0]) * up[1] - (a[1] - p[1]) * up[0]) / den; lo, hi = (-3.0 / ln if k == 0 else 0.0), (1 + 3.0 / ln if k == len(L_) - 2 else 1.0)
                if lo <= f <= hi and abs(t) < 34 and (best is None or abs(t) < abs(best[0])): best = (t, abs(den) / ln)
            return best
        for L_, q, ci in seen:                                                          # (the crosswalk it stands before: one across the same arm of the crossing, however askew)
            if ci not in l['xk']: continue
            b0, b1 = reach(p0, L_), reach(p1, L_)
            if b0 is None or b1 is None: continue
            if q['way'] == 'none': continue
            back = (b0[0] + q['wide'] / 2 / b0[1] + b1[0] + q['wide'] / 2 / b1[1]) / 2
            if abs(back) < 23 and (cw is None or abs(back) < abs(cw[0])): cw = (back, (b1[0] - b0[0]) / n, q['clear'], q['way'], q.get('blind', False))
        if cw is None and (l['xw'] or l.get('synth')): C['limit lines: no crosswalk found that lies before them'] += 1; continue
        q = None if cw and cw[4] else limit(p0, p1, up, cw); C['limit lines' + (', a crosswalk behind them' if cw else ', no crosswalk') + ': ' + ('not to be told' if q is None else 'none' if q == 'none' else 'found')] += 1
        if q is None and not cw: continue
        r = dict(at=[round(x, 1) for x in m], name=l['name'], ctl=l['ctl'])
        if cw: b = [cw[0] + cw[1] * w for w in (-n / 2, n / 2)]; r['edge'] = [[round(p[k] + up[k] * z, 2) for k in (0, 1)] for p, z in ((p0, b[0]), (p1, b[1]))]      # (the crosswalk's near edge on these lanes)
        if cw: r['before'] = cw[3]
        if q is None: r['untold'] = True
        elif q != 'none': b = [q['back'] + q['slant'] * w for w in (-n / 2, n / 2)]; r['line'] = [[round(p[k] + up[k] * z, 2) for k in (0, 1)] for p, z in ((p0, b[0]), (p1, b[1]))]; r['clear'] = q['clear']
        stops.append(r)
    return cross, stops, C



def arrows(l):
    """the arrows in a lane to turn from (l: its middle from the limit line back, a point a metre): [metres back, …]; None: cars or shade in it. A light patch 1 to 3.8 m long in the lane's middle, no lighter than paint is: the first one within ten metres, and one 24 to 36 m back;
    what lies between and beyond is the word that goes with them, too small in the picture to be read. Where none is by the line, the first further back and one beyond it"""
    P = l['p']; s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])] if len(P) > 12 else [0]
    if s[-1] < 12: return None
    t = np.arange(0, s[-1], .1); X, Z = np.interp(t, s, [p[0] for p in P]), np.interp(t, s, [p[1] for p in P]); dx, dz = np.gradient(X), np.gradient(Z); h = np.hypot(dx, dz) + 1e-9; o = np.arange(-2.6, 2.61, .2)
    V = L.sample(X[:, None] - dz[:, None] / h[:, None] * o, Z[:, None] + dx[:, None] / h[:, None] * o).mean(2); best = None
    if not np.isfinite(V).all(): return None
    for c in range(5, len(o) - 5, 2):                                                  # (the lane may lie up to 1.6 m aside of the bake's)
        m = V[:, c - 5:c + 6].mean(1); d = m - np.array([np.median(m[max(0, k - 60):k + 61]) for k in range(len(m))]); out, k = [], 0
        while k < len(d):
            if d[k] < 9: k += 1; continue
            j = k
            while j + 1 < len(d) and d[j + 1] >= 6: j += 1
            a, n, g = float(t[k] + t[j]) / 2, float(t[j] - t[k]), float(np.percentile(d[k:j + 1], 80)); k = j + 1
            if 1.0 <= n <= 3.8 and 10 <= g <= 45 and 1.8 <= a <= 46: out.append((round(a, 1), g))
        out = out[:1] + [b for b in out[1:] if 24 <= b[0] <= 36][:1] if out and out[0][0] <= 10 else out[:1] + [b for b in out[1:] if b[0] > out[0][0] + 14][:1]      # (none by the line: the first further back)
        near = (t < 11) | (t > 23) & (t < 37); v = sum(g for _, g in out) + 4 * len(out) - 6 * abs(o[c])
        if best is None or v > best[0]: best = (v, [a for a, _ in out], float((d[near] < -14).mean()))
    return best[1] if len(best[1]) == 2 or best[2] < .06 else None


def lanes_read(dump, world):
    import collections
    import lines as LN
    near = LN.beside_drives(world); C = collections.Counter(); out = []
    for l in json.load(open(dump))['lanes']:
        if not l['p'] or not near(*l['p'][0]): continue
        a = arrows(l); C['lanes to turn from: ' + ('not to be told' if a is None else '%d arrows' % len(a))] += 1
        if a is not None: out.append(dict(at=l['p'][0], arrows=a))
    return out, C


if __name__ == '__main__':
    if sys.argv[1] == 'arrows':                                                        # (python3 stops.py arrows <a second dump, with cross_read.json laid> <world>: the lanes end at the limit lines read by the first)
        J = json.load(open(FILE)); J['lanes'], C = lanes_read(sys.argv[2], sys.argv[3])
    else:
        J = {'note': "the crosswalks and limit lines beside his drives as they are painted, read by stops.py off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain), metres of the South Bay world. cross: at: the middle of the one the rule lays; way: bars, lines, or none painted there; line: its middle line, kerb to kerb; wide: outer edge to outer edge; "
                     'stops: at: the middle of the one the rule lays; line: the two ends of the one seen, or no `line`: none is painted; edge: the near edge of the crosswalk behind it, on those lanes; before: what that is, bars or lines; untold: whether a limit line is there is not to be seen. '
                     "lanes: the lanes to turn from: at: the lane's middle at its limit line; arrows: how far behind it each arrow is, m"}
        J['cross'], J['stops'], C = read(sys.argv[2], sys.argv[3])
    json.dump(J, open(FILE, 'w'), separators=(',', ':'))
    for k, v in sorted(C.items()): print(' %s: %d' % (k, v))
