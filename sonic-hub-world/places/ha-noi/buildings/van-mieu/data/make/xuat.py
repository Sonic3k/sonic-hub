"""python3 xuat.py: what the page fetches of the temple → places/ha-noi/world/b/: the sets that are ready, the pictures they wear, the net, the trees"""
import sys, os, json, gzip, shutil, glob, struct; sys.path.insert(0, '/home/claude/vm/make')
from canh import *; import cay, numpy as np
OUT, TO = os.environ.get('OUT', '/home/claude/vm/out'), '/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/b/'
os.makedirs(TO, exist_ok=True); pics = set(); n = 0
HO = ('well', 'san', 'hocsan', 'yard', 'court2', 'court1', 'tien', 'vuon', 'ho'); KO, KI = float(os.environ.get('KO', .70)), float(os.environ.get('KI', .6))
def mat(f, to):
    """the light of `vm` says how far an eye opens in each part of the temple (bake.py: eyes); out of doors half that, so that it agrees with the streets round it (engine/city/city.js: eyeAt)"""
    b = gzip.open(f).read(); k = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + k]); lo, hi = {'sang': (.070, .23), 'chieu': (.055, .16), 'toi': (.10, 2.3)}[f.split('-')[-1][:-5]]; h['eye'] = {q: [round(min(hi, max(lo, v * KO * (1.5 if hi > 1 and q in ('ho', 'vuon') else 1))) if q in HO else v * KI, 3) for v in e] for q, e in h['eye'].items()}; j = json.dumps(h, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    with open(to, 'wb') as o: o.write(gzip.compress(b[:4] + struct.pack('<I', len(j)) + j + b[8 + k:], 9, mtime=0))
for f in sorted(glob.glob(OUT + '/vm*')): (mat(f, TO + os.path.basename(f)) if os.path.basename(f) in ('vm-sang.glow', 'vm-chieu.glow', 'vm-toi.glow') else shutil.copy2(f, TO)); n += os.path.getsize(f)
for f in glob.glob(TO + 'vm*.glow'):
    if any(f.endswith(f'-{h}.glow') for h in ('sang', 'chieu', 'toi')): continue
    b = gzip.open(f).read(); k = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + k]); [pics.update(m[q] for q in ('map', 'nmap') if m.get(q)) for m in h['mats']]
for p in sorted(pics): shutil.copy2(f'/home/claude/vm/make/tex/{p}.webp', TO); n += os.path.getsize(TO + p + '.webp')
rows = cay.loai(json.load(open('/home/claude/vm/make/cay.json'))); A, B = [], []
P = np.array([[q[0], q[1], .40 * q[3] + 1.2] for q in rows], float)                      # (where each stands, how wide its crown is)
for i, (u, v, k, h, r) in enumerate(rows):
    x, z = spot(u, v); q = [round(x, 2), round(z, 2), int(k), h, r]; d = np.hypot(P[:, 0] - u, P[:, 1] - v); near = np.maximum(0, 1 - d / (P[:, 2] + P[i, 2])) * np.clip((P[:, 2] / P[i, 2]) ** 2, .3, 1.6); near[i] = 0; c = min(float(near.sum()), 3.)
    q += [round(.80 - .17 * c, 2), round(.62 - .165 * c, 2), .16]; (B if v < -44 else A).append(q)
json.dump(A, open(TO + 'vm-cay.json', 'w'), separators=(',', ':')); json.dump(B, open(TO + 'vm-cay-ho.json', 'w'), separators=(',', ':')); print(len(pics), 'pictures,', len(A), '+', len(B), 'trees,', round(n / 1e6, 1), 'MB in all')
