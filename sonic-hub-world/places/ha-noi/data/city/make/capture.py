"""python3 capture.py [name …] : pictures of the parts (mods.py) as the light finds them under an even sky: straight on, in a paint of their own, and from the pavement a little to the left → /home/claude/vb/sheets/h/mods.jpg"""
import sys, numpy as np, cv2, kitbake as K; from view import Look, filmed; from glowpack import look, denoise
def one(n, s=78, spp=16):
    """a part straight on and from the side, both in the ochre of an old wall"""
    m = K.MODS[n]; w, h = m['w'], m['h']; q = K.Kit(lm=0, seed=3, small=.1)
    with q.tinted(1., 1., 1.): m['build'](q, w, h)
    nt = sum(len(t) for t in q.T); K.around(q, m); g = q.done(); K.painted(g, '#e3cd9a'); L = Look(g, K.M, sun=None, sk=K.SKY, lamps=[], portals=(), pshare=0, pics=K.TEX); W, H = int(w * s), int(h * s); D = 300.; o, a, n_, z = L.pl.sc.image(np.array([w / 2, h / 2, D]), look((w / 2, h / 2, D), (w / 2, h / 2, 0)), D * s, W, H, None, spp, 4); a1 = K.enc(np.clip(denoise(o, a, n_) / K.REF, 0, 1))
    e = np.array([-1.9, 1.62 if m['kind'] in ('ground', 'wall') else -2.4, 4.6]); t = (w * .56, h * .46, 0); W2 = int(h * s * (1.9 if h < 3 else 1.25)); f = H / 2 / np.tan(np.radians(17 if h < 3 else 24)); o, a, n_, z = L.pl.sc.image(e, look(tuple(e), t), f, W2, H, None, spp, 4); a2 = K.enc(np.clip(denoise(o, a, n_) / K.REF, 0, 1)); return np.hstack([a1, np.ones((H, 4, 3)), a2]), nt
def show(names):
    K.pictures_there(); K.tops(); names = [n for n in names if n in K.MODS] or list(K.MODS); rows, row, x = [], [], 0
    for n in names:
        im, t = one(n); q = (im * 255).astype(np.uint8)[..., ::-1]; q = cv2.copyMakeBorder(q, 20, 4, 0, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)); cv2.putText(q, f'{n} {t}', (3, 14), 0, .44, (0, 0, 200), 1, cv2.LINE_AA); print(n, t, flush=True)
        if x + q.shape[1] > 1800: rows.append(row); row, x = [], 0
        row.append(q); x += q.shape[1]
    rows.append(row); H = [max(q.shape[0] for q in r) for r in rows]; S = np.full((sum(H), max(sum(q.shape[1] for q in r) for r in rows), 3), 255, np.uint8); y = 0
    for r, h in zip(rows, H):
        x = 0
        for q in r: S[y:y + q.shape[0], x:x + q.shape[1]] = q; x += q.shape[1]
        y += h
    cv2.imwrite('/home/claude/vb/sheets/h/mods.jpg', S, [1, 90])
if __name__ == '__main__': show(sys.argv[1:])
