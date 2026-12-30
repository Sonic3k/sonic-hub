"""Where the kerbs of the streets really lie: read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 0.6 m a point), written to kerbs_read.json for the bake (world.py). The map gives a street's line, drawn by hand,
0 to 5 m beside its middle, and its lanes, not its width: laid by rule (lanes × 3.4 m and a row of parked cars each side) many came out 4 to 8 m too wide, their kerbs over the walks and the front lawns.
   · the picture is straightened along each street (its ways of one name put end to end) and, every 10 m, over 40 m of it, it is reckoned how much of what is seen at each distance from the line looks like the road's own surface: its
     colour against the road's own tones there. A kerb is where that ends: from the middle out to it all is road, beyond it, over 3 m, nothing is; from one ten metres to the next it moves little
   · a stretch between two crossings has one width: the middle value of what was read along it, kept only where it was read alike along it (`SPREAD`) and clearly (`CONF`)
   · the lines painted on it: along each way, off its crossings, how much yellower, or whiter, the picture is at each distance than right beside it: a double yellow and the dashes between two lanes come out as peaks a quarter
     of a metre wide, good to about that much
   · then each stretch is looked at once more, closer (`closer`): over the whole of it, where the road's colour steps to that of what lies beside it. What is read is the asphalt; the gutter's concrete (0.6 m), less the picture's blur, comes to
     EDGE a side: so the streets measured at the picture's closest (Anza Avenue 24.4 m) come out
   · a divided street's two roadways each by themselves (`roadway`): the edge of the asphalt is asked for from many first guesses, 40 m by 40 m, and the likeliest run of answers from one end of the street to the other is the kerb; then the bed between the two is looked for as a thing of its own (`beds`)
Run in a folder that keeps the pictures (n_<i>_<j>.jpg: 500 m each):   python3 -I <repo>/…/data/kerbs.py <repo>/…/data [picture <street>… | roadways]     (picture: the straightened street with what was read, to be looked at;
roadways: only the divided streets' ones, the others kept as they were read; beds: only the bed between them; nofetch: with the pictures that are there). What is known by eye or by hand comes first: world.py WIDTHS, kerb_widths.json, the hand-built places' own streets."""
import collections, glob, json, math, os, pickle, sys, time, urllib.parse, urllib.request, warnings, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw
KX, KZ, LAT0, LON0 = math.cos(math.radians(33.92290)) * 111320.0, 110574.0, 33.92290, -118.39500          # (world.py's projection)
URL, S = 'https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer/exportImage?', 1667
BIG, QUIET = ('trunk', 'primary', 'secondary', 'tertiary'), ('residential', 'unclassified', 'living_street')
HALF, RES, WIN, STEP, TAU, REACH = 22.0, 0.25, 20, 10, 0.22, 3.0
YEL, WHI = 3.0, 2.2                                                                                      # how much yellower (in 255) a yellow line is than what lies beside it, how much whiter a white one
EDGE, LOOSE = 0.5, 0.2                                                                                   # m from the asphalt's edge as seen to the kerb: the gutter, less the picture's blur · from an edge of the first reading only
CONF, SPREAD, GUTTER, CLEAR = 0.45, 1.0, 0.7, 16.0                                                      # CLEAR: m from a crossing's point before anything is read

# ── the pictures ──
def fetch(tiles):
    for i, j in tiles:
        f = 'n_%d_%d.jpg' % (i, j)
        if os.path.exists(f): continue
        x0, z0 = i * 500, j * 500; q = dict(bbox=','.join(map(str, (x0 / KX + LON0, LAT0 - (z0 + 500) / KZ, (x0 + 500) / KX + LON0, LAT0 - z0 / KZ))), bboxSR=4326, imageSR=4326, size='%d,%d' % (S, S), format='jpg', compressionQuality='88', f='image', adjustAspectRatio='false', bandIds='0,1,2', interpolation='RSP_BilinearInterpolation')
        for k in range(12):
            try: b = urllib.request.urlopen(urllib.request.Request(URL + urllib.parse.urlencode(q), headers={'User-Agent': 'places-check/1'}), timeout=100).read(); assert b[:2] == b'\xff\xd8'; open(f, 'wb').write(b); print(f, len(b), flush=True); break
            except Exception as e: print(f, str(e)[:60], flush=True); time.sleep(4)
_c = collections.OrderedDict()
def tile(i, j):
    if (i, j) not in _c:
        f = 'n_%d_%d.jpg' % (i, j); _c[(i, j)] = np.asarray(Image.open(f).convert('RGB'), np.uint8) if os.path.exists(f) and os.path.getsize(f) > 1000 else None
        if len(_c) > 40: _c.popitem(False)
    _c.move_to_end((i, j)); return _c[(i, j)]
def sample(X, Z):
    out = np.full(X.shape + (3,), np.nan, 'f4'); I = np.floor(X / 500).astype(int); J = np.floor(Z / 500).astype(int)
    for i, j in {(a, b) for a, b in zip(I.ravel(), J.ravel())}:
        A = tile(i, j)
        if A is None: continue
        m = (I == i) & (J == j); c = np.clip((X[m] - i * 500) / 500 * S - .5, 0, S - 1.001); r = np.clip((Z[m] - j * 500) / 500 * S - .5, 0, S - 1.001); c0, r0 = c.astype(int), r.astype(int); u, v = (c - c0)[:, None], (r - r0)[:, None]
        out[m] = (A[r0, c0] * (1 - u) + A[r0, c0 + 1] * u) * (1 - v) + (A[r0 + 1, c0] * (1 - u) + A[r0 + 1, c0 + 1] * u) * v
    return out

# ── the streets ──
def ways(folder):
    if os.path.exists('ways.pkl'): return pickle.load(open('ways.pkl', 'rb'))
    nodes, W = {}, {}
    for f in sorted(glob.glob(os.path.join(folder, 'osm', '*.osm'))):
        for ev, e in ET.iterparse(f, events=('end',)):
            if e.tag == 'node': nodes[e.get('id')] = ((float(e.get('lon')) - LON0) * KX, (LAT0 - float(e.get('lat'))) * KZ); e.clear()
            elif e.tag == 'way':
                tg = {t.get('k'): t.get('v') for t in e.findall('tag')}
                if 'highway' in tg: W[e.get('id')] = (tg, [n.get('ref') for n in e.findall('nd')])
                e.clear()
            elif e.tag == 'relation': e.clear()
    out = {w: (tg, [nodes[n] for n in nd if n in nodes], [n for n in nd if n in nodes]) for w, (tg, nd) in W.items()}; pickle.dump(out, open('ways.pkl', 'wb')); return out
one = lambda tg: tg.get('oneway') in ('yes', '1', 'true')
road = lambda tg: tg.get('highway') in BIG + QUIET and tg.get('area') != 'yes' and tg.get('bridge') in (None, 'no') and tg.get('tunnel') in (None, 'no')
def chains(W):
    """the ways of one street put end to end → [([(way, taken backwards)], [points], [metres at which each way begins], length)]"""
    use = [w for w, (tg, p, nd) in W.items() if road(tg) and tg.get('name') and len(p) > 1]; E = collections.defaultdict(list); done = set(); out = []; key = lambda w: (W[w][0]['name'], one(W[w][0]))
    for w in use: E[W[w][2][0]].append(w); E[W[w][2][-1]].append(w)
    def d(a, b): l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9; return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
    for w0 in sorted(use):
        if w0 in done: continue
        ch = [(w0, 0)]; done.add(w0)
        for back in (0, 1):
            while True:
                w, rev = ch[0] if back else ch[-1]; _, p, nd = W[w]; q = p[::-1] if rev else p; n = (nd[-1] if rev else nd[0]) if back else (nd[0] if rev else nd[-1]); u = d(q[1], q[0]) if back else d(q[-2], q[-1]); best = None
                for o in E[n]:
                    if o in done or key(o) != key(w0): continue
                    r = 0 if W[o][2][0] == n else 1; qo = W[o][1][::-1] if r else W[o][1]; v = d(qo[0], qo[1]); c = u[0] * v[0] + u[1] * v[1]
                    if one(W[w0][0]) and bool(r) != bool(back): continue
                    if c > 0.8 and (best is None or c > best[0]): best = (c, o, r)
                if best is None: break
                done.add(best[1])
                if back: ch.insert(0, (best[1], 1 - best[2]))
                else: ch.append((best[1], best[2]))
        P, at, s = [], [], 0.0
        for w, rev in ch: p = W[w][1][::-1] if rev else W[w][1]; at.append(s); s += sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])); P += p[1:] if P else p
        out.append((ch, P, at, s))
    return out
def along(p, step=1.0):
    p = np.asarray(p, float); d = np.hypot(*(p[1:] - p[:-1]).T); p = p[np.r_[True, d > 1e-6]]; d = np.hypot(*(p[1:] - p[:-1]).T); s = np.r_[0, np.cumsum(d)]; q = np.arange(0, s[-1], step); x, z = np.interp(q, s, p[:, 0]), np.interp(q, s, p[:, 1]); k = 9
    if len(q) < k + 2: u = (p[-1] - p[0]) / (np.hypot(*(p[-1] - p[0])) + 1e-9); return q, x, z, np.full(len(q), u[0]), np.full(len(q), u[1])
    g, h = (np.convolve(np.pad(np.gradient(v, step), k // 2, 'edge'), np.ones(k) / k, 'valid') for v in (x, z)); l = np.hypot(g, h) + 1e-9; return q, x, z, g / l, h / l

# ── the reading ──
def likeness(C, o):
    """how road-like each point is: its colour against the road's own tones (a street is often paved in two or three), taken in the middle 13 m over 90 m of the way"""
    n = len(C); V = C.mean(2); g = C[:, :, 1] - (C[:, :, 0] + C[:, :, 2]) / 2; sat = C.max(2) - C.min(2); mid = np.abs(o) < 6.5; A = np.zeros(V.shape, 'f4')
    for a in range(0, n, 30):
        b = slice(max(0, a - 30), min(n, a + 60)); v = V[b][:, mid]; u = np.isfinite(v) & (sat[b][:, mid] < 34); gg = g[b][:, mid][u]; v = v[u]
        if len(v) < 50: continue
        h, e = np.histogram(v, bins=60, range=(52, 232)); h = np.convolve(h, [1, 2, 3, 2, 1], 'same') / 9.0 / len(v); t = (e[:-1] + e[1:]) / 2; k0 = int(np.argmax(h)); tones = [t[k0]]
        for k in np.argsort(-h):                                                    # (another tone: a peak of its own with enough of the road in it — not a shadow, not paint, not a roof)
            if len(tones) >= 3 or h[k] < .018: break
            if min(abs(t[k] - w) for w in tones) > 12 and 78 < t[k] < min(182, t[k0] + 34) and (np.abs(v - t[k]) < 9).mean() > .13 and h[k] >= h[max(0, k - 2):k + 3].max() - 1e-9: tones.append(t[k])
        s = slice(a, min(n, a + 30)); w = np.zeros(V[s].shape)
        for q in tones: w = np.maximum(w, np.exp(-((V[s] - q) / 12.0) ** 2))
        A[s] = w * np.exp(-((g[s] - np.median(gg)) / 8.0) ** 2) * (sat[s] < 40)
    return np.nan_to_num(A)
def read(P):
    """→ what was read every 10 m along the line: dict(s, x, z, ux, uz, l, r (the offsets of the two edges, + to the right of the line), good)"""
    q, x, z, ux, uz = along(P); o = np.arange(-HALF, HALF + 1e-6, RES); m = len(o); C = sample(x[:, None] - uz[:, None] * o[None], z[:, None] + ux[:, None] * o[None]); ok = np.isfinite(C).all(2).mean(1) > .9; A = likeness(C, o) > 0.45; F = []
    for a in range(0, len(q), STEP):
        s = slice(max(0, a - WIN), min(len(q), a + WIN + 1)); w = ok[s]; f = A[s][w].mean(0) if w.mean() > .6 else np.zeros(m); F.append(np.convolve(np.pad(f, 2, 'edge'), np.ones(3) / 3, 'same')[2:-2])
    F = np.array(F); T, mid, r = len(F), m // 2, int(REACH / RES); Fs = np.stack([np.convolve(np.pad(f, 2, 'edge'), np.ones(5) / 5, 'valid') for f in F])   # (over 1.25 m: a painted line is no kerb)
    D = Fs - TAU; Gi = np.cumsum(np.c_[np.zeros(T), np.where(D > 0, 0.35 * D, 7 * D)], 1); Go = np.cumsum(np.c_[np.zeros(T), F - TAU], 1); L = np.full((T, m), -1e3); R = np.full((T, m), -1e3)
    for c in range(m):
        if c < mid - 4: L[:, c] = (Gi[:, mid] - Gi[:, c]) - (Go[:, c] - Go[:, max(0, c - r)])
        if c > mid + 4: R[:, c] = (Gi[:, c + 1] - Gi[:, mid]) - (Go[:, min(m, c + 1 + r)] - Go[:, c + 1])
    dull = F[:, np.abs(o) < 2.5].mean(1) < 0.45                                       # (under a bridge, under trees from side to side: nothing is seen, the kerbs run on as they were)
    for Q in (L, R): Q[dull] = np.where(Q[dull] < -500, -1e3, 0)
    def track(Q):
        E = Q.copy(); B = np.zeros(Q.shape, int)
        for t in range(1, T):                                                       # (at most 1.5 m in 10 m, each quarter of a metre costs)
            best = np.full(m, -1e9); arg = np.zeros(m, int)
            for d in range(-6, 7):
                p = np.roll(E[t - 1], d) - 0.35 * abs(d)
                if d > 0: p[:d] = -1e9
                if d < 0: p[d:] = -1e9
                u = p > best; best[u] = p[u]; arg[u] = d
            E[t] += best; B[t] = arg
        c = int(np.argmax(E[-1])); out = [c]
        for t in range(T - 1, 0, -1): c -= B[t][c]; out.append(c)
        return out[::-1]
    l, rr = track(L), track(R); i = [min(t * STEP, len(q) - 1) for t in range(T)]
    good = [bool(ok[i[t]]) and not dull[t] and F[t][l[t]:mid].mean() - F[t][max(0, l[t] - r):max(1, l[t])].mean() > CONF and rr[t] + 1 < m and F[t][mid:rr[t] + 1].mean() - F[t][rr[t] + 1:rr[t] + 1 + r].mean() > CONF for t in range(T)]
    return dict(s=q[i], x=x[i], z=z[i], ux=ux[i], uz=uz[i], l=np.array([o[c] - RES / 2 for c in l]), r=np.array([o[c] + RES / 2 for c in rr]), good=np.array(good)), (q, o, C)
def blocks(W, J, ch, D):
    """between two crossings → [(from, to, left edge, right edge, how unlike it was read along it, readings)]"""
    cuts, s = [0.0], 0.0
    for w, rev in ch:
        q = list(zip(W[w][2], W[w][1])); q = q[::-1] if rev else q
        for (a, pa), (b, pb) in zip(q, q[1:]):
            if a in J: cuts.append(s)
            s += math.hypot(pb[0] - pa[0], pb[1] - pa[1])
        if q[-1][0] in J: cuts.append(s)
    cuts = sorted(set(cuts + [s])); out = []
    for a, b in zip(cuts, cuts[1:]):
        for c in range(max(1, round((b - a) / 160.0))):                              # (a long block in pieces of some 160 m: its line may bend away from the map's)
            n = max(1, round((b - a) / 160.0)); u, v = a + (b - a) * c / n, a + (b - a) * (c + 1) / n; I = (D['s'] >= max(u, a + CLEAR)) & (D['s'] <= min(v, b - CLEAR)) & D['good']
            if I.sum() < 3: continue
            l, r = D['l'][I], D['r'][I]; out.append((u, v, float(np.median(l)), float(np.median(r)), float(max(np.subtract(*np.percentile(l, (75, 25))), np.subtract(*np.percentile(r, (75, 25))))), int(I.sum())))
    return out

def painted(C, o, u, v, l, r):
    """the lines painted along the street from u to v metres, between its two edges l and r → [(kind 'y' yellow / 'w' white, offset, how much it stands out, how near to yellow it is: 0 … 1)]"""
    R = C[int(u):int(v)]
    if len(R) < 18: return []
    V = R.mean(2); Y = (R[:, :, 0] + R[:, :, 1]) / 2 - R[:, :, 2]; m = np.isfinite(V) & (V > 70) & (V < 225); inn = lambda i, e: l + e < o[i] < r - e; top = lambda p, i: p[i] >= p[i - 2:i + 3].max() - 1e-9
    with np.errstate(all='ignore'), warnings.catch_warnings():
        warnings.simplefilter('ignore'); y = np.nanmean(np.where(m, Y, np.nan), 0); k = int(2.5 / RES); y = np.array([y[i] - np.nanmedian(y[max(0, i - k):i + k + 1]) for i in range(len(y))]); k = int(1.0 / RES); d = np.clip(np.where(m, V - (np.roll(V, k, 1) + np.roll(V, -k, 1)) / 2, np.nan), -25, 25); w = np.nanmean(d, 0)   # (white: row by row against a metre to either side, so that neither a car nor a shadow carries it)
    y, w = np.nan_to_num(y), np.nan_to_num(w)
    def peaks(p, least, e):
        out = []
        for i in sorted((i for i in range(2, len(p) - 2) if p[i] > least and top(p, i) and inn(i, e)), key=lambda i: -p[i]):
            if all(abs(o[i] - o[j]) > 1.6 for j in out): out.append(i)
        return out
    a = peaks(y, YEL, 2.2); a = [i for i in a if y[i] > 0.3 * y[a[0]]][:3]; b = [i for i in peaks(w, WHI, 1.0) if all(abs(o[i] - o[j]) > 0.9 for j in a)]
    return [('y', float(o[i]), float(y[i]), 1.0) for i in a] + [('w', float(o[i]), float(w[i]), round(float(np.clip(y[max(0, i - 2):i + 3].max() / YEL, 0, 1)), 1)) for i in b]

def closer(C, o, l, r, beside=(False, False)):
    """a second, closer look for where the asphalt ends, along a whole stretch (rows a metre apart) whose edges were first read at l and r: the middle value of what is seen at each distance, each row against its own road tone — so that a
    tree's shade, a drive, a car count for little —, and the step in it from the road to what lies beside it, the innermost that is clear. Not a step beyond which the road's own colour goes on (a line, a seam), nor one well inside the first
    reading beyond which it is now this, now that (cars standing at the kerb). beside: is there another road right beside it on the left, on the right — a frontage road: then a strip with a hedge parts the two, and no car stands at it → (left edge or
    None, right edge or None)"""
    V = C.mean(2); g = C[:, :, 1] - (C[:, :, 0] + C[:, :, 2]) / 2; b = C[:, :, 0] - C[:, :, 2]; mid = (o > l + 2.4) & (o < r - 2.4); n, m, w = int(1.0 / RES), int(.25 / RES), int(1.6 / RES); out = []
    if mid.sum() < 8 or len(C) < 12: return None, None
    with np.errstate(all='ignore'), warnings.catch_warnings():
        warnings.simplefilter('ignore'); T = lambda X: np.nanmedian(X - np.nanmedian(X[:, mid], 1)[:, None], 0); D, G, B = T(V), T(g), T(b); Q = np.subtract(*np.nanpercentile(V - np.nanmedian(V[:, mid], 1)[:, None], (80, 20), axis=0))
        for e, sg, by in ((l, -1, beside[0]), (r, 1, beside[1])):
            S = []
            for i in range(m + n + 1, len(o) - m - n - w - 2):
                d = sg * (o[i] - e)
                if not (-4.6 if by else -3.6) <= d <= 1.0: continue
                a, c, f = (slice(i - m - n, i - m), slice(i + m + 1, i + m + 1 + n), slice(i + 2, i + 2 + w)) if sg > 0 else (slice(i + m + 1, i + m + 1 + n), slice(i - m - n, i - m), slice(max(0, i - 1 - w), i - 1))
                q = lambda X: float(np.nanmean(X[c]) - np.nanmean(X[a])); S.append((d, (q(D) ** 2 + (1.6 * q(G)) ** 2 + q(B) ** 2) ** .5, float(o[i]), *(float(np.nanmedian(X[f])) for X in (D, G, B, Q))))
            S.sort(); top = max((s[1] for s in S), default=0.0)
            out.append(next((x for k, (d, s, x, dd, gg, bb, qq) in enumerate(S) if s >= max(9.0, .42 * top) and s >= max(t[1] for t in S[max(0, k - 2):k + 3]) - 1e-9 and not (abs(dd) < 9 and abs(gg) < 4 and abs(bb) < 9) and not (qq > 36 and d < -1.2 and not by)), None))
    return tuple(out)

def cars(C, o, l, r):
    """the cars that stand along the two kerbs (the asphalt's edges l and r) of a stretch, by what is not the road's own colour in the 1.6 m beside each edge, three metres long or more (a dark one is told from shade by the lane and the walk
    beside it being in the light) → (at the left edge, at the right edge)"""
    V = C.mean(2); g = C[:, :, 1] - (C[:, :, 0] + C[:, :, 2]) / 2; sat = C.max(2) - C.min(2); mid = (o > l + 2.6) & (o < r - 2.6); fin = np.isfinite(V); out = []
    with np.errstate(all='ignore'), warnings.catch_warnings():
        warnings.simplefilter('ignore'); T = np.array([np.nanmedian(V[max(0, i - 15):i + 16][:, mid]) for i in range(len(V))])[:, None]; light = ((V > T + 20) | ((sat > 42) & (g < 6))) & (g < 9) & fin; dark = (V < T - 26) & fin
    for e, s in ((l, 1), (r, -1)):
        def part(X, a, b): m = (o >= min(e + s * a, e + s * b)) & (o <= max(e + s * a, e + s * b)); return X[:, m].mean(1)
        N = (part(light, .5, 2.1) > .5) | ((part(dark, .5, 2.1) > .55) & (part(dark, 3.0, 4.6) < .55) & (part(dark, -3.0, -1.2) < .55)); n = run = 0
        for v in list(N) + [False]:
            if v: run += 1
            else: n += max(1, round(run / 6.0)) if 3 <= run <= 13 else 0; run = 0        # (longer in one piece: a bus stop's concrete, no cars)
        out.append(n)
    return out

def keep(W, ch, at, B, O=lambda s: 0.0):
    """the blocks that were read well → [(from, to, how far right of the map's line the middle lies, width kerb to kerb)] (O: how far the line they were read along lies off the map's)"""
    K = []
    for u, v, l, r, sp, n in B:
        i = max(k for k, a in enumerate(at) if a <= (u + v) / 2); quiet = W[ch[i][0]][0]['highway'] in QUIET; w = r - l + 2 * GUTTER; o = (l + r) / 2 + O((u + v) / 2)
        if sp > (0.7 if quiet else SPREAD) or n < (4 if quiet else 3) or not (7.0 if quiet else 9.0) <= w <= (15.0 if quiet else 36.0) or abs(o) > 6.0: continue
        n_ = W[ch[i][0]][0].get('lanes', '').split(';')[0]
        if not quiet and n_.isdigit() and w < int(n_) * 2.9 + 1.0: continue        # (no room in it for the lanes the map gives it: something else was taken for its kerb)
        K.append((u, v, o, w))
    def alone(k):                                                                   # (read unlike the street's other blocks round it: a car park open to the street, a wall's foot taken for its kerb)
        N = [q for q in K if q is not k and abs((q[0] + q[1]) / 2 - (k[0] + k[1]) / 2) < 900.0]
        if abs(k[2]) > 3.0 and not any(abs(q[2] - k[2]) < 1.5 for q in N): return True     # (so far off the map's line, and nothing near it that says the same: one edge was missed)
        return len(N) >= 2 and (abs(k[2] - np.median([q[2] for q in N])) > 2.5 or abs(k[3] - np.median([q[3] for q in N])) > 7.0)
    return [k for k in K if not alone(k)]

def middle(K):
    """the middle's offset along the street, from its blocks: as read within them, evenly from one to the next, back to the map's line (over 35 m, from 25 m on) where nothing is read near → a function of the metres along it"""
    S_, O_ = [], []
    for u, v, o, w in K: e = min(20.0, (v - u) / 3); S_ += [u + e, v - e]; O_ += [o, o]
    S_ = np.array(S_); near = lambda s: float(np.abs(S_ - s).min()); return (lambda s: float(np.interp(s, S_, O_)) * max(0.0, 1 - max(0.0, near(s) - 25.0) / 35.0)), near

SIDE = {}
def beside(W):
    """every street's strokes by squares of 50 m, for along_side"""
    SIDE.clear()
    for w, (tg, P, nd) in W.items():
        if tg.get('highway') not in BIG + QUIET: continue
        for a, b in zip(P, P[1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 25))
            for k in range(n + 1): x, z = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n; SIDE.setdefault((int(x // 50), int(z // 50)), set()).add((w, a, b))
def along_side(P, at, L, s, long, o, w, own):
    """does another street run right beside this one, its line within 9 m of the edge read here, on the left, on the right (a frontage road)"""
    q, x, z, ux, uz = along(P, 1.0); out = [0, 0]
    for t in (-.3, 0.0, .3):
        i = min(len(q) - 1, max(0, int(s + t * long))); X, Z, UX, UZ = x[i], z[i], ux[i], uz[i]; hit = set()
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                for w2, p, r in SIDE.get((int(X // 50) + a, int(Z // 50) + b), ()):
                    dx, dz = r[0] - p[0], r[1] - p[1]; l = math.hypot(dx, dz)
                    if w2 in own or l < 1 or abs(dx * UX + dz * UZ) / l < .97: continue
                    k = ((X - p[0]) * dx + (Z - p[1]) * dz) / l; d = (p[0] + dx / l * k - X) * -UZ + (p[1] + dz / l * k - Z) * UX
                    if -2 <= k <= l + 2 and w / 2 - 2 < abs(d - o) < w / 2 + 9: hit.add(d > o)
        for h in hit: out[int(h)] += 1
    return out[0] >= 2, out[1] >= 2

def street(W, ch, P, at, L, J):
    """a street read: → {way: [width kerb to kerb, [[metres along the way from its first point, the middle's offset to the right of it], …], [metres along the way where its lines were read, that middle's offset there, [kind of line, how far right of
    the middle, how much it stands out], …], [metres looked at, cars standing along its left kerb, along its right one]]}. Read twice: along the map's line, then along the middle found so (a line the map bends away from the street smears what is seen across it)"""
    D, _ = read(P); K = keep(W, ch, at, blocks(W, J, ch, D))
    if not K: return {}, 0
    O1, _ = middle(K); q, x, z, ux, uz = along(P, 5.0); o = np.array([O1(s) for s in q]); P2 = list(zip(x - uz * o, z + ux * o)); D, (q, ox, C) = read(P2); f = L / max(1e-6, float(q[-1]) + 1.0); D['s'] = D['s'] * f; B = blocks(W, J, ch, D); K2 = keep(W, ch, at, B, O1); K2 = [h for h in K2 if not any(abs(k[0] - h[0]) < 1 and h[3] < k[3] - 3.0 for k in K)]; K = sorted(K2 + [k for k in K if all(abs(k[0] - h[0]) > 1 for h in K2)])   # (a block read well only the first time stays as it was read then, and one read much narrower the second time: where half the road is paved in another tone it ended there)
    K2, K = K, []
    for u, v, o_, w_ in K2:                                                        # (each stretch of a main street, its edges looked for once more, closer: the first reading takes a walk of the asphalt's own grey for road, by a metre a side and more. A quiet street's kerbs are full of cars: it stays as first read)
        c_ = W[ch[max(k for k, a in enumerate(at) if a <= (u + v) / 2)][0]][0]
        if c_['highway'] in QUIET: K.append((u, v, o_, w_)); continue
        m_, h_ = o_ - O1((u + v) / 2), w_ / 2 - GUTTER; l, r = closer(C[max(0, int((u + CLEAR) / f)):int((v - CLEAR) / f)], ox, m_ - h_, m_ + h_, along_side(P, at, L, (u + v) / 2, v - u, o_, w_, {w for w, _ in ch})); l, r = (m_ - h_ - LOOSE if l is None else l - EDGE), (m_ + h_ + LOOSE if r is None else r + EDGE)
        n_ = c_.get('lanes', '').split(';')[0]; ok_ = r - l >= max(w_ - 2 * (GUTTER - LOOSE) - 4.0, int(n_) * 2.9 + 1.0 if n_.isdigit() else 7.0)
        K.append((u, v, (l + r) / 2 + O1((u + v) / 2), r - l) if ok_ else (u, v, o_, w_ - 2 * (GUTTER - LOOSE)))   # (narrower than its lanes: cars waiting at a light were taken for its edge)
    if not K: return {}, len(B)
    for i in range(1, len(K) - 1):                                                 # (a stretch unlike the two beside it, which are alike: read wrong — it has theirs)
        p, k, q = K[i - 1], K[i], K[i + 1]
        if q[0] - p[1] < 400.0 and abs(p[3] - q[3]) < 2.0 and min(abs(k[3] - p[3]), abs(k[3] - q[3])) > 2.4: K[i] = (k[0], k[1], (p[2] + q[2]) / 2, (p[3] + q[3]) / 2)
    O, near = middle(K); out = {}
    for (w, rev), a in zip(ch, at):
        PW = W[w][1]; cl = np.r_[0, np.cumsum([math.hypot(q_[0] - p[0], q_[1] - p[1]) for p, q_ in zip(PW, PW[1:])])]; Lw = float(cl[-1]); m = [(min(v, a + Lw) - max(u, a), wd) for u, v, _, wd in K if min(v, a + Lw) - max(u, a) > 0]; sg = -1 if rev else 1; here = lambda d: a + (Lw - d if rev else d)
        off = [[round(float(d), 1), round(sg * O(here(float(d))), 2)] for d in cl if near(here(float(d))) <= 60.0]; wd = None; ln = []
        if m: k = sorted(m, key=lambda t: t[1]); c = 0.0; h = sum(t[0] for t in k) / 2; wd = next(t[1] for t in k if (c := c + t[0]) >= h)
        if not wd and W[w][0]['highway'] in BIG and K:                              # (nothing read well on it: between two stretches that were, near by and of one width, with the map's lanes the same on all three, it has theirs)
            s = a + Lw / 2; n_ = lambda t: next((W[c][0].get('lanes') for (c, _), q in zip(reversed(ch), reversed(at)) if q <= t), None); A_ = max((k for k in K if k[1] <= s), key=lambda k: k[1], default=None); Z_ = min((k for k in K if k[0] >= s), key=lambda k: k[0], default=None)
            q_ = [k for k, d in ((A_, A_ and a - A_[1]), (Z_, Z_ and Z_[0] - a - Lw)) if k and d <= (150.0 if A_ and Z_ else 60.0) and n_((k[0] + k[1]) / 2) == W[w][0].get('lanes')]
            if len(q_) == (2 if A_ and Z_ else 1) and abs(q_[0][3] - q_[-1][3]) <= 1.5: wd = (q_[0][3] + q_[-1][3]) / 2
        cr = []
        if wd and W[w][0]['highway'] in BIG:                                        # (its lines, off the crossings it meets: the longest stretch between two)
            X = sorted(here(float(cl[k])) for k, n in enumerate(W[w][2]) if n in J); E = [a + 3.0 - CLEAR] + X + [a + Lw - 3.0 + CLEAR]; u, v = max(((p + CLEAR, r - CLEAR) for p, r in zip(E, E[1:])), key=lambda t: t[1] - t[0]); s = (u + v) / 2; mid = O(s) - O1(s)
            ln = sorted(([k, round(sg * (x_ - mid), 2), round(g, 1), ye] for k, x_, g, ye in painted(C, ox, u / f, v / f, mid - wd / 2 + GUTTER, mid + wd / 2 - GUTTER)), key=lambda t: t[1])
            if ln: ln = [round(Lw - (s - a) if rev else s - a, 1), round(sg * O(s), 2)] + ln
            n = [0, 0, 0]                                                            # (and the cars that stand along it, off its crossings)
            for p, r in zip(E, E[1:]):
                R = C[max(0, int((p + CLEAR) / f)):int((r - CLEAR) / f)]
                if r - p - 2 * CLEAR < 12.0 or len(R) < 12 or np.isfinite(R).all(2).mean() < .9: continue
                m_ = O((p + r) / 2) - O1((p + r) / 2); c_ = cars(R, ox, m_ - wd / 2 + GUTTER, m_ + wd / 2 - GUTTER); n = [n[0] + len(R), n[1] + c_[0], n[2] + c_[1]]
            cr = [n[0], n[2], n[1]] if rev else n
        if wd or off: out[w] = [round(wd, 1) if wd else None, off, ln] + ([cr] if cr and cr[0] else [])
    return out, len(B)

# ── a divided street's roadway ──
LEFT_T, RIGHT_T, EDGE_M, GRID_ = {'left', 'slight_left', 'sharp_left', 'reverse'}, {'right', 'slight_right', 'sharp_right'}, 0.3, np.arange(-17, 17.01, .25)      # EDGE_M: as EDGE, at a median's kerb, which has next to no gutter
VOTES = {}                                                                                               # what every window of every roadway said, kept in the pictures' folder (roadway_votes.pkl): the slow part
def turning(tg):
    """(the lanes a one-way way has in the map, how many of them only turn left, how many only right)"""
    n = (tg.get('lanes') or '').split(';')[0]; t = [set(v for v in q.split(';') if v and v != 'none') for q in tg['turn:lanes'].split('|')] if tg.get('turn:lanes') else []; a = b = 0
    while a < len(t) and t[a] & LEFT_T and 'through' not in t[a]: a += 1
    while b < len(t) - a and t[-1 - b] & RIGHT_T and 'through' not in t[-1 - b] and not t[-1 - b] & LEFT_T: b += 1
    return int(n) if n.isdigit() else None, a, b
def votes(C, o, n):
    """`closer` asked from many first guesses → how many of them (0 … 1) come to each place of GRID_ for the left edge, for the right one"""
    h = (n * 3.3 + 1.0) / 2; V = [closer(C, o, m - h - d, m + h + d) for m, D in ((0.0, np.arange(-1.0, 3.6, .5)), (-1.5, (0., 1., 2.)), (1.5, (0., 1., 2.))) for d in D]
    return [np.array([sum(1 for v in V if v[k] is not None and abs(v[k] - g) <= .3) for g in GRID_]) / len(V) for k in (0, 1)]
def likeliest(E, free):
    """from window to window (E: their votes) the likeliest run of an edge: a kerb runs straight, a metre aside costs as much as a window that says nothing; free[t]: before t a lane to turn from begins or ends, there it may step"""
    A = np.abs(GRID_[:, None] - GRID_[None]); D = 1 - E[0]; B = []
    for t in range(1, len(E)): q = D[None] + np.minimum(A, .35 if free[t] else 1.8) + .02 * A; B.append(q.argmin(1)); D = q.min(1) + 1 - E[t]
    k = int(D.argmin()); out = [k]
    for b in B[::-1]: k = int(b[k]); out.append(k)
    return out[::-1]
def roadway(W, ch, P, at, L, J, pair):
    """a one-way roadway read (pair: of a divided street, its left edge a median's). Its line is drawn onto the middle between its kerbs where it has no lane to turn from, so that its outer kerb and its through lanes run on past a pocket → {way: [[its left kerb, its
    right one: m from that line (−, +)], [[metres along the way from its first point, how far right of the map's line that line lies], …], [the lines painted on it: kind, m right of that line, how much it stands out, how near to yellow], [metres looked at, cars along
    its left kerb, along its right one]]}"""
    q, x, z, ux, uz = along(P); o = np.arange(-18, 18.01, RES); C = sample(x[:, None] - uz[:, None] * o[None], z[:, None] + ux[:, None] * o[None]); V = []; el = EDGE_M if pair else EDGE; lens_ = lambda w: np.r_[0, np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(W[w][1], W[w][1][1:])])]
    key = tuple(w for w, _ in ch); V = [dict(v) for v in VOTES.get(key, ())]
    for i, ((w, _), a) in enumerate(zip(ch, at) if key not in VOTES else ()):
        cl = lens_(w); nd = W[w][2]; l = float(cl[-1]); cut = sorted({0.0, l} | {float(c) for c, n in zip(cl, nd) if n in J}); n, lp, rp = turning(W[w][0])
        for u, v in zip(cut, cut[1:]):
            u, v = u + (12 if u > 0 or nd[0] in J else 0), v - (12 if v < l or nd[-1] in J else 0); k = max(1, round((v - u) / 40))
            for c in range(k if v - u >= 12 else 0):
                s0, s1 = a + u + (v - u) * c / k, a + u + (v - u) * (c + 1) / k; R = C[int(s0):int(s1)]
                if len(R) >= 10 and np.isfinite(R).all(2).mean() > .95: E = votes(R, o, n or 3); V.append(dict(i=i, s=(s0 + s1) / 2, s0=s0, s1=s1, lp=lp, rp=rp, E=E))
    if key not in VOTES: VOTES[key] = [dict(v) for v in V]
    if len(V) < 2: return {}
    for k, t in ((0, 'lp'), (1, 'rp')):
        for v, g in zip(V, likeliest([v['E'][k] for v in V], [False] + [a[t] != b[t] for a, b in zip(V, V[1:])])): v[k] = float(GRID_[g]) + (-el if k == 0 else EDGE); v[k, 'n'] = float(v['E'][k][g])
    S = np.array([v['s'] for v in V]); reg = []
    for k, t in ((0, 'lp'), (1, 'rp')):                                            # (its edges where nothing turns: a running median, evenly from one to the next)
        U = [v for v in V if not v[t]] or V; m = [float(np.median([u[k] for u in U[max(0, j - 1):j + 2]])) for j in range(len(U))]; reg.append((np.array([v['s'] for v in U]), np.array(m)))
    edge = lambda k, s: float(np.interp(s, *reg[k])); K_ = np.arange(0, L + 25, 25.0); mid_ = np.array([(edge(0, s) + edge(1, s)) / 2 for s in K_]); mid_ = np.convolve(np.pad(mid_, 2, 'edge'), np.ones(5) / 5, 'valid'); mid = lambda s: float(np.interp(s, K_, mid_)); out = {}
    for i, ((w, _), a) in enumerate(zip(ch, at)):
        cl = lens_(w); l = float(cl[-1]); n, lp, rp = turning(W[w][0]); U = [v for v in V if v['i'] == i]; e, turn_ = [], []; near_ = min(abs(S - (a + l / 2)))
        if near_ > 150 + l / 2: continue                                           # (nothing seen of it, nor near it)
        for k, t in ((0, lp), (1, rp)):
            sg = 1 if k else -1; g = [(v[k] - mid(v['s']), v[k, 'n'] + .05) for v in U]; r_ = edge(k, a + l / 2) - mid(a + l / 2)
            if g: seen_ = max(b for _, b in g) > .35; g.sort(); c = np.cumsum([b for _, b in g]); val = g[int(np.searchsorted(c, c[-1] / 2))][0]
            else: seen_, val = False, r_
            if not t and abs(val - r_) > 1.2: val = r_
            if t and not (seen_ and abs(val - r_) > 2.4 * t): turn_.append((k, sg * 3.05 * t))
            e.append(val)
        plain = [t for t in (turning(W[ch[q][0]][0]) for q in sorted(range(len(ch)), key=lambda q: abs(q - i))) if t[0] and not t[1] and not t[2]][:1]; more = max(0, lp + rp - max(0, (plain[0][0] if plain and n else 0) - ((n or 0) - lp - rp)))
        for k, d in turn_:                                                         # (its lanes to turn from are there though their edge was not seen: into the median, or out from the outer kerb — but where the way beside it has as many lanes without them: then they are among those)
            if more: e[k] = edge(k, a + l / 2) - mid(a + l / 2) + d * min(1.0, more / (lp + rp))
        if not (n or 2) * 2.7 + .5 <= e[1] - e[0] <= (n or 2) * 4.6 + 5.0: continue
        X = [float(c) for c, n_ in zip(cl, W[w][2]) if n_ in J]; E = [3.0 - CLEAR] + X + [l - 3.0 + CLEAR]; u, v = max(((p + CLEAR, r - CLEAR) for p, r in zip(E, E[1:])), key=lambda t: t[1] - t[0]); ln = []
        if v - u >= 18: m = mid(a + (u + v) / 2); ln = sorted(([k, round(x_ - m, 2), round(g, 1), ye] for k, x_, g, ye in painted(C, o, a + u, a + v, m + e[0] + el, m + e[1] - EDGE)), key=lambda t: t[1])
        cr = [0, 0, 0]
        for p, r in zip(E, E[1:]):
            R = C[max(0, int(a + p + CLEAR)):int(a + r - CLEAR)]
            if r - p - 2 * CLEAR < 12.0 or len(R) < 12 or np.isfinite(R).all(2).mean() < .9: continue
            m = mid(a + (p + r) / 2); c = cars(R, o, m + e[0] + el, m + e[1] - EDGE); cr = [cr[0] + len(R), cr[1] + c[0], cr[2] + c[1]]
        out[w] = [[round(e[0], 2), round(e[1], 2)], [[round(float(d), 1), round(mid(a + float(d)), 2)] for d in cl], ln, cr]
    return out
def paired(W, ch, P, L):
    """is there another roadway of the same street beside this one that runs the other way"""
    nm = W[ch[0][0]][0]['name']; q, x, z, ux, uz = along(P, 20.0); hit = 0
    for i in range(len(q)):
        hit += any((b[0] - a[0]) * ux[i] + (b[1] - a[1]) * uz[i] < 0 and 0 <= ((x[i] - a[0]) * (b[0] - a[0]) + (z[i] - a[1]) * (b[1] - a[1])) / max(1e-6, (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) <= 1 and abs((x[i] - a[0]) * uz[i] - (z[i] - a[1]) * ux[i]) < 45 for a, b in PAIR_.get(nm, ()) if min(a[0], b[0]) - 60 < x[i] < max(a[0], b[0]) + 60 and min(a[1], b[1]) - 60 < z[i] < max(a[1], b[1]) + 60)
    return hit > .4 * len(q)
PAIR_ = collections.defaultdict(list)
def divided(W, J, seen, A):
    """the one-way roadways of the bigger streets, read"""
    PAIR_.clear(); rw = {}; f = 'roadway_votes.pkl'; VOTES.update(pickle.load(open(f, 'rb')) if os.path.exists(f) else {})
    for w, (tg, p, nd) in W.items():
        if one(tg) and road(tg) and tg.get('name'): PAIR_[tg['name']].extend(zip(p, p[1:]))
    for ch, P, at, L in chains(W):
        if L < 100 or not one(W[ch[0][0]][0]) or W[ch[0][0]][0]['highway'] not in BIG or not seen(P): continue
        q = roadway(W, ch, P, at, L, J, paired(W, ch, P, L)); rw.update(q); A['roadways'] += 1; A['their ways'] += len(q)
    pickle.dump(VOTES, open(f, 'wb')); return rw

# ── the bed between a divided street's two roadways ──
def leaves(X, Z):
    """how much of a leaf each point is (NDVI, by the near infrared pictures canopy.py keeps: ir/c_<i>_<j>.jpg in the same folder, 1000 points a side; nan where there is none)"""
    out = np.full(X.shape, np.nan, 'f4'); I = np.floor(X / 500).astype(int); J = np.floor(Z / 500).astype(int)
    for i, j in {(a, b) for a, b in zip(I.ravel(), J.ravel())}:
        if (i, j) not in _r: f = 'ir/c_%d_%d.jpg' % (i, j); _r[(i, j)] = np.asarray(Image.open(f).convert('RGB'), np.uint8) if os.path.exists(f) else None
        if _r[(i, j)] is None: continue
        m = (I == i) & (J == j); c = np.clip(((X[m] - i * 500) * 2).astype(int), 0, 999); r = np.clip(((Z[m] - j * 500) * 2).astype(int), 0, 999); q = _r[(i, j)][r, c].astype('f4'); out[m] = (q[:, 0] - q[:, 1]) / (q[:, 0] + q[:, 1] + 1)
    return out
_r = {}
BED_GAP = 0.5                                                                                            # m: what is left between two roadways where no bed is seen: a kerb's breadth, a yellow line at either side
def beds(W, rw, A):
    """(w28) `roadway` asks where the asphalt ends; where trees stand in the bed their crowns and their shade are as dark as asphalt, and it went on under them by three metres and more (Marine Avenue, Manhattan Beach Boulevard). So the bed is looked for as a thing of
    its own: 20 m by 20 m, what between the two roadways is not of the road's tones — leaves (by the near infrared), earth and brick (warmer), concrete (lighter) — over most of the length is the bed. A roadway whose edge lay in it is taken back to its side, never narrower
    than its lanes are; where the two were read over one another a kerb's breadth is left between them; and where asphalt alone is seen between them (a lane to turn from in the middle, W Carson Street) they come together"""
    D, G = {}, collections.defaultdict(list); O = np.arange(-26, 8.01, .25); nd = collections.Counter(n for w, (tg, p, ns) in W.items() if road(tg) for n in set(ns)); want = {}
    for w in rw:
        if w not in W: continue
        q, x, z, ux, uz = along(W[w][1]); o = np.interp(q, [t[0] for t in rw[w][1]], [t[1] for t in rw[w][1]]); D[w] = (x - uz * o, z + ux * o, ux, uz)
        for k in range(0, len(q), 2): G[(int(D[w][0][k] // 20), int(D[w][1][k] // 20))].append((w, k))
    H = collections.defaultdict(list)                                                                    # what lies over the streets — bridges, viaducts: under them the picture shows their deck, not the street
    for w, (tg, p, ns) in W.items():
        if tg.get('highway') in (None, 'footway', 'path', 'cycleway', 'steps', 'pedestrian') or not (tg.get('bridge') not in (None, 'no') or (tg.get('layer') or '0').lstrip('+').split(';')[0].isdigit() and int((tg.get('layer') or '0').lstrip('+').split(';')[0]) > 0): continue
        hw = (int(tg['lanes']) if (tg.get('lanes') or '').isdigit() else 2 if 'link' in tg['highway'] else 4) * 1.85 + 3.0
        for a, b in zip(p, p[1:]):
            m = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) // 5))
            for k in range(m + 1): c = (a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m); H[(int(c[0] // 40), int(c[1] // 40))].append((c[0], c[1], hw, w))
    def under(w):
        """metre by metre: is something over the bed beside it"""
        x, z, ux, uz = D[w]; return np.array([any(v != w and math.hypot(a - x[k] - 5 * uz[k], b - z[k] + 5 * ux[k]) < hw + 7 for i in (-1, 0, 1) for j in (-1, 0, 1) for a, b, hw, v in H.get((int(x[k] // 40) + i, int(z[k] // 40) + j), ())) for k in range(len(x))], bool)
    def beside(w):
        """metre by metre the nearest roadway of the same name that runs the other way: (how far its line lies to the right of this one's, −, its number)"""
        x, z, ux, uz = D[w]; out = []
        for k in range(len(x)):
            best = None
            for v, m in (t for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) for t in G.get((int(x[k] // 20) + a, int(z[k] // 20) + b), ())):
                if v == w or W[v][0].get('name') != W[w][0].get('name') or D[v][2][m] * ux[k] + D[v][3][m] * uz[k] > -.8: continue
                dx, dz = D[v][0][m] - x[k], D[v][1][m] - z[k]; r = -dx * uz[k] + dz * ux[k]
                if abs(dx * ux[k] + dz * uz[k]) < 2.5 and r < -4 and (best is None or r > best[0]): best = (r, v)
            out.append(best)
        return out
    pair = {}
    for w in sorted(D):
        x, z, ux, uz = D[w]; n = len(x); (e0, e1), by = rw[w][0], beside(w) if n >= 16 else []
        if sum(b is not None for b in by) < .5 * max(16, n): continue
        ob = np.array([b[0] if b else np.nan for b in by]); pair[w] = [(o, float(np.median([b[0] for b in by if b and b[1] == o])), sum(1 for b in by if b and b[1] == o), float(np.percentile([b[0] for k, b in enumerate(by) if b and b[1] == o and (n < 40 or 10 <= k < n - 10)] or [b[0] for b in by if b and b[1] == o], 88))) for o in sorted({b[1] for b in by if b})]   # (…, and how near it comes: at its narrowest but for the ends)
        X = x[:, None] - uz[:, None] * O[None]; Z = z[:, None] + ux[:, None] * O[None]; C = sample(X, Z); V = leaves(X, Z); L = C.mean(2); warm = C[:, :, 0] - C[:, :, 2]; green = C[:, :, 1] - (C[:, :, 0] + C[:, :, 2]) / 2; ir = np.isfinite(V).mean() > .9
        s_, cl, ns = 0.0, [0.0], W[w][2]; far = ~under(w)
        for a, b in zip(W[w][1], W[w][1][1:]): s_ += math.hypot(b[0] - a[0], b[1] - a[1]); cl.append(s_)
        for c, k in zip(cl, ns):
            if nd[k] > (2 if k in (ns[0], ns[-1]) else 1): far[max(0, int(c) - 12):int(c) + 12] = False
        res = []
        for a in range(0, n, 20):
            t = slice(max(0, a - 10), min(n, a + 30)); ok = far[t] & np.isfinite(ob[t]) & np.isfinite(L[t]).all(1)
            if ok.sum() < 14: continue
            l, wa, v, g = L[t][ok], warm[t][ok], V[t][ok], green[t][ok]; m_ = float(np.median(ob[t][ok])); here = (O > max(e0 + 3.2, -3)) & (O < min(e1 - 3, 3.5)); there = np.abs(O - m_) < 2.2; la, lb = np.median(l[:, here]), np.median(l[:, there]) if there.any() else np.median(l[:, here])
            top, wt = max(la, min(lb, la + 45)), max(np.median(wa[:, here]), min(np.median(wa[:, there]) if there.any() else -99, np.median(wa[:, here]) + 10)); leaf = v > .09 if ir else g - np.median(g[:, here]) > 5; light = l > top + 22; earth = wa - wt > 15; dark = (l < min(la, lb) - 26) & ~leaf; f = ((leaf | light | earth) & ~dark).sum(0) / np.maximum(1, (~dark).sum(0)); f[(~dark).sum(0) < .25 * len(l)] = -1
            f3 = np.convolve(np.maximum(f, 0), np.ones(3) / 3, 'same'); room = (O > m_ + 2.6) & (O < -2.6); f3[~room] = 0; k = int(f3.argmax()); p = float(f3[k]); i0 = i1 = k; T = .62 * p
            gap = (O > m_ - rw[pair[w][0][0]][0][0] + .8) & (O < e0 - .8); bare = bool(gap.sum() >= 3 and (f[gap] >= 0).all() and f[gap].mean() < .22)   # (its middle: a yellow line may run along either side of it)
            if p < .42: res.append((None, None, bare)); continue
            while i0 > 0 and (f3[i0 - 1] >= T or (i0 > 3 and f3[i0 - 3:i0].max() >= T * 1.05)): i0 -= 1
            while i1 < len(O) - 1 and (f3[i1 + 1] >= T or (i1 < len(O) - 4 and f3[i1 + 1:i1 + 4].max() >= T * 1.05)): i1 += 1
            b = slice(i0, i1 + 1); lf, er = float(leaf[:, b].mean()), float(earth[:, b].mean()); wide = float(O[i1] - O[i0]) + .25
            res.append((float(O[i1]) + .12 - (.35 if lf > .3 else .1), lf, bare) if wide >= 1.5 or lf > .25 or er > .3 else (None, None, bare))   # (narrower than that, and white: a painted line)
        got = [r for r in res if r[0] is not None]; A['beds: roadways with another beside them'] += 1
        if got and len(got) >= .5 * len(res):
            c = turning(W[w][0])[0] or max(1, round((e1 - e0) / 3.5)); at_ = min(float(np.median([r[0] for r in got])), e1 - 3.15 * c - .3)
            if at_ - e0 > .5: want[w] = at_; A['beds: edges taken out of the bed'] += 1; A['beds: … m of them'] += n
        elif len(res) >= 2 and sum(r[2] for r in res) >= .7 * len(res): want[w] = None
    for w, v in want.items():
        if v is not None: rw[w][0][0] = round(v, 2); rw[w][2] = [t for t in rw[w][2] if t[1] > v + .7]     # (what was read as a line there lay along the bed)
    move = collections.defaultdict(float)
    for w in sorted(pair):
        for o, m_, k, m1 in pair[w]:
            if o not in rw or k < 12: continue
            room = rw[w][0][0] - (m1 - rw[o][0][0])                                                      # (at the narrowest: the two may draw together along their way)
            if room < BED_GAP: move[w] = max(move[w], (BED_GAP - room) / 2); move[o] = max(move[o], (BED_GAP - room) / 2)
            elif room > .8 and w in want and want[w] is None and want.get(o, 0) is None and move[w] <= 0: move[w] = max(move[w] or -9, -min(2.6, (room - BED_GAP) / 2))   # (by the least of its neighbours' rooms)
    for w, d in move.items():
        if d > 0: c = turning(W[w][0])[0] or max(1, round((rw[w][0][1] - rw[w][0][0]) / 3.5)); d = min(d, max(0, rw[w][0][1] - rw[w][0][0] - 2.9 * c - .2))
        if abs(d) < .05: continue
        rw[w][0][0] = round(rw[w][0][0] + d, 2); A['beds: a kerb\'s breadth left between two read over one another' if d > 0 else 'beds: roadways that come together, asphalt alone between them'] += 1
    return rw

def again(W, rw, A):
    """(28/12) a roadway's outer kerb asked a second time, another way: how much of its length is asphalt of its own tone, at each distance from its line; the kerb is where that falls away (and the gutter's 0.45 m beyond). `roadway` had let a lane to turn right step out
    of the kerb's line by three metres where it saw no step, and at some places read the walk with the road: looked at by eye on 115 of the ways he drives, this one was right on nine of ten where the two differ by 1.6 m and more and it is sure of itself. Taken
    there only, on dark asphalt, where the lanes still fit; what is wider than it was read, only on 40 m and more"""
    O = np.arange(-17, 17.01, .1); nd = collections.Counter(n for w, (tg, p, ns) in W.items() if road(tg) for n in set(ns)); near = lambda M, i: np.nanmedian(M[:, i], 1)[:, None]
    for w in sorted(rw):
        if w not in W: continue
        tg, P, ns = W[w]; q, x, z, ux, uz = along(P, 1.0); off = np.interp(q, [t[0] for t in rw[w][1]], [t[1] for t in rw[w][1]]); x, z = x - uz * off, z + ux * off; cl = [0.0]; e0, e1 = rw[w][0]
        for a, b in zip(P, P[1:]): cl.append(cl[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        ok = np.ones(len(q), bool)
        for c, n in zip(cl, ns):
            if nd[n] > (2 if n in (ns[0], ns[-1]) else 1): ok &= abs(q - c) > 9
        C = sample(x[:, None] - uz[:, None] * O[None], z[:, None] + ux[:, None] * O[None])[ok]; i = (O > e0 + 1.2) & (O < e1 - 1.2)
        if len(C) < 10 or np.isfinite(C).mean() < .95 or i.sum() < 20: continue
        L, warm, green = C.mean(2), C[:, :, 0] - C[:, :, 2], C[:, :, 1] - (C[:, :, 0] + C[:, :, 2]) / 2; La = near(L, i)
        f = ((abs(L - La) < 17) & (abs(warm - near(warm, i)) < 10) & (abs(green - near(green, i)) < 7)).mean(0); f = np.convolve(np.pad(f, 2, 'edge'), np.ones(5) / 5, 'valid'); fin = float(np.median(f[i])); k = last = int(np.argmin(abs(O - (max(e0, -6) + min(e1, 6)) / 2))); gap = 0
        while k < len(O) and gap <= 12:                                            # (a painted line is no kerb: 1.2 m at most without its asphalt)
            if f[k] >= .45 * fin: last, gap = k, 0
            else: gap += 1
            k += 1
        sure = (f[last] - f[min(last + 4, len(O) - 1)]) / max(.05, fin); r = float(O[last]) + .45; n = turning(tg)[0] or max(1, round((e1 - e0) / 3.5))
        if np.nanmedian(La) >= 150 or fin < .7 or sure < .2 or abs(r - e1) < 1.6 or not n * 2.75 + .5 <= r - e0 <= n * 4.6 + 5.0 or r > e1 and cl[-1] < 40: continue
        rw[w][0][1] = round(r, 2); rw[w][2] = [t for t in rw[w][2] if t[1] < r - .7]; A['roadways whose outer kerb the second reading moved ' + ('in' if r < e1 else 'out')] += 1
    return rw

def picture(name, W, J):
    for ch, P, at, L in chains(W):
        if W[ch[0][0]][0]['name'] != name: continue
        D, (q, o, C) = read(P); B = blocks(W, J, ch, D); K = 5; cols = []
        for a in range(0, len(q), 400):
            b = min(len(q), a + 400); M = np.stack([np.nanmedian(C[i:i + K], 0) if np.isfinite(C[i:i + K]).any() else np.zeros((C.shape[1], 3)) for i in range(a, b, K)]); im = Image.fromarray(np.nan_to_num(M).clip(0, 255).astype('u1')).resize((M.shape[1] * 2, M.shape[0] * 6), 0); d = ImageDraw.Draw(im); X = lambda v: (v - o[0]) / RES * 2; Y = lambda s: (s - a) / K * 6
            for k, (u, v, l, r, sp, n) in enumerate(B):
                if v < a or u > b: continue
                for e in (l, r): d.line([(X(e), Y(max(a, u))), (X(e), Y(min(b, v)))], fill=(255, 30, 30) if sp <= SPREAD else (255, 120, 200), width=2)
                if a <= (u + v) / 2 < b: d.text((2, Y((u + v) / 2) - 5), '%.1f %.1f' % (l, r), fill=(255, 255, 255))
            for s in range(a, b, 100): d.text((im.width - 62, Y(s)), '%d,%d' % (np.interp(s, D['s'], D['x']), np.interp(s, D['s'], D['z'])), fill=(255, 255, 0))
            d.line([(X(0), 0), (X(0), im.height)], fill=(255, 0, 255)); cols.append(im)
        for k in range(0, len(cols), 5):
            c = cols[k:k + 5]; s = Image.new('RGB', (sum(i.width + 6 for i in c), max(i.height for i in c)), (90, 90, 90)); x = 0
            for i in c: s.paste(i, (x, 0)); x += i.width + 6
            f = 'look_%s_%d_%d.png' % (name.replace(' ', '_'), round(L), k // 5); s.save(f); print(f, 'one-way' if one(W[ch[0][0]][0]) else 'two-way')

if __name__ == '__main__':
    data = sys.argv[1]; W = ways(data); names = collections.defaultdict(set)
    for w, (tg, p, nd) in W.items():
        if tg.get('highway') in BIG + QUIET + ('motorway_link', 'trunk_link'):
            for n in nd: names[n].add(tg.get('name') or w)
    beside(W); J = {n for n, s in names.items() if len(s) > 1}
    if len(sys.argv) > 2 and sys.argv[2] == 'picture': [picture(n, W, J) for n in sys.argv[3:]]; sys.exit()
    T = [t[:2] for t in json.load(open(os.path.join(data, '..', 'world', 'index.json')))['tiles']]; [fetch(T) if 'nofetch' not in sys.argv[2:] else None]; have = {(i, j) for i, j in T}; out, A, F = {}, collections.Counter(), os.path.join(data, 'kerbs_read.json'); seen = lambda P: any((int(x // 500), int(z // 500)) in have for x, z in P)
    if 'roadways' in sys.argv[2:] or 'beds' in sys.argv[2:]: out = json.load(open(F))['ways']                 # (the two-way streets as they were read before)
    else:
        for ch, P, at, L in chains(W):
            if L < 60 or one(W[ch[0][0]][0]) or not seen(P): continue
            q, n = street(W, ch, P, at, L, J); out.update(q); A['streets'] += 1; A['blocks read'] += n; A['ways'] += len(q); A['ways with a width'] += sum(1 for v in q.values() if v[0])
    rw = beds(W, json.load(open(F))['roadways'] if 'beds' in sys.argv[2:] else divided(W, J, seen, A), A)     # (beds: that alone, on the roadways as they were read)
    rw = again(W, rw, A)
    for w, q in json.load(open(os.path.join(data, 'kerbs_seen.json')))['roadways'].items():                    # (and those measured by eye, over what was read; the lines read outside them go)
        if q.get('new'): rw[w] = [[q['l'], q['r']], [[0.0, 0.0], [round(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(W[w][1], W[w][1][1:])), 1), 0.0]], [['w', x, 15.0, 0.0] for x in q.get('lines', [])], [0, 0, 0]]
        if w not in rw: continue
        if 'shift' in q: a, b = q['shift']; z = rw[w][1][-1][0] or 1.0; rw[w][1] = [[t, round(m + a + (b - a) * t / z, 2)] for t, m in rw[w][1]]; rw[w][2] = []
        if 'off' in q: rw[w][1] = [list(t) for t in q['off']]; rw[w][2] = []                                      # (where its line lies all along it: follow.py's, or by eye)
        e = rw[w][0] = [q.get('l', rw[w][0][0]), q.get('r', rw[w][0][1])]; rw[w][2] = [t for t in rw[w][2] if e[0] + .7 < t[1] < e[1] - .7]; A['roadways with an edge measured by eye'] += 1
    json.dump({'note': 'the streets\' kerbs as read off the aerial picture (NAIP, U.S. Geological Survey, public domain) on 27/12/2026 by kerbs.py: a way of the map (its number) → [its width from kerb to kerb, m (null: not read), [[metres along it from its first point, how far to the right of the map\'s line the middle between the kerbs lies, m], …], [metres along it where its painted lines were read, the middle\'s offset there, [y yellow or w white, how far to the right of that middle, m, how much it stands out, how near to yellow: 0 … 1], …], [metres of it looked at for cars, how many stand along its left kerb, how many along its right one]]. Read by a rule, not by eye; world.py takes it where nothing is known by eye',
               'roadways_note': 'the one-way roadways of the divided streets: a way → [[its left kerb, its right one: metres from the line it is drawn on, − to the left], [[metres along it from its first point, how far to the right of the map\'s line that line lies: the middle between its kerbs where it has no lane to turn from], …], [the lines painted on it, about that line: as above], [metres looked at for cars, along its left kerb, along its right one]]',
               'ways': {w: out[w] for w in sorted(out)}, 'roadways': {w: rw[w] for w in sorted(rw)}}, open(F, 'w'), separators=(',', ':')); print(dict(A))
