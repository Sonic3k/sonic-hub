"""python3 nhship.py: the sets baked into out/w, their pictures and what stops the walker, into the place"""
import sys, os, json, gzip, math, struct, shutil, glob, cv2; W = '/home/claude/sonic-hub/sonic-hub-world/'; OUT = '/home/claude/nh/make/out/'; TEX = '/home/claude/nh/make/tex/'
OTHERS = {'concrete', 'concrete_n', 'tin', 'tin_n'}
def head(f): b = gzip.open(f).read(); return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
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
        if rough and p.endswith('_n'):                                       # (how rough a thing is, half as fine as what it shows: it is seldom looked at from a hand's breadth, and a telephone holds only so much)
            im = cv2.imread(f, cv2.IMREAD_UNCHANGED); max(im.shape[:2]) >= 1000 and cv2.imwrite(g, cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 92])
        q += os.path.getsize(g)
    print(dst.split('sonic-hub-world/')[1], len(sets), 'sets', round(n / 1e6, 2), 'MB,', len(P), 'pictures', round(q / 1e6, 2), 'MB')
INDOORS = ('living', 'dining', 'entry', 'kitchen', 'corner', 'piano', 'parents', 'closet', 'bath')
def opener(f, share=.30):
    """by day an eye that looks from a dim room toward its window shuts less than a camera would: in each room the four sides are drawn that much of the way to their middle"""
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n])
    for z in INDOORS: e = h['eye'][z]; m = math.exp(sum(math.log(v) for v in e) / 4); h['eye'][z] = [float('%.3g' % (v * (m / v) ** share)) for v in e]
    j = json.dumps(h, separators=(',', ':')).encode(); assert len(j) <= n, (f, len(j), n); open(f, 'wb').write(gzip.compress(b[:8] + j + b' ' * (n - len(j)) + b[8 + n:], 9, mtime=0))
if __name__ == '__main__':
    T = lambda n: os.path.getmtime(OUT + f'w/nha-{n}.glow'); ALL = ('trong', 'moi', 'he14', 'n16', 'n19', 'n23'); PH = [p for p in ALL if all(T(f'{p}-{h}') >= T(p) for h in ('sang', 'chieu', 'toi'))]; len(PH) < 6 and print('still being made:', set(ALL) - set(PH)); ship(OUT + 'w', W + 'places/nang-huong/world', ['nha-' + p for p in PH] + ['ngoai13', 'ngoai14', 'ngoai15', 'ngoai19'], True); [opener(W + f'places/nang-huong/world/nha-{p}-{h}.glow') for p in PH for h in ('sang', 'chieu') if os.path.exists(OUT + f'w/nha-{p}-{h}.glow')]; ship(OUT + 'b', W + 'places/ha-noi/world/b', ['nh-ngo', 'nh-san', 'nh-toa', 'nh-tau'])
    S = {p: json.load(open(OUT + f'w/solids-{p}.json')) for p in PH}
    for p in ('trong', 'moi', 'he14', 'n16', 'n19', 'n23'): S.setdefault(p, S.get('he14') or [])
    open(W + 'places/nang-huong/solids.js', 'w').write('/* What cannot be walked through, by time: boxes [x0, y0, z0, x1, y1, z1] (written by data/make/nhship.py). */\nexport const SOLIDS = {\n' + ''.join(f'  {p}: {json.dumps([[round(v, 2) for v in q] for q in b], separators=(",", ":"))},\n' for p, b in S.items()) + '};\n')
