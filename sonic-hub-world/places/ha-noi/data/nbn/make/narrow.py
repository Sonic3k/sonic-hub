"""python3 narrow.py : what became of the plots of Liễu Giai when the street was read again off the pictures, front by front (data/city/drawn/lieu-giai.txt, doi-can-tay.txt): from 2003 on only the crossing with Đội Cấn, the middle south of
Phan Kế Bính and the flyover are still theirs. The nets lose what lies outside those rings (l310 → m310, l314 → m314), and the crossing's own trees go out of its sets: the city's stand in their places (buildings/lieu-giai/index.js: TREES).
Run once, on world/b; a second time it finds nothing to do."""
import sys, os, gzip, struct, json, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = HERE + '/../../../world/b/'; sys.path[:0] = [HERE + '/../../../../van-bao-507/data/make', HERE + '/../../city/make']
import refit as RF, halve as HV; from matplotlib.path import Path
RING = {k: np.array(json.loads(v)).reshape(-1, 2) for k, v in re.findall(r'export const (\w+) = (\[[-\d., ]*\]);', open(HERE + '/../../../buildings/plots.js').read())}
def crop(a, b, ring):
    if not os.path.exists(f'{W}{a}.net'): return print(a, 'is gone already')
    d = gzip.decompress(open(f'{W}{a}.net', 'rb').read()); n = struct.unpack('<I', d[4:8])[0]; h = json.loads(d[8:8 + n]); w, H, s = h['w'], h['h'], h['s']; c = w * H; L = [np.frombuffer(d, np.uint8, c, 8 + n + c * i).reshape(H, w).copy() for i in range(2 if h['up'] else 1)]; R = RING[ring]; P = Path(R)
    X, Z = np.meshgrid(h['x'] + (np.arange(w) + .5) * s, h['z'] + (np.arange(H) + .5) * s); on = P.contains_points(np.stack([X.ravel(), Z.ravel()], 1)).reshape(H, w)
    for q in L: q[~on] = 0
    ys, xs = np.nonzero(on); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; L = [q[y0:y1, x0:x1] for q in L]; h.update(x=h['x'] + x0 * s, z=h['z'] + y0 * s, w=int(x1 - x0), h=int(y1 - y0), up=bool(len(L) > 1 and L[1].any())); L = L if h['up'] else L[:1]
    if h.get('tall'): t = h['tall']; t['rows'] = [''.join(v if P.contains_point((t['x'] + (i + .5) * t['cell'], t['z'] + (j + .5) * t['cell'])) else 'A' for i, v in enumerate(r)) for j, r in enumerate(t['rows'])]
    j = json.dumps(h).encode(); open(f'{W}{b}.net', 'wb').write(gzip.compress(b'NETS' + struct.pack('<I', len(j)) + j + b''.join(q.tobytes() for q in L), 9, mtime=0)); print(a, '->', b, h['w'], h['h'], os.path.getsize(f'{W}{b}.net') // 1000, 'kB')
def fell(n):
    h, b = RF.load(f'{W}{n}.glow'); gone = {i for i, m in enumerate(h['mats']) if m.get('id') in ('leaves', 'bark', 'barkw')}
    if not gone: return print(n, 'has no trees of its own left')
    H = {k: RF.load(f'{W}{n}-{k}.glow') for k in HV.HOURS}; C = {k: RF.dec(H[k][1], h['nv']) for k in HV.HOURS}; was = sum(q['ni'] for q in h['meshes']) // 3; e, E, ce = HV.side(h, b, C, lambda m, q: np.full(len(m), q['mat'] not in gone)); RF.save(f'{W}{n}.glow', e, E)
    for k in HV.HOURS: RF.save(f'{W}{n}-{k}.glow', H[k][0], RF.enc(ce[k]))
    print(n, was, '->', sum(q['ni'] for q in e['meshes']) // 3, 'triangles,', os.path.getsize(f'{W}{n}.glow') // 1000, 'kB')
if __name__ == '__main__':
    crop('l310', 'm310', 'P3M'); crop('l314', 'm314', 'P3M14'); fell('x10'); fell('x14')
