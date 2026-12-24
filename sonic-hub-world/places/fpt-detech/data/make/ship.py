"""python3 ship.py <folder of bake.py>: the shapes, the light and the pictures they wear → ../../world/ (what the page fetches); the solids → ../../solids.js"""
import sys, os, shutil, gzip, json, struct, glob, subprocess, base
src = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); to = os.path.join(here, '../../world'); os.makedirs(to, exist_ok=True); [os.remove(f) for f in glob.glob(to + '/*') if not os.path.basename(f).startswith('ngoai-')]; pics = set(); n = 0
for f in sorted(glob.glob(src + '/*.glow') + glob.glob(src + '/*.webp')):
    shutil.copy(f, to)
    if f.endswith('.glow') and not any(f.endswith(f'-{h}.glow') for h in ('sang', 'chieu', 'toi')): b = gzip.decompress(open(f, 'rb').read()); k = struct.unpack('<I', b[4:8])[0]; [pics.add(m[q]) for m in json.loads(b[8:8 + k])['mats'] for q in ('map', 'nmap', 'rmap', 'emap') if m.get(q)]
for p in sorted(pics): shutil.copy(f'{base.TEX}/{p}.webp', to)
subprocess.run([sys.executable, here + '/solids_js.py', src]); s = sum(os.path.getsize(f) for f in glob.glob(to + '/*')); print(len(pics), 'pictures;', len(os.listdir(to)), 'files,', round(s / 1e6, 1), 'MB')
