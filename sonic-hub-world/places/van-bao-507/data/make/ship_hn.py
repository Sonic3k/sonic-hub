"""python3 ship_hn.py [folders]: puts the estate's sets where the site takes them from, with the pictures they wear and what the walker cannot pass"""
import json, glob, os, shutil, sys, refit
ONLY = '--solids' in sys.argv; sys.argv = [a for a in sys.argv if a[:2] != '--']; SRC = sys.argv[1:] or ['/home/claude/vb/out/fin', '/home/claude/vb/out/fin2']; place = '/home/claude/hn/repo/sonic-hub-world/places/ha-noi'; dst = place + '/world'; os.makedirs(dst, exist_ok=True); need = set(); made = set()
for n, h in () if ONLY else refit.estate(SRC, dst):      # (a later folder's file stands for an earlier one's of the same name; what was mended after the light was made: refit.py)
    made |= {f'{n}.glow'} | {f'{n}-{k}.{x}' for k in ('sang', 'chieu', 'toi') for x in ('glow', 'webp')}; need |= {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
for t in sorted(need):
    p = f'/home/claude/vb/make/tex/{t}.webp'; shutil.copy(p, dst) if os.path.exists(p) else print('no picture', t); made.add(t + '.webp')
for f in [] if ONLY else glob.glob(dst + '/*'):
    if os.path.isfile(f) and os.path.basename(f) not in made and not f.endswith('.json'): os.remove(f)      # (what other buildings of the city keep lies in folders of its own)
o = '/* What the walker cannot go through in the block, written with its shapes (data/make/ship_hn.py): [x0, y0, z0, x1, y1, z1] in metres. */\nexport const SOLIDS = {\n'
for n in ('fifth', 'lower', 'far'):      # (what stands in the alleys is written by waynet.py)
    s = json.load(open(f'/home/claude/vb/out/solids-{n}.json')); o += f'  {n}: [\n' + ''.join('    ' + ', '.join(json.dumps(q) for q in s[i:i + 5]) + ',\n' for i in range(0, len(s), 5)) + '  ],\n'
open(place + '/solids.js', 'w').write(o + '};\n'); print(len(need), 'pictures', round(sum(os.path.getsize(f) for f in glob.glob(dst + '/*') if os.path.isfile(f)) / 1e6, 2), 'MB', {n: round(os.path.getsize(dst + f'/{n}.webp') / 1e3) for n in sorted(need) if os.path.exists(dst + f'/{n}.webp') and os.path.getsize(dst + f'/{n}.webp') > 90e3})
