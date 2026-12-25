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
def lifted(n='fly14', gone=(18., 78., 138.)):
    """the flyover without the ground it had under it (that is measured now: data/city/drawn/nga-tu-kim-ma.txt) and without three of the piers it had been given: on pictures of 4/2017 they stand 60 m apart over Liễu Giai's crossings with Đào Tấn
    and Kim Mã, not 30, and none in the roadway. s, v: metres along Liễu Giai's line from its 640th and to its right"""
    d, m = np.array([.18827, .98212]), np.array([-.98212, .18827]); sv = lambda P: ((P[:, [0, 2]] + [1.8, -1.2] - [-210.307, 478.657]) @ d, (P[:, [0, 2]] + [1.8, -1.2] - [-210.307, 478.657]) @ m); h, b = RF.load(f'{W}{n}.glow'); C = {k: RF.dec(RF.load(f'{W}{n}-{k}.glow')[1], h['nv']) for k in HV.HOURS}; H = {k: RF.load(f'{W}{n}-{k}.glow')[0] for k in HV.HOURS}
    def keep(c, q):
        s, v = sv(c); y = c[:, 1] + 13.4; pier = np.zeros(len(c), bool)
        for g in gone: pier |= (np.abs(s - g) < 5) & (y < 4.3) & (y > -.2) & (h['mats'][q['mat']]['id'] == 'mt')
        return ~pier & ~((y < .35) & (s < 300))
    was = sum(q['ni'] for q in h['meshes']) // 3; e, E, ce = HV.side(h, b, C, keep); RF.save(f'{W}{n}.glow', e, E)
    for k in HV.HOURS: RF.save(f'{W}{n}-{k}.glow', H[k], RF.enc(ce[k]))
    print(n, was, '->', sum(q['ni'] for q in e['meshes']) // 3, 'triangles,', os.path.getsize(f'{W}{n}.glow') // 1000, 'kB')
    z = gzip.decompress(open(f'{W}{n}.net', 'rb').read()); l = struct.unpack('<I', z[4:8])[0]; h = json.loads(z[8:8 + l]); a = np.frombuffer(z, np.uint8, h['w'] * h['h'], 8 + l).reshape(h['h'], h['w']).copy(); X, Z = np.meshgrid(h['x'] + (np.arange(h['w']) + .5) * h['s'], h['z'] + (np.arange(h['h']) + .5) * h['s']); s, v = sv(np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1)); s = s.reshape(a.shape)
    a[a > 1] = 0; a[np.any([np.abs(s - g) < 5 for g in gone], axis=0)] = 0; j = json.dumps(h).encode(); open(f'{W}{n}.net', 'wb').write(gzip.compress(b'NETS' + struct.pack('<I', len(j)) + j + a.tobytes(), 9, mtime=0)); print('its net:', int((a == 1).sum()), 'cells where nobody can stand')
if __name__ == '__main__':
    crop('l310', 'm310', 'P3M'); crop('l314', 'm314', 'P3M14'); lifted()
