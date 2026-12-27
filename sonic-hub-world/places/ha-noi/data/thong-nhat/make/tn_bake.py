"""python3 tn_bake.py <sets> <hours> <spp> [second spp] [--shapes | --boxes]: the school's shapes and light → ../out/<set>.glow, <set>-<hour>.webp/.glow (engine/glow.js), each in the school's own axes among what stands round it in its years"""
import sys, os, math, time; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']
import light, grime, cv2; from glowpack import *; import tn, tn_crown, tn_town; from kit import Kit
grime.WALLS = grime.WALLS + ('vang', 'cam', 'trang', 'vangmoi'); grime.FLATS = grime.FLATS + ('san', 'xm', 'hoa')
OUT = '/home/claude/tn/out'; M = tn.M; G = -13.4
GAIN = dict(sang=25.3, chieu=36.5, toi=60.)                    # (the scale of the city's own light, places/ha-noi/hours.js: a pavement goes on over the seam without a step)
LAMP = dict(sang={}, chieu={}, toi=dict(tube=(7.4, 7.9, 8.2), bulb=(9., 6.6, 3.7))); SEEN = dict(sang={}, chieu={}, toi=dict(tube=7., bulb=9.))
SETS = {'tn-xua': (tn.xua, 2048, 2048, 1.45), 'tn-xua-lop': (tn.xua_lop, 1024, 1024, 1.3), 'tn-le02': (tn.le('02'), 512, 512, 1.), 'tn-le03': (tn.le('03'), 512, 512, 1.), 'tn-le05': (tn.le('05'), 512, 512, 1.), 'tn-nay': (tn.nay, 2048, 2048, 1.35), 'tn-bien': (tn.bien, 512, 512, 1.)}
WITH = {'tn-xua': ('tn-xua-lop',), 'tn-xua-lop': ('tn-xua',), 'tn-le02': ('tn-xua',), 'tn-le03': ('tn-xua',), 'tn-le05': ('tn-xua',), 'tn-nay': (), 'tn-bien': ()}
# where an eye settles (its own axes): name, x0, z0, x1, z1, heights, the spots it is judged from. The class-rooms first, then the galleries, the way in, the yard, the ground under the trees
def rooms():
    o = []
    for r in range(5): x = tn.R1['x'] + r * 7.2; o.append((f'n{r}', x + .1, tn.R1['z'] - 5.8, x + 7.1, tn.R1['z'], (0, 3.4), [(x + 4.9, tn.R1['z'] - 3.0), (x + 3.6, tn.R1['z'] - 1.2)]))
    for r in range(6): x = tn.R2['x'] - r * 7.2; o.append((f's{r}', x - 7.1, tn.R2['z'], x - .1, tn.R2['z'] + 5.8, (0, 3.4), [(x - 4.9, tn.R2['z'] + 3.0), (x - 3.6, tn.R2['z'] + 1.2)]))
    return o
OPEN = ('vuoncay', 'loivao', 'sant', 'sand')
def grounds(y): return [('vuoncay', -51.5, -16.6, -28, 40.4, (-1, 30), [(-37, 9), (-33, -8), (-44, 24)]), ('loivao', 0, y, 17, 0, (-1, 30), [(9, -4.4), (13.5, -5), (3, -3.6)]), ('sant', -28, y, -13, 34.4, (-1, 30), [(-22, 9), (-17, 2), (-20, 17)]), ('sand', -13, y, 17, 34.4, (-1, 30), [(-10, 5), (-6, 14), (6, 17)])]
EYES = {'tn-xua': rooms() + [('hienbac', -26, tn.R1['z'], 10, tn.R1['z'] + 1.9, (0, 3.4), [(-8, tn.R1['z'] + .8), (-19, tn.R1['z'] + .8), (4, tn.R1['z'] + .8)]), ('hiennam', -36, tn.R2['z'] - 1.9, 7.2, tn.R2['z'], (0, 3.4), [(-14, tn.R2['z'] - .8), (-26, tn.R2['z'] - .8), (1, tn.R2['z'] - .8)])] + grounds(-8.6),
 'tn-nay': [('hienbac', -42.9, -8.6, 14.4, -6.5, (0, 3.6), [(-22, -7.7), (2, -7.7), (-34, -7.7)]), ('hiennam', -36.8, 25.2, -7.4, 27.3, (0, 3.6), [(-22, 26.3), (-12, 26.3), (-31, 26.3)])] + grounds(-6.5)}
def look(d, dn): f = np.array([d[0], dn, d[1]], float); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return np.stack([r, np.cross(f, r), f])
def boxof(q):
    """where one of them lies, as the page reads it (engine/glow.js: holds): a box square to the region, and by how much it is turned about its own middle"""
    n, x0, z0, x1, z1, (y0, y1), _ = q; x, z = tn_town.reg((x0 + x1) / 2, (z0 + z1) / 2); a, b = (x1 - x0) / 2, (z1 - z0) / 2; return [round(float(w), 2) for w in (x - a, G + y0, z - b, x + a, G + y1, z + b, tn.PLACE[2])]
def eyes(sc, g, name):
    """how far an eye opens in each of them, looking the region's four ways: by the middling light of what it sees, never so far that what lies in the sun goes white"""
    o, box = {}, {}; most = {25.3: 4.5, 36.5: 4.5, 60.: 3.4}[g]
    for q in EYES[name]:
        n, x0, z0, x1, z1, (y0, y1), spots = q; v4 = []
        for h in (0, 90, 180, 270):                             # (the region's headings: the school's axes are turned)
            t = math.radians(h + tn.PLACE[2]); L = []
            for ex, ez in spots:
                im, _, _, dep = sc.image(np.array([ex, 1.62, ez]), look((math.sin(t), -math.cos(t)), -.06), 60, 96, 64, None, 40, 5); l = np.maximum((im * g) @ [.3, .59, .11], 1e-5); d = np.asarray(dep)
                if (d < .35).mean() < .25: L.append(l[d < 200])   # (not one that stands in a post)
            v = np.sort(np.concatenate(L)) if sum(len(l) for l in L) else np.array([.1]); vv = np.exp(np.log(v).mean() * .7 + np.log(np.percentile(v, 80)) * .3); a1 = (.17 / vv) ** .78; a2 = (1.0 if n in OPEN else 1.15) * .82 / np.percentile(v, 92 if n in OPEN else 94); v4.append(float(np.clip((a1 ** -3 + a2 ** -3) ** (-1 / 3), .012, most)))
        if name == 'tn-xua' and n[:4] == 'hien' and g < 50: v4 = [math.sqrt(e * .15) for e in v4]      # (in a gallery by day his eye keeps half of the yard's brightness, or the yard beside him goes white)
        if n in OPEN: m = float(np.exp(np.mean(np.log(v4)))); v4 = [min(max(e, m / 1.5), m * 1.5) for e in v4]
        o[n] = [round(e, 3) for e in v4]; box[n] = boxof(q)
    return dict(eye=o, box=box)
def done(f, lm=10): k = Kit(lm=lm); f(k); return k.done()
def rebox(name, h):
    """the rooms' outlines alone written anew into a light that is there already (--boxes)"""
    import gzip, struct, json; f = f'{OUT}/{name}-{h}.glow'; b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; j = json.loads(b[8:8 + n]); old = j['eye']; j['eye'] = {q[0]: old.get(q[0], old.get(q[0] + '.0.0')) for q in EYES[name]}; j['box'] = {q[0]: boxof(q) for q in EYES[name]}
    t = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode(); t += b' ' * (-(8 + len(t)) % 8); open(f, 'wb').write(gzip.compress(b[:4] + struct.pack('<I', len(t)) + t + b[8 + n:], 9, mtime=0)); print(f, len(j['box']), 'boxes')
def lift(m, V):
    """no leaf is black: one hid among the others has a third of the light the middling one has"""
    c = np.zeros(len(m['P']), int); c[m['T'].ravel()] = np.repeat(m['M'], 3); V = V.copy()
    for k, n in enumerate(m['mats']):
        if n in ('mass', 'blade'): i = c == k; V[i] = np.maximum(V[i], np.median(V[i], 0) * .34)
    return V
def calm(pl, im, n=2.2):
    """the colour of the light is evened out over a hand's breadth, its strength left as it is: the page tells sun from sky by its colour (engine/ground.js: dappled), and grain in it would come out as rust and rose"""
    k = (pl.tri >= 0).astype(np.float32); L = np.maximum(im @ np.array([.3, .59, .11], im.dtype), 1e-6); b = lambda q: cv2.GaussianBlur(q, (0, 0), n); w = np.maximum(b(k), 1e-4); m = b((L * k).astype(np.float32)); o = np.stack([b((im[..., i] * k).astype(np.float32)) / np.maximum(m, 1e-9) for i in range(3)], -1); return np.where((w > .02)[..., None], o * L[..., None], im)
def main():
    F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; names, hs, spp = A[0].split(','), A[1].split(','), int(A[2]); sec = int(A[3]) if len(A) > 3 else 0; os.makedirs(OUT, exist_ok=True); light.NORTH = 27.3 - tn.PLACE[2]
    if '--boxes' in F: [rebox(n, h) for n in names for h in hs]; return
    for n in names:
        t = time.time(); f, W, H, sc = SETS[n]; m = done(f); pl = Place(m, M, '/home/claude/tn/tex', W, H, sc, near=.0012); base = f'{OUT}/{n}'; pl.shapes(base + '.glow')
        if '--shapes' in F: continue
        late = n == 'tn-nay'; oth = [done(SETS[o][0]) for o in WITH[n]] + [done(lambda k: tn_crown.crowns(k, tn.TREES2 if late else tn.TREES)), done(lambda k: tn_town.town(k, 1. if late else .75))]
        for h in hs:
            q = light.hour(h, True); L = sum((lampsof(x, LAMP[h]) for x in (m, *oth)), []); g = GAIN[h]; pl.scene(q['sun'], q['sky'], L, (), 0, others=oth); im, V = pl.light(max(8, spp // 2) if sec else spp, 24, 6)
            if sec: im, V = pl.again(im, V, sec, max(40, sec // 2), 6)
            im = calm(pl, im); (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ground=0., ledges=(), strength=.45); V = lift(m, V); e = eyes(pl.sc, g, n) if n in EYES else None
            top = max(min(float(np.percentile(np.concatenate([(im * g)[pl.tri >= 0].max(1), (V * g)[~pl.on].max(1)]), 99.8)) * 1.3, 90. if h == 'chieu' else 46.), .5); pl.write(base, h, im * g, V * g, scale=top, lamps=SEEN[h], q=93, extra=e); print(n, h, round(time.time() - t), 's', {k: v for k, v in (e or {}).get('eye', {}).items() if '.' not in k or k.endswith('.0.0')}, flush=True)
if __name__ == '__main__': main()
