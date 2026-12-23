"""python3 after.py <years,…> <hours,…> <out folder>: what is worked on the light itself once it has been followed (out/light2-…, and light3-… for the afternoon with its tubes).
Cloth and leaves show the light that comes through them. The follower lets light through a thin thing on its way about the room, but what it writes down on such a thing is only what falls on that side of it:
a curtain with the evening behind it stayed as grey as a wall. Its other side is written down too, a hair away, so what comes through can be put to it now."""
import sys, os, gzip, struct, time, numpy as np; from scipy.spatial import cKDTree
# paint: (the share that comes through, its colour). The brocade is read off the film (3109: 83-86 s, and 227-229 s in the parents' room): grey green where the wall stands behind it, orange where the evening does.
# Against the white chest beside it the glowing cloth sends out (.87 .46 .22) to its (.58 .68 .72): a quarter of the red that falls on its back, a fourteenth of the green, a twentieth of the blue
THRU = dict(goldleaf=(.20, (1.4, .36, .17)), leafy=(.35, (1.05, 1.05, .8)), weed=(.4, (1., 1.08, .6)), flag=(.35, (1.1, .85, .8)), cloth=(.25, (1., 1., 1.)))
def through(pl, im, V, say=False):
    names = [n.split('#')[0] for n in pl.m['mats']]; (r, c), X, N, mi, ok = pl.where(); im, V = im.copy(), V.copy(); T = pl.m['T']; off = ~pl.on
    for i in range(len(names)):
        if names[i] not in THRU: continue
        t, tint = THRU[names[i]]; tint = np.array(tint, np.float32)
        def pairs(P, Q, L):
            A = np.c_[P, Q * .03]; d, j = cKDTree(A).query(np.c_[P, -Q * .03], k=min(4, len(P)), workers=2); d, j = d.reshape(len(P), -1), j.reshape(len(P), -1); w = np.where(d < .025, 1 / (d + .002), 0); s = w.sum(1); b = (L[j] * w[..., None]).sum(1) / np.maximum(s, 1e-9)[:, None]; return b, s > 0
        k = np.flatnonzero(mi == i)
        if len(k): a = im[r[k], c[k]]; b, w = pairs(X[k], N[k], a); im[r[k][w], c[k][w]] = (1 - t) * a[w] + t * tint * b[w]; say and print(f'  {pl.m["mats"][i]}: {len(k)} points of the page, {w.mean():.0%} with another side; before {np.median(a, 0).round(4)}, through {np.median(t * tint * b[w], 0).round(4)}, at its brightest {np.percentile(t * tint * b[w], 90, axis=0).round(4)}')
        v = np.unique(T[pl.m['M'] == i]); v = v[off[v]]
        if len(v): a = V[v]; b, w = pairs(pl.m['P'][v], pl.m['N'][v], a); V[v[w]] = (1 - t) * a[w] + t * tint * b[w]; say and print(f'  {pl.m["mats"][i]}: {len(v)} corners, {w.mean():.0%} with another side')
    return im, V
def window(pl, im, V, h, say=False):
    """the head of the big window. The pelmet: its upper two thirds hang before the glass and glow like the curtains (3109: 83-86 s); the model has wall behind it. The ceiling and the wall over it: the awning's tin had run on into
    the room there, a hand below the ceiling (refit.py cuts it off): their light is carried on from beside it, by day a little rosy from the red roofs below the window, as the film has it"""
    names = np.array(pl.m['mats']); (r, c), X, N, mi, ok = pl.where(); im = im.copy(); L = im[r, c]; x, y, z = X.T; g = names[mi] == 'goldleaf'; t, tint = THRU['goldleaf']
    k = g & (x > 10.4) & (y > 1) & (y < 1.9) & (z > 5.8) & (N[:, 2] > .3); B = np.median(L[k], 0) if k.any() else 0; rnd = np.random.default_rng(5)
    for k, n, u in ((g & (x > 10.8) & (y > 1.97) & (z > 3) & (N[:, 0] < -.05) & (z < 6.03), 0, z), (g & (x > 10.4) & (y > 1.97) & (z > 5.7) & (N[:, 2] < -.05), 2, x)):
        if not k.any(): continue
        e = np.clip((y[k] - 2.115) / .07, 0, 1); e = e * e * (3 - 2 * e) * (1 - .35 * np.clip((y[k] - 2.36) / .06, 0, 1)); f = np.clip(abs(N[k, n]), .25, 1) ** 1.2; v = .82 + .18 * np.sin(u[k] * 9.1 + 1.3) * np.sin(u[k] * 23.7); im[r[k], c[k]] += (B * t * np.array(tint) * (e * f * v)[:, None]).astype(np.float32); say and print('  pelmet', np.median(im[r[k], c[k]], 0).round(4))
    rose = np.array({'sang': (1.06, .93, .9), 'chieu': (1.0, .82, .82)}.get(h, (1, 1, 1))); q = (names[mi] == 'ceil') & (z > 3.02) & (z < 6.3); a = q & (x > 10.55) & (x < 10.8); b = q & (x >= 10.8)
    if b.any():
        zs = np.linspace(3.1, 6.1, 13); P = np.array([np.median(L[a & (abs(z - w) < .2)], 0) for w in zs]); w = np.stack([np.interp(z[b], zs, P[:, i]) for i in range(3)], 1); s = np.clip((x[b] - 10.8) / .6, 0, 1)[:, None]; s = s * s * (3 - 2 * s); im[r[b], c[b]] = w * (1 + (rose - 1) * s)
        o = np.isin(names[mi], ['wall']) & (x > 11.3) & (x < 11.45) & (N[:, 0] < -.9) & (z > 3.02) & (z < 6.2); a = o & (y > 2.2) & (y < 2.42); b = o & (y >= 2.42)
        if a.any() and b.any(): im[r[b], c[b]] = np.median(L[a], 0) * (1 + (rose - 1) * .7)
        b = (names[mi] == 'wallwhite') & (x > 10.4) & (y > 2.38) & (z > 3.02) & (z < 6.3); im[r[b], c[b]] = np.median(P, 0) * (1 + (rose - 1) * .7)      # (the board the pelmet hangs from)
    return im
PLAIN = ('wall', 'ceil', 'wallwhite', 'whitetile', 'bathtile')
def even(pl, im):
    """plain walls and ceilings without what grain was left in them (rt/even.c)"""
    import ctypes; lib = ctypes.CDLL('/home/claude/vb/rt2/libeven.so'); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); on = ((tri >= 0) & np.isin(np.array(m['mats']), PLAIN)[m['M'][t]]).astype(np.uint8)
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); F = ctypes.c_float; lib.even(tri.shape[1], tri.shape[0], P(q, F), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), 14, 12, F(9.), F(.16), 2); w = on > 0; o = im.copy(); o[w] = 2. ** q[w]; return o
if __name__ == '__main__':
    import light; from flatall import *; from glowpack import *; from zones import *; import mats; from bake_flat_glow import GLOW; M = mats.M; ys, hs, out = sys.argv[1].split(','), sys.argv[2].split(','), sys.argv[3]; os.makedirs(out, exist_ok=True)
    def head(f): b = gzip.open(f).read(); return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
    for y in ys:
        t0 = time.time(); m = flat(y).done(); pl = Place(m, M, '/home/claude/vb/make/tex', 4096, 2048, 1, Zoner(M))
        for h in hs:
            f = next(p for p in (f'/home/claude/vb/out/light3-{y}-{h}.npz', f'/home/claude/vb/out/light2-{y}-{h}.npz') if os.path.exists(p)); z = np.load(f); pl.tri = z['tri']; g = EXPO[h]; im, V = through(pl, z['im'].astype(np.float32), z['V'].astype(np.float32), True); im = window(pl, even(pl, im), V, h, True); q = head(next(p for p in (f'/home/claude/vb/out/w3/flat-{y}-{h}.glow', f'/home/claude/vb/out/w2/flat-{y}-{h}.glow') if os.path.exists(p)))
            pl.write(f'{out}/flat-{y}', h, im * g, V * g, scale=q['scale'], lamps=GLOW[h], extra=dict(eye=q['eye'])); print(y, h, os.path.basename(f), round(time.time() - t0), 's', flush=True)
