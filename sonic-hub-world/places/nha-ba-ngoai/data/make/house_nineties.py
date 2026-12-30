"""The long room in the nineties: as it was on the afternoon of 3 March 1996 (four prints of that day solved together) and at the birthday feast of 2002 (two prints). The prints are scans of one size, so the length of the lens is known from the paper; a trimmed print has its middle to one side, which was found too."""
from house_set import *; import house_flowers96 as F96; from house_flowers import leaflet, rosebloom
XE = 1.505; RAIL = .045                                                                     # the eastern wall; how far from its wall a back of the carved set stands
M.update(calpark=pic('calpark', .7))
def bigsofa(k, zc, n, m):
    """the cloth sofa in its corner: n seats along the western wall, m along its back; zc: the middle of the corner's depth. Seats 48 cm, an arm at each open end"""
    with k.at(wx(zc) + .47, 0, zc, ry=90): sofacorner(k, ez=.0)
    with onwest(k, zc - .44 - n * .24, 0, .47): clothsofa(k, n, (0, 1), W_=.48)
    with south(k, wx(zc) + .475 + m * .25, zc): clothsofa(k, m, (1, 0), W_=.50)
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
def tea96(k):
    """what stands on the low table that afternoon: (x, z) from its middle"""
    with k.at(.112, 0, .297): plate(k, .070, 'ece6da'); k.lathe([(.050, .006), (.056, .015), (.056, .075), (.053, .079)], 'gl#e9dfca', 24); k.lathe([(.057, .076), (.057, .088), (.032, .102), (.010, .106), (.013, .124), (.001, .128)], 'gl#c99a72', 24); k.lathe([(.0565, .048), (.0572, .051), (.0572, .059), (.0565, .061)], 'gl#c98a72', 24)
    with k.at(.030, 0, .196): k.lathe([(.030, 0), (.046, .026), (.050, .056), (.040, .084), (.030, .096), (.036, .108), (.031, .106)], 'gl#8e2430', 24); A_ = np.linspace(0, 2 * np.pi, 37); Y_ = np.array([.1085, .096, .084, .070, .058]); lo = .040 + .011 * np.sin(A_ * 5) + .008 * np.sin(A_ * 11 + 1); k.net(np.array([[((R1 := float(np.interp(y_ := y0 if j < 4 else l, [0, .026, .056, .084, .096, .108], [.030, .046, .050, .040, .030, .036])) + .0007) * math.cos(a), y_, -R1 * math.sin(a)) for a, l in zip(A_, lo)] for j, y0 in enumerate(Y_)])[::-1], 'gl#b9d3d6', two=True); F96.marguerites96(k, .100)
    with k.at(-.13, 0, .40):                                                                # the round box of sweets, open: bright pink, six wells round a seventh
        k.lathe([(.001, .003), (.112, .003), (.124, .010), (.130, .044), (.127, .046), (.120, .014)], 'gl#d02560', 30); k.lathe([(.040, .004), (.041, .034), (.038, .034), (.037, .006)], 'gl#dc4a7c', 20); g_ = rng(964); C_ = ('e85a9a', 'f0c83a', 'f2e8dc', 'd8323e', 'e8902e', 'c9d86a')
        for i in range(6): a = i * 1.0472; k.box(.040, .004, -.0012, .120, .034, .0012, 'gl#dc4a7c', lm=0) if not i else [k.tube([(math.cos(a) * .040, .032, math.sin(a) * .040), (math.cos(a) * .122, .036, math.sin(a) * .122)], .0018, 'gl#dc4a7c', n=4)]; [k.ball(math.cos(a + .52 + u) * r_, .018 + .010 * (j % 2), math.sin(a + .52 + u) * r_, .0125, 'gl#' + C_[i], 7, 5, .7) for j, (u, r_) in enumerate(((-.25, .065), (.22, .068), (-.22, .096), (.05, .102), (.30, .095), (0, .080)))]
        [k.ball(math.cos(j * 1.26) * .020, .020, math.sin(j * 1.26) * .020, .012, 'gl#f2ead8', 7, 5, .7) for j in range(5)]
    with k.at(-.12, 0, -.09): bowl(k, .072, .045, 'eceee8'); k.disc(.060, .036, 'gl#8a2420', 20)
    for x, z in ((-.03, -.19), (.10, -.15), (-.10, -.36)): saucercup(k, x, z, False, x * 900)
    [k.box(x - .014, 0, z - .008, x + .014, .012, z + .008, 'pa#' + c, r=.004) for x, z, c in ((.17, .33, 'c22a2a'), (.12, .37, 'd9a23a'))]
# ── 3/3/1996: the sofa in the south-western corner of its half; behind its back the white table, pushed to the wall and drawn short, with everything on it that had been given; a chair or two, the old cupboard far back ──
def f1995(k, L):
    at = k.at; bigsofa(k, 2.815, 3, 2)
    with at(.0, 0, 1.52, ry=94): blacktable(k, 1.03, .57, .45)
    with at(.0, .45, 1.52): tea96(k)
    with at(-.45, 0, 3.65, ry=-3): foldtable(k, 1.38)
    with at(-.225, .745, 3.62): vase96(k); F96.bunch96(k, (-.225, .745, 3.62))
    with at(-.545, .745, 3.49): F96.carnations96(k)
    with at(.08, .745, 3.72): F96.tulips96(k, (.08, .745, 3.72))
    with at(-.375, .745, 3.571, ry=186):
        k.box(-.045, 0, -.045, .045, .285, .045, 'gl#121215', r=.002); k.add([(-.045, .088, .0454), (.045, .148, .0454), (.045, .198, .0454), (-.045, .138, .0454)], [(0, 0, 1)] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'pa#c9a24a', lm=0); k.add([(-.045, .094, .0456), (.045, .154, .0456), (.045, .192, .0456), (-.045, .132, .0456)], [(0, 0, 1)] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'pa#17171b', lm=0); [k.box(-.034, y0, .0452, .034, y1, .0458, 'pa#c9a24a', lm=0) for y0, y1 in ((.262, .264), (.060, .062), (.046, .048))]
    with at(.15, .745, 3.90): mumpot(k, '8a1420', 3, .34)
    with at(-.085, .745, 3.470): k.lathe([(.055, 0), (.050, .008), (.030, .030), (.034, .048)], 'gl#e4e2da', 20)
    with at(-.085, .790, 3.470): bowl(k, .098, .055, 'e4e2da'); [mandarin(k, x, y, z, i, r) for x, y, z, i, r in ((.045, .078, .0, 1, .043), (-.040, .080, -.020, 2, .042), (.0, .076, .046, 4, .040), (.030, .138, -.004, 0, .042))]; k.ball(-.052, .080, .040, .036, 'gl#d9a24a', 14, 9, .92)
    for x, z, r in ((-.06, 3.90, .042), (-.17, 3.93, .034)):
        with at(x, .745, z): k.lathe([(r * .7, 0), (r, r * .8), (r, r * 2.1), (r * .72, r * 2.7), (r * .86, r * 3.1), (r * .72, r * 3.1), (.001, r * 2.5)], 'gl#cfcdc4', 20)
    with onwest(k, 1.61, 1.50): hungsheet(k, .53, .715, 'calpark')
    with at(-1.206, 0, .008): cornertable(k)                                                # (from a print of the year before: 1995)
    with at(-1.190, 1.0, .215): earedvase(k); mums95(k)
    with at(1.18, 0, 1.18): roundstand(k, .72, .205)
    with at(1.18, .72, 1.18): narcissus(k)
    for x, z, r in ((-1.04, 4.30, 178), (.54, 4.10, 192), (.62, 6.30, 230)):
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
def feasttable(k, x, z, dishes, bottles, chairs, c):
    with k.at(x, 0, z, ry=90): foldtable(k, 1.80)
    with k.at(x, .745, z, ry=90): feast(k, 1.8, .72, dishes, [(-.62, .26, 0), (-.10, .28, 0), (.42, .27, 0), (-.58, -.26, 180), (-.06, -.28, 180), (.50, -.27, 180)], bottles, [(-.30, .30, 'c98a2a'), (.18, .30, 'c98a2a'), (.22, -.30, 'c98a2a'), (-.32, -.30, 'c98a2a')])
    for a, b, r in chairs:
        with k.at(a, 0, b, ry=r + 4 * math.sin(b * 9)): foldchair(k, c)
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
def pcdesk(k, w=1.16, d=.60):
    """the white desk, closed toward the room; the screen's back to us, two dark loudspeakers, papers. One sat between it and the wall"""
    k.box(-w / 2, .705, -d / 2, w / 2, .735, d / 2, 'pl#f0eee8', r=.004); k.box(-w / 2 + .02, .02, d / 2 - .045, w / 2 - .02, .705, d / 2 - .025, 'pl#eceae4', lm=16); [k.box(s * (w / 2 - .012) - .012, 0, -d / 2 + .02, s * (w / 2 - .012) + .012, .705, d / 2 - .02, 'pl#e6e4dc', lm=12) for s in (-1, 1)]
    with k.at(.14, .735, -.02, ry=176): k.lathe([(.105, 0), (.108, .010), (.060, .022), (.050, .034)], 'pl#d9d8cd', 18); monitor04(k)
    with k.at(0, .735, -.20, ry=180): keyboard(k)
    with k.at(.30, .735, -.20, ry=180): mouse(k)
    for x in (-.40, .40):
        with k.at(x, .735, .02): k.box(-.05, 0, -.06, .05, .27, .06, 'pl#17191c', r=.006); [k.box(-.045, .05 + i * .035, .0605, .045, .062 + i * .035, .062, 'pl#8a93a4', lm=0) for i in range(5)]
    with k.at(.42, .735, .20, ry=12): papers(k, .21, .29, .05, 9, 13)
    k.solid((-w / 2, 0, -d / 2), (w / 2, .9, d / 2))
# ── the birthday feast of 2002: the sofa had been pushed toward the doors to make room for the long table; behind it the great black cabinet and the presents on it; the computer's desk by the wall. The dry apricot tree is of Tết 1999 ──
def f1999(k, L):
    at = k.at; bigsofa(k, 2.47, 2, 2)
    with at(.044, 0, 1.55, ry=92.7): pearltable(k, 1.0, .54)
    with at(.044, .46, 1.55, ry=-7.3): tea2000(k)
    with onwest(k, 1.826, 1.74): framed(k, .777, .50, 'cranes', 'gl#5a625c', .045)
    with at(-1.206, 0, .008): cornertable(k)
    with at(-1.190, 1.0, .215): earedvase(k); roses02(k)
    with at(-1.12, 0, 3.42): roundstand(k, .76, .150)
    with at(-1.12, .76, 3.42, ry=150): apricot(k)
    with at(1.18, 0, 1.30): roundstand(k, .72, .205)
    with at(1.18, .72, 1.30): bigvase(k, 'glad', 'white')
    with south(k, .44, L - .01): blackcabinet(k)
    with south(k, .44, L - .01, 1.545):                                                      # as they had it for the feast: presents, the five fruits, larkspur, two bottles
        with at(-.727, 0, .235): giftbasket(k)
        with at(-.014, 0, .22): fiveplate(k)
        with at(.33, 0, .22): vase_at(k, 0, 0, 0, .21, .079, 'cream'); larkspurs(k)
        with at(.638, 0, .22): winestand(k)
    feasttable(k, .345, 5.62, [(-.58, .02, 'nem'), (-.20, -.05, 'gio'), (.18, .06, 'mix'), (.55, -.03, 'chicken'), (-.38, .16, 'greens', .08), (.36, -.18, 'cha', .09), (0, .20, 'bun', .10)], [(.75, .10), (.73, -.02, 'c9661a', 'e0761c', 'e8a03a')], [(-.33, 5.96, 90), (-.33, 6.50, 90), (1.05, 5.27, -90), (1.05, 5.99, -90), (.62, 4.32, 0)], '1c1c1e')
    with at(-.70, 0, 4.66, ry=90): pcdesk(k)
    with at(-1.06, 0, 4.76, ry=80): officechair(k)
def larkspurs(k):
    """the bunch on the black cabinet in 2002: eleven spikes, two of them leaning far out, small leaves at their feet"""
    g = rng(15)
    for i in range(11): a = i * 2.4; b = g.uniform(.05, .22) if i > 1 else .26; h = g.uniform(.34, .62) if i > 1 else .40; F96.larkspur96(k, g, (math.cos(a) * .015, .17, math.sin(a) * .015), (math.cos(a) * b, .17 + h, math.sin(a) * b), ('4a4a9a', '5f58ae', '6a4a9a', '3f3f86'), 24)
    P, N = plants.blob(g, 34, (0, .30, 0), (.12, .10, .12), .5); plants.cards(k, P, N, .13, 'fine', g, '#7ea068')
