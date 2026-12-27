"""The power lines that cross a road up on its deck: a rule of the electric code, not of the map (which knows no height of a pole). A wire hangs CLEAR over the road under it; where the
poles of its kind (engine/world/tilework.js ARMS) are too low for that, the two that carry it are taller by what is missing: the fifth number of a pole's row (`pw`, dm) and the eighth and
ninth of a wire's (`pl`: at its first end, at its second). Reads the decks as the tiles have them (`f`). Runs after the bake, any number of times:
   python3 places/south-bay/data/wires.py places/south-bay/world"""
import glob, json, math, os, sys
T, CLEAR, SAG = 500, 8.5, 0.025                                                       # (28 ft over a road: General Order 95 of the state's Public Utilities Commission asks 25 of a high-voltage line)
LOW = {0: 23.0, 1: 17.5, 2: 7.6, 3: 8.6, 4: 8.2}                                      # how high the lowest wire of each kind of pole hangs at the pole (tilework.js ARMS)

def decks(tiles):
    """the decks' segments in cells of 20 m"""
    G = {}
    for t in tiles.values():
        for q in t.get('f', []):
            P = [(t['i'] * T + q[k] / 10, t['j'] * T + q[k + 1] / 10, q[k + 2] / 100) for k in range(6, len(q) - 3, 4)]
            for a, b in zip(P, P[1:]):
                l = math.hypot(b[0] - a[0], b[1] - a[1]); w = max(q[2], q[3]) / 10
                if l < 0.01 or max(a[2], b[2]) < 0.5: continue
                for i in range(int((min(a[0], b[0]) - w) // 20), int((max(a[0], b[0]) + w) // 20) + 1):
                    for j in range(int((min(a[1], b[1]) - w) // 20), int((max(a[1], b[1]) + w) // 20) + 1): G.setdefault((i, j), []).append((a, b, l, q[2] / 10, q[3] / 10))
    return G
def over(G, x, z):
    """how high the highest deck over (x, z) lies; 0: none"""
    h = 0.0
    for a, b, l, wl, wr in G.get((int(x // 20), int(z // 20)), []):
        ux, uz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; t = (x - a[0]) * ux + (z - a[1]) * uz; r = (z - a[1]) * ux - (x - a[0]) * uz
        if -0.5 <= t <= l + 0.5 and -wl - 0.5 <= r <= wr + 0.5: h = max(h, a[2] + (b[2] - a[2]) * min(1, max(0, t / l)))
    return h
def missing(G, x0, z0, x1, z1, k0, k1):
    """by how much both ends of a span must rise"""
    L = math.hypot(x1 - x0, z1 - z0); need = 0.0
    if L < 1: return 0.0
    for k in range(int(L // 2) + 2):
        f = min(1.0, 2 * k / L); h = over(G, x0 + (x1 - x0) * f, z0 + (z1 - z0) * f)
        if h > 0.5: need = max(need, h + CLEAR - (LOW.get(k0, 7.6) * (1 - f) + LOW.get(k1, 7.6) * f - max(0.3, SAG * L) * 4 * f * (1 - f)))
    return need

if __name__ == '__main__':
    world = sys.argv[1]; F = sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))); old = {f: open(f).read() for f in F}; tiles = {f: json.loads(s) for f, s in old.items()}
    G = decks(tiles); up = {}; key = lambda x, z: (round(x * 2), round(z * 2)); spans = 0
    for t in tiles.values():
        ox, oz = t['i'] * T, t['j'] * T
        for w in t.get('pl', []):
            a, b = (ox + w[1] / 10, oz + w[2] / 10), (ox + w[3] / 10, oz + w[4] / 10); n = missing(G, *a, *b, w[5], w[6])
            if n > 0: spans += 1; r = math.ceil(n * 2) * 5; up[key(*a)] = max(up.get(key(*a), 0), r); up[key(*b)] = max(up.get(key(*b), 0), r)
    near = lambda x, z: max([up.get((i, j), 0) for i in range(key(x, z)[0] - 1, key(x, z)[0] + 2) for j in range(key(x, z)[1] - 1, key(x, z)[1] + 2)])
    ix = json.load(open(os.path.join(world, 'index.json'))); size = {}; poles = 0
    for f, t in tiles.items():
        ox, oz = t['i'] * T, t['j'] * T
        for q in t.get('pw', []): q[4] = near(ox + q[1] / 10, oz + q[2] / 10); poles += q[4] > 0
        for w in t.get('pl', []): a, b = near(ox + w[1] / 10, oz + w[2] / 10), near(ox + w[3] / 10, oz + w[4] / 10); del w[7:]; w.extend([a, b] if a or b else [])
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[(t['i'], t['j'])] = len(body)      # (byte for byte as world.py writes it)
        if body != old[f]: open(f, 'w').write(body)
    for q in ix['tiles']: q[2] = size[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d wires hung too low over a deck; %d poles taller, by %.1f m at most' % (spans, poles, max(up.values(), default=0) / 10))
