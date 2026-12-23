"""python3 solids_js.py: what the walker cannot go through in the flat, from the shapes of every set → solids.js"""
import json, os
OUT = '/home/claude/vb/out/'; SETS = ['2008', '2009', '2012', '2013']; TO = '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/solids.js'
# where a man turns his shoulder and slips by (film 3:46–3:58: between the bed's corner and the chair, past the fan to the balcony door): these give way a little
EASE = {(6.66, 2.08): (0, 0, -.26, 0), (8.405, 2.235): (.115, .055, 0, 0), (8.4, 2.86): (.09, 0, 0, 0), (9.401, .999): (.12, .07, -.08, -.06),
        (6.82, 6.06): (0, .1, -.1, 0), (7.998, 3.752): (.06, 0, -.06, -.15)}                 # … and between her bed and the fan to the piano
def ease(b):
    d = EASE.get((round(b[0], 3), round(b[5], 3))); return tuple(round(v, 3) for v in ((b[0] + d[0], b[1], b[2] + d[1], b[3] + d[2], b[4], b[5] + d[3]) if d else b))
S = {y: [ease(b) for b in json.load(open(f'{OUT}solids-{y}.json'))] for y in SETS if os.path.exists(f'{OUT}solids-{y}.json')}
every = [b for b in S['2013'] if all(b in s for s in S.values())]
row = lambda l: ''.join('    ' + ', '.join(json.dumps(b) for b in l[i:i + 5]) + ',\n' for i in range(0, len(l), 5))
t = '/* What the walker cannot go through in the flat, written with its shapes: [x0, y0, z0, x1, y1, z1] in metres. `home` stands in\n   every set of rooms, the rest in the set it is named after. */\nexport const SOLIDS = {\n  home: [\n' + row([list(b) for b in every]) + '  ],\n'
for y, s in S.items(): t += f'  {y}: [\n' + row([list(b) for b in s if b not in every]) + '  ],\n'
open(TO, 'w').write(t + '};\n'); print(len(every), {y: len(s) - len(every) for y, s in S.items()})
