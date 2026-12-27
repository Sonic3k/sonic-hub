"""The signs over the freeways that somebody saw (signs_seen.json), put into a world's tiles in place of the ones the map alone gave (paint.py `signs`):
rows of `fs` of kind 3 (over the road) and 4 (a board on a post), as engine/world/gantry.js reads them. Runs after the bake, any number of times:
   python3 places/south-bay/data/signs.py places/south-bay/world"""
import glob, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))

def row(s, i, j):
    keys = ('side', 'arm', 'arch', 'truss', 'tee', 'bare', 'rust', 'posts', 'under', 'foot', 'h', 'w', 'ground', 'off', 'p')
    return [4 if s.get('board') else 3, round((s['at'][0] - i * T) * 100), round((s['at'][1] - j * T) * 100), round(s['road'] * 100), round(s['heading'] * 10), 0, {k: s[k] for k in keys if k in s}]

if __name__ == '__main__':
    world = sys.argv[1]; S = json.load(open(os.path.join(HERE, 'signs_seen.json')))['signs']; size = {}; put = gone = 0
    ix = json.load(open(os.path.join(world, 'index.json')))
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        old = open(f).read(); t = json.loads(old); i, j = t['i'], t['j']; was = t.get('fs', []); keep = [q for q in was if q[0] < 3]
        for s in S:
            if 'instead' not in s: continue
            n = len(keep); keep = [q for q in keep if q[0] != 1 or math.hypot(i * T + q[1] / 100 - s['instead'][0], j * T + q[2] / 100 - s['instead'][1]) > 3.0]; gone += n - len(keep)
        new = [row(s, i, j) for s in S if (math.floor(s['at'][0] / T), math.floor(s['at'][1] / T)) == (i, j)]; put += len(new)
        t.pop('fs', None)
        if keep + new: t['fs'] = keep + new
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[(i, j)] = len(body)      # (byte for byte as world.py writes it)
        if body != old: open(f, 'w').write(body)
    for q in ix['tiles']: q[2] = size[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d signs seen, %d put; %d of the map\'s own taken away' % (len(S), put, gone))
