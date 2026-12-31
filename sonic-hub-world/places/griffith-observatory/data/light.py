"""The light of 19/9/2015 over the hill: a clear early-autumn noon, haze over the town. 11:53, on the walk and the lawn; 13:36, on the terraces and the roof"""
import numpy as np, math, json, os, subprocess
from glowpack import sky
HERE = os.path.dirname(os.path.abspath(__file__))
SUN = dict(trua=(156.0, 55.0), chieu=(201.9, 55.4))                                            # (by the almanac)
def sundir(az, alt): b, a = math.radians(az), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
SC = np.array([3.28, 3.08, 2.74])                                                              # the sun on a face turned to it, over pi
def dome(d): return sky('#6684b2', '#93aed2', '#ccd5de', '#8f7c64', d, '#fff4dc', clouds=0) * .60          # (over the hills: paler than the sky the page shows)
def seen(id, h=96, w=128):
    """the sky the page shows (sky.js, read off his pictures) as light: carried back through the film's curve; under the horizon the hills' own brightness"""
    q = json.loads(subprocess.run(['node', '--input-type=module', '-e', f"import {{ SKY }} from {json.dumps('file://' + os.path.join(HERE, '../sky.js'))}; console.log(JSON.stringify(SKY[{json.dumps(id)}]))"], capture_output=True, text=True, check=True).stdout); hs = sorted(float(k) for k in q['rows']); key = {float(k): v for k, v in q['rows'].items()}
    lin = lambda c: (lambda v: np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4))(np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255.)
    def back(p): p = np.clip(p - .002, 1e-5, .98); x = p / (1 - .8 * p); return x / (2.25 * ((x @ np.array([.3, .5, .2])) / 2.25)[..., None] ** (.3 / 1.3))
    T = np.array([[lin(c) for c in key[k]] for k in hs]); el = 90 - (np.arange(h) + .5) / h * 180; az = np.abs(((np.arange(w) + .5) / w * 360 - q['sun'][0] + 180) % 360 - 180); st = lambda t: (lambda v: v * v * (3 - 2 * v))(np.clip(t, 0, 1)); out = np.zeros((h, w, 3))
    for i, e in enumerate(el):
        r = np.array([[np.interp(e, hs, T[:, j, k]) for k in range(3)] for j in range(3)]); t = np.where(az < q['side'], st(az / q['side']), st((az - q['side']) / q['away'])); lo = (az < q['side'])[:, None]; out[i] = np.where(lo, r[0] + (r[1] - r[0]) * t[:, None], r[1] + (r[2] - r[1]) * t[:, None])
    d = sundir(*q['sun']); E = np.radians(el)[:, None]; A = np.radians((np.arange(w) + .5) / w * 360)[None]; c = np.degrees(np.arccos(np.clip(np.cos(E) * np.sin(A) * d[0] + np.sin(E) * d[1] - np.cos(E) * np.cos(A) * d[2], -1, 1)))
    for col, rad, k in q['glow']: out += (lin(col) - out) * (k * np.exp(-(c / rad) ** 2))[..., None]
    out = back(out); out[..., 2] = np.minimum(out[..., 2], 2.4 * out[..., 1]); g_ = (out @ np.array([.3, .59, .11]))[..., None]; out = (g_ + (out - g_) * PALE) * .82; out[el < 0] = LAND; return out          # (his camera's blue runs to its end long before the sky's does: the shade on the parapet in 1599 has two and a half times as much blue as green)
LAND = np.array([.16, .145, .125]); PALE = .5                                             # (the shade on his walls is far less blue than the sky: 1584, 1616, 1617. The sky's light here has half the colour)
SUNLIT = np.array([3.02, 3.06, 3.02])                                                             # (the sun on a face turned to it, over pi: his whites come out white, 1593 and 1601)
def hour(id): d = sundir(*SUN[id]); return dict(sun=(d, SUNLIT * math.pi, .0085), sky=seen(id) / EXPO[id])     # (the tracer takes the sun's light itself, not over pi)
EXPO = dict(trua=.88, chieu=.88)
AIR = (10500., 8400., 6400.); A0, A1, GLARE = (.70, .80, .92), (.38, .54, .77), (.10, .23, .52)                      # how far off a thing has a third of its own colour left; the air's colour towards the sun and away from it, and how much bluer and brighter it stands right under the sun (1617; as in the rings' pictures)
TOP = 1.25                                                                                     # what the rings' pictures call white
def open_sky(d):
    """what a level face takes from the whole sky, over pi"""
    S = dome(d); h, w = S.shape[:2]; th = (np.arange(h) + .5) / h * np.pi; c = np.cos(th); W = (np.where(c > 0, c, 0) * np.sin(th))[:, None] * np.ones(w); return (S * W[..., None]).sum((0, 1)) / W.sum()
def around(id, m, at):
    """the light on the corners of what lies round the hill (griffith.around): each takes its share of the sun and of the sky, and the air between"""
    import hills
    d = sundir(*SUN[id]); Z = hills.load(); P, N = m['P'], m['N']; so = open_sky(d); V = np.zeros((len(P), 3)); ndl = np.clip(N @ d, 0, 1); a, b, c, e, f = at['net'], at['under'], at['grown'], at['sign'], at['rings']; gl = np.array([.16, .13, .09])          # (gl: what the ground gives back)
    V[a:b] = Z[id][:, None] / 255. * SC + Z['sky'][:, None] / 255. * so; V[b:c] = .30 * SC + .5 * so
    s = slice(c, e); n = N[s]; V[s] = SC * (.16 + .62 * np.clip((n @ d) * .75 + .25, 0, 1)[:, None]) + so * (.30 + .45 * np.clip(n[:, 1:2], 0, 1)) + gl * SC * .3
    s = slice(e, f); V[s] = SC * ndl[s][:, None] + so * (.5 + .5 * N[s][:, 1:2]) + gl * SC * .35
    alb = np.array([.135, .111, .070]); r = np.hypot(P[:, 0] + 1, P[:, 2] - 30); y = P[:, 1] + 346.75; dh = np.where(np.abs(y - 356.) < 2, 2., y - 356.); low = 420. / dh * (math.exp(-256. / 420.) - np.exp(-(y - 100.) / 420.)); t = np.exp(-(r * low)[:, None] / np.array(AIR)) * .975;          # (the haze lies low: `low` its mean thickness along the way there, 1 at a hundred metres over the sea; and a fortieth everywhere, the veil of light in a camera at noon)
    q = (.5 + .5 * ((P[:, 0] + 1) * d[0] + (P[:, 2] - 30) * d[2]) / np.maximum(r, 1) / math.hypot(d[0], d[2])) ** 3; air = np.array(A0) * q[:, None] + np.array(A1) * (1 - q[:, None]) + np.array(GLARE) * q[:, None] ** (8 / 3); K = np.where((np.arange(len(P)) >= e)[:, None], .8, alb)
    V[a:f] = (V * t + air * (1 - t) / K)[a:f]; V[f:] = TOP; return V.astype(np.float32)
