"""python3 bake.py <set> <hours> <spp> [--shapes]: one set of the school or of the two streets → ../out/<set>.glow, <set>-<hour>.webp/.glow (engine/glow.js). The shapes wear ../make/tex"""
import sys, time, light, grime, fine; from glowpack import *; import common, signs, school, lane, town, rings; from common import M, G0, Kit
EXPO = dict(sang=22, chieu=34, toi=60); WB = dict(sang=(1.17, .975, .82)); GLOW = dict(sang={}, chieu={}, toi=dict(street=8, panes=1.1, led=3, shop=1.6, tube=2.2))
LAMPS = dict(sang=dict(shop=(.10, .095, .08)), chieu=dict(shop=(.45, .42, .34), tube=(1.9, 2.0, 2.1)), toi=dict(shop=(.62, .57, .45), street=(9., 7.7, 5.6), tube=(.54, .58, .60), bulb=(1.2, .95, .55)))
OUT = '/home/claude/nbn/out'
def atlas(name, *mods, W=2048):
    SG = signs.Atlas(name, W); [m.boards(SG) for m in mods]; SG.pack(); M.update(SG.mat()); return SG
M['tubes'] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='tube')
def nbn(era):
    def f(k): SG = atlas('b_school', school, lane); school.shapes(k, SG, era); lane.shapes(k, SG, era)
    return f
SETS = {}
def reg(n, f, ring, W=2048, H=2048, sc=1., low=1., dirt=.75, near=45, others=()): SETS[n] = dict(f=f, ring=ring, W=W, H=H, sc=sc, low=low, dirt=dirt, near=near, others=others)
reg('nbn98', nbn('98'), [rings.NBN], H=2048, sc=1.1, low=.62); reg('nbn14', nbn('14'), [rings.NBN], H=2048, sc=1.1)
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
    P = m['P']; x0, z0, x1, z1 = P[:, 0].min() - S['near'], P[:, 2].min() - S['near'], P[:, 0].max() + S['near'], P[:, 2].max() + S['near']; kt = Kit(lm=1); town.shapes(kt, x0, z0, x1, z1, [r for q in S['ring'] for r in [q]], S['low']); O = [kt.done()]
    for w, e in S['others']: import stsets; ko = Kit(lm=1); stsets.st(w, e)(ko); O.append(ko.done())
    for h in hs:
        q = light.hour(h, True); L = lampsof(m, LAMPS[h]); pl.scene(q['sun'], q['sky'], L, (), 0, others=O); im, V = pl.light(spp if h != 'toi' else max(9, spp * 3 // 4), 20 if spp > 12 else 16, 5 if n[:3] == 'nbn' else 4); (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ledges=(G0 + 3.4, G0 + 6.7, G0 + 10., G0 + 13.3), strength=S['dirt'])
        g = EXPO[h] * np.array(WB.get(h, (1, 1, 1)), np.float32); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], q=88); print(n, h, round(time.time() - t), 's', len(L), 'lamps', flush=True)
if __name__ == '__main__': rezone(sys.argv[2]) if sys.argv[1] == 'rezone' else main()
