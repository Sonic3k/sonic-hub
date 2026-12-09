"""The OpenStreetMap data the Cebu world is baked from, fetched from the OpenStreetMap API into a cache that git does not
keep (places/cebu/data/osm/): one file per box of blocks.txt, fetched once. Any session can rebuild the cache:

    python3 places/cebu/data/fetch.py                    # every box of blocks.txt not yet in the cache
    python3 places/cebu/data/fetch.py --add I,J …        # add the world's 1 km blocks I,J (x 1000·I…, z 1000·J…) and fetch them

The world's origin is the middle of Cebu IT Park (LAT0, LON0); x runs east, z south, in metres. A block is two by two of
the world's 500 m tiles. Map data (c) OpenStreetMap contributors, ODbL. The API is for editing: fetch politely (one box
at a time, a pause between), and only what the world needs. A block too dense for one call (the API's 50 000 nodes) is
fetched as its four quarters (<name>.q0 … q3)."""
import os, sys, time, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, 'osm'); LIST = os.path.join(HERE, 'blocks.txt')
LAT0, LON0 = 10.3310, 123.9055
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
M = 20.0                                                                     # a box reaches 20 m past its block on every side

def box_of(x0, x1, z0, z1):
    return (LAT0 - z1 / KZ, LON0 + x0 / KX, LAT0 - z0 / KZ, LON0 + x1 / KX)

def block_box(I, J):
    return box_of(1000.0 * I - M, 1000.0 * (I + 1) + M, 1000.0 * J - M, 1000.0 * (J + 1) + M)

def read():
    out = []
    for line in open(LIST):
        line = line.split('#')[0].split()
        if len(line) == 5: out.append((line[0], *map(float, line[1:])))
    return out

def get(f, s, w, n, e):
    url = 'https://api.openstreetmap.org/api/0.6/map?bbox=%.7f,%.7f,%.7f,%.7f' % (w, s, e, n)
    for attempt in range(4):
        t = time.time(); r = subprocess.run(['curl', '-sS', '-m', '240', '-A', 'sonic-hub-world (personal memory project)', '-o', f + '.part', '-w', '%{http_code}', url], capture_output=True, text=True)
        code = r.stdout.strip()
        if code == '200' and os.path.getsize(f + '.part') > 1000:
            os.replace(f + '.part', f); return '%.1f MB in %.0f s' % (os.path.getsize(f) / 1e6, time.time() - t)
        if code == '400': return 'TOO MANY'
        time.sleep(5 + 10 * attempt)
    return 'FAILED ' + code + ' ' + r.stderr.strip()[:120]

def fetch(name, s, w, n, e):
    f = os.path.join(CACHE, name + '.osm')
    if os.path.exists(f) and os.path.getsize(f) > 1000: return 'cached'
    if any(os.path.exists(os.path.join(CACHE, '%s.q%d.osm' % (name, q))) for q in range(4)) and all(os.path.exists(os.path.join(CACHE, '%s.q%d.osm' % (name, q))) for q in range(4)): return 'cached (quarters)'
    got = get(f, s, w, n, e)
    if got != 'TOO MANY': return got
    ms, mw = (s + n) / 2, (w + e) / 2; outs = []
    for q, (a, b, c, d) in enumerate([(ms, w, n, mw), (ms, mw, n, e), (s, w, ms, mw), (s, mw, ms, e)]):
        outs.append(get(os.path.join(CACHE, '%s.q%d.osm' % (name, q)), a, b, c, d)); time.sleep(1.0)
    return 'quarters: ' + ', '.join(outs)

if __name__ == '__main__':
    os.makedirs(CACHE, exist_ok=True)
    if sys.argv[1:2] == ['--add']:
        have = {b[0] for b in read()} if os.path.exists(LIST) else set()
        with open(LIST, 'a') as f:
            for a in sys.argv[2:]:
                I, J = map(int, a.split(',')); name = 'b%d_%d' % (I, J)
                if name not in have: f.write('%-10s %.7f %.7f %.7f %.7f\n' % (name, *block_box(I, J))); have.add(name)
    boxes = read(); todo = [b for b in boxes if not os.path.exists(os.path.join(CACHE, b[0] + '.osm'))]
    print(len(boxes), 'boxes,', len(todo), 'to look at', flush=True)
    for k, b in enumerate(todo):
        print('%3d/%d %-10s %s' % (k + 1, len(todo), b[0], fetch(*b)), flush=True); time.sleep(1.0)
