"""python3 kitbake.py [--pics] [--near] [--only a,b] : the house fronts' parts (mods.py) made ready for the page → ../kit/ (or the folder the variable KIT names). With nothing after it: the whole kit anew, the pictures it
wears (skins.py) and the boards (boards.py) with it
kit.json (each part: its size, its cell of the sheets, where its board hangs, its range of the near shapes), kit.webp (2048 wide, cells of 256: straight on, colour x how open each spot lies),
kit-mask.webp (R: takes the house's paint, G: a pane, B: nothing there), kit-night.webp (what its own lamps show of it, cells of 128), kit.bin (the shapes themselves), kit-light.webp (their light: R by day, G by their own lamps),
kit-mats.webp (the pictures the near shapes wear, 4 x 4 cells of 512). A part's picture is kept in part/ and made again only when its shapes or what they wear have changed"""
import sys, os, subprocess, json, gzip, struct, time, zlib, numpy as np, cv2; from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import connected_components; import mods, skins; from mods import MODS, M, Kit; from view import Look; from glowpack import look, denoise, Place, lin, lampsof; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh; from PIL import Image
OUT = os.environ.get('KIT', '/home/claude/hn/kit').rstrip('/') + '/'; TEX = OUT + 'tex'; ESTATE = '/home/claude/vb/make/tex/'; REF = .65; SKY = np.ones((64, 128, 3), np.float32); SKY[32:] = .30; NIGHT = np.zeros((64, 128, 3), np.float32) + 1e-4      # (above the horizon white, below it what a street gives back; REF: what an open wall gets of it)
enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055)
TUBE, BULB = (5.0, 5.3, 5.2), (9.0, 6.8, 3.8); LK = 24.; PER = 8; C = 256                       # (what a tube and a bulb send out; LK: how much brighter they are than the numbers they were traced with)
MATS = ['limefresh', 'pine', 'tin', 'hedge', 'tilewall', 'concrete', 'leaves', 'louvre', 'cloth', 'brick', 'clay', 'rain', 'marks', 'goods', 'signs', 'ngoi']      # the pictures the near shapes wear, a layer each; what is not among them is a plain colour there
def pictures_there():
    """all pictures in one folder: the estate's by a link, the city's own drawn by skins.py"""
    os.makedirs(TEX, exist_ok=True)
    for n, f in skins.ALL.items():
        if not os.path.exists(f'{TEX}/{n}.webp'): skins.save(TEX, n, f())
    for n in sorted({d['map'] for d in M.values() if d.get('map')}):
        if not os.path.lexists(f'{TEX}/{n}.webp') and os.path.exists(f'{ESTATE}{n}.webp'): os.symlink(f'{ESTATE}{n}.webp', f'{TEX}/{n}.webp')
def shape(name):
    m = MODS[name]; k = Kit(lm=10, seed=3, small=.1); k.step = 1.5; m['build'](k, m['w'], m['h']); return k
def painted(g, c):
    """what takes the house's paint in the paint c"""
    p = np.array([n.startswith('paint') for n in g['mats']])[g['M']]; v = np.unique(g['T'][p]); g['K'][v] = g['K'][v] * lin(c)
def lamps(m): return lampsof(m, dict(tube=TUBE, bulb=BULB))
def around(k, m):
    """what a part stands in, so that light comes to it as in its place: a floor in the wall of its house, a shop over the pavement, a top against the sky before its own roof, a wall between yard and street"""
    w, h, kd = m['w'], m['h'], m['kind']; a = 7.; ground = 'pave#b4ada1'
    if kd == 'wall':
        for x0, x1 in ((-a, 0), (w, w + a)): k.box(x0, 0, -.15, x1, 2.2, 0, 'paint', lm=6)
        k.quad((-a, -.004, 9), (w + a, -.004, 9), (w + a, -.004, -9), (-a, -.004, -9), ground, lm=2); return
    if kd == 'top': k.panel((-a, -9, -.005), (1., 0, 0), (0, 1., 0), w + 2 * a, 9., 'paint', (), 4); k.quad((-a, .3, -.2), (w + a, .3, -.2), (w + a, .3, -9), (-a, .3, -9), 'old#b5b0a6', lm=2); return
    b = 0. if kd == 'ground' else -9.; k.panel((-a, b, -.005), (1., 0, 0), (0, 1., 0), w + 2 * a, h - b + a, 'paint', [(a, -b, a + w, -b + h)], 6); k.panel((w + a, b, -.012), (-1., 0, 0), (0, 1., 0), w + 2 * a, h - b + a, 'paint', [(a, -b, a + w, -b + h)], 6)
    k.box(-a, b, -7.5, w + a, h + a, -7.3, 'paint', lm=6); k.box(-a - .2, b, -7.5, -a, h + a, -.01, 'paint', lm=6); k.box(w + a, b, -7.5, w + a + .2, h + a, -.01, 'paint', lm=6); k.box(-a, h + a, -7.5, w + a, h + a + .2, -.01, 'paint', lm=6); k.box(-a, b - .2, -7.5, w + a, b, -.01, 'paint', lm=6)
    if kd == 'ground': k.quad((-a, -.004, 10), (w + a, -.004, 10), (w + a, -.004, 0), (-a, -.004, 0), ground, lm=2)
# ─── what is no part of a front but lies on the same sheet: the plain wall between neighbours, roofs, a town and a wood from afar ───
lin2 = lambda x: np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4); hexl = lambda c: lin(c).astype(np.float32)
def cloth(name, gain=1., rep=1):
    """a picture as a cell that goes on without an edge"""
    im = cv2.imread(f'{TEX}/{name}.webp')[..., ::-1]; im = cv2.resize(np.tile(im, (rep, rep, 1)), (C, C), interpolation=cv2.INTER_AREA); return lin2(im.astype(np.float32) / 255) * gain
def stains(a, seed, k, up=True):
    """rain's streaks down a wall, moss: no more of it anywhere than elsewhere, for the cell is laid many times"""
    return a * (1 - k * np.clip(skins.noise(C, C, seed, 2., 1.1, 5. if up else 1.) - .3, 0, 2))[..., None]
def bare():
    """the wall between neighbours, 8 m of it: cement plaster never painted, grey brown, laid on in lifts, dark where the rain runs down it; one place where the plaster has come off the brick, one with old whitewash still on it, a drain pipe"""
    n = skins.noise; y, x = np.mgrid[0:C, 0:C] / C; m = 8 / C; mix = lambda a, b, k: a * (1 - k[..., None]) + b * k[..., None]; soft = lambda v: np.clip(v, 0, 1); spot = lambda cx, cy, rx, ry, seed: soft((1 - np.hypot((x - cx) / rx, (y - cy) / ry) + .30 * n(C, C, seed, 7, 1.) + .05 * n(C, C, seed + 1, 28, .8)) * 7)
    v = .60 + .050 * n(C, C, 21, 3, 1.3) + .020 * n(C, C, 22, 36, .5) + .022 * np.sin(2 * np.pi * 6 * y + .5 * n(C, C, 23, 2, 1.6)); a = np.stack([v, v * .945, v * .855], -1); a = mix(a, np.array([.62, .61, .565]) * (1 + .05 * n(C, C, 25, 20, .8))[..., None], .75 * spot(.24, .36, .13, .17, 31))
    r = np.floor(y * 8 / .075); q = (x * 8 / .22 + .5 * (r % 2)) % 1; joint = ((y * 8 / .075) % 1 < .20) | (q < .07); b = np.where(joint[..., None], np.array([.34, .32, .28]), np.array([.36, .17, .11]) * (1 + .22 * np.sin(r * 7.1 + np.floor(x * 8 / .22 + .5 * (r % 2)) * 3.7))[..., None]); k = spot(.73, .60, .105, .075, 41); a = mix(mix(a, np.array([.20, .185, .16]), soft(spot(.73, .60, .118, .086, 41) - k)), b, k)
    run = soft((n(C, C, 24, 4, 1.15, 6.) - .15) * .55) * .42 + soft((n(C, C, 26, 11, .9, 9.) - .7) * .8) * .30; a = mix(a, np.array([.105, .094, .076]), soft(run)); d = (x - .515) * 8
    a = mix(a, a * .45, ((d > .055) & (d < .13)).astype(float)); a = np.where((np.abs(d) < .055)[..., None], np.array([.46, .47, .46]) * (1.15 - .55 * soft((d + .055) / .11))[..., None], a); a = np.where(((np.abs(d) < .085) & ((y * 8 + .6) % 2 < .05))[..., None], .16, a); return np.clip(a * [.80, .785, .75], 0, 1)
def paint():
    """plaster under paint, for the sides of low houses: the house's own colour, hardly uneven, thin runs of rain, a repair here and there"""
    n = skins.noise; soft = lambda v: np.clip(v, 0, 1); v = .80 + .022 * n(C, C, 61, 3, 1.3) + .014 * n(C, C, 62, 34, .6); a = np.stack([v, v * .993, v * .965], -1); run = soft((n(C, C, 63, 8, 1., 9.) - .9) * .5) * .30 + soft((n(C, C, 64, 3, 1.2) - 1.3) * 1.2) * .16
    return np.clip(a * (1 - run[..., None] * np.array([.9, 1., 1.15])), 0, 1)
def steel(): return np.ones((C, C, 1)) * np.array([.62, .64, .66]) * (.75 + .35 * np.sin(np.linspace(0, np.pi, C)))[None, :, None] * (1 - .25 * (np.abs(((np.arange(C) / C * 6) % 1) - .5) > .42))[:, None, None]
def part(n): z = np.load(OUT + f'part/{n}.npz'); return z['im'].astype(np.float32), z['pt'].astype(np.float32)
def town(seed=5):
    """a row of houses as one sees it half a kilometre off: 50 m of it, four storeys high, each house in a face and a paint of its own (it is laid over and over along the far blocks)"""
    r = np.random.default_rng(seed); out = np.zeros((C, C, 3), np.float32); x = 0; g = ['g_shop', 'g_glass', 'g_roller', 'g_folding', 'g_pho', 'g_house', 'g_sheet']; u = ['u_cage', 'u_cage2', 'u_win', 'u_iron', 'u_alu', 'u_inox', 'u_balus', 'u_bare', 'u_french', 'u_blue']; P = ['#e4d8b8', '#dcd8cc', '#c2b28c', '#c6d6c4', '#e6c2a2', '#b3a88f', '#c3d1da', '#ecd6a0', '#a9b2ab', '#dbb497', '#d8bb74']
    while x < C:
        w = min(int(r.integers(18, 31)), C - x); w = C - x if C - x - w < 14 else w; c = hexl(P[r.integers(len(P))]); y = C; up = u[r.integers(len(u))]
        for f in range(4):
            im, pt = part(g[r.integers(len(g))] if f == 0 else up if r.random() < .75 else u[r.integers(len(u))]); h = 74 if f == 0 else 61 if f < 3 else 60; q = im * (1 + (c - 1) * pt[..., None]); q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); out[y - h:y, x:x + w] = q[-y if y < h else 0:]; y -= h
        out[:, x] *= .55; x += w
    return out
def roofs(seed=6):
    """the same from above: narrow lots back to back, tin, tile and cement, a yard between"""
    r = np.random.default_rng(seed); out = np.full((C, C, 3), .16, np.float32); P = [('#a9564c', 4), ('#7f9fb2', 2), ('#b9bcbd', 3), ('#c9c3b8', 6), ('#9a5140', 4), ('#8a857b', 4), ('#6f8f80', 1)]; w_ = np.array([b for a, b in P], float)
    for row in range(4):
        x = 0; y0 = row * 64
        while x < C: w = min(int(r.integers(18, 28)), C - x); d = int(r.integers(44, 62)); c = hexl(P[r.choice(len(P), p=w_ / w_.sum())][0]) * r.uniform(.75, 1.1); out[y0 + 1:y0 + d, x + 1:x + w] = c; k = int(r.integers(4, 12)); a = int(r.integers(0, max(1, d - 14))); out[y0 + a:y0 + a + 10, x + 3:x + 3 + k] = hexl('#d9d6cc') * r.uniform(.5, 1); x += w
    return cv2.GaussianBlur(out, (0, 0), .7)
def grove(seed=7):
    """trees in a belt, half a kilometre off"""
    r = np.random.default_rng(seed); out = np.full((C, C, 3), (.018, .03, .012), np.float32)
    for i in range(900):
        x, y = r.uniform(0, C), r.uniform(0, C); s = r.uniform(5, 15) * (.6 + .4 * y / C); c = np.array([.07, .115, .035]) * r.uniform(.45, 1.35) * (1.25 - .7 * y / C) * [r.uniform(.8, 1.3), 1, r.uniform(.7, 1.2)]
        for dx in (-C, 0, C): cv2.ellipse(out, (int((x + dx) * 4), int(y * 4)), (int(s * 4), int(s * 2.6)), 0, 0, 360, c.tolist(), -1, cv2.LINE_AA, 2)
    return cv2.GaussianBlur(out, (0, 0), 1.)
EXTRA = dict(x_plain=bare, x_flat=lambda: stains(cloth('landcem', 1.25), 4, .20, False), x_tin=lambda: cloth('tin', 1.0, 2), x_clay=lambda: cloth('clay', 1.15), x_steel=steel, x_town=town, x_roofs=roofs, x_grove=grove, x_paint=paint); TAKES = dict(x_plain=.38, x_flat=1., x_tin=1., x_clay=1., x_paint=1.)      # (how much of the house's paint each takes)
# ─── a part from straight before it ───
# ─── what a lit room shows through its panes ───
PANE = .175                                                                      # (half of what a pane gives off at its mean; the page's near shapes have the same number)
def panes(m):
    """which pane each triangle of glass is of (-1: none), and every pane's frame: its lower left corner as one stands before it, the way along it, how broad and high it is"""
    T = m['T']; mt = np.array([str(x) for x in m['mats']])[m['M']]; g = np.flatnonzero(mt == 'gl'); of = np.full(len(T), -1); F = []
    if not len(g): return of, F
    q = np.concatenate([np.round(m['P'][T[g].ravel()], 3), np.round(np.repeat(m['N'][T[g][:, 0]], 3, 0), 1)], 1); _, v = np.unique(q, axis=0, return_inverse=True); v = v.reshape(-1, 3); n = v.max() + 1; G = csr_matrix((np.ones(3 * len(g)), (v.ravel(), v[:, [1, 2, 0]].ravel())), (n, n)); of[g] = connected_components(G, False)[1][v[:, 0]]
    for i in range(of.max() + 1): P = m['P'][T[of == i].ravel()]; N = m['N'][T[of == i][0, 0]]; e = np.array([N[2], 0, -N[0]]); e = e / max(np.linalg.norm(e), 1e-6) if abs(N[1]) < .9 else np.array([1., 0, 0]); a = P @ e; F.append((a.min(), P[:, 1].min(), e, max(np.ptp(a), .05), max(np.ptp(P[:, 1]), .05)))
    return of, F
def seen(of, F, tri, P):
    """how bright the room is behind each of these spots on panes, lit by the tube under its ceiling; 1 is the mean. Above the ceiling and the tube, under it the wall, darker downward, a wardrobe before it; curtains not drawn, half, or all the way"""
    L = np.ones(len(tri))
    for i in np.unique(of[tri]):
        a0, y0, e, W, H = F[i]; o = of[tri] == i; u, up = P[o] @ e - a0, (P[o][:, 1] - y0) / H; r = np.random.default_rng([int((a0 % 60 + .007) * 20), int((y0 + .007) * 20), int(W * 20 + .15)]); n = max(1, round(W / 1.7)); b = W / n; l = np.where(up > .80, 1.45, .50 + .50 * up)
        for j in range(n):
            a = j * b; x = a + b * r.uniform(.05, .45); l[(up > .88) & (up < .88 + max(.045, .05 / H)) & (u > x) & (u < x + min(1.1, .5 * b))] = 2.; x, d, t = a + b * r.uniform(0, .6), b * r.uniform(.25, .45), r.uniform(.35, .62); l[(u > x) & (u < x + d) & (up < t)] *= .45
            c, s = r.choice([0, .35, .5, 1.], p=[.3, .25, .2, .25]) * b, r.random() < .5; k = (u >= a) & (u < a + b) & ((u < a + c) if s else (u > a + b - c)); l[k] = .85 + .30 * up[k] + .13 * np.sin(2 * np.pi * (u[k] / .23 + .3 * np.sin(7 * u[k])))
        L[o] = l
    return L
def straight(g, w, h, W, H):
    """what each spot of the picture shows first: 1 what takes the paint, 2 a pane, 3 anything else, 0 nothing of the part; and behind a pane, how bright its room is by night. Rays straight in; where a cut picture (leaves, stains) is clear they go on"""
    T = g['T']; P = g['P'][T].astype(np.float32); names = np.array([str(x) for x in g['mats']]); mt = names[g['M']]; kind = np.where(np.char.startswith(mt, 'paint'), 1, np.where(mt == 'gl', 2, 3)); cuts = [x for x in names if M[x].get('alpha') == 'cut']; which = np.array([cuts.index(x) if x in cuts else -1 for x in mt]); al = [cv2.imread(f"{TEX}/{M[x]['map']}.webp", cv2.IMREAD_UNCHANGED)[..., 3] for x in cuts]; sc = rtcs.EmbreeScene(); TriangleMesh(sc, P)
    X, Y = np.meshgrid((np.arange(W) + .5) * w / W, h - (np.arange(H) + .5) * h / H); O = np.stack([X, Y, np.full_like(X, 30.)], -1).reshape(-1, 3).astype(np.float32); out = np.zeros(len(O), np.uint8); room = np.zeros(len(O), np.float32); of, F = panes(g); on = np.arange(len(O)); d = np.float32([0, 0, -1])
    for _ in range(12):
        r = sc.run(O[on], np.tile(d, (len(on), 1)), query='INTERSECT', output=True); p = r['primID']; ok = p >= 0; on, p, u, v, t = on[ok], p[ok], r['u'][ok], r['v'][ok], r['tfar'][ok]
        if not len(on): break
        U = g['U'][T[p]]; q = U[:, 0] * (1 - u - v)[:, None] + U[:, 1] * u[:, None] + U[:, 2] * v[:, None]; clear = np.zeros(len(p), bool)
        for c, a in enumerate(al): m = which[p] == c; clear[m] = a[np.clip(((1 - q[m, 1]) * a.shape[0]).astype(int), 0, a.shape[0] - 1), np.clip((q[m, 0] * a.shape[1]).astype(int), 0, a.shape[1] - 1)] < 128
        out[on[~clear]] = kind[p[~clear]]; q = ~clear & (kind[p] == 2); room[on[q]] = seen(of, F, p[q], O[on[q]] + d * t[q][:, None]) if q.any() else 0; on = on[clear]; O[on, 2] -= t[clear] + 1e-3
        if not len(on): break
    return out.reshape(H, W), room.reshape(H, W)
def beside(im, there):
    """where nothing is, the colour of the nearest things that are: a rail seen from afar mixes with what lies between its bars"""
    if there.min() > .5: return im
    out = im.copy(); left = there < .5
    for w in (3, 9, 27, 81, 243):
        k = cv2.blur(there, (w, w)); f = cv2.blur(im * there[..., None], (w, w)) / np.maximum(k, 1e-6)[..., None]; now = left & (k > .02); out[now] = f[now]; left &= ~now
    return out
def worn(m):
    """what the pictures a part wears are made of, as one number: a changed picture makes its part anew"""
    return [zlib.crc32(open(f"{TEX}/{M[str(x)]['map']}.webp", 'rb').read()) for x in sorted(map(str, m['mats'])) if M[str(x)].get('map') and os.path.exists(f"{TEX}/{M[str(x)]['map']}.webp")]
def pictures(names):
    al_ = names + list(EXTRA); RW = -(-len(al_) // PER); sheet = np.zeros((RW * C, PER * C, 3), np.uint8); mask = np.zeros((RW * C, PER * C, 3), np.uint8); night = np.zeros((RW * C // 2, PER * C // 2, 3), np.uint8); os.makedirs(OUT + 'part', exist_ok=True); a8 = lambda x: (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
    for i, n in enumerate(al_):
        r, c = divmod(i, PER); at = np.s_[r * C:(r + 1) * C, c * C:(c + 1) * C]
        if n in EXTRA: sheet[at] = a8(enc(EXTRA[n]().clip(0, 1))); mask[at] = (int(255 * TAKES.get(n, 0)), 0, 0); continue
        t = time.time(); md = MODS[n]; w, h = md['w'], md['h']; f = OUT + f'part/{n}.npz'; g = shape(n).done(); sig = json.dumps([3, w, h, len(g['T']), float(np.abs(g['P']).sum().round(3)), float(g['K'].sum().round(3)), float(g['U'].sum().round(3)), sorted(map(str, g['mats'])), worn(g)])
        if os.path.exists(f) and str(np.load(f)['sig']) == sig: z = np.load(f); im, pt, pn, nt, no = (z[q] for q in ('im', 'pt', 'pn', 'nt', 'no'))
        else:
            q = shape(n); around(q, md); (md['tags'].get('open') and q.quad((-7, 0, -3), (w + 7, 0, -3), (w + 7, 9, -3), (-7, 9, -3), 'hedge', lm=2)); m = q.done(); L = Look(m, M, sun=None, sk=SKY, lamps=[], portals=(), pshare=0, pics=TEX); D = 300.; s = C / min(w, h); W, H = int(round(w * s)), int(round(h * s)); eye = np.array([w / 2, h / 2, D]); cam = look(tuple(eye), (w / 2, h / 2, 0)); o, a, nn, zz = L.pl.sc.image(eye, cam, D * s, W, H, None, 48, 4); o = denoise(o, a, nn)
            first = straight(g, w, h, W, H)[0]; lp = lamps(g); nt = np.zeros((H, W, 3), np.float32)
            if lp: L.pl.scene(None, NIGHT, lp, (), 0); o2, a2, n2, z2 = L.pl.sc.image(eye, cam, D * s, W, H, None, 64, 5); nt = denoise(o2, a2, n2)
            r_ = lambda v, c=C: cv2.resize(v.astype(np.float32), (c, c), interpolation=cv2.INTER_AREA); im, pt, pn, nt, no = r_(o / REF), r_(first == 1), r_(first == 2), r_(nt, C // 2), r_(first == 0); np.savez(f, im=im.astype(np.float16), pt=pt.astype(np.float16), pn=pn.astype(np.float16), nt=nt.astype(np.float16), no=no.astype(np.float16), sig=sig); print(n, len(g['T']), round(time.time() - t, 1), 's', flush=True)
        im = beside(im.astype(np.float32), 1 - no.astype(np.float32)); sheet[at] = a8(enc(np.clip(im.astype(float), 0, 1))); mask[at] = a8(np.stack([pt, pn, no], -1).astype(float)); h2 = C // 2; first, room = straight(g, w, h, 2 * C, 2 * C); half = lambda v: cv2.resize(v.astype(np.float32), (h2, h2), interpolation=cv2.INTER_AREA).astype(float); night[r * h2:(r + 1) * h2, c * h2:(c + 1) * h2] = a8(enc(np.clip(nt.astype(float) * LK * (1 - half(first == 2)[..., None]) + half(room)[..., None] * PANE, 0, 1)))
    Image.fromarray(sheet).save(OUT + 'kit.webp', quality=84, method=6); Image.fromarray(mask).save(OUT + 'kit-mask.webp', quality=76, method=6); Image.fromarray(night).save(OUT + 'kit-night.webp', quality=80, method=6); print({f: os.path.getsize(OUT + f) for f in ('kit.webp', 'kit-mask.webp', 'kit-night.webp')})
# ─── the shapes themselves ───
def near(names):
    """all parts as one set, each far from the next, each in what it stands in: shapes, page of light by day, by their own lamps. By day a face's light is written as a share of what an open one of its own tilt gets there (tilt: what
    looks up has the whole sky, what looks down only the street), for the page gives each its due by the way it faces"""
    k = Kit(lm=10, seed=3, small=.1); k.step = 1.5; k2 = Kit(lm=6, seed=3); t0 = time.time(); FAR = 60.
    for i, n in enumerate(names):
        md = MODS[n]
        with k.at(i * FAR, 0, 0): md['build'](k, md['w'], md['h'])
        with k2.at(i * FAR, 0, 0): around(k2, md)
    m, m2 = k.done(), k2.done(); pl = Place(m, M, TEX, 1024, 2048, 1.0, None); pl.scene(None, SKY, [], (), 0, others=[m2]); day, Vd = pl.light(40, 40, 4); tilt = lambda n: REF / (.65 + .35 * n[..., 1:2]); on_ = pl.tri >= 0; day[on_] *= tilt(m['N'][m['T'][pl.tri[on_], 0]]); Vd = Vd * tilt(m['N']); pl.scene(None, NIGHT, lamps(m), (), 0, others=[m2]); nig, Vn = pl.light(40, 40, 5); of, F = panes(m); (r, c), X, _, _, _ = pl.where(); tr = pl.tri[r, c]; o = of[tr] >= 0; nig[r[o], c[o]] = (seen(of, F, tr[o], X[o]) / LK)[:, None]; Vn[np.unique(m['T'][of >= 0])] = 1 / LK
    g8 = lambda x, s: (np.clip(x @ [.3, .59, .11] / s, 0, 1) ** .5 * 255 + .5).astype(np.uint8); page = np.stack([g8(day, 1.3), g8(nig * LK, 2.), np.zeros(day.shape[:2], np.uint8)], -1); Image.fromarray(page).save(OUT + 'kit-light.webp', quality=86, method=6)
    # triangles by part, corners of its own each
    tc = m['P'][m['T']].mean(1)[:, 0]; part = np.clip(np.round((tc - 2) / FAR), 0, len(names) - 1).astype(int); pos, nor, uv, luv, col, own, idx, rng = [], [], [], [], [], [], [], {}; base = 0; at_ = 0
    nm = [str(x) for x in m['mats']]; lay = np.full(len(nm), 255); alb = np.ones((len(nm), 3)); tile = np.ones((len(nm), 2)); fl = np.zeros(len(nm), int)
    for j, x in enumerate(nm):
        d = M[x]; alb[j] = lin(d.get('color', '#ffffff')); mp = d.get('map'); lay[j] = MATS.index(mp) if mp in MATS else 255; tile[j] = d.get('tile', (1, 1)); fl[j] = 1 if x.startswith('paint') else 2 if x == 'gl' else 3 if x == 'lit' else 4 if x in ('stucco', 'goods') else 0      # (4: a room's shell and its shelves, seen from within only: at a corner two shops' rooms stand in each other)
        if d.get('metal', 0) > .5: alb[j] *= .75
    LM, on = pl.LM, pl.on
    for i, n in enumerate(names):
        t = np.nonzero(part == i)[0]; t = t[once(m['P'], m['T'][t])]; T = m['T'][t]; mi = np.repeat(m['M'][t], 3); key = T.ravel().astype(np.int64) * 1000 + mi; uq, fi, inv = np.unique(key, return_index=True, return_inverse=True); v = T.ravel()[fi]; mv = mi[fi]; p = m['P'][v] - [i * FAR, 0, 0]; a = alb[mv] * m['K'][v]; o = on[v]; l = np.full((len(v), 2), 65535, np.uint16); l[o] = np.round(LM[v][o] / [pl.W, pl.H] * 65535).clip(0, 65500)
        q = lambda x, s: (np.clip(x[v] @ [.3, .59, .11] / s, 0, 1) ** .5 * 255 + .5).astype(np.uint8); pos.append(np.round(p * 1000).astype(np.int16)); nor.append(np.round(m['N'][v] * 127).astype(np.int8)); uv.append(np.round(m['U'][v] / tile[mv] * 1024).clip(-32768, 32767).astype(np.int16)); luv.append(l); col.append(np.concatenate([np.round(np.sqrt(np.clip(a, 0, 1)) * 255).astype(np.uint8), lay[mv][:, None].astype(np.uint8)], 1)); own.append(np.stack([q(Vd, 1.3), q(Vn * LK, 2.), fl[mv].astype(np.uint8), np.zeros(len(v), np.uint8)], 1)); idx.append(inv.reshape(-1, 3).astype(np.uint16)); rng[n] = [base, len(v), at_, T.size]; base += len(v); at_ += T.size
    A = dict(pos=np.concatenate(pos), nor=np.concatenate(nor), uv=np.concatenate(uv), luv=np.concatenate(luv), col=np.concatenate(col), own=np.concatenate(own), idx=np.concatenate(idx)); b = bytearray(); at = {}
    for kk, a in A.items(): b.extend(b'\0' * (-len(b) % 4)); at[kk] = [len(b), int(a.size)]; b.extend(np.ascontiguousarray(a).tobytes())
    j = json.dumps(dict(at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open(OUT + 'kit.bin', 'wb').write(gzip.compress(b'HNK1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); json.dump(dict(rng=rng, page=[pl.W, pl.H]), open(OUT + 'near.json', 'w')); print('near', base, 'corners', A['idx'].size // 3, 'triangles', os.path.getsize(OUT + 'kit.bin'), os.path.getsize(OUT + 'kit-light.webp'), round(time.time() - t0), 's')
    S = 512; sh = np.zeros((4 * S, 4 * S, 4), np.uint8)
    for i, n in enumerate(MATS): im = cv2.imread(f'{TEX}/{n}.webp', cv2.IMREAD_UNCHANGED); im = cv2.resize(im, (S, S), interpolation=cv2.INTER_AREA); im = im if im.shape[2] == 4 else np.dstack([im, np.full((S, S), 255, np.uint8)]); r, c = divmod(i, 4); sh[r * S:(r + 1) * S, c * S:(c + 1) * S] = im[..., [2, 1, 0, 3]]
    Image.fromarray(sh).save(OUT + 'kit-mats.webp', quality=70, method=6, exact=True); print('mats', os.path.getsize(OUT + 'kit-mats.webp'))
def once(P, T):
    """which triangles stay: of two four-cornered faces back to back on the very same place (a cloth with two sides: kit.quad's `two`) the first; the page shows either side of whatever stands there, and the two would flicker through each other"""
    q = np.round(P[T] * 1000).astype(np.int64); keep = np.ones(len(T), bool); had = set(); i = 0
    while i + 1 < len(T):
        c = {tuple(x) for x in np.concatenate([q[i], q[i + 1]])}
        if len(c) != 4: i += 1; continue
        k = tuple(sorted(c))
        if k in had: keep[i:i + 2] = False
        had.add(k); i += 2
    return keep
def tops():
    for n, m in MODS.items():
        if m['kind'] == 'top': m['h'] = round(float(shape(n).done()['P'][:, 1].max()), 3)
def main():
    pictures_there(); tops(); a = sys.argv[1:]; a or subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boards.py')], check=True);        # (by its place: the estate has a boards.py too)
    names = list(MODS); names = [n for n in names if n in a[a.index('--only') + 1].split(',')] if '--only' in a else names
    if '--near' not in a or '--pics' in a: pictures(names)
    if '--pics' not in a or '--near' in a: near(names)
    BD = {n: getattr(shape(n), 'board_', None) for n in names}; nr = json.load(open(OUT + 'near.json')) if os.path.exists(OUT + 'near.json') else dict(rng={}, page=[1, 1]); json.dump(dict(cell=C, per=PER, page=nr['page'], mats=MATS, mods=[dict(n=n, k=MODS[n]['kind'], w=MODS[n]['w'], h=MODS[n]['h'], t=MODS[n]['tags'], sign=[round(float(v), 3) for v in BD[n]] if BD.get(n) else None, at=nr['rng'].get(n)) for n in names] + [dict(n=n, k='x', w=1, h=1, t={}) for n in EXTRA], boards=json.load(open(OUT + 'boards.json'))), open(OUT + 'kit.json', 'w'), separators=(',', ':'))
if __name__ == '__main__': main()
