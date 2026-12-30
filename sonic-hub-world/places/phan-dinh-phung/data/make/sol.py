"""The sun on the yard's ground, drawn apart: python3 sol.py <out> [cu,dang,moi] [sang,chieu] [spp]
Under old trees the sun falls in small round spots, each a picture of its disc a hand or two wide, and the light written down for the ground (a dot every ten centimetres, cleaned of its grain) smeared them.
So the ground's page has the sky's light and what comes off the walls, and the sun is a picture of its own, four centimetres a dot, one number each: how much of the disc is seen from there.
One picture for each of the three ways the south side stood (what throws a shadow there is another), at the two hours that have a sun."""
import sys, os, time; sys.path.insert(0, '/home/claude/sch/make')
import numpy as np, cv2, smats
M = smats.M; NAMES = ('slabs', 'court', 'courtl', 'drive', 'earth', 'sand', 'slabpatch', 'stagefl', 'terrapink', 'stept', 'dry', 'puddle', 'pit')
AT = dict(cu=(-7.4, -.4, 74.0, 79.2), dang=(-7.4, -.4, 74.0, 79.2), moi=(-14.0, -.4, 76.0, 112.4)); DOT = dict(cu=.04, dang=.04, moi=.05)
OF = dict(chung=AT['cu'], xua=AT['cu'], cu=AT['cu'], dang=AT['dang'], moi=AT['moi'])      # which ground of each set has its sun there
for n in NAMES:
    if n in M: M[n + '~'] = dict(M[n], sol=1)
def apart(m, name):
    """the level faces of the yard's ground wear a second name (slabs~): the page looks their sun up in the picture"""
    if name not in OF: return m
    x0, z0, x1, z1 = OF[name]; T, P, N = m['T'], m['P'], m['N']; c = P[T].mean(1); up = (N[T[:, 0], 1] > .9) & (c[:, 0] > x0) & (c[:, 0] < x1) & (c[:, 2] > z0) & (c[:, 2] < z1) & (c[:, 1] > -.05) & (c[:, 1] < .62); names = list(m['mats']); MM = m['M'].copy()
    for i, q in enumerate(list(names)):
        b, _, h = q.partition('#')
        if b not in NAMES: continue
        k = up & (m['M'] == i)
        if k.any(): MM[k] = len(names); names.append(b + '~' + ('#' + h if h else ''))
    m = dict(m); m['mats'], m['M'] = names, MM; return m
def light(q, g):
    """what the page adds where the whole disc is seen: light over pi on level ground, in the page's own scale"""
    d, r, _ = q['sun']; return [round(float(v * d[1] / np.pi * g), 4) for v in r]
def thinner(m, share=.45, seed=5):
    """the same trees with not quite half of their sprays gone, for the sun alone: a card is flat and its picture has only so many holes, a real spray stands every way and lets more small spots through (photographs of the yard's ground on 14/5/2008)"""
    i = [j for j, q in enumerate(m['mats']) if q.split('#')[0] == 'twigs']
    if not i: return m
    k = np.isin(m['M'], i); f = np.flatnonzero(k); n = len(f) // 2; gone = np.random.default_rng(seed).random(n) < share; keep = np.ones(len(k), bool); keep[f[np.repeat(gone, 2)]] = False; m = dict(m); m['T'], m['M'] = m['T'][keep], m['M'][keep]; m['D'] = m['D'][keep] if 'D' in m else m.get('D'); return m
def level(ms, at, dot):
    """how high the ground lies at every dot (nan: none)"""
    x0, z0, x1, z1 = at; W, H = round((x1 - x0) / dot), round((z1 - z0) / dot); h = np.full((H, W), np.nan, np.float32); todo = []
    for m in ms:
        k = np.isin(m['M'], [i for i, q in enumerate(m['mats']) if '~' in q]); t = m['P'][m['T'][k]]; todo.append(t)
    t = np.concatenate(todo); o = np.argsort(t[..., 1].mean(1))
    for a in t[o]:
        p = np.stack([(a[:, 0] - x0) / dot, (a[:, 2] - z0) / dot], 1); b0 = np.floor(p.min(0)).astype(int) - 1; b1 = np.ceil(p.max(0)).astype(int) + 2; b0 = np.maximum(b0, 0); b1 = np.minimum(b1, [W, H])
        if (b1 <= b0).any(): continue
        q = np.zeros((b1[1] - b0[1], b1[0] - b0[0]), np.uint8); cv2.fillConvexPoly(q, np.round((p - b0 - .5) * 256).astype(np.int32), 1, cv2.LINE_8, 8); r = h[b0[1]:b1[1], b0[0]:b1[0]]; r[q > 0] = a[:, 1].mean()
    k = np.isnan(h); e = cv2.dilate(np.where(k, -9, h).astype(np.float32), np.ones((3, 3), np.uint8)); h[k & (e > -8)] = e[k & (e > -8)]; return h
if __name__ == '__main__':
    import light as Li, sets; from glowpack import *; Li.NORTH = 12.2
    out = sys.argv[1]; S = sys.argv[2].split(',') if len(sys.argv) > 2 else ('cu', 'dang', 'moi'); hs = sys.argv[3].split(',') if len(sys.argv) > 3 else ('sang', 'chieu'); spp = int(sys.argv[4]) if len(sys.argv) > 4 else 36; made = {}; os.makedirs(out, exist_ok=True)
    STAND = dict(cu=('chung', 'cay', 'xua', 'xe', 'cu', 'trong'), dang=('chung', 'cay', 'xua', 'xe', 'dang', 'trong'), moi=('chung', 'cay', 'moi', 'trong'))
    for s in S:
        for n in STAND[s]: made[n] = made.get(n) or apart(sets.ALL[n]().done(), n)
        ms = [thinner(made[n]) for n in STAND[s]]; h = level(ms, AT[s], DOT[s]); ok = ~np.isnan(h); pl = Place(ms[0], M, '/home/claude/sch/tex', 4096, 16384, .3)
        for hr in hs:
            t = time.time(); q = Li.hour(hr, True); pl.scene(q['sun'], q['sky'], others=ms[1:]); r, c = np.nonzero(ok); X = np.stack([AT[s][0] + (c + .5) * DOT[s], h[r, c] + .004, AT[s][1] + (r + .5) * DOT[s]], 1); v = pl.sc.sun(X, DOT[s], spp); im = np.zeros(h.shape, np.float32); im[r, c] = v; im = cv2.GaussianBlur(fill(np.repeat(im[..., None], 3, 2), ok, 6)[..., 0], (0, 0), .7)
            from PIL import Image; f = f'{out}/sol-{s}-{hr}.webp'; Image.fromarray(np.round(im * 255).clip(0, 255).astype(np.uint8)).convert('RGB').save(f, quality=62, method=6); print(s, hr, h.shape, f'{ok.mean():.0%} ground, {im[ok].mean():.0%} of it in the sun, {os.path.getsize(f) / 1e3:.0f} kB, {time.time() - t:.0f} s', flush=True)
