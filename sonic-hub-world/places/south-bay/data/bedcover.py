#!/usr/bin/env python3
"""What the raised beds between a divided street's roadways are covered with, read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 2022). A bed was one colour from end to end. On Hawthorne Boulevard south of 182nd Street it
is a kerb's breadth of pale concrete, panels of terracotta-coloured paving at the one side and the other in turn, low planting between them, and bare concrete where a lane to turn left narrows it; north of there dry grass under trees.
   · read <world>       after a bake, in the folder that keeps the pictures (canopy.py: c_<i>_<j>.jpg near infrared, red, green; one folder up kerbs.py's n_<i>_<j>.jpg red, green, blue): bedcover_seen.json.gz. Four points a metre, smoothed over 0.5 m:
                        planting where the near infrared outweighs the red or the ground is dark, else terracotta where red outweighs green by a twelfth, else concrete where it is pale, else earth. What a tree, its shade or a car covers is taken for
                        what lies nearest beside it; a strip of asphalt at the edge is the kerb (it was read half a metre aside). Only within REACH of a route's line
   · <world>            into the tiles (`bd`: [what, its first point, the steps to the others, cm]), any number of times. What: 0 concrete, 1 terracotta, 2 earth, 3 grass, 4-7 planting: dark green, yellow-green, grey-green, rust (engine/world/tilework.js)"""
import collections, gzip, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REACH, PX, PAD, OUT = 30.0, 4, 3.0, 'bedcover_seen.json.gz'
PANELS = (3700.0, 4000.0, 6340.0, 9060.0)                                        # (where the beds have panels of terracotta: Hawthorne Boulevard in Torrance; elsewhere what is so coloured is dry grass)
LEAST = {0: 1.5, 1: 2.0, 2: 3.0, 3: 6.0, 4: 1.2, 5: 1.2, 6: 1.2, 7: 1.2}          # m²

def outlines(t):
    """a tile's raised beds as they are drawn: (kind, outline in metres of the tile)"""
    for v in t.get('k', []):
        if v[0] not in (6, 7, 8): continue
        m = (len(v) - 1) // 4; x = z = 0; A, B = [], []
        for q in range(m): x += v[1 + 4 * q]; z += v[2 + 4 * q]; A.append((x / 100, z / 100)); B.append(((x + v[3 + 4 * q]) / 100, (z + v[4 + 4 * q]) / 100))
        for q in range(m - 1): yield v[0], [A[q], B[q], B[q + 1], A[q + 1]]
    for v in t.get('w', []):
        if v[0] not in (6, 7, 8): continue
        at = 2 + 2 * v[1]; x = z = 0; P = []
        for q in range(at, len(v) - 1, 2): x += v[q]; z += v[q + 1]; P.append((x / 100, z / 100))
        if len(P) > 2: yield v[0], P

def read(world):
    import cv2, numpy as np, canopy as CN, kerbs as K
    from cover import nearest
    far = CN.near(world, REACH); out, A = [], collections.Counter(); here = os.getcwd()
    have = {}
    def tile(a, b):
        if (a, b) not in have:
            p = os.path.join(world, 'tiles', '%d_%d.json' % (a, b)); t = json.load(open(p)) if os.path.exists(p) else {}; have[(a, b)] = {k: t[k] for k in ('k', 'w') if k in t}; have[(a, b)]['trees'] = [(p[1] / 10, p[2] / 10, p[4] / 10) for p in t.get('p', []) if p[0] == 0 and p[3] != 12]
        return have[(a, b)]
    for i, j in sorted(CN.squares(world)):
        f = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if not os.path.exists(f) or not os.path.exists('c_%d_%d.jpg' % (i, j)): continue
        n = int((T + 2 * PAD) * PX); M = np.zeros((n, n), np.uint8); all_ = [(a, b, tile(i + a, j + b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]     # (a bed is written in the square its middle lies in: its neighbours' beds reach over the edge)
        for a, b, t in all_:
            for kd, P in outlines(t): cv2.fillPoly(M, [np.array([[int((x + a * T + PAD) * PX * 16), int((z + b * T + PAD) * PX * 16)] for x, z in P], np.int32)], 1, shift=4)
        for a, b, t in all_:
            for v in t.get('w', []):                                               # (an island somebody looked at and called paved keeps its bricks)
                if v[0] != 16: continue
                at = 2 + 2 * v[1]; x = z = 0; P = []
                for q in range(at, len(v) - 1, 2): x += v[q]; z += v[q + 1]; P.append([int((x / 100 + a * T + PAD) * PX), int((z / 100 + b * T + PAD) * PX)])
                cv2.fillPoly(M, [np.array(P, np.int32)], 0); cv2.polylines(M, [np.array(P, np.int32)], True, 0, PX)
        hid = np.zeros((n, n), np.uint8)                                          # (under a tree's crown, and where its shade fell that morning: to the west and a little north, as the lamps' own shadows lie)
        for a, b, t in all_:
            for x, z, h in t['trees']:
                r = min(7.0, .45 * h)
                for q in (0.0, .3, .5, .7, .9): cv2.circle(hid, (int((x + a * T - .77 * h * q + PAD) * PX), int((z + b * T - .41 * h * q + PAD) * PX)), int((r + .4) * PX), 1, -1)
        if M.sum() < 40 * PX * PX: continue
        nc, L, st, _ = cv2.connectedComponentsWithStats(M, connectivity=8); N_, R_, G_, _, pad = CN.bands(i, j, 12.0); nd_ = cv2.GaussianBlur((N_ - R_) / (N_ + R_ + 1), (0, 0), .5 * CN.PX)
        for c in range(1, nc):
            x0, y0, w, h, ar = st[c]
            if ar < 12 * PX * PX: continue
            X, Z = np.meshgrid(i * T - PAD + (np.arange(x0 - 6, x0 + w + 6) + .5) / PX, j * T - PAD + (np.arange(y0 - 6, y0 + h + 6) + .5) / PX); m = np.pad(L[y0:y0 + h, x0:x0 + w] == c, 6)
            cx, cz = X[m].mean(), Z[m].mean()
            if not any((int(x // 5), int(z // 5)) in far for x, z in zip(X[m][::200], Z[m][::200])): A['beds far from any drive'] += 1; continue
            C = np.zeros((*m.shape, 3), np.float32); C[m] = 0; os.chdir('..'); near = cv2.dilate(m.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; C[near] = np.nan_to_num(K.sample(X[near], Z[near])); os.chdir(here)
            wt = cv2.GaussianBlur(near.astype(np.float32), (0, 0), .4 * PX) + 1e-6; S = np.stack([cv2.GaussianBlur(C[..., q], (0, 0), .4 * PX) / wt for q in range(3)], -1); R, G, B = S[..., 0], S[..., 1], S[..., 2]; V = S.mean(-1)
            u = np.clip(((X - i * T + pad) * CN.PX).astype(int), 0, nd_.shape[1] - 1); v = np.clip(((Z - j * T + pad) * CN.PX).astype(int), 0, nd_.shape[0] - 1); nd = nd_[v, u]
            edge = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) / PX; F = np.zeros(m.shape, np.uint8)            # (0 not known; + 1 what it is)
            road = (R - B < 14) & (V > 78) & (V < 150) & (nd < .06); shade = V < 82; tree = (nd > .1) & (V < 104) | cv2.dilate(((V < 90) & (R - B < 11) | (np.pad(hid[y0:y0 + h, x0:x0 + w], 6) > 0)).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * 5 + 1,) * 2)) > 0
            F[(V >= 150)] = 1; F[(V >= 138) & (R / (G + 1) > 1.075)] = 2 if PANELS[0] < cx < PANELS[1] and PANELS[2] < cz < PANELS[3] else 3; F[(V < 150) & (F == 0)] = 3; F[(nd > .1) & (V > 112) & (R - B < 40) & (F == 3)] = 4; g = (nd > .035) & (V < 158) | (V < 124); F[g] = 5
            F[g & (R - B > 38) & (V > 105)] = 6; F[g & (np.abs(R - G) < 6) & (R - B < 24)] = 7; F[g & (R - G > 9) & (V < 120)] = 8
            F[road & (edge < 1.3)] = 1; F[(road & (edge >= 1.3)) | shade | tree] = 0; F[~m] = 0
            known = F > 0
            if known.sum() < .15 * m.sum(): A['beds under trees or cars, left as they were'] += 1; continue
            if not (PANELS[0] < cx < PANELS[1] and PANELS[2] < cz < PANELS[3]):    # (dry grass under trees: what looks planted right beside a crown or its shade is their rim)
                nq, LQ = cv2.connectedComponents((F >= 5).astype(np.uint8)); rim = cv2.dilate((m & ~known).astype(np.uint8), np.ones((2 * 3 + 1,) * 2, np.uint8)) > 0; touch = np.unique(LQ[rim & (LQ > 0)]); F[np.isin(LQ, touch) & (LQ > 0)] = 0; known = F > 0
                if known.sum() < 20 * PX: continue
            inner = edge >= 1.0; F0 = F.copy()                                     # (what is hidden is taken for what lies nearest: at the rim from the rim, inside from inside)
            for part in (inner, ~inner & m):
                if (known & part).any(): F[part] = nearest(F0, known & part)[part]
                elif known.any(): F[part] = nearest(F0, known)[part]
            F[~m] = 0
            for _ in range(2):                                                     # (each point what most of the points round it are)
                best = np.full(m.shape, -1.0, np.float32); G2 = F.copy()
                for k in range(1, 9): q = cv2.GaussianBlur((F == k).astype(np.float32), (0, 0), .45 * PX); up = (q > best) & m; best[up] = q[up]; G2[up] = k
                F = G2
            for k in range(1, 9):
                Q = (F == k).astype(np.uint8); grow = {1: 2, 2: 1, 3: 1, 4: 1}.get(k, 0)      # (what is drawn lower goes on a little under what is drawn over it: no seam of the bed's own ground between two pieces, their outlines being kept to a hand's breadth)
                if grow: Q = cv2.dilate(Q, np.ones((2 * grow + 1,) * 2, np.uint8)) & m.astype(np.uint8)
                cs, hh = cv2.findContours(Q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                for q in cs:
                    if cv2.contourArea(q) < LEAST[k - 1] * PX * PX: continue
                    q = cv2.approxPolyDP(q, .28 * PX, True)[:, 0]
                    if len(q) < 3: continue
                    P = [((x + .5 + x0 - 6) / PX - PAD, (y + .5 + y0 - 6) / PX - PAD) for x, y in q]; mx = sum(p[0] for p in P) / len(P); mz = sum(p[1] for p in P) / len(P)
                    if not (0 <= mx < T and 0 <= mz < T): continue                 # (a tile's own; its neighbour lays the rest)
                    P = [(min(T, max(0, a)), min(T, max(0, b))) for a, b in P]; r = [k - 1]; px = pz = 0
                    for a, b in P: qx, qz = int(round(a * 100)), int(round(b * 100)); r += [qx - px, qz - pz]; px, pz = qx, qz
                    out.append([i, j] + r); A[('concrete', 'terracotta', 'earth', 'grass', 'dark green', 'yellow-green', 'grey-green', 'rust')[k - 1]] += round(cv2.contourArea(np.array(q)) / PX / PX); A['points'] += len(P)
            A['beds'] += 1
    J = {'note': 'what the beds between divided streets\' roadways are covered with, read off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain) by bedcover.py: [i, j, what, x, z, dx, dz, … (cm in the square)]', 'beds': out}
    with gzip.GzipFile(os.path.join(HERE, OUT), 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':')).encode())
    print(dict(A), len(out), 'pieces', os.path.getsize(os.path.join(HERE, OUT)) // 1024, 'kB')

def lay(world):
    by = collections.defaultdict(list); J = json.loads(gzip.open(os.path.join(HERE, OUT)).read()); size = {}; n = 0
    for q in J['beds']: by[(q[0], q[1])].append(q[2:])
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        p = os.path.join(world, 'tiles', f); old = open(p).read(); t = json.loads(old); key = (t['i'], t['j']); t.pop('bd', None)
        if by.get(key): t['bd'] = by[key]
        head = ('v', 'i', 'j', 'g'); s = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[key] = len(s)
        if s != old: open(p, 'w').write(s); n += 1
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(len(J['beds']), 'pieces,', n, 'tiles written')

if __name__ == '__main__':
    if sys.argv[1] == 'read': read(sys.argv[2])
    else: lay(sys.argv[1])
