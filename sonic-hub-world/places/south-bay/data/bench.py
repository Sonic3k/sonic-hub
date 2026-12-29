#!/usr/bin/env python3
"""The terminals' test bench (xsec, round 7; notes/w7-xsec.md): ONE freeway terminal — an entrance, an exit, two ramps
that join or part — built and driven without a whole bake.

usage: python3 bench.py <out dir> <which> [--fresh]
       which: a terminal's number in the last bake's index.json `terminals` (0…), several joined by commas, `x,z` of
       its node (`@2836.7,3314.7`), `routes` (every terminal a route of the last bake passes through) or `all`
       XSEC_ON=0 in the environment: the cross-section rule off (xsec.py ON), as a bake would take it; XSEC_AUX=0: no aux lane.

For each terminal: world.py's own build() over a box of BOX m about its node (the roads whose line comes within 80 m
of it, whole; the heights as the WHOLE map's height system gives them — solved once over every road and kept in
BENCH_CACHE, keyed by the rule's files and XSEC_ON, so a ramp cut by the box keeps its real heights); the open cuts
(ground_with_cuts); then every route of the last bake (../world/routes) that passes the node is made again here as a
short route with route() — from LEAD m before the node to AFTER m past it (the route's ends, where its line leaves and comes back to the map's
node, kept out of the zone), between the nodes of the map nearest to the
route's own line there (so it takes the same ways and the same lanes: on a freeway the car keeps the lane it joined
by and leaves by, as fwy_offsets lays it — and where the whole route kept another lane, that lane: world.LANE_HINT), and:
  (a) the bake's own audits of a route, on the zone (ZONE m either side of the node along the route): the six wheels
      on a deck and on no kerb or parapet (decks.wheels on decks.Down of these tiles), the path through no parapet
      (world.parapets, through_parapet), the line on the pavement (route()'s `outside`);
  (b) the drive with the page's own drive.js (tools/bench-feel.mjs: the car pulls away at the route's start and is at
      speed in the zone) against tools/route-feel.json's limits, measured in the zone;
  (c) a picture from above (north up): the decks' outlines (grey by height), the rails (red), the lanes' edges as
      drawn (thin), the routes' paths (blue), the node and the nose.
Verdict per terminal: FAIL where any route through it has a fault in the zone. Out: <out>/<k>.json, <k>.png and
<out>/summary.json. One process a terminal (build() keeps lists at module level)."""
import sys, os, json, math, time, glob, pickle, hashlib, subprocess, collections, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OSM = sorted(glob.glob(os.environ.get('BENCH_OSM') or os.path.join(HERE, 'osm', '*.osm*')))   # (the map's data, as world.py is given it)
CACHE = os.environ.get('BENCH_CACHE', '/tmp/xsec-bench')
REF = os.path.join(HERE, '..', 'world')                                            # the last bake: its terminals and its routes
BOX, LEAD, AFTER, ZONE, NEAR = 800.0, 620.0, 520.0, 250.0, 20.0                    # m
ON = os.environ.get('XSEC_ON', '1') == '1'                                   # (as xsec.ON: the rule off unless XSEC_ON=1)


def load_world():
    import world as WD
    os.makedirs(CACHE, exist_ok=True); f = os.path.join(CACHE, 'W.pkl')
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    W = WD.World(OSM); pickle.dump(W, open(f, 'wb')); return W


def rule_key():
    h = hashlib.md5()
    for n in ('xsec.py', 'freeway.json', 'heights.py', 'heights_sys.py'): h.update(open(os.path.join(HERE, n), 'rb').read())
    return h.hexdigest()[:10] + ('-on' if ON else '-off') + ('-aux%s-%s' % (os.environ.get('XSEC_HOLD', ''), os.environ.get('XSEC_SIGMA', '')) if ON and os.environ.get('XSEC_AUX', '1') == '1' else '') + ('-bell%s' % os.environ.get('XSEC_REFLECT', '') if os.environ.get('XSEC_BELL') == '1' else '-side%s' % os.environ.get('XSEC_SIDE', '')) + ('-j%s' % os.environ['XSEC_J'] if os.environ.get('XSEC_J') else '')


class _Stop(Exception): pass


def heights(W, fresh=False):
    """the whole map's heights (HT.solve over every road), cached; → a stand-in for HT.solve that hands them out"""
    import world as WD, heights as HT
    f = os.path.join(CACHE, 'heights-%s.pkl' % rule_key())
    if fresh or not os.path.exists(f):
        real = HT.solve; got = {}
        def cap(roads, rails=()):
            got['out'] = real(roads, rails); got['FEET'] = dict(HT.FEET); got['RAILS'] = dict(HT.RAILS); raise _Stop()
        HT.solve = cap
        try: WD.build(W, (-1000.0, 5000.0, -2000.0, 10500.0))
        except _Stop: pass
        HT.solve = real; pickle.dump(got, open(f, 'wb'))
    got = pickle.load(open(f, 'rb'))
    def fake(roads, rails=()):
        HT.FEET.clear(); HT.FEET.update(got['FEET']); HT.RAILS.clear(); HT.RAILS.update(got['RAILS'])
        out, aud = got['out']; return dict(out), dict(aud)
    return fake


def ref_routes():
    out = {}
    if os.environ.get('BENCH_REF_ROUTES'):                                          # (a whole bake's HELD_DUMP: every route it built, offered or held — the lanes a route keeps with the rule as baked)
        d = os.environ['BENCH_REF_ROUTES']; offered = {r['id'] for r in json.load(open(os.path.join(REF, 'routes.json')))}
        for f in sorted(os.listdir(d)):
            if f.endswith('.json') and f[:-5] in offered:
                q = json.load(open(os.path.join(d, f))); P = q['pts']; out[q['id']] = [(P[2 * k] / 1000.0, P[2 * k + 1] / 1000.0) for k in range(len(P) // 2)]
        return out
    for r in json.load(open(os.path.join(REF, 'routes.json'))):
        q = json.load(open(os.path.join(REF, 'routes', r['id'] + '.json')))
        P = q['pts']; out[r['id']] = [(P[2 * k] / 1000.0, P[2 * k + 1] / 1000.0) for k in range(len(P) // 2)]
    return out


def ref_file(rid):
    """the whole route's file the bench takes its speed from (bench-feel.mjs: the short route begins at the whole route's speed there)"""
    d = os.environ.get('BENCH_REF_ROUTES') or os.path.join(REF, 'routes'); f = os.path.join(d, rid + '.json')
    return f if os.path.exists(f) else None


def through(node, R):
    """the routes of the last bake through a node: {path key: (route id, index of the nearest point)} — one route a path"""
    seen, out = set(), []
    for rid, P in sorted(R.items()):
        best = min(range(len(P)), key=lambda k: (P[k][0] - node[0]) ** 2 + (P[k][1] - node[1]) ** 2)
        if math.hypot(P[best][0] - node[0], P[best][1] - node[1]) > NEAR: continue
        a, b = max(0, best - int(2 * 300)), min(len(P) - 1, best + int(2 * 250))
        key = (round(P[a][0] / 4), round(P[a][1] / 4), round(P[b][0] / 4), round(P[b][1] / 4))
        if key in seen: continue
        seen.add(key); out.append((rid, best))
    return out


def aligned(roads, pt, hd):
    """the roads running the route's way at pt, by their line's distance → [(d, road)]"""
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
    """a node of the map on the route's own way near P[i]: the point is moved along the route (dirn: towards the zone
    first) to where ONE road runs its way within 14 m of it and no other within 24 m; that road's node nearest it"""
    for step in range(0, 400, 10):
        for j in ((i + dirn * step, i - dirn * step) if step else (i,)):
            if not 0 <= j < len(P): continue
            c = aligned(roads, P[j], hd(j))
            if c and c[0][0] <= 14.0 and (len(c) == 1 or c[1][0] > 24.0):
                r = c[0][1]; return min(r['nd'], key=lambda n: math.hypot(W.xz[n][0] - P[j][0], W.xz[n][1] - P[j][1]))
    c = aligned(roads, P[i], hd(i))                                                   # (none alone — a route that begins or ends near: the nearest)
    if c and c[0][0] <= 14.0: r = c[0][1]; return min(r['nd'], key=lambda n: math.hypot(W.xz[n][0] - P[i][0], W.xz[n][1] - P[i][1]))
    ns = [n for q in roads + (service or []) for n in q['nd'] if n in W.xz]            # (… on a lot's aisle or a street's end: the map's nearest node of any way, as route()'s plan snaps)
    return min(ns, key=lambda n: math.hypot(W.xz[n][0] - P[i][0], W.xz[n][1] - P[i][1])) if ns else None


def one(W, k, T, out):
    import world as WD, heights as HT, decks as DK
    t0 = time.time(); HT.solve = heights(W)
    nx, nz = T['node']; B = (nx - BOX, nx + BOX, nz - BOX, nz + BOX)
    tiles, roads, service, counts, S, place = WD.build(W, B)
    WD.ground_with_cuts(tiles, roads); tb = time.time() - t0
    walls = WD.parapets(tiles); down = DK.Down(tiles, ground=True)
    mine = [q for q in WD.TERMINALS if math.hypot(q['node'][0] - T['node'][0], q['node'][1] - T['node'][1]) < 1.0 and {q['ramp']['way'], q['main']['way']} == {T['ramp']['way'], T['main']['way']}]
    pav = WD.terminal_paving(tiles, mine, walls); pav_at = list(WD.TERM_PLACES)
    R = ref_routes(); res = dict(k=k, kind=T['kind'], node=T['node'], main=T['main'], ramp=T['ramp'], on=ON, routes=[], built_s=round(tb, 1))
    made, zones = [], []
    for rid, i in through(T['node'], R):
        P = R[rid]; ia, ib = max(0, i - int(2 * LEAD)), min(len(P) - 1, i + int(2 * AFTER))
        hd = lambda j: (lambda a, b: ((b[0] - a[0]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1), (b[1] - a[1]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1)))(P[max(0, j - 4)], P[min(len(P) - 1, j + 4)])
        na, nb = snap_node(W, roads, P, ia, hd, 1, service), snap_node(W, roads, P, ib, hd, -1, service)
        row = dict(ref=rid, at=[round(P[i][0], 1), round(P[i][1], 1)], faults=[])
        if na is None or nb is None: row['faults'].append('bench: no node of the map at the route\'s ends here'); res['routes'].append(row); continue
        spec = dict(id='%s@%d' % (rid, k), name='', a=W.xz[na], b=W.xz[nb], **{'from': '', 'to': ''})
        G = collections.defaultdict(list)
        for p in P[max(0, ia - 400):ib + 400]: G[(int(p[0] // 20), int(p[1] // 20))].append(p)
        def hint(pt, rt, G=G):                                                       # (on a freeway the lane the whole route kept here: its line's offset right of the map's)
            best = None
            for gx in (-1, 0, 1):
                for gz in (-1, 0, 1):
                    for p in G.get((int(pt[0] // 20) + gx, int(pt[1] // 20) + gz), ()):
                        d = (p[0] - pt[0]) ** 2 + (p[1] - pt[1]) ** 2
                        if d < 18.0 ** 2 and (best is None or d < best[0]): best = (d, p)
            return None if best is None else (best[1][0] - pt[0]) * rt[0] + (best[1][1] - pt[1]) * rt[1]
        WD.LANE_HINT[0] = None if os.environ.get('BENCH_NOHINT') else hint
        try: r = WD.route(W, roads, service, S, spec)
        except (SystemExit, AssertionError, KeyError, IndexError, ValueError) as e: row['faults'].append('bench: the route could not be made here: %s (from %s to %s)' % (e, W.xz[na], W.xz[nb])); res['routes'].append(row); continue
        Q = [(r['pts'][2 * j] / 1000.0, r['pts'][2 * j + 1] / 1000.0) for j in range(len(r['pts']) // 2)]
        j = min(range(len(Q)), key=lambda j: (Q[j][0] - nx) ** 2 + (Q[j][1] - nz) ** 2); s_n = j * 0.5
        lo, hi = max(0.0, s_n - ZONE), s_n + ZONE; row.update(s_node=s_n, zone=[lo, hi], length=r['length'])
        dev = (0.0, 0.0)                                                             # (the short route takes the ways the whole one took: its line within the zone no further than this from the whole route's)
        for jj in range(int(lo * 2), min(len(Q), int(hi * 2)), 4):
            dev = max(dev, (min(math.hypot(Q[jj][0] - p[0], Q[jj][1] - p[1]) for p in P[max(0, i - 800):i + 800]), jj * 0.5 - s_n))
        row['off_whole'] = [round(dev[0], 2), dev[1]]; dev = dev[0]
        if dev > 12.0: row['faults'].append('bench: the short route does not take the whole route\'s ways here (%.1f m off it)' % dev)
        _, kerbs, holes, _ = DK.wheels(r, down, skip=WD.on_site)
        kerbs = [q for q in kerbs if lo <= q[0] <= hi]; holes = [q for q in holes if lo <= q[0] <= hi]
        if holes: row['faults'].append('a wheel has no deck under it %d time(s) (at %s)' % (len(holes), ', '.join('%.1f m (%.1f, %.1f)' % (q[0] - s_n, q[3], q[4]) for q in holes[:3])))
        if kerbs: row['faults'].append('a wheel meets a %s %d time(s) (at %s)' % (kerbs[0][6][0], len(kerbs), ', '.join('%.1f m (%.1f, %.1f) %.2f m up' % (q[0] - s_n, q[3], q[4], q[5]) for q in kerbs[:3])))
        hit = [q for q in WD.through_parapet(r, walls) if lo <= q[0] <= hi]
        if hit: row['faults'].append('the path crosses a parapet %d time(s) (at %s)' % (len(hit), ', '.join('%.0f m (%.0f, %.0f)' % (q[0] - s_n, q[1], q[2]) for q in hit[:4])))
        if r['outside'][0] > 1.0 and lo <= r['outside'][1] <= hi: row['faults'].append('the line leaves the pavement by %.2f m (at %.0f m)' % (r['outside'][0], r['outside'][1] - s_n))
        made.append((row, r)); zones.append(dict(route=dict(r, id=row['ref']), s0=lo, s1=hi, whole=ref_file(rid), a=list(Q[0]))); res['routes'].append(row)
    if zones:
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(zones, f, separators=(',', ':')); name = f.name
        o = subprocess.run(['node', os.path.join(HERE, '..', '..', '..', 'tools', 'bench-feel.mjs'), name], capture_output=True, text=True); os.remove(name)
        if o.returncode: raise SystemExit('bench-feel failed: ' + o.stderr)
        for (row, r), fz in zip(made, json.loads(o.stdout)):
            row['feel'] = fz['m']; row['faults'] += fz['why']
    res['edge_open'] = [e for e in WD.EDGE_OPEN if math.hypot(e[0] - nx, e[1] - nz) < 300.0]; res['paving'] = dict(pav, **{'open edge m (parapet audit, 300 m)': round(sum(e[2] for e in res['edge_open']), 1)}) if res['edge_open'] else pav; res['paving_at'] = pav_at[:40]; res['described'] = [dict(kind=q['kind'], rows=len(q['line']), nose=q['nose']) for q in mine]
    res['fail'] = any(r['faults'] for r in res['routes']); res['secs'] = round(time.time() - t0, 1)
    json.dump({row['ref']: r for row, r in made}, open(os.path.join(out, '%d-routes.json' % k), 'w'), separators=(',', ':'))   # (the short routes as made: to lay beside the whole ones)
    D_ = mine[0] if mine else T
    picture(tiles, walls, [r for _, r in made], D_, os.path.join(out, '%d.png' % k), res)
    picture(tiles, walls, [r for _, r in made], D_, os.path.join(out, '%d-near.png' % k), res, half=45.0, at=(D_.get('nose') or (D_['line'][-1] if D_.get('line') else D_['node'])))
    json.dump(res, open(os.path.join(out, '%d.json' % k), 'w'), indent=1)
    return res


def picture(tiles, walls, routes, T, fn, res, half=160.0, at=None):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    import world as WD
    nx, nz = at or T['node']; fig, ax = plt.subplots(figsize=(8, 8), dpi=110)
    segs, pieces, _ = WD.deck_segments(tiles)
    for s in segs:
        g = s[0]
        if g.bounds[2] < nx - half or g.bounds[0] > nx + half or g.bounds[3] < nz - half or g.bounds[1] > nz + half: continue
        for gg in getattr(g, 'geoms', [g]):
            xy = list(gg.exterior.coords); h = (s[1] + s[2]) / 2; c = max(0.25, min(0.9, 0.9 - h / 30))
            ax.add_patch(MP([(x, -z) for x, z in xy], closed=True, fc=(c, c, c, 0.55), ec=(0.2, 0.2, 0.2, 0.6), lw=0.3))
    seen = set()
    for cell in walls.values():
        for w in cell:
            if id(w) in seen or not (abs(w[0] - nx) < half and abs(w[1] - nz) < half): continue
            seen.add(id(w)); ax.plot([w[0], w[2]], [-w[1], -w[3]], color='red', lw=1.2)
    for r in routes:
        P = r['pts']; ax.plot([P[2 * j] / 1000 for j in range(0, len(P) // 2, 2)], [-P[2 * j + 1] / 1000 for j in range(0, len(P) // 2, 2)], color='blue', lw=0.8)
    for key, c in (('main_lane_edge', 'orange'), ('ramp_lane_edge', 'green'), ('line', 'black')):
        P_ = T.get(key) or []
        if P_: ax.plot([p[0] for p in P_], [-p[1] for p in P_], color=c, lw=0.7, ls='--')
    for x, z, what, _ in res.get('paving_at', []): ax.plot([x], [-z], marker={'gap': 'x', 'overlap': '.', 'rail': '^'}[what], color={'gap': 'magenta', 'overlap': 'purple', 'rail': 'red'}[what], ms=4)
    ax.plot([T['node'][0]], [-T['node'][1]], 'k+', ms=12)
    if T.get('nose'): ax.plot([T['nose'][0]], [-T['nose'][1]], 'go', ms=5)
    ax.set_xlim(nx - half, nx + half); ax.set_ylim(-nz - half, -nz + half); ax.set_aspect('equal')
    ax.set_title('#%d %s  %s -> %s  %s  %s' % (res['k'], T['kind'], T['main'].get('way'), T['ramp'].get('way'), 'ON' if res['on'] else 'off', 'FAIL' if res['fail'] else 'pass'), fontsize=9)
    ax.set_xlabel('x east (m)'); ax.set_ylabel('-z = north (m)'); fig.tight_layout(); fig.savefig(fn); plt.close(fig)


def main():
    out, which = sys.argv[1], sys.argv[2]; fresh = '--fresh' in sys.argv
    os.makedirs(out, exist_ok=True)
    TT = json.load(open(os.path.join(REF, 'index.json')))['terminals']
    if which.startswith('@'):
        x, z = map(float, which[1:].split(',')); ks = [min(range(len(TT)), key=lambda k: math.hypot(TT[k]['node'][0] - x, TT[k]['node'][1] - z))]
    elif which == 'all': ks = list(range(len(TT)))
    elif which == 'routes':
        R = ref_routes(); ks = [k for k, T in enumerate(TT) if through(T['node'], R)]
    else: ks = [int(v) for v in which.split(',')]
    if len(ks) == 1 and os.environ.get('BENCH_CHILD') == '1':
        W = load_world(); r = one(W, ks[0], TT[ks[0]], out)
        print('#%d %s %s: %s in %.0f s · paving %s · %s' % (ks[0], TT[ks[0]]['kind'], TT[ks[0]]['node'], 'FAIL' if r['fail'] else 'pass', r['secs'], {k: v for k, v in r['paving'].items() if k.startswith(('points', 'open'))}, ' | '.join('%s: %s' % (q['ref'], '; '.join(q['faults']) or 'ok') for q in r['routes'])), flush=True)
        return
    if os.environ.get('BENCH_CHILD') == 'cache': W = load_world(); heights(W, fresh); return
    subprocess.run([sys.executable, os.path.abspath(__file__), out, which] + (['--fresh'] if fresh else []), env=dict(os.environ, BENCH_CHILD='cache'))   # (the caches made once — in a process of their own, which gives its memory back —, then one process a terminal)
    allr = []
    for k in ks:
        o = subprocess.run([sys.executable, os.path.abspath(__file__), out, str(k)], env=dict(os.environ, BENCH_CHILD='1'), capture_output=True, text=True)
        print(o.stdout.strip() or ('#%d bench failed: %s' % (k, o.stderr[-800:])), flush=True)
        if os.path.exists(os.path.join(out, '%d.json' % k)): allr.append(json.load(open(os.path.join(out, '%d.json' % k))))
    json.dump(dict(on=ON, terminals=len(ks), fail=[r['k'] for r in allr if r['fail']], results=[dict(k=r['k'], kind=r['kind'], node=r['node'], fail=r['fail'], routes=[(q['ref'], q['faults']) for q in r['routes']]) for r in allr]), open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print('summary: %d terminals, %d FAIL: %s' % (len(allr), sum(1 for r in allr if r['fail']), [r['k'] for r in allr if r['fail']]))


if __name__ == '__main__': main()
