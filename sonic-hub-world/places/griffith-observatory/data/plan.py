"""Where things stand on the hill, metres: x east, z south, y up from the lawn before the building (346.75 m over the sea); the origin is 34.11842 N, 118.30035 W.
From the county's laser survey of 2016 (USGS 3DEP, public domain: some seven points a square metre) and his own pictures of 19/9/2015 solved against it (EVIDENCE.md)."""
import math, numpy as np
AX = -.97                                             # the building is alike on either side of this line
mir = lambda x: 2 * AX - x
# floors
ROOF, TERR, PROM, LAND, PLAT = 7.62, 1.60, 2.20, 1.59, 1.05
# a wing's front
BAY, WIN = 3.31, .625                                  # from window to window; half a window
SOUTH = [18.59, 21.91, 25.20]                          # the middles of the windows of the east wing's south side
NORTH = [11.95 + 3.32 * k for k in range(5)]           # and of its north side
ZN, ZS, ZB = -.90, 12.05, 12.55                        # the wings' north face, their south face, the balcony of the parapet over it
XE, XM = 29.40, 15.15                                  # where the wing's flat front ends and the round begins; the middle block's side
GROOVE, GROOVE2 = .54, .45                             # from joint to joint: on the wings, on the middle block
KEY = (6.55, 6.92); STRING = (7.05, 7.15); TEETH = (8.15, 8.30); CORN = (8.33, 8.55); COPE = 8.67; HEAD, SHADE = 5.10, (5.97, 6.35); STRIP = 1.667
# the side domes and the stairs round them
DOMES = dict(e=(28.47, 5.62), w=(-30.31, 5.59)); DR, DY, DW = 4.74, 12.0, 5.2      # the ball, its middle's height, the wall under it
PT = .48                                               # how far the parapets' cope reaches in over the roof (1596, 1609, 1616: its top .55 m wide)
STAIR = (5.45, 6.75, 7.02)                             # the stairs' inner and outer edge, their wall's outer face
# the great dome
GD = (-1.0, 34.47); GR, GY, GW, GCOPE = 12.6, 10.75, 13.25, 12.30
PILLARS = [11.25 + 22.5 * k for k in range(16)]; PIERS = PILLARS[3:13]
PR0, PR1, PR2 = 13.25, 14.85, 15.40                    # the promenade: its wall, its parapet's inner and outer face
# the hall in the middle
HALL = (-8.30, -1.30, 6.00, 13.80); OCT = (-1.20, 5.30, 6.15); PAV = ((-11.40, -6.20), (4.00, 9.20)); ZP = -4.30
def polar(b, r, c=GD): b = math.radians(b); return c[0] + r * math.sin(b), c[1] - r * math.cos(b)
def arc(c, r, a0, a1, n=12): return [polar(a, r, c) for a in np.linspace(a0, a1, n)]
# ── the ground ──
RING, CIRC = (-1., -53.9), (-1., -17.)                 # the ring path round the monument (7.2 m), the circle in the paving (4.0 m)
RR, CR, BED = 7.2, 4.0, 4.5
def bearing(c, x, z): return math.degrees(math.atan2(x - c[0], -(z - c[1])))
PW, PE = -2.4, .1                                      # the middle path's edges
def lawns():
    """the five lawns' outlines (x, z)"""
    o = {}
    o['w'] = [(-17.2, -21.6), (-17.2, -75.6), (-17.7, -76.8), (-18.5, -76.7), (-36.7, -41.6), (-37.2, -39.6), (-37.25, -33.6), (-36.4, -31.2), (-36.1, -23.6)] + arc((-31.2, -22.4), 4.85, 270, 180, 8) + arc((-21.4, -21.8), 4.2, 180, 92, 8)
    o['ce'] = [(11.5, -52.2), (11.5, -21.4)] + arc((7.6, -21.4), 3.85, 90, 180, 7) + [(4.0, -17.55), (3.0, -17.4)] + [polar(b, CR, CIRC) for b in np.linspace(98, 24, 8)] + [(.62, -21.3), (PE, -21.3), (PE, -46.9), (.62, -46.9)] + [polar(b, RR, RING) for b in np.linspace(167, 104, 8)] + [(6.1, -52.2)]
    o['ne'] = [(11.5, -55.6), (6.0, -55.6)] + [polar(b, RR, RING) for b in np.linspace(76, 13, 8)] + [(.62, -61.0), (PE, -61.0), (PE, -70.2), (2.8, -73.2), (6.9, -75.5), (9.9, -76.9), (11.1, -76.7), (11.5, -76.2)]
    m = lambda pts: [(PW - (x - PE) * (13.35 + PW) / (11.5 - PE), z) for x, z in pts]
    o['cw'] = m(o['ce']); o['nw'] = m(o['ne'])
    return o
WEST = [(-22.2, -172.6), (-34.0, -173.0), (-39.3, -166.0), (-39.0, -159.0), (-33.6, -149.0), (-31.2, -145.3), (-29.3, -141.1), (-28.0, -138.6), (-26.4, -137.2), (-22.9, -136.8), (-21.3, -131.5), (-20.6, -126.0), (-20.5, -118.0), (-20.4, -104.0), (-20.6, -84.0), (-22.5, -77.6), (-29.4, -63.8), (-38.6, -46.2), (-42.6, -39.0), (-48.4, -35.0)]   # where the paving ends on the west: the look-out, the walk down to the lawn
def road():
    """the asphalt of the turning place and the lanes to the car park, round the green island"""
    return [(-12.2, -80.6)] + [(x, -76.7 - .021 * (x + 1.6) ** 2) for x in np.linspace(-9.5, 7.5, 9)] + [(10.2, -80.4), (13.2, -84.6), (15.6, -91.2), (17.0, -97.), (17.4, -104.2), (15.6, -112.), (12.6, -124.), (11.2, -138.), (13.6, -152.), (18.0, -172.6), (7.4, -172.6), (3.6, -152.), (3.6, -138.), (4.4, -112.), (5.4, -104.)] + arc((-.2, -99.6), 5.4, 75, 285, 14) + [(-4.8, -104.), (-3.2, -108.), (-2.8, -124.), (-2.6, -172.6), (-20.8, -172.6), (-22.0, -152.), (-22.0, -139.), (-20.4, -132.), (-17.4, -121.), (-17.0, -101.4), (-14.2, -98.), (-12.6, -94.)]
ISLAND = arc((-.2, -99.6), 4.9, 80, 280, 14) + [(-3.9, -104.4), (-1.8, -112.), (-1.4, -124.), (-1.2, -172.4), (5.8, -172.4), (2.6, -152.), (2.6, -138.), (3.4, -112.), (4.6, -104.)]
BEDS = [(-30.3, -11.0, -17.7, -7.95), (-13.8, -11.0, -6.9, -8.9), (5.3, -11.0, 11.4, -8.9), (15.4, -11.0, 27.6, -7.95)]
LAMPS = [(-17.6, -35.2), (-17.6, -53.4), (-17.6, -71.5), (15.5, -37.2), (15.5, -61.0), (15.7, -79.5)]
CONES = [(-16.4, z) for z in (-24.5, -28.4, -31.5, -36.4, -39.5, -43.5, -47.8, -52.0, -55.0, -59.2, -64.8, -73.2)] + [(-39.6, -32.5), (-37.4, -27.0), (-38.0, -34.5), (-37.8, -38.5), (-36.9, -42.1), (-35.6, -45.6), (-34.0, -48.6), (-32.2, -52.6), (-30.5, -55.1), (-28.7, -58.5), (-27.2, -61.4), (-25.3, -66.0), (-23.7, -68.7), (-21.5, -73.5), (-35.9, -19.0), (-37.6, -23.6), (-33.7, -17.0), (-29.9, -15.6), (-26.1, -15.5), (-22.3, -15.4), (-18.7, -16.9), (-16.3, -20.6)]   # (1601, solved from the lawns' edges; the lens to a tenth of a degree)
FENCE = [(-16.95, -76.6), (-16.95, -21.4), (-17.6, -19.4), (-19.0, -17.8), (-20.8, -17.0), (-22.6, -16.6), (-24.4, -16.4), (-26.2, -16.4), (-28.1, -16.5), (-29.9, -16.7), (-31.6, -17.2), (-33.2, -18.0), (-35.6, -19.9), (-37.0, -22.8), (-37.2, -27.4), (-37.5, -31.2), (-37.6, -36.0), (-37.4, -39.8), (-36.6, -42.0), (-34.6, -46.2), (-32.0, -51.8), (-28.0, -59.3), (-24.0, -66.8), (-18.9, -76.9), (-17.0, -77.0)]
if __name__ == '__main__':
    import cv2; K = 8; im = np.zeros((int(170 * K), int(110 * K), 3), np.uint8) + 60; f = lambda P: ((np.array(P) + [58, 154]) * K).astype(np.int32)
    cv2.fillPoly(im, [f(road())], (40, 40, 40)); cv2.fillPoly(im, [f(ISLAND)], (60, 120, 90)); [cv2.fillPoly(im, [f(p)], (60, 160, 60)) for p in lawns().values()]; [cv2.rectangle(im, tuple(int(v) for v in f([b[:2]])[0]), tuple(int(v) for v in f([b[2:]])[0]), (90, 140, 200), -1) for b in BEDS]
    cv2.circle(im, tuple(int(v) for v in f([RING])[0]), int(BED * K), (90, 140, 200), -1); cv2.circle(im, tuple(int(v) for v in f([CIRC])[0]), int(CR * K), (150, 150, 150), 1); cv2.circle(im, tuple(int(v) for v in f([GD])[0]), int(PR2 * K), (200, 200, 200), 1) if 0 else None
    cv2.imwrite('/tmp/plan.jpg', im)
