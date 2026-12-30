"""python3 regroup.py <old bake> <new bake> chung,trong,… [sang,chieu,toi]: sets whose shapes are what they were, written in another order (glowpack.py: kin) — the light on their corners is put in that order, the page of light and the head stay as they are"""
import sys, os, json, gzip, struct, shutil; sys.path.insert(0, '/home/claude/sch/make')
import numpy as np, sets, sol, smats
from glowpack import Place, put, steps
from bake import PW, SC, Zone, M
def read(f): b = gzip.decompress(open(f, 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n]), b[8 + n:]
def back(a, n, c): z = np.frombuffer(a, np.uint8, n * c).reshape(c, n); return np.cumsum(((z >> 1) ^ (-(z & 1).astype(np.int8)).view(np.uint8)).astype(np.uint8), 1, dtype=np.uint8).T
if __name__ == '__main__':
    src, dst, names = sys.argv[1:4]; hours = (sys.argv[4] if len(sys.argv) > 4 else 'sang,chieu,toi').split(','); os.makedirs(dst, exist_ok=True)
    for name in names.split(','):
        [M[q].update(even=True) for q in smats.EVEN]; m = sol.apart(sets.ALL[name]().done(), name); z = Zone() if name == 'trong' else None; a, b = (Place(m, M, '/home/claude/sch/tex', PW[name], 4096, SC[name], z, apart=q, fine=sets.FINE.get(name)) for q in (True, False))
        h0, d0 = read(f'{src}/{name}.glow'); assert h0['nv'] == a.nv, (name, h0['nv'], a.nv); b.shapes(f'{dst}/{name}.glow', Zone.heads if z else (), dict()); at = np.full(len(m['P']), -1); at[a.vsrc] = np.arange(a.nv); at = at[b.vsrc]; assert (at >= 0).all()
        if os.path.exists(f'{src}/solids-{name}.json'): shutil.copy(f'{src}/solids-{name}.json', dst)
        for h in hours:
            f = f'{src}/{name}-{h}.glow'
            if not os.path.exists(f): continue
            head, d = read(f); v = back(d, a.nv, 3); put(f'{dst}/{name}-{h}.glow', head, [steps(v[at])]); shutil.copy(f'{src}/{name}-{h}.webp', dst); print(name, h, os.path.getsize(f) // 1000, '->', os.path.getsize(f'{dst}/{name}-{h}.glow') // 1000, 'kB', flush=True)
