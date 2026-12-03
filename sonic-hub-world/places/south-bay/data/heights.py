"""How high the roads that leave the ground lie (freeways on their viaducts, ramps, the streets that bridge them).

The map gives no heights: only which way is a bridge, and where two ways cross which lies above (OSM `layer`). So every
height here is GUESSED, by rule, and the pages say so. The heights are ONE system (heights_sys.py): one unknown per
sample of the map's graph (a node has one height whatever ways share it), every constraint at once, solved to its
optimum as a linear programme — no chains, no order of the ways, no rounds — so a wider map leaves the old ground as it
was. The numbers it keeps are these, from Caltrans' Highway Design Manual (README, bridges):

  · where a way crosses over another (or over a track) it clears it: CLEAR between their surfaces (16.5 ft and a deck
    1.6 m deep), CLEAR_RAIL over a track; a freeway's bridge over nothing the map knows stands BRIDGE_MIN up
  · grades by class (GRADE: a freeway 3 %, a ramp 5.5 %, a street 5 %; their most, STEEP: 5 %, 8 %, 7.5 %), 15 % only
    where a crossing leaves no room, and each such place is listed
  · where streets meet they lie on the ground; a ramp that meets a street at grade lies on it across its pavement
  · a stretch between two raised parts shorter than 2 × FILL stays up (on fill, as freeways here do)

solve(roads, rails) → ({road id: [(d, h), …]} along each road's own line, audit); FEET: each ramp's foot. Map data (c)
OpenStreetMap contributors."""
import bisect, os

CLEAR, CLEAR_RAIL, BRIDGE_MIN, FILL = 6.6, 8.2, 5.2, 650.0
DEPTH = 1.6                                                                       # m: a deck's depth (the tiles draw the soffit 1.6 m under it)
FWY = ('motorway', 'motorway_link', 'trunk', 'trunk_link')
def grade(r): return 0.03 if r['cls'] in ('motorway', 'trunk', 'light_rail') else 0.055 if r['cls'].endswith('_link') else 0.05
def steep(r): return 0.05 if r['cls'] in ('motorway', 'trunk') else 0.06 if r['cls'] == 'light_rail' else 0.08 if r['cls'].endswith('_link') else 0.075   # (a ramp's 8 %: where the path turns off it into the street it cuts the corner, and climbs a little steeper still)
BELOW = os.environ.get('CUTS') == '1'                                            # (stage switch, NOTES.md "## tunnel": ground below 0 — heights_sys.CUTS)
STEP = 10.0                                                                       # m: the samples along a way, at most this far apart
FEET = {}                                                                         # road id → (its foot at its start, at its end), m: set by solve
RAILS = {}                                                                        # track id → [(d, h), …]: the tracks' heights, set by solve (a track: 3 %, its most 6 % — GUESSED, light rail)

def _cross(a, b, c, d):
    """where segment ab crosses cd, strictly inside both → (t on ab, u on cd) or None"""
    rx, rz, sx, sz = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]; den = rx * sz - rz * sx
    if abs(den) < 1e-9: return None
    t = ((c[0] - a[0]) * sz - (c[1] - a[1]) * sx) / den; u = ((c[0] - a[0]) * rz - (c[1] - a[1]) * rx) / den
    return (t, u) if 1e-6 < t < 1 - 1e-6 and 1e-6 < u < 1 - 1e-6 else None

def solve(roads, rails=()):
    """roads: the world's road records (id, nd, p, cl, cls, bridge, layer); rails: [(id, p, layer, deck height)]"""
    import heights_sys
    out = heights_sys.solve(roads, rails); FEET.clear(); FEET.update(heights_sys.FEET); RAILS.clear(); RAILS.update(heights_sys.RAILS); return out

def height(prof, d):
    """the height at d along a road from its profile (0 for a road on the ground)"""
    if not prof: return 0.0
    k = bisect.bisect_left(prof, (d, -1e9))
    if k <= 0: return prof[0][1]
    if k >= len(prof): return prof[-1][1]
    (d0, h0), (d1, h1) = prof[k - 1], prof[k]; return h0 + (h1 - h0) * (d - d0) / max(1e-9, d1 - d0)
