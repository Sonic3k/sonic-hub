"""The OpenStreetMap data the Ba Đình world is baked from, fetched from the OpenStreetMap API into a cache that git
does not keep (places/ba-dinh/data/osm/): one file per box of blocks.txt, fetched once. Any session can rebuild it:

    python3 places/ba-dinh/data/fetch.py          # every box of blocks.txt not yet in the cache

Map data (c) OpenStreetMap contributors, ODbL. The API is for editing: fetch politely (one box at a time, a pause
between), and only what the world needs."""
import os, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, 'osm'); LIST = os.path.join(HERE, 'blocks.txt')


def read():
    out = []
    for line in open(LIST):
        line = line.split('#')[0].split()
        if len(line) == 5: out.append((line[0], *map(float, line[1:])))
    return out


def fetch(name, s, w, n, e):
    f = os.path.join(CACHE, name + '.osm')
    if os.path.exists(f) and os.path.getsize(f) > 1000: return 'cached'
    url = 'https://api.openstreetmap.org/api/0.6/map?bbox=%.7f,%.7f,%.7f,%.7f' % (w, s, e, n)
    for attempt in range(4):
        t = time.time()
        r = subprocess.run(['curl', '-sS', '-m', '180', '-A', 'sonic-hub-world (a personal map of a childhood)', '-o', f + '.part', '-w', '%{http_code}', url], capture_output=True, text=True)
        if r.stdout.strip() == '200' and os.path.getsize(f + '.part') > 1000:
            os.replace(f + '.part', f); return '%.1f MB in %.0f s' % (os.path.getsize(f) / 1e6, time.time() - t)
        time.sleep(5 + 10 * attempt)
    return 'FAILED ' + r.stdout.strip() + ' ' + r.stderr.strip()[:120]


if __name__ == '__main__':
    os.makedirs(CACHE, exist_ok=True)
    boxes = read(); todo = [b for b in boxes if not os.path.exists(os.path.join(CACHE, b[0] + '.osm'))]
    print(len(boxes), 'boxes,', len(todo), 'to fetch', flush=True)
    for k, b in enumerate(todo):
        print('%3d/%d %-8s %s' % (k + 1, len(todo), b[0], fetch(*b)), flush=True); time.sleep(1.0)
