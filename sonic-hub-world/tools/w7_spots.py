"""Round 7 survey: the spots of the two routes — onto / off a freeway or a ramp, ramps parting / joining, and signalled
junctions where the route turns — matched against the map's ways.
python3 tools/w7_spots.py <osm.pickle> <world dir> <out dir>  → spots.json, spots-sheet.json (pictures from above)"""
import sys, json, math, pickle, os
LAT0, LON0 = 33.92290, -118.39500
ROUTES = ['esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c']
DRIVE = {'motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary', 'primary_link', 'secondary', 'secondary_link',
         'tertiary', 'tertiary_link', 'residential', 'unclassified', 'service', 'living_street'}
FWY = {'motorway', 'trunk'}; LINK = {'motorway_link', 'trunk_link'}

def lat(z): return LAT0 - z / 110574.0
def lon(x): return x / 92371.6 + LON0

def route_pts(r):
    p = r['pts']; return [(p[i] / 1000.0, p[i + 1] / 1000.0) for i in range(0, len(p), 2)]   # every 0.5 m

class Grid:
    def __init__(s, nodes, ways, cell=50.0):
        s.c = cell; s.g = {}; s.nodes = nodes; s.ways = ways
        for wid, (nd, t) in ways.items():
            if t.get('highway') not in DRIVE: continue
            for a, b in zip(nd, nd[1:]):
                if a not in nodes or b not in nodes: continue
                (x0, z0), (x1, z1) = nodes[a], nodes[b]
                for i in range(int(min(x0, x1) // cell), int(max(x0, x1) // cell) + 1):
                    for j in range(int(min(z0, z1) // cell), int(max(z0, z1) // cell) + 1):
                        s.g.setdefault((i, j), []).append((wid, a, b))
    def near(s, x, z, hd, ok=None):
        best = None
        for (wid, a, b) in s.g.get((int(x // s.c), int(z // s.c)), []):
            if ok and s.ways[wid][1].get('highway') not in ok: continue
            (x0, z0), (x1, z1) = s.nodes[a], s.nodes[b]
            dx, dz = x1 - x0, z1 - z0; L2 = dx * dx + dz * dz or 1e-9
            t = max(0, min(1, ((x - x0) * dx + (z - z0) * dz) / L2)); px, pz = x0 + t * dx, z0 + t * dz
            d = math.hypot(x - px, z - pz); L = math.sqrt(L2)
            cosang = abs((dx * hd[0] + dz * hd[1]) / L)
            score = d + 25 * (1 - cosang)
            if best is None or score < best[0]: best = (score, wid, d, (a, b))
        return best

def klass(names, s):
    # the route's own name for the stretch says freeway / ramp / street: match only ways of that class
    nm = ''
    for a, n in names:
        if a <= s + 1e-6: nm = n
    if nm.startswith('I-') or 'Freeway' in nm: return FWY
    if nm.startswith('Nhánh') or nm.startswith('Lối ra'): return LINK
    return DRIVE - FWY - LINK

def match(grid, P, names):
    seq = []
    for i in range(0, len(P) - 4, 4):             # every 2 m
        x, z = P[i]; x2, z2 = P[i + 4]; L = math.hypot(x2 - x, z2 - z) or 1e-9
        b = grid.near(x, z, ((x2 - x) / L, (z2 - z) / L), klass(names, i * 0.5))
        seq.append((i * 0.5, b[1] if b and b[2] < 12 else None))
    # smooth: a way must hold 3 samples running
    out = []
    for s, w in seq:
        if out and out[-1][1] == w: continue
        out.append([s, w])
    runs = []
    for k, (s, w) in enumerate(out):
        e = out[k + 1][0] if k + 1 < len(out) else len(P) * 0.5
        if w is None or e - s < 6: continue
        if runs and runs[-1][1] == w: runs[-1][2] = e; continue
        runs.append([s, w, e])
    return runs

def main():
    nodes, ntags, ways, rels = pickle.load(open(sys.argv[1], 'rb'))
    wd, od = sys.argv[2], sys.argv[3]
    grid = Grid(nodes, ways)
    users = {}
    for wid, (nd, t) in ways.items():
        if t.get('highway') in DRIVE:
            for n in nd: users.setdefault(n, []).append(wid)
    spots, seen, waylog = [], {}, {}
    def add(what, rid, s, P, extra):
        x, z = P[min(len(P) - 1, int(s * 2))]
        key = (round(x / 15), round(z / 15), what)
        if key in seen: seen[key]['routes'].append(rid); return
        sp = {'id': '', 'what': what, 'route': rid, 's': round(s, 1), 'x': round(x, 1), 'z': round(z, 1),
              'lat': round(lat(z), 6), 'lon': round(lon(x), 6), 'routes': [rid]}
        sp.update(extra); seen[key] = sp; spots.append(sp)
    for rid in ROUTES:
        r = json.load(open(os.path.join(wd, 'routes', rid + '.json'))); P = route_pts(r)
        runs = match(grid, P, r['names']); waylog[rid] = [[round(a, 1), w, round(e, 1), ways[w][1].get('highway'), ways[w][1].get('name') or ways[w][1].get('ref') or ''] for a, w, e in runs]
        for (s0, w0, e0), (s1, w1, e1) in zip(runs, runs[1:]):
            h0, h1 = ways[w0][1].get('highway'), ways[w1][1].get('highway')
            n0, n1 = ways[w0][0], ways[w1][0]
            shared = [n for n in n1 if n in set(n0)]
            node = shared[0] if shared else None
            s = (e0 + s1) / 2
            if node is not None: s = min(range(len(P)), key=lambda i: (P[i][0] - nodes[node][0]) ** 2 + (P[i][1] - nodes[node][1]) ** 2 if abs(i * 0.5 - s) < 80 else 1e18) * 0.5
            others = [u for u in users.get(node, []) if u not in (w0, w1)] if node else []
            oth_h = [ways[u][1].get('highway') for u in others]
            ex = {'from_way': w0, 'from_hw': h0, 'to_way': w1, 'to_hw': h1, 'node': node,
                  'others': [[u, ways[u][1].get('highway'), ways[u][1].get('name') or ways[u][1].get('ref') or ''] for u in others]}
            if h0 not in FWY | LINK and h1 in LINK: add('onto ramp', rid, s, P, ex)
            elif h0 in LINK and h1 in FWY: add('ramp joins freeway', rid, s, P, ex)
            elif h0 in FWY and h1 in LINK: add('off freeway onto ramp', rid, s, P, ex)
            elif h0 in LINK and h1 not in FWY | LINK: add('off ramp onto street', rid, s, P, ex)
            elif h0 in LINK and h1 in LINK and any(h in LINK | FWY for h in oth_h):
                # parting: the other link begins at this node (the node is its first); joining: it ends here
                part = any(ways[u][0][0] == node for u in others if ways[u][1].get('highway') in LINK | FWY)
                add('ramps part' if part else 'ramps join', rid, s, P, ex)
            elif h0 in FWY and h1 in FWY and any(h in LINK for h in oth_h):
                out_ = any(ways[u][0][0] == node for u in others if ways[u][1].get('highway') in LINK)
                add('freeway: an exit ramp leaves (route stays)' if out_ else 'freeway: an entrance ramp joins (route stays)', rid, s, P, ex)
        # signalled junctions where it turns: a signal (ctl kind 0) within 40 m of a turn's middle
        for (a, b, d, m) in r['turns']:
            sig = [c for c in r['ctl'] if c[1] == 0 and abs(c[0] - m) < 40]
            if sig: add('signalled turn ' + ('left' if d < 0 else 'right'), rid, m, P, {'signal_s': sig[0][0], 'signal_node': sig[0][2]})
    # a 'route stays' spot within 40 m of the route's own leaving / joining is that same terminal (the map's gore node)
    keep = []
    for p in spots:
        if 'route stays' in p['what']:
            twin = [q for q in spots if q is not p and q['route'] in p['routes'] and 'route stays' not in q['what']
                    and math.hypot(q['x'] - p['x'], q['z'] - p['z']) < 40 and ('freeway' in q['what'])]
            if twin:
                q = twin[0]; q['gore_node'] = p['node']; q['x'], q['z'], q['s'] = p['x'], p['z'], p['s']
                q['lat'], q['lon'] = p['lat'], p['lon']; continue
        keep.append(p)
    spots = keep
    spots.sort(key=lambda p: (ROUTES.index(p['route']), p['s']))
    for k, p in enumerate(spots): p['id'] = 'S%02d' % (k + 1)
    json.dump(spots, open(os.path.join(od, 'spots.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(waylog, open(os.path.join(od, 'route-ways.json'), 'w'), ensure_ascii=False)
    # pictures: 512x512 square, fov 50 vertical → across = 2 h tan 25°
    sheet = []
    for p in spots:
        for w in (250, 70):
            sheet.append({'name': '%s-%d' % (p['id'], w), 'route': p['route'], 's': p['s'], 'x': p['x'], 'z': p['z'],
                          'h': round(w / (2 * math.tan(math.radians(25))), 1)})
    json.dump(sheet, open(os.path.join(od, 'spots-sheet.json'), 'w'), indent=0)
    for p in spots: print(p['id'], p['what'], p['route'], p['s'], p['x'], p['z'], [o[1] for o in p.get('others', [])], len(p['routes']))

main()
