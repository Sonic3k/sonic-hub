"""python3 gone.py : what stood in June 2013 and is gone from today's map (../data/gone.json: outlines off the picture from the air of 13/6/2013) → added to ../out/houses2.npz (src 5, its kind in `k`);
what today's map has on the same ground goes"""
import numpy as np, pickle, shapely; from shapely.geometry import Polygon; from shapely.strtree import STRtree; import years as YR, lots as LT; from frame import *
KIND = dict(hall=LT.HALL, shed=LT.HALL, factory=LT.HALL, canopy=LT.HALL, office=LT.INST, hotel=LT.OFFICE); OUT = '../out/'
def main():
    z = dict(np.load(OUT + 'houses2.npz')); n = len(z['off']) - 1; xy, off = z['xy'].astype(float), z['off']; k = z['k'] if 'k' in z else np.full(n, -1, np.int8); z['h'][z['src'] == 5] = 0; G = [(ll2f(r[:, 0], r[:, 1]), o) for r, o in YR.rings('gone.json')]
    P = shapely.make_valid(np.array([Polygon(xy[off[i]:off[i + 1]]) if off[i + 1] - off[i] > 2 else Polygon() for i in range(n)])); t = STRtree(P); u = shapely.union_all([Polygon(p).buffer(0) for p, _ in G]); hit = [i for i in t.query(u, 'intersects') if z['h'][i] >= 2 and P[i].intersection(u).area > .35 * P[i].area]; z['h'][hit] = 0
    R = [p for p, _ in G]; h = np.array([float(o['h']) for _, o in G], np.float32); a = np.array([Polygon(p).area for p in R], np.float32); np.savez(OUT + 'houses2.npz', xy=np.concatenate([z['xy']] + [p.astype(np.float32) for p in R]), off=np.r_[off, off[-1] + np.cumsum([len(p) for p in R])], h=np.r_[z['h'], h], h9=np.r_[z['h9'], h], area=np.r_[z['area'], a], src=np.r_[z['src'], np.full(len(R), 5, np.uint8)], k=np.r_[k, np.array([KIND[o['kind']] for _, o in G], np.int8)]); print(len(R), 'houses of 2013 put back,', len(hit), 'of today taken out')
if __name__ == '__main__': main()
