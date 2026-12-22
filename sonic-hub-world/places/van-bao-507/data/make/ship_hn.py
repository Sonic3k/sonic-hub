"""python3 ship_hn.py [folders]: puts the estate's sets where the site takes them from, with the pictures they wear and what the walker cannot pass"""
import json, gzip, struct, glob, os, shutil, sys
ONLY = '--solids' in sys.argv; sys.argv = [a for a in sys.argv if a[:2] != '--']; SRC = sys.argv[1:] or ['/home/claude/vb/out/hn', '/home/claude/vb/out/hn2']; place = '/home/claude/sonic-hub/sonic-hub-world/places/ha-noi'; dst = place + '/world'; os.makedirs(dst, exist_ok=True); need = set(); made = set()
for f in [] if ONLY else sorted({os.path.basename(q): q for d in SRC for q in glob.glob(d + '/*')}.values()):      # (a later folder's file stands for an earlier one's of the same name)
    b = os.path.basename(f)
    if b.endswith('.json'): continue
    shutil.copy(f, dst); made.add(b)
    if b.endswith('.glow') and '-' not in b: r = gzip.open(f).read(); n = struct.unpack('<I', r[4:8])[0]; h = json.loads(r[8:8 + n]); need |= {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
for t in sorted(need):
    p = f'/home/claude/vb/make/tex/{t}.webp'; shutil.copy(p, dst) if os.path.exists(p) else print('no picture', t); made.add(t + '.webp')
for f in [] if ONLY else glob.glob(dst + '/*'):
    if os.path.basename(f) not in made and not f.endswith('.json'): os.remove(f)
o = '/* What the walker cannot go through in the block, written with its shapes (data/make/ship_hn.py): [x0, y0, z0, x1, y1, z1] in metres. */\nexport const SOLIDS = {\n'
for n in ('fifth', 'lower', 'far'):
    s = json.load(open(f'/home/claude/vb/out/solids-{n}.json')); o += f'  {n}: [\n' + ''.join('    ' + ', '.join(json.dumps(q) for q in s[i:i + 5]) + ',\n' for i in range(0, len(s), 5)) + '  ],\n'
open(place + '/solids.js', 'w').write(o + '};\n'); print(len(need), 'pictures', round(sum(os.path.getsize(f) for f in glob.glob(dst + '/*')) / 1e6, 2), 'MB', {n: round(os.path.getsize(dst + f'/{n}.webp') / 1e3) for n in sorted(need) if os.path.exists(dst + f'/{n}.webp') and os.path.getsize(dst + f'/{n}.webp') > 90e3})
