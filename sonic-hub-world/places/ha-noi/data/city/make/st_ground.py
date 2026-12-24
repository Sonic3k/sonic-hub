"""The squares as the page draws them (tiles.py), read back for whoever places something on them: the ground's outlines by sort, houses, walls, trees, poles, ways; and any piece of the city as a picture of what lies where.
    G = Ground('../cityall'); a = G.patch(x0, z0, x1, z1, .1) → u8 rows by columns: NONE, ROAD, WALK, ALLEY, MEDIAN, WATER, GREEN, HOUSE, WALL"""
import json, numpy as np, cv2, pack
TS = 200.; NONE, ROAD, WALK, ALLEY, MEDIAN, WATER, GREEN, HOUSE, WALL = range(9); SORT = {0: ROAD, 1: WALK, 2: ALLEY, 3: MEDIAN, 4: WATER, 5: GREEN, 6: WALK, 7: ROAD, 8: NONE}      # (tiles.py: GR; 8: the bare earth round a sheet of water)
class Square:
    """one square's numbers in the city's metres"""
    def __init__(s, t):
        s.i, s.j = t['i'], t['j']; o = np.array([s.i * TS, s.j * TS]); s.names, s.streets = t['names'], t['streets']; s.ground = {}; p = r = 0; gp = t['gp'].reshape(-1, 2) / 100. + o
        for k in range(0, len(t['gt']), 2):
            q = []
            for _ in range(t['gt'][k + 1]): n = int(t['gn'][r]); r += 1; q.append(gp[p:p + n]); p += n
            s.ground.setdefault(SORT[int(t['gt'][k]) & 15], []).append(q)                  # (above the sort: how a walk is paved)
        cut = lambda a, n: np.split(a.reshape(-1, 2) / 100. + o, np.cumsum(n)[:-1]) if len(n) else []
        hn = t['hn'].astype(int); s.houses = cut(t['hp'], hn); c = np.cumsum(hn)[:-1]; s.role = np.split(t['hr'], c) if len(hn) else []; s.y0 = np.split(t['hy'] / 4., c) if len(hn) else []; s.high = t['hh'] / 100.; s.kind = t['hk']; s.street = [s.streets[k] if k < 255 else '' for k in t['hw']]
        s.walls = cut(t['fp'], t['fn'].astype(int)); s.ways = cut(t['wp'], t['wn'].astype(int)); s.wkind = t['wk'].astype(int); s.half = t['ww'] / 20.; s.name = [s.names[k] if k < 255 else '' for k in t['wi']]
        s.trees = t['tp'].reshape(-1, 2) / 100. + o; s.tree = t['tk'].reshape(-1, 3).astype(int); s.poles = t['sp'].reshape(-1, 2) / 100. + o; s.pole = t['sk'].reshape(-1, 3).astype(int)
class Ground:
    def __init__(g, src):
        g.at = {}; ix = json.load(open(src + '/index.json'))
        for b, L in ix['blocks'].items():
            raw = open(f'{src}/sq/{b}.bin', 'rb').read()
            for i, j, o, n in L: g.at[i, j] = raw[o:o + n]
    def square(g, i, j):
        t = g.at.get((i, j))
        if isinstance(t, bytes): t = g.at[i, j] = Square(pack.read(t))
        return t
    def near(g, x0, z0, x1, z1): return [s for i in range(int(np.floor(x0 / TS)), int(np.floor(x1 / TS)) + 1) for j in range(int(np.floor(z0 / TS)), int(np.floor(z1 / TS)) + 1) for s in [g.square(i, j)] if s]
    def patch(g, x0, z0, x1, z1, res=.1, walls=True):
        o = np.array([x0, z0]); w, h = int(round((x1 - x0) / res)), int(round((z1 - z0) / res)); a = np.zeros((h, w), np.uint8); S = g.near(x0 - 45, z0 - 45, x1 + 45, z1 + 45); px = lambda q: np.round(((q - o) / res - .5) * 16).astype(np.int32)
        for sort in (WATER, GREEN, MEDIAN, ALLEY, WALK, ROAD):
            for s in S:
                for q in s.ground.get(sort, ()):
                    if q[0][:, 0].max() < x0 or q[0][:, 0].min() > x1 or q[0][:, 1].max() < z0 or q[0][:, 1].min() > z1: continue
                    if len(q) == 1: cv2.fillPoly(a, [px(q[0])], sort, cv2.LINE_8, 4)
                    else: m = np.zeros_like(a); cv2.fillPoly(m, [px(r) for r in q], 1, cv2.LINE_8, 4); a[m > 0] = sort
        for s in S:
            for q in s.houses:
                if q[:, 0].max() < x0 or q[:, 0].min() > x1 or q[:, 1].max() < z0 or q[:, 1].min() > z1: continue
                cv2.fillPoly(a, [px(q)], HOUSE, cv2.LINE_8, 4)
            if walls:
                for q in s.walls: cv2.polylines(a, [px(q)], False, WALL, max(1, int(round(.2 / res))), cv2.LINE_8, 4)
        return a
    def spots(g, x0, z0, x1, z1):
        """trees (x, z, kind, height) and poles (x, z, kind) that stand there"""
        T, P = [np.zeros((0, 4))], [np.zeros((0, 3))]
        for s in g.near(x0, z0, x1, z1):
            for a, k, o in ((s.trees, np.stack([s.tree[:, 0], s.tree[:, 1] / 10.], 1), T), (s.poles, s.pole[:, :1], P)): m = (a[:, 0] >= x0) & (a[:, 0] <= x1) & (a[:, 1] >= z0) & (a[:, 1] <= z1); o.append(np.concatenate([a[m], k[m]], 1))
        return np.concatenate(T), np.concatenate(P)
COL = np.array([[70, 70, 74], [96, 96, 100], [150, 170, 190], [120, 130, 140], [60, 130, 60], [160, 120, 60], [70, 150, 80], [60, 60, 160], [30, 30, 220]], np.uint8)
def picture(a, up=1): return cv2.resize(COL[a], None, fx=up, fy=up, interpolation=cv2.INTER_NEAREST)
