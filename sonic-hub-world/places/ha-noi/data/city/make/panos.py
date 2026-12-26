"""All-round pictures whose places are noted badly, put where they really stood, and a street laid out straight from them, only to be read and measured (../drawn/README.md: "Pictures whose places are wrong"). None of them goes into the repository.
A folder holds `panos.txt`, a line a picture: lat,lon  the compass heading of its middle column  its id at the host; and `line.json`: the street's line, [[x, z] …] in the region's metres (from the map at first).

python3 panos.py solve <folder> [--from=poses.json] [--fronts=fronts.json[,trunks.json]] [--eye=2.3] [--sure=.5] [--without=3,7] [--tag=b]    → <folder>/poses.json, points.npy
        fronts.json: [[[s, how far the left fronts stand] …], [[s, … the right ones] …]]; where trees hide them, a second file with the rows of trunks. The eye over the road gives all of it its scale: from the noted steps, taken together, then --sure=.05. Once with nothing but the map, look, put right by hand what has slid (`slide`), then again --from= that with the fronts where they are and another --tag
python3 panos.py kerbs <folder> <kerbs.json> [half the roadway's width]       {"n": [[v, slope] or null, [v, slope] or null]}: the left and the right kerb as each picture's own ground (`one`) shows them now: so far from the picture, and so much farther right a metre on. Two lines that run together in truth
        say which way the picture looks and how it leans, the width between them where across the street it stood. Then solve again --from= that with --turns=.012 --across=.15
python3 panos.py one <folder> <out.jpg> <n> …                                                       the ground each of these pictures shows by itself, a scale on it
python3 panos.py slide <folder> <steps.json>          [[a, b, metres, how sure] …]: from picture a to picture b it is so far along the street
python3 panos.py dash <folder> <dashes.json>          {"n": [[s, v, s2, v2] …]}: painted dashes of the middle as seen now; each picture is shifted and turned until its own lie on the line
python3 panos.py flat <folder> <s0> <s1> <half width> <dots a metre> <out.jpg>                   the ground as from straight above
python3 panos.py front <folder> left|right <distance, or [[s, v] …]> <s0> <s1> <dots a metre> <out.jpg> [up to]    a side of the street upright, as one faces it
python3 panos.py see <folder> <out.jpg> <n:s:v:height[:angle]> …                                 a straight view out of picture n toward a place of the street
python3 panos.py air <folder> <s0> <s1> <half width> <dots a metre> <out.jpg> [release]          the same strip from the air (World Imagery; a release of Wayback for an earlier day)"""
import sys, os, json, math, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from frame import ll2f, f2ll
TURN, WIDE = 27.3, 6000                                                                            # the region's turn from the compass; how wide a whole picture is fetched
class Line:
    """a street's line by the metre: at(s) → place and direction, p(s, v) → v metres to its right, of(x, z) → s, v"""
    def __init__(o, P): o.P = np.array(P, float); o.s = np.r_[0, np.cumsum(np.hypot(*np.diff(o.P, axis=0).T))]; o.len = float(o.s[-1])
    def at(o, s): q = lambda t: (np.interp(np.clip(t, 0, o.len), o.s, o.P[:, 0]), np.interp(np.clip(t, 0, o.len), o.s, o.P[:, 1])); (x, z), a, b = q(s), q(np.asarray(s) - 3), q(np.asarray(s) + 3); dx, dz = b[0] - a[0], b[1] - a[1]; m = np.hypot(dx, dz); return x, z, dx / m, dz / m
    def p(o, s, v): x, z, dx, dz = o.at(s); return x - dz * v, z + dx * v
    def of(o, x, z): S = np.arange(0, o.len, .25); X, Z, _, _ = o.at(S); i = int(np.argmin((X - x) ** 2 + (Z - z) ** 2)); X, Z, dx, dz = o.at(S[i]); return float(S[i] + (x - X) * dx + (z - Z) * dz), float((z - Z) * dx - (x - X) * dz)
def rot(h, p, r):
    """a picture's own frame (its middle column straight ahead) into the region's: heading, pitch, roll"""
    ch, sh, cp, sp, cr, sr = np.cos(h), np.sin(h), np.cos(p), np.sin(p), np.cos(r), np.sin(r); return np.array([[ch, 0, -sh], [0, 1, 0], [sh, 0, ch]]) @ np.array([[1, 0, 0], [0, cp, sp], [0, -sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
class Set:
    def __init__(o, d):
        o.d = d; o.E = {}; o.L = Line(json.load(open(d + '/line.json'))); o.P = {}
        for n, l in enumerate(open(d + '/panos.txt')):
            w = l.split()
            if len(w) > 2: la, lo = map(float, w[0].split(',')); x, z = ll2f(la, lo); o.P[n] = dict(id=w[2], x=float(x), y=0., z=float(z), q=[math.radians((-TURN - float(w[1]) + 180 + o.compass()) % 360 - 180), 0., 0.], h=2.3)
        if os.path.exists(d + '/poses.json'): J = json.load(open(d + '/poses.json')); o.P = {int(k): {**o.P[int(k)], **v} for k, v in J.items()}
    def compass(o): f = o.d + '/compass.txt'; return float(open(f).read()) if os.path.exists(f) else 0.   # (what the noted headings are counted from, if not from north)
    def eq(o, n):
        f = f'{o.d}/eq{n:02d}.jpg'
        if not os.path.exists(f): subprocess.run(['curl', '-sS', '-m', '90', '-o', f, f"https://lh3.googleusercontent.com/gpms-cs-s/{o.P[n]['id']}=w{WIDE}-h{WIDE // 2}-k-no"], check=True)
        if n not in o.E:
            if len(o.E) > 5: o.E.pop(next(iter(o.E)))
            o.E[n] = cv2.imread(f)
        return o.E[n]
    def look(o, n, D, R=None):
        """what picture n shows in the directions D (region's axes: east, up, south)"""
        E = o.eq(n); H, W = E.shape[:2]; b = D @ (rot(*o.P[n]['q']) if R is None else R); a = np.arctan2(b[..., 0], -b[..., 2]); e = np.arctan2(b[..., 1], np.hypot(b[..., 0], b[..., 2]))
        return cv2.remap(E, (((a / (2 * math.pi) + .5) % 1) * W - .5).astype(np.float32), ((.5 - e / math.pi) * H - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    def s(o, n): return o.L.of(o.P[n]['x'], o.P[n]['z'])
    def save(o): json.dump({n: {k: p[k] for k in ('x', 'y', 'z', 'q', 'h')} for n, p in o.P.items()}, open(o.d + '/poses.json', 'w'))

# ── where they stood ──
def dots(g, S): k, d = S.detectAndCompute(g, None); return np.array([(q.pt[0], q.pt[1], q.size, q.angle) for q in k], np.float32).reshape(-1, 4), np.sqrt(d / np.maximum(1e-6, d.sum(1, keepdims=True))).astype(np.float32) if d is not None else np.zeros((0, 128), np.float32)
def flats(o, n, out_, eye, tag, ppm=32):
    """what stands out on the left fronts, the right fronts and the ground, each laid straight as if faced → [(directions in the picture's own frame, descriptions, [s, height or distance, size, slant])]"""
    f = f'{o.d}/fl{tag}{n:02d}.npz'
    if os.path.exists(f): z = np.load(f); return [(z[f'b{k}'], z[f'd{k}'], z[f'c{k}']) for k in range(len(out_) + 1)]
    s, v = o.s(n); _, _, dx, dz = o.L.at(s); S = cv2.SIFT_create(4000, 3, .02, 12); r = []; R = rot(*o.P[n]['q']); last = len(out_)
    for k in range(last + 1):
        if k < last: m = 1 if k % 2 else -1; D_ = out_[k] - v * m; a = np.arange(-20, 20, 1 / ppm); y = np.arange(11, -2.4, -1 / ppm); ray = lambda A, Y: np.stack([dx * A - dz * m * D_, Y, dz * A + dx * m * D_], -1)
        else: a = np.arange(-13, 13, 1 / ppm); y = np.arange(-9, 12, 1 / ppm); ray = lambda A, Y: np.stack([dx * A - dz * (Y - v), np.full_like(A, -eye), dz * A + dx * (Y - v)], -1)
        A, Y = np.meshgrid(a, y); g = cv2.cvtColor(o.look(n, ray(A, Y), R), cv2.COLOR_BGR2GRAY)
        if k == last: q = np.hypot(A, Y - v); g = cv2.createCLAHE(3, (8, 8)).apply(np.where((q < 2.4) | (q > 12.5), 128, g).astype(np.uint8))
        c, d = dots(g, S); aa = a[0] + c[:, 0] / ppm; yy = y[0] + c[:, 1] / ppm * (1 if k == last else -1); b = ray(aa, yy); b = b / np.linalg.norm(b, axis=1, keepdims=True) @ R; ok = np.ones(len(c), bool) if k < last else (np.hypot(aa, yy - v) > 2.7) & (np.hypot(aa, yy - v) < 12.2)
        r.append((b[ok].astype(np.float32), d[ok], np.stack([s + aa, yy, c[:, 2], c[:, 3]], -1)[ok].astype(np.float32)))
    np.savez(f, **{f'{q}{k}': r[k][i] for k in range(last + 1) for i, q in enumerate('bdc')}); return r
def meet(a, b, far):
    """pairs on one plane: near each other on it, of a size, the same way up, each the other's best and clearly so"""
    (_, da, ca), (_, db, cb) = a, b
    if not len(da) or not len(db): return np.zeros((0, 2), int)
    I = np.where((ca[:, 0] > cb[:, 0].min() - far) & (ca[:, 0] < cb[:, 0].max() + far))[0]
    if not len(I): return np.zeros((0, 2), int)
    Q = 2 - 2 * da[I] @ db.T; r = ca[I, 2][:, None] / cb[:, 2][None]; w = np.abs((ca[I, 3][:, None] - cb[:, 3][None] + 180) % 360 - 180); Q = np.where((np.abs(ca[I, 0][:, None] - cb[:, 0][None]) < far) & (np.abs(ca[I, 1][:, None] - cb[:, 1][None]) < .8 + .16 * np.abs(cb[:, 1][None])) & (r < 1.7) & (r > .6) & (w < 24), Q, 9.); j = Q.argmin(1); q = Q[np.arange(len(I)), j]
    near = np.abs(cb[:, 0][None] - cb[j, 0][:, None]) + np.abs(cb[:, 1][None] - cb[j, 1][:, None]) < .25; second = np.where(near, 9., Q).min(1); ok = (q < .42) & (q < .72 * np.minimum(second, 1.1)) & (Q.argmin(0)[j] == np.arange(len(I))); return np.stack([I[ok], j[ok]], -1)
def sieve(A, B, t0):
    """two pictures' directions to the same things: the small turn and the way between them most agree with → which agree, the turn, the way"""
    from scipy.optimize import least_squares
    def err(w, t, I=slice(None)): c = np.cross(A[I], B[I] @ cv2.Rodrigues(np.asarray(w, float))[0].T); return (c @ t) / np.maximum(.03, np.linalg.norm(c, axis=1))
    T = [t0] + [np.array([t0[0] * math.cos(a) - t0[2] * math.sin(a), y, t0[0] * math.sin(a) + t0[2] * math.cos(a)]) for a in np.radians(range(-24, 25, 4)) for y in (-.06, 0, .06)]; _, i, h = max((int(np.sum(np.abs(err((0, h, 0), t)) < .05)), -i, h) for i, t in enumerate(T) for h in np.radians(range(-6, 7, 2))); w, t = np.array([0, h, 0.]), T[-i] / np.linalg.norm(T[-i])
    for thr, n in ((.05, 1), (.02, 2), (.008, 2), (.0045, 3)):
        for _ in range(n):
            I = np.abs(err(w, t)) < thr
            if I.sum() < 12: break
            r = least_squares(lambda q: np.append(err(q[:3], q[3:] / np.linalg.norm(q[3:]), I) / thr, (np.linalg.norm(q[3:]) - 1) * 10), np.r_[w, t], loss='soft_l1'); w, t = r.x[:3], r.x[3:] / np.linalg.norm(r.x[3:])
    return np.abs(err(w, t)) < .0045, w, t
def solve(o, eye=2.3, fronts=None, without=(), tag='', far=34., held=2.5, sure=.5, turns=None, across=None):
    from scipy.optimize import least_squares; from scipy.sparse import lil_matrix
    for n in without: o.P.pop(n, None)
    N = sorted(o.P, key=lambda n: o.s(n)[0]); S = [o.s(n)[0] for n in N]; ThreadPoolExecutor(6).map(lambda n: None, N); out_ = lambda s: [float(np.interp(s, *zip(*r))) for q in fronts for r in q] if fronts else (7., 9.); last = 2 * len(fronts or [0])
    G = [flats(o, n, out_(s), eye, tag) for n, s in zip(N, S)]; R0 = [rot(*o.P[n]['q']) for n in N]; at = lambda i, k: sum(len(G[i][e][0]) for e in range(k)); B = [np.concatenate([g[0] for g in q]).astype(float) for q in G]; pairs = []
    for i in range(len(N)):
        for j in range(i + 1, len(N)):
            if S[j] - S[i] > far: break
            m = np.concatenate([meet(G[i][k], G[j][k], (4.5 if k < last else 3.5)) + np.array([at(i, k), at(j, k)]) for k in range(last + 1) if S[j] - S[i] < (22 if k == last else far)]).astype(int)
            if len(m) < 15: continue
            a, b = o.P[N[i]], o.P[N[j]]; t = np.array([b['x'] - a['x'], 0, b['z'] - a['z']]); X, Y = B[i][m[:, 0]] @ R0[i].T, B[j][m[:, 1]] @ R0[j].T; I, w, t1 = sieve(X, Y, t / np.linalg.norm(t)); I &= np.linalg.norm(np.cross(X, Y @ cv2.Rodrigues(w)[0].T), axis=1) > .012; g = np.abs(np.degrees(w)); good = I.sum() >= 14 and I.mean() > .1 and g[0] < 4 and g[2] < 4 and g[1] < 9
            print(N[i], N[j], f'{S[j] - S[i]:.0f} m', len(m), int(I.sum()), 'turned %.1f %.1f %.1f' % tuple(np.degrees(w)), '' if good else '(by chance: left out)', flush=True); pairs += [((i, int(p)), (j, int(q))) for p, q in m[I]] if good else []
    up = {}
    def root(a):
        up.setdefault(a, a)
        while up[a] != a: up[a] = up[up[a]]; a = up[a]
        return a
    for a, b in pairs: up[root(a)] = root(b)
    T = {}; [T.setdefault(root(a), []).append(a) for a in list(up)]; T = [g for g in T.values() if len({k[0] for k in g}) == len(g) >= 2]; road = np.array([n for n, g in enumerate(T) if sum(k[1] >= at(k[0], last) for k in g) >= 2], int); print(len(T), 'things seen twice and more,', len(road), 'of them on the ground')
    ci, pi = np.array([k[0] for g in T for k in g]), np.array([n for n, g in enumerate(T) for k in g]); bv = np.array([B[k[0]][k[1]] for g in T for k in g]); n = len(N); X0 = np.array([(o.P[m]['x'], o.P[m]['y'], o.P[m]['z']) for m in N]); q0 = np.array([o.P[m]['q'] for m in N], float); Rs = lambda q: np.array([rot(*r) for r in q]); way = np.array([o.L.at(o.s(m)[0])[2:] for m in N])
    d = np.einsum('nij,nj->ni', Rs(q0)[ci], bv); Q = np.eye(3)[None] - d[:, :, None] * d[:, None, :]; A = np.zeros((len(T), 3, 3)); b = np.zeros((len(T), 3)); np.add.at(A, pi, Q); np.add.at(b, pi, np.einsum('nij,nj->ni', Q, X0[ci])); Y = np.linalg.solve(A + 1e-6 * np.eye(3), b[..., None])[..., 0]; one = [g[0][0] for g in T]; off = np.linalg.norm(Y - X0[one], axis=1) > 120
    first = {}; [first.setdefault(p, c) for c, p in enumerate(pi)]; Y[off] = (X0[one] + d[[first[p] for p in range(len(T))]] * 30)[off]; Y[road] = np.where((np.abs(Y[road, 1] + eye) < 1)[:, None], Y[road], Y[road] * [1, 0, 1] + [0, -eye, 0]); keep, lies = np.ones(len(ci), bool), np.ones(len(road), bool)
    def res(v, plain=False):
        X, q, Y = v[:3 * n].reshape(n, 3), v[3 * n:6 * n].reshape(n, 3), v[6 * n:-1].reshape(-1, 3); D = Y[pi] - X[ci]; D /= np.maximum(1e-6, np.linalg.norm(D, axis=1, keepdims=True)); e = np.einsum('nij,nj->ni', Rs(q)[ci], bv); c = np.cross(e, D)
        if plain: return np.linalg.norm(c, axis=1), np.sum(e * D, 1)
        c = c / .003; c[~keep] = 0; m = X - X0; m = np.stack([(m[:, 0] * way[:, 0] + m[:, 2] * way[:, 1]) / held, X[:, 1] / .06, (m[:, 2] * way[:, 0] - m[:, 0] * way[:, 1]) / (across or held)], 1)
        return np.r_[c.ravel(), m.ravel(), (q[:, 0] - q0[:, 0]) / (turns or .07), ((q[:, 1:] - (q0[:, 1:] if turns else 0)) / (turns or .05)).ravel(), lies * (Y[road, 1] + v[-1]) / .05, (v[-1] - eye) / sure]
    J = lil_matrix((3 * len(ci) + 6 * n + len(road) + 1, 6 * n + 3 * len(T) + 1), dtype=np.int8); r = np.arange(len(ci)); b0 = 3 * len(ci)
    for k in range(3):
        for c in range(3): J[3 * r + k, 3 * ci + c] = 1; J[3 * r + k, 3 * n + 3 * ci + c] = 1; J[3 * r + k, 6 * n + 3 * pi + c] = 1
    for i in range(n):
        for c in range(3): J[b0 + 3 * i, 3 * i + c] = J[b0 + 3 * i + 1, 3 * i + c] = J[b0 + 3 * i + 2, 3 * i + c] = 1
        J[b0 + 3 * n + i, 3 * n + 3 * i] = 1; J[b0 + 4 * n + 2 * i, 3 * n + 3 * i + 1] = 1; J[b0 + 4 * n + 2 * i + 1, 3 * n + 3 * i + 2] = 1
    b0 += 6 * n; J[b0 + np.arange(len(road)), 6 * n + 3 * road + 1] = 1; J[b0:, -1] = 1; v = np.r_[X0.ravel(), q0.ravel(), Y.ravel(), eye]; J = J.tocsr()
    for e_, l_ in ((.03, .5), (.015, .25), (.01, .18), (.008, .15)):
        v = least_squares(res, v, jac_sparsity=J, loss='soft_l1', x_scale='jac', method='trf', max_nfev=25).x; e, fw = res(v, True); keep = (e < e_) & (fw > 0); lies = np.abs(v[6 * n:-1].reshape(-1, 3)[road, 1] + v[-1]) < l_; print(f'half of them within {math.degrees(np.median(e[keep])):.2f}°, {keep.sum()} of {len(keep)} kept; the eye {v[-1]:.2f} m over the road')
    X, q = v[:3 * n].reshape(n, 3), v[3 * n:6 * n].reshape(n, 3); seen = np.bincount(ci[keep], minlength=n)
    for i, m in enumerate(N): a = o.s(m); o.P[m].update(x=float(X[i, 0]), y=float(X[i, 1]), z=float(X[i, 2]), q=[float(t) for t in q[i]], h=float(v[-1])); print(m, 's %.1f v %.1f → s %.1f v %.1f' % (*a, *o.s(m)), 'turned %.1f' % math.degrees(q[i, 0] - q0[i, 0]), int(seen[i]))
    o.save(); np.save(o.d + '/points.npy', v[6 * n:-1].reshape(-1, 3)[np.bincount(pi[keep], minlength=len(T)) >= 2])
def put(o, n, s, v): s0, _ = o.s(n); a, b = o.L.at(s0)[2:], o.L.at(s)[2:]; x, z = o.L.p(s, v); o.P[n].update(x=float(x), z=float(z)); o.P[n]['q'][0] += math.atan2(b[1], b[0]) - math.atan2(a[1], a[0])      # (it keeps its way of standing in the street)
def lines(o, D, half=5.):
    from scipy.optimize import least_squares
    for n, l in D.items():
        n = int(n); p = o.P[n]; s, v = o.s(n); _, _, dx, dz = o.L.at(s); H = p['h'] + p['y']; q0 = p['q']; x = np.arange(-9, 9.1, 2.25); d = []; w = []
        for e, m in zip(l, (-half, half)):
            if e: y = e[0] + e[1] * x; d.append(np.stack([dx * x - dz * y, np.full_like(x, -H), dz * x + dx * y], -1)); w += [m] * len(x)
        if not d: continue
        d = np.concatenate(d) @ rot(*q0); w = np.array(w); both = all(l)
        def err(u): g = d @ rot(q0[0] + u[0], q0[1] + u[1], q0[2] + u[2]).T; g = g * (-H / np.minimum(g[:, 1:2], -1e-3)); return np.r_[(u[3] + g[:, 2] * dx - g[:, 0] * dz - w) / .12, u[0] / .2, u[1] / (.05 if both else .006), u[2] / .012]
        u = least_squares(err, [0, 0, 0, -np.mean([e[0] - m for e, m in zip(l, (-half, half)) if e])], loss='soft_l1').x; print(n, 's %.1f v %.2f → %.2f, turned %.1f, pitch %.1f, roll %.1f' % (s, v, u[3], *np.degrees(u[:3])), 'off by %.2f' % (np.abs(err(u)[:len(w)]).mean() * .12)); a, b = o.L.p(s, u[3]); p.update(x=float(a), z=float(b), q=[float(q0[k] + u[k]) for k in range(3)])
    o.save()
def one(o, n, ppm=38, half=8.5, far=12):
    s, _ = o.s(n); _, _, dx, dz = o.L.at(s); A, B = np.meshgrid(np.arange(-far, far, 1 / ppm), np.arange(-half, half, 1 / ppm)); p = o.P[n]; im = cv2.convertScaleAbs(o.look(n, np.stack([dx * A - dz * B, np.full_like(A, -p['h'] - p['y']), dz * A + dx * B], -1)), alpha=1.25, beta=8); W = im.shape[1]
    for k in range(-int(half), int(half) + 1):
        for x in (0, W // 4, W // 2, 3 * W // 4, W - 26): y = int((k + half) * ppm); cv2.line(im, (x, y), (x + 26, y), (0, 255, 0), 1); cv2.putText(im, str(k), (x + 2, y - 3), 0, .42, (0, 255, 255), 1, cv2.LINE_AA)
    for k in range(-far + 1, far): x = int((k + far) * ppm); cv2.line(im, (x, im.shape[0] - (16 if k % 5 == 0 else 8)), (x, im.shape[0]), (0, 255, 255), 1)
    cv2.putText(im, f'{n} s {s:.0f}', (40, 34), 0, 1, (0, 0, 255), 3); return im
def slide(o, steps):
    N = sorted(o.P, key=lambda n: o.s(n)[0]); at = {n: o.s(n) for n in N}; A, b = [], []
    for n in N: r = np.zeros(len(N)); r[N.index(n)] = 1 / 9.; A.append(r); b.append(at[n][0] / 9.)
    for i, j, d, w in steps: r = np.zeros(len(N)); r[N.index(j)] = 1 / w; r[N.index(i)] = -1 / w; A.append(r); b.append(d / w)
    for n, s in zip(N, np.linalg.lstsq(np.array(A), np.array(b), rcond=None)[0]): print(n, f'{at[n][0]:.1f} → {s:.1f}'); put(o, n, float(s), at[n][1])
    o.save()
def dash(o, D):
    for n, l in D.items():
        n = int(n); s0 = o.s(n)[0]; q = np.array([p for e in l for p in (e[:2], e[2:4])], float); A = np.stack([np.ones(len(q)), q[:, 0] - s0], -1); c = np.linalg.solve(A.T @ A + np.diag([0, 8. if len(q) < 4 else 1.]), A.T @ q[:, 1]); _, _, dx, dz = o.L.at(s0); o.P[n]['x'] += float(dz * c[0]); o.P[n]['z'] -= float(dx * c[0]); o.P[n]['q'][0] -= math.atan(c[1]); print(n, f'across {-c[0]:.2f} m, turned {-math.degrees(math.atan(c[1])):.1f}°')      # (one short dash says little of the way it points)
    o.save()

# ── a street laid out from them ──
def ruled(im, a, b, lo, hi, ppm, flip=False, up=False):
    """a scale on it: metres along the street (from right to left on the right-hand side, as one faces it), and up or across"""
    H, W = im.shape[:2]; im = im[:, ::-1].copy() if flip else im.copy(); X = lambda s: int((b - s if flip else s - a) * ppm); Y = lambda v: int((hi - v if up else v - lo) * ppm)
    for s in range(math.ceil(a), math.floor(b) + 1):
        cv2.line(im, (X(s), H), (X(s), 0 if s % 5 == 0 else H - 10), (0, 220, 220), 1)
        if s % 5 == 0: cv2.putText(im, str(s), (X(s) + 3, H - 8), 0, .5, (0, 255, 255), 1, cv2.LINE_AA)
    for v in range(math.ceil(lo), math.floor(hi) + 1):
        if v % (3 if up else 2) == 0: cv2.line(im, (0, Y(v)), (W, Y(v)), (0, 190, 0) if v else (0, 255, 0), 1); cv2.putText(im, str(v), (4, Y(v) - 3), 0, .45, (0, 255, 0), 1, cv2.LINE_AA)
    return im
def ground(o, a, b, half, ppm, near=2.2):
    W, H = int((b - a) * ppm), int(2 * half * ppm); v = -half + (np.arange(H) + .5) / ppm; X, Z, dx, dz = o.L.at(a + (np.arange(W) + .5) / ppm); GX, GZ = X[None] - dz[None] * v[:, None], Z[None] + dx[None] * v[:, None]; im = np.zeros((H, W, 3), np.uint8); best = np.full((H, W), 1e9)
    for n, p in o.P.items():
        if not a - 14 < o.s(n)[0] < b + 14: continue
        R = np.hypot(GX - p['x'], GZ - p['z']); c = np.where(R < near, 40 + near - R, R); m = (c < best) & (R < 15)                                                                                     # (each spot from the picture nearest to it, but not from right under the eye: there sits whoever took it)
        if m.any(): y, x = np.where(m); q = np.s_[y.min():y.max() + 1, x.min():x.max() + 1]; k = m[q]; im[q][k] = o.look(n, np.stack([GX[q] - p['x'], np.full(k.shape, -(p['h'] + p['y'])), GZ[q] - p['z']], -1))[k]; best[m] = c[m]
    return im
def front(o, side, v, a, b, ppm, top=15., low=-1.):
    W, H = int((b - a) * ppm), int((top - low) * ppm); s = a + (np.arange(W) + .5) / ppm; y = top - (np.arange(H) + .5) / ppm; X, Z, dx, dz = o.L.at(s); d = side * (np.full(W, float(v)) if np.isscalar(v) else np.interp(s, *zip(*v))); fx, fz = X - dz * d, Z + dx * d; N = list(o.P); who = np.array(N)[np.abs(s[:, None] - np.array([o.s(n)[0] for n in N])[None]).argmin(1)]; im = np.zeros((H, W, 3), np.uint8)
    for n in np.unique(who): q = np.where(who == n)[0]; p = o.P[int(n)]; im[:, q] = o.look(int(n), np.stack([np.repeat((fx[q] - p['x'])[None], H, 0), np.repeat((y - p['h'] - p['y'])[:, None], len(q), 1), np.repeat((fz[q] - p['z'])[None], H, 0)], -1))
    for x in np.where(np.diff(who))[0]: im[:, x] = (255, 0, 255)
    return im
def see(o, a, W=760, H=620):
    q = [float(t) for t in a.split(':')]; p = o.P[int(q[0])]; x, z = o.L.p(q[1], q[2]); f = np.array([x - p['x'], q[3] - p['h'] - p['y'], z - p['z']]); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); k = W / 2 / math.tan(math.radians((q[4] if len(q) > 4 else 70) / 2)); X, Y = np.meshgrid((np.arange(W) + .5 - W / 2) / k, (H / 2 - np.arange(H) - .5) / k); im = o.look(int(q[0]), f + X[..., None] * r + Y[..., None] * u); cv2.putText(im, a, (8, 26), 0, .8, (0, 0, 255), 2); return im
def air(o, a, b, half, ppm, rel='now', z=19):
    W, H = int((b - a) * ppm), int(2 * half * ppm); s = a + (np.arange(W) + .5) / ppm; v = -half + (np.arange(H) + .5) / ppm; X, Z, dx, dz = o.L.at(s); past = np.minimum(s, 0) + np.maximum(s - o.L.len, 0); X, Z = X + past * dx, Z + past * dz; la, lo = f2ll(np.stack([X[None] - dz[None] * v[:, None], Z[None] + dx[None] * v[:, None]], -1)); n = 2 ** z * 256; px, py = (lo + 180) / 360 * n, (1 - np.log(np.tan(np.radians(la)) + 1 / np.cos(np.radians(la))) / math.pi) / 2 * n
    i0, i1, j0, j1 = (int(q // 256) for q in (px.min(), px.max(), py.min(), py.max())); M = np.zeros(((j1 - j0 + 1) * 256, (i1 - i0 + 1) * 256, 3), np.uint8); os.makedirs(o.d + '/tiles', exist_ok=True)
    for i in range(i0, i1 + 1):
        for j in range(j0, j1 + 1):
            f = f'{o.d}/tiles/{rel}_{z}_{i}_{j}.jpg'
            if not os.path.exists(f): subprocess.run(['curl', '-sS', '-m', '40', '-o', f, f'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{j}/{i}' if rel == 'now' else f'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/{rel}/{z}/{j}/{i}'])
            t = cv2.imread(f)
            if t is not None: M[(j - j0) * 256:(j - j0 + 1) * 256, (i - i0) * 256:(i - i0 + 1) * 256] = t
    return cv2.remap(M, (px - i0 * 256 - .5).astype(np.float32), (py - j0 * 256 - .5).astype(np.float32), cv2.INTER_CUBIC)
if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if a[:2] != '--']; K = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a[:2] == '--')
    if len(A) < 2: sys.exit(__doc__)
    do, d, *w = A; o = Set(d)
    if do == 'solve':
        if 'from' in K: o.P = {int(k): {**o.P[int(k)], **v} for k, v in json.load(open(K['from'])).items()}
        solve(o, float(K.get('eye', 2.3)), [json.load(open(f)) for f in K['fronts'].split(',')] if 'fronts' in K else None, [int(n) for n in K.get('without', '').split(',') if n], K.get('tag', ''), sure=float(K.get('sure', .5)), turns=float(K['turns']) if 'turns' in K else None, across=float(K['across']) if 'across' in K else None)
    elif do == 'kerbs': lines(o, json.load(open(w[0])), float(w[1]) if len(w) > 1 else 5.)
    elif do == 'one': R = [one(o, int(n)) for n in w[1:]]; R += [np.zeros_like(R[0])] * (len(R) % 2); cv2.imwrite(w[0], np.vstack([np.hstack(R[i:i + 2]) for i in range(0, len(R), 2)]))
    elif do == 'slide': slide(o, json.load(open(w[0])))
    elif do == 'dash': dash(o, json.load(open(w[0])))
    elif do == 'see': R = [see(o, a) for a in w[1:]]; R += [np.zeros_like(R[0])] * (len(R) % 2); cv2.imwrite(w[0], np.vstack([np.hstack(R[i:i + 2]) for i in range(0, len(R), 2)]))
    elif do == 'front': side = 1 if w[0] == 'right' else -1; a, b, ppm = map(float, w[2:5]); top = float(w[6]) if len(w) > 6 else 15.; cv2.imwrite(w[5], ruled(front(o, side, json.loads(w[1]), a, b, ppm, top), a, b, -1, top, ppm, side > 0, True))
    elif do in ('flat', 'air'): a, b, half, ppm = map(float, w[:4]); cv2.imwrite(w[4], ruled(ground(o, a, b, half, ppm) if do == 'flat' else air(o, a, b, half, ppm, *w[5:6]), a, b, -half, half, ppm))
    else: sys.exit(__doc__)
