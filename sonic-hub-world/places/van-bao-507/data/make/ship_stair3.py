"""python3 ship_stair3.py <site folder> : the home at staircase 3 (bake_stair3.py) to where the site takes it from, with the pictures it wears"""
import sys, os, glob, shutil, refit
src, dst = '/home/claude/vb/out/stair3', sys.argv[1] + '/places/cau-thang-3/world'; os.makedirs(dst, exist_ok=True); [os.remove(f) for f in glob.glob(dst + '/*')]
h, b = refit.load(src + '/nha.glow'); need = {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
for f in glob.glob(src + '/nha*'): shutil.copy(f, dst)
for t in sorted(need): p = f'/home/claude/vb/make/tex/{t}.webp'; shutil.copy(p, dst) if os.path.exists(p) else print('no picture', t)
print(len(need), 'pictures', round(sum(os.path.getsize(f) for f in glob.glob(dst + '/*')) / 1e6, 2), 'MB', sorted((round(os.path.getsize(f) / 1e3), os.path.basename(f)) for f in glob.glob(dst + '/*'))[-8:])
