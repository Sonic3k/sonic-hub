"""the corridor of round 7: within 60 m of the two routes' lines (esa-att, att-anza-1a…2c)"""
import os, json
from shapely.geometry import LineString
from shapely.ops import unary_union
ROUTES = ['esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c']
def corridor(wd, ids=ROUTES, d=60.0):
    geo = []
    for rid in ids:
        r = json.load(open(os.path.join(wd, 'routes', rid + '.json'))); p = r['pts']
        geo.append(LineString([(p[i] / 1000, p[i + 1] / 1000) for i in range(0, len(p), 20)]).buffer(d, resolution=4))
    return unary_union(geo)
