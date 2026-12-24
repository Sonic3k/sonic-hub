"""python3 trees.py : the streets' trees, twelve kinds, two of each, as they stand in June → ../kit/trees.json, trees.bin (the shapes: trunk and boughs, sprays of leaves), trees.webp (each from the side, colour x light, cut out), trees-leaves.webp
0 xà cừ 1 sấu 2 bàng 3 bằng lăng (purple in June) 4 phượng (red in June) 5 hoa sữa 6 sao đen 7 liễu 8 lộc vừng 9 cau vua 10 muồng, keo 11 đa, bồ đề"""
import sys, os, json, gzip, struct, time, numpy as np, cv2; import mods; from mods import M, Kit; import plants; from plants import blob, cards, stem, palm; from kit import nrm; from view import Look; from glowpack import look, Place, lin; from PIL import Image
OUT = '/home/claude/hn/kit/' if len(sys.argv) < 2 else '/tmp/trees_try/'; os.makedirs(OUT, exist_ok=True); TEX = '/home/claude/vb/make/tex'; SKY = np.ones((64, 128, 3), np.float32); SKY[32:] = .30; REF = .65; C = 384
M['blossom'] = dict(M['leaves'], map='blossom')      # (flowers: the same sprays, pale, for a colour to be laid over them)
M['bark'] = dict(map='concrete', color='#ffffff', tile=[.7, .7], rough=.95)
def limb(k, P, r0, r1, bark, n=6):
    """a bough through these points, thinner toward its end, its joints round"""
    P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(3, 2 * len(P) - 1); q = np.linspace(0, s[-1], m); c = np.stack([np.interp(q, s, P[:, a]) for a in range(3)], 1); c[1:-1] = (c[:-2] + 2 * c[1:-1] + c[2:]) / 4; r = np.linspace(r0, r1, m); d = nrm(np.gradient(c, axis=0)); u = nrm(np.cross(d, [.31, .17, .93])); w = np.cross(d, u); a = np.arange(n) / n * 2 * np.pi; pts, nn, uv, T = [], [], [], []
    for x in range(m):
        for y in range(n + 1): b = a[y % n] + x * .15; e = u[x] * np.cos(b) + w[x] * np.sin(b); pts.append(c[x] + e * r[x]); nn.append(e); uv.append((y / n * .8, q[x]))
    for x in range(m - 1):
        for y in range(n): z = x * (n + 1) + y; T += [[z, z + n + 1, z + 1], [z + 1, z + n + 1, z + n + 2]]
    pts, nn, T = np.array(pts), np.array(nn), np.array(T); g = np.cross(pts[T[:, 1]] - pts[T[:, 0]], pts[T[:, 2]] - pts[T[:, 0]]); T = T if (g * nn[T[:, 0]]).sum() > 0 else T[:, ::-1]; k.add(pts, nn, np.array(uv), T, bark)
def trunk(k, P, r, bark, g, n=10, lobes=.10, foot=1.7, end=.84):
    """one trunk in one piece from the ground to the fork: spread at its foot, and lobed there where its roots go down, thinner toward the fork"""
    P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = s[-1]; q = np.r_[-.08, .10, .32, .75, 1.35]; q = np.r_[q[q < L * .8], np.linspace(max(1.35, L * .4) if L * .8 > 1.35 else L * .9, L, max(2, int(L / 1.7) + 1))[1 if L * .8 > 1.35 else 0:]]; m = len(q); c = np.stack([np.interp(q, s, P[:, a]) for a in range(3)], 1); c[:, 1] = np.interp(q, np.r_[-1, s], np.r_[P[0, 1] - 1, P[:, 1]]); c[2:-1] = (c[1:-2] + 2 * c[2:-1] + c[3:]) / 4
    f = np.exp(-np.maximum(q, 0) / .34); R = r * (1 + (foot - 1) * f) * np.interp(q, [0, L], [1, end]); a = np.arange(n) / n * 2 * np.pi; ph = g.uniform(0, 6.28); lb = 1 + lobes * (f * 1.5 + .25)[:, None] * np.cos(a * (3 if n < 10 else 4) + ph)[None] + g.normal(0, .018, (m, n)); pts, nn, uv, T = [], [], [], []
    X = c[:, None, :] + (R[:, None] * lb)[..., None] * np.stack([np.cos(a), np.zeros(n), np.sin(a)], 1)[None]
    for x in range(m):
        for y in range(n + 1):
            i = y % n; du = X[x, (i + 1) % n] - X[x, i - 1]; dv = X[min(x + 1, m - 1), i] - X[max(x - 1, 0), i]; e = np.cross(dv, du); e = e / np.linalg.norm(e); o = X[x, i] - c[x]; e = e if e @ o > 0 else -e; pts.append(X[x, i]); nn.append(e); uv.append((y / n * max(.7, round(2 * np.pi * r / .7) * .7), q[x]))
    for x in range(m - 1):
        for y in range(n): z = x * (n + 1) + y; T += [[z, z + n + 1, z + 1], [z + 1, z + n + 1, z + n + 2]]
    pts, nn, T = np.array(pts), np.array(nn), np.array(T); w = np.cross(pts[T[:, 1]] - pts[T[:, 0]], pts[T[:, 2]] - pts[T[:, 0]]); T = T if (w * nn[T[:, 0]]).sum() > 0 else T[:, ::-1]; k.add(pts, nn, np.array(uv), T, bark)
def crown(k, top, h, r, lumps, n, kind, size, rng, tint='#ffffff', flat=1., trunk=.2, up=.45, extra=None, bark='bark', low=.10):
    """three to five limbs from the fork, each parting into boughs, a lump of leaves at the end of every bough; leaves inside the crown and under it, so that one looks up into green and not into spokes"""
    m = max(3, int(round(lumps / 2.6))); L = []; a0 = rng.uniform(0, 6.28)
    for i in range(m):
        a = a0 + i / m * 2 * np.pi + rng.uniform(-.45, .45); q = r * rng.uniform(.26, .42); y = h * rng.uniform(.20, .36); e = top + np.array([np.cos(a) * q, y, np.sin(a) * q]); mid = top + (e - top) * [.42, .56, .42] + rng.normal(0, r * .035, 3); limb(k, [top - [0, .35, 0], mid, e], trunk * rng.uniform(.58, .74), trunk * .34, bark, 6); L.append((mid, e))
    P, N = [], []
    for i in range(lumps):
        a = a0 + i * 2.4 + rng.uniform(-.35, .35); q = r * (.16 + .64 * np.sqrt((i + .5) / lumps)) * rng.uniform(.82, 1.1) * (i > 0); c = top + np.array([np.cos(a) * q, h * (up + rng.uniform(-.17, .22) - .24 * (q / r)), np.sin(a) * q]); mid, e = min(L, key=lambda o: np.linalg.norm(o[1] - c)); s = mid + (e - mid) * rng.uniform(.45, 1.); b = s + (c - s) * .55 + rng.normal(0, r * .05, 3) + [0, .05 * r, 0]
        limb(k, [s, b, c], trunk * .30, trunk * .10, bark, 4); u = rng.uniform(.80, 1.18); p, d = blob(rng, int(n * .80) // lumps, c, (r * .44 * u, h * .27 * flat * u, r * .44 * u)); P.append(p); N.append(d)
    p, d = blob(rng, int(n * .20), top + [0, h * (low + .20), 0], (r * .62, h * .20, r * .62), .8); P.append(p); N.append(d * [1, -.6, 1])
    P, N = np.concatenate(P), np.concatenate(N); cards(k, P, N, size, kind, rng, tint)
    if extra: j = rng.choice(len(P), int(len(P) * extra[1]), p=(lambda w: w / w.sum())(np.clip(N[:, 1] + .8, .05, 2))); cards(k, P[j] + N[j] * size * .22, N[j], size * extra[2], 'vine', rng, extra[0]); k.M[-1][:] = k.mat('blossom')
BARK = {0: '#a39c8c', 1: '#93897a', 2: '#8f8475', 3: '#b9a88f', 4: '#a79e90', 5: '#9b9485', 6: '#7d7164', 7: '#8a7d6b', 8: '#94897a', 9: '#a8a190', 10: '#9d8f7c', 11: '#a49b8b'}      # (the trunks' own colours, the picture's grain over them)
def make(kind, v):
    """→ (Kit, height it was drawn at)"""
    k = Kit(lm=0, seed=3, small=.1); g = np.random.default_rng(kind * 100 + v); lean = lambda s: np.array([g.normal(0, s), 0, g.normal(0, s)]); bk = 'bark' + BARK[kind]
    def body(h, bare, tr, r, lumps, n, kd, size, tint='#ffffff', flat=1., up=.45, ln=.25, extra=None, forks=1):
        for f in range(forks):
            top = np.array([0, h * bare, 0]) + lean(ln) + (np.array([np.cos(f * 2.1), 0, np.sin(f * 2.1)]) * r * .18 if forks > 1 else 0); trunk(k, [(0 if forks == 1 else top[0] * .2, .0, 0 if forks == 1 else top[2] * .2), tuple(top * [.45, .5, .45] + g.normal(0, tr * .4, 3) * [1, 0, 1]), tuple(top)], tr if forks == 1 else tr * .75, bk, g, 12 if tr > .3 else 10 if tr > .15 else 8, .13 if kind in (0, 11) else .07, 1.9 if kind in (0, 11) else 1.6); crown(k, top, h * (1 - bare), r / (1 if forks == 1 else 1.25), lumps, n // forks, kd, size, g, tint, flat, tr, up, extra, bk)
        return h
    if kind == 0: h = body(18, .36, .42, 6.4, 11, 330, 'fine', 2.5, '#c9d2b8', 1.0, .5, .5)
    elif kind == 1: h = body(13.5, .34, .28, 4.7, 9, 300, 'fine', 2.0, '#b9c9a4', 1.15, .5, .35)
    elif kind == 2:                                                                  # tiers of level boughs, big leaves
        h = 9.; trunk(k, [(0, 0, 0), (g.normal(0, .1), h * .5, g.normal(0, .1)), (g.normal(0, .15), h * .93, g.normal(0, .15))], .19, bk, g, 10, .07, 1.6, .35); P, N = [], []
        for t, (y, r) in enumerate(((3.4, 3.3), (5.0, 3.2), (6.6, 2.5), (8.1, 1.6))):
            for i in range(6): a = i / 6 * 6.283 + t * .5 + g.uniform(-.2, .2); e = np.array([np.cos(a) * r, y + .35 + g.normal(0, .12), np.sin(a) * r]); k.tube([(0, y - .1, 0), tuple(e * [.5, 1, .5] - [0, .1, 0]), tuple(e)], .05, bk, n=4); p, d = blob(g, 11, e * [.72, 1, .72], (r * .36, .38, r * .36)); P.append(p); N.append(d + [0, .9, 0])
        cards(k, np.concatenate(P), nrm(np.concatenate(N)), 1.35, 'broad', g, '#dbe8b8')
    elif kind == 3: h = body(6.2, .34, .09, 2.3, 7, 190, 'broad', 1.15, '#cfe0b4', 1.15, .5, .12, ('#b06fd2', .62, .66))
    elif kind == 4: h = body(8.6, .34, .20, 5.0, 11, 270, 'fine', 1.75, '#cfe59a', .62, .62, .5, ('#ff3a1c', .62, .78))
    elif kind == 5: h = body(12, .28, .19, 3.0, 11, 250, 'long', 1.7, '#d3dfbf', 1.35, .55, .15)
    elif kind == 6: h = body(19.5, .45, .30, 3.5, 11, 300, 'fine', 2.0, '#bccaa2', 1.5, .5, .15)
    elif kind == 7:                                                                  # a willow: curtains
        h = 7.5; top = np.array([.3, 3.6, .1]) + lean(.2); trunk(k, [(0, 0, 0), tuple(top * [.4, .5, .4]), tuple(top)], .17, bk, g, 9, .10, 1.7); P, N = [], []
        for i in range(46): a = g.uniform(0, 6.283); q = 2.5 * np.sqrt(g.random()); y1 = 7.2 - .42 * q ** 1.5 + g.normal(0, .2); L = g.uniform(1.8, 4.2); m = int(L / .62); P += [np.array([top[0] + np.cos(a) * (q + .05 * j), y1 - j * .62, top[2] + np.sin(a) * (q + .05 * j)]) for j in range(m)]; N += [np.array([np.cos(a), .1, np.sin(a)])] * m
        for i in range(6): a = i * 1.05; k.tube([tuple(top - [0, .2, 0]), tuple(top + [np.cos(a) * .9, 2.0, np.sin(a) * .9]), tuple(top + [np.cos(a) * 1.9, 2.6, np.sin(a) * 1.9])], .06, bk, n=4)
        cards(k, np.array(P), np.array(N), 1.0, 'long', g, '#d6e6a8', .1)
    elif kind == 8: h = body(7.2, .30, .15, 2.9, 8, 220, 'broad', 1.35, '#c4d4a0', 1.0, .5, .2, None, 2)
    elif kind == 9: h = 10.5; palm(k, 0, 0, 0, 7.6, 15, 3.1, 7 + v, (.15, .1), .17); k.cyl((0, -.06, 0), (0, 1.8, 0), .27, bk, r1=.165, n=9, caps=False)
    elif kind == 10: h = body(9., .36, .14, 3.7, 9, 230, 'fine', 1.55, '#dbe9ad', .9, .55, .35)
    else:
        h = body(15, .28, .62, 7.4, 13, 380, 'broad', 2.2, '#bccf9d', .95, .55, .5)
        for i in range(14): a = g.uniform(0, 6.283); q = g.uniform(.5, 2.6); k.tube([(np.cos(a) * q, 5.2 + g.uniform(0, 1.4), np.sin(a) * q), (np.cos(a) * q * 1.02, 2.5, np.sin(a) * q * 1.02), (np.cos(a) * q * .95, g.uniform(0, 2.2) * (i % 2), np.sin(a) * q * .95)], .03, bk, n=3)
    return k, h
def main():
    t0 = time.time(); PER = 6; n = 24; sheet = np.zeros((4 * C, PER * C, 4), np.float32); info = []; A = dict(pos=[], nor=[], uv=[], col=[], own=[], idx=[]); vb = ib = 0
    only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(12)
    for kd in range(12):
        for v in range(2):
            if kd not in only: continue
            k, h = make(kd, v); k.quad((-60, -60, -60), (-59, -60, -60), (-59, -59, -60), (-60, -59, -60), 'paint', lm=8); m = k.done(); pl = Place(m, M, TEX, 256, 64, .02, None); gr = Kit(lm=6); gr.quad((-60, 0, 60), (60, 0, 60), (60, 0, -60), (-60, 0, -60), 'pave#8a8a84', lm=6); pl.scene(None, SKY, [], (), 0, others=[gr.done()]); im, V = pl.light(16, 28, 4)
            nm = [str(x).split('#')[0] for x in m['mats']]; keep = np.array([nm[i] != 'paint' for i in m['M']]); T = m['T'][keep]; mt = m['M'][keep]; vs, inv = np.unique(T.ravel(), return_inverse=True); mv = np.zeros(len(m['P']), int); mv[T.ravel()] = np.repeat(mt, 3); mv = mv[vs]; P = m['P'][vs]; tile = np.array([M[str(x)].get('tile', (1, 1)) for x in m['mats']], float); alb = np.array([lin(M[str(x)].get('color', '#ffffff')) for x in m['mats']]); leaf = np.array([x in ('leaves', 'frond', 'blossom') for x in nm]); lay = np.array([dict(leaves=1, frond=2, blossom=3).get(x, 0) for x in nm]); R = float(np.percentile(np.hypot(P[:, 0], P[:, 2]), 99)); top = float(P[:, 1].max())
            A['pos'].append(np.round(P * 1000).clip(-32767, 32767).astype(np.int16)); A['nor'].append(np.concatenate([np.round(m['N'][vs] * 127), lay[mv][:, None]], 1).astype(np.int8)); A['uv'].append(np.round(m['U'][vs] / tile[mv] * 4096).clip(-32768, 32767).astype(np.int16)); A['col'].append(np.concatenate([np.round(np.sqrt(np.clip(alb[mv] * m['K'][vs], 0, 1)) * 255), np.round(np.clip(V[vs] @ [.3, .59, .11] / REF, 0, 1) ** .5 * 255)[:, None]], 1).astype(np.uint8)); A['idx'].append(inv.astype(np.uint16)); 
            # from the side, twice as fine, cut out
            S = C * 2; w = 2 * max(R * 1.04, top * .5); D = 400.; f = D * S / w; hh = w; eye = np.array([0, hh / 2 - .02 * hh, D]); pl.scene(None, SKY, [], (), 0); o, a, nn, z = pl.sc.image(eye, look(tuple(eye), (0, eye[1], 0)), f, S, S, None, 24, 3); z = np.asarray(z); hit = ((z > 0) & (z < D + 25)).astype(np.float32); from glowpack import denoise; o = np.clip(o / REF, 0, 1.2) * hit[..., None]; q = np.dstack([o, hit]); q = cv2.resize(q, (C, C), interpolation=cv2.INTER_AREA); i = kd * 2 + v; r, c = divmod(i, PER); sheet[r * C:(r + 1) * C, c * C:(c + 1) * C] = q
            info.append(dict(k=kd, h=round(top, 2), r=round(R, 2), at=[vb, len(vs), ib, int(T.size)], w=round(w, 3), y0=round(-.02 * hh, 3))); vb += len(vs); ib += T.size; print(kd, v, len(T), 'triangles', len(vs), 'corners', round(time.time() - t0), 's', flush=True)
    al = sheet[..., 3:]; rgb = np.where(al > .02, sheet[..., :3] / np.maximum(al, .02), 0); m_ = (al[..., 0] > .02).astype(np.float32); bl = cv2.blur(rgb * m_[..., None], (25, 25)) / np.maximum(cv2.blur(m_, (25, 25)), 1e-3)[..., None]; rgb = np.where(m_[..., None] > 0, rgb, bl); enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055); Image.fromarray((np.dstack([enc(np.clip(rgb, 0, 1)), np.clip(al[..., 0] * 1.15, 0, 1)]) * 255 + .5).astype(np.uint8)).save(OUT + 'trees.webp', quality=80, method=6, exact=True)
    A.pop('own'); A = {k_: np.concatenate(v_) for k_, v_ in A.items()}; b = bytearray(); at = {}
    for kk, a in A.items(): b.extend(b'\0' * (-len(b) % 4)); at[kk] = [len(b), int(a.size)]; b.extend(np.ascontiguousarray(a).tobytes())
    j = json.dumps(dict(at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open(OUT + 'trees.bin', 'wb').write(gzip.compress(b'HNK1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); json.dump(dict(cell=C, per=PER, trees=info), open(OUT + 'trees.json', 'w'), separators=(',', ':'))
    L = cv2.imread(f'{TEX}/leaves.webp', cv2.IMREAD_UNCHANGED); L = cv2.resize(L, (512, 512), interpolation=cv2.INTER_AREA); F = cv2.imread(f'{TEX}/frond.webp', cv2.IMREAD_UNCHANGED); F = cv2.resize(F, (512, 256), interpolation=cv2.INTER_AREA); B = cv2.imread(f'{TEX}/concrete.webp'); B = np.dstack([cv2.resize(B, (512, 256), interpolation=cv2.INTER_AREA), np.full((256, 512), 255, np.uint8)]); Q = cv2.resize(cv2.imread(f'{TEX}/blossom.webp', cv2.IMREAD_UNCHANGED), (512, 512), interpolation=cv2.INTER_AREA); sh = np.zeros((1024, 1024, 4), np.uint8); sh[:512, :512] = L; sh[512:768, :512] = F; sh[768:, :512] = B; sh[:512, 512:] = Q; sh[512:, 512:] = [128, 128, 128, 255]; Image.fromarray(sh[..., [2, 1, 0, 3]]).save(OUT + 'trees-leaves.webp', quality=84, method=6, exact=True)
    q = (np.dstack([enc(np.clip(rgb, 0, 1)) * al + (1 - al) * np.array([.75, .85, .95])]) * 255).clip(0, 255).astype(np.uint8); Image.fromarray(q).resize((1536, 1024), Image.LANCZOS).save('/tmp/trees.jpg', quality=88); print({f: os.path.getsize(OUT + f) for f in ('trees.webp', 'trees.bin', 'trees-leaves.webp')}, round(time.time() - t0), 's')
if __name__ == '__main__': main()
