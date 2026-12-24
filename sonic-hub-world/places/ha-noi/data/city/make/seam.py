"""python3 seam.py squares from to : where the estate's own drawing and the streets round it meet. From: a folder with the estate's files as their light was traced (world/ha-noi: far.glow, far-<hour>.glow, .webp); to: the same, with
  · the light its faces get now that the squares stand there and not what had been drawn round it only to fill its view (the node `ring`): what that had shut in or shaded is as bright as the streets' own light has it
    (engine/city/work.js: lighter), and by night what the lamps of the streets throw into its ground, with what stands between left dark;
  · the towers of Liễu Giai, drawn as pictures for its windows, put with `ring`: the city has them itself.
And squares/../out/ghost.json: how high the estate stands, for the light of the squares round it (streets.js, city.js: `ghost`)"""
import sys, json, re, subprocess, numpy as np, cv2; H_ = '/home/claude/hn/'; sys.path[:0] = [H_ + 'make', H_ + 'repo/sonic-hub-world/places/van-bao-507/data/make']
import refit as RF, pack
G = -13.4; HOLD = (-14, -62, 40, 46); BOX = (-160, -160, 180, 180); CS = 1.; W, D = int((BOX[2] - BOX[0]) / CS), int((BOX[3] - BOX[1]) / CS); FINE = 2      # (heights by the metre; for the lamps by the half metre)
SKIP = ('leaves', 'frond', 'cl', 'railnet', 'chrome', 'mt', 'me'); HOURS = json.loads(subprocess.check_output(['node', '-e', f"import('{H_}web2/hours.js').then(m => console.log(JSON.stringify(m.HOURS)))"]))
def city(folder):
    """the lamps on the poles of the squares round about (x, height over the ground, z, strength: work.js, lampsOf), and how high their houses stand"""
    o, H = [], np.zeros((D * FINE, W * FINE), np.float32); k_ = FINE / CS
    for t in pack.walk(folder, lambda i, j: -1 <= i <= 0 and -1 <= j <= 0):
        O = np.array([t['i'], t['j']]) * 200.; sp = t['sp'].reshape(-1, 2) / 100. + O; sk = t['sk'].reshape(-1, 3)
        for (x, z), (k, a, _) in zip(sp, sk): a = a / 255 * 2 * np.pi; o += [(x + np.sin(a) * 2.2, 9.5, z - np.cos(a) * 2.2, 5.)] if k == 1 else [(x + np.sin(a) * 1.3, 6.2, z - np.cos(a) * 1.3, 1.9)] if k == 0 else []
        p = t['hp'].reshape(-1, 2) / 100. + O; at = np.r_[0, np.cumsum(t['hn'].astype(int))]
        for q in np.argsort(t['hh']): cv2.fillPoly(H, [np.round((p[at[q]:at[q + 1]] - BOX[:2]) * k_ - .5).astype(np.int32)], float(t['hh'][q]) / 100.)
    return np.array([l for l in o if BOX[0] < l[0] < BOX[2] and BOX[1] < l[2] < BOX[3]]), H
def raised(h, b, ring):
    """how high the estate's own shapes stand over each half metre (ring: with what fills its view)"""
    H = np.zeros((D * FINE, W * FINE), np.float32)
    for q in h['meshes']:
        if h['mats'][q['mat']]['id'] in SKIP or (q['node'] >= 0 and not (ring and h['nodes'][q['node']].get('name') == 'ring')): continue
        P = RF.points(b, q); t = P[RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(int)]; w = (t[:, :, 0].min(1) > BOX[0]) & (t[:, :, 0].max(1) < BOX[2]) & (t[:, :, 2].min(1) > BOX[1]) & (t[:, :, 2].max(1) < BOX[3]); t = t[w]
        if not len(t): continue
        A = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; n = np.clip((A / .05).astype(int), 1, 20000); r = np.random.default_rng(1); i = np.repeat(np.arange(len(t)), n); a, c = np.sqrt(r.random(len(i))), r.random(len(i)); p = t[i, 0] * (1 - a)[:, None] + t[i, 1] * (a * (1 - c))[:, None] + t[i, 2] * (a * c)[:, None]
        u, v = ((p[:, 0] - BOX[0]) / CS * FINE).astype(int), ((p[:, 2] - BOX[1]) / CS * FINE).astype(int); m = (u >= 0) & (v >= 0) & (u < W * FINE) & (v < D * FINE); np.maximum.at(H, (v[m], u[m]), (p[m, 1] - G).astype(np.float32))
    H[H < 2.6] = 0; return H
def shine(P, N, L, H):
    """what the lamps give at these points on faces that look along N: 0..1"""
    o = np.zeros(len(P)); P = P + N * .3; x, y, z = P[:, 0], P[:, 1] - G, P[:, 2]; c = CS / FINE; h_, w_ = H.shape
    for lx, ly, lz, s in L:
        dx, dy, dz = lx - x, ly - y, lz - z; d2 = dx * dx + dy * dy + dz * dz + 1; k = np.flatnonzero((d2 < 800) & (dy > .3))
        if not len(k): continue
        d = np.sqrt(d2[k]); cs = np.maximum(0, (N[k, 0] * dx[k] + N[k, 1] * dy[k] + N[k, 2] * dz[k]) / d) + .05; e = s * cs * np.minimum(3.6, (d / dy[k]) ** 2) * .62 / d2[k] * (1 - d2[k] / 800); m = e > 2e-4; k, e = k[m], e[m]; see = np.ones(len(k))
        if not len(k): continue
        for f in np.linspace(.04, .97, 48): u = ((x[k] + dx[k] * f - BOX[0]) / c).astype(int).clip(0, w_ - 1); v = ((z[k] + dz[k] * f - BOX[1]) / c).astype(int).clip(0, h_ - 1); see = np.where(f * np.hypot(dx[k], dz[k]) > 1.3, np.minimum(see, np.clip(1 - (H[v, u] - (y[k] + dy[k] * f)) / .6, 0, 1)), see)
        o[k] += e * see
    return np.minimum(1, o * 14)
STEPS = [2.5, 4, 6, 9, 13, 18, 25, 34, 46, 62, 84, 112, 146]; DIRS = [(np.cos((k + .5) / 12 * 2 * np.pi), np.sin((k + .5) / 12 * 2 * np.pi)) for k in range(12)]
def quick(P, N, H, hour):
    """the page's own light by day at these points (city.js: LIGHT; work.js: lighter), over π and in the hour's scale"""
    q = HOURS[hour]; Q = P + N * [1.1, .1, 1.1]; x, y, z = (Q[:, 0] - BOX[0]) / CS, Q[:, 1] - G, (Q[:, 2] - BOX[1]) / CS; up = N[:, 1] > .7; h_, w_ = H.shape; at = lambda a, b: H[b.astype(int).clip(0, h_ - 1), a.astype(int).clip(0, w_ - 1)]; hn = np.hypot(N[:, 0], N[:, 2]) + 1e-9; nx, nz = N[:, 0] / hn, N[:, 2] / hn; s = np.zeros(len(P)); w = np.zeros(len(P))
    for dx, dz in DIRS:
        c = np.where(up, 1, dx * nx + dz * nz); t = np.zeros(len(P))
        for d in STEPS: t = np.maximum(t, (at(x + dx * d / CS, z + dz * d / CS) - y) / d)
        sn = t / np.sqrt(1 + t * t); ok = c > .02; s += np.where(ok, np.where(up, 1 - sn * sn, c * (1 - sn)), 0); w += np.where(ok, np.where(up, 1, c), 0)
    o = s / np.maximum(w, 1e-9); sx, sy, sz = q['sun']['dir']; hl = np.hypot(sx, sz); v = np.where(up, sy, sx * nx + sz * nz); e = np.ones(len(P)); d = 2.
    while d < 150: e = np.minimum(e, np.clip(1 - (at(x + sx / hl * d / CS, z + sz / hl * d / CS) - (y + sy / hl * d)) / 1.5, 0, 1)); d += 2 if d < 30 else 5
    n2 = N * N; sky = sum(n2[:, a:a + 1] * np.where(N[:, a:a + 1] > 0, np.array(q[p]), np.array(m) if isinstance(m, np.ndarray) else np.array(q[m])) for a, p, m in ((0, 'e', 'w'), (1, 'up', sum(np.array(q[k]) for k in 'nesw') * .11), (2, 's', 'n')))
    sun = np.array(q['sun']['rgb']); return q['gain'] * (sky * np.minimum(1.25, .02 + o * (1.3 - .25 * np.maximum(N[:, 1], 0)))[:, None] + sun * (np.maximum(0, v) * e)[:, None] + sun * (.035 * np.minimum(1, o * 2))[:, None])
rad = lambda c, s: (2. ** (c.astype(float) / 255 * 16) - 1) * s; code = lambda l, s: np.round(np.log2(1 + np.maximum(l, 0) / s) / 16 * 255).clip(0, 255).astype(np.uint8)
def texels(h, b, size, near):
    """the page's points that the wide faces near the seam have there: where each lies in the world and which way it faces"""
    PH, PW = size; todo = {}
    for q in h['meshes']:
        P = RF.points(b, q); N = RF.arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; l = RF.arr(b, q, 'l', np.uint16, 2); own = l.max(1) >= 65500; I = RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(int); I = I[~own[I].any(1)]; I = I[near(P[I].mean(1))] if len(I) else I
        for t in I:
            uv = l[t] / 65535. * [PW, PH] - .5; lo = np.maximum(0, np.floor(uv.min(0) - 1).astype(int)); hi = np.minimum([PW - 1, PH - 1], np.ceil(uv.max(0) + 1).astype(int)); M = np.c_[uv, np.ones(3)].T; dt = abs(np.linalg.det(M))
            if dt < 1e-6: continue
            X, Y = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1)); bc = np.linalg.solve(M, np.stack([X.ravel(), Y.ravel(), np.ones(X.size)])); e = 1.2 / np.maximum(1e-6, dt / np.array([np.linalg.norm(uv[2] - uv[1]), np.linalg.norm(uv[0] - uv[2]), np.linalg.norm(uv[1] - uv[0])])); m = (bc > -e[:, None]).all(0); a = np.clip(bc[:, m], 0, 1); a /= a.sum(0)
            for key, p_ in zip((Y.ravel()[m] * PW + X.ravel()[m]).tolist(), np.c_[a.T @ P[t], a.T @ N[t], (bc[:, m].min(0) < 0)]):
                if key not in todo or p_[6] < todo[key][6]: todo[key] = p_
    K = np.fromiter(todo.keys(), np.int64); Q = np.array(list(todo.values())); return K, Q[:, :3], Q[:, 3:6] / np.maximum(1e-6, np.linalg.norm(Q[:, 3:6], axis=1))[:, None]
def to_ring(h, b, where):
    """the triangles whose middles `where` names go with what fills the view, and with it"""
    ring = next(i for i, n in enumerate(h['nodes']) if n.get('name') == 'ring'); k_ = 0
    for q in [q for q in h['meshes'] if q['node'] < 0]:
        T = np.uint32 if q['nv'] > 65535 else np.uint16; I = RF.arr(b, q, 'i', T, 1, q['ni']).reshape(-1, 3); w = where(RF.points(b, q)[I].mean(1))
        if not w.any(): continue
        k_ += int(w.sum()); n = dict(q, node=ring); RF.reindex(b, n, I[w], T); h['meshes'].append(n)
        if w.all(): h['meshes'].remove(q)
        else: RF.reindex(b, q, I[~w], T)
    print(k_, 'triangles of far towers go with the filling')
def main(sq, src, dst):
    L, HC = city(sq); alleys = np.array(json.load(open('/home/claude/vb/out/plot34.json')), np.float32); out = np.array([l for l in L if not (HOLD[0] < l[0] < HOLD[2] and HOLD[1] < l[2] < HOLD[3]) and cv2.pointPolygonTest(alleys, (float(l[0]), float(l[2])), False) < 0]);      # (the alleys to nhà 222C are not the city's either: waynet.py)
    h, b = RF.load(src + '/far.glow'); own, old = raised(h, b, False), raised(h, b, True); new = np.maximum(own, HC); thin = lambda a: a.reshape(D, FINE, W, FINE).max((1, 3)); print(len(L), 'lamps round about,', len(out), 'of them outside the estate')
    # how high it stands, by two metres, for the squares' own light
    x0, z0, x1, z1 = -80, -70, 62, 54; a = own[(z0 - BOX[1]) * FINE:(z1 - BOX[1]) * FINE, (x0 - BOX[0]) * FINE:(x1 - BOX[0]) * FINE]; a = np.median(a.reshape((z1 - z0) // 2, 2 * FINE, (x1 - x0) // 2, 2 * FINE).transpose(0, 2, 1, 3).reshape((z1 - z0) // 2, (x1 - x0) // 2, -1), 2); json.dump(dict(x=x0, z=z0, cell=2, rows=[''.join(chr(65 + min(25, int(round(v)))) for v in r) for r in a]), open(H_ + 'out/ghost.json', 'w'))
    near = lambda P: (P[:, 0] > -48) & (P[:, 0] < 62) & (P[:, 2] > -75) & (P[:, 2] < 60); to_ring(h, b, lambda c: c[:, 0] < -200)
    # two dark sheets of glass at the feet of the end houses, black to one who stands before them: as dusty as such panes are
    RF.tone(h, b, 'gl', lambda P, N: (P[:, 0] > 28.3) & (P[:, 0] < 28.8) & (P[:, 1] < G + 4.6) & (P[:, 2] > 36), (5., 5., 5.)); RF.tone(h, b, 'gl', lambda P, N: (P[:, 0] > 21.7) & (P[:, 0] < 22.4) & (P[:, 1] < G + 2.8) & (P[:, 2] > 41.5), (7., 7.5, 7.))
    V = [(q['v0'], RF.points(b, q), RF.arr(b, q, 'n', np.int8, 4)[:, :3] / 127., RF.arr(b, q, 'l', np.uint16, 2)) for q in h['meshes']]; sel = []
    for v0, P, N, l in V: k = np.flatnonzero((l.max(1) >= 65500) & near(P)); sel.append((v0 + k, P[k], N[k]))
    ci = np.concatenate([s[0] for s in sel]); ci, u_ = np.unique(ci, return_index=True); cp, cn = np.concatenate([s[1] for s in sel])[u_], np.concatenate([s[2] for s in sel])[u_]; tx = None
    import os
    for hour in ('sang', 'chieu', 'toi'):
        if not os.path.exists(f'{src}/far-{hour}.glow'): continue
        T, B = RF.load(f'{src}/far-{hour}.glow'); C = RF.dec(B, h['nv']); s = T['scale'] / (2 ** 16 - 1); pg = cv2.imread(f'{src}/far-{hour}.webp'); tx = tx or texels(h, b, pg.shape[:2], near); K, P, N = tx; f = pg.reshape(-1, 3); done = []
        for (p, n), get, put in (((cp, cn), lambda: C[ci], lambda v: C.__setitem__(ci, v)), ((P, N), lambda: f[K][:, ::-1], lambda v: f.__setitem__(K, v[:, ::-1]))):
            c = get(); l = rad(c, s)
            if hour == 'toi': w = shine(p, n, out, new); more = HOURS['toi']['gain'] * np.array(HOURS['toi']['lamp']) * w[:, None]; ch = w > .004; l2 = l + more
            else: a_, b_ = quick(p, n, thin(old), hour), quick(p, n, thin(new), hour); up = np.maximum(0, b_ - a_); up[n[:, 1] < -.5] = 0; ch = up.max(1) > .06 * b_.max(1); l2 = np.maximum(l, np.minimum(l + up, b_))
            c = c.copy(); c[ch] = code(l2[ch], s); put(c); done.append(int(ch.sum()))
        T['seam'] = 1; RF.save(f'{dst}/far-{hour}.glow', T, RF.enc(C)); cv2.imwrite(f'{dst}/far-{hour}.webp', pg, [cv2.IMWRITE_WEBP_QUALITY, 97]); print(hour, done[0], 'corners and', done[1], 'points of the page have more light', flush=True)
    RF.save(f'{dst}/far.glow', h, b)
if __name__ == '__main__': main(*sys.argv[1:4])
