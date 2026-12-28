"""The signs over the freeways that somebody saw (signs_seen.json), put into a world's tiles in place of the ones the map alone gave (paint.py `signs`):
rows of `fs` of kind 3 (over the road) and 4 (a board on a post), as engine/world/gantry.js reads them, each as high as the deck beside it lies (`f`: the way it faces, its edge within 6 m); and the lines across a
ramp's lanes (`bars` → `fb`: x, z, the road's height, cm, its heading, 0.1°, how long, how wide, cm); and the lights that stand along them (`lights` → `fl`: x, z, the road's height, cm, the way the arm reaches, degrees, the foot's height, cm). Runs after the bake, any number of times:
   python3 places/south-bay/data/signs.py places/south-bay/world"""
import glob, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))

def decks(tiles):
    G = {}
    for t in tiles:
        for q in t.get('f', []):
            P = [(t['i'] * T + q[k] / 10, t['j'] * T + q[k + 1] / 10, q[k + 2] / 100) for k in range(6, len(q) - 3, 4)]
            for a, b in zip(P, P[1:]):
                l = math.hypot(b[0] - a[0], b[1] - a[1])
                if l > 0.01:
                    for i in range(int((min(a[0], b[0]) - 30) // 30), int((max(a[0], b[0]) + 30) // 30) + 1):
                        for j in range(int((min(a[1], b[1]) - 30) // 30), int((max(a[1], b[1]) + 30) // 30) + 1): G.setdefault((i, j), []).append((a, b, l, q[2] / 10, q[3] / 10, q[1] & 1))
    return G
def road(G, s):
    """the height of the road a sign stands by: of the decks that go its way (or, in a median, either way) the one whose edge is nearest; no deck within 6 m: the ground"""
    x, z = s['at']; a = math.radians(s['heading']); best = (6.0, 0.0)
    for A, B, l, wl, wr, _ in G.get((int(x // 30), int(z // 30)), []):
        ux, uz = (B[0] - A[0]) / l, (B[1] - A[1]) / l; t = (x - A[0]) * ux + (z - A[1]) * uz; r = (z - A[1]) * ux - (x - A[0]) * uz
        if ux * math.cos(a) + uz * math.sin(a) < 0.8 or not -1.0 <= t <= l + 1.0: continue
        d = max(0.0, -wl - r, r - wr)
        if d < best[0]: best = (d, A[2] + (B[2] - A[2]) * min(1.0, max(0.0, t / l)))
    return best[1]

def light(G, s):
    """a light where it was seen, no nearer than 0.7 m to the edge of any deck of the world at its road's height, its arm out over the road it stands by → (x, z, the road's height, the arm's way, its foot's height)"""
    x, z = s['at']
    for _ in range(40):
        best = None; inside = None
        for gx in (-1, 0, 1):
            for gz in (-1, 0, 1):
                for A, B, l, wl, wr, br in G.get((int(x // 30) + gx, int(z // 30) + gz), []):
                    ux, uz = (B[0] - A[0]) / l, (B[1] - A[1]) / l; t = (x - A[0]) * ux + (z - A[1]) * uz; r = (z - A[1]) * ux - (x - A[0]) * uz
                    if not -0.5 <= t <= l + 0.5: continue
                    h = A[2] + (B[2] - A[2]) * min(1.0, max(0.0, t / l)); d = max(-wl - r, r - wr); side = 1 if r > (wr - wl) / 2 else -1
                    if best is None or abs(d) < abs(best[0]): best = (d, h, ux, uz, side, br)
                    if d < 0.7 and (inside is None or d < inside[0]): inside = (d, h, ux, uz, side, br)
        if best is None: return x, z, 0.0, s.get('arm', 0.0), 0.0
        if inside is None: break
        d, h, ux, uz, side, br = inside; x += -uz * side * 0.35; z += ux * side * 0.35
    d, h, ux, uz, side, br = best; a = math.degrees(math.atan2(-ux * side, uz * side)); return x, z, h, a, (h - 1.3 if br else 0.0)

def row(s, i, j, h):
    keys = ('side', 'arm', 'arch', 'truss', 'tee', 'bare', 'rust', 'posts', 'under', 'foot', 'h', 'w', 'ground', 'off', 'deep', 'dia', 'p')
    return [4 if s.get('board') else 3, round((s['at'][0] - i * T) * 100), round((s['at'][1] - j * T) * 100), round(h * 100), round(s['heading'] * 10), 0, {k: s[k] for k in keys if k in s}]

if __name__ == '__main__':
    world = sys.argv[1]; D = json.load(open(os.path.join(HERE, 'signs_seen.json'))); S, B = D['signs'], D.get('bars', []); size = {}; put = gone = 0
    ix = json.load(open(os.path.join(world, 'index.json'))); G = decks([json.load(open(f)) for f in glob.glob(os.path.join(world, 'tiles', '*.json'))])
    lamps = [light(G, q) for q in D.get('lights', [])]
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        old = open(f).read(); t = json.loads(old); i, j = t['i'], t['j']; was = t.get('fs', []); keep = [q for q in was if q[0] < 3]
        for s in S:
            if 'instead' not in s: continue
            n = len(keep); keep = [q for q in keep if q[0] != 1 or math.hypot(i * T + q[1] / 100 - s['instead'][0], j * T + q[2] / 100 - s['instead'][1]) > 3.0]; gone += n - len(keep)
        new = [row(s, i, j, road(G, s)) for s in S if (math.floor(s['at'][0] / T), math.floor(s['at'][1] / T)) == (i, j)]; put += len(new)
        fl = [[round((x - i * T) * 100), round((z - j * T) * 100), round(h * 100), round(a), round(y * 100)] for x, z, h, a, y in lamps if (math.floor(x / T), math.floor(z / T)) == (i, j)]
        t.pop('fs', None); t.pop('fl', None); t.pop('fb', None); fb = [[round((b['at'][0] - i * T) * 100), round((b['at'][1] - j * T) * 100), round(road(G, b) * 100), round(b['heading'] * 10), round(b['long'] * 100), round(b['wide'] * 100)] for b in B if (math.floor(b['at'][0] / T), math.floor(b['at'][1] / T)) == (i, j)]
        if fb: t['fb'] = fb
        if fl: t['fl'] = fl
        if keep + new: t['fs'] = keep + new
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[(i, j)] = len(body)      # (byte for byte as world.py writes it)
        if body != old: open(f, 'w').write(body)
    for q in ix['tiles']: q[2] = size[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d signs seen, %d put; %d of the map\'s own taken away; %d lights' % (len(S), put, gone, len(lamps)))
