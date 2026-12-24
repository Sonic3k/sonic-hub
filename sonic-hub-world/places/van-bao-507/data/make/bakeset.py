"""A place's rooms in phases, from its shapes to the files the page reads (engine/rooms.js): <phase>.glow, and for each hour <phase>-<hour>.glow and .webp.
A place's own bake file hands in what is its own and calls run(); the light is followed twice, as in bake_second.py"""
import os, time, json, numpy as np, light; from glowpack import *; from glow import look
class Zoner:
    """Z: rooms as the page knows them: (name, x0, y0, z0, x1, y1, z1, eye). What shines gets its room's picture, what is dull or moves none"""
    def __init__(s, Z, M): s.Z, s.M, s.names = Z, M, [''] + [z[0] for z in Z]
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, y0, z0, x1, y1, z1, e) in enumerate(s.Z): o[(c[:, 0] >= x0) & (c[:, 0] < x1) & (c[:, 1] >= y0) & (c[:, 1] < y1) & (c[:, 2] >= z0) & (c[:, 2] < z1) & (o == 0)] = i + 1
        dull = np.array([s.M[n].get('rough', .6) > .45 and not s.M[n].get('metal') for n in m['mats']]); o[dull[m['M']]] = 0; o[m['D'] >= 0] = 0; return o
def heads(Z, box=None):
    """each room's middle and its walls, for the picture in what shines there. box(name, lo, hi) → the walls where they are not the room's own"""
    o = []
    for n, x0, y0, z0, x1, y1, z1, e in Z: lo, hi = [x0, max(y0, 0.), z0], [x1, y1, z1]; lo, hi = box(n, lo, hi) if box else (lo, hi); o.append(dict(id=n, eye=list(e), lo=lo, hi=hi))
    return o
def apertures(sc, base, Z, lo=.22, hi=7):
    """how open an eye is in each room, toward each wind"""
    o = {}
    for n, *_, e in Z:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
        o[n] = [round(float(np.clip((.17 / (v * base)) ** .72, lo, hi)), 3) for v in q]
    return o
def evened(m, V, near=.22, least=.62):
    """the light on people (m['people']: the corners each is made of, from … to): arms and legs run into the body, and the corners in those seams, dark by right, would draw black slits across their coarse shapes.
    None is darker than `least` of what the corners beside it that face much the same way have"""
    from scipy.spatial import cKDTree; V = V.copy(); lum = V @ np.array([.3, .59, .11], np.float32)
    for a, b in m.get('people', ()):
        P, N, l = m['P'][a:b], m['N'][a:b], lum[a:b]; near_ = cKDTree(P).query_ball_point(P, near); new = l.copy(); C = V[a:b].copy()
        for i, q in enumerate(near_):
            q = np.array(q); q = q[(N[q] @ N[i]) > .25]; o = q[l[q] >= np.percentile(l[q], 60)]; f = least * l[o].mean()
            if l[i] < f: C[i] = V[a:b][o].mean(0) * least
        V[a:b] = C
    return V
def run(out, phases, hours, spp, made, M, Z, lamps, glow, expo, portals, north, box=None, W=2048, maxH=1280, scale=1, first=(22, 24), top=40.):
    os.makedirs(out, exist_ok=True); t = time.time(); light.NORTH = north
    for p in phases:
        m = made(p); pl = Place(m, M, os.environ.get('TEX', '/home/claude/vb/make/tex'), W, maxH, scale, Zoner(Z, M)); pl.shapes(f'{out}/{p}.glow', heads(Z, box), dict())
        for h in hours:
            q = light.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, lamps[h]), portals(), .6); pl.sc.through(); im, V = pl.light(*first, 7); im, V = pl.again(im, V, spp, max(48, spp // 2)); V = evened(m, V); g = expo[h]; ap = apertures(pl.sc, g, Z); tp = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, top); pl.write(f'{out}/{p}', h, im * g, V * g, scale=tp, lamps=glow[h], extra=dict(eye=ap)); print(p, h, round(time.time() - t), 's', flush=True)
def pictures(m, M, view, lamps, portals, hour, north, out, views, spp=20, W=780, H=585):
    """quick pictures by the same light: views 'x,y,z,tx,ty,tz,fov'"""
    light.NORTH = north; q = light.hour(hour); lk = view.Look(m, M, q['sun'], q['sky'], lampsof(m, lamps[hour]), portals(), .6); lk.auto = True; lk.pl.sc.through(); ims = []
    for v in views: e = [float(t) for t in v.split(',')]; ims.append(lk.pic(e[:3], e[3:6], fov=e[6] if len(e) > 6 else 65, W=W, H=H, spp=spp))
    view.sheet(ims, 2, out)
def solids(made, phases, path, by, plan=None, levels=(0,)):
    """<place>/solids.js: what stops the walker, from the model itself; what stands in every phase once, the rest by phase. plan: a picture of it from above, to choose standpoints by"""
    S = {p: [tuple(round(float(v), 3) for v in b) for b in made(p)['solids']] for p in phases}; S = {p: [b for b in v if b[4] - b[1] > .03 and b[3] > b[0] and b[5] > b[2]] for p, v in S.items()}; al = [b for b in S[phases[0]] if all(b in v for v in S.values())]
    row = lambda v: '[\n' + ''.join('    ' + ', '.join('[' + ', '.join(f'{x:g}' for x in b) + ']' for b in v[i:i + 5]) + ',\n' for i in range(0, len(v), 5)) + '  ]'
    open(path, 'w').write(f"/* What the walker cannot go through, written with the shapes ({by}): [x0, y0, z0, x1, y1, z1] in metres. `all` stands in every\n   phase, the rest in the phase it is named after. */\nexport const SOLIDS = {{\n  all: " + row(al) + ',\n' + ''.join(f'  {p}: ' + row([b for b in v if b not in al]) + ',\n' for p, v in S.items()) + '};\n')
    print({p: len(v) for p, v in S.items()}, 'in all', len(al))
    if plan:
        A = np.array([b for v in S.values() for b in v]); x0, z0, x1, z1 = A[:, 0].min() - .5, A[:, 2].min() - .5, A[:, 3].max() + .5, A[:, 5].max() + .5; k = min(50, 1500 / (z1 - z0)); O = []
        for p in phases:
            for lv in levels:
                im = np.full((int((z1 - z0) * k), int((x1 - x0) * k), 3), 255, np.uint8); f = lambda x, z: (int((x - x0) * k), int((z - z0) * k))
                for b in S[p]:
                    if b[1] < lv + 1.45 and b[4] > lv + .3: cv2.rectangle(im, f(b[0], b[2]), f(b[3], b[5]), (200, 200, 200) if b[4] - lv < 1.2 else (140, 140, 140), -1); cv2.rectangle(im, f(b[0], b[2]), f(b[3], b[5]), (60, 60, 60), 1)
                [cv2.putText(im, str(z), (2, f(0, z)[1]), 0, .35, (0, 0, 220), 1) for z in range(int(z0), int(z1), 1 if k > 30 else 2)]; [cv2.putText(im, str(x), (f(x, 0)[0], 10), 0, .35, (200, 0, 0), 1) for x in range(int(x0), int(x1) + 1, 1 if k > 30 else 2)]; O.append(im)
        cv2.imwrite(plan, np.hstack(O))
