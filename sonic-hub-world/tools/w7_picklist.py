"""Round 7 survey: a from-above picture list for points — each given the nearest route and s (to stream the ground there).
python3 tools/w7_picklist.py <world dir> <in.json: [{name, x, z, label?}]> <across m> <out.json>"""
import sys, json, os, glob, math
wd, inp, across, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
R = {}
for f in glob.glob(os.path.join(wd, 'routes', '*.json')):
    r = json.load(open(f)); p = r['pts']; R[r['id']] = [(p[i] / 1000, p[i + 1] / 1000) for i in range(0, len(p), 20)]   # every 5 m
L = json.load(open(inp)); h = round(across / (2 * math.tan(math.radians(25))), 1)
for it in L:
    best = min(((math.hypot(x - it['x'], z - it['z']), rid, k * 5.0) for rid, P in R.items() for k, (x, z) in enumerate(P)))
    it['route'], it['s'], it['h'] = best[1], best[2], h
    it['far'] = round(best[0], 1)
json.dump(L, open(out, 'w'), indent=0)
print(len(L), 'items; farthest from a route', max(it['far'] for it in L))
