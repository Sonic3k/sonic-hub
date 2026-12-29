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

def lanes(tiles):
    """every piece of a deck with what is paved there, to the left and right of its line, at each of its points"""
    G = {}
    for t in tiles:
        for q in t.get('f', []):
            P = [(t['i'] * T + q[k] / 10, t['j'] * T + q[k + 1] / 10, q[k + 2] / 100, q[2] / 10 - (q[k + 3] >> 8 & 255) / 10, q[3] / 10 - (q[k + 3] >> 16 & 255) / 10, q[k + 3] >> 31 & 1) for k in range(6, len(q) - 3, 4)]
            for a, b in zip(P, P[1:]):
                for i in range(int((min(a[0], b[0]) - 20) // 30), int((max(a[0], b[0]) + 20) // 30) + 1):
                    for j in range(int((min(a[1], b[1]) - 20) // 30), int((max(a[1], b[1]) + 20) // 30) + 1): G.setdefault((i, j), []).append((a, b))
    return G
def clear(G, x, z, h):
    """a foot that would stand on a road's paving by less than 1.6 m → where it stands beside it: in the line of the barrier at its edge, or of the one in the middle of a paved median"""
    x0, z0 = x, z
    for _ in range(4):
        worst = None
        for a, b in G.get((int(x // 30), int(z // 30)), []):
            dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz)
            if l < 0.01: continue
            t = ((x - a[0]) * dx + (z - a[1]) * dz) / l; r = ((z - a[1]) * dx - (x - a[0]) * dz) / l; f = min(1.0, max(0.0, t / l))
            if not -0.5 <= t <= l + 0.5 or abs(a[2] + (b[2] - a[2]) * f - h) > 1.6: continue
            wl, wr = a[3] + (b[3] - a[3]) * f, a[4] + (b[4] - a[4]) * f; left = r + wl < wr - r; need = (r + wl if left else wr - r) + (0.0 if left and (a[5] or b[5]) else 0.25)
            if need > (0.12 if left and (a[5] or b[5]) else 0.01) and (worst is None or need > worst[0]): s = -1 if left else 1; worst = (need, -dz / l * s, dx / l * s)
        if worst is None: return x, z
        if worst[0] > 1.85: return x0, z0                                     # (further in than a slip of the measure: left, and seen by checks.mjs)
        x += worst[1] * worst[0]; z += worst[2] * worst[0]
    return x0, z0
def beside(G, s, h):
    """a sign whose feet stand clear of the paving; its panels hang where they hung"""
    a = math.radians(s['heading']); R = (-math.sin(a), math.cos(a)); side = s.get('side') or 1; x, z = s['at']; s = dict(s)
    if s.get('board'):
        feet = [(s.get('off') or 0) + k * s['w'] * 0.3 for k in (-1, 1)] if s.get('posts') == 2 else [0.0]; best = (0.0, 0.0)
        for o in feet:
            fx, fz = x + R[0] * o, z + R[1] * o; nx, nz = clear(G, fx, fz, h)
            if math.hypot(nx - fx, nz - fz) > math.hypot(*best): best = (nx - fx, nz - fz)
        s['at'] = [round(x + best[0], 2), round(z + best[1], 2)]; return s
    nx, nz = clear(G, x, z, h); d = (nx - x) * R[0] + (nz - z) * R[1]; s['at'] = [round(nx, 2), round(nz, 2)]
    if s.get('arm') and (s.get('arch') or s.get('truss') == 1):
        fx, fz = x - side * s['arm'] * R[0], z - side * s['arm'] * R[1]; mx, mz = clear(G, fx, fz, h); s['arm'] = round(s['arm'] - side * ((mx - fx) * R[0] + (mz - fz) * R[1]), 2)
    if s.get('arm'): s['arm'] = round(s['arm'] + side * d, 2)
    s['p'] = [[round(q[0] - d, 2)] + q[1:] for q in s['p']]; return s

def row(s, i, j, h):
    keys = ('side', 'arm', 'arch', 'truss', 'tee', 'bare', 'rust', 'posts', 'under', 'foot', 'h', 'w', 'ground', 'off', 'deep', 'dia', 'p')
    return [4 if s.get('board') else 3, round((s['at'][0] - i * T) * 100), round((s['at'][1] - j * T) * 100), round(h * 100), round(s['heading'] * 10), 0, {k: s[k] for k in keys if k in s}]

if __name__ == '__main__':
    world = sys.argv[1]; D = json.load(open(os.path.join(HERE, 'signs_seen.json'))); S, B = D['signs'], D.get('bars', []); size = {}; put = gone = 0
    ix = json.load(open(os.path.join(world, 'index.json'))); TT = [json.load(open(f)) for f in glob.glob(os.path.join(world, 'tiles', '*.json'))]; G = decks(TT); LN = lanes(TT); was_at = [s['at'] for s in S]; S = [beside(LN, s, road(G, s)) for s in S]
    lamps = [light(G, q) for q in D.get('lights', [])]
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        old = open(f).read(); t = json.loads(old); i, j = t['i'], t['j']; was = t.get('fs', []); keep = [q for q in was if q[0] < 3]
        for s in S:
            if 'instead' not in s: continue
            n = len(keep); keep = [q for q in keep if q[0] != 1 or math.hypot(i * T + q[1] / 100 - s['instead'][0], j * T + q[2] / 100 - s['instead'][1]) > 60.0 or abs((q[4] / 10 - s['heading'] + 180) % 360 - 180) > 30]; gone += n - len(keep)      # (the rule sets its sign by where the exit's lane begins: it moves when a ramp is drawn anew, by up to 51 m on 29/12/2026, and stood beside the seen one again)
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
    print('%d signs seen, %d put, %d of them moved off the paving; %d of the map\'s own taken away; %d lights' % (len(S), put, sum(s['at'] != a for s, a in zip(S, was_at)), gone, len(lamps)))
