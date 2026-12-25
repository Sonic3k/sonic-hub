"""thunoi.py <hour> <spp> name:u,v,eye,heading,pitch,fov …: the temple traced as it stands in the makers now, seen from where one would stand (heading 0: up the temple), before anything is baked"""
import sys, time, os; sys.path.insert(0, '/home/claude/vm/make'); from bake import *; from bake import kit as kit_
import noi, cv2, hashlib, glob
def src(): return hashlib.md5(b''.join(open(f, 'rb').read() for f in sorted(glob.glob('/home/claude/vm/make/*.py')) if os.path.basename(f) in ('temple.py', 'site_.py', 'noi.py', 'hinh.py', 'tk.py', 'kit.py', 'khac.py', 'bay.py', 'vmats.py', 'hoavan2.py'))).hexdigest()[:8]
def run(hour, spp, eyes_, W=720, H=450, out='/home/claude/vm/tour', bays='vm-bay-b'):
    t = time.time(); f = f'/tmp/thunoi-{src()}.pkl'
    if os.path.exists(f): K = pickle.load(open(f, 'rb'))
    else: K = [kit_(core), kit_(hoc), kit_(noi.do_), kit_(noi.hocdo), kit_(noi.hoctuong), kit_(noi.biada), SETS[bays]()] + list(pickle.load(open('/home/claude/vm/make/quanh.pkl', 'rb'))); [os.remove(q) for q in glob.glob('/tmp/thunoi-*.pkl')]; pickle.dump(K, open(f, 'wb'))
    [M.setdefault(k, dict(color='#ffffff', rough=r, **({'metal': .55} if k[:5] == 'g_kim' else {}), **({'two': True} if k[-1] == '2' else {}))) for a, r in (('g_tho', .88), ('g_bong', .40), ('g_kim', .42)) for k in (a, a + '2')]
    for m in K:                                                    # (materials gop() names are made when a kit is made: read from a file they must be made again)
        for n in m['mats']:
            if n not in M: b = n[2:].removesuffix('_c'); d = next(v for k, v in M.items() if v.get('map') == b and not k.startswith('g_') and (n.endswith('_c')) == bool(v.get('alpha'))); M[n] = {**{q: v for q, v in d.items() if q != 'color'}, 'color': '#ffffff'}
    q = light.hour(hour, True); L = sum((lampsof(x, DEN[hour]) for x in K), []) + (pho.forTracer(RINGS) if hour == 'toi' else [])
    pl = Place.__new__(Place); pl.m, pl.mats, pl.pics, pl.near = K[0], M, '/home/claude/vm/make/tex', .0012; pl.LM = np.full((len(K[0]['P']), 2), -1.); sc = pl.scene(q['sun'], q['sky'], L, (), 0, others=K[1:]); print('ready', round(time.time() - t), 's', flush=True)
    for e in eyes_:
        n, a = e.split(':'); u, v, y, h, p, fov = [float(x) for x in a.split(',')]; x, z = spot(u, v); th = math.radians(h - TURN if 0 else h); d = np.array([math.sin(th), 0, -math.cos(th)]); c, s = math.cos(math.radians(TURN)), math.sin(math.radians(TURN)); d = np.array([d[0] * c + d[2] * s, 0, -d[0] * s + d[2] * c]); R = look((d[0] * math.cos(math.radians(p)), d[2] * math.cos(math.radians(p))), math.sin(math.radians(p)))
        im, al, nn, _ = sc.image(np.array([x, G + y, z]), R, H / 2 / math.tan(math.radians(fov / 2)), W, H, None, spp, 5); im = denoise(np.maximum(im, 0), al, nn); im = im / (np.percentile(im @ [.3, .59, .11], 82) + 1e-6) * .62; im = np.clip(im * (1 + im / 6) / (1 + im), 0, 1) ** (1 / 2.2); cv2.imwrite(f'{out}/n_{n}.jpg', (im[..., ::-1] * 255).astype(np.uint8), [1, 90]); print(n, round(time.time() - t), 's', flush=True)
if __name__ == '__main__': run(sys.argv[1], int(sys.argv[2]), sys.argv[3:])
