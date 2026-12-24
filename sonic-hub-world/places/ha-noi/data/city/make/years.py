"""python3 years.py : June 2013 laid over the heights of 2016 → data/h13.npz (base.py reads it in the place of h16.npz). ../data/years.json (what a picture from the air of 13/6/2013 shows of each tower the
heights have): `none`, not there yet: its ground is bare; `site`: as high as it had come; `low`: something lower stood there, so high; ../data/gone.json: what stood then and is gone from the map: as high as it was"""
import json, numpy as np, cv2, os; import base as B; from frame import *
OWN = {'lotte'}                                                                            # what stands there by hand (places/ha-noi/buildings): the city leaves its ground bare
def rings(f): return [(np.array(o['ring'], float), o) for o in json.load(open(B.D + f))] if os.path.exists(B.D + f) else []
def cells(ring):
    """a ring in latitude and longitude → its corners in cells of the net of heights"""
    H, x0, y0, st, C, P, k = B._load(); q = P(ll2f(ring[:, 0], ring[:, 1]) * k) @ C; return np.stack([(q[:, 0] - x0) / st, (y0 - q[:, 1]) / st], 1)
def main():
    B.SRC = 'h16.npz'; H = B._load()[0].copy(); n = dict(none=0, site=0, low=0, gone=0); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    def lay(ring, h):
        c = cells(ring); lo = np.floor(c.min(0) - 6).astype(int); hi = np.ceil(c.max(0) + 6).astype(int); s = np.s_[lo[1]:hi[1], lo[0]:hi[0]]
        if lo.min() < 0 or hi[0] >= H.shape[1] or hi[1] >= H.shape[0]: return 0
        m = np.zeros((hi[1] - lo[1], hi[0] - lo[0]), np.uint8); cv2.fillPoly(m, [np.round((c - lo) * 16 - 8).astype(np.int32)], 1, cv2.LINE_8, 4); q = H[s]; edge = cv2.dilate(m, el) > m; q[edge & (q > 44)] = 0; q[m > 0] = h * 2; return 1      # (the blurred skirt of the tower goes with it: what is higher than 22 m within some 4 m of it)
    for ring, o in rings('years.json'):
        if o.get('podium'): lay(np.array(o['podium']['ring'], float), 0 if o['id'] in OWN else o['podium']['h'])
        n[o['do']] += lay(ring, 0 if o['do'] == 'none' or o['h'] <= 3 or o['id'] in OWN else min(o['h'], 99))
    for ring, o in rings('gone.json'): n['gone'] += lay(ring, min(o['h'], 99))
    z = np.load(B.D + 'h16.npz'); np.savez_compressed(B.D + 'h13.npz', **{k: (H if k == 'H' else z[k]) for k in z.files}); print(n)
if __name__ == '__main__': main()
