"""python3 ship.py [name …] : what is baked goes to the place (world/b), and the pictures it wears that are not there yet (world). By the first letters of its name; without one the school's three sets alone:
of the streets' sets only some are still in use (../README.md), and out/ holds them all"""
import os, gzip, struct, json, shutil, glob, sys
O, W, T = '/home/claude/nbn/out', '/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world', '/home/claude/nbn/make/tex'; os.makedirs(W + '/b', exist_ok=True); pics = set(); tot = 0; sets = []; ONLY = tuple(sys.argv[1:]) or ('nbn',)
TUNE = dict(asphalt=(2.4, 2.45, 2.55), pave=(1.12, 1.14, 1.16), bark=(1.9, 2., 2.15), palmt=(.72, .70, .72), rfrond=(.76, .84, .84)); SWAP = dict(asphalt='asph2', pave='conc2')
for f in sorted(glob.glob(O + '/*.glow')):
    n = os.path.basename(f)[:-5]
    if '-' in n or not n.startswith(ONLY): continue
    P = [f'{O}/{n}.glow'] + [f'{O}/{n}-{h}.{e}' for h in ('sang', 'chieu', 'toi') for e in ('glow', 'webp')]
    if not all(os.path.exists(p) for p in P): print('not whole yet:', n); continue
    b = gzip.decompress(open(f, 'rb').read()); k = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + k]); s = 0
    for m in h['mats']:
        if m['id'].split('#')[0] in SWAP: m['map'] = SWAP[m['id'].split('#')[0]]
    for m in h['mats']: pics |= {m[q] for q in ('map', 'nmap', 'emap', 'rmap') if m.get(q)}
    for m in h['mats']:                                                          # what the street's own pictures say of a colour, said after the light was made (it is not in the light)
        if m['id'].split('#')[0] in TUNE: m['color'] = [round(c * t, 4) for c, t in zip(m.get('color') or [1, 1, 1], TUNE[m['id'].split('#')[0]])]
    j = json.dumps(h, separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-(8 + len(j)) % 8); shapes = gzip.compress(b[:4] + struct.pack('<I', len(j)) + j + b[8 + k:], 9, mtime=0); q0 = f'{W}/b/{n}.glow'
    if not os.path.exists(q0) or open(q0, 'rb').read() != shapes: open(q0, 'wb').write(shapes)
    s += len(shapes)
    for p in P[1:]:
        q1 = W + '/b/' + os.path.basename(p); s += os.path.getsize(p)
        if not os.path.exists(q1) or open(p, 'rb').read() != open(q1, 'rb').read(): shutil.copy(p, q1)
    q = sum(m['ni'] for m in h['meshes']) // 3; d = sum(m['ni'] for m in h['meshes'] if m['zone'] == 'd') // 3; sets.append((n, round(s / 1e6, 2), q, d, len(h['meshes']))); tot += s
for f in glob.glob(O + '/*.net'):
    if os.path.basename(f).startswith(ONLY): shutil.copy(f, W + '/b/'); tot += os.path.getsize(f)
new = [p for p in sorted(pics) if not os.path.exists(f'{W}/{p}.webp')]; ps = 0
for p in sorted(pics):
    a, b = f'{T}/{p}.webp', f'{W}/{p}.webp'
    if not os.path.exists(b) or (p.startswith('b_') or p in open('/home/claude/nbn/mypics.txt').read().split()) and open(a, 'rb').read() != open(b, 'rb').read(): shutil.copy(a, b)
    if p in open('/home/claude/nbn/mypics.txt').read().split(): ps += os.path.getsize(b)
for s in sets: print(*s)
print('sets', round(tot / 1e6, 1), 'MB; pictures of mine', round(ps / 1e6, 2), 'MB; new now:', new)
