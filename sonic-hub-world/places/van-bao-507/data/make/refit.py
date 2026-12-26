"""What was set after the light was worked out, by laying the finished page beside the film and the photographs (pairs.py): how the
camera balances its white and how far it opens where it looks out, what a few paints are, the blind that hides from one side only.
Nothing here touches a shape or its light: ship.py and ship_hn.py pass every file through it on its way to the site."""
import gzip, struct, json, numpy as np
def load(f): r = gzip.open(f).read(); n = struct.unpack('<I', r[4:8])[0]; return json.loads(r[8:8 + n]), bytearray(r[8 + n:])
def save(f, h, b): j = json.dumps(h, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8); open(f, 'wb').write(gzip.compress(b'GLOW' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0))
def unstep(b, off, T, n, c):
    B = np.dtype(T).itemsize; s = np.frombuffer(b, np.uint8, n * c * B, off); a = np.zeros((n, c), np.int64)
    for k in range(c):
        z = np.zeros(n, np.int64)
        for i in range(B): z |= s[(k * B + i) * n:(k * B + i + 1) * n].astype(np.int64) << (8 * i)
        a[:, k] = np.cumsum((z >> 1) ^ -(z & 1))
    return a.astype(T)
def arr(b, q, k, T, c, n=None): n = q['nv'] if n is None else n; return unstep(b, q[k], T, n, c) if k in (q.get('z') or '') else np.frombuffer(b, T, n * c, q[k]).reshape(n, c).copy()
def steps(a):
    """numbers as the step from each to the next, one byte after the other (engine/glow.js: unstep)"""
    a = np.asarray(a).reshape(len(a), -1); B = a.dtype.itemsize; m = 1 << (8 * B); o = []
    for k in range(a.shape[1]): d = np.diff(np.concatenate([[0], a[:, k].astype(np.int64)])); d = (d + m // 2) % m - m // 2; z = ((d << 1) ^ (d >> 63)) & (m - 1); o += [((z >> (8 * i)) & 255).astype(np.uint8).tobytes() for i in range(B)]
    return b''.join(o)
def reindex(b, q, I, T): b.extend(b'\0' * (-len(b) % 4)); q['i'] = len(b); q['ni'] = int(I.size); q['z'] = (q.get('z') or '').replace('i', '') + 'i'; b.extend(steps(I.astype(T).reshape(-1, 1)))
def points(b, q): return arr(b, q, 'p', np.uint16, 3) / 65535 * (np.array(q['box'][3:]) - q['box'][:3]) + q['box'][:3]
def split(h, b, mat, to, where):
    """the triangles of a paint for which where(middle, normal) holds get the paint `to`: the corners stay where they are, only who draws them changes"""
    i0 = next((i for i, m in enumerate(h['mats']) if m['id'] == mat), None)
    if i0 is None: return
    h['mats'].append(dict(h['mats'][i0], **to)); i1 = len(h['mats']) - 1
    for q in [q for q in h['meshes'] if q['mat'] == i0]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); P = points(b, q); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; w = where(P[I].mean(1), N[I].mean(1))
        if w.all(): q['mat'] = i1; continue
        if not w.any(): continue
        n = dict(q, mat=i1)
        for m, k in ((q, ~w), (n, w)): reindex(b, m, I[k], T)
        h['meshes'].append(n)
def drop(h, b, mat, where):
    """takes the triangles of a paint away for which where(middle, normal) holds"""
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] == mat]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); P = points(b, q); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; w = where(P[I].mean(1), N[I].mean(1))
        if w.any(): reindex(b, q, I[~w], T)
def paint(h, table):
    for m in h['mats']:
        t = table.get(m['id'])
        if t:
            t = dict(t); k = t.pop('by', None); m.update(t)
            if k: m['color'] = [round(float(c) * f, 4) for c, f in zip(m['color'], k)]
# ───────────── what the camera makes of an hour's light. white: seven tenths of the way back to white from the light on a room's walls (whites.py)
G = {'sang': dict(living=(1.37, .77), parents=(1.52, .66), corner=(1.24, .89), big=(1.53, .74), kitchen=(1.5, .85), wet=(1.04, .97)),
     'chieu': dict(living=(1.27, .81), parents=(1.26, .82), corner=(1.05, .91), big=(1.21, .85), kitchen=(1.41, .81), wet=(1.03, .95), west=(1.19, .82)),
     'toi': dict(living=(1.3, .8), parents=(1.26, .83), corner=(1.07, .88), big=(1.25, .84), kitchen=(1.26, .82), wet=(1.23, .66))}
OUT = dict(loggia=(1, .65, .62, .65), cage=(.62, .7, .65, 1), west=(.9, 1, .9, 1))      # toward the four winds: standing where one looks out, the film shows the houses, not the bars, at their right brightness
# cloth and leaves that are held twice, one sheet for each side, each with its own light: drawn from one side each (drawn from both, the two fought for every point, and a curtain showed the dark of its back)
ONE = dict(two=False); PAINT = dict(goldleaf=ONE, flag=ONE, leafy=ONE, weed=ONE, bamboo=ONE)
# paints read off the film against the wall beside them (fit_in.py): the laminate is honey, the varnishes redder and quieter, the statue as golden as it stands in the evening sun
PAINT.update(laminate=dict(by=(1.6, 1.75, 1.6)), mah=dict(by=(1., .66, .8), shine=.7), mahd=dict(by=(1.75, .95, 1.05), shine=.6), trim=dict(by=(1.5, .9, .95), shine=.6), sofawood=dict(by=(.85, .95, 1.1), shine=.7), cab=dict(by=(1.1, .9, .85), shine=.6),
             bedwood=dict(by=(1.7, 1.7, 1.8), shine=.7), dilac=dict(by=(.84, .62, .4), shine=.7), cushion=dict(by=(1.05, .88, .55)))
PAINT.update(slat=dict(color=[.42, .37, .30]))      # the bars of the cages: weathered pale grey, as the sun has them at 3110: 9 s and the street side at 3109: 268 s; dark only against the light
def body(P, N):
    """what the relief of the statue was backed with, above his shoulders: the film sees the wall between his arms"""
    return ((abs(P[:, 0] - 5.37) < .1) & (abs(P[:, 2] - 1.6) < .2) & (P[:, 1] > .915)) | ((abs(P[:, 0] - 1.69) < .2) & (abs(P[:, 2] - .27) < .2) & (P[:, 1] > .84))
def flat(name, h, b, V):
    split(h, b, 'bamboo', dict(id='bamboow', map='bamboow'), lambda P, N: P[:, 0] < 0); split(h, b, 'bamboo', dict(id='bambooe', color=[.42, .37, .44], opacity=.8), lambda P, N: (P[:, 0] > 10) & (N[:, 0] < 0))      # (the blind before the big window, from the room: dark reeds with the street between them, 3109: 88 s)
    split(h, b, 'slat', dict(id='slatb', color=[.17, .15, .13]), lambda P, N: (P[:, 0] > 11.4) & (P[:, 2] > 3) & (N[:, 0] < .5)); split(h, b, 'slat', dict(id='slatp', color=[.36, .32, .265]), lambda P, N: (P[:, 0] > 10.4) & (P[:, 2] < 3) & (N[:, 0] < .5))      # (the street side's bars seen from the rooms stand dark against the light, darkest behind the blind: 3109: 88 s, 228 s, 240 s)
    paint(h, dict(PAINT, bamboow=dict(two=False, by=(1.02, .94, 1.06)), bambooe=ONE)); drop(h, b, 'honey', body); return tin(h, b, V)
def tin(h, b, V):
    """the awning over the parents' cage and the big window had been drawn in one sheet, and ran on into the big room a hand below its ceiling: cut to what hangs outside"""
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] == 'tinroof' and q['node'] < 0]:
        P = points(b, q); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; U = arr(b, q, 'u', np.uint16, 2) / 65535 * (np.array(q['uvb'][2:]) - q['uvb'][:2]) + q['uvb'][:2]; w = (P[:, 0] > 10) & (P[:, 1] > 2.4) & (abs(N[:, 1]) > .9)
        if w.sum() != 8: continue
        for up in (True, False):
            i = np.flatnonzero(w & ((N[:, 1] > 0) == up)); B = np.c_[P[i, 0], P[i, 2], np.ones(4)]; W_ = lambda a: np.linalg.lstsq(np.c_[B, P[i, 0] * P[i, 2]], a, rcond=None)[0]; fit = lambda a: (lambda k: lambda x, z: np.array([x, z, 1, x * z]) @ k)(W_(a)); y, uv = fit(P[i, 1:2]), fit(U[i]); l = {k: fit((2. ** (c[q['v0'] + i].astype(float) / 255 * 16) - 1) * s) for k, (c, s, *_) in V.items()}
            x0, x1, z0, z1 = P[i, 0].min(), P[i, 0].max(), P[i, 2].min(), P[i, 2].max(); Q = []
            for r in ((x0, z0, x1, 3.0), (11.5, 3.0, x1, z1)): c = [(r[0], r[1]), (r[0], r[3]), (r[2], r[3]), (r[2], r[1])]; c = c if up else c[::-1]; Q.append(([(x, float(y(x, z)[0]), z) for x, z in c], [uv(x, z) for x, z in c], {k: np.array([np.maximum(l[k](x, z), 0) for x, z in c]) for k in V}))
            W = {k: (c, s) for k, (c, s, *_) in V.items()}; quads(h, b, W, 'tinroof', Q); V = {k: (*W[k], *V[k][2:]) for k in V}
        T = np.uint16 if q['nv'] <= 65535 else np.uint32; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); I = I[~w[I].all(1)]; reindex(b, q, I, T) if len(I) else h['meshes'].remove(q)
    return V
def flats(src, dst):
    """every set of the flat, each with its hours, from the folders where it was made to where the site takes it from"""
    import os, glob, shutil
    f = {os.path.basename(q): q for d in src for n in ('flat-*', 'desk-*') for q in glob.glob(f'{d}/{n}')}      # (a later folder's file stands for an earlier one's of the same name)
    for n in sorted(k[:-5] for k in f if k.endswith('.glow') and k.count('-') == 1):
        h, b = load(f[n + '.glow']); hs = [k for k in ('sang', 'chieu', 'toi') if f'{n}-{k}.glow' in f]; H = {k: load(f[f'{n}-{k}.glow']) for k in hs}; V = {k: (dec(H[k][1], h['nv']), H[k][0]['scale'] / (2 ** 16 - 1)) for k in hs}; V = flat(n, h, b, V); save(f'{dst}/{n}.glow', h, b)
        for k in hs: save(f'{dst}/{n}-{k}.glow', flat_hour(n, k, dict(H[k][0])), enc(V[k][0])); shutil.copy(f[f'{n}-{k}.webp'], dst)
        yield n, h, hs
def flat_hour(name, hour, h):
    h['white'] = {n: [round(r ** -.7, 3), 1, round(b ** -.7, 3)] for n, (r, b) in G[hour].items()}
    if h.get('eye') and hour != 'toi': h['eye'] = {n: [round(v * k, 3) for v, k in zip(e, OUT.get(n, (1, 1, 1, 1)))] for n, e in h['eye'].items()}
    return h
# ───────────── the estate's own files: mended after the light was made (the light of what is new is read off the wall it hangs on)
def enc(a): a = a.astype(np.int16).copy(); a[:, 0] -= a[:, 1]; a[:, 2] -= a[:, 1]; a = a.astype(np.uint8).astype(np.int16); d = np.diff(np.concatenate([np.zeros((1, 3), np.int16), a]), axis=0); d = ((d + 128) % 256) - 128; return (((d << 1) ^ (d >> 15)) & 255).astype(np.uint8).T.tobytes()
def dec(b, n): a = unstep(b, 0, np.uint8, n, 3).copy(); a[:, 0] += a[:, 1]; a[:, 2] += a[:, 1]; return a
def quads(h, b, V, mat, Q, tint=(1, 1, 1)):
    """Q: [(corners (n, 3), uv (n, 2), light {hour: (n, 3)})…], flat pieces of three corners or more, seen from the side their corners go round against the clock; V: {hour: codes}, lengthened alike"""
    P, N, U, I, L = [], [], [], [], {k: [] for k in V}
    for p, u, l in Q:
        p = np.array(p, float); n = np.cross(p[1] - p[0], p[2] - p[0]); n /= np.linalg.norm(n); a = sum(len(x) for x in P); P.append(p); N.append(np.tile(n, (len(p), 1))); U.append(np.array(u, float)); I += [[a, a + i, a + i + 1] for i in range(1, len(p) - 1)]; [L[k].append(np.array(l[k], float)) for k in V]
    P, N, U = np.concatenate(P), np.concatenate(N), np.concatenate(U); n = len(P); q = dict(mat=next(i for i, m in enumerate(h['mats']) if m['id'] == mat), node=-1, zone='', nv=n, ni=len(I) * 3, v0=h['nv'], z='')
    lo, hi = P.min(0) - 1e-3, P.max(0) + 1e-3; ul, uh = U.min(0) - 1e-5, U.max(0) + 1e-5; q['box'] = [round(float(x), 5) for x in (*lo, *hi)]; q['uvb'] = [round(float(x), 6) for x in (*ul, *uh)]
    def put(k, a, c): b.extend(b'\0' * (-len(b) % 8)); q[k] = len(b); b.extend(a.tobytes())
    put('p', np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16), 3); put('n', np.round(np.c_[N, np.zeros(n)] * 127).astype(np.int8), 4); put('u', np.round((U - ul) / (uh - ul) * 65535).astype(np.uint16), 2); put('l', np.full((n, 2), 65535, np.uint16), 2)
    if h['mats'][q['mat']].get('tint'): put('k', np.tile(np.round(np.sqrt(np.array(tint, float)) * 255).astype(np.uint8), (n, 1)), 3)
    put('i', np.array(I, np.uint16), 1); h['meshes'].append(q); h['nv'] += n
    for k, (a, s) in V.items(): c = np.log2(1 + np.maximum(np.concatenate(L[k]), 0) / s) / 16 * 255; V[k] = (np.concatenate([a, np.round(c).clip(0, 255).astype(np.uint8)]), s)
def tone(h, b, mat, where, by):
    """a paint made lighter or darker where where(corners, normals) holds: its tint is written on the corners, as its root"""
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] == mat and q.get('k') is not None]:
        P = points(b, q); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; w = where(P, N)
        if not w.any(): continue
        K = arr(b, q, 'k', np.uint8, 3).astype(float); K[w] = np.clip(K[w] * np.sqrt(np.array(by, float)), 0, 255); b.extend(b'\0' * (-len(b) % 4)); q['k'] = len(b); q['z'] = (q.get('z') or '').replace('k', '') + 'k'; b.extend(steps(np.round(K).astype(np.uint8)))
def light_at(h, b, V, pts, mats, n, tol=.35):
    """the light written on the nearest flat piece of these paints that faces n, straight behind each point (hours as in V)"""
    import cv2; n = np.array(n, float); C = []
    for q in h['meshes']:
        if h['mats'][q['mat']]['id'] not in mats or q['node'] >= 0: continue
        P = points(b, q); I = arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3); L = arr(b, q, 'l', np.uint16, 2) / 65535.; A, B, D = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]; g = np.cross(B - A, D - A); s = np.linalg.norm(g, axis=1); w = (s > 1e-9) & ((g @ n) / np.maximum(s, 1e-12) > .97); C.append((A[w], B[w], D[w], (g[w].T / s[w]).T, L[I[w]], I[w].astype(np.int64) + q['v0']))
    A, B, D, g, L, I = (np.concatenate([c[i] for c in C]) for i in range(6)); out = {k: np.zeros((len(pts), 3)) for k in V}
    for j, p in enumerate(pts):
        d = ((p - A) * g).sum(1); r = p - d[:, None] * g; e = lambda u, v: (np.cross(v - u, r - u) * g).sum(1) >= -1e-6; i = np.where(e(A, B) & e(B, D) & e(D, A) & (abs(d) < tol))[0]
        if not len(i): out_ = None
        else: i = i[np.argmin(abs(d[i]))]; out_ = i
        for k, (a, s, pg) in V.items():
            if out_ is None: out[k][j] = np.nan; continue
            uv = np.linalg.lstsq(np.stack([B[i] - A[i], D[i] - A[i]], 1), r[i] - A[i], rcond=None)[0]; w = np.array([1 - uv.sum(), *uv])
            if L[i][:, 0].max() > .9999: c = w @ a[I[i]]
            else: x = w @ L[i]; H, W = pg.shape[:2]; c = pg[min(H - 1, int(x[1] * H)), min(W - 1, int(x[0] * W))]
            out[k][j] = (2. ** (np.asarray(c, float) / 255 * 16) - 1) * s
    for k in out: m = np.isnan(out[k][:, 0]); out[k][m] = np.median(out[k][~m], 0) if (~m).any() else 1.
    return out
def west(h, b, V):
    """beyond the yard: on the roof of the block of panels its huts and its tank; behind it the towers of Liễu Giai and Kim Mã where the film has them"""
    S = json.load(open('/home/claude/vb/make/pic/quarter.json')); QW, QH = S['size']; uvq = lambda n, u, v: ((S['at'][n][0] + u * S['at'][n][2]) / QW, 1 - (S['at'][n][1] + v * S['at'][n][3]) / QH); eye = np.array([.55, 1.53, -1.6]); new = []
    for a, d, y in ((286, 150, 13.9), (300.5, 170, 16.9), (308, 185, 21.9)):
        x, z = d * np.sin(np.radians(a)), -d * np.cos(np.radians(a)); near = lambda P, r=19: np.hypot(P[:, 0] - x, P[:, 2] - z) < r; drop(h, b, 'winfar', lambda P, N: near(P)); drop(h, b, 'stucco', lambda P, N: near(P) & (P[:, 1] > y))
    drop(h, b, 'stucco', lambda P, N: (P[:, 0] > -32.2) & (P[:, 0] < -25.4) & (P[:, 2] > -10) & (P[:, 2] < 1.2) & (P[:, 1] > 2.56) & (P[:, 1] < 3.7))
    L = light_at(h, b, V, np.array([[-24.95, 1.9, -1.4]]), ('stucco', 'quarter'), (.97, 0, -.25), 1.); L = {k: L[k][0] for k in V}; T = S['towers']; off = lambda n, az: -.58 if n == 'W_C' else -1.57 + .0785 * (min(az, 289) - 272)
    def board(n, D, poly, lift=0., k=1.):
        """a piece of a picture, set square to the sight line, D metres off or on the upright plane D = (x, z, x, z); lift: rows of the picture it is moved down by"""
        _, a0, a1, e0, e1 = T[n]; Q = []
        for u, v in poly:
            az = a0 + u * (a1 - a0); el = np.radians(e1 - (v + lift) * (e1 - e0) + off(n, az)); s = np.array([np.sin(np.radians(az)), -np.cos(np.radians(az))])
            if np.ndim(D): p, q = np.array(D[:2], float), np.array(D[2:], float); t = np.linalg.solve(np.stack([s, p - q], 1), p - eye[[0, 2]])[0]
            else: c = np.radians((a0 + a1) / 2); t = D / (s @ [np.sin(c), -np.cos(c)])
            Q.append([eye[0] + s[0] * t, eye[1] + np.tan(el) * t, eye[2] + s[1] * t])
        Q = np.array(Q); uv = [uvq(n, u, v) for u, v in poly]; f = np.cross(Q[1] - Q[0], Q[2] - Q[0]) @ (eye - Q[0]) < 0; o = slice(None, None, -1 if f else 1); new.append((Q[o], uv[o], {k_: np.tile(L[k_] * k, (len(Q), 1)) for k_ in V}))
    R = lambda u0, v0, u1, v1: [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]
    [board('W_A', 330, q) for q in ([(.08, .72), (.28, .72), (.28, .105), (.24, .115), (.08, .24)], R(.28, .105, .96, .72), [(.43, .105), (.96, .105), (.96, .092), (.70, .075), (.43, .1)])]; [board('W_A', 330, R(.08, .484, .96, .72), .236 * i) for i in (1, 2, 3)]
    [board('W_B', 360, q) for q in ([(.03, .88), (.26, .88), (.26, .11), (.2, .13), (.03, .22)], [(.26, .88), (.62, .88), (.62, .155), (.26, .11)], [(.62, .88), (.875, .88), (.875, .03), (.8, .005), (.72, .005), (.62, .03)], [(.875, .88), (.945, .88), (.945, .12), (.875, .14)])]; [board('W_B', 360, R(.03, .46, .945, .78), .42 + .32 * i) for i in (0, 1, 2)]
    board('W_C', 300, R(.035, .03, .985, .86)); [board('W_C', 300, R(.035, .03, .985, .34), -.31 * i) for i in (1, 2)]; [board('W_C', 300, R(.035, .55, .985, .86), .31 * i) for i in (1, 2)]
    [board('W_0', 240, R(*q)) for q in ((.02, .62, .99, .99), (.2, .24, .43, .62), (.43, .13, .8, .62), (.8, .29, .955, .62))]; [board('W_0', 240, R(.02, .8, .99, .99), .19 * i) for i in (1, 2, 3)]
    F = (-24.4, 2.6, -27.8, -10.7); B = (-25.4, 2.6, -28.8, -10.7)
    [board('W_R', d, q) for d, q in ((B, [(.035, .52), (.325, .52), (.325, .165), (.18, .115), (.11, .108), (.055, .16), (.035, .18)]), (F, [(.325, .5), (.415, .5), (.415, .22), (.39, .19), (.35, .19), (.325, .22)]), (F, R(.4, .255, .535, .52)), (F, R(.385, .236, .56, .262)), (F, [(.54, .62), (.655, .64), (.64, .49), (.56, .46), (.54, .39)]),
                                         (B, [(.655, .64), (.8, .68), (.8, .46), (.65, .43)]), (B, [(.805, .9), (.96, .92), (.96, .53), (.805, .49)]), (B, [(.6, .41), (.78, .5), (.96, .55), (.96, .397), (.66, .375)]))]
    W3 = {k: (a, s) for k, (a, s, _) in V.items()}; quads(h, b, W3, 'quarter', new); return {k: (*W3[k], V[k][2]) for k in V}
def apart(h, b, middles, name):
    """the triangles whose middles are among these become a part of their own (a node with that name), so that a page can leave them out: the houses drawn only to fill the view, where the city's own stand"""
    from scipy.spatial import cKDTree
    t = cKDTree(middles); h['nodes'].append(dict(name=name, at=[0, 0, 0], kind='')); k = len(h['nodes']) - 1; n_ = 0
    for q in [q for q in h['meshes'] if q['node'] < 0]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); d, _ = t.query(points(b, q)[I].mean(1), distance_upper_bound=.012); w = np.isfinite(d); n_ += int(w.sum())
        if w.all(): q['node'] = k; continue
        if not w.any(): continue
        m = dict(q, node=k)
        for g, s in ((q, ~w), (m, w)): reindex(b, g, I[s], T)
        h['meshes'].append(m)
    print(name, n_, 'triangles of', len(middles))
def gaps(h, b, V, paint=(86, 92, 95)):
    """the sheet behind a roller door's slats (shops.py: shutter): its light was written down too coarsely for gaps of two centimetres and ran from black to white along them. It gets one light, a seventh of what it has on the whole: V as in west()"""
    n_ = 0
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] == 'pl']:
        K = arr(b, q, 'k', np.uint8, 3).astype(int); w = np.flatnonzero(abs(K - paint).max(1) <= 1)
        if not len(w): continue
        L = arr(b, q, 'l', np.uint16, 2); w = w[L[w, 0] < 65500]; w = w[:len(w) // 4 * 4]; Q = w.reshape(-1, 4); n_ += len(Q)
        for k, (C, f, im) in V.items():
            H_, W_ = im.shape[:2]
            for c in Q: u = L[c].astype(float) / 65535 * [W_, H_]; (x0, y0), (x1, y1) = u.min(0), u.max(0); a = im[int(y0):int(np.ceil(y1)) + 1, int(x0):int(np.ceil(x1)) + 1].reshape(-1, 3).astype(float) / 255; l = (2 ** (16 * a) - 1).mean(0) * .15; C[q['v0'] + c] = np.round(np.log2(1 + l) / 16 * 255).astype(C.dtype)
        L[w] = 65535; b.extend(b'\0' * (-len(b) % 4)); q['l'] = len(b); q['z'] = (q.get('z') or '').replace('l', '') + 'l'; b.extend(steps(L))
    print('roller doors', n_)
UNDER = dict(sang=(.26, .27, .28), chieu=(.30, .31, .34), toi=(.012, .012, .012))      # what the undersides that did get their light have of it, in the middle
def undersides(h, b, V, dark=.004, least=.02):
    """awnings, sheets of roof and what else is drawn as two skins with nothing between: the lower skin lay on the upper one when the light was traced, and stayed black by day. It gets the light such faces have elsewhere. V as in west()"""
    n_ = 0
    for q in h['meshes']:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); P = points(b, q); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; w = np.flatnonzero(N[I].mean(1)[:, 1] < -.45)
        if not len(w): continue
        p = P[I[w]]; w = w[np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1) / 2 > least]
        if not len(w): continue
        L = arr(b, q, 'l', np.uint16, 2); t = I[w].astype(np.int64); lm = L[t][:, :, 0].max(1) < 65500; bad = np.ones(len(w), bool)
        for k in [k for k in ('sang', 'chieu') if k in V]:
            C, f, im = V[k]; H_, W_ = im.shape[:2]; u = (L[t].astype(float).mean(1) / 65535 * [W_, H_]).astype(int); page = 2 ** (16 * im[np.minimum(u[:, 1], H_ - 1), np.minimum(u[:, 0], W_ - 1)].astype(float) / 255) - 1; own = 2 ** (16 * C[q['v0'] + t].astype(float).max(1) / 255) - 1; bad &= np.where(lm[:, None], page, own).max(1) * f < dark
        v = np.unique(t[bad])
        if not len(v): continue
        n_ += int(bad.sum())
        for k, (C, f, im) in V.items(): C[q['v0'] + v] = np.round(np.log2(1 + np.array(UNDER[k]) / f) / 16 * 255).astype(C.dtype)
        if (L[v, 0] < 65500).any(): L[v] = 65535; b.extend(b'\0' * (-len(b) % 4)); q['l'] = len(b); q['z'] = (q.get('z') or '').replace('l', '') + 'l'; b.extend(steps(L))
    print('undersides', n_)
CANVAS = {(67, 58, 51): (176, 92, 80), (52, 43, 39): (112, 88, 76), (39, 90, 160): (62, 124, 208)}      # what the lower side of each was painted, and how it looks with the sun coming through
def canvas(h, b, V, light=dict(sang=(.85, .88, .95), chieu=(.75, .74, .78), toi=(.03, .028, .026))):
    """the undersides of the canvas awnings over shops and stalls: the sun comes through cloth, it does not leave it black"""
    n_ = 0
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] == 'cl' and 'k' in q]:
        K = arr(b, q, 'k', np.uint8, 3); N = arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; was = K.astype(int).copy(); w = np.zeros(len(K), bool)
        for a, c in CANVAS.items(): s = (abs(was - a).max(1) <= 1) & (N[:, 1] < -.45); K[s] = c; w |= s
        w = np.flatnonzero(w)
        if not len(w): continue
        n_ += len(w); L = arr(b, q, 'l', np.uint16, 2); L[w] = 65535; z = q.get('z') or ''
        for k, (C, f, im) in V.items(): C[q['v0'] + w] = np.round(np.log2(1 + np.array(light[k]) / f) / 16 * 255).astype(C.dtype)
        for m, A in (('k', K), ('l', L)): b.extend(b'\0' * (-len(b) % 4)); q[m] = len(b); b.extend(steps(A)); z = z.replace(m, '') + m
        q['z'] = z
    print('canvas', n_)
def kerbs(h, b, G=-13.4):
    """the dust along Vạn Bảo's kerbs is the road itself, a little paler, not a strip of another stone; the canvas let down before the tea stall and the towels in the yard are woven"""
    on = lambda P, N: (abs(P[:, 1] - G - .004) < .006) & (N[:, 1] > .9) & (P[:, 0] > 19) & (P[:, 0] < 30.5) & (abs(P[:, 2]) < 64)
    split(h, b, 'concrete', dict(next(m for m in h['mats'] if m['id'] == 'asphalt'), nmap=None, id='dust'), on); tone(h, b, 'dust', on, (2.15, 2.2, 2.4)); paint(h, dict(rag=dict(map='cloth', nmap='weave_n', tile=[.3, .3], nk=.4)))
    if any(m['id'] == 'hexpave' for m in h['mats']): paint(h, dict(hexpave=dict(map='oldwalk')))      # (the walk was cement until after 2013: oldwalktex.py)
def pieces(h, b, mats, inside):
    """takes away whatever hangs together and has its middle where inside(middles) holds"""
    from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import connected_components; n_ = 0
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] in mats and q['node'] < 0]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3).astype(np.int64); P = points(b, q); u, v = np.unique(np.round(P * 500).astype(np.int64), axis=0, return_inverse=True); J = v.ravel()[I]; c = connected_components(csr_matrix((np.ones(2 * len(J)), (np.r_[J[:, 0], J[:, 1]], np.r_[J[:, 1], J[:, 2]])), (len(u), len(u))), False)[1][J[:, 0]]
        k = c.max() + 1; lo, hi = np.full((k, 3), 1e9), np.full((k, 3), -1e9)
        for a in range(3): np.minimum.at(lo, c, P[I[:, a]]); np.maximum.at(hi, c, P[I[:, a]])
        w = (inside((lo + hi) / 2) & ((hi - lo).max(1) < 2.4))[c]; n_ += int(w.sum())
        if w.any(): reindex(b, q, I[~w], T)
    print('pieces taken away', n_)
def front(h, b, V, G=-13.4, XB=10.546, XF=11.506):
    """the yard before the block, for whoever walks in it (frontyard.py): the joints of its cement and its cracks were lines of paint that shone; the damp at the foot of the house's wall stood there in peaks, cut out with a knife; round the posts of the old wall one looked through a
    crack of seven centimetres; and the wall itself was darker than it is (the street pictures of April 2017: it gives back half of what the pavement does). V as in west()"""
    from frontyard import level; from streetside import WF; rnd = np.random.default_rng(12)
    pieces(h, b, ('mt', 'pl', 'me', 'gl', 'rub', 'chrome', 'steel', 'paint'), lambda c: (c[:, 0] > 11.92) & (c[:, 0] < 15.95) & (c[:, 2] > 7.62) & (c[:, 2] < 9.9) & (c[:, 1] > G + .02) & (c[:, 1] < G + 1.25))      # (of the motorbikes along number 34's wall the five across from those at the yard's ledge: between the two rows nobody came through)
    on = lambda P, N: (P[:, 0] > XF - .1) & (P[:, 0] < 18.3) & (P[:, 2] > -13.7) & (P[:, 2] < 5.8) & (N[:, 1] > .9) & (abs(P[:, 1] - G - level(P[:, 0], P[:, 2]) - .012) < .006)
    split(h, b, 'mt', dict(id='joint', metal=0, rough=1, map=None, nmap=None), on); tone(h, b, 'joint', lambda P, N: np.ones(len(P), bool), (.42, .42, .42))
    drop(h, b, 'greywash', lambda P, N: (N[:, 0] > .9) & ((abs(P[:, 0] - XB) < .004) | (abs(P[:, 0] - XF) < .004)) & (P[:, 1] > G + .3) & (P[:, 1] < G + 1.15) & (P[:, 2] > -13.2) & (P[:, 2] < 6.4))
    wall = lambda P, N: (P[:, 1] > G + .2) & (P[:, 1] < G + 3.75) & (((N[:, 0] > .9) & ((abs(P[:, 0] - XB + .006) < .01) | (abs(P[:, 0] - XF + .006) < .01)) & (P[:, 2] > -13.3) & (P[:, 2] < 6.5)) | ((N[:, 2] > .9) & (abs(P[:, 2] + .11) < .01) & (P[:, 0] > XB - .1) & (P[:, 0] < XF + .1)))
    m = next(m for m in h['mats'] if m['id'] == 'stucco'); split(h, b, 'stucco', dict(id='frontwall', map='limewhite', nmap='lime_n', nk=.6, tile=[2.9, 2.9], color=[round(c * k, 4) for c, k in zip(m['color'], (.98, .97, 1.06))]), wall)      # (limewash, patched and rubbed, not a coat of paint)
    m = next(m for m in h['mats'] if m['id'] == 'yardcon'); split(h, b, 'yardcon', dict(id='frontcon', color=[round(c * k, 4) for c, k in zip(m['color'], (1.05, 1., .91))]), lambda P, N: (P[:, 0] > XB - .2) & (P[:, 0] < 18.6) & (P[:, 2] > -14) & (P[:, 2] < 6.5))
    W3 = {k: (a, s) for k, (a, s, _) in V.items()}; full = lambda: {k: (*W3[k], V[k][2]) for k in V}
    for (hi, lo, var, tint), d in zip(((.42, .25, .20, (.52, .47, .36)), (.27, .15, .14, (.40, .365, .29)), (.13, .07, .06, (.27, .25, .21))), (.0025, .004, .0055)):      # damp along the foot: three washes, one over the other, their upper edges as the wall drank it
        new = []
        for x, runs, foot in ((XB - .006, ((6.32, 6.08), (3.50, 2.79), (1.88, -.11)), .60), (XF - .006, ((-.11, -.55), (-3.05, -3.55), (-4.45, -7.30), (-9.66, -10.35), (-11.2, -13.05)), .56)):
            for a, c in runs:
                n = max(2, int((a - c) / .045)); Z = np.linspace(a, c, n + 1); q = np.arange(n + 1); s = sum(np.interp(Z, np.sort(np.linspace(c - .3, a + .3, max(4, int((a - c + .6) / w)))), rnd.normal(0, 1, max(4, int((a - c + .6) / w)))) * g for w, g in ((.9, .55), (.28, .32), (.09, .20))); H = foot + np.clip(lo + (hi - lo) * .5 + var * s * .55, .015, hi * 1.5)
                m = np.linspace(a, c, max(2, int((a - c) / .5)) + 1); L = light_at(h, b, full(), np.array([[x + .01, G + foot + .22, z] for z in m]), ('stucco', 'frontwall'), (1, 0, 0), .06); l = {k: np.stack([np.interp(-Z, -m, L[k][:, i]) for i in range(3)], 1) for k in V}
                for i in range(n): p = [(x + d, G + foot - .16, Z[i]), (x + d, G + foot - .16, Z[i + 1]), (x + d, G + H[i + 1], Z[i + 1]), (x + d, G + H[i], Z[i])]; new.append((p, [(-v[2], v[1]) for v in p], {k: l[k][[i, i + 1, i + 1, i]] for k in V}))
        quads(h, b, W3, 'stucco', new, tint)
    new = []; L = light_at(h, b, full(), np.array([[XB + .01, G + 3.1, 4.]]), ('stucco', 'frontwall'), (1, 0, 0), .06); day = {k: L[k][0] for k in V}
    def bar(x0, y0, z0, x1, y1, z1):
        p = lambda a, b_, c: ((x0, x1)[a], (y0, y1)[b_], (z0, z1)[c]); [new.append((q, [(0, 0)] * 4, {k: np.tile(day[k], (4, 1)) for k in V})) for q in ((p(1, 0, 1), p(1, 0, 0), p(1, 1, 0), p(1, 1, 1)), (p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)), (p(0, 1, 1), p(1, 1, 1), p(1, 1, 0), p(0, 1, 0)), (p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)), (p(1, 0, 0), p(0, 0, 0), p(0, 1, 0), p(1, 1, 0)))]
    bar(XB - .004, G + 3.22, 4.19, XB + .034, G + 3.258, 5.39); bar(XF + .16, G + 3.11, -1.83, XF + .22, G + 3.17, -1.77); bar(16.87, G + 2.42, -1.68, 16.93, G + 2.48, -1.62); quads(h, b, W3, 'bulbg', new)      # (yardlight.py: LIT)
    new = []; T = G + 1.70; ys = np.linspace(G, T, 5)                                                                  # the posts' cheeks
    for z0, z1, xi, xo in ((-1.900, -1.630, 17.973, 18.353), (-11.860, -11.620, 17.5795, 17.9595), (-3.770, -3.490, 17.934, 18.314), (-7.710, -7.410, 17.633, 18.013), (-9.720, -9.450, 17.591, 17.971), (0., .170, 18.01, 18.390), (3.260, 3.580, 18.077, 18.457)):
        for z, s in ((z0, -1), (z1, 1)):
            for x0, x1, nx in ((xi, xi + .10, -1), (xo - .10, xo, 1)):
                pts = np.array([[(xi if nx < 0 else xo) - nx * .03 + nx * .035, y, (z0 + z1) / 2] for y in np.clip(ys, G + .06, T - .06)]); L = light_at(h, b, full(), pts, ('oldwall', 'yardwall'), (nx, 0, 0), .2)
                for i in range(4):
                    p = [(x0, ys[i], z), (x1, ys[i], z), (x1, ys[i + 1], z), (x0, ys[i + 1], z)]; o = [0, 1, 2, 3] if s > 0 else [1, 0, 3, 2]; new.append(([p[j] for j in o], [(p[j][0], p[j][1]) for j in o], {k: L[k][[i, i, i + 1, i + 1]][o] * .62 for k in V}))
    quads(h, b, W3, 'oldwall', new, (.40, .35, .28)); near = lambda P, N: (P[:, 0] > 17.4) & (P[:, 0] < 18.75) & (P[:, 2] > -13.8) & (P[:, 2] < 5.3) & (P[:, 1] < G + 2.1)
    paint(h, dict(yardwall=dict(by=(1.75, 1.72, 1.64)))); m = next(m for m in h['mats'] if m['id'] == 'oldwall'); split(h, b, 'oldwall', dict(id='oldwallin', color=[round(c * 1.5, 4) for c in m['color']]), near); print('the yard', len(new), 'cheeks'); return full()
def mouth34(h, b, G=-13.4, end=38.35):
    """the pavement of six-sided stones before number 34, and its kerb, had been laid in one piece across the mouth of alley 34 as well: they stop at the corner, where the alley's own ground comes out to the road"""
    n_ = 0
    for q in [q for q in h['meshes'] if h['mats'][q['mat']]['id'] in ('hexpave', 'concrete')]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3).astype(int); P = points(b, q); t = P[I]; w = np.flatnonzero((t[:, :, 2].max(1) > 42.9) & (t[:, :, 2].max(1) < 43.1) & (t[:, :, 2].min(1) < 23.1) & (t[:, :, 2].min(1) > 22.9) & (t[:, :, 1].max(1) < G + .2) & (t[:, :, 0].min(1) > 17) & (t[:, :, 0].max(1) < 23.5))
        if not len(w): continue
        A = {k: arr(b, q, k, np.uint16, c).astype(float) for k, c in (('p', 3), ('u', 2), ('l', 2))}; left = [set(I[i]) for i in w]; quads_ = []
        while left:
            g = left.pop()
            while any(g & o for o in left): o = next(o for o in left if g & o); left.remove(o); g |= o
            quads_.append(sorted(g))
        for g in quads_:
            g = np.array(g); f, c = g[P[g, 2] > 40], g[P[g, 2] < 26]; key = lambda v: (np.round(P[v, 1], 1), P[v, 0]); f, c = (sorted(e, key=lambda v: (round(float(P[v, 1]) * 20), float(P[v, 0]))) for e in (f, c)); u = (43. - end) / 20.; n_ += 1
            for i, j in zip(f, c):
                for k in A: A[k][i] += (A[k][j] - A[k][i]) * u
        for k, a in A.items(): b.extend(b'\0' * (-len(b) % 4)); q[k] = len(b); q['z'] = (q.get('z') or '').replace(k, '') + k; b.extend(steps(np.round(a).astype(np.uint16)))
    print('pieces of pavement cut back at the alley', n_)
def moved(h, b):
    """the white cage with its plants and the red cloth outside the third floor's hall hang on the wing's wall: they are drawn with it now (yardwing.py, in `far`), where the film has them; what was baked with the hall goes"""
    for m in ('pl', 'leaves', 'mt', 'greywash', 'cl'): drop(h, b, m, lambda P, N: (P[:, 0] > -4.54) & (P[:, 0] < -3.9) & (P[:, 1] > -9.03) & (P[:, 1] < -7.09) & (P[:, 2] > -13.33) & (P[:, 2] < -11.13))
def evening(h, b, G=-13.4, where=lambda m: True):
    """who is at home in alley 34, lane 260 and block 222C, and in the houses west of the yard, when it gets dark: there is no picture of it by night, so the dice say it, window by window, as they do for the city's houses (engine/city/work.js); one looks into one of six rooms (rooms.py: litrooms)"""
    i0 = next(i for i, m in enumerate(h['mats']) if m['id'] == 'gl'); h['mats'].append(dict(h['mats'][i0], id='glroom', emi=[.8, .8, .8], emap='litrooms', clamp=True, lamp='panes')); new = len(h['mats']) - 1
    for q in [q for q in h['meshes'] if q['mat'] == i0]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); P = points(b, q); t = P[I]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); A = np.linalg.norm(n, axis=1) / 2; n = n / np.maximum(1e-9, 2 * A)[:, None]
        big = np.flatnonzero((A > .1) & (abs(n[:, 1]) < .2)); lo, hi = t[big].min(1) - .09, t[big].max(1) + .09; own = np.arange(len(big))      # (panes that all but touch and look the same way are one window)
        def root(i):
            while own[i] != i: i = own[i]
            return i
        for i in range(len(big)):
            for j in np.flatnonzero((lo[:i] < hi[i]).all(1) & (hi[:i] > lo[i]).all(1) & (n[big[:i]] @ n[big[i]] > .95)): own[root(i)] = root(j)
        r = np.array([root(i) for i in range(len(big))]); lit = np.zeros(len(I), bool); U = np.zeros((len(P), 2)); k_ = 0
        for k in np.unique(r):
            g = big[r == k]; V = np.unique(I[g]); c = P[V]; a, z = c.min(0), c.max(0); m = (a + z) / 2; d = np.random.default_rng([int(abs(v) * 10) for v in m]).random(2); up = m[1] - G
            if d[0] > (.36 if up > 2.4 else .2) or z[1] - a[1] < .4 or not where(m): continue
            e = np.array([-n[g[0]][2], n[g[0]][0]]); e = e / np.linalg.norm(e); w = c[:, [0, 2]] @ e; w = (w - w.min()) / max(1e-6, np.ptp(w)); v = (c[:, 1] - a[1]) / (z[1] - a[1]); room = int(d[1] * 6); U[V] = np.c_[(room % 3 + .02 + .96 * w) / 3, (1 - room // 3 + .02 + .96 * v) / 2]; lit[g] = True; k_ += 1
        print('  windows lit', k_, 'of', len(np.unique(r)))
        if k_: x = dict(q, mat=new, uvb=[0, 0, 1, 1]); reindex(b, x, I[lit], T); b.extend(b'\0' * (-len(b) % 4)); x['u'] = len(b); x['z'] = (x.get('z') or '').replace('u', '') + 'u'; b.extend(steps(np.round(U * 65535).astype(np.uint16))); h['meshes'].append(x); reindex(b, q, I[~lit], T)
def estate(src, dst, only=None):
    """every set of the estate, each with its hours, from the folders where it was made to where the site takes it from"""
    import os, glob, cv2
    f = {os.path.basename(q): q for d in src for q in glob.glob(d + '/*')}
    for n in sorted({k[:-5] for k in f if k.endswith('.glow') and '-' not in k}):
        if only and n not in only: continue
        h, b = load(f[n + '.glow']); hs = [k for k in ('sang', 'chieu', 'toi') if f'{n}-{k}.glow' in f]; H = {k: load(f[f'{n}-{k}.glow']) for k in hs}; V = {k: (dec(H[k][1], h['nv']), H[k][0]['scale'] / (2 ** 16 - 1), cv2.imread(f[f'{n}-{k}.webp'])[:, :, ::-1]) for k in hs}
        if n == 'far': V = west(h, b, V); V = front(h, b, V); gaps(h, b, V); tone(h, b, 'glasswall', lambda P, N: np.ones(len(P), bool), (.40, .54, .64)); kerbs(h, b); mouth34(h, b); evening(h, b, where=lambda m: m[0] < -14); import pickle; E_ = pickle.load(open('/home/claude/vb/out/estate.pkl', 'rb')); apart(h, b, E_['ring'], 'ring'); apart(h, b, E_['beyond'], 'beyond')      # (the Lotte tower's glass, steel blue against the evening: 3110: 78 s)
        if n in ('fifth', 'lower'): paint(h, PAINT)
        if n == 'lower': moved(h, b)
        if n == 'ngo': evening(h, b)
        undersides(h, b, V); canvas(h, b, V)
        if n == 'home': split(h, b, 'bamboo', dict(id='bamboow', map='bamboow'), lambda P, N: P[:, 0] < 0); paint(h, dict(PAINT, bamboow=dict(two=False, by=(1.02, .94, 1.06))))
        save(f'{dst}/{n}.glow', h, b)
        for k in hs: g = dict(H[k][0]); [b_.__setitem__(5, .1) for q_, b_ in (g.get('box') or {}).items() if q_[:7] == 'gallery']; save(f'{dst}/{n}-{k}.glow', g, enc(V[k][0])); import shutil; shutil.copy(f[f'{n}-{k}.webp'], dst)
        yield n, h
