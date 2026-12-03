"""Round 7 survey, part C (freeway): the cross-section of every freeway and ramp way the routes drive — the map's tags,
the distance to the other direction's way (the room the map leaves for a median), and what our rule builds (world.py:
lanes × FWY_LANE 3.66, shoulders FWY_SH motorway 2.4 left / 3.0 right, links 1.2 / 2.4, the deck symmetric about the
map's line; no median, no barrier between directions other than each deck's own parapet where it is up).
python3 tools/w7_fwyxs.py <osm.pickle> <route-ways.json> <out dir>  → fwyxs.json and a table"""
import sys, json, math, pickle, os
FWY_LANE = 3.66; SH = {'motorway': (2.4, 3.0), 'trunk': (2.4, 3.0), 'motorway_link': (1.2, 2.4), 'trunk_link': (1.2, 2.4)}
DEF = {'motorway': 4, 'trunk': 3, 'motorway_link': 1, 'trunk_link': 1}
nodes, ntags, ways, rels = pickle.load(open(sys.argv[1], 'rb')); RW = json.load(open(sys.argv[2])); od = sys.argv[3]
mot = [w for w, (nd, t) in ways.items() if t.get('highway') == 'motorway']
def pts(w): return [nodes[n] for n in ways[w][0] if n in nodes]
def seg_near(P, x, z):
    best = (1e9, None)
    for a, b in zip(P, P[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dz * dz or 1e-9; t = max(0, min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / L2))
        d = math.hypot(x - a[0] - t * dx, z - a[1] - t * dz)
        if d < best[0]: best = (d, (dx / math.sqrt(L2), dz / math.sqrt(L2)))
    return best
def lanes(t, hw):
    v = (t.get('lanes') or '').split(';')[0]; return (int(v), True) if v.isdigit() else (DEF[hw], False)
rows, seen = [], set()
for rid in ('att-anza-1a', 'att-anza-2a'):
    for s0, w, s1, hw, name in RW[rid]:
        if hw not in SH or w in seen: continue
        seen.add(w); nd, t = ways[w]; P = pts(w)
        L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:]))
        n, known = lanes(t, hw)
        # the other direction: the nearest motorway way of the same ref heading the other way, at the way's middle
        other = None
        if hw == 'motorway':
            k = len(P) // 2; a, b = P[max(0, k - 1)], P[min(len(P) - 1, k)]; mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            d0 = (b[0] - a[0], b[1] - a[1]); l0 = math.hypot(*d0) or 1; d0 = (d0[0] / l0, d0[1] / l0)
            for q in mot:
                if q == w or ways[q][1].get('ref') != t.get('ref'): continue
                d, dq = seg_near(pts(q), mx, mz)
                if dq and d < 80 and d0[0] * dq[0] + d0[1] * dq[1] < -0.8 and (other is None or d < other[0]): other = (d, q)
        tw = n * FWY_LANE; shl, shr = SH[hw]
        row = dict(route=rid, s=[s0, s1], way=w, hw=hw, name=name or t.get('ref', ''), ref=t.get('ref'), len=round(L), lanes=n, lanes_tagged=known,
                   hov=t.get('hov') or t.get('hov:lanes'), surface=t.get('surface'), width=t.get('width'), shoulder={k: v for k, v in t.items() if k.startswith('shoulder')},
                   placement=t.get('placement'), turn=t.get('turn:lanes'), maxspeed=t.get('maxspeed'), bridge=t.get('bridge'), layer=t.get('layer'),
                   ours_total=round(tw + shl + shr, 2), ours_lane=FWY_LANE, ours_sh=[shl, shr])
        if other:
            q = other[1]; nq, _ = lanes(ways[q][1], 'motorway')
            row.update(other_way=q, lines_apart=round(other[0], 1), other_lanes=nq,
                       ours_gap_between_left_edges=round(other[0] - (tw / 2 + shl) - (nq * FWY_LANE / 2 + 2.4), 2))
        rows.append(row)
json.dump(rows, open(os.path.join(od, 'fwyxs.json'), 'w'), indent=0)
for r in rows:
    print(r['route'], r['s'], r['way'], r['hw'], r['ref'], r['len'], 'm lanes', r['lanes'], '' if r['lanes_tagged'] else '(default)', 'hov', r['hov'], 'surf', r['surface'], 'width', r['width'], 'sh', r['shoulder'], 'place', r['placement'],
          'ours %.1f m' % r['ours_total'], ('apart %.1f, our left edges gap %.1f' % (r['lines_apart'], r['ours_gap_between_left_edges'])) if 'lines_apart' in r else '')
