"""python3 seam_ngo.py squares from to : where alley 34, lane 260 and the lane before block 222C meet the streets round them: the lamps of those streets, which stand outside the plot, throw their light into it in the evening too
(the same light the page gives its own ground: engine/city/work.js). From: the folder with ngo-toi.glow and .webp as they were traced; to: where the site takes them from (ngo.glow is read there). seam.py does this for the estate."""
import os, sys, json, numpy as np, cv2, seam as S; RF = S.RF
def main(sq, src, dst):
    plot = np.array(json.load(open('/home/claude/vb/out/plot34.json')), np.float32); inside = lambda x, z: cv2.pointPolygonTest(plot, (float(x), float(z)), False) >= 0
    L, HC = S.city(sq); L = np.array([l for l in L if not inside(l[0], l[2]) and not (S.HOLD[0] < l[0] < S.HOLD[2] and S.HOLD[1] < l[2] < S.HOLD[3]) and -140 < l[0] < 60 and -62 < l[2] < 112])
    h, b = RF.load(dst + '/ngo.glow'); m = np.zeros(HC.shape, np.uint8); cv2.fillPoly(m, [np.round((plot - S.BOX[:2]) * S.FINE / S.CS - .5).astype(np.int32)], 1); x0, z0, x1, z1 = [int((v - o) * S.FINE / S.CS) for v, o in zip(S.HOLD, (S.BOX[0], S.BOX[1]) * 2)]; m[z0:z1, x0:x1] = 1; HC[m > 0] = 0
    H = np.maximum(S.raised(h, b, False), HC)
    for n in ('far', 'pho'):      # (the street before the estate is a set of its own: halve.py)
        if os.path.exists(f'{dst}/{n}.glow'): f, fb = RF.load(f'{dst}/{n}.glow'); f['meshes'] = [q for q in f['meshes'] if q['node'] < 0]; H = np.maximum(H, S.raised(f, fb, False))
    near = lambda P: (np.min([(P[:, 0] - l[0]) ** 2 + (P[:, 2] - l[2]) ** 2 for l in L], 0) < 780)
    sel = []
    for q in h['meshes']: P = RF.points(b, q); k = np.flatnonzero((RF.arr(b, q, 'l', np.uint16, 2).max(1) >= 65500) & near(P)); sel.append((q['v0'] + k, P[k], RF.arr(b, q, 'n', np.int8, 4)[k, :3] / 127.))
    ci = np.concatenate([s[0] for s in sel]); ci, u = np.unique(ci, return_index=True); cp, cn = np.concatenate([s[1] for s in sel])[u], np.concatenate([s[2] for s in sel])[u]
    T, B = RF.load(f'{src}/ngo-toi.glow'); C = RF.dec(B, h['nv']); s = T['scale'] / (2 ** 16 - 1); pg = cv2.imread(f'{src}/ngo-toi.webp'); K, P, N = S.texels(h, b, pg.shape[:2], near); F = pg.reshape(-1, 3); more = S.HOURS['toi']['gain'] * np.array(S.HOURS['toi']['lamp']); n = []
    for (p, q), get, put in (((cp, cn), lambda: C[ci], lambda v: C.__setitem__(ci, v)), ((P, N), lambda: F[K][:, ::-1], lambda v: F.__setitem__(K, v[:, ::-1]))): c = get().copy(); w = S.shine(p, q, L, H); ch = w > .004; c[ch] = S.code(S.rad(c[ch], s) + more * w[ch, None], s); put(c); n.append(int(ch.sum()))
    T['seam'] = 1; RF.save(f'{dst}/ngo-toi.glow', T, RF.enc(C)); cv2.imwrite(f'{dst}/ngo-toi.webp', pg, [cv2.IMWRITE_WEBP_QUALITY, 96]); print(len(L), 'lamps outside;', n[0], 'corners and', n[1], 'points of the page have more light')
if __name__ == '__main__': main(*sys.argv[1:4])
