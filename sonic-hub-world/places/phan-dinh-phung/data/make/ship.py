"""python3 ship.py <folder of the bake> <place's folder>: what the page needs of the school's sets — shapes, light, and the pictures they wear — goes into <place>/world; pictures no set names any more go"""
import sys, os, json, gzip, struct, shutil, glob
src, dst = sys.argv[1:3]; W = dst + '/world'; TEX = '/home/claude/sch/tex'; os.makedirs(W, exist_ok=True)
SETS = ('chung', 'cay', 'trong', 'xua', 'xe', 'cu', 'dang', 'moi'); keep = set(); pics = {'poster05a', 'poster05b'}
def head(f): b = gzip.open(f).read(); assert b[:4] == b'GLOW', f; return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
for n in SETS:
    h = head(f'{src}/{n}.glow')
    for m in h['mats']: pics |= {m[k] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
    for f in glob.glob(f'{src}/{n}.glow') + glob.glob(f'{src}/{n}-*.*'): shutil.copy(f, W); keep.add(os.path.basename(f))
for f in glob.glob(f'{src}/sol-*.webp'): shutil.copy(f, W); keep.add(os.path.basename(f))          # the sun on the level ground, one picture for all the sets of a time (sol.py)
for p in sorted(pics): shutil.copy(f'{TEX}/{p}.webp', W); keep.add(p + '.webp')
for f in os.listdir(W):
    if f not in keep: os.remove(f'{W}/{f}')
t = sum(os.path.getsize(f'{W}/{f}') for f in keep); print(len(keep), 'files,', len(pics), 'pictures', round(sum(os.path.getsize(f'{W}/{p}.webp') for p in pics) / 1e6, 2), 'MB, all', round(t / 1e6, 2), 'MB')
