"""python3 ship.py <folder of the bake> <place's folder>: what the page needs of the school's sets — shapes, light, and the pictures they wear — goes into <place>/world; pictures no set names any more go"""
import sys, os, json, gzip, struct, shutil, glob
from PIL import Image
src, dst = sys.argv[1:3]; W = dst + '/world'; TEX = '/home/claude/sch/tex'; os.makedirs(W, exist_ok=True)
SETS = ('chung', 'cay', 'trong', 'xua', 'xe', 'cu', 'dang', 'moi'); keep = set(); pics = {'poster05a', 'poster05b'}
def head(f): b = gzip.open(f).read(); assert b[:4] == b'GLOW', f; return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
for n in SETS:
    h = head(f'{src}/{n}.glow')
    for m in h['mats']: pics |= {m[k] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
    for f in glob.glob(f'{src}/{n}.glow') + glob.glob(f'{src}/{n}-*.glow') + glob.glob(f'{src}/{n}-*.webp'): shutil.copy(f, W); keep.add(os.path.basename(f))
for f in glob.glob(f'{src}/sol-*.webp'): shutil.copy(f, W); keep.add(os.path.basename(f))          # the sun on the level ground, one picture for all the sets of a time (sol.py)
# pictures drawn finer than anybody comes close enough to see, and so written smaller here (light was reckoned from the fine ones): longest side, quality
LESS = dict(tilered=(1024, 82), tileold=(1024, 82), bark_n=(768, 72), concrete_n=(768, 72), plank_n=(1536, 66), asphalt=(1024, 60), stagefl=(1024, 74), twigs=(2048, 66), steppic=(1536, 80), barebrick=(2048, 74), slabs=(2048, 78), slabpatch=(1024, 72))
for p in sorted(pics):
    if p in LESS: im = Image.open(f'{TEX}/{p}.webp'); k = LESS[p][0] / max(im.size); im = im.resize([round(v * k) for v in im.size], Image.LANCZOS) if k < 1 else im; im.save(f'{W}/{p}.webp', quality=LESS[p][1], method=6, use_sharp_yuv=True, exact=True)
    else: shutil.copy(f'{TEX}/{p}.webp', W)
    keep.add(p + '.webp')
for f in os.listdir(W):
    if f not in keep: os.remove(f'{W}/{f}')
t = sum(os.path.getsize(f'{W}/{f}') for f in keep); print(len(keep), 'files,', len(pics), 'pictures', round(sum(os.path.getsize(f'{W}/{p}.webp') for p in pics) / 1e6, 2), 'MB, all', round(t / 1e6, 2), 'MB')
