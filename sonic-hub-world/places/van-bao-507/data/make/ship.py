"""python3 ship.py: puts the made files of the flat (its sets, what is laid over them) where the site takes them from"""
import json, gzip, struct, glob, os, shutil
src = '/home/claude/vb/out/world'; dst = '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/world'; os.makedirs(dst, exist_ok=True); need, made = set(), set()
for f in sorted(glob.glob(src + '/flat-*') + glob.glob(src + '/desk-*')):
    b = os.path.basename(f)
    if b.endswith('.json'): continue
    shutil.copy(f, dst); made.add(b)
    if b.endswith('.glow') and b.count('-') == 1: r = gzip.open(f).read(); n = struct.unpack('<I', r[4:8])[0]; h = json.loads(r[8:8 + n]); need |= {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
for t in sorted(need):
    p = f'/home/claude/vb/make/tex/{t}.webp'; shutil.copy(p, dst) if os.path.exists(p) else print('no picture', t); made.add(t + '.webp')
for f in glob.glob(dst + '/*'):
    if os.path.basename(f) not in made: os.remove(f)
print(len(need), 'pictures', round(sum(os.path.getsize(f) for f in glob.glob(dst + '/*')) / 1e6, 2), 'MB', sorted(b for b in made if b.endswith('.glow') and b.count('-') == 1))
