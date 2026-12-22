"""The flat parts of the room as pieces of one picture: every plane with something larger than a hand on it becomes a chart, a rectangle of
texels lying on that plane, so that its light can be kept finely. What is not flat (or small) takes its light from the volume.

A chart: its corner `o`, its two directions `u`, `v` (unit vectors) and normal `n`, its size in texels `w` × `h` of `s` metres each, where it lies
in the picture `x`, `y`. The page finds a vertex's chart by the same numbers (lit.js)."""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); PLACE = os.path.abspath(os.path.join(HERE, '..', '..'))
PHASES = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import {{ PHASE }} from 'file://{PLACE}/phases.js'; console.log(JSON.stringify(PHASE))"]))
PHASE = next((a for a in sys.argv[1:] if a in PHASES), 'ngay-dau'); B = os.path.join(HERE, 'build', PHASE)          # (which stretch of his stay: the first argument of bake.py and pack.py)


def burn():
    """what burns at each hour in this phase, as the page has it (lit.js: BURN, burnsIn; the first evening has only its night: meta.js)"""
    q, one = json.loads(subprocess.check_output(['node', '-e', "const s = require('fs').readFileSync(process.argv[1], 'utf8'); console.log(JSON.stringify([/export const BURN = (\\{[\\s\\S]*?\\n\\});/, /\\nconst ONE_LAMP = (\\{.*\\});/].map(r => eval('(' + s.match(r)[1] + ')'))))", os.path.join(HERE, '..', '..', 'lit.js')])); now = PHASES[PHASE]
    if not now['lamp']: q['toi'] = one
    for h in q.values(): h['lamps'] = {l: k for l, k in h['lamps'].items() if (l != 'den-may' or now['lamp']) and (l != 'hanh-lang' or now['ajar'])}
    return q


HOURS = ('toi',) if PHASE == 'toi-dau' else ('sang', 'chieu', 'toi')


def room():
    h = json.load(open(f'{B}/room.json')); raw = open(f'{B}/room.bin', 'rb').read(); g = lambda k, t: np.frombuffer(raw, t, h['at'][k][1] // np.dtype(t).itemsize, h['at'][k][0])
    s = [dict(q, P=g(f'P{i}', np.float32).reshape(-1, 3), Q=g(f'Q{i}', np.float32).reshape(-1, 3), I=g(f'I{i}', np.uint32).reshape(-1, 3)) for i, q in enumerate(h['sheets'])]
    s_ = dict(P=g('TP', np.float32).reshape(-1, 3), N=g('TN', np.float32).reshape(-1, 3), I=g('TI', np.uint32).reshape(-1, 3), names=h['things']) if 'things' in h else None; room.things = s_
    return g('tri', np.float32).reshape(-1, 3, 3), g('col', np.float32).reshape(-1, 3), g('tag', np.uint8), s


def frame(n):
    """two directions on a plane: along the walls where it can be"""
    n = n / np.linalg.norm(n); a = np.array([1., 0, 0]) if abs(n[0]) < .75 else np.array([0, 0, 1.]); 
    if abs(n[1]) < .9: v = np.array([0, 1., 0]) - n * n[1]; v /= np.linalg.norm(v); return np.cross(v, n), v
    u = a - n * (a @ n); u /= np.linalg.norm(u); return u, np.cross(n, u)


def charts(tri, tag, sheets, least=.02, size=1024):
    cloth = np.zeros(len(tri), bool)
    for s in sheets: cloth[s['first']:s['first'] + s['count']] = True
    e1, e2 = tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]; n = np.cross(e1, e2).astype(np.float64); A = np.linalg.norm(n, axis=1) / 2; ok = (A > 1e-9) & ~cloth & ((tag & 31) == 0); n[ok] /= 2 * A[ok, None]
    d = (n * tri.mean(1)).sum(1); idx = np.flatnonzero(ok); key = np.concatenate([np.round(n[idx] * 400), np.round(d[idx, None] / .0012)], 1).astype(np.int64)
    # planes: triangles that share a direction (to a seventh of a degree) and a distance (to a millimetre), neighbours in the rounding joined
    _, inv = np.unique(key, axis=0, return_inverse=True); area = np.bincount(inv, A[idx]); keep = np.flatnonzero(area > least * .3); out = []; used = np.zeros(len(area), bool); mean = np.stack([np.bincount(inv, A[idx] * n[idx, k]) for k in range(3)], 1) / area[:, None]; md = np.bincount(inv, A[idx] * d[idx]) / area
    for k in keep[np.argsort(-area[keep])]:
        if used[k]: continue
        near = np.flatnonzero(~used & ((mean @ mean[k]) > .99999) & (np.abs(md - md[k]) < .0016)); used[near] = True; t = idx[np.isin(inv, near)]; nn = mean[k] / np.linalg.norm(mean[k]); dd = md[k]; u, v = frame(nn); q = tri[t].reshape(-1, 3); U, V = (q @ u).reshape(-1, 3), (q @ v).reshape(-1, 3)
        # one plane may hold things far apart: cut where nothing lies
        def cut(ids, depth=0):
            a = A[t[ids]].sum()
            if a < least: return []
            lo, hi = np.array([U[ids].min(), V[ids].min()]), np.array([U[ids].max(), V[ids].max()]); box = np.prod(hi - lo)
            if depth < 6:
                best = None
                for ax, Q in ((0, U), (1, V)):
                    m0, m1 = Q[ids].min(1), Q[ids].max(1); o = np.argsort(m0); reach = np.maximum.accumulate(m1[o]); gap = m0[o][1:] - reach[:-1]
                    if len(gap): 
                        j = int(np.argmax(gap))
                        if gap[j] > .06 and (best is None or gap[j] > best[0]): best = (gap[j], ids[o[:j + 1]], ids[o[j + 1:]])
                if best and (a < .8 * box or best[0] > .25): return cut(best[1], depth + 1) + cut(best[2], depth + 1)
            return [(ids, lo, hi, a)]
        for ids, lo, hi, a in cut(np.arange(len(t))):
            if min(hi - lo) < .02 or a < .16 * np.prod(hi - lo) and a < .3: continue
            out.append(dict(n=nn, d=dd, u=u, v=v, lo=lo, hi=hi, area=a, tris=t[ids]))
    return out


def lay(C, W=1024, fine=1.):
    """texel sizes (floors and tops finer than ceilings), then everything into a picture W wide, row by row"""
    for c in C:
        up = c['n'][1]; big = c['area'] > 1.5; s = c.get('step', .0135 if up > .9 else .026 if up < -.9 and big else .019 if big else .0125) * fine
        m = c['hi'] - c['lo']; c['w'], c['h'] = c.get('size') or [int(np.clip(np.ceil(q / s) + 1, 3, 500)) for q in m]; c['s'] = [float(m[0] / (c['w'] - 1)), float(m[1] / (c['h'] - 1))]          # the outermost texels' centres lie on the edges
    x = y = row = 0; cell = lambda q: (q + 2 + 7) // 8 * 8                                     # (whole blocks of eight, a texel to spare on every side: what packs the picture works in such blocks)
    for c in sorted(C, key=lambda c: (-cell(c['h']), -c['w'])):
        if x + cell(c['w']) > W: x = 0; y += row; row = 0
        c['x'], c['y'] = x + 1, y + 1; x += cell(c['w']); row = max(row, cell(c['h']))
    return y + row


if __name__ == '__main__':
    tri, col, tag, sheets = room(); C = charts(tri, tag, sheets); H = lay(C); a = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2
    print(len(C), 'charts, picture 1024 ×', H, '·', sum(c['w'] * c['h'] for c in C), 'texels ·', sum(len(c['tris']) for c in C), 'of', len(tri), 'triangles · area %.1f of %.1f m²' % (sum(c['area'] for c in C), a.sum()))
    for c in C[:60]: print('n', c['n'].round(3), 'd %.3f' % c['d'], 'lo', c['lo'].round(2), 'hi', c['hi'].round(2), 'area %.3f' % c['area'], c['w'], c['h'])
