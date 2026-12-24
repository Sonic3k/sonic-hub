"""python3 far.py : the city as it shows beyond the squares that are built (some 600 m): how much of every 50 m is built on and how high, which are green; and its towers, each on its own outline; a tower crane by every house that was going up in June 2013 (years.py) → ../kit/far.bin"""
import ctypes, pickle, json, gzip, struct, time, numpy as np, cv2, shapely; from shapely.geometry import Polygon; import tiles as TL, years as YR, zlib; from frame import *
LO, N, CELL = -7600., 304, 50.; TOWER = 34.
def main():
    t0 = time.time(); O = pickle.load(open('../out/lots.pkl', 'rb')); P, H = O['P'], np.asarray(O['H'], np.float32); n = np.array([len(p) for p in P], np.int32); X = np.concatenate(P).astype(np.float32); w = 7600; hh = np.zeros((w, w), np.uint8); ids = np.zeros((w, w), np.uint32)
    L = ctypes.CDLL('/home/claude/hn/c/seen.so'); f = ctypes.c_float; p = lambda a: a.ctypes.data_as(ctypes.c_void_p); L.lay(len(n), p(n), p(X), p(H), w, f(2.), f(LO), f(LO), p(hh), p(ids)); del ids
    low = np.where(hh > 60, 0, hh); q = low.reshape(N, 25, N, 25).swapaxes(1, 2).reshape(N, N, 625); share = (q > 0).mean(2); s = np.where(q > 0, q, 0).sum(2) / np.maximum((q > 0).sum(2), 1) / 2.; hi = np.percentile(q, 92, axis=2) / 2.
    wa, gr, tr = TL.nature(); g = np.zeros((1520, 1520), np.uint8); ws = np.zeros((1520, 1520), np.uint8)
    for lst, im in ((gr, g), (wa, ws)):
        for a in lst:
            for r in (a.geoms if hasattr(a, 'geoms') else [a]):
                if r.geom_type == 'Polygon' and not r.is_empty: cv2.fillPoly(im, [np.round((np.array(r.exterior.coords) - LO) / 10. * 16).astype(np.int32)], 1, cv2.LINE_8, 4); [cv2.fillPoly(im, [np.round((np.array(h_.coords) - LO) / 10. * 16).astype(np.int32)], 0, cv2.LINE_8, 4) for h_ in r.interiors]
    green = g.reshape(N, 5, N, 5).mean((1, 3)); wet = ws.reshape(N, 5, N, 5).mean((1, 3)); green = np.where(wet > .5, 0, green)
    area = np.array([abs(np.dot(a[:, 0], np.roll(a[:, 1], 1)) - np.dot(a[:, 1], np.roll(a[:, 0], 1))) / 2 for a in P]); cn = np.array([q.mean(0) for q in P]); tall = np.flatnonzero((H >= TOWER) & (area > 90) & (np.abs(cn).max(1) < 7900)); tp, tn, th, tk = [], [], [], []
    for i in tall:
        r = Polygon(P[i]); r = r if r.is_valid else r.buffer(0); r = r.simplify(1.2) if r.geom_type == 'Polygon' else r.convex_hull
        if r.geom_type != 'Polygon' or r.is_empty: continue
        c = np.array(r.exterior.coords)[:-1]; s_ = np.dot(c[:, 0], np.roll(c[:, 1], -1)) - np.dot(np.roll(c[:, 0], -1), c[:, 1]); c = c if s_ > 0 else c[::-1]; c = c[:40]; tp.append(np.round((c) * 4)); tn.append(len(c)); th.append(H[i]); tk.append(O['kind'][i])
    cr = []
    for ring, o in YR.rings('years.json'):
        if o['do'] != 'site' or o['h'] <= 3 or o['id'] in YR.OWN: continue
        c = ll2f(ring[:, 0], ring[:, 1]); m = Polygon(c).centroid; u = zlib.crc32(o['name'].encode() + str(o['id']).encode()); a = u % 360; d = np.radians(a); r = np.abs((c - [m.x, m.y]) @ [np.cos(d), np.sin(d)]).max() + 3.; cr.append([m.x + np.cos(d) * r, m.y + np.sin(d) * r, o['h'] + 10 + u // 360 % 9, u // 3240 % 360])
    A = dict(cr=np.round(np.array(cr)).astype(np.int16) if cr else np.zeros((0, 4), np.int16), share=np.round(share * 255).astype(np.uint8), mean=np.round(np.clip(s, 0, 60) * 4).astype(np.uint8), high=np.round(np.clip(hi, 0, 60) * 4).astype(np.uint8), green=np.round(green * 255).astype(np.uint8), tn=np.array(tn, np.uint8), th=np.round(np.array(th) * 2).astype(np.uint16), tk=np.array(tk, np.uint8), tp=np.concatenate(tp).astype(np.int16)); b = bytearray(); at = {}
    for k, a in A.items(): b.extend(b'\0' * (-len(b) % 4)); at[k] = [len(b), int(a.size)]; b.extend(np.ascontiguousarray(a).tobytes())
    j = json.dumps(dict(at=at, n=N, cell=CELL, lo=LO), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); r = gzip.compress(b'HNF1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0); open('../kit/far.bin', 'wb').write(r); print(len(tn), 'towers', len(r) / 1e3, 'kB', round(time.time() - t0), 's; built', round(float((share > .12).mean()), 3), 'mean', np.round(np.percentile(s[share > .12], [10, 50, 90]), 1))
if __name__ == '__main__': main()
