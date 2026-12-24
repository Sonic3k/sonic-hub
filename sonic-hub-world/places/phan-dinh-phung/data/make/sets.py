"""The school's sets: which shapes go together in a file, and which stand in each of its times"""
from kit import *; import nhaa as A, nhab as B, yard as Y, room14 as R, around as O
def chung():
    """what stands in every one of them: the main building, the yard, the trees, the neighbours"""
    k = Kit(); A.front(k); A.roof(k); A.back(k); A.ends(k); A.arcade(k); A.corridor(k, A.L3, False); cx, b, d = Y.ground(k); Y.hoop(k, cx, b - .3, 1); Y.hoop(k, cx, d + .3, -1); Y.stage(k); Y.garden(k); Y.things(k); O.next_school(k); O.street(k); B.villa(k); return k
def cay():
    k = Kit(seed=9); Y.trees(k, Y.TREES); Y.trees(k, Y.SOUTH + Y.STREET, .6); O.south(k); O.houses(k); return k
def trong():
    k = Kit(seed=7); A.corridor(k); A.stairs(k); A.shells(k); R.shellr(k); R.furnish(k); lamps(k); return k
def lamps(k):
    """a tube in the corridor by the stairs, one before the room, one half-way: what burns there in the evening"""
    for i in (2, 5, 9, 14):
        x, z, y = A.ctr(i), (A.ZP + A.ZC) / 2, A.L2 + 3.90; k.box(x - .62, y, z - .03, x + .62, y + .05, z + .03, 'pl#e9e9e4', lm=0); k.cyl((x - .59, y - .02, z), (x + .59, y - .02, z), .016, 'tubek', n=8, caps=False); k.lamp('tubek', 2, (x - .59, y - .03, z), (1.18, 0, 0), r=.019)
    k.lamp('tubek', 0, (A.ctr(0), A.L1 + 3.9, -2.0), r=.05)
def xua():
    k = Kit(seed=11); B.row(k); B.gate(k); B.canopy(k); B.B(k); B.westwall(k); Y.xuathings(k); B.bikecourt(k); B.college(k, 'south'); B.streetwall(k, 'old'); gatelamp(k); return k
def xe():
    k = Kit(seed=15); B.bikes(k); return k
def cu():
    k = Kit(seed=12); B.college(k, 'west'); B.Cold(k); B.southwall(k); B.southwest(k); Y.bunting(k); Y.wallthings(k); Y.southtrees(k); return k
def dang():
    k = Kit(seed=13); B.southwall(k, tiles=False, rubble=True); B.southwest(k); B.hoarding(k); B.works(k); k.panel((-.6, -.02, 64.4), (1, 0, 0), (0, 0, -1), 68.8, 9.2, 'earth', lm=4); return k
def moi():
    k = Kit(seed=14); B.B(k, True); B.Cnew(k); B.hall(k); B.bikeshed(k); B.gate(k, True); B.pavilion(k); B.extension(k); Y.xuathings(k, True); B.westwall(k, spans=((-14.6, 43.3), (49.1, 50.4), (57.2, 58))); gatelamp(k); B.streetwall(k, 'new'); B.southground(k); k.panel((15.4, .006, 110.4), (1, 0, 0), (0, 0, -1), 60, 44, 'sand', lm=4)
    for x0, z0, x1, z1, m in ((-7.3, 3.4, -.4, 43.0, 'drive'), (-.4, 3.4, 2.56, 43.0, 'slabs'), (4.0, 54.0, 29.3, 55.6, 'slabs')): k.panel((x0, .008, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, m, lm=7)      # the ground where the row and the yellow wall had stood, in the light it got when they were gone
    return k
def gatelamp(k):
    """the one lamp of the evening at the gate, one under the east house's arches"""
    for x, y, z in ((-6.6, 3.0, 43.7), (67.2, 3.4, 37.0)): k.ball(x, y, z, .07, 'bulbg', 10, 7); k.lamp('bulbg', 0, (x, y, z), r=.07)
ALL = dict(chung=chung, cay=cay, trong=trong, xua=xua, xe=xe, cu=cu, dang=dang, moi=moi)
TIMES = dict(k05=('chung', 'cay', 'trong', 'xua', 'xe', 'cu'), k07=('chung', 'cay', 'trong', 'xua', 'xe', 'cu'), k08=('chung', 'cay', 'trong', 'xua', 'xe', 'dang'), k10=('chung', 'cay', 'trong', 'moi'))
# with what round it each set has its light worked out
WITH = dict(chung=('cay', 'xua', 'cu', 'trong'), cay=('chung', 'xua', 'cu'), trong=('chung', 'cay', 'xua', 'cu'), xua=('chung', 'cay', 'cu', 'trong', 'xe'), xe=('chung', 'cay', 'xua', 'cu'), cu=('chung', 'cay', 'xua'), dang=('chung', 'cay', 'xua'), moi=('chung', 'cay', 'trong'))
if __name__ == '__main__':
    from glowpack import *; import smats, time
    for n, f in ALL.items():
        t = time.time(); m = f().done(); ch = m['charts']; print(n, len(m['T']), 'tris', len(m['P']), 'corners', len(ch), 'charts', round(float((np.ceil(ch[:, 0] * ch[:, 2]) + 5) @ (np.ceil(ch[:, 1] * ch[:, 2]) + 5)) / 1e6, 2), 'Mtexel', len(m['lamps']), 'lamps', len(m['solids']), 'solids', round(time.time() - t, 1), 's'); miss = [q for q in m['mats'] if q not in smats.M and '#' not in q]; print('   missing', miss) if miss else None
