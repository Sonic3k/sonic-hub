"""House numbers along every street that is drawn: as the map has them where it has any (its addresses, and the numbers its alleys are called by: an alley bears the number of the house before its mouth), and between and
beyond those in even steps. The rule of the numbering (Bộ Xây dựng, 05/2006/QĐ-BXD): from north to south, from east to west; odd ones on the left, even ones on the right.
    N = Numbers(ways); N.of(name) → a Line or None;  Line.at(p) → (metres from where the numbers begin, +1 right / -1 left of the way they rise, how far off);  Line.knots(side) → (metres, numbers), rising"""
import re, collections, heapq, numpy as np, base as B; from scipy.spatial import cKDTree; from frame import *
STEP = 2 / 5.; FIRST = {-1: 1., 1: 2.}; NO = re.compile(r'^(?:số\s*)?(\d{1,4})\s*[A-Za-z]?$', re.I); MOUTH = re.compile(r'^ngõ\s+(\d{1,4})[A-Za-z]?(?:/\d+)*\s+(.+)$', re.I); EAST = np.array([math.cos(A), -math.sin(A)]); NORTH = np.array([-math.sin(A), -math.cos(A)])      # (the compass' ways in the frame: x, z)
bare = lambda n: re.sub(r'^(phố|đường|ngõ|đại lộ)\s+', '', n.strip(), flags=re.I).lower()
def rising(s, v):
    """the longest row of these numbers that rises with s (what stands against it was put down in the wrong place): the places it keeps"""
    if not len(s): return np.zeros(0, int)
    o = np.lexsort((v, s)); best = np.ones(len(o), int); prev = np.full(len(o), -1)
    for i in range(1, len(o)):
        a = o[:i]; ok = (v[a] < v[o[i]]) & (s[a] < s[o[i]] - .5) | (v[a] == v[o[i]]); c = np.where(ok, best[:i], 0); k = int(np.argmax(c))
        if c[k] > 0: best[i] = c[k] + 1; prev[i] = k
    k = int(np.argmax(best)); r = []
    while k >= 0: r.append(o[k]); k = prev[k]
    return np.array(r[::-1])
class Line:
    """all ways of one name as one line: every node's distance from the end where the numbers begin"""
    def __init__(s, name, ways):
        s.name = name; nd, G, comp = {}, collections.defaultdict(list), {}
        for w in ways:
            q = [tuple(p) for p in np.round(w['p'], 2)]
            for a, b in zip(q[:-1], q[1:]): l = float(np.hypot(a[0] - b[0], a[1] - b[1])); G[a].append((b, l)); G[b].append((a, l))
        one = np.array(sorted({tuple(p) for w in ways if w['one'] for p in np.round(w['p'], 2)}))                          # (two roadways of a street run side by side: a step across wherever their corners lie near)
        if len(one) > 1: [(G[a].append((b, l)), G[b].append((a, l))) for i, j in cKDTree(one).query_pairs(42.) for a, b, l in [(tuple(one[i]), tuple(one[j]), float(np.hypot(*(one[i] - one[j]))))]]
        P = np.array(list(G)); lab = {}; n = 0
        for a in G:
            if a in lab: continue
            st = [a]; lab[a] = n
            while st:
                for b, _ in G[st.pop()]:
                    if b not in lab: lab[b] = n; st.append(b)
            n += 1
        # pieces of it that do not touch (two roadways, a square between): joined where they come nearest, the short gaps first
        if n > 1:
            K = list(G); L = np.array([lab[a] for a in K]); C = []
            for c in range(n):
                i = np.flatnonzero(L == c); j = np.flatnonzero(L != c); d = np.hypot(P[i][:, None, 0] - P[j][None, :, 0], P[i][:, None, 1] - P[j][None, :, 1])
                q = np.unravel_index(int(np.argmin(d)), d.shape); C.append((float(d[q]), K[i[q[0]]], K[j[q[1]]]))
            for l, a, b in sorted(C, key=lambda c: c[0]):
                if l < 400: G[a].append((b, l)); G[b].append((a, l))
        def far(a):
            D = {a: 0.}; H = [(0., a)]
            while H:
                c, x = heapq.heappop(H)
                if c > D[x]: continue
                for b, l in G[x]:
                    if c + l < D.get(b, 1e18): D[b] = c + l; heapq.heappush(H, (c + l, b))
            return D
        big = max(G, key=lambda a: len(G[a])); a = max((d, q) for q, d in far(big).items())[1]; Da = far(a); b = max((d, q) for q, d in Da.items())[1]; e = np.array(b) - a; de, dn = e @ EAST, e @ NORTH
        s.D = Da if (de < 0 if abs(de) > .42 * abs(dn) else dn < 0) else far(b); s.long = max(s.D.values()); s._segs(ways)
    def _segs(s, ways):
        A_, B_, SA, SB = [], [], [], []
        for w in ways:
            q = [tuple(p) for p in np.round(w['p'], 2)]
            for a, b in zip(q[:-1], q[1:]):
                if a in s.D and b in s.D and a != b: A_.append(a); B_.append(b); SA.append(s.D[a]); SB.append(s.D[b])
        s.a, s.b, s.sa, s.sb = (np.array(v, float) for v in (A_, B_, SA, SB)); s.k = {-1: ([], []), 1: ([], [])}
    def turn(s): s.sa, s.sb = s.long - s.sa, s.long - s.sb
    def at(s, p):
        p = np.asarray(p, float); d = s.b - s.a; t = np.clip(((p - s.a) * d).sum(1) / np.maximum((d * d).sum(1), 1e-9), 0, 1); q = s.a + d * t[:, None]; o = np.hypot(*(p - q).T); i = int(np.argmin(o)); up = 1 if s.sb[i] >= s.sa[i] else -1; c = (-d[i][1] * (p - q[i])[0] + d[i][0] * (p - q[i])[1]) * up; return float(s.sa[i] + (s.sb[i] - s.sa[i]) * t[i]), 1 if c >= 0 else -1, float(o[i])
    def knots(s, side): return s.k[side]
    def number(s, side, m): k = s.k[side]; return np.interp(m, k[0], k[1])
class Numbers:
    def __init__(N_, streets, others):
        """streets: the ways that are drawn; others: the alleys whose mouths and numbers are only read"""
        by = collections.defaultdict(list); [by[o['name']].append(o) for o in streets if o['name'] and not o['tunnel']]; N_.line = {n: Line(n, w) for n, w in by.items()}; no = {}
        for n in N_.line: no.setdefault(bare(n), []).append(n)
        N_.seen = collections.defaultdict(list)                                          # name → (metres, side, number, how far off)
        def say(names, p, v, reach):
            c = [(l.at(p), n) for n in names for l in [N_.line[n]]]
            if not c: return
            (m, sd, off), n = min(c, key=lambda q: q[0][2])
            if off < reach: N_.seen[n].append((m, sd, v))
        W, N, R = B.ways()
        for e in list(N.values()) + list(W.values()):
            t = e.get('tags', {}); h = NO.match(t.get('addr:housenumber', '')); st = t.get('addr:street')
            if not h or not st or re.match(r'^(ngách|hẻm)\b', st, re.I): continue
            k = no.get(bare(st), []) if not re.match(r'^ngõ\s+\d', st, re.I) else [st] if st in N_.line else []
            if not k: continue
            p = ll2f(e['lat'], e['lon']) if 'lat' in e else B.line(e).mean(0) if e.get('geometry') else None
            if p is not None: say(k, p, int(h.group(1)), 55)
        N_.mouths = []                                                                      # every alley that opens on a drawn street: (alley's name, street's name, the node, a point some metres into the alley)
        at = {}
        for o in streets:
            if o['kind'] != 'alley' and o['name']: [at.setdefault(i, o['name']) for i in o['nodes']]
        for o in others:
            if o['kind'] != 'alley' or not re.match(r'^(ngõ|ngách|hẻm)\b', o['name'], re.I): continue
            for i, q, r in ((o['nodes'][0], o['p'][0], o['p'][1:]), (o['nodes'][-1], o['p'][-1], o['p'][::-1][1:])):
                if i not in at: continue
                far = next((x for x in r if np.hypot(*(x - q)) > 6), r[-1]); N_.mouths.append((o['name'], at[i], q, far, o)); m = MOUTH.match(o['name'])
                if m: k = [n for n in no.get(bare(m.group(2)), []) if n == at[i] or bare(n) == bare(at[i])]; k and say(k, q + (far - q) * min(1, 6 / max(.1, np.hypot(*(far - q)))), int(m.group(1)), 40)
        N_.stats = collections.Counter()
        for n, l in N_.line.items():
            a = np.array(N_.seen.get(n, []), float).reshape(-1, 3)
            def fit(a, flip):
                """how many of the numbers a way round accounts for: (kept, side of the odd ones, kept rows a side)"""
                m = l.long - a[:, 0] if flip else a[:, 0]; sd = a[:, 1] * (-1 if flip else 1); odd = a[:, 2] % 2 > 0; o = -1 if (odd == (sd < 0)).sum() * 1.0 >= len(a) / 2 else 1; r = {}
                for q in (-1, 1): j = np.flatnonzero((sd == q) & (odd == (q == o))); j = j[rising(m[j], a[j, 2])] if len(j) else j; r[q] = (m[j], a[j, 2])
                return sum(len(v[0]) for v in r.values()), o, r
            f, g = fit(a, False), fit(a, True)
            if g[0] > f[0] + 1 or (len(a) and g[0] > f[0] and min(len(a), 4) == len(a)): l.turn(); f = g; N_.stats['turned'] += 1
            kept, odd, r = f; l.odd = odd; N_.stats['numbers read'] += len(a); N_.stats['kept'] += kept; N_.stats['streets with some'] += kept > 0
            sl = [np.diff(v)[np.diff(m) > 12] / np.diff(m)[np.diff(m) > 12] for m, v in r.values() if len(m) > 1]; sl = np.concatenate(sl) if sl else np.zeros(0); step = float(np.clip(np.median(sl), .12, .7)) if len(sl) > 1 else STEP
            for q in (-1, 1):
                m, v = r[q]; first = FIRST[-1 if q == odd else 1]; w = np.unique(v); m = np.array([np.median(m[v == x]) for x in w]); v = w                                  # (a house has one place, however often it is on the map)
                if not len(m): m, v = np.array([0., l.long]), np.array([first, first + l.long * step])
                else:      # from the first number that is known back to the street's beginning, and on from the last to its end
                    k = (v[0] - first) / max(m[0], 1.); a0 = first if .06 < k < .8 or m[0] < 6 else max(first, v[0] - m[0] * step); m, v = np.r_[min(0., m[0] - 1), m, max(l.long, m[-1]) + 1], np.r_[min(a0, v[0]), v, v[-1] + (l.long + 1 - m[-1]) * step]
                l.k[q] = (m, v)
    def of(N_, n): return N_.line.get(n)
if __name__ == '__main__':
    import sys, pickle, time; t0 = time.time(); D = pickle.load(open('../out/roads.pkl', 'rb')); N = Numbers(D['streets'] + D['alleys'], D['alleys'] + D['rest']); print(len(N.line), 'streets', dict(N.stats), len(N.mouths), 'mouths', round(time.time() - t0), 's')
    for n in sys.argv[1:] or ['Phố Vạn Bảo', 'Phố Kim Mã']:
        l = N.of(n); print(n, round(l.long), 'm; odd on the', 'left' if l.odd < 0 else 'right')
        for q in (-1, 1): print('  ', 'left ' if q < 0 else 'right', [(round(a), round(b)) for a, b in zip(*l.knots(q))])
        for p in ((22, -43), (25, 43), (25, 22), (32, 73), (24, 8)): print('  ', p, l.at(p), l.number(l.at(p)[1], l.at(p)[0])) if n == 'Phố Vạn Bảo' else None
