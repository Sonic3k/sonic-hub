"""python3 sight.py <world> [out.js] : which parts of the estate's surroundings show from where one stands, worked out beforehand, so that a frame draws no more than that. The very last step, after halve.py and seam_ngo.py: it reads
the shapes as the site has them (<world>/far.glow, pho.glow, ngo.glow, home.glow) and writes places/ha-noi/sight-table.js.

From every three metres of ground on which one can stand between the houses, rays go out all round from the height of an eye; what they meet first is seen, and the leaves before it. Then the squares of ten metres that
each set falls into are gathered into a few rooms, two at a time, always the two that cost least together (the triangles drawn for nothing against the calls that are saved), over all the places one stands at and eight ways to look,
a heavy frame counting for more than a light one. Whatever is not in the table is drawn."""
import sys, os, json, time, subprocess, numpy as np; H_ = '/home/claude/hn/'; sys.path[:0] = [H_ + 'repo/sonic-hub-world/places/van-bao-507/data/make']
import refit as RF; sys.path.insert(0, H_ + 'make'); import pack
from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
G = -13.4; EYE = G + 1.52; SQ = 10.; STEP = 3.; BOX = (-150., -96., 60., 114.); ROOMS, MANY = dict(far=6, pho=6, ngo=9, home=1), 16000                    # (squares, steps, the ground looked over; the sets that fall into rooms and how many rooms each at the most, no more than twelve; meshes of fewer triangles are not cut)
PLAIN = ('ring', 'beyond', 'lotte')
def load(w):
    P, S, L, M = [], [], [], []
    for n in ROOMS:
        h, b = RF.load(f'{w}/{n}.glow'); nodes = [q['name'] for q in h['nodes']]
        for k, q in enumerate(h['meshes']):
            if q['node'] >= 0 and nodes[q['node']] in PLAIN: continue
            I = RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(np.int64); P.append(RF.points(b, q)[I].astype(np.float32)); m = len(I)
            S.append(np.full(m, n if q['node'] < 0 else '-')); L.append(np.full(m, h['mats'][q['mat']].get('alpha') == 'cut')); M.append(np.full(m, m))
    return map(np.concatenate, (P, S, L, M))
def beyond(w, plots, late):
    """the pieces of the city round about that have shapes of their own for other years, those of before 2003 or since: a scene, and whose each triangle is"""
    P, I = [], []
    for i, (_, names) in enumerate(plots):
        for n in sorted({n for since, l in names if (since >= 2003) == late for n in l}):
            h, b = RF.load(f'{w}/b/{n}.glow')
            for q in h['meshes']: T = RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(np.int64); P.append(RF.points(b, q)[T].astype(np.float32)); I.append(np.full(len(T), i))
    sc = rtcs.EmbreeScene(); TriangleMesh(sc, np.concatenate(P)); return sc, np.concatenate(I)
def houses(rings, late):
    """the walls of the city's own houses round about (cityall: tiles.py), but for those that have given way to something made by itself; before 2003 they were lower (eras.js)"""
    import cv2; W_, gone = [], [np.array(q, np.float32).reshape(-1, 2) for q in rings]
    for t in pack.walk(H_ + 'cityall', lambda i, j: -4 <= i <= 1 and -3 <= j <= 4):
        p = t['hp'].reshape(-1, 2) / 100. + np.array([t['i'], t['j']]) * 200.; at = np.r_[0, np.cumsum(t['hn'].astype(int))]
        for q, h in enumerate(t['hh'] / 100.):
            c = p[at[q]:at[q + 1]]
            if any(cv2.pointPolygonTest(g, (float(x), float(z)), True) > -3 for g in gone for x, z in c) or min(np.hypot(*(c.mean(0) - o)) for o in ((-380.3, -112.7), (-371, -96), (-201, -105))) < 30: continue
            a, b = c, np.roll(c, -1, 0); y = G + (h if late else min(27, h * .6)) - .5; f = lambda v, k: np.c_[v[:, 0], np.full(len(v), k), v[:, 1]]; W_.append(np.concatenate([np.stack([f(a, G), f(b, G), f(b, y)], 1), np.stack([f(a, G), f(b, y), f(a, y)], 1)]))
    sc = rtcs.EmbreeScene(); TriangleMesh(sc, np.concatenate(W_).astype(np.float32)); return sc
def rays():
    a = np.radians(np.arange(0, 360, .6)); e = np.radians(np.concatenate([np.arange(-50, -12, 2.), np.arange(-12, 24, .5), np.arange(24, 84, 2.)])); a, e = np.meshgrid(a, e); return np.stack([np.sin(a) * np.cos(e), np.sin(e), -np.cos(a) * np.cos(e)], -1).reshape(-1, 3).astype(np.float32)
def look(w):
    """→ what of each set's squares shows from each step of ground, a step to any side counted in"""
    t0 = time.time(); P, S, L, M = load(w); m = P.mean(1); W, H = round((BOX[2] - BOX[0]) / SQ), round((BOX[3] - BOX[1]) / SQ); ix, iz = np.floor((m[:, 0] - BOX[0]) / SQ).astype(int), np.floor((m[:, 2] - BOX[1]) / SQ).astype(int); inside = (ix >= 0) & (ix < W) & (iz >= 0) & (iz < H)
    sq = np.where(inside, iz * W + ix, -1); sets = {}; own = np.full(len(P), -1)
    for n in ROOMS:
        on = (S == n) & (sq >= 0); u, v = np.unique(sq[on], return_inverse=True); base = sum(len(q[0]) for q in sets.values()); own[on] = base + v; sets[n] = (u, base, np.bincount(v[(M[on] >= MANY) | (M[on].max() < MANY)], minlength=len(u)).astype(float))
    N = sum(len(q[0]) for q in sets.values()); hard, leaf = np.flatnonzero(~L), np.flatnonzero(L); A, B = rtcs.EmbreeScene(), rtcs.EmbreeScene(); TriangleMesh(A, P[hard]); TriangleMesh(B, P[leaf]); D = rays()
    def shot(sc, ids, o, d): r = sc.run(o, d, query='INTERSECT', output=True); g = r['primID'] >= 0; return g if ids is None else np.where(g, ids[np.maximum(r['primID'], 0)], -1), np.where(g, r['tfar'], 1e9)
    # where one can stand: on the site's own ground (sight_ground.mjs), nothing close under his eye but that, not inside a house or a car (most of what is round him then shows its back), and with some room
    vw, vh = round((BOX[2] - BOX[0]) / STEP), round((BOX[3] - BOX[1]) / STEP); off = np.array([[.03, .04], [-1, -1], [1, 1], [-1, 1], [1, -1]]) * STEP * .33; at = np.array([[BOX[0] + (i + .5) * STEP, EYE, BOX[1] + (j + .5) * STEP] for j in range(vh) for i in range(vw)])
    say = json.loads(subprocess.run(['node', H_ + 'repo/sonic-hub-world/places/ha-noi/data/city/make/sight_ground.mjs', *(f'{v:g}' for v in (*BOX, STEP))], capture_output=True, text=True, check=True).stdout); ground = np.array([[c == '#' for c in r] for r in say['rows']]).ravel(); plots = say['plots']
    pts = (at[:, None] + np.stack([off[:, 0], 0 * off[:, 0], off[:, 1]], -1)[None]).reshape(-1, 3).astype(np.float32); _, t = shot(A, hard, pts, np.repeat(np.float32([[0, -1, 0]]), len(pts), 0)); ok = np.repeat(ground, len(off)) & (t > 1.2) & ((t < 1.75) | (t > 1e8)); nrm = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    ring = np.radians(np.arange(3, 363, 15)); d = np.stack([np.sin(ring), 0 * ring, -np.cos(ring)], -1).astype(np.float32); k = np.flatnonzero(ok); i, t = shot(A, hard, np.repeat(pts[k], len(d), 0), np.tile(d, (len(k), 1))); back = (i >= 0) & ((nrm[np.maximum(i, 0)] * np.tile(d, (len(k), 1))).sum(1) > 0)
    ok[k] = (np.sort(t.reshape(len(k), -1), 1)[:, -4] > 2.5) & (back.reshape(len(k), -1).sum(1) < 11)
    low = np.flatnonzero((D[:, 1] > -.05) & (D[:, 1] < .3)); far_ = np.zeros((len(at), len(plots)), bool); eras = [(*beyond(w, plots, late), houses(say['rings'], late)) for late in (False, True)]
    seen = np.zeros((len(at), N), bool); there = np.zeros(len(at), bool); print(ok.sum(), 'places to stand at,', len(D), 'rays from each', f'{time.time() - t0:.0f} s', flush=True)
    for k in np.flatnonzero(ok):
        O = np.repeat(pts[k:k + 1], len(D), 0); i, t = shot(A, hard, O, D); got = [own[i[i >= 0]]]
        for sc, ids, hs in eras:                                                                                         # (the pieces of the city farther off: does any ray reach one, past all that stands here and past the city's own houses)
            j, u = shot(sc, ids, O[low], D[low]); g = (j >= 0) & (u < t[low]); g[g] = shot(hs, None, O[low][g], D[low][g])[1] > u[g]; far_[k // 5] |= np.bincount(j[g], minlength=len(plots)) >= 2
        act, base = np.arange(len(D)), np.zeros(len(D), np.float32)
        for _ in range(6):
            j, u = shot(B, leaf, O[act] + D[act] * base[act][:, None], D[act]); g = (j >= 0) & (base[act] + u < t[act])
            if not g.any(): break
            got.append(own[j[g]]); act = act[g]; base[act] += u[g].astype(np.float32) + .02
        got = np.concatenate(got); c = np.bincount(got[got >= 0], minlength=N); seen[k // 5] |= c >= 2; there[k // 5] = True
    print(there.sum(), 'steps of ground', f'{time.time() - t0:.0f} s', flush=True)
    # a step to any side shows no more than is drawn already
    s = seen.reshape(vh, vw, N); wide = s.copy()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): wide |= np.roll(s, (a, b), (0, 1))
    f = far_.reshape(vh, vw, -1); more = f.copy()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): more |= np.roll(f, (a, b), (0, 1))
    v = np.flatnonzero(there); m = more.reshape(len(at), -1); print('from those steps shows', ', '.join(f'{n} {100 * m[v, i].mean():.0f} %' for i, (n, _) in enumerate(plots))); return sets, wide.reshape(-1, N)[v], v, at, W, H, vw, vh, [n for n, _ in plots], m
def gather(sets, near, v, at, W, H, vw, vh):
    f, res, CALL, EDGE = at[v][:, [0, 2]], {}, 800 * 4, np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * SQ / 2             # (what drawing one more room costs, in triangles: four heavy meshes, each a call of its own)
    def look_to(c, r):
        """from every place, to each of eight sides: does a circle reach into the picture"""
        way = c - f; d = np.hypot(way[:, 0], way[:, 1]); head = np.degrees(np.arctan2(way[:, 0], -way[:, 1])); half = 47 + np.degrees(np.arcsin(np.minimum(1, r / np.maximum(d, 1e-3)))); return np.concatenate([(np.abs((head - o + 180) % 360 - 180) < half) | (d < r) for o in range(0, 360, 45)])
    def ring(c): q = (c[:, None] + EDGE[None]).reshape(-1, 2); mid = (q.min(0) + q.max(0)) / 2; return mid, np.hypot(*(q - mid).T).max()    # (a room is left out of a picture by the ball round all of it, so that one of scattered squares is nearly always drawn)
    S_ = {}; heavy = np.zeros(8 * len(v))
    for n, (u, base, tri) in sets.items(): c = np.stack([BOX[0] + (u % W + .5) * SQ, BOX[1] + (u // W + .5) * SQ], -1); S_[n] = c, np.stack([look_to(q, SQ * .7) for q in c], 1), np.tile(near[:, base:base + len(u)], (8, 1)); heavy += (S_[n][1] & S_[n][2]) @ tri
    heavy /= heavy.mean()                                                                                                # (a frame that is heavy anyhow counts for as much more: it is there that one can afford no room for nothing)
    for n, (u, base, tri) in sets.items():
        c, fr, s8 = S_[n]; room = [[i] for i in range(len(u))]; SE = [s8[:, i] for i in range(len(u))]; FR = [fr[:, i] for i in range(len(u))]; TR = list(tri); whole = sum(t * (a & b).sum() for t, a, b in zip(TR, SE, FR))
        cost = lambda t, s, r: (t + CALL) * (heavy * (s & r)).sum(); c1 = [cost(TR[i], SE[i], FR[i]) for i in range(len(u))]
        def pair(i, j): return cost(TR[i] + TR[j], SE[i] | SE[j], look_to(*ring(c[room[i] + room[j]]))) - c1[i] - c1[j]
        PC = np.full((len(u), len(u)), np.inf)
        for i in range(len(u)):
            for j in range(i + 1, len(u)): PC[i, j] = pair(i, j)
        live = list(range(len(u)))
        while len(live) > 1 and (len(live) > ROOMS[n] or PC.min() < 0):
            i, j = np.unravel_index(np.argmin(PC), PC.shape); room[i] += room[j]; SE[i] = SE[i] | SE[j]; FR[i] = look_to(*ring(c[room[i]])); TR[i] += TR[j]; c1[i] = cost(TR[i], SE[i], FR[i]); live.remove(j); PC[j] = np.inf; PC[:, j] = np.inf
            for k in live:
                if k != i: PC[min(i, k), max(i, k)] = pair(min(i, k), max(i, k))
        drawn = [(SE[i] & FR[i]) for i in live]; mine = sum(TR[i] * q for i, q in zip(live, drawn)) / 1000; print(n, len(u), 'squares,', f'{tri.sum() / 1000:.0f}k triangles; drawn in a frame: {whole / len(s8) / 1000:.0f}k square by square, {mine.mean():.0f}k in {len(live)} rooms ({sum(q.mean() for q in drawn):.1f} of them at a time), in one of a hundred over {np.percentile(mine, 99):.0f}k; by looking alone {sum(TR[i] * FR[i].sum() for i in live) / len(s8) / 1000:.0f}k')
        of = np.full(W * H, -1); mask = np.zeros(len(at), int)
        for q, i in enumerate(sorted(live, key=lambda i: -TR[i])):
            of[u[room[i]]] = q; shows = near[:, base + np.array(room[i])].any(1); mask[v] |= shows.astype(int) << q; print('   room', q, f'{TR[i] / 1000:.0f}k', len(room[i]), 'squares, middle', np.round(c[room[i]].mean(0)).astype(int).tolist(), 'seen from', f'{100 * shows.mean():.0f} %')
        g = np.flatnonzero(of < 0); d = np.hypot((g % W)[:, None] - (u % W)[None], (g // W)[:, None] - (u // W)[None]); near_ = d.argmin(1); of[g] = np.where(d.min(1) < 1.6, of[u[near_]], -1)                      # (a square with nothing in it goes with the one beside it: a triangle on the very edge may fall there)
        res[n] = (of, mask, len(live))
    return res
def main(w, out):
    t0 = time.time(); *got, plots, m = look(w); v, at, W, H, vw, vh = got[2:]; res = gather(*got); res['plots'] = (None, (m << np.arange(len(plots))).sum(1), len(plots))
    A64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'; hold = np.zeros(len(at), bool); hold[v] = True
    lines = [f"  {n}: {{\n    " + (f'ids: {json.dumps(plots)}' if of is None else "of: '" + "' +\n      '".join(''.join('.' if q < 0 else A64[q] for q in of[j * W:(j + 1) * W]) for j in range(H)) + "'") + ",\n    from: '" + "' +\n      '".join(''.join('..' if not hold[j * vw + i] else A64[mask[j * vw + i] >> 6] + A64[mask[j * vw + i] & 63] for i in range(vw)) for j in range(vh)) + f"',\n    rooms: {k},\n  }}," for n, (of, mask, k) in res.items()]
    open(out, 'w').write("/* Which parts (rooms) of the sets round the estate show from where on the ground. Written by data/city/make/sight.py, not by hand; read by sight.js.\n   of: the room each square of `square` metres lies in, west to east, north to south; from: for each `step` metres of ground, in two letters of six bits, which rooms show from there ('..': nobody stands there); plots: the same for the pieces of the city farther off that have their own shapes for other years */\n"
        + f"export const TABLE = {{\n  box: {json.dumps(list(BOX))}, square: {SQ:g}, step: {STEP:g}, letters: '{A64}',\n" + '\n'.join(lines) + '\n};\n'); print(out, os.path.getsize(out), 'bytes', f'{time.time() - t0:.0f} s')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else H_ + 'repo/sonic-hub-world/places/ha-noi/sight-table.js')
