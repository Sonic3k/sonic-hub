"""python3 eyes.py <set> [hours]: how far an eye opens in the rooms of the school's sets and along its lane, looked up in the light itself: from a spot in each a picture is traced toward each wind, and what it shows says how bright it is there.
Written into the head of the hour's light (out/<set>-<hour>.glow: eye, box), after bake.py. A box: [x0, y0, z0, x1, y1, z1, turn]: turned by so many degrees about its own middle (engine/city/building.js: holds)"""
import sys, gzip, struct, json, math, numpy as np; import bake; from bake import *; import dinh, lane
A = school.RY; H = A - dinh.TURN; g = -school.GATE
def at(ox, oz, ry, x, z): t = math.radians(ry); return ox + x * math.cos(t) + z * math.sin(t), oz - x * math.sin(t) + z * math.cos(t)
def sch(x, z): return at(school.OX, school.OZ, A, x, z)
HO = sch(.9, -3.3); hall = lambda x, z: at(*HO, H, x, z)
NGO = ((47.5, 52.6, -4.6, 4.9), (48.3, 54.0, -11., -4.6), (48.6, 55.6, -17.5, -11.), (49.3, 57., -24.5, -17.5), (49.9, 57.2, -31.5, -24.5), (50.1, 57.2, -38.6, -31.5), (57., 69., -21.2, -17.3))    # the lane from the bend to the street (lane.py: S0 … C1), last the side way
# name, whose metres, the ground it covers (x0, z0, x1, z1), heights over the lane, the spot it is judged from (x, z, y), and how far by day at the most (before the hall his eye keeps some of the yard's brightness)
def spots(era):
    q = [('dinh', hall, H, (.2, -9.9, 10.9, -3.2), (g, g + 4), (5.55, -5.2, g + 1.95)), ('hien', hall, H, (.2, -3.2, 10.9, -.7), (g, g + 4), (5.0, -1.9, g + 1.95), 1.3), ('truoc-dinh', hall, H, (-.4, -.7, 11.4, 4.2), (-1, 5), (5.4, 2.4, 1.6), .8), ('san-dinh', hall, H, (-.4, 4.2, 11.4, 11.), (-1, 5), (5.4, 7.4, 1.6), .5),
         ('lop-1', sch, A, (school.W0, school.ZN, school.INN - .02, 23.35), (g + school.Y0 - .2, g + school.Y1 - .2), (school.W0 + 3.4, 4.2, g + school.Y0 + 1.55)), ('lop-2', sch, A, (school.W0, school.ZN, school.INN - .02, 23.35), (g + school.Y1 - .2, g + school.Y2 + .3), (school.W0 + 3.4, 4.2, g + school.Y1 + 1.55)),
         ('day-nam', sch, A, (-1.3, 29.26, 14.55, 33.9), (g + .3, g + 3.2), (5.2, 31.4, g + 1.85)), ('day-dong', sch, A, (20.43, 9.45, 26.27, 23.65), (g + .3, g + 3.2), (23.3, 14.6, g + 1.85)),
         ('cong', sch, A, (19.2, -1.6, 27.0, 4.7), (-1, 6), (23.6, 2.0, 1.6))]
    q += [(f'ngo-{i}', sch, A, (27.0 + 4.1 * i, -1.4, 27.0 + 4.1 * (i + 1), 4.7), (-1, 6), (29.0 + 4.1 * i, 2.0, 1.6)) for i in range(5)]
    return q + [(f'ngo-{5 + i}', sch, A, (a, c, b, d), (-1, 6), ((a + b) / 2, (c + d) / 2, 1.6)) for i, (a, b, c, d) in enumerate(NGO)]
def look(a, dn=-.06): f = np.array([math.sin(a), dn, -math.cos(a)]); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return np.stack([r, np.cross(f, r), f])
def main(n, hs):
    S = SETS[n]; m = done(n); pl = Place(m, M, '/home/claude/nbn/make/tex', S['W'], S['H'], S['sc'], fine.zone); P = m['P']; x0, z0, x1, z1 = P[:, 0].min() - S['near'], P[:, 2].min() - S['near'], P[:, 0].max() + S['near'], P[:, 2].max() + S['near']; kt = Kit(lm=1); town.shapes(kt, x0, z0, x1, z1, [r for q in S['ring'] for r in [q]], S['low'], ground=S['ground']); O = [kt.done()]
    for w, e in S['others']: import stsets; ko = Kit(lm=1); stsets.st(w, e)(ko); O.append(ko.done())
    for h in hs:
        q = light.hour(h, True); pl.scene(q['sun'], q['sky'], lampsof(m, lampset(n, h)), (), 0, others=O); G = EXPO[h] * np.array(WB.get(h, (1, 1, 1)), np.float32); eye, box = {}, {}
        for name, own, turn, (a, b, c, d), (y0, y1), (ex, ez, ey), *most in spots(n[3:]):
            cx, cz = own((a + c) / 2, (b + d) / 2); box[name] = [round(float(v), 2) for v in (cx - (c - a) / 2, G0 + y0, cz - (d - b) / 2, cx + (c - a) / 2, G0 + y1, cz + (d - b) / 2, turn)]; X, Z = own(ex, ez); o = []
            for t in (0, 90, 180, 270):
                im, _, _, dep = pl.sc.image(np.array([X, G0 + ey, Z]), look(math.radians(t)), 60, 84, 56, None, 40, 5); l = np.maximum((im * G) @ [.3, .59, .11], 1e-5); near = np.asarray(dep) < 200; k = near if near.mean() > .15 else np.ones(l.shape, bool)
                v = np.exp(np.log(l[k]).mean() * .7 + np.log(np.percentile(l[k], 80)) * .3); a1 = (.17 / v) ** .78; a2 = 1.15 * .82 / np.percentile(l[k], 94); o.append(round(float(np.clip((a1 ** -3 + a2 ** -3) ** (-1 / 3), .012, 3.2 if h == 'toi' else (most or [2.2])[0])), 3))
            if name == 'san-dinh': o[0] = max(o[0], .5)                              # who looks across the yard at the hall looks into the shade under its eave, not at the sunlit tiles
            eye[name] = o
        f = f'{OUT}/{n}-{h}.glow'; r = gzip.decompress(open(f, 'rb').read()); k = struct.unpack('<I', r[4:8])[0]; head = json.loads(r[8:8 + k]); head.update(eye=eye, box=box); j = json.dumps(head, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8); open(f, 'wb').write(gzip.compress(r[:4] + struct.pack('<I', len(j)) + j + r[8 + k:], 9, mtime=0)); print(n, h, eye, flush=True)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2].split(',') if len(sys.argv) > 2 else ['sang', 'chieu', 'toi'])
