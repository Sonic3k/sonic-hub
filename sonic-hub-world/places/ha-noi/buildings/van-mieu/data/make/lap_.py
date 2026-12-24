"""the block east of Hồ Văn, where the map has no house at all: small houses along lanes, by dice (the pictures from above show such houses there, not which).
   python3 lap_.py  →  places/ha-noi/fill.js"""
import sys, re, json, math, random, numpy as np, cv2
sys.path.insert(0, '/home/claude/vm/make'); import sq
MOD = '/home/claude/sonic-hub/sonic-hub-world/'; random.seed(163)
src = open(MOD + 'places/ha-noi/buildings/van-mieu/index.js').read()
ring = lambda n: (lambda r: [(r[i], r[i + 1]) for i in range(0, len(r), 2)])(json.loads(re.search(r'const [^;]*\b%s = (\[[^;]*?\])[;,]' % n, src).group(1)))
X0, Z0, X1, Z1, S = 2060, -230, 2300, 90, 4                                    # the ground looked at, points per metre
full = np.zeros(((Z1 - Z0) * S, (X1 - X0) * S), np.uint8); P = lambda q: [int(round((q[0] - X0) * S)), int(round((q[1] - Z0) * S))]
def fill(im, pts, v=255): cv2.fillPoly(im, [np.array([P(p) for p in pts], np.int32)], v)
grow = lambda im, m: cv2.dilate(im, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * round(m * S) + 1,) * 2))
houses = np.zeros_like(full); own = np.zeros_like(full); ways = np.zeros_like(full)
for bi in range(1, 4):
    for bj in range(-3, 2):
        for t in sq.block(bi, bj).values():
            for h in t['houses']: fill(houses, h['ring'])
            for w in t['ways']: cv2.polylines(ways, [np.array([P(p) for p in w['pts']], np.int32)], False, 255, max(1, round(w['wide'] / 10 * S)))
for n in ('KHU', 'HO'): fill(own, ring(n))
full = np.maximum.reduce([grow(houses, .3), grow(own, 2.2), grow(ways, 3)])
AREA = np.zeros_like(full); fill(AREA, [(2100, -146), (2240, -143), (2240, 46), (2092, 46), (2092, -30), (2112, -60)])
full[AREA == 0] = 255
th = math.radians(2.0); A = np.array([math.cos(th), math.sin(th)]); B = np.array([-math.sin(th), math.cos(th)]); out = []
def ringof(x, z, w, d, a, front=0.):
    N = np.array([math.sin(math.radians(a)), -math.cos(math.radians(a))]); U = np.array([N[1], -N[0]]); M = np.array([x, z]); return [M + N * (d / 2 + front) + U * w / 2, M + N * (d / 2 + front) - U * w / 2, M - N * d / 2 - U * w / 2, M - N * d / 2 + U * w / 2]
def put(x, z, w, d, a, front=1.3):
    t = np.zeros_like(full); r = ringof(x, z, w - .3, d - .3, a, front); xs = [P(p)[0] for p in r]; zs = [P(p)[1] for p in r]
    x0, x1, z0, z1 = max(0, min(xs) - 1), max(xs) + 2, max(0, min(zs) - 1), max(zs) + 2; m = np.zeros((z1 - z0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.array([[p[0] - x0, p[1] - z0] for p in map(P, r)], np.int32)], 255); sub = full[z0:z1, x0:x1]
    if sub.shape != m.shape or (sub[m > 0] > 0).any(): return False
    fill(full, ringof(x, z, w, d, a)); n = random.choices([0, 1, 2, 3, 4], [7, 24, 40, 25, 4])[0]; out.append([round(x, 1), round(z, 1), round(w, 1), round(d, 1), round(a % 360), n]); return True
O = np.array([2100., -138.]); PITCH = 18.4; LANE = 2.0
for k in range(0, 11):
    for side in (-1, 1):                                                       # the row north of a lane looks south, the one south of it north
        u = -8 + random.random() * 4; nextx = 34 + random.random() * 14
        while u < 150:
            w = random.uniform(3.8, 6.0); d = random.uniform(7.2, 8.1)
            if u > nextx: u += 2.0; nextx = u + 34 + random.random() * 18
            M = O + A * (u + w / 2) + B * (k * PITCH + side * (LANE / 2 + d / 2)); put(M[0], M[1], w, d, math.degrees(th) + (180 if side < 0 else 0), .9); u += w
for w, d in ((5.2, 8.), (4.6, 6.6), (4., 5.4)):                                  # what is left over between them and the houses the map has
    for z in np.arange(-146, 46, 1.):
        for x in np.arange(2094, 2240, 1.):
            if full[P((x, z))[1], P((x, z))[0]]: continue
            for a in random.sample([2, 92, 182, 272], 4):
                if put(x, z, w, d, a): break
print(len(out), 'houses'); out.sort(key=lambda h: (h[1], h[0]))
js = '''/* The block east of Hồ Văn, down to the lanes of Thông Phong: the map this region is made from has no house there at all, though pictures from above show it
   packed with small ones. These stand in for them, by dice along lanes of two metres: that there are such houses is so, each single one is guessed.
   [x, z of its middle, width, depth, the way its front looks (degrees), storeys over the ground floor]; written by buildings/van-mieu/data/make/lap_.py */
export const FILL = %s;
''' % json.dumps(out, separators=(',', ':')).replace('],[', '],\n [')
js = re.sub(r'\],\n \[', lambda m, c=[0]: (c.__setitem__(0, c[0] + 1), '],\n  [' if c[0] % 8 == 0 else '],[')[1], js); open(MOD + 'places/ha-noi/fill.js', 'w').write(js); print(len(js), 'bytes')
im = np.full(full.shape + (3,), 255, np.uint8); im[houses > 0] = (200, 190, 170); im[own > 0] = (210, 230, 210)
for h in out: cv2.polylines(im, [np.array([P(p) for p in ringof(*h[:5])], np.int32)], True, (0, 0, 220), 1); r = ringof(*h[:5]); cv2.line(im, P(r[0]), P(r[1]), (0, 160, 0), 2)
cv2.imwrite('t10.jpg', im)
