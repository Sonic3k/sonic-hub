"""python3 nhship.py: the sets baked into out/w, their pictures and what stops the walker, into the place"""
import sys, os, json, gzip, math, struct, shutil, glob, hashlib, cv2; W = '/home/claude/sonic-hub/sonic-hub-world/'; OUT = '/home/claude/nh/make/out/'; TEX = '/home/claude/nh/make/tex/'
OTHERS = {'concrete', 'concrete_n', 'tin', 'tin_n'}
SMALL = dict(mural=768, muralside=600, concrete=768, stone=768, purplesheet=768, burl=512, lilacsheet=640, jacquard=640)                # how wide, where a picture may be coarser than it was drawn (a telephone holds only so much)
def head(f): b = gzip.open(f).read(); return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
def tight(b):
    """packed as small as gzip goes (zopfli, where it is installed), and kept, so that it is done once"""
    g = OUT + 'z/' + hashlib.sha1(b).hexdigest()
    if not os.path.exists(g):
        os.makedirs(OUT + 'z', exist_ok=True)
        try: import zopfli.gzip as Z; c = Z.compress(b, numiterations=5)
        except ImportError: c = gzip.compress(b, 9, mtime=0)
        open(g, 'wb').write(c)
    return open(g, 'rb').read()
def pics(h): return {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
def ship(src, dst, sets, rough=False):
    os.makedirs(dst, exist_ok=True); P = set(); n = 0
    for s in sets:
        for f in glob.glob(f'{src}/{s}.glow') + glob.glob(f'{src}/{s}-*.glow') + glob.glob(f'{src}/{s}-*.webp'): shutil.copy(f, dst); n += os.path.getsize(f)
        if os.path.exists(f'{src}/{s}.glow'): P |= pics(head(f'{src}/{s}.glow'))
    q = 0
    for p in P:
        f = TEX + p + '.webp'; g = f'{dst}/{p}.webp'
        if p in OTHERS and dst.endswith('/b') and os.path.exists(g): continue                # (the city's other buildings wear these too, half as fine: theirs stay)
        shutil.copy(f, g)
        if p in SMALL and not dst.endswith('/b'): im = cv2.imread(f, cv2.IMREAD_UNCHANGED); k = SMALL[p] / im.shape[1]; cv2.imwrite(g, cv2.resize(im, (SMALL[p], round(im.shape[0] * k)), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 90])
        if rough and p.endswith('_n'):                                       # (how rough a thing is, half as fine as what it shows: it is seldom looked at from a hand's breadth, and a telephone holds only so much)
            im = cv2.imread(f, cv2.IMREAD_UNCHANGED); max(im.shape[:2]) >= 1000 and cv2.imwrite(g, cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 92])
        q += os.path.getsize(g)
    print(dst.split('sonic-hub-world/')[1], len(sets), 'sets', round(n / 1e6, 2), 'MB,', len(P), 'pictures', round(q / 1e6, 2), 'MB')
def squeeze(f): b = gzip.open(f).read(); open(f, 'wb').write(tight(b))
INDOORS = ('living', 'dining', 'entry', 'kitchen', 'corner', 'piano', 'parents', 'closet', 'bath')
def opener(f, share=.30):
    """by day an eye that looks from a dim room toward its window shuts less than a camera would: in each room the four sides are drawn that much of the way to their middle"""
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n])
    for z in INDOORS: e = h['eye'][z]; m = math.exp(sum(math.log(v) for v in e) / 4); h['eye'][z] = [float('%.3g' % (v * (m / v) ** share)) for v in e]
    j = json.dumps(h, separators=(',', ':')).encode(); assert len(j) <= n, (f, len(j), n); open(f, 'wb').write(tight(b[:8] + j + b' ' * (n - len(j)) + b[8 + n:]))
def lifted(f, room, by):
    """a room's eye opened wider than the light alone would have it"""
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n]); h['eye'][room] = [float('%.3g' % min(9., v * by)) for v in h['eye'][room]]; j = json.dumps(h, separators=(',', ':')).encode(); assert len(j) <= n, (f, len(j), n); open(f, 'wb').write(gzip.compress(b[:8] + j + b' ' * (n - len(j)) + b[8 + n:], 1, mtime=0))
if __name__ == '__main__':
    T = lambda n: os.path.getmtime(OUT + f'w/nha-{n}.glow'); ALL = ('trong', 'moi', 'he14', 'n16', 'n19', 'n23'); PH = [p for p in ALL if all(T(f'{p}-{h}') >= T(p) for h in ('sang', 'chieu', 'toi'))]; len(PH) < 6 and print('still being made:', set(ALL) - set(PH)); ship(OUT + 'w', W + 'places/nang-huong/world', ['nha-' + p for p in PH] + ['ngoai13', 'ngoai14', 'ngoai15', 'ngoai19'], True); [opener(W + f'places/nang-huong/world/nha-{p}-{h}.glow') for p in PH for h in ('sang', 'chieu') if os.path.exists(OUT + f'w/nha-{p}-{h}.glow')]; [lifted(W + f'places/nang-huong/world/nha-{p}-toi.glow', 'parents', 1.4) for p in PH]; [squeeze(W + f'places/nang-huong/world/nha-{p}{h}.glow') for p in PH for h in ('', '-toi')];          # (the parents' room of an evening: as bright as its two pictures of 4/7/2014 have it)
    ship(OUT + 'b', W + 'places/ha-noi/world/b', ['nh-ngo', 'nh-san', 'nh-toa', 'nh-tau'])
    S = {p: json.load(open(OUT + f'w/solids-{p}.json')) for p in PH}
    for p in ('trong', 'moi', 'he14', 'n16', 'n19', 'n23'): S.setdefault(p, S.get('he14') or [])
    open(W + 'places/nang-huong/solids.js', 'w').write('/* What cannot be walked through, by time: boxes [x0, y0, z0, x1, y1, z1] (written by data/make/nhship.py). */\nexport const SOLIDS = {\n' + ''.join(f'  {p}: {json.dumps([[round(v, 2) for v in q] for q in b], separators=(",", ":"))},\n' for p, b in S.items()) + '};\n')
