#!/usr/bin/env python3
"""Which of two pieces of paving lies on top, where two of one height lie over one another in two tones (tones.py): the card cannot tell them apart and the picture flickers. After tones.py, the very last thing done to the tiles:
     python3 levels.py ../world
   · a crossing's outline lies on the streets' strips (engine/world/tilework.js `Y`); crossings that lie over one another are one piece of paving and take one tone, by their size
   · of the streets' strips, the service ways and the car parks each piece that lies open over another of its kind in another tone goes a level (3.5 mm) lower: `tn.lk`, `lr`, `la`, a digit a piece
   · of the freeways' and ramps' decks that lie over one another at one height (two ramps that run together, a ramp along its freeway) one goes a level lower too: `tn.lf`; the freeway stays, then the deck of more lanes
   What is covered by a piece of a higher kind does not count. What still fights when the levels run out takes the other's tone (and is counted)."""
import collections, heapq, json, math, os, sys
from shapely import make_valid
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
STEPS = (0.0035, 0.0065)                                                    # (m a level: on the ground, and for a deck more than 0.3 m up — tilework.js STEP, STEP_UP)
T, LEAST = 500, 0.05                                                       # (m²: what is smaller does not show)
RANK = {'a': 0, 'a1': 1, 'a32': 2, 'r': 3, 'k': 4, 'o': 5, 'a16': 6, 'k1': 7, 'o1': 8}      # (what lies over what: tilework.js `Y`)
MOST = {'k': 3, 'k1': 2, 'r': 3, 'a': 2, 'a32': 1}


def pieces(t):
    """→ (its kind, its list, index, outline in metres of the tile) of all that is paved in a tile"""
    for q, o in enumerate(t.get('k', [])):
        if o[0] > 1: continue
        x = z = 0; A = []; B = []
        for i in range(1, len(o) - 3, 4):
            x += o[i]; z += o[i + 1]; A.append((x / 100, z / 100)); B.append(((x + o[i + 2]) / 100, (z + o[i + 3]) / 100))
        yield 'k1' if o[0] else 'k', 'k', q, A + B[::-1]
    for q, o in enumerate(t.get('o', [])): yield 'o1' if o[0] == 1 else 'o', 'o', q, [(o[i] / 10, o[i + 1] / 10) for i in range(1, len(o) - 1, 2)]
    for q, o in enumerate(t.get('a', [])): yield 'a16' if o[0] & 16 else 'a32' if o[0] & 32 else 'a1' if o[0] == 1 else 'a', 'a', q, [(o[i] / 10, o[i + 1] / 10) for i in range(1, len(o) - 1, 2)]
    for q, o in enumerate(t.get('r', [])):
        L = [(o[i] / 10, o[i + 1] / 10) for i in range(2, len(o) - 1, 2)]; w = o[0] / 10; A = []; B = []
        for i, p in enumerate(L):
            a, b = L[max(0, i - 1)], L[min(len(L) - 1, i + 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1; A.append((p[0] - dz / l * w, p[1] + dx / l * w)); B.append((p[0] + dz / l * w, p[1] - dx / l * w))
        yield 'k' if o[1] == 0 else 'r', 'r', q, A + B[::-1]


def deck_levels(TT, n):
    """The decks (decks.py: as the page draws them) at one point a square metre: where the two highest of two decks, not of one look, come within 2.8 mm of one another the picture flickers. Their heights are kept to the
    centimetre, so of two that run side by side now one, now the other lies a few millimetres higher: each deck takes the level that leaves the least of that, in turn, the freeways first, and once more"""
    import numpy as np, decks as DK
    W = {(t['i'], t['j']): t for t in TT.values()}; ids, X, Y_, D = {}, [], [], []
    for tag, a, b, c in DK.surfaces(W):
        if tag[0] != 'deck': continue
        q = ids.setdefault((tag[3], tag[4], tag[5]), len(ids)); x0, x1, z0, z1 = min(a[0], b[0], c[0]), max(a[0], b[0], c[0]), min(a[2], b[2], c[2]), max(a[2], b[2], c[2])
        gx, gz = np.meshgrid(np.arange(math.ceil(x0 - 0.5291), math.floor(x1 - 0.5291) + 1), np.arange(math.ceil(z0 - 0.4637), math.floor(z1 - 0.4637) + 1)); gx, gz = gx.ravel(), gz.ravel()
        d = (b[0] - a[0]) * (c[2] - a[2]) - (c[0] - a[0]) * (b[2] - a[2])
        if not len(gx) or abs(d) < 1e-6: continue
        px, pz = gx + 0.5291 - a[0], gz + 0.4637 - a[2]; u = (px * (c[2] - a[2]) - (c[0] - a[0]) * pz) / d; v = ((b[0] - a[0]) * pz - px * (b[2] - a[2])) / d; ok = (u >= 0) & (v >= 0) & (u + v <= 1)
        X.append((gx[ok] + 20000).astype(np.int64) * 100000 + (gz[ok] + 20000)); Y_.append(a[1] + u[ok] * (b[1] - a[1]) + v[ok] * (c[1] - a[1])); D.append(np.full(int(ok.sum()), q))
    X, Y_, D = map(np.concatenate, (X, Y_, D)); o = np.lexsort((-Y_, X)); X, Y_, D = X[o], Y_[o], D[o]; first = np.r_[True, X[1:] != X[:-1]]; pair = collections.defaultdict(list)
    key = {q: k for k, q in ids.items()}; F = lambda q: W[key[q][:2]]['f'][key[q][2]] if key[q][2] >= 0 else None
    look = lambda q: (F(q)[1] & 2, tuple(((W[key[q][:2]].get('tn') or {}).get('f') or [0] * 999)[3 * key[q][2]:3 * key[q][2] + 3])) if F(q) else ('gore', q)
    for i in np.nonzero(first)[0]:                                          # (from the top: each with every other deck less than 3 cm under it)
        k = i + 1
        while k < len(X) and X[k] == X[i] and Y_[i] - Y_[k] < 0.03:
            if D[k] != D[i]: pair[(int(D[i]), int(D[k]))].append((Y_[i] - Y_[k], Y_[i])); pair[(int(D[k]), int(D[i]))].append((Y_[k] - Y_[i], Y_[i]))
            k += 1
    near = collections.defaultdict(list)
    for (p, q), v in pair.items():
        if look(p) != look(q): v = np.array(v); near[p].append((q, v[:, 0], np.where(v[:, 1] > 0.3, STEPS[1], STEPS[0])))
    lev = {}; fight = lambda p, l: sum(int((np.abs(d - (l - lev[q]) * s) < 0.0028).sum()) for q, d, s in near[p] if q in lev)
    for p in near:
        if not F(p): lev[p] = 0                                             # (a gore's own paving, a centimetre under its decks, stays)
    order = sorted((p for p in near if F(p)), key=lambda p: (F(p)[0], -F(p)[4], -sum(len(d) for _, d, _ in near[p]))); was = None
    for turn in range(4):
        for p in order: lev[p] = min(range(4), key=lambda l: (fight(p, l), l))
        if lev == was: break
        was = dict(lev)
    for p in order:
        if lev[p]: t = W[key[p][:2]]; t.setdefault('tn', {}).setdefault('lf', [0] * len(t['f']))[key[p][2]] = lev[p]; n['decks at level %d' % lev[p]] += 1
    # what the levels leave still fighting, of one paving and all but one tone: one tone, the bigger deck's
    big = np.bincount(D, minlength=len(ids)); left = sorted(((int((np.abs(d - (lev[p] - lev[q]) * s) < 0.0028).sum()), p, q) for p in order for q, d, s in near[p] if q in lev and F(q) and big[p] <= big[q] and p != q), reverse=True); done = set()
    for c, p, q in left:
        A, B = look(p), look(q)
        if c < 2 or p in done or A[0] != B[0] or A == B or abs(A[1][0] - B[1][0]) > 8: continue
        t, k = W[key[p][:2]], key[p][2]; t['tn']['f'][3 * k:3 * k + 3] = list(B[1]); done |= {p, q}; n['decks of one tone with the one they lie on'] += 1
    n['decks: square metres still within 2.8 mm'] = sum(int((np.abs(d - (lev[p] - lev[q]) * s) < 0.0028).sum()) for p in order for q, d, s in near[p] if q in lev and look(p) != look(q)) // 2


def main(world):
    TT, P, G = {}, [], []
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        t = json.load(open(os.path.join(world, 'tiles', f))); TT[f] = t; ox, oz = t['i'] * T, t['j'] * T; tn = t.get('tn') or {}
        for c in ('lk', 'lr', 'la', 'lf'): tn.pop(c, None)
        for kind, li, q, O in pieces(t):
            o = t[li][q]; col = ('colour', li, o[1] if li == 'r' else o[0] & 15) if (li == 'r' and o[1] > 2) or (li == 'a' and o[0] & 15) else (tn.get(li) or {q: 0})[q] if q < len(tn.get(li) or [0] * (q + 1)) else 0
            try: g = Polygon([(x + ox, z + oz) for x, z in O]); g = g if g.is_valid else make_valid(g)
            except Exception: continue
            if g.area > LEAST: P.append([kind, li, f, q, col]); G.append(g)
    tr, n = STRtree(G), collections.Counter()

    def open_(i, j):
        """how much of i's overlap with j lies open: under nothing of a higher kind"""
        I = G[i].intersection(G[j])
        if I.area < LEAST: return 0.0
        r = RANK[P[i][0]]; over = [G[q] for q in tr.query(I) if RANK[P[q][0]] > r]
        return I.difference(unary_union(over)).area if over else I.area
    near = collections.defaultdict(dict)
    for i in range(len(P)):
        for j in tr.query(G[i]):
            if j > i and P[i][0] == P[j][0]:
                s = open_(i, int(j))
                if s >= LEAST: near[i][int(j)] = near[int(j)][i] = s
    # crossings over one another: one tone
    for i in [i for i in near if P[i][0] in ('o', 'o1')]:
        if P[i][4] is None or len(P[i]) > 5: continue
        S, todo = {i}, [i]
        while todo:
            for j in near[todo.pop()]:
                if j not in S: S.add(j); todo.append(j)
        w = {j: G[j].area for j in S if P[j][4]}; v = round(sum(P[j][4] * a for j, a in w.items()) / sum(w.values())) if w else 0
        for j in S:
            n['crossings of one tone with their neighbour'] += P[j][4] != v; P[j][4] = v; P[j].append(1)
    # the others: levels
    for kind, most in MOST.items():
        I = [i for i in range(len(P)) if P[i][0] == kind]; E = {i: {j for j in near[i] if P[j][4] != P[i][4]} for i in I if near.get(i)}; E = {i: s for i, s in E.items() if s}
        lev, taken = {}, collections.defaultdict(set); H = [(0, -len(s), i) for i, s in E.items()]; heapq.heapify(H)
        while H:
            s_, _, i = heapq.heappop(H)
            if i in lev or -s_ != len(taken[i]): continue
            l = next(l for l in range(99) if l not in taken[i])
            if l > most:                                                     # no level left: the tone of the one it lies over most
                j = max(E[i], key=lambda j: near[i][j]); P[i][4] = P[j][4]; n['%s: no level left, the tone of the other' % kind] += 1; l = lev.get(j, 0)
            lev[i] = l
            for j in E[i]:
                if j not in lev and l not in taken[j]: taken[j].add(l); heapq.heappush(H, (-len(taken[j]), -len(E[j]), j))
        c = collections.Counter(lev.values()); order = {l: k for k, (l, _) in enumerate(c.most_common())}; n.update({'%s at level %d' % (kind, order[l]): v for l, v in c.items() if order[l]})
        for i, l in lev.items(): P[i].append(order[l]) if len(P[i]) == 5 else None
        for i, l in lev.items(): P[i][-1] = order[l]
        for i in lev:
            t = TT[P[i][2]]; li, q = P[i][1], P[i][3]
            if P[i][-1]: t.setdefault('tn', {}).setdefault('l' + li, [0] * len(t[li]))[q] = P[i][-1]
    for p in P:
        t = TT[p[2]]; L = (t.get('tn') or {}).get(p[1])
        if L and isinstance(p[4], int) and L[p[3]] != p[4]: L[p[3]] = p[4]
    for turn in (0, 1):                                                      # (twice: decks brought to one tone no longer need a level each)
        for t in TT.values(): (t.get('tn') or {}).pop('lf', None)
        m = collections.Counter(); deck_levels(TT, m)
    n.update(m); size = {}
    for f, t in TT.items():
        for c in ('lk', 'lr', 'la', 'lf'):
            if c in (t.get('tn') or {}): t['tn'][c] = ''.join(map(str, t['tn'][c]))
        p = os.path.join(world, 'tiles', f); head = ('v', 'i', 'j', 'g'); body = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[(t['i'], t['j'])] = len(body)      # (as world.py writes it)
        if body != open(p).read(): open(p, 'w').write(body)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(dict(n))


if __name__ == '__main__': main(sys.argv[1])
