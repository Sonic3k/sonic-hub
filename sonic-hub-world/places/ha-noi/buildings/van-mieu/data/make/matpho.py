"""the fronts of the four streets: which house of the city's own numbers stands where, and what panoramas of a year show of it, laid flat on its front line"""
import sys, json, math, numpy as np, cv2; sys.path.insert(0, '/home/claude/vm/make'); sys.path.insert(0, '/home/claude/vm')
import sq; from osm import ll2f
def fronts(x0=1840, z0=-640, x1=2260, z1=10):
    o = []
    for i in range(int(x0 // 200), int(x1 // 200) + 1):
        for j in range(int(z0 // 200), int(z1 // 200) + 1):
            t = sq.square(i, j)
            if not t: continue
            for h in t['houses']:
                R = h['ring']; c = np.mean(R, 0)
                for k in range(len(R)):
                    if h['hr'][k] != 2: continue
                    a, b = np.array(R[(k + 1) % len(R)]), np.array(R[k]); L = np.linalg.norm(b - a)      # from its left end as one stands before it
                    if L < 1.7: continue
                    n = np.array([-(b - a)[1], (b - a)[0]]) / L; o.append(dict(sq=(i, j), n=h['n'], street=(t['streets'] or [''])[h['way']] if h['way'] < len(t['streets'] or []) else '', a=a, b=b, L=L, out=n, h=h['h'], kind=h['kind'], c=c, side=k, nf=sum(r == 2 for r in h['hr'])))
    return o
def panos(s): a = json.load(open(f'/home/claude/vm/pano/{s}.json')); return [dict(m, xz=np.array(ll2f(m['lat'], m['lon']))) for m in a.values()]
_im = {}
def pic(m):
    if m['id'] not in _im:
        if len(_im) > 14: _im.pop(next(iter(_im)))
        _im[m['id']] = cv2.imread('/home/claude/vm/' + m['file'])
    return _im[m['id']]
def flat(a, b, out, P, top=15., s=14, base=-.6, eye=2.5, cost=lambda d, o: d + 1.2 * o):
    """the plane over the line a → b (region metres), seen from the panorama that stands best before each metre"""
    L = np.linalg.norm(b - a); W, H = int(L * s), int((top - base) * s); im = np.zeros((H, W, 3), np.uint8); e = (b - a) / L; used = []
    X = (np.arange(W) + .5) / s; best = []
    for x in X[::max(1, s // 2)]:
        p = a + e * x; q = [(cost((m['xz'] - p) @ out, abs((m['xz'] - p) @ e)), k) for k, m in enumerate(P) if (m['xz'] - p) @ out > 2.5]; best.append(min(q)[1] if q and min(q)[0] < 45 else -1)
    best = np.repeat(best, max(1, s // 2))[:W]
    for k in sorted(set(best)):
        if k < 0: continue
        m = P[k]; c = np.flatnonzero(best == k); I = pic(m); h, w = I.shape[:2]; px = a[None] + e[None] * X[c][:, None] - m['xz'][None]; hd = np.degrees(np.arctan2(px[:, 0], -px[:, 1])) + 27.3; d = np.hypot(px[:, 0], px[:, 1]); Y = top - (np.arange(H) + .5) / s - eye
        lon = (hd - math.degrees(m['heading']) + 180) % 360; pitch = np.degrees(np.arctan2(Y[:, None], d[None])); al = np.radians(lon - 180); pt = pitch - (math.degrees(m['pitch']) * np.cos(al) if m['up'] == 'Google' else 0) * 0
        im[:, c] = cv2.remap(I, np.tile((lon / 360 * w - .5).astype(np.float32), (H, 1)), ((90 - pt) / 180 * h - .5).astype(np.float32), cv2.INTER_AREA if False else cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); used.append((m['id'][:6], m['date']))
    return im, used
if __name__ == '__main__':
    F = fronts(); from collections import Counter; print(Counter(f['street'] for f in F if f['kind'] in (0, 1, 2, 3, 4, 5, 8)).most_common(14)); m = [q for q in panos('wonav')]; print([(round(q['xz'][0]), round(q['xz'][1]), round(math.degrees(q['heading']))) for q in m][:12])

def strips(street, src, out, zone=None, s=12, top=16., rows=1500):
    """every front of a street in the order one walks it, laid flat, with its house's number"""
    F = [f for f in fronts() if f['street'] == street and f['kind'] in (0, 1, 2, 3, 4, 5, 8) and (zone is None or (zone[0] <= f['c'][0] <= zone[2] and zone[1] <= f['c'][1] <= zone[3]))]; P = panos(src)
    if not F: print('none'); return
    side = {}
    for f in F: side.setdefault((round(f['out'][0]), round(f['out'][1])), []).append(f)
    T = []; row = []; w = 0
    for k, L in side.items():
        e = np.array([-k[1], k[0]]) if False else (L[0]['b'] - L[0]['a']) / L[0]['L']; L.sort(key=lambda f: (f['a'] + f['b']) @ e / 2)
        for f in L:
            im, used = flat(f['a'], f['b'], f['out'], P, top=top, s=s); im = np.vstack([np.zeros((26, im.shape[1], 3), np.uint8), im]); y = 26 + int((top - f['h']) * s)
            cv2.line(im, (0, y), (im.shape[1], y), (0, 255, 255), 1); cv2.line(im, (0, 0), (0, im.shape[0]), (0, 0, 255), 1); cv2.putText(im, f"{f['sq'][0]}.{f['sq'][1]}.{f['n']}", (2, 10), 0, .32, (255, 255, 255), 1, cv2.LINE_AA); cv2.putText(im, f"{f['h']:.0f} {used[0][1][2:] if used else '-'}", (2, 22), 0, .32, (0, 255, 255), 1, cv2.LINE_AA)
            if w + im.shape[1] > rows and row: T.append(np.hstack(row)); row, w = [], 0
            row.append(im); w += im.shape[1]
        T.append(np.hstack(row)); row, w = [], 0
    W = max(t.shape[1] for t in T); S = np.vstack([np.hstack([t, np.zeros((t.shape[0], W - t.shape[1], 3), np.uint8)]) for t in T]); cv2.imwrite(out, S, [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out, S.shape, len(F))
