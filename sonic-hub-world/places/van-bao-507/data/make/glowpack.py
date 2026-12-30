"""From shapes (kit.py) and what they wear to the files a page reads (engine/glow.js): the shapes once, the light once an hour."""
import sys, os, json, gzip, struct, time, numpy as np, cv2
sys.path.insert(0, '/home/claude/vb/rt2'); from glow import *
from kit import lay
RANGE = 16.                      # stops from the brightest light a page holds down to its foot: code = log2(1 + light / top * (2^RANGE - 1)) / RANGE
def code(a, top): return np.log2(1 + np.clip(a / top, 0, 1) * (2 ** RANGE - 1)) / RANGE
def lin(c):
    if isinstance(c, str): c = [int(c.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = np.array(c, float); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def put(path, head, arrays):
    """head may name its arrays by number; each starts on a multiple of 8"""
    ofs, at = [], 0
    for a in arrays: at = (at + 7) // 8 * 8; ofs.append(at); at += a.nbytes
    def fix(o): return {k: fix(v) for k, v in o.items()} if isinstance(o, dict) else [fix(v) for v in o] if isinstance(o, list) else ofs[int(o[1:])] if isinstance(o, str) and o[:1] == '@' and o[1:].isdigit() else o
    j = json.dumps(fix(head), ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8); b = bytearray(at)
    for a, k in zip(arrays, ofs): b[k:k + a.nbytes] = np.ascontiguousarray(a).tobytes()
    open(path, 'wb').write(gzip.compress(b'GLOW' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); return os.path.getsize(path)
def steps(a):
    """the same numbers as the step from each to the next, one component after the other, one byte after the other: a file packs them to half (engine/glow.js: unstep)"""
    a = np.ascontiguousarray(a); a = a[:, None] if a.ndim == 1 else a; B = a.dtype.itemsize; u, i = {1: (np.uint8, np.int8), 2: (np.uint16, np.int16), 4: (np.uint32, np.int32)}[B]; a = a.view(u)
    d = np.diff(a, axis=0, prepend=np.zeros((1, a.shape[1]), u)).view(i); z = ((d << 1) ^ (d >> (8 * B - 1))).view(u); return np.ascontiguousarray(z.T).view(np.uint8).reshape(a.shape[1], -1, B).transpose(0, 2, 1).copy().ravel()
def lighter(a):
    """(the numbers as they pack best, whether they are steps)"""
    import zlib; s = steps(a); return (s, True) if len(zlib.compress(s.tobytes(), 6)) < len(zlib.compress(np.ascontiguousarray(a).tobytes(), 6)) else (a, False)
def u16(a, lo, hi): return np.round((a - lo) / np.maximum(hi - lo, 1e-9) * 65535).clip(0, 65535).astype(np.uint16)
class Place:
    """m: Kit.done() · mats: {name: what it wears} · pics: folder of the pictures"""
    def __init__(s, m, mats, pics, W=2048, maxH=2048, scale=1, zone=None, near=5e-4):
        s.m, s.mats, s.pics, s.W = m, mats, pics, W; t = time.time(); s.LM, s.H, s.k = lay(m, W, scale, maxH); s.H = int((s.H + 15) // 16 * 16); s.near = near
        miss = [n for n in m['mats'] if n not in mats]; assert not miss, f'no such material: {miss}'
        z = zone(m['P'][m['T']].mean(1), m) if zone else np.zeros(len(m['T']), int); s.zoneNames = getattr(zone, 'names', ['']); s.z = z
        s.on = s.LM[:, 0] >= 0; used = m['charts'][:, 0] * m['charts'][:, 1] * m['charts'][:, 2] ** 2 * s.k ** 2; print(f"{len(m['T'])} triangles, {len(m['P'])} corners ({(~s.on).sum()} with their own light), {len(m['charts'])} charts on {s.W}×{s.H} at {s.k:.2f} ({used.sum() / s.W / s.H:.0%} full)", flush=True)
        s.ci = ci = m['C'][m['T'][:, 0]]; cs = np.minimum(m['charts'][:, 0], m['charts'][:, 1]) * m['charts'][:, 2] * s.k; s.many = np.where(ci < 0, 1, np.select([cs[ci] < 10, cs[ci] < 40], [5, 3], 1)).astype(np.uint8)
        # the order they are written in: by material, moving part and zone
        key = m['M'].astype(np.int64) * 1000000 + (m['D'] + 1) * 1000 + z; s.groups = []; order = np.argsort(key, kind='stable'); ks = key[order]; cuts = np.flatnonzero(np.diff(ks)) + 1; v0 = 0; s.vsrc = []
        for g in np.split(order, cuts):
            T = m['T'][g]; vs, inv = np.unique(T.ravel(), return_inverse=True); s.groups.append((int(m['M'][g[0]]), int(m['D'][g[0]]), int(z[g[0]]), vs, inv.reshape(-1, 3), v0)); v0 += len(vs); s.vsrc.append(vs)
        s.vsrc = np.concatenate(s.vsrc); s.nv = v0
    def shapes(s, path, zones=(), extra=None):
        m = s.m; A = []; meshes = []; names = m['mats']; ids = {}; mats = []
        def ref(a, q=None, k=''):
            if q is not None: a, y = lighter(a); q['z'] = q.get('z', '') + (k if y else '')
            A.append(a); return f'@{len(A) - 1}'
        for mi, nd, z, vs, T, v0 in s.groups:
            d = s.mats[names[mi]]
            if d.get('hidden'): continue
            if names[mi] not in ids:
                e = {k: v for k, v in d.items() if k in ('map', 'nmap', 'rmap', 'emap', 'tile', 'rough', 'metal', 'nk', 'alpha', 'opacity', 'two', 'flood', 'lamp', 'shine', 'sway', 'clamp', 'offset', 'depth', 'dyn')}; e['id'] = names[mi]; e['color'] = [round(float(x), 4) for x in lin(d.get('color', '#ffffff'))]
                if 'emi' in d: e['emi'] = [round(float(x), 4) for x in np.array(d['emi'], float)]
                if (m['K'][vs] != 1).any(): e['tint'] = True
                ids[names[mi]] = len(mats); mats.append(e)
            i = ids[names[mi]]; P = m['P'][vs]; org = np.array(m['nodes'][nd]['at']) if nd >= 0 else np.zeros(3); P = P - org; lo, hi = P.min(0), P.max(0); hi = np.maximum(hi, lo + 1e-4); U = m['U'][vs]; ul, uh = U.min(0), np.maximum(U.max(0), U.min(0) + 1e-6)
            q = dict(mat=i, node=nd, zone=s.zoneNames[z], nv=len(vs), ni=int(T.size), v0=v0, box=[round(float(x), 5) for x in (*lo, *hi)], uvb=[round(float(x), 5) for x in (*ul, *uh)]); q['p'] = ref(u16(P, lo, hi), q, 'p'); n8 = np.zeros((len(vs), 4), np.int8); n8[:, :3] = np.round(m['N'][vs] * 127); q['n'] = ref(n8, q, 'n'); q['u'] = ref(u16(U, ul, uh), q, 'u')
            L = np.full((len(vs), 2), 65535, np.uint16); o = s.on[vs]; L[o] = np.round(s.LM[vs][o] / [s.W, s.H] * 65535).clip(0, 65500); q['l'] = ref(L, q, 'l')
            if mats[i].get('tint') or (m['K'][vs] != 1).any(): q['k'] = ref(np.round(np.sqrt(m['K'][vs]) * 255).clip(0, 255).astype(np.uint8), q, 'k'); mats[i]['tint'] = True
            if 'sway' in s.mats[names[mi]]: q['w'] = ref(np.round(m.get('W', np.ones(len(m['P'])))[vs] * 255).clip(0, 255).astype(np.uint8), q, 'w')
            q['i'] = ref(T.ravel().astype(np.uint32 if len(vs) > 65535 else np.uint16), q, 'i'); meshes.append(q)
        for q in meshes:                                         # a material with a tint anywhere has one everywhere
            if mats[q['mat']].get('tint') and 'k' not in q: q['k'] = ref(np.full((q['nv'], 3), 255, np.uint8), q, 'k')
        head = dict(mats=mats, meshes=meshes, nodes=[{k: v for k, v in n.items()} for n in m['nodes']], zones=list(zones), nv=s.nv, **(extra or {})); b = put(path, head, A); print(f'{os.path.basename(path)}: {b / 1e6:.2f} MB, {len(meshes)} meshes', flush=True); return head
    def scene(s, sun=None, sky=None, lamps=(), portals=(), pshare=.5, others=()):
        """others: shapes of other files (Kit.done()) that stand round these: they give shade and colour, but get no light written down"""
        tex, tid, ms, Ps, Ts, Ms, Us, LMs, nv = [], {}, [], [], [], [], [], [], 0
        for w, m in enumerate((s.m, *others)):
            Kt = np.round(m['K'][m['T'][:, 0]] * 2000).astype(np.int64); key = m['M'].astype(np.int64) * 10 ** 12 + Kt[:, 0] * 10 ** 8 + Kt[:, 1] * 10 ** 4 + Kt[:, 2]; uq, first, MT = np.unique(key, return_index=True, return_inverse=True); base = len(ms)
            for f0 in first:
                n = m['mats'][m['M'][f0]]; d = s.mats[n]; a = lin(d.get('color', '#ffffff')) * m['K'][m['T'][f0, 0]] * (.5 if d.get('metal', 0) > .5 else 1); f = d.get('gflag', 0) | (TWO if d.get('two') else 0); t = -1
                if d.get('alpha') == 'cut' or d.get('cutlight'): f |= CUT
                if (d.get('opacity') is not None or d.get('alpha') == 'blend') and not d.get('shade') and not d.get('cutlight'): f |= SKIP
                if 'thin' in d: f |= THIN
                if d.get('lamp') and not d.get('map'): f |= SKIP
                if d.get('rough', .6) < .35 and not f & SKIP: f |= MIRROR
                if d.get('map') and os.path.exists(f"{s.pics}/{d['map']}.webp"):
                    if d['map'] not in tid:
                        im = cv2.imread(f"{s.pics}/{d['map']}.webp", cv2.IMREAD_UNCHANGED); k = (1024 if max(im.shape[:2]) > 1500 else 256) / max(im.shape[:2]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else im; im = im[..., [2, 1, 0, 3]] if im.shape[2] == 4 else np.dstack([im[..., ::-1], np.full(im.shape[:2], 255, np.uint8)]); tid[d['map']] = len(tex); tex.append(im)
                    t = tid[d['map']]
                ms.append(dict(alb=a, emi=np.array(d.get('emi', (0, 0, 0)), float) * d.get('emik', 1) * (0 if d.get('map') and d.get('lamp') else 1), tex=t, flag=f, par=(d.get('thin', 0), d.get('f0', .04), d.get('rough', .6) ** 2, 0)))
            uv = m['U'].copy(); mv = np.zeros(len(m['P']), int); mv[m['T'].ravel()] = np.repeat(m['M'], 3)
            for i, n in enumerate(m['mats']):
                t = s.mats[n].get('tile')
                if t: k = mv == i; uv[k] = uv[k] / t
            Ps.append(m['P']); Ts.append(m['T'] + nv); Ms.append(MT.reshape(-1) + base); Us.append(uv); LMs.append(s.LM if w == 0 else np.full((len(m['P']), 2), -1.)); nv += len(m['P'])
        s.sc = Scene(np.concatenate(Ps), np.concatenate(Ts), np.concatenate(Ms), np.concatenate(Us), ms, tex, LM=np.concatenate(LMs), sun=sun, sky=sky, lamps=lamps, portals=portals, pshare=pshare, near=s.near); return s.sc
    def light(s, spp=64, vspp=48, depth=6, seed=1, clean=True):
        """the light on the page and on the corners, for the scene as it is lit now"""
        t = time.time(); tri = getattr(s, 'tri', None); im, bad, s.tri = s.sc.map(s.W, s.H, tri, spp, depth, seed=seed, many=s.many); t1 = time.time(); ok = (s.tri >= 0) & (bad < .35)
        own = np.where(s.tri >= 0, s.ci[np.maximum(s.tri, 0)], -1); im = fill(im, ok, own=own); im = calm(im, ok, own) if clean else im; im = fill(np.maximum(im, 0), ok, own=own); t2 = time.time()
        i = np.flatnonzero(~s.on); X, N = s.m['P'][i], s.m['N'][i]; tv = s.m['T']; c = np.zeros((len(s.m['P']), 3)); cnt = np.zeros(len(c)); tc = s.m['P'][tv].mean(1)
        for k in range(3): np.add.at(c, tv[:, k], tc); np.add.at(cnt, tv[:, k], 1)
        c = c / np.maximum(cnt, 1)[:, None]; d = (c[i] - X) * .06; X = X + d - N * np.minimum((d * N).sum(1, keepdims=True), 0) + N * 6e-4      # a little in from the corner, so that it is not caught in what it stands on, but never down through a surface that bends away from it (a seat's front edge was black)
        L, b = s.sc.points(X, N, vspp, depth, seed=seed); V = np.zeros((len(s.m['P']), 3), np.float32); V[i] = L; bv = np.zeros(len(V)); bv[i] = b; V = smooth(s.m, V, bv, ~s.on); bk = np.isin(mv_ := np.array([n.split('#')[0] == 'bark' for n in s.m['mats']])[s.m['M']], [True]); vb = np.unique(s.m['T'][bk]) if bk.any() else np.zeros(0, int); vb = vb[~s.on[vb]]; V[vb] = np.maximum(V[vb], np.percentile(V[vb], 60, axis=0) * .4) if len(vb) else V[vb]
        lv = np.isin(np.array([n.split('#')[0] == 'leaves' for n in s.m['mats']])[s.m['M']], [True]); q = np.unique(s.m['T'][lv]) if lv.any() else np.zeros(0, int)
        if len(q) and len(q) % 4 == 0: V[q] = np.repeat(V[q].reshape(-1, 4, 3).mean(1), 4, 0)          # a spray of leaves is one leaf's thickness of light: evened over its four corners, half the noise and half the file
        print(f'  page {t1 - t:.0f} s, cleaned {t2 - t1:.0f} s, corners {time.time() - t2:.0f} s', flush=True); return im, V
    def again(s, im, V, spp=128, vspp=96, depth=5, seed=2):
        """a second look with what the first found (glow.c: glow_second): the same light, nearly free of grain"""
        n, h = s.sc.second(np.maximum(im, 0), np.maximum(V, 0), s.tri, len(s.m['P']), len(s.m['T'])); print(f'  bright spots: {n} in {h} heaps', flush=True); return s.light(spp, vspp, depth, seed)
    def where(s):
        """the real spot, the facing and the material under each lit texel: (row, column), points, normals, names"""
        r, c = np.nonzero(s.tri >= 0); t = s.tri[r, c]; T = s.m['T'][t]; Q = s.LM[T]; best = None
        for flip in (0, 1):
            p = np.stack([c + .5, (r + .5) if not flip else (s.H - r - .5)], 1).astype(float); a, b, d = Q[:, 0], Q[:, 1], Q[:, 2]; v0, v1, v2 = b - a, d - a, p - a; den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]; den = np.where(abs(den) < 1e-14, 1e-14, den); w1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den; w2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den; ok = ((w1 > -.2) & (w2 > -.2) & (w1 + w2 < 1.2)).mean()
            if best is None or ok > best[0]: best = (ok, w1, w2)
        ok, w1, w2 = best; w1, w2 = w1.clip(0, 1), w2.clip(0, 1); P = s.m['P'][T]; return (r, c), P[:, 0] + (P[:, 1] - P[:, 0]) * w1[:, None] + (P[:, 2] - P[:, 0]) * w2[:, None], s.m['N'][T[:, 0]], s.m['M'][t], ok
    def write(s, base, hour, im, V, scale=None, lamps=None, q=95, ref=None, extra=None):
        from PIL import Image
        top = scale or float(np.percentile(im[s.tri >= 0].max(1), 99.7)) * 1.6; a = np.round(code(im, top) * 255).clip(0, 255).astype(np.uint8); Image.fromarray(a).save(f'{base}-{hour}.webp', lossless=q >= 100, quality=100 if q >= 100 else q, method=4 if q >= 100 else 6)
        v = np.round(code(V[s.vsrc], top) * 255).astype(np.uint8); lum = im[s.tri >= 0] @ [.3, .59, .11]; zt = s.z[s.tri[s.tri >= 0]]; refs = {n: round(float(np.percentile(lum[zt == i], 45)), 4) for i, n in enumerate(s.zoneNames) if (zt == i).any()}; b = put(f'{base}-{hour}.glow', dict(scale=round(top, 4), ref=round(float(ref or np.percentile(lum, 60)), 4), lamps=lamps or {}, refs=refs, **(extra or {}), steps=1), [steps(np.stack([v[:, 0] - v[:, 1], v[:, 1], v[:, 2] - v[:, 1]], 1))])
        print(f"  {hour}: scale {top:.2f}, page {os.path.getsize(f'{base}-{hour}.webp') / 1e3:.0f} kB, corners {b / 1e3:.0f} kB", flush=True)
def fill(im, ok, n=14, own=None):
    """what is not lit (under a cupboard, between charts) takes the light beside it, so that nothing dark creeps in at the edges. own: which chart each texel is of (-1: none): what is covered
    takes the light of its own chart only — the chart beside it on the page may be a wall in the open day (behind a cornice, under a pot: a glow all round it)"""
    im = im.copy(); im[~ok] = 0; ok = ok.copy()
    if own is not None:
        h, w = ok.shape; todo = np.flatnonzero((~ok & (own >= 0)).ravel()); F = im.reshape(-1, 3); K = ok.ravel(); O = own.ravel(); pad = lambda y, x: (y >= 0) & (y < h) & (x >= 0) & (x < w)
        for _ in range(200):
            if not len(todo): break
            y, x = todo // w, todo % w; a = np.zeros((len(todo), 3), np.float32); c = np.zeros(len(todo), np.float32)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if not dy and not dx: continue
                    Y, X = y + dy, x + dx; q = pad(Y, X); j = np.where(q, Y * w + X, 0); g = q & K[j] & (O[j] == O[todo]); a[g] += F[j[g]]; c += g
            got = c > 0
            if not got.any(): break
            i = todo[got]; F[i] = a[got] / c[got][:, None]; K[i] = True; todo = todo[~got]
        if len(todo): F[todo] = np.percentile(F[K], 30, axis=0); K[todo] = True                      # (a chart that is covered altogether: nobody sees it)
        im, ok = F.reshape(im.shape), K.reshape(ok.shape)
    k = ok.astype(np.float32); w = np.ones((3, 3), np.float32)
    for _ in range(n):
        a = cv2.filter2D(im, -1, w, borderType=cv2.BORDER_CONSTANT); b = cv2.filter2D(k, -1, w, borderType=cv2.BORDER_CONSTANT); new = (k == 0) & (b > 0); im[new] = a[new] / b[new][:, None]; k[new] = 1
    if (k == 0).any(): im[k == 0] = np.median(im[k > 0], 0)
    return im
def calm(im, ok, own):
    """the grain taken off, the dark charts apart from the bright ones: a wall of the lit yard would else spill over onto the dim one laid beside it on the page"""
    n = own.max() + 1; o = own[ok]; l = np.log2(im[ok] @ np.array([.3, .59, .11], np.float32) + 1e-5); c = np.bincount(o, minlength=n); mean = np.where(c > 0, np.bincount(o, l, n) / np.maximum(c, 1), np.nan); lo = np.nanmin(mean); k = np.where(c > 0, np.floor((np.nan_to_num(mean, nan=lo) - lo) / 3), -1).astype(int); K = np.where(own >= 0, k[np.maximum(own, 0)], -1); out = im.copy()
    for q in np.unique(k[k >= 0]): s = K == q; d = denoise(fill(im, ok & s), lightmap=True); out[s] = d[s]
    return out
def smooth(m, V, bad, on, n=2):
    """the corners' light, evened out with their neighbours' that face the same way; those caught inside something take their neighbours'"""
    T = m['T'][on[m['T']].all(1)]; N = m['N']; w = np.where(bad > .4, 1e-4, 1.)
    for _ in range(n):
        a = V * w[:, None]; k = w.copy()
        for i, j in ((0, 1), (1, 2), (2, 0)):
            p, q = T[:, i], T[:, j]; f = ((N[p] * N[q]).sum(1) > .9) * .35
            np.add.at(a, p, V[q] * (w[q] * f)[:, None]); np.add.at(k, p, w[q] * f); np.add.at(a, q, V[p] * (w[p] * f)[:, None]); np.add.at(k, q, w[p] * f)
        V = (a / k[:, None]).astype(np.float32); w = np.where(k > .01, np.maximum(w, .5), w)
    return V
def lampsof(m, power):
    """the lamps laid down with the shapes, each as bright as its name says: power = {name: colour}"""
    o = []
    for l in m['lamps']:
        c = power.get(l['name'])
        if c is not None: o.append([l['kind'], *l['c'], *l['u'], *l['v'], l['r'], l['two'], *[float(x) for x in c], 0])
    return o
def sky(top, mid, hor, ground, sun=None, glow=None, h=64, w=128, clouds=0, seed=1):
    """a dome as engine/light.js draws it (colours, not gamma): row 0 overhead, column 0 north, then east; sun: direction towards it"""
    th = (np.arange(h) + .5) / h * np.pi; ph = (np.arange(w) + .5) / w * 2 * np.pi; y = np.cos(th)[:, None] * np.ones(w); x = np.sin(th)[:, None] * np.sin(ph); z = -np.sin(th)[:, None] * np.cos(ph); st = lambda a, b, t: (lambda q: q * q * (3 - 2 * q))(np.clip((t - a) / (b - a), 0, 1))[..., None]
    c = lin(hor) + (lin(mid) - lin(hor)) * st(0, .22, y); c = c + (lin(top) - c) * st(.15, .75, y); c = c + (lin(ground) - c) * st(0, -.25, y)
    if sun is not None: s = np.clip(x * sun[0] + y * sun[1] + z * sun[2], 0, None); c = c + lin(glow) * (s ** 6 * .55 + s ** 60 * .9)[..., None]
    return c
