"""the film's look over the landing's rail (3110: 84–93 s) in the block's own axes: the piece J0 turned as the building's own lines say (vp.py: -5.3; the far neighbours keep the turn that sets Lotte on the map, around.LAN), and the frames 89–94 s of J3 hung on it where the two overlap"""
import around as A, numpy as np, cv2, copy
def make(turn, at=(84.5, (-3.3, -.14, -3.4))):
    L = A.View('/home/claude/vb/sfm/J0.npz', 3110, (1, 0, 0), (0, 0, -1), turn, at, .95); Y = A.YAR; c = [n for n in Y.p.n if n in set(L.p.n)]; Ms = []
    for n in c:
        i = int(np.where(L.p.n == n)[0][0]); j = int(np.where(Y.p.n == n)[0][0]); Ms.append((Y.p.R[j].T @ L.p.R[i] @ L.M.T).T)
    U, _, Vt = np.linalg.svd(sum(Ms)); M = U @ Vt
    Y2 = copy.copy(Y); Y2.M = M; n = c[-1]; i = int(np.where(L.p.n == n)[0][0]); j = int(np.where(Y.p.n == n)[0][0]); Y2.k = .51; Y2.o = (L.k * L.M @ L.p.c[i] + L.o) - Y2.k * M @ Y.p.c[j]; return L, Y2
L5, Y2 = make(-5.3)
