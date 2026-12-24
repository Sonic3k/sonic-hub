"""python3 solids_js.py <folder of the bake> <place's folder>: what the walker cannot go through, set by set"""
import json, sys; src, dst = sys.argv[1:3]; o = '/* What the walker cannot go through, written with the shapes (data/make/bake.py): [x0, y0, z0, x1, y1, z1] in metres. */\nexport const SOLIDS = {\n'
for n in ('chung', 'cay', 'trong', 'xua', 'xe', 'cu', 'dang', 'moi'):
    s = json.load(open(f'{src}/solids-{n}.json')); o += f'  {n}: [\n' + ''.join('    ' + ', '.join(json.dumps(q) for q in s[i:i + 5]) + ',\n' for i in range(0, len(s), 5)) + '  ],\n'
open(dst + '/solids.js', 'w').write(o + '};\n')
