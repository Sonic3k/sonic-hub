"""python3 eyegrid.py <folder of the bake> [cu,dang,moi] [hours]: how open an eye is all over the yard, not from one spot of it alone: every eight metres and toward each of the four winds, judged as eyes() in bake.py judges a room, from what is
seen there (traced, no light baked). Under the trees by the front it opens wide, on the sunlit court it does not. It goes into the head of the south side's light, of which each time of the place has one"""
import sys, os, json, gzip, struct, time; sys.path.insert(0, '/home/claude/sch/make'); import bake; from bake import *
AT = (-3.6, 2.6, 8.6, 8.4, 9, 7); PATHS = 24; STAND = dict(cu=('chung', 'cay', 'xua', 'cu'), dang=('chung', 'cay', 'xua', 'dang'), moi=('chung', 'cay', 'moi'))
def free(q, S):
    """the spot itself, or the nearest one round it where nothing stands"""
    clear = lambda x, z: not ((S[:, 0] - .45 < x) & (S[:, 3] + .45 > x) & (S[:, 2] - .45 < z) & (S[:, 5] + .45 > z) & (S[:, 4] > 1.2) & (S[:, 1] < 1.8)).any()
    for r in (0, .8, 1.5, 2.3, 3.1):
        for a in np.arange(0, 6.28, .785) if r else (0,):
            x, z = q[0] + r * np.cos(a), q[1] + r * np.sin(a)
            if clear(x, z): return x, z
def seen(sc, e, base):
    q = []
    for h in (0, 90, 180, 270):
        a = np.radians(h); im, _, _, dep = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] - .05, e[2] - np.cos(a))), 60, 72, 48, None, PATHS, 4); l = np.maximum(im @ [.3, .59, .11], 1e-5) * base; near = np.asarray(dep) < 200; m = near if near.mean() > .15 else np.ones(l.shape, bool); v = np.exp(np.log(l[m]).mean() * .7 + np.log(np.percentile(l[m], 80)) * .3); a1 = (.17 / v) ** .78; a2 = .82 / np.percentile(l[m], 94); q.append(float((a1 ** -3 + a2 ** -3) ** (-1 / 3)))
    gm = float(np.exp(np.mean(np.log(q)))); return [float(np.clip(max(v, .55 * gm), .015, 6.5)) for v in q]
def calm(E):
    """one trunk before the eye, a sheet of light on the ground just there: half of each is what most of its neighbours say, a quarter what the other winds do, and none goes far from the middle of all"""
    L = np.log(E); P = np.pad(L, ((1, 1), (1, 1), (0, 0)), mode='edge'); m = np.median(np.stack([P[1 + a:P.shape[0] - 1 + a, 1 + b:P.shape[1] - 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)]), 0); L = .5 * L + .5 * m; L = .75 * L + .25 * L.mean(-1, keepdims=True); c = np.median(L); return np.exp(np.clip(L, c - np.log(2.4), c + np.log(2.4)))
if __name__ == '__main__':
    out = sys.argv[1]; made = {}; x0, z0, dx, dz, nx, nz = AT
    for s in (sys.argv[2].split(',') if len(sys.argv) > 2 else STAND):
        for n in STAND[s]: made[n] = made.get(n) or sol.apart(sets.ALL[n]().done(), n)
        ms = [made[n] for n in STAND[s]]; S = np.array([q for m in ms for q in m['solids']], float); pl = Place(ms[0], M, '/home/claude/sch/tex', 4096, 16384, .3)
        for h in (sys.argv[3].split(',') if len(sys.argv) > 3 else ('sang', 'chieu', 'toi')):
            t = time.time(); q = light.hour(h, True); q['sky'] = (q['sky'] * np.array(TINT[h][0])).astype(q['sky'].dtype); L = sum((lampsof(x, LAMPS[h]) for x in ms), []); pl.scene(q['sun'], q['sky'], L, others=ms[1:]); E = np.full((nz, nx, 4), np.nan)
            for j in range(nz):
                for i in range(nx):
                    f = free((x0 + i * dx, z0 + j * dz), S)
                    if f: E[j, i] = seen(pl.sc, (f[0], 1.6, f[1]), EXPO[h])
            for j, i in np.argwhere(np.isnan(E[..., 0])): k = np.argwhere(~np.isnan(E[..., 0])); E[j, i] = E[tuple(k[np.argmin(((k - [j, i]) ** 2).sum(1))])]
            E = calm(E); f = f'{out}/{s}-{h}.glow'; b = gzip.decompress(open(f, 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; head = json.loads(b[8:8 + n]); head['eye'] = dict(head.get('eye') or {}, grid=dict(at=list(AT), e=[round(float(v), 3) for v in E.ravel()])); put(f, head, [np.frombuffer(b[8 + n:], np.uint8)]); print(s, h, round(time.time() - t), 's', 'from', round(float(np.nanmin(E)), 3), 'to', round(float(np.nanmax(E)), 3), flush=True)
