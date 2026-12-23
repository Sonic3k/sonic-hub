"""python3 what.py <3|2|5> <t> x,y x,y … : what stands at these spots of a frame (in the 800 x 450 picture of hallsee): its paint, where it is, the film's colour there"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
import block32 as B; from stpose import rt; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
import stpics as S; from sfit import dist
def names(*ms):
    P, Tr, N, n = [], [], [], 0
    for m in ms: P.append(m['P']); Tr.append(m['T'] + n); N += [m['mats'][i] if 'mats' in m else i for i in m['M']]; n += len(m['P'])
    V = np.concatenate(P).astype(np.float32)[np.concatenate(Tr)]; sc = rtcs.EmbreeScene(); TriangleMesh(sc, V); return sc, V, N
def ray(c, u, v):
    """the direction through a pixel of the 1280 x 720 frame: undone by trial"""
    p = np.array([(u - 640) / 1075., (v - 360) / 1075.])
    for _ in range(12): d = dist(p[None])[0] - np.array([u, v]); p = p - d / 1075.
    R, t = rt(c); d = np.array([p[0], p[1], 1.]) @ R; return -R.T @ t, d / np.linalg.norm(d)
if __name__ == '__main__':
    t = S.near(float(sys.argv[2]))[0] if sys.argv[1] in '32' else float(sys.argv[2]); c = S.CAM[t]; sc, V, N = names(B.fifth().done(), B.lower().done()); im = S.frame(t)
    for a in sys.argv[3:]:
        x, y = (float(q) * 1.6 for q in a.split(',')); o, d = ray(c, x, y); r = sc.run(np.float32(o)[None], np.float32(d)[None], query='INTERSECT', output=True); i = int(r['primID'][0]); X = o + d * r['tfar'][0]; e1, e2 = V[i][1] - V[i][0], V[i][2] - V[i][0]; n = np.cross(e1, e2); n /= np.linalg.norm(n) + 1e-9
        q = im[int(max(0, y - 6)):int(y + 7), int(max(0, x - 6)):int(x + 7)].reshape(-1, 3).mean(0)[::-1].astype(int) if 0 <= x < 1280 and 0 <= y < 720 else None; print(a, N[i], 'at', X.round(3), 'normal', n.round(2), 'film', q)
