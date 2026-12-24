"""python3 ngclean.py <set,set…> <hours> <out folder>: the light of an outdoor set once more over what is written down: spots that lie under a kerb or behind a wall take the light beside them (their own had crept
out as blue and green stains), and the colour of the light, not its strength, is evened out over a hand's breadth or two inside each piece of wall or ground, stopping where sun meets shade"""
import sys, numpy as np, cv2; from ngbake import *; from ngbake import _c, _s; from evenout import behind, head; from PIL import Image
def colour(im, ci, r=3, step=2, sr=.45):
    """each spot keeps its strength and takes its colour from those round it on the same piece that are about as bright"""
    l = np.maximum(im @ np.array([.3, .59, .11], np.float32), 1e-7); L = np.log2(l).astype(np.float32); q = (im / l[..., None]).astype(np.float32); S = np.zeros_like(q); W = np.zeros_like(L)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            y, x = dy * step, dx * step; a = (slice(max(0, y), im.shape[0] + min(0, y)), slice(max(0, x), im.shape[1] + min(0, x))); b = (slice(max(0, -y), im.shape[0] + min(0, -y)), slice(max(0, -x), im.shape[1] + min(0, -x)))
            w = np.exp(-.5 * ((L[b] - L[a]) / sr) ** 2 - (dx * dx + dy * dy) / (r * r)) * ((ci[b] == ci[a]) & (ci[a] >= 0)); S[a] += q[b] * w[..., None]; W[a] += w
    o = np.where(W[..., None] > 0, S / np.maximum(W, 1e-6)[..., None], q); return o / np.maximum(o @ np.array([.3, .59, .11], np.float32), 1e-6)[..., None] * l[..., None]
if __name__ == '__main__':
    sets, hs, out = sys.argv[1].split(','), sys.argv[2].split(','), sys.argv[3]; Ms = {q: f().done() for q, f in SETS.items()}
    for n in sets:
        m = Ms[n]; pl = Place(m, M, '/home/claude/nh/make/tex', W0[n], 4096, SC[n], None); q = NG.hour('toi'); pl.scene(None, q['sky'], (), (), 0); pl.tri = pl.sc.cover(pl.W, pl.H); (r, c), X, N, mi, ok = pl.where(); hid = behind(pl, r, c, X, N, .10); ci = np.where(pl.tri >= 0, m['C'][m['T'][np.maximum(pl.tri, 0), 0]], -1); print(n, 'hidden', round(float(hid.sum() / (pl.tri >= 0).sum()), 3), flush=True)
        for h in hs:
            f = f'{out}/{NAME[n]}-{h}'; e = head(f + '.glow'); a = np.asarray(Image.open(f + '.webp').convert('RGB')).astype(np.float32) / 255; assert a.shape[:2] == pl.tri.shape, (a.shape, pl.tri.shape); top = e['scale']; im = (np.exp2(a * RANGE) - 1) / (2 ** RANGE - 1) * top
            seen = (pl.tri >= 0) & ~hid; g = fill(im, seen, 10); im = np.where((hid & (cv2.dilate(seen.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0))[..., None], g, im); im = colour(im.astype(np.float32), np.where(hid, -1, ci)); up = np.where(m['N'][m['T'][np.maximum(pl.tri, 0), 0], 1] > .9, np.where(hid, -1, ci), -1); wide = colour(colour(im.astype(np.float32), up, 3, 5, .6).astype(np.float32), up, 3, 3, .6); im = np.where((up >= 0)[..., None], wide, im);          # (on the ground, where a metre is ten spots, wider)
            im = np.where(seen[..., None], im, fill(im, seen, 6))
            Image.fromarray(np.round(code(im, top) * 255).clip(0, 255).astype(np.uint8)).save(f + '.webp', quality=90, method=6); print(' ', h, os.path.getsize(f + '.webp') // 1000, 'kB', flush=True)
