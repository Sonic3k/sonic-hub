"""python3 bake.py <sets> <hours> <spp> <out> [--shapes] [--second=<spp>] [--scale=<k>] [--corners=<spp> [--page=<spp> [--whole]]] [--eyes]: the school's sets, each lit among what stands round it (sets.py: WITH).
--corners: the light is written already; the corners' own light, and with --page the pages' too (where little light comes in: SHADY; --whole: all over), is worked out again by a second look at what is written; --corners=0 leaves the corners as they are"""
import sys, os, json, time; sys.path.insert(0, '/home/claude/sch/make')
import light, grime; from glowpack import *; import sets, sets_out, smats, nhaa as A, room14 as R, sol; M = smats.M; light.NORTH = 12.2
FLAG = [a for a in sys.argv[1:] if a[:2] == '--']; ARG = [a for a in sys.argv[1:] if a[:2] != '--']; opt = lambda n, d=None: next((a.split('=')[1] for a in FLAG if a.startswith(f'--{n}=')), d)
T_ = np.array([.93, 1.0, 1.03]); LAMPS = dict(sang=dict(tubeb=T_ * 2.4), chieu=dict(tubeb=T_ * 2.0), toi=dict(tubeb=T_ * .54, tubek=T_ * .50, bulbg=np.array([1., .86, .66]) * 5, street=np.array([1., .86, .62]) * 9)); EXPO = dict(sang=22., chieu=34., toi=60.); GLOW = dict(sang=dict(tubeb=3), chieu=dict(tubeb=3.5), toi=dict(tubeb=5, tubek=5, bulbg=6, street=8, panes=1.1))
grime.WALLS = grime.WALLS + ('ochre', 'ochre2', 'cream', 'white', 'yel', 'oldyel', 'grey', 'gflat', 'ceilw'); grime.FLATS = grime.FLATS + ('slabs', 'court', 'drive', 'asph', 'pave', 'kerb', 'roofA', 'roofold', 'roofred', 'roofsheet', 'slabs~', 'court~', 'drive~')
L2 = A.L2; BOX = dict(                                                  # where a camera's eye settles: box, the spot it is judged from
 room14=((22.2, L2 - .3, -10.9, 30.95, L2 + 4.1, -3.6), (25.6, L2 + 1.5, -6.6)), stairup=((.7, L2 - 2.2, -11.2, 5.0, L2 + 4.1, -.4), (3.0, L2 + 1.5, -2.0)), stairdown=((.7, 0, -11.2, 5.0, L2 - 2.2, -.4), (3.0, 2., -2.6)), corrw=((5.0, L2 - .3, -3.6, 36, L2 + 4.1, -.4), (20.2, L2 + 1.5, -1.9)), corrm=((36, L2 - .3, -3.6, 60, L2 + 4.1, -.4), (47., L2 + 1.5, -1.9)), corre=((60, L2 - .3, -3.6, 83, L2 + 4.1, -.4), (70., L2 + 1.5, -1.9)),
 arcade=((5.0, 0, -11, 83, 4.8, -.3), (30., 1.95, -1.9)), arce=((66, 0, -3.8, 83, 4.8, -.3), (76., 1.95, -1.9)), court=((6, -1, 12, 30, 20, 52), (20.4, 1.6, 30)), yard=((-.4, -1, -.3, 74, 20, 56), (47., 1.6, 20)), gate=((-30, -1, -40, -.4, 20, 130), (-4.4, 1.6, 46.2)), loi=((30.9, -1, 51.6, 32.4, 3.6, 59.4), (31.65, 1.6, 55.4)), sanxe=((28.4, -1, 55.6, 44.3, 12, 78.6), (33.6, 1.6, 69.6)), south=((-.4, -1, 56, 90, 20, 130), (38, 1.6, 78)), sky=((-400, -10, -400, 400, 400, 400), (40, 26, 50)),
 # corners he may wander into, each far brighter or darker than what it opens off: the alley behind the row, the one behind the main building, the walks under the east house's arches, that of the old classrooms, the lavatory, under the new house, the open ground behind it
 corner=((-7.4, -1, -14.8, .75, 20, 3.4), (-1.2, 1.6, -9.5)), alley=((-7.4, -1, 3.4, -2.7, 20, 41.4), (-4.9, 1.6, 22)), behind=((-2.7, -1, -14.8, 95, 20, -10.9), (36, 1.6, -12.9)), wing=((73.2, -1, 3.8, 75.7, 4.4, 25.3), (74.4, 1.8, 12.7)), east=((68.2, -1, 27, 70.6, 4.4, 57.2), (69.4, 1.8, 42)), old=((32.3, .2, 54.6, 59.6, 3.4, 56.3), (46, 2., 55.5)), wc=((40.02, 0, 63.9, 44.3, 3.2, 70.3), (41.8, 1.65, 67.2)), under=((29.4, -1, 50.5, 68.3, 4.2, 65.7), (48, 1.65, 58.5)), open=((48, -1, 65.7, 90, 20, 130), (64, 1.6, 86)))
OF = dict(trong=('room14', 'stairup', 'stairdown', 'corrw', 'corrm', 'corre'), chung=('arcade', 'arce', 'court', 'yard', 'gate', 'sky', 'behind', 'wing', 'east'), moi=('gate', 'south', 'yard', 'court', 'corner', 'alley', 'wing', 'east', 'under', 'open'), xua=('sanxe', 'loi', 'corner', 'alley', 'wc'), cu=('old',))
def eyes(sc, base, names):
    o = {}
    for n in names:
        e = BOX[n][1]; q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, dep = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] - .05, e[2] - np.cos(a))), 60, 96, 64, None, 32, 5); l = np.maximum(im @ [.3, .59, .11], 1e-5) * base; near = np.asarray(dep) < 200; m = near if near.mean() > .15 else np.ones(l.shape, bool); v = np.exp(np.log(l[m]).mean() * .7 + np.log(np.percentile(l[m], 80)) * .3); a1 = (.17 / v) ** .78; a2 = 1. * .82 / np.percentile(l[m], 94); q.append(float((a1 ** -3 + a2 ** -3) ** (-1 / 3)))
        gm = float(np.exp(np.mean(np.log(q)))); o[n] = [round(float(np.clip(max(v, .55 * gm), .015, 6.5)), 3) for v in q]
    return o
class Zone:
    """the rooms whose polished floors mirror them"""
    names = ['', 'r14', 'cor']
    def __call__(s, c, m): z = np.zeros(len(c), int); z[(c[:, 0] > R.RX0 - .05) & (c[:, 0] < R.RX1 + .05) & (c[:, 1] > L2 - .1) & (c[:, 2] > R.RZ0 - .05) & (c[:, 2] < R.RZ1 + .05)] = 1; z[(c[:, 1] > L2 - .1) & (c[:, 2] >= A.ZP - .02) & (c[:, 2] < 0)] = 2; return z
    heads = [dict(id='r14', eye=[26.4, L2 + 1.7, -7.2], lo=[R.RX0, L2, R.RZ0], hi=[R.RX1, L2 + 4., R.RZ1]), dict(id='cor', eye=[20.2, L2 + 1.6, -1.95], lo=[A.X0 + .45, L2, A.ZP], hi=[A.X1 - .45, L2 + 3.98, A.ZC])]
def portals():
    o = []; w, h = 2 * A.WW, A.H2_
    for i in A.R14: o.append([A.ctr(i) - A.WW, A.Y2, A.ZN - .3, w, 0, 0, 0, h, 0])
    for i in range(19): o.append([A.ctr(i) - A.WW, A.Y2, .3, w, 0, 0, 0, h, 0])
    o.append([A.X0 - .3, A.Y2, -2.5, 0, 0, 1.1, 0, h, 0]); o.append([A.XN - A.WW, A.Y2, A.ZN - .3, w, 0, 0, 0, h, 0]); return o
# the shade in the photographs is grey, not blue: the camera had made its peace with the sky (slabs in the shade #9d9b9c, the front #b09864). Out of doors, then indoors
TINT = dict(sang=((1.22, 1., .87), (1.08, 1., .95)), chieu=((1.12, 1., .92), (1.05, 1., .96)), toi=((1., 1., 1.), (1., 1., 1.)))
SC = dict(chung=1.35, cay=1., trong=1.35, xua=1.35, xe=1., cu=1.4, dang=1.2, moi=1.15, oa=1.1, ob=1.1, oc=1.1, od=1.1); PW = dict(oa=2048, ob=1024, oc=1024, od=1024, chung=4096, cay=1024, trong=2048, xua=2048, xe=256, cu=1024, dang=1024, moi=2048)
def stairways():
    """the openings of the stairs' hall: its door to the yard, the lattice and the windows in the west wall, the window in the north one"""
    x, (z0, z1, t) = A.X0 - .3, A.W0; o = [[A.D0[0], A.L1, .3, A.D0[1] - A.D0[0], 0, 0, 0, A.D0T - A.L1, 0], [x, A.L1, z0, 0, 0, z1 - z0, 0, t - A.L1, 0], [x, A.Y2, -1.95 - A.WW, 0, 0, 2 * A.WW, 0, A.H2_, 0], [A.XN - A.WW, A.Y2, A.ZN - .3, 2 * A.WW, 0, 0, 0, A.H2_, 0]]
    return o + [[x, y, q - .55, 0, 0, 1.1, 0, 2.4, 0] for q in A.ENDW for y in (1.4, 6.35)]
# where a second look is taken at the page as well, and by which openings the light comes in there (none named: as at the first look): the arcade; corridor and room upstairs; the stairs
SHADY = dict(chung=((BOX['arcade'][0], None),), trong=(((5.06, 0, -12, 84, 12, .5), None), ((.7, 0, -12, 5.06, 12, .5), stairways)))
def behind(pl, im, reach=.12, floor=.5):
    """the page where something hangs or stands close before a wall (a pilaster, a board, a cupboard): what it hides is dark, and that came through at its edges, in red and green once the page was packed. And where a wall goes on below the floor that meets it: the light from under the house came up at its foot. Both take the light from beside them"""
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    (r, c), P, N, M_, ok = pl.where(); T = pl.m['T']; V = pl.m['P']; sc = rs.EmbreeScene(); TriangleMesh(sc, V.astype(np.float32), T.astype(np.int32)); n = N / np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]; far = sc.run((P + n * 2e-3).astype(np.float32), n.astype(np.float32), dists=np.full(len(P), reach, np.float32), query='OCCLUDED')
    h = np.asarray(far) != -1; w = np.flatnonzero((np.abs(n[:, 1]) < .3) & ~h); up = np.asarray(sc.run((P[w] + n[w] * .012 - [0, .004, 0]).astype(np.float32), np.tile(np.float32([0, 1, 0]), (len(w), 1)), dists=np.full(len(w), floor, np.float32))); g = up >= 0; f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); f = f[:, 1] / np.maximum(np.linalg.norm(f, axis=1), 1e-12); h[w[g]] = f[up[g]] > .9
    hid = np.zeros(pl.tri.shape, bool); hid[r, c] = h; print(f'  {hid.sum()} texels lie behind something or under a floor', flush=True); return np.where(hid[..., None], fill(np.where(hid[..., None], 0, im).astype(np.float32), (pl.tri >= 0) & ~hid), im)
def again(pl, path, g, corner, page, dirt, parts, relight, near=False):
    """48 rays a corner leave the thin sides of the piers, in the shade, black here and orange there, and 48 a texel leave smears on the arcade's walls. So out of doors too there is a second look (glow.c: glow_second), at the light that is already written: nearly free of grain"""
    import gzip, struct; b = gzip.decompress(open(path + '.glow', 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; head = json.loads(b[8:8 + n]); top = head['scale']; old = (np.load(path + '-page.npy') if os.path.exists(path + '-page.npy') else read_page(path + '.webp', top, pl.fine)) / g
    lib.glow_clamp.argtypes = [C.c_float]; lib.glow_clamp(1.5 * top / g)      # (no single ray may bring more than half as much again as the brightest thing the file holds: a corner a finger's breadth from a lit spot had caught one, and the foot of the parasol shone in the night)
    t = time.time(); tri = pl.sc.cover(pl.W, pl.H); true = pl.sc.map; pl.sc.map = lambda *a, **k: (old.copy(), np.zeros(tri.shape, np.float32), tri); full = old.copy(); pl.tri = tri; (r_, c_), P_, N_, M_, _ = pl.where(); q = np.array([bool(M[n.split('#')[0]].get('sol')) for n in pl.m['mats']])[M_] & (N_[:, 1] > .7)
    if q.any() and pl.sc.s.srad[0] > 0: full[r_[q], c_[q]] += (pl.sc.sun(P_[q] + [0, .003, 0], .1, 16)[:, None] * np.array(list(pl.sc.s.srad)) * pl.sc.s.sdir[1] / np.pi).astype(np.float32)
    V = pl.light(1, 48, 7, clean=False)[1]; k = pl.sc.second(full, np.maximum(V, 0), tri, len(pl.m['P']), len(pl.m['T'])); print('  bright spots:', *k, flush=True)
    if corner: V = pl.light(1, corner, 5, seed=2, clean=False)[1]; v = np.round(code(V[pl.vsrc] * g, top) * 255).astype(np.uint8); put(path + '.glow', head, [steps(np.stack([v[:, 0] - v[:, 1], v[:, 1], v[:, 2] - v[:, 1]], 1))])
    if not (page and parts): return
    F = dirt(np.ones_like(old)); new = old.copy(); (r, c), P, N, M_, ok = pl.where()
    for box, doors in parts:                                                # each part of the page, with the openings its light comes in by
        if doors: relight(doors()); pl.sc.second(full, np.maximum(V, 0), tri, len(pl.m['P']), len(pl.m['T']))
        t = time.time(); q = ((P > np.array(box[:3])) & (P < np.array(box[3:]))).all(1); some = np.full_like(tri, -1); some[r[q], c[q]] = tri[r[q], c[q]]; im, bad, _ = true(pl.W, pl.H, some, page, 5, seed=2, many=pl.many); print(f'  {q.sum()} texels of the page {time.time() - t:.0f} s', flush=True)
        on = (some >= 0) & (bad < .35); a = new / np.maximum(F, .05); a[on] = im[on]; a = denoise(a, lightmap=True); new[some >= 0] = (np.maximum(a, 0) * F)[some >= 0]; new = fill(new, tri >= 0)
    if near or pl.fine: new = behind(pl, new)
    if pl.fine: np.save(path + '-page.npy', (new * g).astype(np.float32))
    save_page(path + '.webp', new * g, top, 88 if pl.fine else 92, pl.fine)
def main():
    names, hs, spp, out = ARG[0].split(','), ARG[1].split(','), int(ARG[2]), ARG[3]; os.makedirs(out, exist_ok=True); made = {}
    def of(n): made[n] = made.get(n) or (sol.apart(sets.ALL[n]().done(), n) if n[0] != 'o' else sets.ALL[n]().done()); return made[n]
    for name in names:
        t = time.time(); [M[q].update(even=True) if name[0] != 'o' else M[q].pop('even', None) for q in smats.EVEN]; m = of(name); ins = name == 'trong'; z = Zone() if ins else None; pl = Place(m, M, '/home/claude/sch/tex', PW[name], 4096, SC[name] * float(opt('scale', 1)), z, apart=name[0] == 'o', fine=sets.FINE.get(name), foot=name != 'trong'); base = f'{out}/{name}'; pl.shapes(base + '.glow', Zone.heads if ins else (), dict()); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'{out}/solids-{name}.json', 'w'))
        if '--shapes' in FLAG: continue
        oth = [of(o) for o in sets.WITH[name]]
        for h in hs:
            q = light.hour(h, True); q['sky'] = (q['sky'] * np.array(TINT[h][ins] if name[0] != 'o' else (1., 1., 1.))).astype(q['sky'].dtype); L = sum((lampsof(x, LAMPS[h]) for x in (m, *oth)), []); pl.scene(q['sun'], q['sky'], L, portals() if ins else (), .6 if ins else 0, others=oth)
            def dirt(im):
                if ins: return im
                (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ground=0., ledges=(A.Y3 - .15, 5.42, A.TOP, A.Y2 - .1), strength=.55); return im
            if '--eyes' in FLAG:                                         # how open the eye is, alone: into the heads of what is written
                import gzip, struct; b = gzip.decompress(open(f'{base}-{h}.glow', 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; head = json.loads(b[8:8 + n]); e = eyes(pl.sc, EXPO[h], OF.get(name, ())); head.update(eye=e, box={q: [round(float(x), 2) for x in BOX[q][0]] for q in e}) if e else None; put(f'{base}-{h}.glow', head, [np.frombuffer(b[8 + n:], np.uint8)]); print(name, h, e, flush=True); continue
            if opt('corners'): again(pl, f'{base}-{h}', EXPO[h], int(opt('corners')), int(opt('page', 0)), dirt, (((-1e4,) * 3 + (1e4,) * 3, None),) if '--whole' in FLAG else SHADY.get(name, ()) if not opt('part') else SHADY[name][int(opt('part')):][:1], lambda doors: pl.sc.light(q['sun'], q['sky'], L, doors, .6), ins); print(name, h, 'again', round(time.time() - t), 's', flush=True); continue
            im, V = pl.light(spp, max(16, min(64, spp)), 7)
            sec = int(opt('second', 0))
            if ins and sec: im, V = pl.again(im, V, sec, max(32, sec // 2))
            im = dirt(im); g = EXPO[h]; e = eyes(pl.sc, g, OF.get(name, ())); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], q=92, extra=dict(**(dict(eye=e, box={n: [round(float(x), 2) for x in BOX[n][0]] for n in e}) if e else {}), **(dict(sol=dict(at=list(sol.OF[name]), c=sol.light(q, g))) if name in sol.OF and q['sun'] else {}))); print(name, h, round(time.time() - t), 's', e, flush=True)
if __name__ == '__main__': main()
