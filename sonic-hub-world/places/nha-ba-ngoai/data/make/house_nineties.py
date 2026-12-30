"""The long room in the nineties: as it was on the afternoon of 3 March 1996 (four prints of that day solved together) and at the birthday feast of 2002 (two prints). The prints are scans of one size, so the length of the lens is known from the paper; a trimmed print has its middle to one side, which was found too."""
from house_set import *; import house_flowers96 as F96; from house_flowers import leaflet, rosebloom
XE = 1.505; RAIL = .045                                                                     # the eastern wall; how far from its wall a back of the carved set stands
M.update(calpark=pic('calpark', .7))
def bigsofa(k, zc, n, m):
    """the cloth sofa in its corner: n seats along the western wall, m along its back; zc: the middle of the corner's depth. Seats 48 cm along the wall, 53 across the room, the back 83 cm high, an arm at each open end"""
    with k.at(wx(zc) + .460, 0, zc, ry=90): sofacorner(k, ez=.0)
    with onwest(k, zc - .44 - n * .24, 0, .460): clothsofa(k, n, (0, 1), W_=.48)
    with south(k, wx(zc) + .465 + m * .265, zc): clothsofa(k, m, (1, 0), W_=.53)
def vase96(k):
    """the white china vase with a waved lip, two scrolled handles and a pink flower on its belly"""
    A = np.linspace(0, 2 * np.pi, 41); W_ = [(.050, 0), (.058, .010), (.050, .024), (.078, .070), (.094, .120), (.088, .165), (.064, .205), (.058, .225), (.076, .262), (.070, .258), (.050, .215)]
    k.net(np.array([[(math.cos(a) * r, y + (.007 * math.cos(a * 7) if y > .24 else 0), -math.sin(a) * r) for a in A] for r, y in W_]), 'gl#eeedea', two=True); [k.tube([(s * x, y, 0) for x, y in cr([(.062, .240), (.110, .262), (.140, .225), (.128, .180), (.100, .160), (.116, .128), (.092, .110)], 4)], .0075, 'gl#eeedea', n=7) for s in (-1, 1)]
    for s in (0, 180):
        with k.at(0, .125, 0, ry=s): petals(k, (0, 0, .088), (0, .12, 1), .012, .044, 7, 'leafy#e6a9ba', .16, .5, 2)
TREE99 = dict(trunk=[[-66,906],[-47,944],[-53,969],[-63,988],[-60,1016],[-47,1044],[-30,1063],[-36,1083],[-32,1100],[-19,1118],[-16,1151],[-11,1183],[2,1203],[17,1226]], root=[[-34,908],[-35,938],[-46,962],[-53,973]], a1=[[17,1226],[36,1264],[60,1306],[81,1358],[92,1419],[98,1480]], a2=[[35,1237],[71,1270],[111,1312],[143,1354],[162,1405],[175,1457]], a3=[[35,1239],[57,1225],[83,1229],[122,1245],[149,1266],[165,1291]], a4=[[53,1252],[97,1269],[127,1294],[149,1319],[157,1362]], a5=[[32,1255],[57,1280],[76,1314],[95,1348],[105,1397]],
    a6=[[17,1226],[21,1282],[22,1353],[25,1441],[21,1529]], b1=[[-15,1178],[-28,1205],[-23,1249],[-18,1320],[-14,1390],[-13,1461],[-17,1523]], b2=[[-11,1181],[-38,1170],[-60,1153],[-69,1141]], c1=[[-36,1093],[-52,1092],[-68,1091],[-72,1113],[-69,1145],[-66,1180],[-63,1216],[-64,1243],[-58,1287],[-60,1331]], c2=[[-69,1109],[-93,1132],[-122,1151],[-127,1175],[-128,1219],[-130,1255],[-134,1291],[-145,1327],[-155,1355],[-169,1397]], c3=[[-122,1151],[-145,1149],[-167,1153],[-180,1177],[-197,1205],[-213,1242],[-224,1287],[-228,1314]],
    c4=[[-130,1255],[-121,1305],[-127,1344],[-125,1388],[-134,1433],[-138,1469],[-138,1501]], c5=[[-129,1210],[-147,1206],[-160,1221],[-172,1236]], d1=[[-30,1063],[-20,1054],[-4,1046],[13,1047],[31,1056],[46,1068],[72,1071],[107,1080]], d2=[[35,1060],[43,1086],[53,1118],[60,1135]], d3=[[46,1068],[68,1099],[91,1123],[104,1145]], d4=[[13,1047],[45,1042],[66,1046],[82,1051]], d5=[[-19,1114],[4,1124],[31,1140],[53,1157],[70,1166]], d6=[[-19,1110],[12,1105],[32,1087],[39,1072]],
    e1=[[-62,1248],[-83,1288],[-97,1325],[-102,1351]], e2=[[-42,1243],[-51,1304],[-61,1349],[-68,1394],[-81,1426]], e3=[[-23,1253],[-36,1321],[-31,1391],[-33,1436]], e4=[[20,1264],[38,1334],[54,1386],[64,1417]], e5=[[-131,1252],[-105,1261],[-79,1249],[-53,1242],[-25,1232]])
def apricot(k):
    """the little dry tree of Tết 1999 in its shallow blue and white dish: every branch where the print has it (across and up, in millimetres; how far it leans to or from the camera is not to be seen, so that is made up)"""
    g = rng(99); e = lambda y, a, b: [(-.03 + math.cos(t) * a, y, math.sin(t) * b) for t in np.linspace(0, 2 * np.pi, 33)]; k.net(np.array([e(.0, .095, .062), e(.012, .100, .066), e(.075, .122, .082), e(.098, .128, .088), e(.098, .120, .080), e(.080, .116, .076)]), 'bluewhite', two=True); k.add([(-.03, .086, 0)] + e(.084, .118, .078), [(0, 1, 0)] * 34, np.zeros((34, 2)), [[0, i + 1, i + 2] for i in range(32)], 'mt#4a4a34', lm=0)
    P, N = plants.blob(g, 26, (.02, .105, .0), (.10, .025, .06), .4); plants.cards(k, P, N, .045, 'fine', g, '#6a7a4a'); lean = {n: (.55 if i % 2 else -.55) * (.4 + .6 * g.random()) for i, n in enumerate(TREE99)}; lean.update(trunk=.0, root=.3); base = {}
    for n, L in TREE99.items():
        s0, y0 = L[0]; z0 = min(((abs(s0 - q[0]) + abs(y0 - q[1]), q[2]) for q in base.values()), default=(0, 0))[1]; P = [(s / 1000, y / 1000 - .76, z0 + lean[n] * math.hypot(s - s0, (y - y0) * .35) / 1000) for s, y in L]; [base.__setitem__((n, i), (s, y, p[2])) for i, ((s, y), p) in enumerate(zip(L, P))]
        r = (.0125, .0062) if n == 'trunk' else (.0105, .007) if n == 'root' else (.0046, .0014) if n in ('a1', 'c1', 'c2', 'd1', 'b2') else (.0032, .0011); C = cr(P, 3); k.tube([tuple(p) for p in C], np.linspace(*r, len(C)), 'mt#7a5f4a', n=6 if r[0] > .01 else 4)
        if n in ('trunk', 'root'): continue
        for i in range(2, len(C), 1): p = np.array(C[i]) + g.normal(0, .004, 3); k.ball(*p, .0040 + .0018 * g.random(), 'mt#' + ('8a7f58', '7a6a4c', '9aa06a')[i % 3], 4, 3, 1.3)
    for p in ((-.045, .485, .03), (.053, .490, -.02), (-.12, .47, .04), (.02, .63, .01)): petals(k, p, (0, .3, 1), .006, .014, 5, 'leafy#f6f1ea', .3, .7, 1, seg=2)
def mumpot(k, c, seed=3, h=.30):
    """a pot of small flowers among dark leaves"""
    k.lathe([(.050, 0), (.066, .085), (.072, .090), (.066, .092), (.001, .080)], 'mt#8a4a34', 20); g = rng(seed); P, N = plants.blob(g, 34, (0, h * .62, 0), (.12, h * .34, .12), .5); plants.cards(k, P, N, .10, 'fine', g, '#86a672')
    for i in range(9): a = i * 2.4; q = .125 * math.sqrt((i + .5) / 9); pompon(k, (math.cos(a) * q, h * .72 + .30 * h * (1 - (q / .125) ** 2) + g.uniform(-.01, .02), math.sin(a) * q), (math.cos(a) * q * 3, .6, math.sin(a) * q * 3), .017, c, i + seed)
def cup96(k, x, z, a, saucer=True):
    """a small tall cup, pink sprigs on it, on a saucer no wider than a hand: 5 and 10 cm across (two prints)"""
    with k.at(x, 0, z, ry=a):
        if saucer: plate(k, .049); k.lathe([(.016, .006), (.0195, .012), (.0225, .034), (.0240, .062), (.0222, .062), (.0200, .030), (.001, .012)], 'gl#f3f1ea', 18); china(k, [(.0218, .026), (.0238, .054)], 18, 2); k.tube([tuple(p) for p in cr([(.0225, .054, 0), (.0370, .050, 0), (.0350, .030, 0), (.0205, .024, 0)], 3)], .0024, 'gl#f3f1ea', n=6); k.disc(.0212, .046, 'gl#8a4a22', 16)
        else: k.lathe([(.016, 0), (.018, .005), (.027, .030), (.0315, .054), (.0290, .054), (.024, .028), (.001, .010)], 'gl#f5f2ea', 20); china(k, [(.0232, .020), (.0302, .046)], 20, 2)
def tea96(k):
    """what stands on the low table that afternoon, where two prints have each thing, laid through the table's own height (they agree to about 8 cm); (x, z) from its middle"""
    with k.at(.080, 0, .185, s=.80): plate(k, .066, 'ece6da'); k.lathe([(.050, .006), (.056, .015), (.056, .075), (.053, .079)], 'gl#e9dfca', 24); k.lathe([(.057, .076), (.057, .088), (.032, .102), (.010, .106), (.013, .124), (.001, .128)], 'gl#c99a72', 24); k.lathe([(.0565, .048), (.0572, .051), (.0572, .059), (.0565, .061)], 'gl#c98a72', 24)
    with k.at(-.022, 0, .080, s=.92): k.lathe([(.030, 0), (.046, .026), (.050, .056), (.040, .084), (.030, .096), (.036, .108), (.031, .106)], 'gl#8e2430', 24); A_ = np.linspace(0, 2 * np.pi, 37); Y_ = np.array([.1085, .096, .084, .070, .058]); lo = .040 + .011 * np.sin(A_ * 5) + .008 * np.sin(A_ * 11 + 1); k.net(np.array([[((R1 := float(np.interp(y_ := y0 if j < 4 else l, [0, .026, .056, .084, .096, .108], [.030, .046, .050, .040, .030, .036])) + .0007) * math.cos(a), y_, -R1 * math.sin(a)) for a, l in zip(A_, lo)] for j, y0 in enumerate(Y_)])[::-1], 'gl#b9d3d6', two=True); F96.marguerites96(k, .100)
    with k.at(-.080, 0, .372, s=.80):                                                        # the round box of sweets, open: bright pink, six wells round a seventh
        k.lathe([(.001, .003), (.112, .003), (.124, .010), (.130, .044), (.127, .046), (.120, .014)], 'gl#d02560', 30); k.lathe([(.040, .004), (.041, .034), (.038, .034), (.037, .006)], 'gl#dc4a7c', 20); g_ = rng(964); C_ = ('e85a9a', 'f0c83a', 'f2e8dc', 'd8323e', 'e8902e', 'c9d86a')
        for i in range(6): a = i * 1.0472; k.box(.040, .004, -.0012, .120, .034, .0012, 'gl#dc4a7c', lm=0) if not i else [k.tube([(math.cos(a) * .040, .032, math.sin(a) * .040), (math.cos(a) * .122, .036, math.sin(a) * .122)], .0018, 'gl#dc4a7c', n=4)]; [k.ball(math.cos(a + .52 + u) * r_, .018 + .010 * (j % 2), math.sin(a + .52 + u) * r_, .0125, 'gl#' + C_[i], 7, 5, .7) for j, (u, r_) in enumerate(((-.25, .065), (.22, .068), (-.22, .096), (.05, .102), (.30, .095), (0, .080)))]
        [k.ball(math.cos(j * 1.26) * .020, .020, math.sin(j * 1.26) * .020, .012, 'gl#f2ead8', 7, 5, .7) for j in range(5)]
    with k.at(-.032, 0, .222): bowl(k, .050, .034, 'eceee8'); k.disc(.043, .027, 'gl#3a1814', 20); g_ = rng(965); [k.ball(g_.uniform(-.028, .028), .029, g_.uniform(-.028, .028), .0075, 'gl#4a1d16', 6, 4, .7) for _ in range(16)]
    with k.at(-.157, 0, -.062): bowl(k, .061, .036, 'eceee8'); k.disc(.053, .028, 'gl#8a2420', 22); g_ = rng(966); [k.ball(math.cos(a) * r_, .030, math.sin(a) * r_, .0052, 'gl#' + ('a8302a', 'efe2cf', '7a1c18', 'c05a3a')[i % 4], 5, 4, .6) for i, (a, r_) in enumerate(zip(g_.uniform(0, 6.28, 46), .048 * np.sqrt(g_.random(46))))]
    for x, z, a in ((.045, -.055, 200), (.093, -.158, 250), (-.015, -.200, 160)): cup96(k, x, z, a)
    cup96(k, -.100, -.345, 40, False)
    [k.box(x - .013, 0, z - .0075, x + .013, .011, z + .0075, 'pa#' + c, r=.004) for x, z, c in ((.055, .400, 'c22a2a'), (.105, .372, 'e2b48a'), (.020, .455, 'd8d2c4'))]
# ── 3/3/1996: the sofa in the south-western corner of its half; behind its back the white table, pushed to the wall and drawn short, with everything on it that had been given; a chair or two, the old cupboard far back ──
def f1995(k, L):
    at = k.at; bigsofa(k, 2.96, 3, 2)
    with at(-.162, 0, 1.90, ry=91.4): blacktable(k, .98, .47, .445)                          # its corners in two prints solved together; it had been put 40 cm too near the doors
    with at(-.162, .445, 1.90, ry=1.4): tea96(k)
    with at(-.45, 0, 3.785, ry=-1.5): foldtable(k, 1.38)
    with at(-.225, .745, 3.62): vase96(k); F96.bunch96(k, (-.225, .745, 3.62))
    with at(-.545, .745, 3.52, s=.88): F96.carnations96(k)
    with at(.08, .745, 3.72): F96.tulips96(k, (.08, .745, 3.72))
    with at(-.375, .745, 3.571, ry=186):
        k.box(-.045, 0, -.045, .045, .285, .045, 'gl#121215', r=.002); k.add([(-.045, .088, .0454), (.045, .148, .0454), (.045, .198, .0454), (-.045, .138, .0454)], [(0, 0, 1)] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'pa#c9a24a', lm=0); k.add([(-.045, .094, .0456), (.045, .154, .0456), (.045, .192, .0456), (-.045, .132, .0456)], [(0, 0, 1)] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'pa#17171b', lm=0); [k.box(-.034, y0, .0452, .034, y1, .0458, 'pa#c9a24a', lm=0) for y0, y1 in ((.262, .264), (.060, .062), (.046, .048))]
    with at(.15, .745, 3.90): mumpot(k, '8a1420', 3, .34)
    with at(-.085, .745, 3.545): k.lathe([(.055, 0), (.050, .008), (.030, .030), (.034, .048)], 'gl#e4e2da', 20)
    with at(-.085, .790, 3.545): bowl(k, .098, .055, 'e4e2da'); [mandarin(k, x, y, z, i, r) for x, y, z, i, r in ((.045, .078, .0, 1, .043), (-.040, .080, -.020, 2, .042), (.0, .076, .046, 4, .040), (.030, .138, -.004, 0, .042))]; k.ball(-.052, .080, .040, .036, 'gl#d9a24a', 14, 9, .92)
    for x, z, r in ((-.06, 3.90, .042), (-.17, 3.93, .034)):
        with at(x, .745, z): k.lathe([(r * .7, 0), (r, r * .8), (r, r * 2.1), (r * .72, r * 2.7), (r * .86, r * 3.1), (r * .72, r * 3.1), (.001, r * 2.5)], 'gl#cfcdc4', 20)
    with onwest(k, 1.61, 1.50): hungsheet(k, .53, .715, 'calpark')
    with at(-1.206, 0, .008): cornertable(k)                                                # (from a print of the year before: 1995)
    with at(-1.190, 1.0, .215): earedvase(k); mums95(k)
    with at(1.18, 0, 1.18): roundstand(k, .72, .205)
    with at(1.18, .72, 1.18): narcissus(k)
    for x, z, r in ((-1.04, 4.40, 178), (.54, 4.18, 192), (.62, 6.30, 230)):
        with at(x, 0, z, ry=r): foldchair(k, '5a1a22')
    with south(k, 1.12, L - .01): oldcabinet(k)
def leafy_(k, n, c, sp, L, seed, cs=('2f5a38', '3d6b42', '26492e')):
    """the leaves of a bunch: n of them about the middle c, within sp of it, looking outward and up"""
    g = rng(seed); c, sp = np.asarray(c, float), np.asarray(sp, float)
    for i in range(n): q = nrm(g.normal(0, 1, 3) + [0, .1, 0]); p = c + q * sp * g.uniform(.55, 1.); d = nrm(q * [1, .35, 1] + [0, .30, 0] + g.normal(0, .3, 3)); leaflet(k, p, d, L * g.uniform(.75, 1.2), L * g.uniform(.30, .42), cs[i % len(cs)], nrm(np.array([0, 1., 0]) + q * .7), True)
def mumhead(k, o, d, r, seed):
    """a great shaggy chrysanthemum looking along d: four rings of narrow petals, the outer ones long and bent back at the tip, the inner ones closing over the heart"""
    g = rng(seed); d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float)
    for n, ln, a0, a1, w, c in ((22, 1., 8, -26, .125, 'f6c426'), (20, .86, 26, 4, .125, 'f3bb20'), (16, .66, 48, 40, .115, 'efb01c'), (11, .44, 70, 92, .105, 'e7a218')):
        P, N, T = [], [], []
        for i in range(n):
            a = (i + g.uniform(-.25, .25)) / n * 6.283 + ln * 3; ra = u * math.cos(a) + v * math.sin(a); ta = np.cross(d, ra); L = r * ln * g.uniform(.86, 1.10); e0, e1 = math.radians(a0 + g.uniform(-7, 7)), math.radians(a1 + g.uniform(-9, 9)); p = o + ra * r * .06 + d * r * .10; b = len(P)
            for j, (t, ww) in enumerate(((0, .45), (.42, 1.), (.82, .92), (1., .30))):
                e = e0 + (e1 - e0) * t; p = p + (ra * math.cos(e) + d * math.sin(e)) * L * (0 if j == 0 else (.42, .40, .18)[j - 1]); P += [p - ta * r * w * ww, p + ta * r * w * ww]; N += [nrm(d * math.cos(e) - ra * math.sin(e) + d * .3)] * 2
            for j in range(3): q = b + 2 * j; T += [[q, q + 1, q + 3], [q, q + 3, q + 2]]
        k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#' + c)
def mums95(k):
    """seven great yellow chrysanthemums, a red ribbon tied round the vase's neck, its ends hanging down before it (a print of 1995; from the vase's foot)"""
    for x, y, z, r in ((-.175, .571, .015, .050), (-.124, .596, -.055, .050), (.017, .621, -.045, .054), (.081, .546, .075, .052), (.177, .575, .045, .056), (.200, .557, -.035, .048), (.304, .504, .015, .044)):
        r *= 1.12; d = nrm(np.array([x * 1.6 + .22, .42, z * 1.6 + .50])); mumhead(k, (x, y, z), d, r, 40 + int(abs(x) * 999)); petals(k, np.array([x, y, z]) - d * r * .10, d, r * .30, r * .24, 9, 'leafy#4f7a44', .5, .22); k.tube([(x * .12, .16, z * .12), (x * .55, .40, z * .5), (x, y, z)], .0028, 'mt#3f6a3a', n=5)
    leafy_(k, 60, (.03, .400, .01), (.185, .120, .140), .080, 95); P, N = plants.blob(rng(951), 74, (.028, .405, .01), (.185, .140, .140), .45); plants.cards(k, P, N, .135, 'broad', rng(952), '#6fa078'); c = 'silk#c81e2c'; k.lathe([(.0445, .196), (.0460, .201), (.0445, .206)], c, 20)
    for s in (-1, 1): k.net(np.array([[(s * (.004 + .040 * math.sin(q * 3.14)), .204 + .016 * math.sin(q * 6.28) + w * .012, .046 + .012 * math.sin(q * 3.14)) for q in np.linspace(0, 1, 9)] for w in (-.5, .5)]), c, two=True); k.net(np.array([[(s * .008 + s * .014 * t + .004 * math.sin(t * 9), .198 - (.215 if s > 0 else .150) * t, .050 + .034 * math.sin(min(t * 2.2, 1.57)) + .005 * math.sin(t * 11) + dx * .3) for dx in (0,)] + [(s * .008 + s * .014 * t + .015 + .004 * math.sin(t * 9 + .6), .198 - (.215 if s > 0 else .150) * t, .048 + .034 * math.sin(min(t * 2.2, 1.57)) + .005 * math.sin(t * 11 + 1))] for t in np.linspace(0, 1, 9)]), c, two=True)
def roses02(k):
    """five roses the colour of apricots in the same vase at the feast of 2002 (from its foot)"""
    for i, (x, y, z) in enumerate(((-.166, .421, .045), (-.048, .388, .015), (-.006, .397, -.035), (.061, .440, -.005), (.132, .331, .025))): d = nrm(np.array([x * 1.6, 1., z * 1.6 + .25])); rosebloom(k, (x, y - .012, z), d, .030, ('ee9a34', 'e8762e', 'f0862c', 'f2b23e', 'ea7a34')[i], .55, 60 + i); petals(k, (x, y - .014, z), d, .014, .014, 5, 'leafy#4f7a3a', .5, .3); k.tube([(x * .12, .16, z * .12), (x * .6, .31, z * .6), (x, y - .01, z)], .0026, 'mt#4a703c', n=5)
    leafy_(k, 34, (.0, .315, .01), (.125, .070, .100), .062, 102, ('3f6b3e', '55834c', '34583a'))
def redchair(k, c='4c191d'):
    """a chair of straight steel tube, seat and tall back thickly padded in dark red: a child sat on it at Tết 1999 (measured there: 36 cm wide, its back 48 to 86 cm from the floor, two bars between the front legs)"""
    q = 'chrome'; X = .180
    for s in (-1, 1):
        k.tube([(s * X, .0, .172), (s * X, .455, .168)], .0105, q, n=8); k.tube([(s * X, .0, -.205), (s * X, .400, -.165)], .0105, q, n=8); k.tube([tuple(p) for p in cr([(s * X, .400, -.165), (s * (X - .004), .560, -.186), (s * (X - .010), .780, -.232)], 3)], .0105, q, n=8)
        k.tube([(s * X, .398, .168), (s * X, .398, -.165)], .0095, q, n=7); k.tube([(s * X, .275, .170), (s * X, .275, -.177)], .0080, q, n=6); [k.cyl((s * X, 0, z), (s * X, .024, z), .0145, 'black', n=8) for z in (.172, -.205)]
    for y in (.398, .312, .252): k.tube([(-X, y, .170), (X, y, .170)], .0090, q, n=7)
    k.tube([(-X, .398, -.165), (X, .398, -.165)], .0090, q, n=7)
    with k.at(0, .404, .004, rx=-90): field(k, board_(.352, .366, .045), [(0, 0), (.003, .026), (.012, .044), (.034, .054)], 'gl#' + c)
    P = board_(.366, .378, .070, 6)
    with k.at(0, .668, -.196, rx=-9): field(k, P, [(0, 0), (.003, .020), (.012, .036), (.036, .046)], 'gl#' + c)
    with k.at(0, .668, -.196, rx=9, ry=180): field(k, P, [(0, 0), (.003, .010), (.012, .014)], 'gl#' + c)
    k.solid((-.19, 0, -.23), (.19, .86, .18))
def patbowl(k, r=.057, h=.055):
    """a bowl of the time: a broad band of brick red between dark blue lines, pale medallions in it"""
    k.lathe([(r * .45, 0), (r * .48, .008), (r * .70, h * .28), (r * .93, h * .72), (r, h), (r * .965, h), (r * .86, h * .72), (r * .55, .016), (.001, .014)], 'gl#f2efe6', 20); R = lambda y0, y1, c: k.lathe([(r * (.70 + .30 * ((y - .28) / .72) ** .8) + .0012, h * y) for y in np.linspace(y0, y1, 4)], 'gl#' + c, 20); R(.40, .86, 'a8472c'); R(.35, .40, '2c3560'); R(.86, .91, '2c3560')
    for a in np.arange(7) * .8976: q = r * .925 + .0020; k.ball(math.cos(a) * q, h * .62, math.sin(a) * q, .0095, 'gl#efe6d2', 7, 5, .9); k.ball(math.cos(a) * (q + .0045), h * .62, math.sin(a) * (q + .0045), .0058, 'gl#2c3560', 6, 4, .9)
def feast02(k):
    """what stood on the two tables pushed together, laid down where the print of the feast has it as far as one can see between the glasses: four white bowls with pink sprigs at the near end, a plate of brown fried balls, bowls banded in brick red, a soup under green leaves, a great bowl of glass noodles; behind it what shows of the rest (metres in the room; the length of the table is less sure than its width)"""
    T = .745; at = lambda x, z, **o: k.at(x, T, z, **o); W_ = 'gl#f1f1ec'
    def bowl(r, h, fill, seed, cell_=None, hh=.012):
        k.lathe([(r * .42, 0), (r * .45, .010), (r * .72, h * .34), (r * .95, h * .82), (r, h), (r * .97, h), (r * .88, h * .70), (.001, .018)], W_, 26); china(k, [(r * .86 + .0010, h * .56), (r * .965 + .0010, h * .84)], 26, 5)
        heaped(k, r * .90, hh, cell_, seed, h * .74, bump=.15) if cell_ else k.disc(r * .88, h * .74, fill, 24)
    for i, (x, z, a) in enumerate(((.662, 4.885, 12), (.533, 4.822, 118), (.307, 4.846, 58), (.142, 5.249, -4))):
        with at(x, z): k.lathe([(.024, 0), (.026, .009), (.038, .017), (.050, .038), (.0545, .056), (.0525, .056), (.047, .038), (.030, .019), (.001, .015)], W_, 20); china(k, [(.0478, .0335), (.0540, .0510)], 20, 4)
        chop = math.radians(a); k_ = .10 if i in (0, 3) else .03
        with at(x + math.cos(chop) * k_, z - math.sin(chop) * k_): chopsticks(k, 0, 0, a, .056)
    with at(.432, 5.041): r = .078; k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .013), (r, .017), (r * .985, .019), (r * .62, .006), (.001, .005)], W_, 26); [lump(k, *p, .0165, .0145, .0155, 'mt#' + ('9a6030', '84501f', 'a86e38')[i % 3], 40 + i, (8, 5), .12) for i, p in enumerate(((-.034, .018, .012), (.002, .019, .024), (.036, .018, .008), (-.018, .018, -.022), (.020, .019, -.024), (.002, .036, .0), (-.044, .017, -.016)))]
    with at(.432, 4.862, ry=8): lump(k, 0, .013, 0, .060, .012, .026, 'pa#f6f6f2', 71, (14, 7), .22)                                # a napkin, crumpled
    for x, z in ((.544, 5.443), (.258, 6.96), (.655, 6.90)):
        with at(x, z): patbowl(k)
    with at(.544, 5.443): heaped(k, .048, .010, (2, 2), 83, .044)
    with at(.415, 5.536): bowl(.080, .066, 'gl#b9a35e', 84); [petals(k, (math.cos(a) * .035, .056, math.sin(a) * .035), (math.cos(a) * .5, 1, math.sin(a) * .5), .020, .040, 3, 'leafy#4f7a3a', .3, .5) for a in (.4, 2.2, 3.6, 5.3)]
    for kind, x, z, r in (('greens', .278, 5.612, .080), ('greens', .255, 6.262, .078), ('chicken', .628, 6.22, .072), ('meat', .585, 6.52, .066), ('gio', .165, 6.62, .070), ('cha', .640, 5.92, .066), ('nem', .425, 5.86, .080), ('bun', .378, 6.76, .084)):
        with k.at(0, T, 0): dish(k, x, z, kind, r)
    with at(.414, 6.231): bowl(.098, .080, '', 86, (1, 0), .016); [lump(k, math.cos(a) * .045, .076, math.sin(a) * .045, .020, .005, .012, 'mt#2e211a', 90 + i, (7, 4), .3, a * 57) for i, a in enumerate((.7, 2.9, 4.4))]
    with at(.450, 7.06): bowl(.080, .070, 'gl#c9bd94', 87); k.tube([(.02, .060, 0), (-.05, .092, .02), (-.11, .118, .035)], [.006, .005, .006], 'steelm', n=6)
    for x, z in ((.520, 7.17), (.420, 7.18), (.345, 7.15)):
        with at(x, z): k.lathe([(.022, 0), (.0325, .006), (.0325, .108), (.027, .116), (.027, .118), (.001, .114)], 'steelm', 18); k.lathe([(.0329, .010), (.0330, .012), (.0330, .102), (.0329, .104)], 'gl#e6dfc8', 18); k.lathe([(.0332, .040), (.0333, .044), (.0333, .070), (.0332, .074)], 'gl#a8783a', 18)
    for x, z, c, h in ((.232, 5.001, 'e4e7e4', .112), (.625, 5.30, '5a1f1c', .090), (.118, 5.62, 'e4e7e4', .105), (.650, 6.10, 'e4e7e4', .108), (.120, 6.42, 'c98a2a', .100), (.640, 6.66, 'c98a2a', .100), (.135, 6.98, 'c98a2a', .100)):
        with k.at(0, T, 0): glasscup(k, x, z, c, h, .031)
    for x, z, a in ((.655, 5.62, 80), (.660, 6.36, 84), (.120, 5.94, 96), (.125, 6.80, 92)):
        with at(x, z): ricebowl(k, 0, 0); chopsticks(k, 0, 0, a, .056)
def tea2000(k):
    """what stood on the pearl table at the feast of 2002, (x, z) in the room"""
    c = lambda x, z: k.at(x + .10, 0, z - .98)
    with c(-.22, 1.26): k.lathe([(.040, 0), (.070, .018), (.076, .045), (.072, .062), (.068, .062), (.001, .050)], 'gl#eed6d6', 26); g = rng(5); [k.ball(*(g.uniform(-.045, .045, 2)[0], .062, g.uniform(-.045, .045)), .008, 'mt#8a4a2a', 5, 4, .5) for _ in range(16)]
    with c(.0, 1.28): k.lathe([(.066, 0), (.074, .012), (.074, .060), (.070, .062)], 'gl#c81e2c', 12); k.lathe([(.077, .060), (.077, .078), (.060, .090), (.001, .094)], 'gl#d8283a', 12); k.box(-.030, .094, -.022, .040, .150, -.018, 'pa#c81e2c', r=.002)
    with c(-.33, 1.04): teapot(k, 'd9a878', 1.05)
    for x, z in ((.03, 1.13), (-.07, .96), (.02, .88)):
        with c(x, z): plate(k, .062); k.lathe([(.036, .006), (.0375, .012), (.030, .052), (.022, .066), (.020, .070), (.001, .068)], 'gl#f1f1ec', 18)
    with c(.10, 1.05): k.lathe([(.024, 0), (.030, .008), (.030, .034), (.026, .038)], 'gl#e08ac8', 18); k.lathe([(.024, .038), (.025, .070), (.018, .082), (.001, .084)], 'glassclear' if 'glassclear' in M else 'gl#dfe6e6', 16)
    with c(-.14, .62): saucercup(k, 0, 0, False, 40)
    with c(-.02, .68): plate(k, .066)
    with c(.02, .54): k.box(-.045, 0, -.03, .045, .022, .03, 'pa#5a2a1e', r=.002); k.box(-.030, .022, -.012, .010, .034, .012, 'pl#c8281e', r=.003)
def pcdesk(k, w=1.40, d=.50):
    """the white desk, closed toward the room, its top four centimetres thick and round at the edge. On the end that the print of the feast shows: a great white bowl with plates piled in it, crumpled paper, a white box. The computer is known from his own account of 1999 and 2000 only; it stands on the other end, where no print looks"""
    k.box(-w / 2, .707, -d / 2, w / 2, .747, d / 2, 'pl#f0eee8', r=.012); k.box(-w / 2 + .02, .02, d / 2 - .035, w / 2 - .02, .707, d / 2 - .012, 'pl#eceae4', lm=16); [k.box(s * (w / 2 - .016) - .012, 0, -d / 2 + .02, s * (w / 2 - .016) + .012, .707, d / 2 - .012, 'pl#e6e4dc', lm=12) for s in (-1, 1)]; W_ = 'gl#f3f3ee'
    with k.at(-.392, .747, .145):
        k.lathe([(.045, 0), (.048, .010), (.072, .030), (.094, .060), (.100, .078), (.097, .078), (.090, .060), (.060, .030), (.001, .020)], W_, 30)
        for i, (x, z, r, a) in enumerate(((.004, .002, .078, 3), (-.006, .004, .080, -4), (.006, -.004, .078, 5), (-.004, .002, .080, -3))):
            with k.at(x, .052 + i * .014, z, rx=a, rz=a * .6): k.lathe([(r * .5, 0), (r * .92, .012), (r, .017), (r * .985, .019), (r * .5, .005), (.001, .005)], W_, 26)
        [lump(k, *p, *q, 'pa#f7f7f3', 60 + i, (15, 8), .26, i * 70) for i, (p, q) in enumerate((((-.020, .150, -.030), (.062, .034, .048)), ((.012, .128, .034), (.046, .022, .040)), ((-.004, .182, -.050), (.040, .024, .034))))]
    with k.at(-.250, .747, -.105, ry=4): k.box(-.125, 0, -.125, .125, .205, .125, 'pa#f2f1ea', r=.002); k.box(-.128, .150, -.128, .128, .212, .128, 'pa#f6f5f0', r=.003)                                    # the white box
    with k.at(.44, .747, .02, ry=176): k.lathe([(.105, 0), (.108, .010), (.060, .022), (.050, .034)], 'pl#d9d8cd', 18); monitor04(k)
    with k.at(.44, .747, -.145, ry=180): keyboard(k)
    with k.at(.19, .747, -.170, ry=180): mouse(k)
    k.solid((-w / 2, 0, -d / 2), (w / 2, .9, d / 2))
def hungclothes(k):
    """over the back of the chair by the white desk: a black jacket, its collar gathered, its sleeves hanging, and beside it an end of cloth striped in blue, grey and white"""
    U = np.linspace(-1, 1, 29); c = 'cl#26272d'; prof = [(-.272, .57), (-.284, .72), (-.290, .88), (-.284, .99), (-.268, 1.045), (-.240, 1.074), (-.206, 1.048), (-.186, .98), (-.178, .84), (-.174, .68), (-.180, .60)]
    fold = lambda u, y: .009 * math.sin(u * 13 + y * 5) + .006 * math.sin(u * 23 - y * 9)
    k.net(np.array([[(u * (.170 + .045 * min(1, (1.07 - y) / .11) + .012 * math.sin(y * 9)), y + (.009 * abs(math.sin(u * 11)) if y > 1.03 else .016 * math.sin(u * 5 + 1) if y < .65 else 0) - .040 * max(0, abs(u) - .55) * (y > .9), z + (fold(u, y) if y < 1.03 else .003 * math.sin(u * 19)) * (-1 if z < -.24 else 1)) for u in U] for z, y in prof]), c, lm=20, two=True)
    for s_, z in ((-1, -.262), (1, -.258)): k.tube([tuple(p) for p in cr([(s_ * .176, 1.000, z), (s_ * .222, .900, z - .010), (s_ * .240, .760, z - .004), (s_ * .232, .620, z + .012), (s_ * .238, .520, z + .010)], 4)], [.052, .050, .047, .046, .046, .045, .044, .044, .043, .043, .042, .042, .041, .040, .039, .038, .038], c, n=11, lm=20)
    k.tube([(-.090, 1.060, -.236), (0, 1.082, -.232), (.090, 1.060, -.236)], [.020, .024, .020], c, n=9)                         # the collar
    y = 1.066; X = (.196, .254); R_ = ((.120, '2b3566'), (.008, '8f98a0'), (.012, '2b3566'), (.026, 'b9c0cf'), (.028, '7c8788'), (.024, 'c4cad6'), (.020, '8f98a0'), (.026, 'b9c0cf'), (.110, '252b4c'))
    for h, q in R_:
        for z0, w in ((-.318, .004), (-.172, .004)): k.net(np.array([[(x, y - h * v, z0 + .006 * math.sin((y - h * v) * 21 + x * 30)) for x in (X[0], sum(X) / 2, X[1])] for v in (0, .5, 1)]), 'cl#' + q, lm=0, two=True)
        y -= h
    k.net(np.array([[(x, 1.066 + .006 * math.sin(t), -.245 - .073 * math.cos(t)) for x in X] for t in np.linspace(0, math.pi, 7)]), 'cl#2b3566', lm=0, two=True)
# ── the birthday feast of 2002: the sofa had been pushed toward the doors to make room for the long table; behind it the great black cabinet and the presents on it; the white desk by the wall, and the chair with a jacket on it that had been pushed out from behind it. The dry apricot tree is of Tết 1999 ──
def f1999(k, L):
    at = k.at; bigsofa(k, 2.57, 2, 2)
    with at(.044, 0, 1.55, ry=92.7): pearltable(k, 1.0, .54)
    with at(.044, .46, 1.55, ry=-7.3): tea2000(k)
    with onwest(k, 1.826, 1.74): framed(k, .777, .50, 'cranes', 'gl#5a625c', .045)
    with at(-1.206, 0, .008): cornertable(k)
    with at(-1.190, 1.0, .215): earedvase(k); roses02(k)
    with at(-1.12, 0, 3.42): roundstand(k, .76, .150)
    with at(-1.12, .76, 3.42, ry=150): apricot(k)
    with at(1.18, 0, 1.30): roundstand(k, .72, .205)
    with at(1.18, .72, 1.30): bigvase(k, 'glad', 'white')
    with south(k, .455, L - .01): blackcabinet(k)
    with south(k, .455, L - .01, 1.590):                                                      # as they had it for the feast: presents, the five fruits, larkspur, two bottles
        with at(-.727, 0, .235): giftbasket(k)
        with at(-.014, 0, .22): fiveplate(k)
        with at(.33, 0, .22): vase_at(k, 0, 0, 0, .21, .079, 'cream'); larkspurs(k)
        with at(.638, 0, .22): winestand(k)
    for z in (5.375, 6.625):
        with at(.388, 0, z, ry=90): foldtable(k, 1.248)
    feast02(k)
    for x, z, r in ((.705, 4.43, 2), (1.06, 5.96, -88), (1.05, 6.53, -93), (1.06, 7.10, -86), (-.31, 6.02, 92), (-.30, 6.66, 87)):
        with at(x, 0, z, ry=r): (redchair(k) if 5.9 < z < 6.1 else foldchair(k, '4a1a20'))                              # (the one nearest us is the picture's; that others were like the red one of 1999 is a guess)
    with at(1.02, 0, 5.17, ry=-90): clothsofa(k, 1, (1, 1), W_=.50, top=.90)                                                      # one seat of the cloth sofa stood at the corner of the table, its back to the wall
    with at(-.645, 0, 4.10, ry=90): pcdesk(k)
    with at(-.875, 0, 5.12, ry=2): officechair(k, top=1.05, X=.235); hungclothes(k)
def larkspurs(k):
    """the bunch on the black cabinet in 2002: eleven spikes, two of them leaning far out, small leaves at their feet"""
    g = rng(15)
    for i in range(11): a = i * 2.4; b = g.uniform(.05, .22) if i > 1 else .26; h = g.uniform(.34, .62) if i > 1 else .40; F96.larkspur96(k, g, (math.cos(a) * .015, .17, math.sin(a) * .015), (math.cos(a) * b, .17 + h, math.sin(a) * b), ('4a4a9a', '5f58ae', '6a4a9a', '3f3f86'), 24)
    P, N = plants.blob(g, 34, (0, .30, 0), (.12, .10, .12), .5); plants.cards(k, P, N, .13, 'fine', g, '#7ea068')
