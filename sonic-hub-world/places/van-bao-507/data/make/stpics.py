"""the stair's walls out of the film: each plane laid straight from every frame that sees it, set onto one another, the light evened out (→ pic/st_<name>.png as it stands in the film, tex/<name>.webp as paint)
python3 stpics.py [name …]"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
import block32 as B; from stpose import Rays, rt; from sfit import dist; from see import vframe
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, None) ** (1 / 2.4) - .055)
CAM = {float(t): np.array(c) for t, c in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}
HF = {}
for k_, d_ in (('3', 'three'), ('2', 'two')):                                         # the lower flights: cameras of hallcam.py, pictures of the film's own models
    for s_, c_ in json.load(open('/home/claude/vb/sfm/s/hallcams.json'))[k_].items(): CAM[float(s_)] = np.array(c_); HF[float(s_)] = f'/home/claude/vb/sfm/h/{d_}/img/{round(float(s_) * 29.97):05d}.jpg'
frame = lambda t: cv2.imread(HF[t]) if t in HF else vframe(3110, t)
near = lambda *T: [min(HF, key=lambda s: abs(s - t)) for t in T]
span = lambda *r: [t for t in sorted(CAM) for a, b in r if a <= t <= b]
# plane, its place, the frames that look at it (the first ones named are laid first), pixels a metre
W = {'stw': ('x', B.WX, 1, [24.0, 24.6], span((23, 28.4), (72.2, 76.7)), 270), 'stm': ('x', B.M0, -1, [72.8, 74.2], span((72.2, 79)), 320), 'stu': ('x', B.MM, 1, [24.0, 104.4], span((23, 28.4), (102.6, 109.6)), 230), 'stl': ('x', B.M2, 1, [105.2, 104.8], span((23, 28.4), (103.2, 108)), 270),
     'ste': ('x', B.E1, -1, [105.2, 139.2], span((103, 108), (133.8, 141)), 270), 'stp': ('x', B.FX, 1, [25.2, 26.4], span((23, 27.4), (38.6, 44.6), (59, 60.4), (72, 76.6)), 230), 'bal': ('x', B.XO, -1, [98.4, 101.0, 97.2, 103.4], span((94.4, 109.6)), 300), 'stf': ('y', B.YF[5] - B.LAND, 1, [24.0, 74.2], span((23, 28.4), (73, 82), (89, 95)), 230),
     'stc': ('z', B.P1[0], 1, [26.4, 26.8], span((25.4, 28.4)), 420), 'stq': ('x', B.POST[1], 1, [24.0, 23.6], span((23, 25.4)), 300), 'bali': ('x', B.XI, 1, [40.4, 42.2, 39.0], span((1, 2.7), (37, 44.6)), 330), 'stw4': ('x', B.WX, 1, [142.6, 144.2], span((134, 149)), 270), 'stm4': ('x', B.M0, -1, [142.6, 143.8], span((140, 149)), 300),
     'stme': ('z', B.MS, 1, [24.0, 23.8], span((23, 24.6)), 420), 'stwe': ('z', B.WS, 1, [24.0, 23.8], span((23, 24.6)), 420),
     'stl4': ('x', B.ends(4)[3], 1, near(168.0, 166.8), span((164.9, 171.4)), 270), 'ste4': ('x', B.E1, -1, near(168.0, 169.3), span((164.9, 171.4)), 270), 'stl3': ('x', B.ends(3)[3], 1, near(190.8, 189.8), span((187.9, 192.8)), 270), 'ste3': ('x', B.E1, -1, near(190.4, 191.7), span((187.9, 193.2)), 270)}
DOWN = {n: int(n[-1] in '43') + (n in ('stl3', 'ste3')) for n in W}
def grid(n):
    ax, c, sg, first, T, ppm = W[n]; a, s, b, w, h = B.PIC[n]; y0 = -B.ST * DOWN[n]; U, V = np.meshgrid((np.arange(int(w * ppm)) + .5) / ppm, h - (np.arange(int(h * ppm)) + .5) / ppm); p = a + s * U; q = V + b + y0
    if n == 'stf': X = np.stack([a + U, np.full_like(U, c), -(V + 3.05)], -1)
    elif ax == 'x': X = np.stack([np.full_like(U, c), q, p], -1)
    else: X = np.stack([p, q, np.full_like(U, c)], -1)
    nn = np.zeros(3); nn['xyz'.index(ax)] = sg; return X, nn, ppm
_v = {}
def sample(t, X, nn, R_):
    """the plane as frame t sees it; how good each spot is there (pixels to the metre, 0 where something stands before it)"""
    if t not in _v: _v[t] = lin(frame(t).astype(np.float32) / 255).astype(np.float32)
    c = CAM[t]; R, tv = rt(c); P = X.reshape(-1, 3) @ R.T + tv; z = P[:, 2]; uv = dist(P[:, :2] / np.maximum(z, .05)[:, None]); uv = uv + np.asarray(c[6:8]) * ((np.clip(uv[:, 1:2], -400, 1100) - 360) / 360) if len(c) > 6 else uv; sh = X.shape[:2]; o = -R.T @ tv; d = X - o; L = np.linalg.norm(d, axis=-1); cs = -(d @ nn) / L
    uv = uv.reshape(sh + (2,)).astype(np.float32); m = (z.reshape(sh) > .1) & (uv[..., 0] > 6) & (uv[..., 0] < 1273) & (uv[..., 1] > 6) & (uv[..., 1] < 713) & (cs > .06); s = 4; Q = X[::s, ::s] + nn * .012; dq = Q - o; Lq = np.linalg.norm(dq, axis=-1); k = R_.hit(np.tile(o, (Lq.size, 1)), (dq / Lq[..., None]).reshape(-1, 3)).reshape(Lq.shape); vis = cv2.resize((k > Lq - .03).astype(np.float32), sh[::-1], interpolation=cv2.INTER_LINEAR) > .97
    m &= vis; m = cv2.erode(m.astype(np.uint8), np.ones((7, 7), np.uint8), borderValue=1) > 0; im = np.maximum(cv2.remap(_v[t], uv[..., 0], uv[..., 1], cv2.INTER_CUBIC), 0); g = 1075 / L * np.sqrt(np.clip(cs, 0, 1)); return im, np.where(m, g, 0).astype(np.float32)
ER = dict(bal=.004, bali=.004, stp=.010, stc=.006, stq=.012, stf=.03, stme=.006, stwe=.006)
def there(n, X, nn, R_, ppm):
    """where the plane is really wall, with nothing standing close before it, a little in from its edges"""
    s = 2; Q = X[::s, ::s].reshape(-1, 3); d = np.tile(-nn, (len(Q), 1)); a = np.abs(R_.hit(Q + nn * .02, d) - .02) < .006; b = np.abs(R_.hit(Q + nn * .24, d) - .24) < .006; m = (a & b).reshape(X[::s, ::s].shape[:2]).astype(np.uint8); m = cv2.resize(m, X.shape[1::-1], interpolation=cv2.INTER_NEAREST); r = int(round(ER.get(n, .022) * ppm)); return cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)), borderValue=1) > 0 if r else m > 0
# what to leave off besides, in metres: under a coping's lip, over the steps, at the left and the right end (where the film's edge does not lie quite on the drawn one)
TRIM = dict(stw=(.05, .03, .0, .0), stm=(.06, .03, .0, .03), stu=(.03, .06, .06, .0), stl=(.05, .03, .0, .30), ste=(.09, .05, .24, .03), stw4=(.06, .03, 0, 0), stm4=(.06, .03, 0, 0), stl4=(.12, .10, .10, .22), ste4=(.11, .10, .42, .16), stl3=(.12, .11, .20, .55), ste3=(.13, .36, .34, .20), bal=(.0, .0, .03, .36), stp=(.0, .02, 0, 0))
def trim(n, on, ppm):
    t, b, l, r = (int(v * ppm) for v in TRIM.get(n, (0, 0, 0, 0))); o = on.copy()
    if t: o[t:] &= on[:-t]; o[:t] = False
    if b: o[:-b] &= on[b:]; o[-b:] = False
    c = np.nonzero(on.any(0))[0]
    if l: o[:, :c[0] + l] = False
    if r: o[:, c[-1] - r:] = False
    return o
def even(a): return np.sqrt(np.maximum(a, 0))
def lay(n, R_):
    X, nn, ppm = grid(n); first, T = W[n][3], W[n][4]; S = {}; on = trim(n, there(n, X, nn, R_, ppm), ppm)
    for t in [*first, *T]:
        if t in S or t not in CAM: continue
        im, w = sample(t, X, nn, R_); w = w * on
        if (w > 0).mean() > .05 * on.mean(): S[t] = (im, w)
    order = [t for t in first if t in S] + sorted([t for t in S if t not in first], key=lambda t: -float((S[t][1] ** 2).sum())); acc = wt = None; used = []
    for t in order:
        im, w = S[t]; w = w * np.clip(cv2.distanceTransform((w > 0).astype(np.uint8), cv2.DIST_L2, 5) / (.10 * ppm), 0, 1); sharp = cv2.Laplacian(cv2.GaussianBlur(cv2.cvtColor(frame(t), cv2.COLOR_BGR2GRAY), (0, 0), 1), cv2.CV_32F).var(); w = (w / 200) ** 3 * min(1., sharp / 22)
        if acc is not None:
            cur = acc / np.maximum(wt, 1e-6)[..., None]; both = (wt > 1e-3) & (w > 1e-3)
            if both.mean() < .06 * on.mean(): continue
            g0, g1 = (cv2.GaussianBlur(even(a.mean(2)), (0, 0), 1.6).astype(np.float32) * 255 for a in (cur, im)); M_ = np.eye(2, 3, dtype=np.float32)
            try: cc, M_ = cv2.findTransformECC(g0, g1, M_, cv2.MOTION_AFFINE, (3, 50, 1e-5), (both * 255).astype(np.uint8), 5)
            except cv2.error: continue
            sh = np.abs(M_[:, 2]).max() / ppm + np.abs(M_[:, :2] - np.eye(2)).max() * 2
            if cc < .45 or sh > .25: continue
            f = lambda a, i: cv2.warpAffine(a, M_, a.shape[1::-1], flags=i | cv2.WARP_INVERSE_MAP); im, w = np.maximum(f(im, cv2.INTER_CUBIC), 0), f(w.astype(np.float32), cv2.INTER_LINEAR); both = (wt > 1e-3) & (w > 1e-3)
            # its light and white onto what lies there already: a gain that changes slowly over the plane
            r = np.log((cur + .004) / (im + .004)); b_ = both.astype(np.float32); sg_ = .5 * ppm / 8; dn_ = lambda a: cv2.resize(a, None, fx=1 / 8, fy=1 / 8, interpolation=cv2.INTER_AREA); num = cv2.GaussianBlur(dn_(r.astype(np.float32) * b_[..., None]), (0, 0), sg_); den = cv2.GaussianBlur(dn_(b_), (0, 0), sg_) + 1e-4; med = np.median(r[both], 0); G = (num + med * .02) / (den + .02)[..., None]; im = (im + .004) * np.exp(cv2.resize(G.astype(np.float32), im.shape[1::-1], interpolation=cv2.INTER_CUBIC)) - .004; used.append((t, round(float(cc), 2)))
        else: acc, wt = np.zeros_like(im, np.float64), np.zeros(im.shape[:2], np.float64); used.append((t, 1.))
        acc += im * w[..., None]; wt += w
    o = acc / np.maximum(wt, 1e-6)[..., None]; hole = (wt < 2e-4) | ~on; return o, hole, used, ppm
if __name__ == '__main__':
    R_ = Rays(B.fifth().done(), B.lower().done())
    for n in sys.argv[1:] or W:
        o, hole, used, ppm = lay(n, R_); im = (srgb(o.clip(0, 1)) * 255).round().astype(np.uint8); im[hole] = 0; cv2.imwrite(f'pic/st_{n}.png', im); np.save(f'pic/st_{n}_hole.npy', hole); print(n, im.shape, 'open %.0f %%' % (hole.mean() * 100), len(used), 'frames', used[:9], flush=True)
