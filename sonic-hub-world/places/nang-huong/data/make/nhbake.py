"""python3 nhbake.py <time> <hours> <spp first> <spp second> <out folder> [--shapes]  |  <time> <hours> <out folder> --again : the shapes of a time and its light in two looks (van-bao-507/data/make/bake_second.py says how)"""
import sys, os, json, time, shutil; from nhset import *; from glowpack import *; from nhmats import M, SHOWN; from evenout import head
TEX = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'tex')
EXPO = dict(sang=40., chieu=46., toi=26.)
GLOW = dict(sang=dict(frost=1.), chieu=dict(screen=.9, led=3, frost=.8), toi=dict(tubew=6, spot=6, hood=5, down=5, screen=1.15, led=3, altar=3, fairy=4))
def main(ph, hs, a, b, out, shapes=False, W=4096, H=2048):
    t = time.time(); m = made(ph); pl = Place(m, M, TEX, W, H, 1, Zoner(M)); base = f'{out}/nha-{ph}'; os.makedirs(out, exist_ok=True)
    if shapes: pl.mats = SHOWN; pl.shapes(base + '.glow', heads(), dict()); pl.mats = M
    json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids-{ph}.json', 'w'))
    for h in hs:
        pl.mats = M if h == 'toi' else {**M, 'nightcloth': dict(M['nightcloth'], gflag=2)}                  # (a blind that is only down of an evening is not there for the day's light, and the page hides it)
        q = NL.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, NL.lamps(ph, h)), NL.portals(), .6, others=[outer()]); im, V = pl.light(a, max(24, a), 7)
        if b: im, V = pl.again(im, V, b, max(40, b))
        g = EXPO[h] * (1.6 if ph == 'trong' and h == 'toi' else 1); ap = apertures(pl.sc, g, .118 if h == 'toi' else .19); wh = whites(pl, im, .12 if (ph, h) == ('n19', 'toi') else .55); os.makedirs(f'{out}/raw', exist_ok=True); np.savez(f'{out}/raw/{ph}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float16)); im, V = through(pl, im, V); im, V = evened(pl, dull(pl, bared(pl, im), ph, h)), mended(pl, levelled(pl, V)); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=burning(ph, h), q=92, extra=dict(eye=ap, white=wh)); print(ph, h, round(time.time() - t), 's', flush=True); h == hs[0] and print(ap, wh)
def burning(ph, h): return {**GLOW[h], 'hood': 0} if ph == 'n16' else GLOW[h]                       # (the hood's lamp burnt on 4/7/2014 and was out on 10/3/2015)
def dull(pl, im, ph, h): return specked(pl, underbowls(pl, im), ('closet',)) if h == 'toi' else specked(pl, im) if ph == 'n23' else im      # (by evening: the passage where no lamp burns)
def alike(a, b):
    """two files of shapes whose light lies on the page in the same places (a thing may have been moved a hair: its light need not be traced again)"""
    def places(f): b = gzip.decompress(open(f, 'rb').read()); o = 8 + struct.unpack('<I', b[4:8])[0]; L = [np.frombuffer(b, np.uint8, q['nv'] * 4, o + q['l']) if 'l' not in q.get('z', '') else unstep(b[o + q['l']:o + q['l'] + q['nv'] * 4], q['nv']) for q in json.loads(b[8:o])['meshes']]; return np.sort(np.concatenate(L).view(np.uint32))
    p, q = places(a), places(b); return len(p) == len(q) and (p == q).all()
def unstep(b, n):
    """the way back from glowpack.steps() for two 16-bit numbers a corner"""
    z = np.frombuffer(b, np.uint8).reshape(2, 2, n).astype(np.uint16); z = z[:, 0] | z[:, 1] << 8; d = (z >> 1) ^ (0 - (z & 1)).astype(np.uint16); return np.ascontiguousarray(np.cumsum(d, 1, dtype=np.uint16).T).view(np.uint8).reshape(-1)
def again(ph, hs, out, W=4096, H=2048):
    """only the last step, the evening out, from the light as it was traced (raw/): for when that step has changed, or a thing was moved by a hair"""
    m = made(ph); pl = Place(m, M, TEX, W, H, 1, Zoner(M)); base = f'{out}/nha-{ph}'; pl.mats = SHOWN; pl.shapes(f'/tmp/new-{ph}.glow', heads(), dict()); pl.mats = M; assert alike(f'/tmp/new-{ph}.glow', base + '.glow'), 'the shapes are others: bake'; when = os.path.getmtime(base + '.glow'); shutil.copyfile(f'/tmp/new-{ph}.glow', base + '.glow'); os.utime(base + '.glow', (when, when)); json.dump([[round(float(v), 3) for v in q] for q in m['solids']], open(f'{out}/solids-{ph}.json', 'w'))
    q = NL.hour('toi'); pl.scene(None, q['sky'], (), NL.portals(), .5); pl.tri = pl.sc.cover(pl.W, pl.H)
    for h in hs:
        z = np.load(f'{out}/raw/{ph}-{h}.npz'); e = head(f'{base}-{h}.glow'); im, V = through(pl, z['im'].astype(np.float32), z['V'].astype(np.float32)); im, V = evened(pl, dull(pl, bared(pl, im), ph, h)), mended(pl, levelled(pl, V)); g = EXPO[h] * (1.6 if ph == 'trong' and h == 'toi' else 1); pl.write(base, h, im * g, V * g, scale=e['scale'], lamps=burning(ph, h), q=92, extra=dict(eye=e['eye'], white=e['white']))
if __name__ == '__main__': v = sys.argv; again(v[1], v[2].split(','), v[3]) if '--again' in v else main(v[1], v[2].split(','), int(v[3]), int(v[4]), v[5], '--shapes' in v)
