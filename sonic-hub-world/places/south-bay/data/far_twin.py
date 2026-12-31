"""far_twin.py <place> <its twin>: the drives to a place outside the baked ground that lies along the same road as one the bake has already.

Both drives leave the ground at the same point of the same road (driving.json: the same `edge`, the same `edge_box`), so the way to the new place is its twin's, metre by metre, under its own name: this writes it so, from the
twin's files and rows, until the next bake makes them from the atlas (world.py does, and writes the same). It touches no tile. Run from anywhere: python3 far_twin.py redondo-pier esplanade
(Where he went to the new place from fewer homes than to its twin, only those drives are written.)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); WORLD = os.path.join(HERE, '..', 'world'); ROUTES = os.path.join(WORLD, 'routes')
def main(new, old):
    atlas = {p['id']: p for p in json.load(open(os.path.join(HERE, '..', '..', '..', 'atlas', 'atlas.json'), encoding='utf-8'))['places']}
    far = json.load(open(os.path.join(HERE, 'driving.json'), encoding='utf-8'))['places']
    assert all(far[new].get(k) == far[old].get(k) for k in ('edge', 'edge_box')), 'the two leave the ground by different roads'
    homes = set(atlas[new]['far']['from']); assert homes <= set(atlas[old]['far']['from']), 'a home its twin has no drive from'
    name = {q: atlas[q].get('short') or atlas[q]['name'] for q in (new, old)}; full = {q: atlas[q]['name'] for q in (new, old)}
    def as_new(r):
        r = json.loads(json.dumps(r)); swap = lambda s: s.replace(full[old], full[new]).replace(name[old], name[new]) if isinstance(s, str) else s
        r['id'] = r['id'].replace(old, new); r['fromPlace'], r['toPlace'] = (new if r[k] == old else r[k] for k in ('fromPlace', 'toPlace'))
        for k in ('name', 'frm', 'to', 'note'): r[k] = swap(r.get(k)) if k in r else r.pop(k, None)
        return {k: v for k, v in r.items() if not (k == 'note' and v is None and 'note' not in r)}
    path = os.path.join(WORLD, 'routes.json'); text = open(path, encoding='utf-8').read(); rows = json.loads(text); mine = [r for r in rows if old in (r['fromPlace'], r['toPlace']) and homes & {r['fromPlace'], r['toPlace']}]; assert mine, 'the twin has no drive'
    out, last = [], [r for r in rows if old in (r['fromPlace'], r['toPlace'])][-1]
    for r in rows:
        if new in (r['fromPlace'], r['toPlace']): continue                                                     # (written before: written anew)
        out.append(r)
        if r is last: out += [as_new(q) for q in mine]
    for r in mine:
        q = json.load(open(os.path.join(ROUTES, r['id'] + '.json'), encoding='utf-8')); n = as_new(q)
        with open(os.path.join(ROUTES, n['id'] + '.json'), 'w', encoding='utf-8') as f: json.dump(n, f, separators=(',', ':'), ensure_ascii=ensure(os.path.join(ROUTES, r['id'] + '.json')))
    with open(path, 'w', encoding='utf-8') as f: json.dump(out, f, separators=(',', ':'), ensure_ascii=not any(ord(c) > 127 for c in text))
    ix = os.path.join(WORLD, 'index.json'); text = open(ix, encoding='utf-8').read(); I = json.loads(text); feel = {}                     # (what the driver feels on them, measured by the bake: the twin's)
    for k, v in I['feel'].items():
        if new in k: continue
        feel[k] = v
        if old in k and any(k == q['id'] for q in mine): feel[k.replace(old, new)] = v
    I['feel'] = feel
    with open(ix, 'w', encoding='utf-8') as f: json.dump(I, f, separators=(',', ':'), ensure_ascii=not any(ord(c) > 127 for c in text))
    print(new + ':', ', '.join(as_new(r)['id'] for r in mine))
def ensure(p): return not any(ord(c) > 127 for c in open(p, encoding='utf-8').read())
if __name__ == '__main__': main(*sys.argv[1:3])
