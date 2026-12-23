"""python3 strefit.py <spp> t,t,… [share] : how much lighter or darker, warmer or colder each of the stair's paints stands in the film than as drawn, each frame's own exposure and white taken out"""
import sys, light; sys.path.insert(0, '/home/claude/vb/sfm'); from view import *; import block32 as B, mats; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
import sortho as SO; from see import vframe
M = mats.M; spp, T = int(sys.argv[1]), [float(t) for t in sys.argv[2].split(',')]; S = SO.load(); a5, lo = B.fifth().done(), B.lower().done(); fa = B.outside_all(2013).done(); q = light.hour('chieu', True)
W, H = 400, 225; rows = []; lin_ = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
LK = {}
def ids(me, others):
    P, Tr, N, n = [], [], [], 0
    for m in (me, *others): P.append(m['P']); Tr.append(m['T'] + n); N += [m['mats'][i] if 'mats' in m else i for i in m['M']]; n += len(m['P'])
    V = np.concatenate(P).astype(np.float32)[np.concatenate(Tr)]; sc = rtcs.EmbreeScene(); TriangleMesh(sc, V); return sc, np.array([str(x) for x in N])
for t in T:
    k = t < 110
    if k not in LK:
        me, ot = (a5, lo) if k else (lo, a5); L = Look(me, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.pl.scene(q['sun'], q['sky'], [], (), 0, others=[ot, fa]); LK[k] = (L, *ids(me, (ot, fa)))
    L, sc, names = LK[k]; R, tv = S.rt(S.cam[t]); eye = -R.T @ tv; o, a, n, z = L.pl.sc.image(np.array(eye, float), np.asarray(R), 1075 * W / 1280, W, H, None, spp, 5); o = denoise(o, a, n)
    x, y = np.meshgrid((np.arange(W) + .5 - W / 2) / (1075 * W / 1280), (np.arange(H) + .5 - H / 2) / (1075 * W / 1280)); d = np.stack([x, y, np.ones_like(x)], -1).reshape(-1, 3) @ R; d /= np.linalg.norm(d, axis=1)[:, None]
    r = sc.run(np.ascontiguousarray(np.tile(eye, (len(d), 1)), np.float32), np.ascontiguousarray(d, np.float32), query='INTERSECT', output=True); p = r['primID'].reshape(H, W); g_ = lin_(cv2.resize(vframe(3110, t), (W, H), interpolation=cv2.INTER_AREA)[..., ::-1] / 255.); f = np.maximum(g_ - .002, 1e-4); f = f / (1 - .8 * np.minimum(f, .95)); l_ = f @ [.3, .5, .2]; f = f * ((l_ / 2.25) ** (1 / 1.3) / l_)[..., None]; ok = (p >= 0) & (g_.max(-1) < .80) & (g_.min(-1) > .003) & (o.min(-1) > 1e-4); nm = np.where(p >= 0, names[np.maximum(p, 0)], '')
    for m in set(nm[ok]):
        w = ok & (cv2.erode((nm == m).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
        if w.sum() > 60 and not (m == 'limepier' and t > 72) and not (t == 104.4 and m in ('ste', 'stl', 'stepcement', 'copecem')): rows.append((t, m, np.median(np.log(f[w]) - np.log(o[w]), 0), w.sum(), np.median(np.log(f[w]), 0)))
    print(t, end=' ', flush=True)
ts = sorted({r[0] for r in rows}); ms = sorted({r[1] for r in rows}); A = []; b = []; w = []
for t, m, r, n, _ in rows: v = np.zeros(len(ts) + len(ms)); v[ts.index(t)] = 1; v[len(ts) + ms.index(m)] = 1; A.append(v); b.append(r); w.append(min(n, 3000) ** .5)
A, b, w = np.array(A), np.array(b), np.array(w); pr = np.zeros((len(ms), len(ts) + len(ms))); pr[np.arange(len(ms)), len(ts) + np.arange(len(ms))] = 1; u = np.ones(len(A))
for _ in range(12): X = np.linalg.lstsq(np.r_[A * (w * u)[:, None], pr * np.array([200. if m in ('bal', 'stm') else 1.5 for m in ms])[:, None]], np.r_[b * (w * u)[:, None], np.zeros((len(ms), 3))], rcond=None)[0]; e = np.abs(A @ X - b).max(1); u = 1 / np.maximum(1, e / .15) ** .5
print('\nexposure, white by frame'); [print(f'  {t:6g}', np.exp(X[i]).round(2), 'warm', (np.exp(X[i][0] - X[i][2])).round(2)) for i, t in enumerate(ts)]
print('paint: film / drawn'); [print(f'  {m:26s}', np.exp(X[len(ts) + i]).round(2), ' '.join(f'{r[0]:g}:{np.exp((r[2] - X[ts.index(r[0])])).round(2)}' for r in sorted(rows) if r[1] == m)[:230]) for i, m in enumerate(ms)]

if len(sys.argv) > 3:                                                               # takes that share of the way
    import json, os; F = 'pic/stby.json'; by = json.load(open(F)) if os.path.exists(F) else {}; k = float(sys.argv[3]); import stpaint
    for m in ('stw', 'stm', 'stu', 'stl', 'ste', 'stp', 'bal', 'stq', 'stf', 'stc', 'stepcement', 'copecem', 'limepier', 'postcem', 'stairpink', 'limejamb', 'crosswall', 'stw4', 'stm4', 'landcem'):
        if m in ms and m not in ('bal', 'stm'): by[m] = [round(float(np.clip(a * np.exp(k * d), .2, 5)), 3) for a, d in zip(by.get(m, (1, 1, 1)), X[len(ts) + ms.index(m)])]
    by['landcem'] = by.get('stf', [1, 1, 1]); json.dump(by, open(F, 'w'), indent=0); [print(f'{n:12s} now', stpaint.tint(n).round(3), 'by', by[n]) for n in by]

ins = [i for i, r in enumerate(rows) if r[1] in ('stw', 'stm', 'stu', 'stl', 'ste', 'stp', 'bal', 'stq', 'stf', 'stc', 'stepcement', 'copecem', 'postcem', 'stairpink')]; res = (A @ X - b)[ins]; ww = w[ins] ** 2; print('misfit inside', np.sqrt((np.minimum(res ** 2, .5) * ww[:, None]).sum(0) / ww.sum()).round(3), 'white by frame', np.std([X[i][0] - X[i][2] for i in range(len(ts))]).round(3))
