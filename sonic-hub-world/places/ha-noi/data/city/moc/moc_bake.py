"""python3 moc_bake.py <sets> <hours> <spp> <out> [second spp] : the landmarks' shapes and light, each in its own axes among what belongs to it; the street's lamps near it are taken from the city's own poles (/tmp/squares.json: make/squares.mjs)"""
import sys, os, json, math, time; sys.path[:0] = ['/home/claude/moc/make', '/home/claude/sch/make']
import light, grime, moc; from glowpack import *; from moc_see import ground; from kit import Kit; import cv2
grime.WALLS = grime.WALLS + ('cy', 'cy2', 'ashlar', 'rubble', 'oldbrick', 'gran', 'grey', 'white', 'cream', 'pink', 'soot', 'wash', 'betong'); grime.FLATS = grime.FLATS + ('slabs', 'roofA', 'roofold', 'terracotta')
WITH = {'an-cu': ('anr-cu',), 'an-moi': ('anr-moi',), 'anr-cu': ('an-cu',), 'anr-moi': ('an-moi',), 'dsq': (), 'nl': ('nl-hoa',), 'nl-hoa': ('nl',), 'cb': ('cb-lau',), 'cb-lau': ('cb',), 'nt': (), 'bn': ('bn-kem',), 'bn-nau': ('bn',), 'bn-trang': ('bn',), 'bn-kem': ('bn',), 'qt': ('qt-tuong',), 'qt-tuong': ('qt',), 'ls': (), 'qh-cu': (), 'qh-xay': (), 'qh': ()}
PAGE = {'an-cu': 1024, 'an-moi': 1024, 'anr-cu': 1024, 'anr-moi': 1024, 'dsq': 1024, 'nl': 2048, 'nl-hoa': 512, 'cb': 2048, 'cb-lau': 1024, 'nt': 2048, 'bn': 2048, 'qt': 2048, 'qt-tuong': 1024, 'ls': 1024, 'qh-cu': 512, 'qh-xay': 1024, 'qh': 1024}; EXPO = dict(sang=22., chieu=34., toi=60.); LAMP = np.array([1., .86, .62]) * 22
def lamps(place):
    x0, z0, t = moc.PLACE[place]; c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); k = Kit()
    for p in json.load(open('/tmp/squares.json'))['poles']:
        dx, dz = p['at'][0] - x0, p['at'][1] - z0; u, v = dx * c - dz * s, dx * s + dz * c
        if p['kind'] == 1 and math.hypot(dx, dz) < 75: k.lamp('street', 0, (u, 9.3, v), r=.22)
        if p['kind'] == 0 and math.hypot(dx, dz) < 75: k.lamp('bulb', 0, (u, 6.1, v), r=.16)                 # (the lamp under a pole's arm)
    return k
def main():
    names, hs, spp, out = sys.argv[1].split(','), sys.argv[2].split(','), int(sys.argv[3]), sys.argv[4]; sec = int(sys.argv[5]) if len(sys.argv) > 5 else 0; os.makedirs(out, exist_ok=True)
    for n in names:
        t = time.time(); place, f = moc.SETS[n]; m = f().done(); light.NORTH = 27.3 - moc.PLACE[place][2]; pl = Place(m, moc.M, '/home/claude/moc/tex', PAGE.get(n, 512), 4096, 1.); base = f'{out}/{n}'; pl.shapes(base + '.glow'); oth = [moc.SETS[o][1]().done() for o in WITH[n]] + [ground(moc.LOW.get(place, 0.))]; L = lamps(place); print(n, 'lamps', len(L.lamps))
        for h in hs:
            q = light.hour(h, True); pl.scene(q['sun'], q['sky'], lampsof(dict(lamps=L.lamps), dict(street=LAMP, bulb=LAMP * .75)) if h == 'toi' else [], others=oth); im, V = pl.light(spp, max(16, min(64, spp)), 6)
            if sec: im, V = pl.again(im, V, sec, max(32, sec // 2))
            (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ground=0., ledges=(), strength=.6); g = EXPO[h]; top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, q=90, lamps=dict(panes=1.15) if h == 'toi' else None)      # (the panes that were lit of an evening: `lamp: panes` in moc.py)
        print(n, ','.join(hs), round(time.time() - t), 's', flush=True)
if __name__ == '__main__': main()
