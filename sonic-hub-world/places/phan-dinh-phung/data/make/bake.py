"""python3 bake.py <sets> <hours> <spp> <out> [--shapes] [--second=<spp>] [--scale=<k>]: the school's sets, each lit among what stands round it (sets.py: WITH)"""
import sys, os, json, time; sys.path.insert(0, '/home/claude/sch/make')
import light, grime; from glowpack import *; import sets, sets_out, smats, nhaa as A, room14 as R; M = smats.M; light.NORTH = 12.2
FLAG = [a for a in sys.argv[1:] if a[:2] == '--']; ARG = [a for a in sys.argv[1:] if a[:2] != '--']; opt = lambda n, d=None: next((a.split('=')[1] for a in FLAG if a.startswith(f'--{n}=')), d)
T_ = np.array([.93, 1.0, 1.03]); LAMPS = dict(sang=dict(tubeb=T_ * 2.4), chieu=dict(tubeb=T_ * 2.0), toi=dict(tubeb=T_ * .54, tubek=T_ * .50, bulbg=np.array([1., .86, .66]) * 5, street=np.array([1., .86, .62]) * 9)); EXPO = dict(sang=22., chieu=34., toi=60.); GLOW = dict(sang=dict(tubeb=3), chieu=dict(tubeb=3.5), toi=dict(tubeb=5, tubek=5, bulbg=6, street=8, panes=1.1))
grime.WALLS = grime.WALLS + ('ochre', 'ochre2', 'cream', 'white', 'yel', 'oldyel', 'grey', 'gflat', 'ceilw'); grime.FLATS = grime.FLATS + ('slabs', 'court', 'drive', 'asph', 'pave', 'kerb', 'roofA', 'roofold', 'roofred', 'roofsheet')
L2 = A.L2; BOX = dict(                                                  # where a camera's eye settles: box, the spot it is judged from
 room14=((22.2, L2 - .3, -10.9, 30.95, L2 + 4.1, -3.6), (25.6, L2 + 1.5, -6.6)), stairup=((.7, L2 - 2.2, -11.2, 5.0, L2 + 4.1, -.4), (3.0, L2 + 1.5, -2.0)), stairdown=((.7, 0, -11.2, 5.0, L2 - 2.2, -.4), (3.0, 2., -2.6)), corrw=((5.0, L2 - .3, -3.6, 36, L2 + 4.1, -.4), (20.2, L2 + 1.5, -1.9)), corrm=((36, L2 - .3, -3.6, 60, L2 + 4.1, -.4), (47., L2 + 1.5, -1.9)), corre=((60, L2 - .3, -3.6, 83, L2 + 4.1, -.4), (70., L2 + 1.5, -1.9)),
 arcade=((5.0, 0, -11, 83, 4.8, -.3), (30., 1.95, -1.9)), court=((6, -1, 12, 30, 20, 52), (20.4, 1.6, 30)), yard=((-.4, -1, -.3, 74, 20, 56), (47., 1.6, 20)), gate=((-30, -1, -40, -.4, 20, 130), (-4.4, 1.6, 46.2)), loi=((30.9, -1, 51.6, 32.4, 3.6, 59.4), (31.65, 1.6, 55.4)), sanxe=((28.4, -1, 55.6, 44.3, 12, 78.6), (33.6, 1.6, 69.6)), south=((-.4, -1, 56, 90, 20, 130), (38, 1.6, 78)), sky=((-400, -10, -400, 400, 400, 400), (40, 26, 50)))
OF = dict(trong=('room14', 'stairup', 'stairdown', 'corrw', 'corrm', 'corre'), chung=('arcade', 'court', 'yard', 'gate', 'sky'), moi=('gate', 'south', 'yard', 'court'), xua=('sanxe', 'loi'))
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
def main():
    names, hs, spp, out = ARG[0].split(','), ARG[1].split(','), int(ARG[2]), ARG[3]; os.makedirs(out, exist_ok=True); made = {}
    def of(n): made[n] = made.get(n) or sets.ALL[n]().done(); return made[n]
    for name in names:
        t = time.time(); m = of(name); ins = name == 'trong'; z = Zone() if ins else None; pl = Place(m, M, '/home/claude/sch/tex', PW[name], 4096, SC[name] * float(opt('scale', 1)), z); base = f'{out}/{name}'; pl.shapes(base + '.glow', Zone.heads if ins else (), dict()); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'{out}/solids-{name}.json', 'w'))
        if '--shapes' in FLAG: continue
        oth = [of(o) for o in sets.WITH[name]]
        for h in hs:
            q = light.hour(h, True); q['sky'] = (q['sky'] * np.array(TINT[h][ins] if name[0] != 'o' else (1., 1., 1.))).astype(q['sky'].dtype); L = sum((lampsof(x, LAMPS[h]) for x in (m, *oth)), []); pl.scene(q['sun'], q['sky'], L, portals() if ins else (), .6 if ins else 0, others=oth); im, V = pl.light(spp, max(16, min(64, spp)), 7)
            sec = int(opt('second', 0))
            if ins and sec: im, V = pl.again(im, V, sec, max(32, sec // 2))
            (r, c), P_, N_, M_, ok = pl.where()
            if not ins: im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ground=0., ledges=(A.Y3 - .15, 5.42, A.TOP, A.Y2 - .1), strength=.55)
            g = EXPO[h]; e = eyes(pl.sc, g, OF.get(name, ())); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], q=92, extra=dict(eye=e, box={n: [round(float(x), 2) for x in BOX[n][0]] for n in e}) if e else None); print(name, h, round(time.time() - t), 's', e, flush=True)
if __name__ == '__main__': main()
