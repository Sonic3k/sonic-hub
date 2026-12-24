"""python3 fronts_by_day.py : ../fronts.txt (the houses along the streets round Hồ Gươm, read or measured off pictures of 2014, 2017 and 2018) → ../../../world/city/fronts.json, what each of
them wears in five stretches of days. engine/city/work.js puts them together of the kit's parts; a plot is known by the middle of its corners.

What rests on what: 2016-2018 and 2014-2015 on the pictures; 2010-2013 is the face of 2014 under other boards; before that no picture shows these streets house by house, so it is a guess by
one rule: houses only grow. Of the newer ones a quarter were not yet built up in 2005-2009 and a half not in 2000-2004: a storey or two with shutters or cages, often under tiles, in lime
yellow or grey. The boards of 2000-2004 are those painted by hand (../../city/make/boards.py: OLD). What a street sells follows its name and his memory of it; which shop stood where, nobody says."""
import sys, os, json, re, zlib, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../city/make')
import cv2; from unpack import read, files
CITY = HERE + '/../../../world/city'; UNTIL = ['2004-12-31', '2009-12-31', '2013-12-31', '2015-12-31', '']
SHUT = dict(days=[['2002-02-12', '2002-02-16'], ['2011-02-03', '2011-02-07']], of='GSCKPDE', **{'as': 'RQOR'})                     # (Tết: shops of these kinds have their shutters down, as these; bo-ho/days.js)
UP = dict(s='u_shut', r='u_arch', d='u_deco', b='u_balus', w='u_wood', W='u_wood', m='u_small', c='u_cage', K='u_cage', C='u_cage2', n='u_win', x='u_bare', t='u_tin', i='u_inox', I='u_iron', a='u_alu', f='u_french', F='i_french', e='u_tile', l='u_blue', g='u_glass', B='u_board', h='u_hotel', o='o_band', p='o_pier', N='b_net', R='b_frame')
TOP = dict(P='t_ped', T='t_tile', n='t_neo', p='t_parapet', b='t_balus', t='t_tin', r='t_rail', h='t_hip')
GROUND = dict(G='g_glass', S='g_shop', P='g_pho', C='g_cafe', R='g_roller', Q='g_roller2', O='g_folding', H='g_house', L='g_lattice', Z='g_sheet', K='g_silk', E='g_fete', D='g_herb', T='g_tin', J='g_planks', Y='g_hotel', V='i_french', M='i_win', A='o_lobby', B='b_foot', U='i_door', W='w_gate')
ROOF = dict(c='clay', f='flat', t='tin', b='bare'); NEW = set('aglieIhfopBN')                          # (what no house here had before it was built anew)
kit = json.load(open(CITY + '/kit.json'))['boards']; W = kit['wide']; sheet = cv2.imread(CITY + '/boards.webp')[:, :, ::-1]; Sh, Sw = sheet.shape[:2]
HUE = np.array([np.median(sheet[int(v0 * Sh):int(v1 * Sh), int(u0 * Sw):int(u1 * Sw)].reshape(-1, 3), 0) for u0, v1, u1, v0 in kit['cells']])     # (the ground of each board)
W.update({'goods': [28, 29, 30, 31, 32, 35, 41], 'bank': [36], 'x-shoes': [84], 'x-books': [91, 89], 'x-photo': [89, 88, 92], 'x-bags': [85, 86, 87], 'x-ice': [104]})
# what a trade stands behind
FOOT = {'pho': 'PPPSO', 'cafe': 'CCCG', 'ho-cafe': 'CCCG', 'hotel': 'YYH', 'silk': 'KKKG', 'quarter': 'KSGJ', 'ho-gift': 'KGSS', 'ho-art': 'GGK', 'glass': 'GGGS', 'goods': 'GGGS', 'bank': 'G', 'ho-hair': 'GGSS', 'ho-shoes': 'SGGS', 'ho-book': 'GSS', 'ho-tour': 'GGS', 'ho-spa': 'GHG', 'ho-mart': 'GGS', 'shop': 'SSSR', 'work': 'ROSR', 'herb': 'DDS', 'fete': 'EES', 'tin': 'TTR', 'state': 'GA', 'kiosk': 'SP',
        'xua-glass': 'SSOGLS', 'xua-silk': 'KKKJ', 'xua-quarter': 'KJSL', 'xua-pho': 'PPO', 'xua-cafe': 'CPS', 'xua-hotel': 'YH', 'xua-shop': 'SSO', 'x-shoes': 'SSOS', 'x-books': 'SSG', 'x-photo': 'SGS', 'x-bags': 'SOSG', 'x-ice': 'PC'}
# what a street sells: till 2004, till 2015, after
SELLS = {
    'Phố Cầu Gỗ': ('x-bags4 xua-glass3 xua-silk1 xua-shop1', 'ho-hair5 goods4 silk1 pho1', 'ho-hair3 goods4 ho-spa1 ho-mart1 ho-tour1 cafe1 pho1'), 'Phố Hàng Thùng': ('xua-shop2 work3 xua-pho2 xua-glass1', 'work2 shop2 pho3 goods1 ho-tour1 cafe1', 'pho3 hotel2 ho-tour1 ho-cafe2 goods2 ho-spa1'),
    'Phố Hàng Dầu': ('x-shoes5 xua-glass1', 'ho-shoes9 goods1', 'ho-shoes9 goods1 ho-mart1'), 'Phố Tràng Tiền': ('x-books4 xua-quarter3 xua-glass2', 'ho-book4 ho-art3 goods3 ho-gift1', 'goods4 bank1 ho-book2 ho-art2 ho-gift1'),
    'Phố Nguyễn Hữu Huân': ('work3 xua-cafe3 xua-shop3 xua-pho1', 'ho-cafe3 cafe3 work2 shop1 pho2', 'ho-cafe5 cafe2 pho2 ho-tour1 goods1'), 'Phố Lý Thái Tổ': ('xua-shop2 xua-cafe2 work2 xua-pho1', 'cafe3 pho2 goods2 state2 bank1', 'ho-cafe3 cafe2 goods2 pho2 bank2'),
    'Phố Hàng Gai': ('xua-silk5 xua-quarter2', 'silk6 ho-gift2 ho-art2 quarter1', 'silk6 ho-gift2 ho-art1 ho-tour1 ho-spa1'), 'Phố Hàng Trống': ('xua-quarter4 xua-silk2 x-bags2', 'silk3 ho-hair1 ho-gift2 quarter2 ho-art2 cafe1', 'silk3 ho-gift2 ho-art1 ho-cafe2 ho-hair1 ho-spa1'),
    'Phố Đinh Tiên Hoàng': ('x-photo4 x-ice1 xua-cafe1', 'goods4 cafe2 ho-gift2 ho-cafe1', 'goods3 ho-cafe3 ho-gift1 ho-mart1'), 'Phố Lê Thái Tổ': ('x-photo5 xua-cafe1', 'goods5 cafe2', 'goods4 ho-cafe3'), 'Phố Hàng Khay': ('xua-quarter4 x-photo1', 'ho-art3 quarter3 ho-gift2', 'ho-cafe3 ho-art2 ho-gift1 goods2'),
    'Phố Hồ Hoàn Kiếm': ('xua-pho2 xua-cafe2 xua-shop1', 'pho3 cafe3 goods1', 'pho3 ho-cafe3 ho-tour1'), 'Phố Lò Sũ': ('work2 xua-shop2 xua-hotel1', 'hotel2 ho-tour1 pho2 shop1 goods1', 'hotel3 ho-tour2 ho-cafe1 pho1'), 'Phố Hàng Bè': ('xua-shop3 xua-pho2 xua-glass1', 'herb3 pho3 hotel2 ho-tour1', 'pho2 hotel2 ho-tour2 ho-cafe1 herb1'),
    'Phố Đinh Liệt': ('xua-glass3 xua-silk2', 'silk3 goods3 pho1', 'silk2 goods2 ho-cafe1 pho1 ho-spa1'), 'Phố Hàng Đào': ('xua-glass3 xua-silk3', 'silk4 goods5', 'silk3 goods6'), 'Phố Lương Văn Can': ('fete2 xua-glass2', 'fete4 goods3 shop1', 'fete3 goods3 silk1'), 'Phố Trần Nguyên Hãn': ('xua-shop2 xua-cafe1 work1', 'goods3 cafe2 ho-tour1', 'goods2 ho-cafe2 hotel1'),
    'Phố Đinh Lễ': ('x-books5', 'ho-book7 goods1', 'ho-book6 ho-cafe2'), 'Phố Nguyễn Xí': ('x-books5', 'ho-book7 goods1', 'ho-book5 ho-cafe2'), 'Phố Báo Khánh': ('xua-cafe2 xua-pho1', 'cafe3 pho2 hotel1', 'ho-cafe3 pho1 hotel2'), 'Phố Nhà Thờ': ('xua-quarter3 xua-silk2', 'ho-gift3 silk2 cafe2 ho-art1', 'ho-cafe3 ho-gift3 silk2'),
}
OTHER = ('xua-shop2 xua-glass2 xua-quarter1 work1', 'goods3 shop2 pho1 cafe1', 'goods3 pho1 ho-cafe2 shop1')
TRADE = dict(glass=['goods', 'bank', 'ho-hair'], pho=['pho'], cafe=['ho-cafe', 'cafe'], hotel=['hotel'], silk=['silk'], quarter=['quarter', 'ho-gift', 'ho-art'])
PAL = {k: v.split() for k, v in dict(quarter='c9b27c c4a662 b9ab88 a9b295 c2b499 cdb574 b6a27a c3b8a2 a3aea2 c79d5a cfc8b6 d0bd8c', worn='c8ba94 b9ad92 cbb074 a9b49c b3a68c c6b89c bba380 c0b288 cfc7b4 c3bcab', lime='cdc6b6 c2bba9 d3cbb4 c9bd9c bfb6a0 cdb988 d2b468 cfae5e', fresh='e4d8b8 e8cf92 dcd8cc c6d6c4 e6c2a2 c3d1da ecd6a0 e6e2d4 e3ddd0 ddd2ba').items()}
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float); hx = lambda c: ''.join('%02x' % int(np.clip(round(v), 0, 255)) for v in c)
def pick(r, s): q = [(re.sub(r'\d+$', '', w), int(re.search(r'(\d+)$', w)[1])) for w in s.split()]; p = np.array([n for _, n in q], float); return q[r.choice(len(q), p=p / p.sum())][0]
def aged(r, c): q = rgb(c); g = q.mean(); return hx((q * .82 + g * .18) * r.uniform(.84, .95) * np.array([1., .985, .94]))
def nearest(c, trades, all_=True):
    """the board whose ground comes nearest that colour: one of the trades', or another's if theirs are far off"""
    c = rgb(c); T = [k for t in trades for k in W[t]]; O = [k for t in ('goods', 'bank', 'ho-hair', 'ho-gift', 'ho-mart', 'ho-tour', 'silk') for k in W[t]] if all_ else []; d = lambda k: np.linalg.norm(HUE[k] - c); a = min(T, key=d); b = min(O, key=d) if O else a; return b if d(b) + 75 < d(a) else a
def unread(r, n, street):
    """a face by the street's habit for a house of so many upper floors"""
    kind = r.choice(['quarter', 'old', 'new', 'shop', 'neo'], p=[.40, .20, .20, .12, .08]) if n < 5 else r.choice(['new', 'hotel', 'neo'], p=[.45, .4, .15]); P = dict(quarter='sssssrrrddbbcn', old='nnncccCCbbx', new='iiiiIIIaae', shop='llgaaae', neo='fffbI', hotel='h')[kind]; a, b = r.choice(list(P)), r.choice(list(P))
    top = r.choice(list(dict(quarter='PPPTTTpptb', old='ttttppr', new='pprrrtt', shop='ppptr', neo='nnbbr', hotel='rrb')[kind])); up = ''.join(a if i % 2 == 0 or r.random() < .6 else b for i in range(n)); return (up or '-', top if up else 'T', r.choice(PAL[{'quarter': 'quarter', 'old': 'worn'}.get(kind, 'fresh')]))
def younger(r, up, top, paint):
    """the house that stood there before the one of today"""
    n = 1 if r.random() < .55 else 2; P = 'ssssnnbccxmw'; a = r.choice(list(P)); return ''.join(r.choice(list(P)) if r.random() < .3 else a for _ in range(n)), r.choice(list('TTTTtpP')), r.choice(PAL['lime' if r.random() < .6 else 'worn'])
def parse(D):
    street = None
    for l in open(D):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l[0] == '@': street = l[1:]; continue
        q = [t.strip() for t in l.split('|')] + [''] * 4; yield street, tuple(float(v) for v in q[0].split()), q[1], q[2], dict(o.split('=') for o in q[3].split())
def main():
    sq = {}; [sq.update(read(f)) for f in files(CITY, (2780, -2010, 4400, -640))]; P = []
    for (i, j), t in sq.items():
        at_ = 0
        for k, h in enumerate(t['hp']):
            n = len(h); cx = cz = 0.
            for x, z in h: cx += (int(x) / 100) / n; cz += (int(z) / 100) / n                      # (added up as work.js does, so that the halves of a metre fall alike)
            q = np.asarray(h, float) / 100; ro = t['hr'][at_:at_ + n]; at_ += n; L_ = np.hypot(*(q - np.roll(q, -1, 0)).T); front = sum(max(1, round(l / 4.2)) for l, a in zip(L_, ro) if a == 2)          # (how many bays look on a street)
            P.append((cx + i * 200, cz + j * 200, int(t['hh'][k]) / 100, int(t['hk'][k]), q + [i * 200, j * 200], front))
    XY = np.array([p[:2] for p in P]); key = lambda a: ','.join(str(int(np.floor(v * 2 + .5))) for v in a); looks, no, plots, lost, used = [], {}, {}, [], []
    def look(*q): s = '/'.join(q); no.setdefault(s, len(no)); looks.append(s) if no[s] == len(looks) else None; return no[s]
    for street, (x, z), now, was, o in parse(HERE + '/../fronts.txt'):
        d = np.hypot(*(XY - (x, z)).T); k = int(d.argmin())
        if d[k] > 1.2 or key(XY[k]) in plots: lost.append((street, x, z)); continue
        cx, cz, H, kind, ring, bays = P[k]; r = np.random.default_rng(zlib.crc32(f'{cx:.1f},{cz:.1f}'.encode())); n0 = int(np.clip(round((H - 4.1) / 3.1), 0, 9)); w = now.split(); read_ = w[0] != '?'
        if not read_ and kind not in (0, 5, 7): continue                                          # (a temple, a school, a villa that was not read stays as the rules have it)
        if read_: up, top = (w[0].split('/') + [''])[:2]; paint = w[1]
        else:
            up, top, paint = unread(r, n0, street)
            if w[1] != '-' and rgb(w[1]).max() > 150: paint = w[1]
        up = up.replace('-', ''); F4 = (up, top, paint); q = was.split()
        if not q: F3 = (up, top, paint if r.random() < .6 else aged(r, paint))
        elif q[0] == '=': c = q[1]; F3 = (up, top, c if rgb(c).max() > 150 else aged(r, paint))
        else: F3 = (q[0].split('/')[0].replace('-', ''), q[0].split('/')[1], q[1])
        F2 = F3; u = r.random(); new = len(set(up) & NEW) > 0 and len(up) >= 2 and 'g' not in o; big = 'hhhh' in up; old = younger(r, *F3)
        F1 = old if new and u < (.45 if big else .24) else (F3[0].replace('N', 'n'), F3[1], F3[2] if r.random() < .5 else aged(r, F3[2]))
        F0 = old if new and u < (.8 if big else .5) else (F1[0].replace('B', 'n').replace('F', 'F'), F1[1], F1[2] if r.random() < .3 else aged(r, F1[2]))
        cage = lambda f, p: (''.join('c' if c in 'sbn' and r.random() < p else c for c in f[0]), f[1], f[2]); F1, F0 = cage(F1, .18), cage(F0, .22)
        skin = 'g' in o and len(up) >= 3 and set(up) == {'g'}                                      # (an office block all in glass: in 2000-2004 the block behind it had windows like any other of the state's, half of them till 2009)
        if skin: F0 = (r.choice(list('nsp')) * len(up), 'p', r.choice(PAL['lime'])); F1 = F0 if r.random() < .5 else F1
        face = lambda v: (v.split('/')[0], v.split('/')[1].split(',')[0], v.split(',')[1]); F0, F1 = (face(o['y04']) if 'y04' in o else F0), (face(o['y09']) if 'y09' in o else F1)          # (what is known of it)
        if up.startswith('NN'): F1, F0 = F2, F0                                                    # (a building site of 2018: the house before it all the while)
        S = SELLS.get(street, OTHER); tr = [None] * 5; tr[4] = pick(r, S[2]); tr[3] = tr[4] if r.random() < .5 and tr[4] in S[1] else pick(r, S[1]); tr[2] = tr[3] if r.random() < .7 else pick(r, S[1]); tr[1] = tr[2] if r.random() < .5 else pick(r, S[1]); tr[0] = pick(r, S[0])
        if 't' in o: tr[4] = r.choice(TRADE[o['t']]); tr[3] = tr[4] if r.random() < .7 else tr[3]; tr[2] = tr[3]
        L = []
        for e, f in enumerate((F0, F1, F2, F3, F4)):
            t = tr[e]; m = int(np.clip(bays, 1, 9)); T = [t]
            while len(T) < m: T += [pick(r, S[0 if e == 0 else 1 if e < 4 else 2])] * int(r.integers(1, 3)) if m > 2 and 'g' not in o else [t]    # (a long front is several shops)
            T = T[:m]; g = ''.join(r.choice(list(FOOT[q_])) for q_ in T); B = [int(r.choice(W[q_])) for q_ in T]; B = [B[i - 1] if i and T[i] == T[i - 1] and r.random() < .6 else b for i, b in enumerate(B)]
            if e == 4 and 'b' in o: B[:2] = [nearest(o['b'], TRADE.get(o.get('t'), [t]))] * min(2, m)
            if e == 3 and 'b14' in o: B[:2] = [nearest(o['b14'], [t])] * min(2, m)
            if e == 3 and 'b14' not in o and 'b' in o and r.random() < .6: B[:2] = [nearest(o['b'], [t])] * min(2, m)
            if f[0][:1] == 'R': g = [k_ for k_, v in GROUND.items() if v == 'b_foot'][0]
            elif 'g' in o and (e == 4 or o['g'] not in ('b_foot',)): c = [k_ for k_, v in GROUND.items() if v == o['g']][0]; g = 'M' if skin and f is F0 else c
            bg = str(nearest(o['B'], ['goods', 'bank', 'ho-mart', 'ho-tour'], False)) if 'B' in f[0] and 'B' in o and e >= 3 else str(int(r.choice(W['goods']))) if 'B' in f[0] else ''
            roof = 'b' if f[0][:1] in 'NR' and f[0] else 'c' if f[1] in ('T', 'P') or (f[1] == '' and not f[0]) else 't' if f[1] in ('t', 'h') and r.random() < .4 else 'f'; L.append(look(f[0], f[1], roof, f[2], g, '.'.join(map(str, B)), bg))
        plots[key(XY[k])] = L; used.append(k)
    U = np.zeros(len(P), bool); U[used] = True; near = 0                                             # (the houses that touch one of them: their walls may come to show)
    def gap(A, B):
        """how near two outlines come to each other"""
        a, b = B, np.roll(B, -1, 0) - B; best = 1e9
        for p in A: f = np.clip(((p - a) * b).sum(1) / np.maximum((b * b).sum(1), 1e-9), 0, 1); best = min(best, np.linalg.norm(a + b * f[:, None] - p, axis=1).min())
        return best
    for k in used:
        for m in np.nonzero((np.hypot(*(XY - XY[k]).T) < 45) & ~U)[0]:
            if P[m][3] in (0, 5, 7) and min(gap(P[m][4], P[k][4]), gap(P[k][4], P[m][4])) < .8: U[m] = True; plots[key(XY[m])] = 0; near += 1
    json.dump(dict(until=UNTIL, shut=SHUT, up=UP, top=TOP, ground=GROUND, roof=ROOF, looks=looks, plots=plots), open(CITY + '/fronts.json', 'w'), separators=(',', ':')); import gzip; b = open(CITY + '/fronts.json', 'rb').read(); print(len(used), 'houses,', near, 'beside them,', len(looks), 'looks,', len(b) // 1000, 'kB,', len(gzip.compress(b)) // 1000, 'packed; not found:', len(lost), lost[:6])
if __name__ == '__main__': main()
