"""python3 startile.py : the path along the kerb of Liễu Giai's middle, cement tiles of 30 cm, pale pink, a cream star of four points where four of them meet, arcs pressed in (his picture of 18/8/2010);
and the beds beside it in the dark wine red they have there → tex/startile.webp, tex/bed.webp"""
import numpy as np, cv2
def star(S=512, n=2, seed=3):
    c = S / n; y, x = np.mgrid[0:S, 0:S] + .5; g = np.random.default_rng(seed); u, v = np.abs((x % c) / c - .5), np.abs((y % c) / c - .5)                       # (0, 0): the middle of a tile's side …
    a, b = .5 - u, .5 - v; R = .40; e = np.minimum(np.hypot(u, v) / .5, 9)                                                                       # a, b: from the corner where four tiles meet
    # a pink field with round sides bulging towards the four corners: what is left there is the star
    f = np.hypot(u / .5, v / .5); starry = np.clip((f - 1.02) / .035, 0, 1); arcs = sum(np.exp(-((f - q) / .022) ** 2) for q in (.42, .66, .90)); seam = np.clip(1 - np.minimum(a, b) * c / 2.2, 0, 1); cross = np.clip(1 - np.minimum(u, v) * c / 1.3, 0, 1) * (f < .42) * .5
    im = np.ones((S, S, 3)) * np.array([158, 164, 204.]) * (1 - .13 * arcs[..., None]) * (1 - .10 * cross[..., None]); im = im * (1 - starry[..., None]) + np.array([200, 216, 226.]) * starry[..., None]; im = im * (1 - .34 * seam[..., None])
    k = cv2.resize(g.normal(0, 1, (S // 16, S // 16)), (S, S), interpolation=cv2.INTER_CUBIC); im *= (1 + .035 * k + .03 * g.normal(0, 1, (S, S)))[..., None]; t = 1 + .05 * g.normal(0, 1, (n, n)); im *= np.kron(t, np.ones((S // n, S // n)))[..., None]
    cv2.imwrite('tex/startile.webp', im.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 84])
def bed():
    im = cv2.imread('tex/bed.webp').astype(np.float32); m = im.mean(2, keepdims=True); red = np.clip((im[..., 2:] - im[..., 1:2] - 12) / 30, 0, 1); q = m + (im - m) * .52; q *= np.array([.86, 1.02, 1.0]); im = im * (1 - red) + q * red; cv2.imwrite('tex/bed.webp', im.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])
if __name__ == '__main__':
    import sys, shutil, os; star(); os.path.exists('tex/bed0.webp') or shutil.copy('tex/bed.webp', 'tex/bed0.webp'); shutil.copy('tex/bed0.webp', 'tex/bed.webp'); bed()
    cv2.imwrite('/home/claude/nbn/shots/tx.jpg', np.hstack([np.tile(cv2.resize(cv2.imread('tex/startile.webp'), (256, 256), interpolation=cv2.INTER_AREA), (2, 2, 1)), cv2.imread('tex/bed.webp')]))
