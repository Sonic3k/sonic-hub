"""python3 bake.py <set> <hours> <spp> [--shapes]: one set of the school or of the two streets → ../out/<set>.glow, <set>-<hour>.webp/.glow (engine/glow.js). The shapes wear ../make/tex"""
import sys, time, cv2, light, grime, fine; from glowpack import *; import common, signs, school, lane, town, rings; from common import M, G0, Kit
EXPO = dict(sang=22, chieu=34, toi=60); WB = dict(sang=(1.17, .975, .82)); GLOW = dict(sang={}, chieu={}, toi=dict(street=8, panes=1.1, led=3, shop=1.6, tube=2.2, bulb=5, lantern=1.5))
LAMPS = dict(sang=dict(shop=(.10, .095, .08), hall=(9., 8.5, 7.1), hallb=(15., 11.8, 7.3)), chieu=dict(shop=(.45, .42, .34), hall=(6., 5.6, 4.6), hallb=(11., 8.7, 5.3), tube=(1.9, 2.0, 2.1)), toi=dict(shop=(.62, .57, .45), hall=(1.3, 1.2, .95), hallb=(2.8, 2.2, 1.3), street=(9., 7.7, 5.6), tube=(.54, .58, .60), bulb=(1.7, 1.28, .76), lantern=(.20, .078, .036)))
def lampset(n, h): return dict(LAMPS[h], shop=(.36, .355, .30)) if n[:3] == 'nbn' and h == 'sang' else LAMPS[h]              # (the shops of ngõ 294 had their light on when he came by in the morning)
OUT = '/home/claude/nbn/out'
grime.FLATS = (*grime.FLATS, 'sancu', 'lanecem', 'yardtile'); grime.WALLS = (*grime.WALLS, 'tuongcu')     # (these floors and this wall gather dirt as the flat's own do)
def atlas(name, *mods, W=2048):
    SG = signs.Atlas(name, W); [m.boards(SG) for m in mods]; SG.pack(); M.update(SG.mat()); return SG
M['tubes'] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='tube')
def nbn(era):
    def f(k): SG = atlas('b_school', school, lane); school.shapes(k, SG, era); lane.shapes(k, SG, era)
    return f
SETS = {}
def reg(n, f, ring, W=2048, H=2048, sc=1., low=1., dirt=.75, near=45, others=(), ground=-.06): SETS[n] = dict(f=f, ring=ring, W=W, H=H, sc=sc, low=low, dirt=dirt, near=near, others=others, ground=ground)
reg('nbn98', nbn('98'), [rings.NBN], H=2048, sc=1.25, low=.62, ground=-.35); [reg('nbn' + e, nbn(e), [rings.NBN], H=2048, sc=1.25, ground=-.35) for e in ('11', '14')]
import stsets; stsets.register(reg)
def done(n): k = Kit(lm=14); SETS[n]['f'](k); return k.done()
def rezone(n):
    """a set baked before small things were kept apart: the same light in the new order"""
    import gzip, struct
    S = SETS[n]; m = done(n); pl = Place(m, M, '/home/claude/nbn/make/tex', S['W'], S['H'], S['sc'], fine.zone1); p2 = Place(m, M, '/home/claude/nbn/make/tex', S['W'], S['H'], S['sc'], fine.zone); base = f'{OUT}/{n}'
    for h in ('sang', 'chieu', 'toi'):
        b = gzip.decompress(open(f'{base}-{h}.glow', 'rb').read()); k = struct.unpack('<I', b[4:8])[0]; head = json.loads(b[8:8 + k]); N = pl.nv; a = np.frombuffer(b, np.uint8, N * 3, 8 + k); c = np.zeros((N, 3), np.uint8)
        for i in range(3): z = a[i * N:(i + 1) * N]; c[:, i] = np.cumsum((z >> 1).astype(np.int64) ^ -(z & 1).astype(np.int64)) & 255
        c[:, 0] += c[:, 1]; c[:, 2] += c[:, 1]; V = np.zeros((len(m['P']), 3), np.uint8); V[pl.vsrc] = c; v = V[p2.vsrc]; q = put(f'{base}-{h}.glow', head, [steps(np.stack([v[:, 0] - v[:, 1], v[:, 1], v[:, 2] - v[:, 1]], 1))]); print(n, h, q)
    p2.shapes(base + '.glow')
def main():
    F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; n, hs, spp = A[0], A[1].split(','), int(A[2]); S = SETS[n]; t = time.time(); os.makedirs(OUT, exist_ok=True); m = done(n); base = f'{OUT}/{n}'
    pl = Place(m, M, '/home/claude/nbn/make/tex', S['W'], S['H'], S['sc'], fine.zone); pl.shapes(base + '.glow')
    if '--shapes' in F: return
    P = m['P']; x0, z0, x1, z1 = P[:, 0].min() - S['near'], P[:, 2].min() - S['near'], P[:, 0].max() + S['near'], P[:, 2].max() + S['near']; kt = Kit(lm=1); town.shapes(kt, x0, z0, x1, z1, [r for q in S['ring'] for r in [q]], S['low'], ground=S['ground']); O = [kt.done()]
    for w, e in S['others']: import stsets; ko = Kit(lm=1); stsets.st(w, e)(ko); O.append(ko.done())
    for h in hs:
        q = light.hour(h, True); L = lampsof(m, lampset(n, h)); pl.scene(q['sun'], q['sky'], L, (), 0, others=O); k = spp if h != 'toi' else max(9, spp * 3 // 4)
        if n[:3] == 'nbn':                                                     # the school's sets are looked at twice: once quickly, then with the bright spots of the first look sought out (glow.c: glow_second); a lane that lives by a few sunlit patches comes out free of blotches
            im1, V1 = pl.light(max(6, k // 3), 12, 5); im, V = pl.again(im1, V1, k, 40, 5); im = np.minimum(im, 1.5 * cv2.dilate(im1, np.ones((9, 9), np.uint8)) + .02 * float(np.median(im1[im1.max(2) > 0])))
        else: im, V = pl.light(k, 20 if spp > 12 else 16, 4)
        (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ledges=(G0 + 3.4, G0 + 6.7, G0 + 10., G0 + 13.3), strength=S['dirt'])
        if n[:3] == 'nbn': import dinh; im = dinh.mend(pl, im, m['mats'])
        g = EXPO[h] * np.array(WB.get(h, (1, 1, 1)), np.float32); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], q=88); print(n, h, round(time.time() - t), 's', len(L), 'lamps', flush=True)
if __name__ == '__main__': rezone(sys.argv[2]) if sys.argv[1] == 'rezone' else main()
