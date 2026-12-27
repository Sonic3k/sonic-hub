"""python3 kitadd.py part,part … : parts of mods.py the kit does not have yet (or has, by the same name: they are put in the place of the old ones), baked alone and laid behind what is there; of the rest nothing changes but that its sheets
are packed once more. kitbake.py makes the whole kit anew instead, for which every part has to be traced again. → ../../../world/city/kit.json, kit.bin, kit.webp, kit-mask.webp, kit-night.webp, kit-light.webp
python3 kitadd.py --see part,part … : pictures of them alone (capture.py) → /tmp/parts.jpg"""
import sys, os, types, json, gzip, struct, numpy as np, cv2; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CITY = HERE + '/../../../world/city/'; WORK = os.environ.setdefault('KIT', '/home/claude/hn/kit').rstrip('/') + '/'; ESTATE = '/home/claude/vb/make'
sys.path[:0] = [HERE, ESTATE, '/home/claude/vb/rt2', '/home/claude/vb/sfm']
if not os.path.exists(ESTATE + '/pic/quarter.json'):                                # (mods.py takes a function and some stuffs from the estate's neighbours, which open pictures of theirs as they load: here those lines alone)
    s = open(ESTATE + '/quarter.py').read(); cut = lambda a, b: s[s.index(a):s.index(b)] + '\n'; m = types.ModuleType('quarter'); exec('import numpy as np, plants, mats\nfrom kit import *\nM = mats.M\n' + cut('M.update(plants.MATS)', '\nC_STR') + cut('def skin(', '\nX0 ='), m.__dict__); sys.modules['quarter'] = m; sys.modules['block32'] = types.ModuleType('block32')
    m.M.update(limefresh=dict(map='limefresh', nmap='lime_n', color='#ffffff', tile=[2.02, 2.02], rough=.9, nk=.55), louv=dict(map='louvre', nmap='louvre_n', color='#ffffff', tile=[.5, .5], rough=.5, nk=.9), brick=dict(map='brick', nmap='lime_n', color='#ffffff', tile=[.86, .54], rough=.9, nk=.4))
import kitbake as K
def unpack(f):
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; j = json.loads(b[8:8 + n]); T = dict(pos=(np.int16, 3), nor=(np.int8, 3), uv=(np.int16, 2), luv=(np.uint16, 2), col=(np.uint8, 4), own=(np.uint8, 4), idx=(np.uint16, 3))
    return {k: np.frombuffer(b, T[k][0], size, 8 + n + at).reshape(-1, T[k][1]).copy() for k, (at, size) in j['at'].items()}
def pack(A, f):
    b = bytearray(); at = {}
    for k in ('pos', 'nor', 'uv', 'luv', 'col', 'own', 'idx'): b.extend(b'\0' * (-len(b) % 4)); at[k] = [len(b), int(A[k].size)]; b.extend(np.ascontiguousarray(A[k]).tobytes())
    j = json.dumps(dict(at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open(f, 'wb').write(gzip.compress(b'HNK1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0))
def main():
    a = [x for x in sys.argv[1:] if x[:2] != '--']; names = a[0].split(','); os.makedirs(WORK, exist_ok=True)
    if '--see' in sys.argv: import capture; os.makedirs('/home/claude/vb/sheets/h', exist_ok=True); capture.show(names); os.replace('/home/claude/vb/sheets/h/mods.jpg', '/tmp/parts.jpg'); return
    K.pictures_there(); K.tops(); K.EXTRA = {}; K.pictures(names)
    try: K.near(names)
    except cv2.error: pass                                                         # (last of all it lays the sheet of what the shapes wear: that one stays as it is, and its pictures need not be there)
    new = json.load(open(WORK + 'near.json')); kit = json.load(open(CITY + 'kit.json')); C, PER = kit['cell'], kit['per']
    old = [m['n'] for m in kit['mods']]; place = [old.index(n) if n in old else None for n in names]; n = len(old)
    for i, p in enumerate(place):
        if p is None: place[i] = n; n += 1
    rows = -(-n // PER)
    for f, s, q in (('kit.webp', C, 86), ('kit-mask.webp', C, 76), ('kit-night.webp', C // 2, 80)):
        o = np.array(Image.open(CITY + f).convert('RGB')); w = np.array(Image.open(WORK + f).convert('RGB')); g = np.zeros((rows * s, PER * s, 3), np.uint8); g[:o.shape[0]] = o[:rows * s]
        for i, p in enumerate(place): r, c = divmod(p, PER); R, D = divmod(i, PER); g[r * s:(r + 1) * s, c * s:(c + 1) * s] = w[R * s:(R + 1) * s, D * s:(D + 1) * s]
        Image.fromarray(g).save(CITY + f, quality=q, method=6)
    A, B = unpack(CITY + 'kit.bin'), unpack(WORK + 'kit.bin'); lo, ln = (np.array(Image.open(d + 'kit-light.webp').convert('RGB')) for d in (CITY, WORK)); H1, H2 = lo.shape[0], ln.shape[0]; H = H1 + H2
    for X, o, h in ((A, 0, H1), (B, H1, H2)): on = X['luv'][:, 1] < 65535; X['luv'][on, 1] = np.round((X['luv'][on, 1] / 65535. * h + o) / H * 65535).clip(0, 65500)
    nv, ni = len(A['pos']), A['idx'].size; pack({k: np.concatenate([A[k], B[k]]) for k in A}, CITY + 'kit.bin'); Image.fromarray(np.vstack([lo, ln])).save(CITY + 'kit-light.webp', quality=90, method=6)
    for name, p in zip(names, place):
        md = K.MODS[name]; b = getattr(K.shape(name), 'board_', None); r = new['rng'][name]; e = dict(n=name, k=md['kind'], w=md['w'], h=md['h'], t=md['tags'], sign=[round(float(v), 3) for v in b] if b else None, at=[r[0] + nv, r[1], r[2] + ni, r[3]])
        if p < len(kit['mods']): kit['mods'][p] = e
        else: kit['mods'].append(e)
    kit['page'] = [lo.shape[1], H]; json.dump(kit, open(CITY + 'kit.json', 'w'), separators=(',', ':')); print(len(kit['mods']), 'parts;', {f: os.path.getsize(CITY + f) for f in ('kit.json', 'kit.bin', 'kit.webp', 'kit-mask.webp', 'kit-night.webp', 'kit-light.webp')})
if __name__ == '__main__': main()
