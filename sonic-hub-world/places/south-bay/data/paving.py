"""What each freeway and ramp is paved with, read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 0.6 m a point) and written to paving_read.json for the bake (xsec.py): the map says it of four ways in ten,
and where the picture shows otherwise it is the picture that is taken (a stretch laid over since).
   · every 2 m along a way, over the width of its lanes: the middle value of what is seen there (a car, a shadow, a painted line do not move it), then the middle value along the way
   · concrete lies bright in that picture, asphalt dark, and few lie between: of the freeways the map calls concrete all but one of 73 are 160 to 190 (of 255), of those it calls asphalt 40 of 44 under 142
   · what lies between DARK and PALE is not settled by it and is left to the map
Run in the folder that keeps the pictures (kerbs.py's):   python3 -I <repo>/…/data/paving.py <repo>/…/data"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerbs import sample, ways
DARK, PALE, LANE = 142.0, 156.0, 3.66
def seen(p, lanes):
    p = np.array(p); d = np.hypot(*(p[1:] - p[:-1]).T); s = np.r_[0, np.cumsum(d)]; q = np.arange(min(5, s[-1] / 4), s[-1], 2.0)
    k = np.clip(np.searchsorted(s, q, 'right') - 1, 0, len(d) - 1); u = (p[k + 1] - p[k]) / np.maximum(d[k], 1e-6)[:, None]; at = p[k] + u * (q - s[k])[:, None]
    h = max(1.5, lanes * LANE / 2 - 1.2); o = np.arange(-h, h + .1, 0.75); C = sample(at[:, 0][:, None] - u[:, 1][:, None] * o[None], at[:, 1][:, None] + u[:, 0][:, None] * o[None])
    C = C[~np.isnan(C).any(2).any(1)]
    return None if len(C) < 3 else float(np.median(np.median(C, axis=1), 0).mean())
if __name__ == '__main__':
    data = sys.argv[1]; out = {'asphalt': [], 'concrete': []}; left = other = 0
    for w, (tg, p, nd) in sorted(ways(data).items()):
        if tg.get('highway') not in ('motorway', 'motorway_link', 'trunk_link') or len(p) < 2 or tg.get('tunnel') in ('yes', 'building_passage'): continue
        try: n = int(tg.get('lanes', '0'))
        except ValueError: n = 0
        v = seen(p, n or (4 if tg['highway'] == 'motorway' else 1))
        if v is None or DARK <= v <= PALE: left += 1; continue
        k = 'asphalt' if v < DARK else 'concrete'; out[k].append(w); other += tg.get('surface') in ('asphalt', 'concrete') and tg['surface'] != k
    json.dump(dict(note='what the freeways and ramps are paved with, as read off the aerial picture (NAIP, U.S. Geological Survey, public domain) on 27/12/2026 by paving.py: the map\'s ways by their numbers. Read by a rule, not by eye', **out),
              open(os.path.join(data, 'paving_read.json'), 'w'), separators=(',', ':')); print({k: len(v) for k, v in out.items()}, 'not settled', left, '· otherwise than the map says', other)
