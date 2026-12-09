#!/usr/bin/env python3
"""The streets' bench (round 7, worker `oneway`; notes/w7-oneway.md): ONE stretch of street — a divided pair's
beginning or end, a one-way roadway through a crossing with a turn pocket, a corner — built and driven without a
whole bake. (After xsec's bench for freeway terminals, data/bench.py of ai/w7-xsec.)

usage: python3 obench.py <out dir> <spots> [--fresh]
       spots: `name@x,z` joined by `;`, or a JSON file [{name, x, z}]

For each spot: world.py's own build() over a box of BOX m about it (the heights as the WHOLE map's height system gives
them — solved once and kept in CACHE, keyed by the heights' files); the tiles written as the bake writes them; then:
  (a) the streets' audits within R m of the spot: the stretch rule's (streets.stretch_audit: kerb steps, lanes' widths,
      lanes off their paving) and the painted lines' (lines7.audit on these tiles: loose end, jump, off paving, on
      raised, crossing) — the same code the bake runs, counted in the same circle of the last whole bake's tiles
      (`whole`) so that the two can be compared;
  (b) every route of the last bake (../world/routes, and REFX: lines of routes the bake holds) that passes within NEAR
      m of the spot, made again here as a short route (LEAD m before, AFTER m past it, between the map's nodes on its
      own ways) with route(), and in its zone (ZONE m either side along it): the bake's wheel audit (decks.wheels: a
      wheel on a kerb, a corner, a median, a walk), the line on the pavement (route()'s `outside`), and the drive with
      the page's own drive.js (tools/street-bench-feel.mjs) against tools/route-feel.json's limits;
  (c) pictures from above, north up: <name>.png (70 m across) and <name>-wide.png (240 m): paving dark, raised strips
      light, the painted lines in their colours, the map's lines of the streets (thin dashes), the routes' paths
      (blue), the stretch audit's hits (red x), the lines' hits (magenta).
Out: <out>/<name>.json, pictures, <out>/summary.json. One process a spot (build() keeps lists at module level)."""
import sys, os, json, math, time, glob, pickle, hashlib, subprocess, collections, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OSM = sorted(glob.glob('/home/claude/sonic-hub/sonic-hub-world/places/south-bay/data/osm/*.osm*'))
CACHE = os.environ.get('BENCH_CACHE', '/home/claude/esa/w7/oneway/cache')
REF = os.environ.get('BENCH_REF', os.path.join(HERE, '..', 'world'))                 # the last bake: its routes, its tiles
REFX = os.environ.get('BENCH_REFX', '/home/claude/esa/w7/oneway/refx')               # lines of routes the last bake holds (from an earlier bake that offered them)
BOX, R, LEAD, AFTER, ZONE, NEAR = 450.0, 150.0, 520.0, 420.0, 200.0, 14.0           # m
LINE_KINDS = ('loose end', 'jump', 'off paving', 'on raised', 'crossing')


def load_world():
    import world as WD
    os.makedirs(CACHE, exist_ok=True); f = os.path.join(CACHE, 'W.pkl')
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    W = WD.World(OSM); pickle.dump(W, open(f, 'wb')); return W


def rule_key():
    h = hashlib.md5()
    for n in ('heights.py', 'heights_sys.py'): h.update(open(os.path.join(HERE, n), 'rb').read())
    return h.hexdigest()[:10]


class _Stop(Exception): pass


def heights(W, fresh=False):
    """the whole map's heights (HT.solve over every road), cached; → a stand-in for HT.solve that hands them out"""
    import world as WD, heights as HT
    f = os.path.join(CACHE, 'heights-%s.pkl' % rule_key())
    if fresh or not os.path.exists(f):
        real = HT.solve; got = {}
        def cap(roads, rails=()):
            got['out'] = real(roads, rails); got['FEET'] = dict(HT.FEET); got['RAILS'] = dict(getattr(HT, 'RAILS', {})); raise _Stop()
        HT.solve = cap
        try: WD.build(W, (-1000.0, 5000.0, -2000.0, 10500.0))
        except _Stop: pass
        HT.solve = real; pickle.dump(got, open(f, 'wb'))
    got = pickle.load(open(f, 'rb'))
    def fake(roads, rails=()):
        HT.FEET.clear(); HT.FEET.update(got['FEET'])
        if hasattr(HT, 'RAILS'): HT.RAILS.clear(); HT.RAILS.update(got['RAILS'])
        out, aud = got['out']; return dict(out), dict(aud)
    return fake


def ref_routes():
    out = {}
    files = [os.path.join(REF, 'routes', r['id'] + '.json') for r in json.load(open(os.path.join(REF, 'routes.json')))] + sorted(glob.glob(os.path.join(REFX, '*.json')))
    for fn in files:
        q = json.load(open(fn)); P = q['pts']
        out[q['id']] = [(P[2 * k] / 1000.0, P[2 * k + 1] / 1000.0) for k in range(len(P) // 2)]
    return out


def through(spot, R_):
    """the routes of the last bake past a spot: [(route id, index of the nearest point)] — one route a path"""
    seen, out = set(), []
    for rid, P in sorted(R_.items()):
        best = min(range(len(P)), key=lambda k: (P[k][0] - spot[0]) ** 2 + (P[k][1] - spot[1]) ** 2)
        if math.hypot(P[best][0] - spot[0], P[best][1] - spot[1]) > NEAR: continue
        a, b = max(0, best - int(2 * 300)), min(len(P) - 1, best + int(2 * 250))
        key = (round(P[a][0] / 4), round(P[a][1] / 4), round(P[b][0] / 4), round(P[b][1] / 4))
        if key in seen: continue
        seen.add(key); out.append((rid, best))
    return out


def aligned(roads, pt, hd):
    out = {}
    for r in roads:
        P = r['p']
        for k in range(len(P) - 1):
            (ax, az), (bx, bz) = P[k], P[k + 1]; dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz) or 1e-9
            if r['oneway'] and (dx * hd[0] + dz * hd[1]) / L < 0.8: continue
            t = max(0.0, min(1.0, ((pt[0] - ax) * dx + (pt[1] - az) * dz) / L ** 2)); d = math.hypot(ax + dx * t - pt[0], az + dz * t - pt[1])
            if d < 30.0 and d < out.get(r['id'], (1e9,))[0]: out[r['id']] = (d, r)
    return sorted(out.values(), key=lambda q: q[0])


def snap_node(W, roads, P, i, hd, dirn, service=None):
    """a node of the map on the route's own way near P[i] (moved along the route towards the zone until one road alone runs its way there)"""
    for step in range(0, 400, 10):
        for j in ((i + dirn * step, i - dirn * step) if step else (i,)):
            if not 0 <= j < len(P): continue
            c = aligned(roads, P[j], hd(j))
            if c and c[0][0] <= 14.0 and (len(c) == 1 or c[1][0] > 24.0):
                r = c[0][1]; return min(r['nd'], key=lambda n: math.hypot(W.xz[n][0] - P[j][0], W.xz[n][1] - P[j][1]))
    c = aligned(roads, P[i], hd(i))
    if c and c[0][0] <= 14.0: r = c[0][1]; return min(r['nd'], key=lambda n: math.hypot(W.xz[n][0] - P[i][0], W.xz[n][1] - P[i][1]))
    ns = [n for q in roads + (service or []) for n in q['nd'] if n in W.xz]
    return min(ns, key=lambda n: math.hypot(W.xz[n][0] - P[i][0], W.xz[n][1] - P[i][1])) if ns else None


def write_tiles(tiles, wd):
    os.makedirs(os.path.join(wd, 'tiles'), exist_ok=True)
    for f in glob.glob(os.path.join(wd, 'tiles', '*.json')): os.remove(f)
    for (i, j), t in sorted(tiles.items()):
        with open(os.path.join(wd, 'tiles', f'{i}_{j}.json'), 'w') as f: f.write(json.dumps(dict(v=1, i=i, j=j, **{k: t[k] for k in sorted(t)}), separators=(',', ':')))


def near_tiles(wd_from, spot, wd_to, m):
    """the last bake's tiles round a spot, copied into wd_to/tiles (for lines7 on the whole bake's own tiles)"""
    os.makedirs(os.path.join(wd_to, 'tiles'), exist_ok=True)
    for f in glob.glob(os.path.join(wd_to, 'tiles', '*.json')): os.remove(f)
    for f in glob.glob(os.path.join(wd_from, 'tiles', '*.json')):
        i, j = map(int, os.path.basename(f)[:-5].split('_'))
        if i * 500 - m <= spot[0] <= (i + 1) * 500 + m and j * 500 - m <= spot[1] <= (j + 1) * 500 + m:
            open(os.path.join(wd_to, 'tiles', os.path.basename(f)), 'w').write(open(f).read())


def within(q, spot, r): return math.hypot(q[0] - spot[0], q[1] - spot[1]) <= r


def one(W, name, spot, out):
    import world as WD, heights as HT, decks as DK, lines7, streets as ST
    t0 = time.time(); HT.solve = heights(W)
    x0, z0 = spot; B = (x0 - BOX, x0 + BOX, z0 - BOX, z0 + BOX)
    tiles, roads, service, counts, S, place = WD.build(W, B)
    WD.ground_with_cuts(tiles, roads); tb = time.time() - t0
    wd = os.path.join(out, name + '-tiles'); write_tiles({k: v for k, v in tiles.items() if k[0] * 500 - R <= x0 <= (k[0] + 1) * 500 + R and k[1] * 500 - R <= z0 <= (k[1] + 1) * 500 + R}, wd)
    hits = dict(WD.STREET_HITS); hits.update(lines7.audit(wd))
    res = dict(name=name, spot=list(spot), built_s=round(tb, 1), audit={}, routes=[])
    for k, v in sorted(hits.items()):
        if 'under a deck' in k: continue
        inn = [q for q in v if within(q, spot, R)]
        res['audit'][k] = dict(n=len(inn), at=[[round(q[0], 1), round(q[1], 1)] for q in inn][:30])
    wref = os.path.join(CACHE, 'whole-' + name); near_tiles(os.path.join(REF), spot, wref, R)
    wh = lines7.audit(wref); res['whole'] = {k: sum(1 for q in wh[k] if within(q, spot, R)) for k in LINE_KINDS}
    walls = WD.parapets(tiles); down = DK.Down(tiles, ground=True)
    Rr = ref_routes(); made, zones = [], []
    for rid, i in through(spot, Rr):
        P = Rr[rid]; ia, ib = max(0, i - int(2 * LEAD)), min(len(P) - 1, i + int(2 * AFTER))
        hd = lambda j: (lambda a, b: ((b[0] - a[0]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1), (b[1] - a[1]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1)))(P[max(0, j - 4)], P[min(len(P) - 1, j + 4)])
        na, nb = snap_node(W, roads, P, ia, hd, 1, service), snap_node(W, roads, P, ib, hd, -1, service)
        row = dict(ref=rid, at=[round(P[i][0], 1), round(P[i][1], 1)], faults=[])
        if na is None or nb is None or na == nb: row['faults'].append('bench: no node of the map at the route\'s ends here'); res['routes'].append(row); continue
        spec = dict(id='%s@%s' % (rid, name), name='', a=W.xz[na], b=W.xz[nb], **{'from': '', 'to': ''})
        try: r = WD.route(W, roads, service, S, spec)
        except (SystemExit, AssertionError, KeyError, IndexError, ValueError) as e: row['faults'].append('bench: the route could not be made here: %s' % (e,)); res['routes'].append(row); continue
        Q = [(r['pts'][2 * j] / 1000.0, r['pts'][2 * j + 1] / 1000.0) for j in range(len(r['pts']) // 2)]
        j = min(range(len(Q)), key=lambda j: (Q[j][0] - x0) ** 2 + (Q[j][1] - z0) ** 2); s_n = j * 0.5
        lo, hi = max(0.0, s_n - ZONE), s_n + ZONE; row.update(s_spot=s_n, zone=[lo, hi], length=r['length'])
        dev = 0.0
        for jj in range(int(lo * 2), min(len(Q), int(hi * 2)), 4):
            dev = max(dev, min(math.hypot(Q[jj][0] - p[0], Q[jj][1] - p[1]) for p in P[max(0, i - 900):i + 900]))
        row['off_whole'] = round(dev, 2)
        if dev > 12.0: row['faults'].append('bench: the short route does not take the whole route\'s ways here (%.1f m off it)' % dev)
        _, kerbs, holes, _ = DK.wheels(r, down, skip=WD.on_site)
        kerbs = [q for q in kerbs if lo <= q[0] <= hi]; holes = [q for q in holes if lo <= q[0] <= hi]
        if holes: row['faults'].append('a wheel has no deck under it %d time(s) (at %s)' % (len(holes), ', '.join('%.1f m (%.1f, %.1f)' % (q[0] - s_n, q[3], q[4]) for q in holes[:3])))
        if kerbs: row['faults'].append('a wheel meets a %s %d time(s) (at %s)' % (kerbs[0][6][0], len(kerbs), ', '.join('%.1f m (%.1f, %.1f) %.2f m up' % (q[0] - s_n, q[3], q[4], q[5]) for q in kerbs[:3])))
        if r['outside'][0] > 1.0 and lo <= r['outside'][1] <= hi: row['faults'].append('the line leaves the pavement by %.2f m (at %.0f m)' % (r['outside'][0], r['outside'][1] - s_n))
        made.append((row, r)); zones.append(dict(route=dict(r, id=row['ref']), s0=lo, s1=hi)); res['routes'].append(row)
    if zones:
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(zones, f, separators=(',', ':')); fn = f.name
        o = subprocess.run(['node', os.path.join(HERE, '..', '..', '..', 'tools', 'street-bench-feel.mjs'), fn], capture_output=True, text=True); os.remove(fn)
        if o.returncode: raise SystemExit('street-bench-feel failed: ' + o.stderr)
        for (row, r), fz in zip(made, json.loads(o.stdout)):
            row['feel'] = fz['m']; row['faults'] += fz['why']
    res['fail'] = any(r['faults'] for r in res['routes']); res['secs'] = round(time.time() - t0, 1)
    marks = [(k, q) for k, v in hits.items() if 'under a deck' not in k for q in v if within(q, spot, 130)]
    for half, suf in ((35.0, ''), (120.0, '-wide')):
        picture(wd, roads, [r for _, r in made], spot, os.path.join(out, name + suf + '.png'), res, marks, half)
    json.dump(res, open(os.path.join(out, name + '.json'), 'w'), indent=1)
    return res


def picture(wd, roads, routes, spot, fn, res, marks, half):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    import lines7
    L, paving, raised = lines7.load(wd)
    x0, z0 = spot; fig, ax = plt.subplots(figsize=(8, 8), dpi=120); ax.set_facecolor((0.55, 0.62, 0.5))
    inb = lambda g: not (g.bounds[2] < x0 - half or g.bounds[0] > x0 + half or g.bounds[3] < z0 - half or g.bounds[1] > z0 + half)
    for g, c in [(g, (0.3, 0.3, 0.32)) for g in paving] + [(g, (0.82, 0.8, 0.74)) for g in raised]:
        if not inb(g): continue
        for gg in getattr(g, 'geoms', [g]):
            if gg.geom_type == 'Polygon': ax.add_patch(MP([(x, -z) for x, z in gg.exterior.coords], closed=True, fc=c, ec=(0.15, 0.15, 0.15, 0.5), lw=0.2))
    for ty, w, g in L:
        if not inb(g): continue
        xs, zs = g.xy; col = (1.0, 0.82, 0.1) if ty in (0, 4, 6) else 'white'
        ax.plot(list(xs), [-z for z in zs], color=col, lw=max(0.4, w / 100 * 72 * 8 / (2 * half) * 1.0), ls=(0, (2, 3)) if ty in (2, 5, 6) else '-', solid_capstyle='butt')
    for r in roads:
        if r['bridge'] or r['cls'].startswith('motorway'): continue
        if any(abs(x - x0) < half + 20 and abs(z - z0) < half + 20 for x, z in r['p']):
            ax.plot([p[0] for p in r['p']], [-p[1] for p in r['p']], color=(0.1, 0.9, 0.9, 0.5), lw=0.5, ls=(0, (4, 4)))
    for r in routes:
        P = r['pts']; ax.plot([P[2 * j] / 1000 for j in range(0, len(P) // 2, 2)], [-P[2 * j + 1] / 1000 for j in range(0, len(P) // 2, 2)], color=(0.2, 0.4, 1.0), lw=0.9)
    for k, q in marks:
        lineish = any(k == s for s in LINE_KINDS)
        ax.plot([q[0]], [-q[1]], marker='o' if lineish else 'x', mfc='none', color='magenta' if lineish else 'red', ms=7 if half < 50 else 4, mew=1.2)
    ax.set_xlim(x0 - half, x0 + half); ax.set_ylim(-z0 - half, -z0 + half); ax.set_aspect('equal')
    au = res['audit']; ks = au.get('kerb steps > 0.3 m between two ways of one street away from a crossing', {}).get('n', 0)
    ax.set_title('%s (%.0f, %.0f) %s · kerb steps %d · lines %s' % (res['name'], x0, z0, 'FAIL' if res['fail'] else 'pass', ks, '/'.join(str(au.get(k, {}).get('n', 0)) for k in LINE_KINDS)), fontsize=8)
    ax.set_xlabel('x east (m)'); ax.set_ylabel('-z = north (m)'); fig.tight_layout(); fig.savefig(fn); plt.close(fig)


def spots_of(arg):
    if os.path.exists(arg): return [(q['name'], (q['x'], q['z'])) for q in json.load(open(arg))]
    out = []
    for part in arg.split(';'):
        nm, xz = part.split('@'); x, z = map(float, xz.split(',')); out.append((nm, (x, z)))
    return out


def main():
    out, which = sys.argv[1], sys.argv[2]; fresh = '--fresh' in sys.argv
    os.makedirs(out, exist_ok=True); S = spots_of(which)
    if os.environ.get('BENCH_CHILD') == '1':
        W = load_world(); nm, sp = S[0]; r = one(W, nm, sp, out)
        print('%s (%.0f, %.0f): %s in %.0f s · kerb steps %d · lines %s (whole bake %s) · %s' % (nm, sp[0], sp[1], 'FAIL' if r['fail'] else 'pass', r['secs'],
              r['audit'].get('kerb steps > 0.3 m between two ways of one street away from a crossing', {}).get('n', 0),
              '/'.join(str(r['audit'].get(k, {}).get('n', 0)) for k in LINE_KINDS), '/'.join(str(r['whole'][k]) for k in LINE_KINDS),
              ' | '.join('%s: %s' % (q['ref'], '; '.join(q['faults']) or 'ok') for q in r['routes'])), flush=True)
        return
    if os.environ.get('BENCH_CHILD') == 'cache': W = load_world(); heights(W, fresh); return
    subprocess.run([sys.executable, os.path.abspath(__file__), out, which] + (['--fresh'] if fresh else []), env=dict(os.environ, BENCH_CHILD='cache'))
    allr = []
    for nm, sp in S:
        arg = '%s@%r,%r' % (nm, sp[0], sp[1])
        o = subprocess.run([sys.executable, os.path.abspath(__file__), out, arg], env=dict(os.environ, BENCH_CHILD='1'), capture_output=True, text=True)
        print(o.stdout.strip() or ('%s bench failed: %s' % (nm, o.stderr[-1500:])), flush=True)
        if os.path.exists(os.path.join(out, nm + '.json')): allr.append(json.load(open(os.path.join(out, nm + '.json'))))
    tot = collections.Counter(); totw = collections.Counter()
    for r in allr:
        for k, v in r['audit'].items(): tot[k] += v['n']
        for k, v in r['whole'].items(): totw[k] += v
    json.dump(dict(spots=len(S), fail=[r['name'] for r in allr if r['fail']], audit=dict(tot), whole=dict(totw), results=[dict(name=r['name'], spot=r['spot'], fail=r['fail'], audit={k: v['n'] for k, v in r['audit'].items()}, whole=r['whole'], routes=[(q['ref'], q['faults']) for q in r['routes']]) for r in allr]), open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print('summary: %d spots, %d FAIL: %s · audit %s · whole bake lines %s' % (len(allr), sum(1 for r in allr if r['fail']), [r['name'] for r in allr if r['fail']], dict(tot), dict(totw)))


if __name__ == '__main__': main()
