"""python3 moc_ship.py <folder of the bake> <places/ha-noi/world/b> [brighter [sets]]: the landmarks' sets (or those named) and the pictures they wear, those no larger than a wall seen from the pavement asks for. brighter: the hours' light times that, to lie level with the city's own (its light knows no shade of trees)"""
import sys, os, json, gzip, struct, shutil, glob, cv2; sys.path[:0] = ['/home/claude/moc/make', '/home/claude/sch/make']; import moc
src, W = sys.argv[1:3]; k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; only = sys.argv[4].split(',') if len(sys.argv) > 4 else list(moc.SETS); os.makedirs(W, exist_ok=True); pics = set(); t = 0; KEEP = dict(rose=640, tablet=640, openwork=768, km_bang=1536, km_kinh=1024, km_kinh_e=512, oldbrick=1024, rubble=896, ashlar=896)
def read(f): b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; return b[:4], json.loads(b[8:8 + n]), b[8 + n:]
def write(f, m, h, d):
    j = json.dumps(h, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4)
    with open(f, 'wb') as o:
        with gzip.GzipFile(fileobj=o, mode='wb', compresslevel=9, mtime=0) as g: g.write(m + struct.pack('<I', len(j)) + j + d)
for n in only:
    m, h, d = read(f'{src}/{n}.glow'); shutil.copy(f'{src}/{n}.glow', W); pics |= {q[a] for q in h['mats'] for a in ('map', 'nmap', 'rmap', 'emap') if q.get(a)}; t += os.path.getsize(f'{W}/{n}.glow')
    for f in [f'{src}/{n}-{h}.glow' for h in ('sang', 'chieu', 'toi')]:
        m, h, d = read(f); h['scale'] = round(h['scale'] * k, 4); g = f'{W}/{os.path.basename(f)}'; write(g, m, h, d); w = f[:-5] + '.webp'; shutil.copy(w, W); t += os.path.getsize(g) + os.path.getsize(w)
for p in sorted(pics):
    im = cv2.imread(f'/home/claude/moc/tex/{p}.webp', cv2.IMREAD_UNCHANGED); q = KEEP.get(p, 512); s = q / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im; cv2.imwrite(f'{W}/{p}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 84]); t += os.path.getsize(f'{W}/{p}.webp')
print(round(t / 1e6, 2), 'MB;', len(pics), 'pictures:', ' '.join(sorted(pics)))
