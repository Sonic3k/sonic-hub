"""Round 7 survey, part B: every freeway terminal of the map (a node where a motorway / trunk way and a motorway_link /
trunk_link meet, the mainline going on through it), what the map says there and what our rule (world.py: a deck is
lanes × FWY_LANE + shoulders, laid symmetric about the map's line; DECK_TAPER only where exactly one other way meets
the end) makes of it.
python3 tools/w7_terminals.py <osm.pickle> <spots.json> <out dir>  → terminals.json, a printed table"""
import sys, json, math, pickle, os
FWY_LANE = 3.66; SH = {'motorway': (2.4, 3.0), 'trunk': (2.4, 3.0), 'motorway_link': (1.2, 2.4), 'trunk_link': (1.2, 2.4)}
MAIN = {'motorway', 'trunk'}; LINK = {'motorway_link', 'trunk_link'}
DEF_LANES = {'motorway': 4, 'trunk': 3, 'motorway_link': 1, 'trunk_link': 1}

def lanes(t):
    v = (t.get('lanes') or '').split(';')[0]
    return int(v) if v.isdigit() else None

def placement_shift(t, n):
    """metres the carriageway's centre lies to the RIGHT of the map's line, from `placement` (OSM: the line is at …)"""
    p = t.get('placement')
    if not p or n is None: return 0.0, p
    kind, _, k = p.partition(':')
    try: k = int(k)
    except ValueError: return 0.0, p
    if kind == 'middle_of': pos = (k - 0.5) * FWY_LANE
    elif kind == 'left_of': pos = (k - 1) * FWY_LANE
    elif kind == 'right_of': pos = k * FWY_LANE
    else: return 0.0, p
    return n * FWY_LANE / 2 - pos, p                      # centre (n·w/2 from the left edge) minus where the line is

def main():
    nodes, ntags, ways, rels = pickle.load(open(sys.argv[1], 'rb'))
    spots = json.load(open(sys.argv[2])); od = sys.argv[3]
    users = {}
    for wid, (nd, t) in ways.items():
        if t.get('highway') in MAIN | LINK:
            for i, n in enumerate(nd): users.setdefault(n, []).append((wid, i))
    def pts(w): return [nodes[n] for n in ways[w][0] if n in nodes]
    def head(w, at_start, dist=30.0):
        P = pts(w); P = P if at_start else P[::-1]; L = 0; a = P[0]
        for b in P[1:]:
            L += math.hypot(b[0] - a[0], b[1] - a[1]); a = b
            if L >= dist: break
        d = (a[0] - P[0][0], a[1] - P[0][1]); l = math.hypot(*d) or 1; return (d[0] / l, d[1] / l)
    def dist_to(w, x, z):
        P = pts(w); best = 1e9
        for a, b in zip(P, P[1:]):
            dx, dz = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dz * dz or 1e-9; t = max(0, min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / L2))
            best = min(best, math.hypot(x - a[0] - t * dx, z - a[1] - t * dz))
        return best
    out = []
    for n, us in users.items():
        mains = [(w, i) for w, i in us if ways[w][1].get('highway') in MAIN]; links = [(w, i) for w, i in us if ways[w][1].get('highway') in LINK]
        if not links: continue
        ins = [w for w, i in mains if i == len(ways[w][0]) - 1]; outs = [w for w, i in mains if i == 0]
        if len(ins) != 1 or len(outs) != 1: continue
        win, wout = ins[0], outs[0]; tin, tout = ways[win][1], ways[wout][1]
        for wl_, i in links:
            if not (i == 0 or i == len(ways[wl_][0]) - 1): continue
            entrance = i == len(ways[wl_][0]) - 1; tl = ways[wl_][1]
            li, lo, ll = lanes(tin), lanes(tout), lanes(tl)
            hi_, ho = tin.get('highway'), tout.get('highway')
            Li, Lo = li or DEF_LANES[hi_], lo or DEF_LANES[ho]
            si, pi = placement_shift(tin, Li); so, po = placement_shift(tout, Lo)
            # our drawn decks at the node: symmetric about the line
            ours_left_in, ours_left_out = Li * FWY_LANE / 2 + SH[hi_][0], Lo * FWY_LANE / 2 + SH[ho][0]
            # the map's own (placement-aware) left edge: from the line, the carriageway's left edge lies at centre − n·w/2
            real_left_in = Li * FWY_LANE / 2 - si + SH[hi_][0]; real_left_out = Lo * FWY_LANE / 2 - so + SH[ho][0]
            dm = head(wout, True) if entrance else head(win, False); dm = (dm[0], dm[1]) if entrance else (-dm[0], -dm[1])
            dl = head(wl_, False) if entrance else head(wl_, True); dl = (-dl[0], -dl[1]) if entrance else dl
            ang = math.degrees(math.acos(max(-1, min(1, dm[0] * dl[0] + dm[1] * dl[1]))))
            # how far the link runs within 8 m of the mainline's line (side by side), from the node back along it
            P = pts(wl_); P = P[::-1] if entrance else P; run = 0.0; a = P[0]
            for b in P[1:]:
                seg = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(seg / 2))
                ok = True
                for j in range(1, k + 1):
                    x, z = a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k
                    if min(dist_to(win, x, z), dist_to(wout, x, z)) > 8.0: ok = False; break
                    run += seg / k
                if not ok: break
                a = b
            x, z = nodes[n]
            sp = [s['id'] for s in spots if math.hypot(s['x'] - x, s['z'] - z) < 40]
            out.append(dict(node=n, x=round(x, 1), z=round(z, 1), lat=round(33.9229 - z / 110574, 6), lon=round(x / 92371.6 - 118.395, 6),
                            kind='entrance' if entrance else 'exit', link=wl_, link_lanes=ll, link_turn=tl.get('turn:lanes'), link_dest=tl.get('destination') or tl.get('destination:ref'),
                            main_in=win, lanes_in=li, place_in=pi, turn_in=tin.get('turn:lanes'), main_out=wout, lanes_out=lo, place_out=po, turn_out=tout.get('turn:lanes'),
                            angle_at_node_30m=round(ang, 1), side_by_side_m=round(run, 1),
                            our_left_edge_step_m=round(ours_left_out - ours_left_in, 2), map_left_edge_step_m=round(real_left_out - real_left_in, 2),
                            lane_change=(Lo - Li) if li and lo else None, spot=sp, ref=tin.get('ref') or tout.get('ref')))
    json.dump(out, open(os.path.join(od, 'terminals.json'), 'w'), indent=0)
    import collections
    print(len(out), 'terminals;', collections.Counter(o['kind'] for o in out))
    print('our left edge steps |>0.15 m|:', sum(abs(o['our_left_edge_step_m']) > 0.15 for o in out), ' map (placement-aware) left edge steps |>0.15|:', sum(abs(o['map_left_edge_step_m']) > 0.15 for o in out))
    print('with placement on either way:', sum(bool(o['place_in'] or o['place_out']) for o in out), '; lanes missing on either way:', sum(o['lanes_in'] is None or o['lanes_out'] is None for o in out), '; link lanes missing:', sum(o['link_lanes'] is None for o in out))
    for o in out:
        if o['spot']: print(o['spot'], o['kind'], o['ref'], 'node', o['node'], (o['x'], o['z']), 'lanes', o['lanes_in'], '->', o['lanes_out'], 'link', o['link_lanes'], 'place', o['place_in'], '->', o['place_out'], 'angle %.1f°' % o['angle_at_node_30m'], 'side by side %.0f m' % o['side_by_side_m'], 'our left step %.2f map %.2f' % (o['our_left_edge_step_m'], o['map_left_edge_step_m']), 'turn', o['turn_in'], '->', o['turn_out'])

main()
