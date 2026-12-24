"""python3 gather.py <folder of baked sets> <place>/world : the sets into a place's world, with the pictures its materials wear ($TEX) as webp"""
import sys, os, json, struct, glob, shutil, gzip, cv2
src, out = sys.argv[1:3]; TEX = os.environ.get('TEX', '/home/claude/vb/make/tex'); need = set(); os.makedirs(out, exist_ok=True)
def head(f):
    b = open(f, 'rb').read()
    if b[:2] == b'\x1f\x8b': b = gzip.decompress(b)
    i = b.find(b'{'); return json.JSONDecoder().raw_decode(b[i:].decode('utf8', 'ignore'))[0]
for f in glob.glob(src + '/*.glow') + glob.glob(src + '/*.webp'):
    shutil.copy(f, out)
    if f.endswith('.glow') and not os.path.basename(f)[:-5].endswith(('-sang', '-chieu', '-toi')):
        for m in head(f)['mats']: need |= {m[k] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
n = 0
for q in sorted(need):
    f = next((g for g in (os.path.join(TEX, q + e) for e in ('.png', '.webp', '.jpg')) if os.path.exists(g)), None)
    if not f: print('missing', q); continue
    im = cv2.imread(f, cv2.IMREAD_UNCHANGED); cv2.imwrite(os.path.join(out, q + '.webp'), im, [cv2.IMWRITE_WEBP_QUALITY, 90 if q.endswith('_n') else 84]); n += os.path.getsize(os.path.join(out, q + '.webp'))
print(len(need), 'pictures', round(n / 1e6, 2), 'MB')
