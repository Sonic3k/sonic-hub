"""The school's sets: which shapes go together in a file, and which stand in each of its times"""
from kit import *; import nhaa as A, nhab as B, yard as Y, room14 as R, around as O
def chung():
    """what stands in every one of them: the main building, the yard, the trees, the neighbours"""
    k = Kit(); A.front(k); A.roof(k); A.back(k); A.ends(k); A.arcade(k); A.corridor(k, A.L3, False); [Y.hoop(k, *q) for q in Y.ground(k)]; Y.stage(k); Y.garden(k); Y.things(k); O.next_school(k); O.street(k); B.villa(k); return k
def cay():
    k = Kit(seed=9); Y.trees(k, Y.TREES); Y.trees(k, Y.SOUTH, .65); Y.trees(k, Y.STREET, .5); O.south(k); O.houses(k); return k
def trong():
    k = Kit(seed=7); A.corridor(k); A.stairs(k); A.hallup(k); A.shells(k); R.shellr(k); R.furnish(k); lamps(k)
    for P, N, M in zip(k.P, k.N, k.M):                                    # two faces in one plane flicker (fight.py): the corridor's south wall and the stairs' stand 3 mm before the back of the front they are part of (chung), the last riser before the edge of the landing
        n = list(k.mats)[M[0]]; q = (np.abs(P[:, 2] - A.ZC) < 1e-5) & (N[:, 2] < -.9); P[q, 2] -= .003
        if n == 'steppic': q = (N[:, 2] > .9) & (np.abs(P[:, 2] + 8.04) < 5e-3); P[q, 2] += .003
    return k
def lamps(k):
    """a tube in the corridor by the stairs, one before the room, one half-way, one over the door of the stairs' hall and one over their landing: what burns there in the evening (which of them did is a guess)"""
    for i in (2, 5, 9, 14):
        x, z, y = A.ctr(i), (A.ZP + A.ZC) / 2, A.L2 + 3.90; k.box(x - .62, y, z - .03, x + .62, y + .05, z + .03, 'pl#e9e9e4', lm=0); k.cyl((x - .59, y - .02, z), (x + .59, y - .02, z), .016, 'tubek', n=8, caps=False); k.lamp('tubek', 2, (x - .59, y - .03, z), (1.18, 0, 0), r=.019)
    for x, y, z, s in (((A.D0[0] + A.D0[1]) / 2, A.L1 + 3.55, A.ZC, -1), (3.0, 5.36, A.ZB, 1)): a, b = sorted((z + s * .004, z + s * .06)); k.box(x - .62, y, a, x + .62, y + .05, b, 'pl#e9e9e4', lm=0); k.cyl((x - .59, y - .02, z + s * .034), (x + .59, y - .02, z + s * .034), .016, 'tubek', n=8, caps=False); k.lamp('tubek', 2, (x - .59, y - .03, z + s * .036), (1.18, 0, 0), r=.019)
def xua():
    k = Kit(seed=11); B.row(k); B.shackN(k); B.gate(k); B.canopy(k); B.B(k); B.westwall(k); Y.xuathings(k); B.bikecourt(k); B.college(k, 'south'); B.streetwall(k, 'old'); gatelamp(k); A.hallface(k); return k
def xe():
    k = Kit(seed=15); B.bikes(k); return k
def cu():
    k = Kit(seed=12); B.college(k, 'west'); B.stairshut(k); B.Cold(k); B.southwall(k); B.southwest(k); Y.bunting(k); Y.wallthings(k); Y.southtrees(k); Y.flametree(k); return k
def dang():
    k = Kit(seed=13); B.stairshut(k); B.southwall(k, tiles=False, rubble=True); B.southwest(k); B.hoarding(k); B.works(k); Y.rules(k); k.panel((-.6, -.02, 64.4), (1, 0, 0), (0, 0, -1), 68.8, 9.2, 'sand', lm=4); k.panel((32.3, .010, 55.7), (1, 0, 0), (0, 0, -1), 36.0, 9.4, 'sand', lm=5); return k
def moi():
    k = Kit(seed=14); B.stairshut(k); B.B(k, True); B.Cnew(k); B.hall(k); B.bikeshed(k); B.gate(k, True); B.pavilion(k); B.extension(k); Y.xuathings(k, True); B.westwall(k, spans=((-14.6, 43.3), (49.1, 50.4), (57.2, 58))); gatelamp(k); A.hallface(k); B.streetwall(k, 'new'); B.southground(k); [k.panel((x0, .012, 110.4), (1, 0, 0), (0, 0, -1), x1 - x0, 110.4 - z0, 'sand', lm=4) for x0, x1, z0 in ((-13.8, 15.4, 60.2), (15.4, 95, 65.55))]
    for x0, z0, x1, z1, m, q in ((15.4, 60.0, 29.5, 65.6, 'sand', 5), (68.1, 54.8, 95, 66.6, 'drive', 3), (-7.3, 56.9, -.4, 64.4, 'drive', 5)): k.panel((x0, -.006, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, m, lm=q, uv0=(x0, -z1))      # behind it, where no other ground lies
    for x0, z0, x1, z1, m in ((-7.3, -14.5, -.4, 43.0, 'drive'), (-.4, .1, 5.7, 41.0, 'slabs'), (-2.2, 51.1, 30.2, 60.0, 'slabs'), (30.2, 51.1, 65.7, 55.06, 'slabs')): k.panel((x0, .008, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, m, lm=7, uv0=(x0, -z1))      # the ground where the row, the yellow wall and the old classrooms had stood, in the light it got when they were gone
    k.quad((50.4, .010, 50.4), (55.4, .010, 50.4), (55.4, .010, 45.4), (50.4, .010, 45.4), 'slabpatch', [(0, 0), (1, 0), (1, 1), (0, 1)], 7)
    return k
def gatelamp(k):
    """the one lamp of the evening at the gate, one under the east house's arches"""
    for x, y, z in ((-6.6, 3.0, 43.7), (67.2, 3.4, 37.0)): k.ball(x, y, z, .07, 'bulbg', 10, 7); k.lamp('bulbg', 0, (x, y, z), r=.07)
def foot(f):
    """what stands on the ground has no underside to show: faces that lie flat on it are left out, and the edge they shared with what rises from them looks the way that does. (They took their light from under the yard, where nothing kept the sun off, and every pot glowed round its foot)"""
    def made():
        k = f(); done = k.done
        def d():
            m = dict(done()); P, T = m['P'], m['T']; n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); a = np.maximum(np.linalg.norm(n, axis=1), 1e-12); y = P[T][:, :, 1]; flat = (y.max(1) < .003) & (y.min(1) > -.012) & (n[:, 1] < -.98 * a) & (m['C'][T[:, 0]] < 0); e = np.unique(T[flat]); m['T'], m['M'], m['D'] = (m[q][~flat] for q in 'TMD'); n = n[~flat]
            if len(e): N = np.zeros_like(P); [np.add.at(N, m['T'][:, i], n) for i in range(3)]; l = np.linalg.norm(N[e], axis=1); q = l > 1e-9; m['N'] = m['N'].copy(); m['N'][e[q]] = N[e[q]] / l[q][:, None]
            return m
        k.done = d; return k
    return made
ALL = {n: foot(f) for n, f in dict(chung=chung, cay=cay, trong=trong, xua=xua, xe=xe, cu=cu, dang=dang, moi=moi).items()}
TIMES = dict(k05=('chung', 'cay', 'trong', 'xua', 'xe', 'cu'), k07=('chung', 'cay', 'trong', 'xua', 'xe', 'cu'), k08=('chung', 'cay', 'trong', 'xua', 'xe', 'dang'), k10=('chung', 'cay', 'trong', 'moi'))
# with what round it each set has its light worked out
FINE = dict(trong=(4, 3), chung=(4, 3), xua=(4, 3), cu=(4, 3), dang=(4, 3), moi=(4, 3))      # whose page of light is written in finer steps of colour (glowpack.py: save_page): plain walls he stands before: all of them but the trees' and the bicycles'
WITH = dict(chung=('cay', 'xua', 'cu', 'trong'), cay=('chung', 'xua', 'cu'), trong=('chung', 'cay', 'xua', 'cu'), xua=('chung', 'cay', 'cu', 'trong', 'xe'), xe=('chung', 'cay', 'xua', 'cu'), cu=('chung', 'cay', 'xua'), dang=('chung', 'cay', 'xua'), moi=('chung', 'cay', 'trong'))
if __name__ == '__main__':
    from glowpack import *; import smats, time
    for n, f in ALL.items():
        t = time.time(); m = f().done(); ch = m['charts']; print(n, len(m['T']), 'tris', len(m['P']), 'corners', len(ch), 'charts', round(float((np.ceil(ch[:, 0] * ch[:, 2]) + 5) @ (np.ceil(ch[:, 1] * ch[:, 2]) + 5)) / 1e6, 2), 'Mtexel', len(m['lamps']), 'lamps', len(m['solids']), 'solids', round(time.time() - t, 1), 's'); miss = [q for q in m['mats'] if q not in smats.M and '#' not in q]; print('   missing', miss) if miss else None
