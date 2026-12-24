"""python3 solids.py folder : what stops him round the lake, out of what each script noted beside its shapes (<name>.solids.json), into places/ha-noi/bo-ho/solids.js"""
import sys, os, json, glob; HERE = os.path.dirname(os.path.abspath(__file__)); o = {}
for f in sorted(glob.glob(sys.argv[1] + '/*.solids.json')):
    q = [v for v in json.load(open(f)) if v[4] - v[1] > .2]                                            # (what is flat only keeps the lines of the strollers off: strolls.py)
    if q: o[os.path.basename(f)[:-12]] = q
t = '/* written by data/bo-ho/make/solids.py: what nobody walks through round the lake, [x0, y0, z0, x1, y1, z1] in the region\'s metres, by what it belongs to */\nexport const SOLIDS = {\n' + ''.join(f"  '{k}': {json.dumps(v, separators=(',', ':'))},\n" for k, v in o.items()) + '};\n'
open(os.path.join(HERE, '..', '..', '..', 'bo-ho', 'solids.js'), 'w').write(t); print({k: len(v) for k, v in o.items()}, len(t))
