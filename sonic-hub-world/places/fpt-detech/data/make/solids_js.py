"""python3 solids_js.py <folder of bake.py>: what the walker cannot go through, from the shapes of every set → ../../solids.js"""
import json, os, sys
D = sys.argv[1]; SETS = ['sanh', 'phong', 'lop-2010', 'bao-ve-2012', 'tren', 'cangtin-2009', 'cangtin-2012']; TO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../solids.js')
row = lambda l: ''.join('    ' + ', '.join(json.dumps([round(v, 2) for v in b]) for b in l[i:i + 6]) + ',\n' for i in range(0, len(l), 6))
t = '/* What the walker cannot go through in the school, written with its shapes (data/make/solids_js.py), a list for each set of rooms: [x0, y0, z0, x1, y1, z1] in metres. */\nexport const SOLIDS = {\n'
for n in SETS: t += f"  '{n}': [\n" + row(json.load(open(f'{D}/{n}-solids.json'))) + '  ],\n'
open(TO, 'w').write(t + '};\n'); print({n: len(json.load(open(f'{D}/{n}-solids.json'))) for n in SETS})
