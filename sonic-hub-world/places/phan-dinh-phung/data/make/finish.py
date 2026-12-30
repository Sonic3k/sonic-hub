"""python3 finish.py <bake> <sets> <hours>: the page of light as it was kept in plain numbers (glowpack.py: write), what lies hidden taken from beside it (bake.py: behind), written once more"""
import sys; A_ = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, '/home/claude/sch/make')
from bake import *
O, names, hours = A_[0], A_[1].split(','), A_[2].split(',')
for name in names:
    m = sol.apart(sets.ALL[name]().done(), name); pl = Place(m, M, '/home/claude/sch/tex', PW[name], 4096, SC[name], None, fine=sets.FINE[name]); q = light.hour('sang', True); pl.scene(q['sun'], q['sky'], [], (), 0); pl.tri = pl.sc.cover(pl.W, pl.H)
    for h in hours:
        b = f'{O}/{name}-{h}'; import gzip, struct; d = gzip.decompress(open(b + '.glow', 'rb').read()); top = json.loads(d[8:8 + struct.unpack('<I', d[4:8])[0]])['scale']; im = behind(pl, np.load(b + '-page.npy')); np.save(b + '-page.npy', im); save_page(b + '.webp', im, top, 88, pl.fine); print(name, h, os.path.getsize(b + '.webp') // 1000, 'kB', flush=True)
