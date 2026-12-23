"""python3 bake_desk.py <hours> <spp> <out folder>: the machine of 2005 on his desk, lit in the rooms of 2008 without the Fujitsu"""
import sys, light, block32 as B; from flatall import *; from zones import *; from glowpack import *; import mats, bedrooms; M = mats.M
hs, spp, out = sys.argv[1].split(','), int(sys.argv[2]), sys.argv[3]; t = time.time()
def bare(m, name):
    """the shapes without one of their moving parts"""
    j = [i for i, n in enumerate(m['nodes']) if n['name'] == name][0]; keep = m['D'] != j; q = dict(m); q['T'], q['M'] = m['T'][keep], m['M'][keep]; q['D'] = m['D'][keep]; q['lamps'] = [l for l in m['lamps'] if l['name'] != 'screen']; return q
room = bare(flat('2008').done(), 'fmv'); k = Kit(); bedrooms.desk2005(k); m = k.done(); OTH = [room, B.outside_all(2008).done(), B.fifth().done(), B.lower().done()]
pl = Place(m, M, '/home/claude/vb/make/tex', 256, 256, 1, Zoner(M)); base = f'{out}/desk-2005'; pl.shapes(base + '.glow', heads(), dict())
json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open('/home/claude/vb/out/solids-desk-2005.json', 'w'))
GLOW = dict(sang={}, chieu=dict(screen=1.1, led=3), toi=dict(screen=1.2, led=3))
for h in hs:
    q = light.hour(h); pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMPS[h]) for x in (m, *OTH)), []), portals(), .6, others=OTH); im, V = pl.light(spp, max(32, spp // 2), 7); g = EXPO[h]; pl.write(base, h, im * g, V * g, scale=14. if h != 'toi' else 4., lamps=GLOW[h])
print('all', round(time.time() - t), 's')
