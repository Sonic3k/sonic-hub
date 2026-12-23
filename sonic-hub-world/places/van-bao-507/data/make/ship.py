"""python3 ship.py: puts the made files of the flat (its sets, what is laid over them) where the site takes them from, through refit.py"""
import glob, os, shutil, refit
SRC = [f'/home/claude/vb/out/{w}' for w in ('w2', 'w3', 'w4')]; dst = '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/world'; os.makedirs(dst, exist_ok=True); need, made = set(), set()
for n, h, hs in refit.flats(SRC, dst): made |= {f'{n}.glow'} | {f'{n}-{k}.{x}' for k in hs for x in ('glow', 'webp')}; need |= {m[k] for m in h['mats'] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
for t in sorted(need):
    p = f'/home/claude/vb/make/tex/{t}.webp'; shutil.copy(p, dst) if os.path.exists(p) else print('no picture', t); made.add(t + '.webp')
for f in glob.glob(dst + '/*'):
    if os.path.basename(f) not in made: os.remove(f)
print(len(need), 'pictures', round(sum(os.path.getsize(f) for f in glob.glob(dst + '/*')) / 1e6, 2), 'MB', sorted(b for b in made if b.endswith('.glow') and b.count('-') == 1))
