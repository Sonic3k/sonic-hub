"""The elevated railway over the middle of Nguyễn Trãi: its piers (they stood by 7/2014, in his own picture from the balcony) and the girders on them (10/2014). Off street pictures of 27/10/2014: a pier stands some 6 m south-west of the lane's axis,
the next ones 30 m on; the girders' underside 10.4 m up. The city's own median lies some metres off the real one: they stand on the city's."""
from ngpart import *; from ngplan import *
U = np.array([.431, -.902]); NN = np.array([.902, .431]); O = np.array([461.5, 5840.])
def street_at(along, into): return O + U * along + NN * into
def ngtau():
    k = Kit(lm=4, small=.05); INTO = -15.7; Y = 10.4
    ry = math.degrees(math.atan2(-U[1], U[0])); p0 = street_at(0, INTO)
    with k.at(p0[0], G0, p0[1], ry=ry):                                                 # x along the street to the north-east, z across it
        for a in np.arange(-126, 115, 30.):
            for s in (-1, 1): k.box(a - 1.0, 0, .06 if s > 0 else -1.15, a + 1.0, 7.4, 1.15 if s > 0 else -.06, 'pierc', r=.10, lm=6)
            k.box(a - .9, 0, -.07, a + .9, 7.4, .07, 'pierc#b0aca2', lm=0)
            c = [(-1.15, 7.4), (-3.9, 9.4), (-3.9, 10.05), (3.9, 10.05), (3.9, 9.4), (1.15, 7.4)]
            for x, sg in ((a - 1.15, -1), (a + 1.15, 1)): P = np.array([(x, y, z) for z, y in c]); k.add(P, np.tile([sg, 0, 0.], (6, 1)), P[:, [2, 1]], [[0, i + 1, i] if sg < 0 else [0, i, i + 1] for i in range(1, 5)], 'pierc', L=P[:, [2, 1]], lm=5)
            for (z0, y0), (z1, y1) in zip(c, c[1:] + c[:1]): k.quad((a + 1.15, y0, z0), (a - 1.15, y0, z0), (a - 1.15, y1, z1), (a + 1.15, y1, z1), 'pierc', lm=5)
            k.solid((a - 1.1, 0, -1.2), (a + 1.1, 3, 1.2)); [k.box(a + q, 10.05, z - .3, a + q + .5, Y, z + .3, 'pierc#8a867c', lm=0) for q in (-.9, .4) for z in (-3.0, -1.2, 1.2, 3.0)]
        for a in np.arange(-126, 85, 30.):
            for z in (-2.35, 2.35):                                                      # a girder for each track: a box with leaning sides, wings, low walls
                q = [(-1.05, 0), (1.05, 0), (1.30, 1.55), (2.25, 1.80), (2.25, 2.95), (2.05, 2.95), (2.05, 2.02), (-2.05, 2.02), (-2.05, 2.95), (-2.25, 2.95), (-2.25, 1.80), (-1.30, 1.55)]
                for i, ((z0, y0), (z1, y1)) in enumerate(zip(q, q[1:] + q[:1])): k.quad((a + .04, Y + y0, z + z0), (a + 29.96, Y + y0, z + z0), (a + 29.96, Y + y1, z + z1), (a + .04, Y + y1, z + z1), 'girder', lm=3, turn=0) if False else k.panel((a + .04, Y + y0, z + z0), (1, 0, 0), tuple(nrm(np.array([0, y1 - y0, z1 - z0]))), 29.92, float(np.hypot(y1 - y0, z1 - z0)), 'girder', lm=3)
    return k
if __name__ == '__main__': m = ngtau().done(); print(len(m['T']), 'triangles')
