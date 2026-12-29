#!/usr/bin/env python3
"""Which of two pieces of paving lies on top, where two of one height lie over one another in two tones (tones.py): the card cannot tell them apart and the picture flickers. After tones.py, the very last thing done to the tiles:
     python3 levels.py ../world
   · a crossing's outline lies on the streets' strips (engine/world/tilework.js `Y`); crossings that lie over one another are one piece of paving and take one tone, by their size
   · of the streets' strips, the service ways and the car parks each piece that lies open over another of its kind in another tone goes a level (3.5 mm) lower: `tn.lk`, `lr`, `la`, a digit a piece
   What is covered by a piece of a higher kind does not count. What still fights when the levels run out takes the other's tone (and is counted)."""
import collections, heapq, json, math, os, sys
from shapely import make_valid
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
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


def main(world):
    TT, P, G = {}, [], []
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        t = json.load(open(os.path.join(world, 'tiles', f))); TT[f] = t; ox, oz = t['i'] * T, t['j'] * T; tn = t.get('tn') or {}
        for c in ('lk', 'lr', 'la'): tn.pop(c, None)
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
    size = {}
    for f, t in TT.items():
        for c in ('lk', 'lr', 'la'):
            if c in (t.get('tn') or {}): t['tn'][c] = ''.join(map(str, t['tn'][c]))
        p = os.path.join(world, 'tiles', f); head = ('v', 'i', 'j', 'g'); body = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[(t['i'], t['j'])] = len(body)      # (as world.py writes it)
        if body != open(p).read(): open(p, 'w').write(body)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(dict(n))


if __name__ == '__main__': main(sys.argv[1])
