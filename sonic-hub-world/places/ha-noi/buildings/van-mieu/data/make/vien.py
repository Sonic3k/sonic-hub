"""edges on a page of light. Where the sun lies in a strip on a dark floor, eighty times as bright as what is beside it, a hundredth of it gone astray in cleaning turns the texel next to it black or teal, and the picture's
halved colour does the rest. sach(): such texels take the dark that lies behind them and the colour between the two sides; within doors the colour of an edge is the dark side's own (the bright one burns out there anyway).
python3 vien.py <set> <hour> …: the same for pages that are written already"""
import sys, os, numpy as np, cv2, numba as nb
@nb.njit(cache=True)
def _mend(Y, C, sus, lab, top, R=5):
    H, W = Y.shape; Y2, C2 = Y.copy(), C.copy(); n = 0
    for r in range(H):
        for c in range(W):
            if not sus[r, c]: continue
            l = lab[r, c]; wd = yd = cd0 = cd1 = wb = yb = cb0 = cb1 = 0.; hi = -1.
            for a in range(max(0, r - 3), min(H, r + 4)):
                for b in range(max(0, c - 3), min(W, c + 4)):
                    if lab[a, b] == l and Y[a, b] > hi: hi = Y[a, b]
            if hi - Y[r, c] < top: continue
            for a in range(max(0, r - R), min(H, r + R + 1)):
                for b in range(max(0, c - R), min(W, c + R + 1)):
                    if lab[a, b] != l: continue
                    w = 1. / (1. + (a - r) ** 2 + (b - c) ** 2); y = Y[a, b]
                    if not sus[a, b] and y < hi - top: wd += w; yd += w * y; cd0 += w * C[a, b, 0]; cd1 += w * C[a, b, 1]
                    elif y > hi - .03: wb += w; yb += w * y; cb0 += w * C[a, b, 0]; cb1 += w * C[a, b, 1]
            if wd == 0 or wb == 0: continue
            yd /= wd; yb /= wb; cd0 /= wd; cd1 /= wd; cb0 /= wb; cb1 /= wb; t = min(1., max(0., (Y[r, c] - yd) / max(1e-4, yb - yd))); Y2[r, c] = max(Y[r, c], yd - .010); C2[r, c, 0] = cd0 + (cb0 - cd0) * t; C2[r, c, 1] = cd1 + (cb1 - cd1) * t; n += 1
    return Y2, C2, n
@nb.njit(cache=True)
def _dark(Y, C, on, lab, top):
    H, W = Y.shape; O = C.copy()
    for r in range(H):
        for c in range(W):
            if not on[r, c]: continue
            l = lab[r, c]; lo = 9.; hi = -1.
            for a in range(max(0, r - 2), min(H, r + 3)):
                for b in range(max(0, c - 2), min(W, c + 3)):
                    if lab[a, b] == l: lo = min(lo, Y[a, b]); hi = max(hi, Y[a, b])
            if hi - lo < top: continue
            s = c0 = c1 = 0.
            for a in range(max(0, r - 2), min(H, r + 3)):
                for b in range(max(0, c - 2), min(W, c + 3)):
                    if lab[a, b] == l: w = np.exp(-(Y[a, b] - lo) / .03); s += w; c0 += w * C[a, b, 0]; c1 += w * C[a, b, 1]
            O[r, c, 0] = c0 / s; O[r, c, 1] = c1 / s
    return O
def sach(a, tri, inner=None, top=.10):
    """a: the page's code 0 … 1 (glowpack.py: code), tri: which triangle each texel shows (−1: none), inner: the texels that lie within doors"""
    lit = tri >= 0; lab = cv2.connectedComponents(lit.astype(np.uint8), connectivity=8)[1].astype(np.int32); Y = a @ np.float32([.299, .587, .114]); C = np.stack([a[..., 0] - Y, a[..., 2] - Y], -1).astype(np.float32); Y = Y.astype(np.float32)
    m = cv2.dilate(np.where(lit, Y, 0), np.ones((5, 5), np.uint8)); Y2, C2, n = _mend(Y, C, lit & (m - Y > top), lab, top)
    if inner is not None: C2 = _dark(Y2, C2, inner & lit, lab, top)
    R, B = Y2 + C2[..., 0], Y2 + C2[..., 1]; o = np.where(lit[..., None], np.stack([R, (Y2 - .299 * R - .114 * B) / .587, B], -1).clip(0, 1), 0).astype(np.float32); k = lit.astype(np.float32); w = np.ones((3, 3), np.float32)
    for _ in range(4):                                             # (the rim round each piece of the page, which the picture's softening reaches into)
        p, q = cv2.filter2D(o, -1, w, borderType=cv2.BORDER_CONSTANT), cv2.filter2D(k, -1, w, borderType=cv2.BORDER_CONSTANT); new = (k == 0) & (q > 0); o[new] = p[new] / q[new][:, None]; k[new] = 1
    return np.where(k[..., None] > 0, o, a), n
if __name__ == '__main__':
    from PIL import Image; from bake import *
    name = sys.argv[1]; [M.setdefault(k, dict(color='#ffffff', rough=r, **({'metal': .55} if k[:5] == 'g_kim' else {}), **({'two': True} if k[-1] == '2' else {}))) for a, r in (('g_tho', .88), ('g_bong', .40), ('g_kim', .42)) for k in (a, a + '2')]
    W, H, sc = W0[name]; pl = Place(SETS[name](), M, '/home/claude/vm/make/tex', W, H, sc, near=.0012); pl.scene(None, None, (), (), 0); pl.tri = pl.sc.cover(pl.W, pl.H); inner = trongnha(pl)
    for h in sys.argv[2:]:
        f = f'{OUT}/{name}-{h}.webp'; a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32) / 255; o, n = sach(a, pl.tri, inner); Image.fromarray((o * 255).round().astype(np.uint8)).save(f, quality=92, method=6); print(name, h, n, 'texels mended', os.path.getsize(f) // 1000, 'kB', flush=True)
