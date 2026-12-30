#!/usr/bin/env python3
"""The painted lines beside his drives run on. A street is many ways of the map, each measured by itself off the aerial picture (kerbs.py, kerbs_seen.json): where one begins and the other ends its lines stood a hand's breadth to half a metre
beside each other, and within one they swung out and back where the measured offset did. On the road they are straight or bend with it.
   · <world>            into the tiles (`m`), after the bake and before the page is built; any number of times (what is joined and smooth already stays as it is)
   1. what a row of lines_seen.json says: a line that is not there, or lies elsewhere, each with its source
   2. two lines of one colour whose ends meet but for up to 0.9 m to the side are brought together halfway, over 14 m of each. A double line is met by a double line, its left stripe by the left one
   3. each line, with those it runs on in, smoothed over 28 m by a parabola (Savitzky-Golay): a bend of the street stays, a swing of 10 m does not. By 0.45 m at most; by 0.12 m where a raised bed or an island stands beside it
   Not at a crossing (what does not meet does not run on), nor on the decks, whose lines are the freeways' (xsec.py), nor further than REACH from a drive's line on the ground
   4. a freeway is many ways of the map too, and on each the broken lines (12 ft in every 48) began anew: two strokes stood nose to tail at every joint, or none for 20 m. Each deck now counts its metres on from the deck
      it runs on from (a tile's `f`, its sixth number), and so do the joints of its concrete. Its edge meets the other's there too (`decks_run_on`).
   5. a short yellow line laid over a longer one is taken away (`twice`).   · <world> decks: 4 alone"""
import collections, json, math, os, sys
import numpy as np
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))
REACH, SIDE, ALONG, EASE, HALF, MOST, BESIDE = 32.0, 0.9, 1.6, 14.0, 14, 0.45, 0.12
YELLOW, WHITE = (0, 4, 6), (1, 2, 5)
colour = lambda k: 0 if k in YELLOW else 1

def tiles_of(world): return {(t['i'], t['j']): t for t in (json.load(open(os.path.join(world, 'tiles', f))) for f in sorted(os.listdir(os.path.join(world, 'tiles'))))}
def beside_drives(world):
    near = set(); C = 8.0; r = int(REACH // C) + 1
    for f in os.listdir(os.path.join(world, 'routes')):
        q = json.load(open(os.path.join(world, 'routes', f))); p, y = q['pts'], q.get('y')
        for i in range(0, len(p) // 2, 12):
            if y and y[i] > 1000: continue
            a, b = int(p[2 * i] / 1000 // C), int(p[2 * i + 1] / 1000 // C)
            if (a, b, 0) in near: continue
            near.add((a, b, 0)); near.update((a + u, b + v) for u in range(-r, r + 1) for v in range(-r, r + 1))
    return lambda x, z: (int(x // C), int(z // C)) in near
def raised(tiles):
    """points every half metre along the edges of what is raised between roadways: beds, islands, medians"""
    E = set(); put = lambda x, z: E.add((int(x // 0.5), int(z // 0.5)))
    def run(P):
        for (ax, az), (bx, bz) in zip(P, P[1:]):
            n = max(1, int(math.hypot(bx - ax, bz - az) / 0.4))
            for k in range(n + 1): put(ax + (bx - ax) * k / n, az + (bz - az) * k / n)
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T
        for k in t.get('k', []):
            if k[0] not in (6, 7, 8): continue
            x = z = 0; P = []
            for q in range(1, len(k) - 3, 4): x += k[q]; z += k[q + 1]; P.append((ox + x / 100, oz + z / 100))
            run(P)
        for w in t.get('w', []):
            if w[0] not in (6, 7, 8): continue
            x = z = 0; P = []
            for q in range(2 + 2 * w[1], len(w) - 1, 2): x += w[q]; z += w[q + 1]; P.append((ox + x / 100, oz + z / 100))
            run(P + P[:1])
    return lambda x, z: any((int(x // 0.5) + a, int(z // 0.5) + b) in E for a in (-1, 0, 1) for b in (-1, 0, 1))

ROUND = 668591                                                                       # (cm: whole rounds of both the lines' 14.63 m and the concrete's 4.57 m — engine/world/tilework.js)
def decks_run_on(tiles):
    """each deck of a freeway or a ramp counts its metres on from the one it runs on from → how many begin elsewhere now"""
    D = []; ends = collections.defaultdict(list)
    for key, t in sorted(tiles.items()):
        for q, f in enumerate(t.get('f', [])):
            n = (len(f) - 6) // 4
            if f[0] > 1 or n < 2: continue
            P = [(key[0] * T + f[6 + 4 * k] / 10, key[1] * T + f[7 + 4 * k] / 10, f[8 + 4 * k] / 100) for k in range(n)]; L = sum(math.dist(a[:2], b[:2]) for a, b in zip(P, P[1:]))
            way = lambda a, b: (lambda l: ((b[0] - a[0]) / l, (b[1] - a[1]) / l))(math.dist(a[:2], b[:2]) or 1e-9)
            ends[(int(P[-1][0] // 12), int(P[-1][1] // 12))].append(len(D)); D.append(dict(f=f, a=P[0], b=P[-1], L=L, da=way(P[0], P[1]), db=way(P[-2], P[-1]), s=None))
    for i, d in enumerate(D):                                                        # the deck it runs on from: that ends where it begins, the same way, at its height
        x, z, h = d['a']; best = None
        for u in (-1, 0, 1):
            for v in (-1, 0, 1):
                for j in ends.get((int(x // 12) + u, int(z // 12) + v), ()):
                    e = D[j]; dx, dz = x - e['b'][0], z - e['b'][1]; al, ac = dx * e['db'][0] + dz * e['db'][1], abs(dx * e['db'][1] - dz * e['db'][0])
                    if j == i or abs(al) > 2.5 or ac > 9 or abs(h - e['b'][2]) > 0.3 or e['db'][0] * d['da'][0] + e['db'][1] * d['da'][1] < 0.985: continue
                    c = ac + abs(al) + 3 * (e['f'][0] != d['f'][0])
                    if best is None or c < best[0]: best = (c, j, al)
        d['from'] = best and best[1:]
    def start(i):
        way = []
        while D[i]['s'] is None and i not in way: way.append(i); i = D[i]['from'][0] if D[i]['from'] else i
        for k in way[::-1]:
            fr = D[k]['from']; D[k]['s'] = D[k]['f'][5] / 10 if not fr or D[fr[0]]['s'] is None else (D[fr[0]]['s'] + D[fr[0]]['L'] + fr[1]) % (ROUND / 100)
    # … and where one alone runs on into one alone, and its edge stands beside the other's by a hand's breadth and more, the wider is drawn in to it over 25 m
    edge = lambda f, k, side: f[2 if side == 0 else 3] / 10 - (f[9 + 4 * k] >> (8 if side == 0 else 16) & 255) / 10; after = collections.Counter(d['from'][0] for d in D if d['from']); m = 0
    for i, d in enumerate(D):
        fr = d['from']
        if not fr or after[fr[0]] != 1: continue
        e = D[fr[0]]; dx, dz = d['a'][0] - e['b'][0], d['a'][1] - e['b'][1]; o = -dx * e['db'][1] + dz * e['db'][0]           # (how far right of the first one's line the second one's begins)
        if math.hypot(dx, dz) > 0.8 or any(math.dist(q['a'][:2], d['a'][:2]) < 1.5 and abs(q['a'][2] - d['a'][2]) < 0.3 for j, q in enumerate(D) if j != i) or any(math.dist(q['b'][:2], d['a'][:2]) < 1.5 and abs(q['b'][2] - d['a'][2]) < 0.3 for q in D if q is not e): continue
        ke = (len(e['f']) - 6) // 4 - 1
        for side in (0, 1):
            step = edge(e['f'], ke, side) - (edge(d['f'], 0, side) + (-o if side == 0 else o))
            if abs(step) <= 0.12 or abs(step) > 3: continue
            f, back = (e['f'], True) if step > 0 else (d['f'], False); n_ = (len(f) - 6) // 4; at = [0.0]
            for k in range(1, n_): at.append(at[-1] + math.hypot(f[6 + 4 * k] - f[2 + 4 * k], f[7 + 4 * k] - f[3 + 4 * k]) / 10)
            for k in range(n_):
                u = (at[-1] - at[k]) if back else at[k]
                if u >= 25: continue
                sh = 8 if side == 0 else 16; was = f[9 + 4 * k] >> sh & 255; now = min(255, was + int(round(10 * abs(step) * (1 - u / 25)))); f[9 + 4 * k] += (now - was) << sh
            m += 1
    n = 0
    for i, d in enumerate(D):
        start(i); v = int(round(10 * d['s'])); n += v != d['f'][5]; d['f'][5] = v
    return n, m
class Line:
    def __init__(s, key, n, kind, wide, P): s.key, s.n, s.kind, s.wide, s.P, s.moved, s.next = key, n, kind, wide, P, False, [None, None]   # (next[0], next[1]: the line, and its end, that its beginning, its end run on into)
    def end(s, e):                                                                 # → its end's point, the way it leaves by
        P = s.P if e else s.P[::-1]; p = P[-1]; k = len(P) - 2
        while k > 0 and math.dist(P[k], p) < 4.0: k -= 1
        l = math.dist(P[k], p) or 1e-9; return p, ((p[0] - P[k][0]) / l, (p[1] - P[k][1]) / l)

def seen(tiles):
    """the rows of lines_seen.json"""
    f = os.path.join(HERE, 'lines_seen.json'); n = [0, 0]
    if not os.path.exists(f): return n
    for row in json.load(open(f))['rows']:
        for x, z in row.get('gone', ()):
            best = None
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    k = (int(x // T) + a, int(z // T) + b); t = tiles.get(k)
                    for i, l in enumerate(t['m'] if t else ()):
                        for q in range(2, len(l) - 3, 2):
                            ax, az, bx, bz = k[0] * T + l[q] / 100, k[1] * T + l[q + 1] / 100, k[0] * T + l[q + 2] / 100, k[1] * T + l[q + 3] / 100; L = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
                            u = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L)); d = math.hypot(ax + (bx - ax) * u - x, az + (bz - az) * u - z)
                            if d < 0.3 and (best is None or d < best[0]): best = (d, k, i)
            if best: del tiles[best[1]]['m'][best[2]]; n[0] += 1
        for kind, wide, P in row.get('lay', ()):
            k = (int(P[0][0] // T), int(P[0][1] // T)); m = [kind, wide] + [int(round((v - o * T) * 100)) for q in P for v, o in zip(q, k)]
            if k in tiles and m not in tiles[k].get('m', []): tiles[k].setdefault('m', []).append(m); n[1] += 1
    return n

def twice(tiles):
    """5. a short yellow line laid over a longer one that runs the same way (two ways of the map had a hand in it) crosses it at a hair's angle: the short one goes"""
    L, C = [], collections.defaultdict(list); n = 0
    for (i, j), t in tiles.items():
        for k, l in enumerate(t.get('m', [])):
            if l[0] not in YELLOW or l[1] >= 25 or len(l) < 6: continue
            P = [(i * T + l[q] / 100, j * T + l[q + 1] / 100) for q in range(2, len(l) - 1, 2)]; L.append(((i, j), k, P, sum(math.dist(a, b) for a, b in zip(P, P[1:]))))
            for a, b in zip(P, P[1:]):
                for u in range(int(min(a[0], b[0]) // 20), int(max(a[0], b[0]) // 20) + 1):
                    for v in range(int(min(a[1], b[1]) // 20), int(max(a[1], b[1]) // 20) + 1): C[(u, v)].append((len(L) - 1, a, b))
    def off(p, q):
        """how far p lies from line q, by the pieces in its square"""
        d = 9.0
        for k, a, b in C.get((int(p[0] // 20), int(p[1] // 20)), ()):
            if k != q: continue
            ux, uz = b[0] - a[0], b[1] - a[1]; u = max(0, min(1, ((p[0] - a[0]) * ux + (p[1] - a[1]) * uz) / max(1e-9, ux * ux + uz * uz))); d = min(d, math.hypot(p[0] - a[0] - u * ux, p[1] - a[1] - u * uz))
        return d
    gone = collections.defaultdict(set)
    for S in list(C.values()):
        for x, (p, a, b) in enumerate(S):
            for q, c, d in S[x + 1:]:
                if p == q: continue
                ux, uz, vx, vz = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]; e = ux * vz - uz * vx
                if abs(e) < 1e-9: continue
                wx, wz = c[0] - a[0], c[1] - a[1]; f, g = (wx * vz - wz * vx) / e, (wx * uz - wz * ux) / e
                if not (0 <= f <= 1 and 0 <= g <= 1): continue
                s, l = (p, q) if L[p][3] < L[q][3] else (q, p)
                if L[s][3] < 12 and all(off(P, l) < 0.35 for P in L[s][2]): gone[L[s][0]].add(L[s][1])
    for k, G in gone.items(): n += len(G); tiles[k]['m'] = [l for q, l in enumerate(tiles[k]['m']) if q not in G]
    return n
def write(world, tiles, was, kept, A):
    size, n = {}, 0
    for k_, t in tiles.items():
        if kept(t) != was[k_]: s = json.dumps(t, separators=(',', ':')); open(os.path.join(world, 'tiles', '%d_%d.json' % k_), 'w').write(s); size[k_] = len(s); n += 1
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print('lines:', dict(A), n, 'tiles written')

def lay(world, alone=False):
    tiles = tiles_of(world); kept = lambda t: json.dumps([t.get('m'), t.get('f')]); was = {k: kept(t) for k, t in tiles.items()}; A = collections.Counter(); A['decks that count their metres on from the one before'], A['decks drawn in to the edge of the one they join'] = decks_run_on(tiles)
    if alone: return write(world, tiles, was, kept, A)
    A['rows: lines taken away'], A['rows: lines laid'] = seen(tiles); near = beside_drives(world)
    L, own = [], {}
    for key, t in tiles.items():
        ox, oz = key[0] * T, key[1] * T
        for n, l in enumerate(t.get('m', [])):
            if l[0] not in YELLOW + WHITE or l[1] >= 25 or len(l) < 6: continue
            P = [(ox + l[q] / 100, oz + l[q + 1] / 100) for q in range(2, len(l) - 1, 2)]; P = [p for i, p in enumerate(P) if i == 0 or math.dist(p, P[i - 1]) > 0.02]
            if len(P) < 2 or not any(near(*p) for p in (P[0], P[len(P) // 2], P[-1])): continue
            L.append(Line(key, n, l[0], l[1], P))
    A['lines beside a drive'] = len(L)
    G = collections.defaultdict(list)
    for i, s in enumerate(L):
        for e in (0, 1): p, d = s.end(e); G[(int(p[0] // 3), int(p[1] // 3))].append((i, e, p, d))
    def around(p): return [q for a in (-1, 0, 1) for b in (-1, 0, 1) for q in G.get((int(p[0] // 3) + a, int(p[1] // 3) + b), ())]
    def mate(i, e, p, d):                                                          # which stripe of a double line this is, as seen along d: -1 left, 1 right, 0 by itself
        for j, f, q, g in around(p):
            if j == i or colour(L[j].kind) or colour(L[i].kind) or d[0] * g[0] + d[1] * g[1] < 0.97: continue
            u, v = (q[0] - p[0]) * d[0] + (q[1] - p[1]) * d[1], (q[1] - p[1]) * d[0] - (q[0] - p[0]) * d[1]
            if abs(u) < 0.8 and 0.12 < abs(v) < 0.4: return -1 if v > 0 else 1
        return 0
    C = []
    for i, s in enumerate(L):
        for e in (0, 1):
            p, d = s.end(e); m = mate(i, e, p, d)
            for j, f, q, g in around(p):
                if (j, f) <= (i, e) or j == i or colour(L[j].kind) != colour(s.kind) or d[0] * g[0] + d[1] * g[1] > -0.955: continue
                u, v = (q[0] - p[0]) * d[0] + (q[1] - p[1]) * d[1], (q[1] - p[1]) * d[0] - (q[0] - p[0]) * d[1]
                if abs(u) > ALONG or abs(v) > SIDE: continue
                w = mate(j, f, q, g)
                if m and w and m != -w: continue                                   # (looked at the other way round, a left stripe is the right one)
                C.append((abs(v) + 0.3 * abs(u) + (0.25 if bool(m) != bool(w) else 0.0), i, e, j, f, v))
    C.sort(key=lambda c: c[:5])
    for _, i, e, j, f, v in C:
        if L[i].next[e] is None and L[j].next[f] is None: L[i].next[e] = (j, f); L[j].next[f] = (i, e); A['joints'] += 1; A['joints brought together (over 3 cm)'] += abs(v) > 0.03; A['the widest, cm'] = max(A['the widest, cm'], int(round(100 * abs(v))))
    def fine(P):
        s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; n = max(2, int(round(s[-1])) + 1); q = np.unique(np.r_[np.linspace(0, s[-1], n)]); return np.c_[np.interp(q, s, [p[0] for p in P]), np.interp(q, s, [p[1] for p in P])], q
    F = [fine(s.P) for s in L]
    # 2. the joints: each end goes halfway, eased along the line
    M = [np.zeros_like(q[0]) for q in F]
    for i, s in enumerate(L):
        for e in (0, 1):
            if s.next[e] is None: continue
            j, f = s.next[e]; p = F[i][0][-1 if e else 0]; q = F[j][0][-1 if f else 0]; g = (q - p) / 2; d = s.end(e)[1]; g = g - np.array(d) * (g @ np.array(d)) if math.hypot(*(q - p)) > 0 else g
            c = F[i][1]; r = (c[-1] - c) if e else c; w = np.clip(1 - r / min(EASE, max(2.0, c[-1] * 0.6)), 0, 1); w = w * w * (3 - 2 * w); M[i] += g[None] * w[:, None]
    F = [(q[0] + m, q[1]) for q, m in zip(F, M)]
    for i, s in enumerate(L):
        for e in (0, 1):
            if s.next[e] is not None and (s.next[e][0], s.next[e][1]) > (i, e):
                j, f = s.next[e]; a, b = F[i][0], F[j][0]; k, l = (-1 if e else 0), (-1 if f else 0); c = (a[k] + b[l]) / 2
                if math.dist(a[k], b[l]) < 0.4: a[k] = c; b[l] = c
    # 3. what runs on, smoothed together
    done = set(); k = np.arange(-HALF, HALF + 1); V = np.stack([np.ones_like(k, float), k, k * k], 1); W = np.linalg.pinv(V)[0]; stands = raised(tiles)
    for i in range(len(L)):
        if i in done: continue
        a, e, seq, met = i, 0, [], {i}                                             # back to where the run begins
        while L[a].next[e] is not None and L[a].next[e][0] not in met: a, f = L[a].next[e]; e = 1 - f; met.add(a)
        b = a; out = 1 - e
        while True:
            seq.append((b, out)); done.add(b)
            n = L[b].next[out]
            if n is None or n[0] in done: break
            b, out = n[0], 1 - n[1]
        P = np.concatenate([F[q][0] if o else F[q][0][::-1] for q, o in seq]); at = np.concatenate([np.full(len(F[q][0]), h) for h, (q, o) in enumerate(seq)])
        if len(P) < 9: continue
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; keep = np.r_[True, np.diff(s) > 1e-6]; q = np.linspace(0, s[-1], int(round(s[-1])) + 1); R = np.c_[np.interp(q, s[keep], P[keep, 0]), np.interp(q, s[keep], P[keep, 1])]
        h = min(HALF, (len(R) - 1) // 2)
        if h < 4: continue
        w = W if h == HALF else np.linalg.pinv(np.stack([np.ones(2 * h + 1), np.arange(-h, h + 1), np.arange(-h, h + 1) ** 2], 1))[0]
        pad = np.r_[2 * R[0] - R[h:0:-1], R, 2 * R[-1] - R[-2:-h - 2:-1]]; S = np.stack([np.convolve(pad[:, c], w[::-1], 'valid') for c in (0, 1)], 1)
        D = np.c_[np.interp(s, q, S[:, 0]), np.interp(s, q, S[:, 1])] - P; g = np.gradient(R, axis=0); g = np.c_[np.interp(s, q, g[:, 0]), np.interp(s, q, g[:, 1])]; g /= np.maximum(np.hypot(*g.T), 1e-9)[:, None]; D -= g * (D * g).sum(1)[:, None]; far = np.hypot(*D.T);   # (to the side alone)
        most = np.array([BESIDE if stands(*p) else MOST for p in P]); lo = most.copy()
        for r in range(1, 7): lo[r:] = np.minimum(lo[r:], most[:-r] + 0.055 * r); lo[:-r] = np.minimum(lo[:-r], most[r:] + 0.055 * r)   # (no step where the bed begins)
        D *= np.minimum(1.0, lo / np.maximum(far, 1e-9))[:, None]; P2 = P + D
        for hh, (qi, o) in enumerate(seq):
            X = P2[at == hh]; X = X if o else X[::-1]; F[qi] = (X, F[qi][1])
        A['runs smoothed'] += 1; A['the most a line moved, cm'] = max(A['the most a line moved, cm'], int(round(100 * float(np.hypot(*D.T).max()))))
    def slim(P, eps=0.012):
        keep = [0, len(P) - 1]; todo = [(0, len(P) - 1)]
        while todo:
            a, b = todo.pop()
            if b - a < 2: continue
            u = P[b] - P[a]; l = math.hypot(*u) or 1e-9; d = np.abs((P[a + 1:b, 0] - P[a, 0]) * u[1] - (P[a + 1:b, 1] - P[a, 1]) * u[0]) / l; k_ = int(d.argmax())
            if d[k_] > eps: keep.append(a + 1 + k_); todo += [(a, a + 1 + k_), (a + 1 + k_, b)]
        return P[sorted(keep)]
    # the two stripes of a double line go together: each by the mean of what the two would
    O = [fine(s.P)[0] for s in L]; Y = [i for i, s in enumerate(L) if not colour(s.kind)]; pair = collections.defaultdict(list)
    for i in Y:
        for k_, p in enumerate(O[i]): pair[(int(p[0] // 0.5), int(p[1] // 0.5))].append((i, k_))
    D = {i: F[i][0] - O[i] for i in Y}
    for i in Y:
        E = D[i].copy()
        for k_, p in enumerate(O[i]):
            best = None
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    for j, h in pair.get((int(p[0] // 0.5) + a, int(p[1] // 0.5) + b), ()):
                        if j == i: continue
                        d = math.dist(p, O[j][h])
                        if d < 0.62 and (best is None or d < best[0]): best = (d, j, h)
            if best and abs((O[best[1]][best[2]] - p) @ np.array(L[i].end(1)[1])) < 0.56: E[k_] = (D[i][k_] + D[best[1]][best[2]]) / 2
        F[i] = (O[i] + E, F[i][1])
    for i, s in enumerate(L):
        o0 = fine(s.P)[0]; mv = np.hypot(*(F[i][0] - o0).T).max()
        if mv < 0.03: continue
        A['lines moved'] += 1; A['m of lines moved by over 10 cm'] += int((np.hypot(*(F[i][0] - o0).T) > 0.1).sum()); Q = slim(F[i][0]); ox, oz = s.key[0] * T, s.key[1] * T
        tiles[s.key]['m'][s.n] = [s.kind, s.wide] + [int(round(v)) for x, z in Q for v in ((x - ox) * 100, (z - oz) * 100)]
    A['short lines laid over a longer one, taken away'] = twice(tiles)
    write(world, tiles, was, kept, A)

if __name__ == '__main__': lay(sys.argv[1], 'decks' in sys.argv[2:])
