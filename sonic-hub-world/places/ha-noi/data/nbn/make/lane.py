"""ngõ 294 Đội Cấn, from the street to the school's gate, in the school's own metres (school.here): the stretch from the bend west to the gate along x, z -0.5 its north side, 5.4 its south side; the stretch from the bend north to the street in a frame of its own (north()).
era 14: out of his pictures of 1/3/2014, sizes from them and from the street pictures of 2018; era 98: the same plots, lower and older (no picture is known: guessed)"""
from houses import *; import school
BX, BZ, TURN = 47.2, -.5, -5.7
def north(k): return k.at(BX, 0, BZ, ry=TURN)                                  # here: −z is the way to the street (0 the bend's corner, 36 the street), x 0 the west side, 4.5 the east side
def west(k, L0, L1): return k.at(0, 0, -L0, ry=90)                             # on the west side's fronts: x from L0 to L1 going away to the street, z out to the lane
def east(k, x, L1): return k.at(x, 0, -L1, ry=-90)                             # on the east side's: x from L1 back to L0
def nside(k, x0, z): return k.at(x0, 0, z)                                     # houses of the north side look south: x to the east
def sside(k, x1, z): return k.at(x1, 0, z, ry=180)                             # houses of the south side look north: x to the west
def sides(k, W, H, col='greywash#d2c9b8', D=10, z=0, roof=True, which='lr'):
    """what closes a house beside its front: two long walls, the back, the roof"""
    for x, sg, n in ((0, -1, 'l'), (W, 1, 'r')):
        if n in which: skin(k, [(x, 0, z), (x, 0, -D), (x, H, -D), (x, H, z)], None, (x + sg * 9, 3, -3), col, 6)
    skin(k, [(0, 0, -D), (W, 0, -D), (W, H, -D), (0, H, -D)], None, (0, 3, -D - 9), col, 3)
    if roof: k.quad((0, H, z), (W, H, z), (W, H, -D), (0, H, -D), 'concrete#a8a49a', lm=3)
def boards(SG):
    Y, R, B, T_ = '#f3c83a', '#c4262c', '#24407e', '#1f7f78'
    SG.add('gate', 3.15, .74, [('t', 'TRƯỜNG TIỂU HỌC', 'black', Y, .62, .21, .17), ('t', 'NGUYỄN BÁ NGỌC', 'black', Y, .60, .55, .34, 'c', .78), ('t', 'SỐ 18 NGÕ 294 ĐỘI CẤN', 'sans', Y, .16, .87, .11, 'c', .28), ('e', .10, .38, .17, .17, Y), ('e', .10, .38, .13, .13, '#1f6f63'), ('p', [(.083, .44), (.10, .28), (.117, .44)], Y)], bg='#1f6f63', px=210)
    pl = lambda t, w, u=None: [('f', .05, .03, '#d8dfe8'), ('t', t, 'sans', '#eef2f6', .5, .36 if u else .5, .34 if u else .56)] + ([('t', u, 'sans', '#eef2f6', .5, .74, .20)] if u else [])
    SG.add('n18', .20, .14, pl('18', 0), bg='#1d3f86', px=300); SG.add('n10', .22, .16, pl('10', 0), bg='#33455c', px=300); SG.add('n8', .22, .16, pl('8', 0), bg='#33455c', px=300); SG.add('n4', .22, .16, pl('4', 0), bg='#2a4a80', px=300); SG.add('n296', .28, .19, pl('296', 0), bg='#1d3f86', px=300)
    SG.add('ngach', .44, .24, pl('NGÁCH 294/8', 0, 'PHỐ ĐỘI CẤN'), bg='#1d2f66', px=300); SG.add('ngo', .46, .28, pl('NGÕ 294', 0, 'PHỐ ĐỘI CẤN'), bg='#1d3f86', px=300)
    SG.add('noiquy', .66, 1.02, [('t', 'NỘI QUY', 'sans', '#e6efe9', .5, .10, .055), ('t', 'TRƯỜNG TIỂU HỌC NGUYỄN BÁ NGỌC', 'sans', '#e6efe9', .5, .18, .030, 'c', .84), ('rows', .10, .27, .92, .90, 12, '#cfe0d8', 4)], bg='#24584e', px=170)
    SG.add('tb1', 1.05, 1.05, [('t', 'KẾ HOẠCH TUẦN', 'sans', '#c0504a', .5, .10, .06), ('rows', .08, .20, .92, .9, 11, '#a9a39a', 6)], bg='#efece4', px=110); SG.add('tb2', 1.05, 1.05, [('t', 'GƯƠNG NGƯỜI TỐT', 'sans', '#c0504a', .5, .09, .055), ('t', 'VIỆC TỐT', 'sans', '#c0504a', .5, .17, .055), ('r', .10, .27, .34, .50, '#b9b2a4'), ('r', .10, .58, .34, .81, '#b9b2a4'), ('rows', .40, .27, .92, .9, 9, '#a9a39a', 8)], bg='#efece4', px=110)
    SG.add('nau', .78, 1.05, [('f', .03, .012, '#e6cfa8'), ('t', 'THÔNG BÁO', 'sans', '#f2e6cc', .5, .13, .075), ('rows', .12, .25, .88, .88, 8, '#e2cba4', 12)], bg='#8e3a22', px=150)
    SG.add('gdtx', 2.5, .92, [('f', .02, .012, '#e6f0ee'), ('t', 'SỞ GD&ĐT HÀ NỘI', 'sans', '#eef4f2', .16, .14, .085), ('t', 'TRUNG TÂM GDTX BA ĐÌNH', 'sans', '#ffffff', .5, .40, .22, 'c', .92), ('p', [(.33, .66), (.37, .55), (.37, .60), (.63, .60), (.63, .73), (.37, .73), (.37, .78)], '#f4f2ec'), ('t', '10M RẼ TRÁI', 'sans', R, .505, .665, .10), ('t', 'ĐC: SỐ 1, NGÕ 294 ĐỘI CẤN', 'sans', '#eef4f2', .24, .88, .075)], bg=T_, px=190)
    SG.add('gdtxgate', 3.4, .78, [('t', 'SỞ GIÁO DỤC VÀ ĐÀO TẠO HÀ NỘI', 'sans', '#6a7a9a', .5, .16, .10), ('t', 'TRUNG TÂM GIÁO DỤC THƯỜNG XUYÊN BA ĐÌNH', 'sans', '#d23a3a', .5, .52, .24, 'c', .95), ('t', 'SỐ 1 NGÕ 294 PHỐ ĐỘI CẤN - Q. BA ĐÌNH', 'sans', '#6a7a9a', .5, .86, .10)], bg='#f0f0ea', px=120)
    SG.add('hoi', 6.2, .98, [('f', .02, .012, '#e8d8a0'), ('t', 'KÍNH CHÀO QUÝ KHÁCH VỀ DỰ', 'serif', Y, .5, .27, .24, 'c', .7), ('t', 'LỄ HỘI TRUYỀN THỐNG ĐÌNH LÀNG KIM MÃ THƯỢNG', 'serif', Y, .5, .71, .27, 'c', .95)], bg='#d2202a', px=150)
    SG.add('dinh', .74, .60, [('f', .03, .02, '#c9a24a'), ('t', 'DI TÍCH LỊCH SỬ VĂN HOÁ', 'sans', '#d8b45a', .5, .30, .07), ('t', 'ĐÌNH KIM MÃ THƯỢNG', 'sans', '#e2bd62', .5, .47, .125, 'c', .86), ('t', 'ĐÃ XẾP HẠNG', 'sans', '#d8b45a', .5, .64, .08), ('t', 'NGÀY 28 THÁNG 1 NĂM 2011', 'sans', '#d8b45a', .5, .79, .06)], bg='#1c1a18', px=260)
    SG.add('photo1', 1.9, .95, [('t', 'IN', 'black', '#2a3a86', .10, .26, .24), ('t', 'PHOTO COPY', 'black', R, .60, .24, .26), ('t', 'MÀU', 'black', '#2a3a86', .14, .60, .24), ('t', 'ĐÓNG XÉN SỔ SÁCH, SCAN ẢNH', 'sans', '#3a3a34', .60, .50, .075), ('t', 'ĐÓNG GÁY XOẮN, ÉP PLASTIC', 'sans', '#3a3a34', .60, .62, .075), ('t', 'A0 - A4', 'black', R, .76, .80, .17), ('r', 0, .93, 1, 1, '#2a4a9a')], bg='#e6d46a', px=150)
    SG.add('photo2', .48, 1.85, [('r', 0, 0, 1, .055, '#2a4a9a'), ('t', 'PHOTO', 'anton', R, .5, .13, .060), ('t', 'COPY', 'anton', R, .5, .22, .060), ('t', 'IN MÀU', 'anton', '#2a3a86', .5, .34, .060), ('t', 'ĐÓNG XÉN', 'anton', '#6a9a3a', .5, .46, .050), ('t', 'SỔ SÁCH', 'anton', '#6a9a3a', .5, .56, .050), ('t', 'ĐÓNG GÁY XOẮN', 'sans', '#2a3a86', .5, .70, .032), ('t', 'ÉP PLASTIC', 'sans', '#2a3a86', .5, .80, .034), ('r', 0, .92, 1, 1, '#2a4a9a')], bg='#ecdc78', px=170)
    SG.add('xoi', .60, .86, [('t', 'Hoà Béo', 'ital', '#3a7ac0', .5, .13, .09), ('t', 'XÔI NÓNG', 'sans', R, .5, .37, .115), ('t', 'BÁNH MỲ', 'sans', R, .5, .59, .115), ('t', 'PATE', 'sans', R, .5, .81, .115)], bg='#f0eeea', px=170)
    SG.add('xoi2', .44, .74, [('e', .5, .09, .22, .06, '#3a4a8a'), ('t', 'HOÀ BÉO', 'sans', '#f0eeea', .5, .09, .05), ('t', 'XÔI', 'anton', R, .5, .28, .10), ('t', 'GIÒ CHẢ', 'sans', R, .5, .45, .08), ('t', 'TRỨNG THỊT', 'sans', '#2f8a4a', .5, .60, .07), ('t', 'GÀ XÀO', 'sans', '#2a3a86', .5, .74, .08), ('t', 'BÁNH MỲ PATÊ', 'sans', R, .5, .90, .065)], bg='#efede6', px=190)
    SG.add('truyen', 2.7, .34, [('t', 'CHO THUÊ TRUYỆN', 'serif', '#e2b93a', .5, .5, .50)], bg='#4a4036', px=130); SG.add('cafe', .72, .60, [('f', .04, .03, '#e8e0d8'), ('t', 'Cafe', 'mont', '#f0e8e0', .36, .30, .26), ('t', 'Ngọc', 'mont', '#f0e8e0', .55, .72, .26), ('e', .78, .32, .11, .06, '#f0e8e0'), ('t', 'Wifi', 'sans', '#e8c23a', .80, .52, .11)], bg='#7a2a32', px=200)
    SG.add('sua', 3.0, .55, [('t', 'NƯỚC MÍA SIÊU SẠCH - SỮA NGÔ - SỮA CHUA THẠCH', 'black', '#eaf4e4', .5, .60, .26, 'c', .94)], bg='#3f9a55', px=140); SG.add('menu', 1.25, .95, [('r', 0, 0, 1, .34, '#3f9a55'), ('t', 'ĐỒ UỐNG - ĐỒ ĂN NHANH', 'mont', '#f4f8f0', .5, .17, .11), ('rows', .06, .42, .48, .92, 7, '#8a5a4a', 3), ('rows', .54, .42, .94, .92, 7, '#5a7a5a', 5)], bg='#eef0e6', px=130)
    SG.add('vanxuan', .9, .62, [('t', 'VẠN XUÂN', 'black', Y, .5, .36, .26), ('t', 'DỊCH VỤ BẢO VỆ', 'sans', '#f4eee0', .5, .72, .12)], bg='#c2262c', px=140); SG.add('kem', .42, .62, [('t', 'Kem', 'ital', '#2a3a86', .5, .14, .13), ('rows', .1, .28, .9, .92, 7, '#4a5a8a', 9)], bg='#eeeade', px=170)
    SG.add('nuoc', .42, .72, [('r', 0, 0, 1, .55, '#4aa0d8'), ('t', 'KEM', 'black', '#f4f8fa', .5, .16, .15), ('t', 'SỮA CHUA', 'black', '#d23a3a', .5, .38, .13), ('r', .1, .60, .9, .74, '#c23a2a'), ('rows', .1, .80, .9, .95, 2, '#8a3a2a', 3)], bg='#e8e4d4', px=150); SG.add('hd98', 2.4, .5, [('t', 'TẠP HOÁ', 'serif', '#f0e8c8', .5, .5, .55)], bg='#7a2a24', px=100); SG.add('gate98', 3.1, .62, [('t', 'TRƯỜNG TIỂU HỌC', 'serif', '#b3202a', .5, .26, .24), ('t', 'NGUYỄN BÁ NGỌC', 'serif', '#b3202a', .5, .68, .38)], bg='#eee6cc', px=150)
    boards2(SG)
def boards2(SG):
    SG.add('tonghop', 5.2, .95, [('t', 'CÔNG TY CỔ PHẦN TỔNG HỢP', 'black', '#1d3f86', .54, .40, .30, 'c', .84), ('t', 'NHÀ PHÂN PHỐI CHÍNH THỨC', 'sans', '#2a4f96', .54, .78, .15), ('e', .07, .45, .045, .26, '#2a5fa8')], bg='#a9cfe4', px=130)
    SG.add('tpl', 6.2, 1.0, [('t', 'VĂN PHÒNG THỪA PHÁT LẠI', 'black', '#f3c83a', .52, .38, .36, 'c', .9), ('r', 0, .80, 1, 1, '#24407e')], bg='#c4262c', px=120)
LIDS = (5.4, 13.2, 25.1, 31.0)
def ground14(k, era):
    """the lane's floor: grey cement laid in slabs, drains with lids, wet in places"""
    m = 'asphalt#c8c4bd' if era == '14' else 'oldcement#b9ae9c'; A = [(26.4, -.5), (29.3, -.5), (29.4, -1.8), (37.8, -1.8), (37.9, -1.1), (42.7, -1.1), (42.8, -.6), (47.6, -.6), (47.6, -1.2), (54.2, -.4), (62, 1.6), (62, 4.6), (50.8, 4.9), (50.8, 12), (47.8, 12), (47.4, 5.6), (26.4, 5.6)]; flat(k, A, .0, m, lm=10)
    with north(k):
        flat(k, [(-.3, 0), (5.2, .9), (4.75, -19.7), (18.0, -19.7), (18.0, -21.75), (4.75, -21.75), (4.75, -36.6), (-.3, -36.6)], .003, m, lm=10, holes=[[(1.62, -L - .28), (2.18, -L - .28), (2.18, -L + .28), (1.62, -L + .28)] for L in LIDS])                 # (no ground under a lid: it would be black, and show round it)
        for L in np.arange(3., 36., 3.2): k.box(.02, .004, -L - .012, 4.6, .006, -L + .012, 'mt#5e5a52', lm=0)
        # the open ground before the two houses that stand back from the street, east of the lane's mouth
        F = [(4.75, -31.9), (17.7, -31.9), (16.85, -34.8), (10.95, -36.55), (4.75, -36.6)]; flat(k, F, .13, 'hexpave' if era == '14' else 'pave#b9b0a0', lm=9); skin(k, [(4.75, 0, -31.9), (4.75, .13, -31.9), (4.75, .13, -36.6), (4.75, 0, -36.6)], None, (0, .1, -34), 'concrete#b4ada0', 6)
        for L in LIDS: k.box(1.6, .001, -L - .3, 2.2, .010, -L + .3, 'concrete#8e8a80', lm=0)
    for x in np.arange(29., 47., 3.1): k.box(x - .012, .001, -.4, x + .012, .004, 5.4, 'mt#5e5a52', lm=0)
    for x in (30.5, 38.2, 44.6): k.box(x - .3, .001, 2.6, x + .3, .008, 3.2, 'concrete#8e8a80', lm=0)
def gate(k, SG, era):
    """the school's gate: two square posts, the board over them, the leaf pushed back against the notices"""
    x = 26.5; y_ = 'ochrewall#ffe9b0' if era == '14' else 'stucco#e9dcb8'
    for z0, z1, h in ((4.12, 4.62, 2.16), (1.24, 1.76, 2.14)): k.box(x - .26, 0, z0, x + .26, h, z1, y_, lm=22, skip='y'); k.box(x - .28, h, z0 - .02, x + .28, h + .05, z1 + .02, 'mt#8a7a5a', lm=6)
    for z in (4.37, 1.5): k.box(x - .03, 2.18, z - .03, x + .03, 3.3, z + .03, 'mt#4a3a30', lm=0)
    with k.at(x + .10, 2.60, 4.62, ry=90): SG.put(k, 'gate' if era == '14' else 'gate98', .0, 0, 0, w=3.30, h=.76, lm=26, thick=.05, side='mt#4a5a54')
    with k.at(x + .27, 1.60, 1.60, ry=90): SG.put(k, 'n18', 0, 0, 0, lm=0, thick=.005)
    k.box(x + .262, 1.02, 1.36, x + .272, 1.42, 1.62, 'gl#23211f', lm=0)
    if era == '14':
        with k.at(x + .27, 1.72, 4.60, ry=90): SG.put(k, 'ngach', 0, 0, 0, lm=0, thick=.005)
        with k.at(x + .27, .70, 4.58, ry=90): SG.put(k, 'nuoc', 0, 0, 0, lm=0, thick=.005)
    g = 'mt#24483e' if era == '14' else 'mt#3a6a58'                               # the leaf, open against the notices
    with k.at(x - .10, 0, 1.78, ry=172): 
        k.box(0, .10, -.02, 1.02, 1.80, .02, g, lm=14, skip=''); SG.put(k, 'noiquy', 1.02 - .84, .74, -.022, lm=0, thick=0) if 0 else None
        with k.at(1.02, 0, 0, ry=180): SG.put(k, 'noiquy', .18, .74, .022, lm=12, thick=0); [k.box(a, b, .02, c, d, .034, g, lm=0) for a, b, c, d in ((0, .10, 1.02, .16), (0, 1.74, 1.02, 1.80), (0, .10, .06, 1.80), (.96, .10, 1.02, 1.80), (.06, .62, .96, .67))]
        for i in range(9): t = np.linspace(0, 1, 6); k.tube([(.08 + i * .108, 1.80 + 1.05 * q, .55 * q * q) for q in t], .009, g, n=4, caps=False)
        for q in (.25, .62): k.box(.04, 1.80 + 1.05 * q, .55 * q * q - .01, .98, 1.83 + 1.05 * q, .55 * q * q + .01, g, lm=0)
    with k.at(x - .02, 0, 4.10, ry=196): k.box(0, .10, -.02, 1.02, 1.80, .02, g, lm=12); [k.box(a, b, .02, c, d, .034, g, lm=0) for a, b, c, d in ((0, .10, 1.02, .16), (0, 1.74, 1.02, 1.80), (0, .10, .06, 1.80), (.96, .10, 1.02, 1.80), (0, .98, 1.02, 1.04))]
    w = 'stucco#e0b863' if era == '14' else 'stucco#ddd6c2'
    k.box(19.3, 0, 1.70, 25.2, 2.25, 1.86, w, lm=10, skip='y'); k.box(19.2, 2.25, 1.62, 25.3, 2.33, 1.94, 'mt#d8c9a2', lm=6); k.box(26.3, 0, 4.62, 26.7, 2.0, 7.7, w, lm=8, skip='y')
    if era == '14':
        for i, s in enumerate(('tb1', 'tb2', 'tb1', 'tb2')):
            with k.at(20.3 + i * 1.16, .78, 1.875): SG.put(k, s, 0, 0, .02, lm=14, thick=.02); frame(k, -.04, -.04, 1.09, 1.09, .05, .05, 'pl#d8d8d2', d=.05)
        slope(k, [(20.0, 1.98, 2.75), (25.2, 1.98, 2.75), (25.2, 2.22, 1.86), (20.0, 2.22, 1.86)], 'tin#9a5a4a', 10); [k.tube([(x_, 1.45, 1.87), (x_, 1.96, 2.6)], .025, 'mt#6a4a38', n=4) for x_ in (20.2, 22.6, 25.0)]
        for i in range(26): xx = 19.5 + i * .22; k.tube([(xx + .1 * np.sin(a + i), 2.45 + .28 * np.sin(a), 1.78 + .28 * np.cos(a)) for a in np.linspace(0, 6.283, 9)], .005, 'mt#5a4a40', n=3, caps=False)      # wire in coils over the wall
        with k.at(18.55, 0, 2.55, ry=74): SG.put(k, 'nau', -.39, .28, 0, lm=16, thick=.03, side='mt#6a2a1a'); [k.box(q - .02, 0, -.05, q + .02, 1.36, -.02, 'mt#6a2a1a', lm=0) for q in (-.37, .37)]
        # the drum under its own little roof, tied to the đình's post; a glass case below it
        with k.at(17.4, 0, 5.2, ry=62): slope(k, [(-1.1, 2.0, 1.1), (1.1, 2.0, 1.1), (1.1, 2.75, -.6), (-1.1, 2.75, -.6)], 'tin#8a7a6c', 10); [k.box(q - .04, 0, .85, q + .04, 2.1, .93, 'mt#7a5a40', lm=0) for q in (-1., 1.)]; [k.box(q - .04, 0, -.6, q + .04, 2.7, -.52, 'mt#7a5a40', lm=0) for q in (-1., 1.)]; drum(k, 0, 1.45, .1, .46); k.box(-.5, .55, -.35, .5, .98, .35, 'gl#cfdadc', lm=8); k.box(-.52, .0, -.37, .52, .55, .37, 'pl#dcdcd6', lm=8); k.box(-.52, .98, -.37, .52, 1.02, .37, 'pl#e8e8e4', lm=4)
        g_ = np.random.default_rng(3); tree(k, 22.0, -.9, 0, 3.3, .95, 190, 'long', .62, seed=5, trunk=.05, bare=.28); k.lathe if 0 else None                                          # the small tree in the passage beside the gate
        with k.at(26.2, 0, 1.0): bucket(k)
    else:
        with k.at(17.4, 0, 5.2, ry=62): slope(k, [(-1.1, 2.0, 1.1), (1.1, 2.0, 1.1), (1.1, 2.75, -.6), (-1.1, 2.75, -.6)], 'clay#b08a7a', 10); [k.box(q - .04, 0, .85, q + .04, 2.1, .93, 'mt#7a5a40', lm=0) for q in (-1., 1.)]; [k.box(q - .04, 0, -.6, q + .04, 2.7, -.52, 'mt#7a5a40', lm=0) for q in (-1., 1.)]; drum(k, 0, 1.35, .1, .46)
def drum(k, x, y, z, r):
    """the school's drum hanging on its side, its skin to the front"""
    with k.at(x, y, z, rx=90): k.lathe([(r * .86, -.36), (r, -.18), (r * 1.04, 0), (r, .18), (r * .86, .36)], 'mt#7a3a24', 24); k.disc(r * .86, .361, 'mt#d8b98a', 24); k.disc(r * .86, -.361, 'mt#d8b98a', 24, up=False); [k.lathe([(r * .885, q - .02), (r * .90, q), (r * .885, q + .02)], 'mt#3a2018', 24) for q in (.33, -.33)]
    for s in (-1, 1): k.cyl((x + s * r * .5, y + r * .86, z), (x + s * r * .4, y + r * 1.6, z), .008, 'mt#5a4a3a', n=4)
def bucket(k): k.lathe([(1e-3, 0), (.14, 0), (.17, .32), (.175, .33), (.16, .32), (.13, .04), (1e-3, .04)], 'pl#e4e2da', 14); k.box(-.12, .28, -.10, .12, .38, .10, 'cl#d8d8d8', r=.04, lm=0)
def snacks(k, x0, x1, y0, y1, z, seed, n=46): snackwall(k, x0, x1, y0, y1, z, np.random.default_rng(seed), max(1, int((x1 - x0) / .45)))
def table_goods(k, w, seed):
    g = np.random.default_rng(seed); table(k, w, .55, .72, 'mt#6a4a34', 'mt#5a3e2c')
    for i, (a, b) in enumerate(((-.42, -.16), (-.14, .14), (.16, .42))):
        x0, x1 = a * w, b * w; o = g.random(2); k.box(x0, .72, -.22, x1, .80, .20, 'pl#d8d2c4', lm=0, skip='y'); k.quad((x0, .84, .20), (x1, .84, .20), (x1, .90, -.22), (x0, .90, -.22), 'packs', [[o[0], o[1]], [o[0] + .3, o[1]], [o[0] + .3, o[1] + .35], [o[0], o[1] + .35]], lm=0); k.quad((x0, .74, .205), (x1, .74, .205), (x1, .88, .205), (x0, .88, .205), 'packs', [[o[1], o[0]], [o[1] + .3, o[0]], [o[1] + .3, o[0] + .12], [o[1], o[0] + .12]], lm=0)
def north_row14(k, SG):
    """the north side, from the gate east: white house, green door, no. 10, no. 8, salmon house, cream wall and green lattice"""
    # white, a blue folding grille under a flat canopy
    with nside(k, 22.6, -.45): tube(k, 4.0, 11, 4, '#e4e3dd', '#f0efe9', 'xep', 3.3, 3.2, [dict(k='balc', rail='bars', rm='mt#5a6a64', out=1.0), dict(k='net', nc='#a8c4b0', out=.95), dict(k='win')], seed=2, gq=dict(x0=.35, x1=3.1, y1=2.45)); k.box(.1, 2.95, 0, 3.9, 3.08, 1.05, 'stucco#dedcd4', lm=10); k.quad((.35, 2.5, -.09), (3.1, 2.5, -.09), (3.1, 2.9, -.09), (.35, 2.9, -.09), 'gl#26302e', lm=0) if 0 else None
    # green steel door between red granite, an arched light over it
    with nside(k, 26.6, -.35):
        k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 2.8, 3.6, 'stucco#dcd3be', [(.32, 0, 2.5, 3.2)], lm=12); r = 'mt#a5454b'; [k.box(*q, r, lm=10) for q in ((.12, 0, -.05, .36, 2.75, .06), (2.46, 0, -.05, 2.70, 2.75, .06), (.12, 2.55, -.05, 2.70, 2.78, .07))]; k.quad((.36, 0, -.16), (2.46, 0, -.16), (2.46, 2.55, -.16), (.36, 2.55, -.16), 'mt#0f1614', lm=0)
        for i in range(4):
            with k.at(.37 + i * .523, .06, -.08): k.box(0, 0, -.02, .515, 2.46, .02, 'mt#1f4f48', lm=16); [k.box(.07 + j * .045, .12 + q, .02, .085 + j * .045, 1.08 + q, .034, 'mt#2c6a60', lm=0) for j in range(9) for q in (0, 1.24)]; [ell(k, (.26, y, .045), (.13, .07, .015), 'me#8a9a94', 8, 5) for y in (.30, 1.75)]; k.box(.0, 1.10, .02, .515, 1.22, .035, 'mt#16302c', lm=0)
        a = np.linspace(0, np.pi, 13); P = [(1.41 + .95 * np.cos(t), 2.80 + .42 * np.sin(t), -.10) for t in a]; skin(k, P, None, (1.4, 3, 9), 'gl#1c2624', 6); k.tube([(1.41 + 1.0 * np.cos(t), 2.80 + .46 * np.sin(t), .02) for t in a], .06, 'stucco#e8e0cc', n=5)
        for i, sp in enumerate((dict(k='balc', out=1.15, rail='bars', rm='mt#6a6a66', slab='stucco#d8d0bc', pots=1), dict(k='win'), dict(k='win'))): floor_(k, 2.8, 3.6 + i * 3.2, 3.2, sp, np.random.default_rng(5 + i), 'stucco#dcd3be', 'stucco#e8e0cc')
        k.box(0, 13.2, -10, 2.8, 14.0, 0, 'stucco#cfc6b2', lm=4, skip='y'); sides(k, 2.8, 13.2, 'stucco#d5ccb8')
    # no. 10: a white frame, a canopy like a wave, a shop of sweets up a step
    with nside(k, 29.4, -1.05):
        w = 'stucco#e3e0d6'; k.panel((0, .35, 0), (1, 0, 0), (0, 1, 0), 2.7, 3.35, w, [(.42, 0, 2.02, 2.25)], lm=14); k.box(0, 0, 0, 2.7, .35, .55, 'whitetile#cfd2cc', skip='yz', lm=12); k.box(-.02, .35, 0, .22, 3.0, .12, w, lm=10); k.box(2.25, .35, 0, 2.72, 3.0, .10, w, lm=10)
        P = [(0, 2.98), (0, 3.18), (.95, 3.18), (1.05, 3.36), (1.22, 3.42), (1.39, 3.36), (1.47, 3.20), (1.7, 3.24), (2.7, 3.66), (2.7, 2.98)]; T = [(x, y, 1.0) for x, y in P]; skin(k, [(0, 2.98, 1.), (2.7, 2.98, 1.), (2.7, 3.1, 1.), (0, 3.1, 1.)], None, (1, 3, 99), w, 14); [skin(k, [(a[0], 3.1, 1.), (b[0], 3.1, 1.), (b[0], b[1], 1.), (a[0], a[1], 1.)], None, (1, 3, 99), w, 12) for a, b in zip(P[1:-2], P[2:-1])]; k.quad((0, 2.98, 0), (2.7, 2.98, 0), (2.7, 2.98, 1.), (0, 2.98, 1.), 'stucco#d8d4c8', lm=10); skin(k, [(2.7, 2.98, 0), (2.7, 2.98, 1.), (2.7, 3.66, 1.), (2.7, 3.66, 0)], None, (99, 3, 0), 'concrete#a89e90', 8); skin(k, [(0, 2.98, 0), (0, 2.98, 1.), (0, 3.18, 1.), (0, 3.18, 0)], None, (-99, 3, 0), w, 8)
        with k.at(0, .19, -.12): inside(k, .42, 2.02, 2.42, 3.2, np.random.default_rng(4), 'stucco#c9dfae', 'whitetile#c9c4b6', 'goods')
        for q, an in ((.47, 74), (1.97, 104)):
            with k.at(q, .37, -.16, ry=an): leaf(k, .74, 2.18, 'mt#3f2018', panels=3, glass=1, gmat='gl#24382e', lm=10)
        snacks(k, .62, 1.35, 1.25, 2.2, .02, 8, 40); snacks(k, .55, 1.8, .62, .95, .05, 9, 26); k.box(.5, .58, -.02, 1.9, .62, .24, 'mt#5a3a28', lm=0)
        with k.at(2.42, 1.95, .105): SG.put(k, 'n10', -.02, 0, 0, lm=0, thick=.006)
        with k.at(2.5, 0, .95, rz=9, rx=-14): k.box(-.02, .0, -.02, .32, 2.02, .02, 'mt#6c6257', lm=12); k.box(-.06, 1.72, -.05, .38, 1.76, .16, 'mt#6c6257', lm=0)                                     # the long board that leans there
        with k.at(2.8, 0, .9): k.box(-.02, 0, -.10, .20, .30, .10, 'cl#e2622a', r=.05, lm=0)
        for i, sp in enumerate((dict(k='balc', out=1.0, rail='solid', x0=.0, x1=2.7), dict(k='win'))): floor_(k, 2.7, 3.7 + i * 3.2, 3.2, sp, np.random.default_rng(9 + i), w, 'stucco#ece8dc')
        k.box(0, 10.1, -10, 2.7, 10.9, 0, 'greywash#d8d0c0', lm=4, skip='y'); sides(k, 2.7, 10.1); k.quad((0, 3.12, .98), (2.7, 3.12, .98), (2.7, 3.12, 0), (0, 3.12, 0), 'concrete#a89e90', lm=6); [skin(k, [(b[0], 3.1, .94), (a[0], 3.1, .94), (a[0], a[1], .94), (b[0], b[1], .94)], None, (1, 3, -99), 'concrete#b8ae9e', 6) for a, b in zip(P[1:-2], P[2:-1])]
    # no. 8: a wide opening, a light of bars with cut corners
    with nside(k, 32.1, -1.65):
        w = 'stucco#d5d1c6'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 2.8, 3.55, w, [(.25, .0, 2.45, 2.45), (.35, 2.58, 2.35, 3.05)], lm=14); k.quad((.35, 2.58, -.10), (2.35, 2.58, -.10), (2.35, 3.05, -.10), (.35, 3.05, -.10), 'gl#3a4a40', lm=8); [skin(k, [(a, 3.05, .004), (a + s * .32, 3.05, .004), (a, 2.80, .004)], None, (1, 3, 9), w, 0) for a, s in ((.35, 1), (2.35, -1))]; [k.box(.35, y, -.09, 2.35, y + .018, -.05, 'mt#5a3a2c', lm=0) for y in (2.68, 2.78, 2.88, 2.97)]
        k.box(0, 0, 0, 2.8, .16, .45, 'concrete#a29a8e', skip='yz', lm=10)
        with k.at(0, 0, -.1): inside(k, .25, 2.45, 2.45, 3.6, np.random.default_rng(6), 'stucco#cfe2d2', 'whitetile#b8b8b0', 'none')
        for x in (.25, 2.21): [k.box(x + j * .05, .16, -.08, x + j * .05 + .03, 2.42, .04, 'mt#6a2a28', lm=0) for j in range(5)]
        with k.at(1.35, .16, -.55): table_goods(k, 1.5, 3)
        with k.at(.75, .16, -2.0, ry=8): k.box(-.5, 0, -.35, .5, .85, .35, 'pl#e8eaea', lm=8); k.box(-.52, .85, -.4, .52, .90, .3, 'pl#dfe4e6', lm=0, r=.01)
        goods(k, 1.5, .5, 2.4, 1.9, -3.6, np.random.default_rng(12)); snacks(k, .4, 1.4, 1.3, 1.7, -3.55, 14, 16)
        with k.at(.08, 1.10, .01): SG.put(k, 'kem', .0, 0, 0, w=.32, h=.48, lm=0, thick=.006)
        with k.at(2.52, 2.05, .01): SG.put(k, 'n8', 0, 0, 0, lm=0, thick=.006)
        for i, sp in enumerate((dict(k='balc', out=1.15, rail='bars', rm='mt#4a3a34', wash=1, pots=1, slab='concrete#b8ae9e', x0=-.1, x1=2.9), dict(k='win'))): floor_(k, 2.8, 3.55 + i * 3.2, 3.2, sp, np.random.default_rng(15 + i), 'stucco#d8cfbc', 'stucco#d8cfbc')
        k.box(0, 9.95, -10, 2.8, 10.8, 0, 'greywash#d0c6b4', lm=4, skip='y'); sides(k, 2.8, 9.95)
    with nside(k, 34.9, -1.65):                                                 # salmon posts, a grey folding gate
        p = 'granite#d88a78'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 2.9, 3.55, 'stucco#d8937f', [(.32, 0, 2.5, 2.7)], lm=12); [k.box(a, 0, 0, a + .26, 3.3, .07, 'stucco#d08872', lm=10) for a in (.04, 2.60)]; xepgate(k, .32, 0, 2.5, 2.3, -.08); k.quad((.32, 2.34, -.10), (2.5, 2.34, -.10), (2.5, 2.7, -.10), (.32, 2.7, -.10), 'gl#2a2624', lm=0); [k.cyl((x, 2.34, -.06), (x, 2.7, -.06), .008, 'mt#3a2a26', n=4) for x in np.linspace(.5, 2.3, 5)]
        for i, sp in enumerate((dict(k='net', nc='#4a8a70', out=1.1, slab='stucco#d8a090', pots=1), dict(k='net', nc='#5a9a80', out=1.0), dict(k='win'))): floor_(k, 2.9, 3.55 + i * 3.2, 3.2, sp, np.random.default_rng(25 + i), 'stucco#e2d6c6', 'stucco#dcae9c')
        k.box(0, 13.15, -10, 2.9, 13.9, 0, 'greywash#d8d0c0', lm=4, skip='y'); sides(k, 2.9, 13.15); hang(k, (2.95, 1.1), (2.95, .2), 4., 10., 90, (1, 0), 'vine', .4, 3)
    with nside(k, 37.8, -.95):                                                  # cream wall; a door of green lattice
        w = 'stucco#d9d5c8'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 5.0, 3.5, w, [(3.4, 0, 4.7, 2.6)], lm=10); k.box(2.2, 0, 0, 3.2, 3.5, .55, w, lm=12, skip='yz'); k.quad((3.4, 0, -.08), (4.7, 0, -.08), (4.7, 2.6, -.08), (3.4, 2.6, -.08), 'mt#1f4a42', lm=6); [k.box(3.42 + i * .16, .02, -.08, 3.45 + i * .16, 2.58, -.05, 'mt#2f6a5e', lm=0) for i in range(9)]; [k.box(3.4, y, -.08, 4.7, y + .03, -.045, 'mt#2f6a5e', lm=0) for y in (.02, .9, 1.8, 2.55)]
        for i, sp in enumerate((dict(k='net', nc='#3f7a62', out=1.0, slab='stucco#dcb8a6', x0=.0, x1=3.2, pots=1), dict(k='net', nc='#4a8a70', out=.9, x0=0, x1=3.2), dict(k='win'))): floor_(k, 5.0, 3.5 + i * 3.2, 3.2, sp, np.random.default_rng(35 + i), 'stucco#ded8c8', 'stucco#e4dccb')
        k.box(0, 13.1, -10, 5.0, 13.8, 0, 'greywash#d8d0c0', lm=4, skip='y'); sides(k, 5.0, 13.1); skin(k, [(2.2, 0, 0), (2.2, 0, .55), (2.2, 3.5, .55), (2.2, 3.5, 0)], None, (-9, 1, 0), w, 10); skin(k, [(3.2, 0, 0), (3.2, 0, .55), (3.2, 3.5, .55), (3.2, 3.5, 0)], None, (99, 1, 0), w, 10); hang(k, (.1, 1.05), (1.6, 1.05), 3.8, 9.5, 120, (0, 1), 'vine', .42, 8); k.cyl((4.9, 0, .06), (4.9, 13, .06), .05, 'pl#8a94a0', n=7)
def corner14(k, SG):
    """the corner house of beige stone, carved bronze gates, floors that stand out over the lane"""
    st, wd, tr = 'travert', 'mt#6a1f22', 'stucco#d9c6ae'; up = 'stucco#d4c4ae'; F = 13.4
    with k.at(42.8, 0, BZ):                                                     # toward the school's lane
        k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.4, 3.55, st, [(.72, .06, 1.78, 2.66), (2.05, 1.36, 3.72, 2.44)], lm=14); shield(k, .72, .06, 1.78, 2.66, 1); shutter4(k, 2.05, 1.36, 3.72, 2.44, wd); k.box(1.9, 1.24, 0, 4.05, 1.34, .16, 'stucco#cfc6b8', lm=8); k.box(1.9, 2.46, 0, 4.05, 2.56, .22, 'stucco#cfc6b8', lm=8); k.box(4.32, 0, -.0, 4.42, 13.3, .03, 'mt#17181a', lm=0)
        for i in range(3):
            y = 3.55 + i * 3.25; k.panel((0, y, .0), (1, 0, 0), (0, 1, 0), 4.4, 3.25, up, [(1.2, y * 0 + .85, 2.9, 2.45)], lm=8); shutter4(k, 1.2, y + .85, 2.9, y + 2.45, wd); k.box(0, y - .1, 0, 4.4, y + .08, .12, tr, lm=6); k.box(1.05, y + .70, 0, 3.05, y + .80, .14, tr, lm=4); k.box(1.05, y + 2.5, 0, 3.05, y + 2.62, .14, tr, lm=4)
        k.box(-.1, F, -8, 4.5, F + .9, .1, up, lm=5, skip='y', mats={'Y': 'concrete#c08a78'}); sides(k, 4.4, F, 'stucco#cfc0aa', 8, roof=False, which='l')
    with north(k), west(k, 0, 16.2):
        H = [(1.7, .05, 5.4, 2.75), (7.2, .05, 8.4, 2.72), (10.45, .28, 12.05, 2.62), (13.6, 1.0, 14.35, 2.1)]; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 16.2, 3.55, st, H, lm=14); shield(k, 1.7, .05, 5.4, 2.75, 4); shield(k, 7.2, .05, 8.4, 2.72, 1); roll(k, 10.45, .28, 12.05, 2.62, -.12, '#8f8278', box=0); k.box(10.3, 0, 0, 12.2, .28, .25, 'granite#c86a62', lm=8, skip='yz')
        for x, sg, an in ((10.42, -1, 14), (12.08, 1, 14)):
            with k.at(x, .30, .06, ry=180 + an if sg < 0 else -an): k.quad((0, 0, 0), (1.2, 0, 0), (1.2, 2.36, 0), (0, 2.36, 0), 'carved', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10)
        shutter4(k, 13.6, 1.0, 14.35, 2.1, wd, 2); k.box(13.5, .90, 0, 14.45, .98, .12, tr, lm=0); k.box(8.75, 1.55, 0, 9.05, 1.85, .02, 'me#8a6a3a', lm=0); [k.box(0, y, 0, 16.2, y + .018, .003, 'mt#6a6054', lm=0) for y in (.55, 2.95)]
        k.box(0, 3.42, 0, 16.2, 3.55, .95, tr, lm=8, skip='z'); k.quad((0, 3.42, 0), (16.2, 3.42, 0), (16.2, 3.42, .95), (0, 3.42, .95), 'stucco#dcd2c2', lm=8) if 0 else None; [k.lathe([(1e-3, 0)], 'pl#e8e8e2', 6) if 0 else k.box(x - .10, 3.39, .4, x + .10, 3.42, .6, 'pl#e8e8e2', lm=0) for x in (3.5, 8., 12.5)]
        for i in range(3):
            y = 3.55 + i * 3.25; W = [(1.3, 2.9), (5.0, 6.6), (8.9, 10.5), (12.6, 14.2)]; k.panel((0, y, .95), (1, 0, 0), (0, 1, 0), 16.2, 3.25, up, [(a, .8, b, 2.45) for a, b in W], lm=9)
            for a, b in W: shutter4(k, a, y + .8, b, y + 2.45, wd, z=.95, dark=i == 1); k.box(a - .16, y + .66, .95, b + .16, y + .77, 1.10, tr, lm=4); k.box(a - .16, y + 2.5, .95, b + .16, y + 2.64, 1.12, tr, lm=4)
            k.box(0, y + 3.1, .95, 16.2, y + 3.25, 1.07, tr, lm=6); [k.box(a, y, .95, a + .30, y + 3.1, 1.0, tr, lm=6) for a in (3.6, 7.6, 11.3, 15.2)]
            skin(k, [(0, y, 0), (0, y, .95), (0, y + 3.25, .95), (0, y + 3.25, 0)], None, (-9, y, 0), up, 8); skin(k, [(16.2, y, 0), (16.2, y, .95), (16.2, y + 3.25, .95), (16.2, y + 3.25, 0)], None, (99, y, 0), up, 8)
        k.box(0, F, -8, 16.2, F + .9, 1.05, up, lm=5, skip='y', mats={'Y': 'concrete#c08a78'}); skin(k, [(16.2, 3.4, 0), (16.2, 3.4, -8), (16.2, F, -8), (16.2, F, 0)], None, (99, 5, -4), 'greywash#d8d0c0', 4)
def shield(k, x0, y0, x1, y1, n):
    """bronze gates, two leaves (or a pair of pairs) before a dark porch"""
    k.quad((x0, y0, -.5), (x1, y0, -.5), (x1, y1, -.5), (x0, y1, -.5), 'mt#1c1815', lm=0); [skin(k, [(x, y0, 0), (x, y0, -.5), (x, y1, -.5), (x, y1, 0)], None, (x + s * 9, 1, 0), 'travert', 4) for x, s in ((x0, 1), (x1, -1))]; w = (x1 - x0) / max(1, n / 2) if n > 1 else x1 - x0; m = max(1, n // 2)
    for i in range(m): a = x0 + i * (x1 - x0) / m; k.quad((a, y0, -.05), (a + (x1 - x0) / m, y0, -.05), (a + (x1 - x0) / m, y1, -.05), (a, y1, -.05), 'carved', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10)
    frame(k, x0, y0, x1, y1, -.02, .05, 'mt#5a4226', d=.05)
def shutter4(k, x0, y0, x1, y1, mat, n=4, z=0., dark=False):
    k.quad((x0, y0, z - .12), (x1, y0, z - .12), (x1, y1, z - .12), (x0, y1, z - .12), 'mt#141010', lm=0); w = (x1 - x0) / n
    for i in range(n):
        with k.at(x0 + i * w + .004, y0 + .01, z - .05): leaf(k, w - .008, y1 - y0 - .02, mat, panels=2 if y1 - y0 < 1.2 else 3, lm=10)
def west14(k, SG):
    """the west side from the corner house to the street: no. 4, the snack bar, the grey house with its lodgers' shops, 296's long wall"""
    corner14(k, SG)
    with north(k), west(k, 0, 36):
        with k.at(16.2, 0, 0):                                                   # no. 4
            c, t = 'stucco#dfe3e4', 'stucco#a8c4d8'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.5, 3.6, 'stucco#8a8078', [(.35, 0, 4.0, 2.9)], lm=12); roll(k, .35, 2.45, 4.0, 2.9, -.08, '#7a4a3a', box=0)
            with k.at(0, 0, -.16): inside(k, .35, 4.0, 2.9, 3.4, np.random.default_rng(3), 'stucco#e8b45a', 'whitetile#cfc8ba', 'cloth')
            k.box(.42, .16, -.10, .46, 2.4, -.06, 'pl#e4e6e4', lm=0); [k.box(a, .16, -.10, a + .05, 2.42, -.06, 'pl#e4e6e4', lm=0) for a in (1.25, 2.1, 2.95, 3.85)]; k.box(.42, 2.38, -.10, 3.9, 2.44, -.06, 'pl#e4e6e4', lm=0); [k.sheet(lambda u, v, a=a: np.array([a + .75 * u, .2 + 2.15 * v, -.22 + .03 * np.sin(u * 40)]), 24, 1, 'cloth2#e8862a', lm=0) for a in (.46, 3.0)]
            with k.at(4.16, 2.02, .012): SG.put(k, 'n4', 0, 0, 0, lm=0, thick=.006)
            for i, sp in enumerate((dict(k='shut', n=1, w=2.0, sill=.5, top=2.6, dc='mt#8a2a2c'), dict(k='shut', n=1, w=1.9, dc='mt#8a2a2c'))): floor_(k, 4.5, 3.6 + i * 3.2, 3.2, sp, np.random.default_rng(4 + i), c, t)
            k.box(0, 10.0, -9, 4.5, 10.8, 0, c, lm=4, skip='y'); sides(k, 4.5, 10., 'stucco#cdd2d2', 9); awning(k, .1, 2.6, 3.35, 1.5, .55, 'cloth2#2f7a4a', z=.02, hem=.12)
        with k.at(20.7, 0, 0):                                                   # no. 2: the snack bar under its green and brown cloths
            c, t = 'stucco#e6b3a8', 'stucco#d8a878'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 3.9, 3.6, c, [(.3, 0, 3.6, 2.7)], lm=12)
            with k.at(0, 0, -.12): inside(k, .3, 3.6, 2.7, 3.2, np.random.default_rng(13), 'stucco#57c452', 'whitetile#cfd8c4', 'none')
            k.box(.5, .16, -1.0, 3.3, 1.02, -.5, 'pl#5cc454', lm=8); k.box(.45, 1.02, -1.05, 3.35, 1.07, -.45, 'gl#dfe4dc', lm=0); k.box(.7, 1.07, -.9, 1.6, 1.45, -.55, 'gl#cfe4ea', lm=0); [ell(k, (1.9 + i * .22, 1.14, -.75), (.07, .08, .07), 'gl#' + q, 8, 6) for i, q in enumerate(('e87a2a', '7ac23a', 'e8c23a', 'd23a3a'))]; goods(k, 1.8, 1.4, 3.4, 2.4, -3.28, np.random.default_rng(5), rows=2)
            awning(k, -.1, 2.4, 3.4, 1.6, .75, 'cloth2#3f9a55', z=.03, hem=.10); 
            with k.at(-.1, 2.36, 1.66): SG.put(k, 'sua', 0, -.2, 0, w=2.5, h=.40, lm=10, thick=0)
            awning(k, 2.3, 4.6, 3.1, 1.7, .55, 'awn#7a5a48', z=.03, hem=.55)
            with k.at(2.2, 0, 1.75, ry=-14): SG.put(k, 'menu', 0, .55, 0, lm=16, thick=.03, side='me#8a8c8e'); [k.box(q, 0, -.03, q + .03, 1.5, 0, 'me#a8aaac', lm=0) for q in (.02, 1.20)]
            with k.at(1.2, 0, .55, rx=-9, ry=10): k.box(0, .3, -.02, .62, 1.15, .0, 'mt#2c3430', lm=12); frame(k, -.03, .27, .65, 1.18, .015, .035, 'mt#7a5a3a', d=.03); [k.box(q, 0, -.02, q + .03, 1.18, .0, 'mt#7a5a3a', lm=0) for q in (-.02, .60)]
            for i, sp in enumerate((dict(k='win', n=1, w=1.5, fr='pl#e8eaea', ac=1, acx=.25, acy=1.0), dict(k='win', n=1, w=1.5, fr='pl#e8eaea'))): floor_(k, 3.9, 3.6 + i * 3.2, 3.2, sp, np.random.default_rng(41 + i), c, t)
            with k.at(2.3, 4.0, .06): SG.put(k, 'vanxuan', 0, 0, 0, lm=10)
            k.box(0, 10.0, -9, 3.9, 10.8, 0, c, lm=4, skip='y'); sides(k, 3.9, 10., 'stucco#d8b0a6', 9)
        with k.at(24.6, 0, 0):                                                   # grey, three floors, wide steel windows; under them two let shops
            c = 'stucco#a7a6a2'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 7.2, 3.5, c, [(.4, 0, 2.5, 2.6), (2.9, 0, 4.8, 2.6), (5.3, 0, 6.95, 2.6)], lm=12); xepgate(k, .4, 0, 2.5, 2.6, -.10, col='#5a6a62')
            with k.at(0, 0, -.12): inside(k, 2.9, 4.8, 2.6, 3.0, np.random.default_rng(21), 'stucco#cfd8c8', 'oldcement#b8b0a4', 'books'); inside(k, 5.3, 6.95, 2.6, 3.4, np.random.default_rng(22), 'stucco#9fd08a', 'oldcement#b8b0a4', 'none')
            [k.box(6.2 + j * .07, .1, -.06, 6.24 + j * .07, 2.55, .02, 'mt#5a2a26', lm=0) for j in range(10)]; awning(k, 2.6, 5.1, 2.95, 1.25, .5, 'cloth2#5a4c40', z=.02, hem=.0)
            with k.at(2.55, 2.10, 1.29): SG.put(k, 'truyen', 0, 0, 0, w=2.6, lm=10, thick=0)
            awning(k, -.2, 2.5, 3.0, 1.5, .5, 'awn#8aa0b8', z=.02, hem=.35); awning(k, -.1, 2.4, 3.15, 1.0, .35, 'cloth2#3a78c0', z=.02, hem=.05)
            for i in range(2):
                y = 3.5 + i * 3.2; k.panel((0, y, .55), (1, 0, 0), (0, 1, 0), 7.2, 3.2, c, [(.5, .75, 3.5, 2.6), (4.2, 0., 6.6, 2.45)], lm=9); window(k, .5, y + .75, 3.5, y + 2.6, z=.45, n=4, rows=2, mat='pl#8a8478', glass='gl#5a6a66'); k.quad((4.2, y, .4), (6.6, y, .4), (6.6, y + 2.45, .4), (4.2, y + 2.45, .4), 'bamboo#b87a4a', lm=6); balus(k, (3.9, .95), (7.0, .95), y, .8, 'mt#d8d2c6', n_=6); k.box(3.8, y - .12, .55, 7.1, y, 1.05, c, lm=6, skip='z'); 
                if i == 0: [k.quad((4.5 + a, y + .7 + b, .98 + g_), (5.3 + a, y + .66 + b, .98 + g_), (5.3 + a, y + 1.5 + b, .93 + g_), (4.5 + a, y + 1.55 + b, .93 + g_), 'cloth2#' + q, lm=6) for a, b, g_, q in ((0, 0, 0, '7ab0d8'), (.75, .05, .01, '8abce0'), (1.45, -.04, .0, '6aa4d0'), (.1, .75, .01, '8ab8dc'), (.85, .8, .0, '74acd6'), (1.5, .72, .01, '86bade'))]; k.sheet(lambda u, v: np.array([.62 + .35 * u, y + .8 + 1.75 * v, .62 + .04 * np.sin(u * 20)]), 10, 1, 'cloth2#dcc27a', lm=0)
            k.box(0, 3.38, 0, 7.2, 3.5, .55, c, lm=6, skip='z'); k.box(0, 9.9, -9, 7.2, 10.6, .55, c, lm=4, skip='y'); sides(k, 7.2, 9.9, 'stucco#a7a6a2', 9); [skin(k, [(x, 3.5, 0), (x, 3.5, .55), (x, 9.9, .55), (x, 9.9, 0)], None, (x + s * 9, 5, 0), c, 6) for x, s in ((0, -1), (7.2, 1))]
        with k.at(31.8, 0, 0):                                                   # 296 on the street: its long grey side, the bricked opening with a blackboard, the green board
            c = 'stucco#9fa1a4'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.0, 13.4, c, [(1.0, 0, 2.4, 1.95), (2.2, 5.2, 3.1, 7.0), (2.2, 8.6, 3.1, 10.2)], lm=12); k.quad((1.0, 0, -.16), (2.4, 0, -.16), (2.4, 1.95, -.16), (1.0, 1.95, -.16), 'mt#25282a', lm=10); frame(k, .82, 0, 2.58, 2.12, .07, .18, 'stucco#b8a892', d=.07, sill=False); [window(k, 2.2, y, 3.1, y + h_, z=-.08, n=2, mat='pl#eceeee', grille='mt#3a7a5a') for y, h_ in ((5.2, 1.8), (8.6, 1.6))]
            with k.at(1.35, .85, -.14): SG.put(k, 'xoi', 0, 0, 0, lm=12, thick=.005)
            with k.at(1.55, 3.05, .35, rz=4): SG.put(k, 'gdtx', 0, 0, 0, lm=20, thick=.06, side='me#8a8c8e')
            k.cyl((3.86, 0, .1), (3.86, 13, .1), .05, 'pl#b8bcc0', n=7); k.box(-.1, 13.4, -4.4, 4.1, 14.0, .1, c, lm=4, skip='y'); skin(k, [(0, 3.4, 0), (0, 3.4, -4.6), (0, 13.4, -4.6), (0, 13.4, 0)], None, (-9, 5, -2), c, 5)
def stall(k, SG):
    """the sticky-rice stall under a striped cloth"""
    with k.at(0, 0, 0): table(k, 1.5, .6, .68, 'cl#2f6a52', 'mt#4a5a50'); [ell(k, (-.5 + i * .26, .74, .05 * (-1) ** i), (.10, .05, .10), 'gl#' + q, 10, 6) for i, q in enumerate(('e8862a', 'd8c8a0', 'b8421e', 'e8d8b0', '6a9a3a'))]
    with k.at(.2, 0, .75): k.box(-.7, .36, -.14, .7, .41, .14, 'mt#8a5a38', lm=8); [k.box(s * .6 - .03, 0, -.1, s * .6 + .03, .36, .1, 'mt#8a5a38', lm=0) for s in (-1, 1)]
    for x, r, h in ((1.15, .20, .46), (1.55, .15, .30)): 
        with k.at(x, 0, .25): k.lathe([(1e-3, 0), (r, 0), (r, h), (r * 1.06, h), (r * 1.06, h + .02), (r * .5, h + .08), (1e-3, h + .09)], 'steelm', 16, sharp=(1, 2, 3))
def mouth14(k, SG):
    """the posts at the street, the festival's banner on them, the stone that says what the đình is, the corner shop"""
    with north(k):
        for x in (.05, 4.35):
            with k.at(x + .27, 0, -36.2): k.box(-.27, 0, -.27, .27, 2.42, .27, 'limewhite', lm=20, skip='y'); k.box(-.34, 2.42, -.34, .34, 2.58, .34, 'stucco#d8d2c4', lm=10); k.box(-.24, 2.58, -.24, .24, 2.70, .24, 'stucco#d8d2c4', lm=8, r=.05); k.cyl((0, 2.6, 0), (0, 5.0, 0), .04, 'mt#6a2a26', n=8)
        with k.at(-.35, 3.85, -36.45, ry=180): 
            with k.at(-5.75, 0, 0): SG.put(k, 'hoi', 0, 0, 0, w=5.75, h=.95, lm=20, thick=0); k.quad((5.75, 0, -.01), (0, 0, -.01), (0, .95, -.01), (5.75, .95, -.01), 'cloth2#c01f28', lm=8)
        with k.at(.58, 1.70, -36.0, ry=180): SG.put(k, 'ngo', .04, 0, .48, lm=0, thick=.006); 
        with k.at(.62, 1.30, -36.52, ry=180): SG.put(k, 'xoi2', .15, -.1, 0, lm=14, thick=.14, side='pl#d8d4c8')
        with k.at(-.75, 0, -36.75, ry=180):
            g = 'granite#8a2c26'; [k.box(-.62 + i * .13, i * .17, -.42 + i * .11, .62 - i * .13, (i + 1) * .17, .52 - i * .12, g, lm=16, skip='y') for i in range(3)]; k.box(-.22, .51, -.2, .22, 1.22, .14, g, lm=16, skip='y')
            with k.at(0, 1.2, .06, rx=-28): k.box(-.46, -.04, -.08, .46, .74, .0, g, lm=14); SG.put(k, 'dinh', -.37, .05, .008, lm=0, thick=0)
        # 296: its front on the street
        with k.at(0, 0, -35.8, ry=180):
            c, t = 'stucco#e8d3a2', 'stucco#f0ead8'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.6, 3.5, c, [(.55, 0, 2.6, 2.75), (3.1, 0, 4.45, 2.75)], lm=12)
            with k.at(0, 0, -.1): inside(k, .55, 2.6, 2.75, 3.6, np.random.default_rng(31), 'stucco#c3e0bc', 'whitetile#d8dcd0', 'none'); inside(k, 3.1, 4.45, 2.75, 3.0, np.random.default_rng(32), 'stucco#d8d8c8', 'whitetile#d8dcd0', 'cloth')
            k.box(1.7, .16, -2.6, 2.5, .95, -1.9, 'pl#e2e4e2', lm=8); k.box(1.75, .95, -2.55, 2.45, 1.12, -2.0, 'pl#c8cccc', lm=0)
            with k.at(.95, .16, -.75): k.box(-.26, 0, -.2, .26, .10, .2, 'mt#8a3a20', lm=8); k.box(-.22, .10, -.18, .22, .30, .10, 'mt#a85a2a', lm=8); k.box(-.26, .46, -.2, .26, .50, .16, 'mt#8a3a20', lm=0); [k.box(s * .20 - .02, .10, .08, s * .20 + .02, .46, .12, 'mt#c98a3a', lm=0) for s in (-1, 1)]; [ell(k, (-.12 + i * .08, .15, .13), (.03, .03, .03), 'gl#' + q, 7, 5) for i, q in enumerate(('e8c23a', 'd23a2a', 'e8c23a', '6aa03a'))]
            with k.at(.03, .35, .02): SG.put(k, 'photo2', 0, 0, 0, lm=16, thick=.02)
            with k.at(2.63, .30, .02): SG.put(k, 'photo2', 0, 0, 0, w=.42, lm=16, thick=.02)
            with k.at(.35, 2.35, .95, rx=-38, rz=-3): SG.put(k, 'photo1', 0, 0, 0, w=2.4, h=1.15, lm=18, thick=.04)
            k.box(-.1, 3.36, 0, 4.7, 3.5, 1.15, 'stucco#d8cfbc', lm=10, skip='z'); balus(k, (-.02, 1.05), (4.62, 1.05), 3.5, .85, 'mt#f0ece0', n_=7); [k.box(x, 3.5, .93, x + .2, 4.5, 1.15, t, lm=6) for x in (-.08, 2.2, 4.48)]
            for i in range(3): floor_(k, 4.6, 3.5 + i * 3.3, 3.3, [dict(k='balc', out=0, dc='mt#5a4a3c'), dict(k='balc', rail='balus', out=1.0), dict(k='win', gr='mt#e8e8e2')][i], np.random.default_rng(50 + i), c, t)
            k.box(0, 13.4, -.12, 4.6, 14.0, 0, c, lm=6, skip='y')
def arch_(k, x, y, w, h, z, mat, n=12):
    """an arched opening's dark, flat on a wall"""
    r = w / 2; P = [(x, y, z), (x + w, y, z)] + [(x + r + r * np.cos(a), y + h - r + r * np.sin(a), z) for a in np.linspace(0, np.pi, n)]; skin(k, P, None, (x, y, z + 9), mat, 0)
def forecourt14(k, SG):
    """the two houses that stand back from the street beside the lane's mouth: a firm's, with four arches, a loggia and a tiled hood; an office's, its gable with a round window"""
    from houses import pot_plant
    with k.at(17.2, 0, -32.0, ry=180):                                           # x from the office's east end to the lane
        g = np.random.default_rng(201); W1, W2 = 6.9, 5.7
        # the office: two steel shutters, a black band, the red board; white above
        c, t = 'stucco#e9e7df', 'stucco#f4f1e8'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W1, 4.4, c, [(.35, .13, 3.2, 3.2), (3.75, .13, 6.55, 3.2)], lm=12); roll(k, .35, .13, 3.2, 3.2, -.08, '#8f9290', box=0); roll(k, 3.75, .13, 6.55, 3.2, -.08, '#8f9290', box=0); k.box(.05, 3.25, 0, W1 - .05, 3.85, .14, 'gl#23262a', lm=8)
        k.sheet(lambda u, v: np.array([3.28 + .42 * u, 3.1 - 2.4 * v, .05 + .02 * np.sin(v * 5)]), 2, 4, 'cloth2#b8202a', lm=8); k.box(-.05, .0, 0, W1 + .05, .15, .5, 'granite#8a8680', lm=8, skip='z')
        SG.put(k, 'tpl', .3, 3.92, .16, w=6.3, lm=14, thick=.12, side='mt#6a6c6a')
        floor_(k, W1, 4.95, 3.3, dict(k='win', n=2, w=1.7, fr='pl#e8eae8', ac=1), g, c, t); k.box(-.02, 8.2, 0, W1 + .02, 8.42, .16, t, lm=8, skip='z'); floor_(k, W1, 8.4, 3.2, dict(k='balc', rail='balus', out=.9, dc='mt#6a4a34'), g, c, t)
        k.box(-.04, 11.55, -.1, W1 + .04, 11.8, .22, t, lm=8, skip='y'); k.box(0, 11.8, -.12, W1, 12.4, 0, c, lm=6, skip='y')
        with k.at(1.35, 11.6, -1.0):                                             # the room on the roof under its brown gable
            m = 'stucco#a87a4c'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.2, 2.7, 'stucco#efe6cf', [(.5, .75, 1.35, 2.2), (1.68, .75, 2.52, 2.2), (2.85, .75, 3.7, 2.2)], lm=10); [window(k, a, .75, a + .85, 2.2, z=-.08, n=1, mat='mt#6a4a34') for a in (.5, 1.68, 2.85)]
            skin(k, [(-.25, 2.7, .04), (4.45, 2.7, .04), (2.1, 4.5, .04)], None, (2, 3, 9), m, 8); k.lathe if 0 else None
            for r_, z_, q in ((.52, .06, 'stucco#f0ead8'), (.40, .08, 'gl#8a9aa0')): skin(k, [(2.1 + r_ * np.cos(a), 3.32 + r_ * np.sin(a) * .8, z_) for a in np.linspace(0, 2 * np.pi, 21)[:-1]], None, (2, 3, 9), q, 0)
            for a, b in (((-.35, 2.66), (2.1, 4.62)), ((2.1, 4.62), (4.55, 2.66))): k.tube([(a[0], a[1], .1), (b[0], b[1], .1)], .09, 'stucco#7a4a2c', n=4)
            gable(k, 0, -5.4, 4.2, 0, 2.7, 1.8, 'rtile', along='z', over=.22, wall=m, lm=5); [skin(k, [(x, 0, 0), (x, 0, -5.4), (x, 2.7, -5.4), (x, 2.7, 0)], None, (x + s * 9, 1, -2), 'stucco#efe6cf', 5) for x, s in ((0, -1), (4.2, 1))]
        k.quad((0, 11.6, 0), (W1, 11.6, 0), (W1, 11.6, -10.2), (0, 11.6, -10.2), 'concrete#b8b4aa', lm=4)
        # the firm's: a striped cloth over an open front, a pale blue board, four arches, a loggia with plants under a tiled hood
        with k.at(W1, 0, 0):
            c, t = 'stucco#e6dabb', 'stucco#f0e8d2'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W2, 4.4, c, [(.4, .13, 5.3, 3.1)], lm=12)
            with k.at(0, 0, -.1): inside(k, .4, 5.3, 3.1, 4.6, g, 'stucco#cfc4a8', 'whitetile#c8c2b2', 'none'); k.box(1.4, .16, -3.4, 3.4, .92, -2.7, 'mt#6a4a30', lm=6); [k.box(a, .16, -2.3, a + .5, .62, -1.85, 'mt#3a2a22', lm=0) for a in (1.6, 2.7)]; k.box(4.2, .16, -4.3, 5.1, 2.1, -3.9, 'mt#8a6a4a', lm=6)
            awning(k, .1, W2 - .1, 3.35, 1.7, .75, 'awn#5f6664', z=.03, hem=.22); SG.put(k, 'tonghop', .15, 3.5, .14, w=5.4, lm=14, thick=.10, side='mt#6a6c6a')
            k.panel((0, 4.4, 0), (1, 0, 0), (0, 1, 0), W2, 5.2, c, lm=10); [k.box(-.02, y, 0, W2 + .02, y + .10, .10, t, lm=6, skip='z') for y in (4.75, 8.95)]
            for i in range(4): x = .42 + i * 1.27; arch_(k, x - .09, 5.5, 1.16, 2.75, .012, t); arch_(k, x, 5.6, .98, 2.55, .03, 'mt#2a211c'); [k.box(x + .98 * q - .012, 5.6, .03, x + .98 * q + .012, 7.9, .05, 'mt#6a4a34', lm=0) for q in (.25, .5, .75)]; k.box(x, 6.6, .03, x + .98, 6.64, .05, 'mt#6a4a34', lm=0)
            y = 9.6; k.box(-.05, y - .2, 0, W2 + .05, y, 1.0, t, lm=8, skip='z'); balus(k, (.02, .9), (W2 - .02, .9), y, .85, 'mt#efe6cf', n_=7); [balus(k, (x, .05), (x, .9), y, .85, 'mt#efe6cf', n_=7) for x in (.04, W2 - .04)]
            k.panel((0, y, -1.5), (1, 0, 0), (0, 1, 0), W2, 3.4, 'stucco#cbbf9e', [(.8, .0, 1.9, 2.3), (3.4, .0, 4.5, 2.3)], lm=8); [k.quad((a, y, -1.58), (a + 1.1, y, -1.58), (a + 1.1, y + 2.3, -1.58), (a, y + 2.3, -1.58), 'mt#5a3a26', lm=0) for a in (.8, 3.4)]; k.quad((0, y + .005, .9), (W2, y + .005, .9), (W2, y + .005, -1.5), (0, y + .005, -1.5), 'redbrick#e0b8a0', lm=6)
            [k.box(x, y, a, x + .3, y + 3.4, a + .3, c, lm=8, skip='y') for x in (.0, W2 - .3) for a in (.6,)]; [skin(k, [(x, y, .6), (x, y, -1.5), (x, y + 3.4, -1.5), (x, y + 3.4, .6)], None, (x + s * 9, y + 1, -1), c, 5) for x, s in ((0, -1), (W2, 1))]
            for x in np.arange(.5, W2 - .3, .62): pot_plant(k, x, y + .02, .62, g)
            Y = y + 3.4; k.box(-.45, Y, -9.6, W2 + .45, Y + .12, 1.35, 'stucco#d8ccaa', lm=5); m = (W2 / 2, Y + 2.3, -4.0); Q = [(-.5, Y + .12, 1.4), (W2 + .5, Y + .12, 1.4), (W2 + .5, Y + .12, -9.6), (-.5, Y + .12, -9.6)]; [skin(k, [a, b, m], None, (m[0], 99, m[2]), 'rtile', 6) for a, b in zip(Q, Q[1:] + Q[:1])]; k.cyl((m[0], m[1] - .1, m[2]), (m[0], m[1] + .9, m[2]), .05, 'mt#7a3a2a', n=7); ell(k, (m[0], m[1] + .35, m[2]), (.13, .16, .13), 'mt#8a3a2a', 9, 7)
            k.box(0, 9.9, -10.2, W2, Y, -1.5, c, lm=4, skip='y')
        skin(k, [(0, 0, 0), (0, 0, -10.2), (0, 11.8, -10.2), (0, 11.8, 0)], None, (-9, 4, -4), 'greywash#cfc8ba', 5)
def east14(k, SG):
    """the east side: the old grey house with the transformer on it, the way to the continuing-education centre, Café Ngọc, yellow houses, the shop at the bend"""
    with north(k):
        old = 'greywash#c9c2b4'
        with east(k, 4.6, 36.0):                                                # x 0 the street … 14.3 the side way
            k.panel((4.0, 0, 0), (1, 0, 0), (0, 1, 0), 10.3, 9.9, old, [(5.6, .15, 6.6, 2.35), (.6, 4.2, 1.7, 5.6), (7.2, 4.0, 8.2, 5.4), (4.0, 7.2, 5.1, 8.6)], lm=12)
            with k.at(9.62, .16, -.08): leaf(k, .96, 2.15, 'mt#5a4a3a', panels=3, lm=8)
            [window(k, a, b, a + w_, b + h_, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a, b, w_, h_ in ((4.6, 4.2, 1.1, 1.4), (11.2, 4., 1., 1.4), (8., 7.2, 1.1, 1.4))]; k.box(9.8, 9.9, -5.6, 14.3, 10.1, .12, 'concrete#9a948a', lm=4)
            with k.at(6.0, 2.55, .0): k.box(0, 0, 0, 1.9, 2.1, .85, 'stucco#d2ccc0', lm=10); k.box(-.05, 2.1, -.02, 1.95, 2.2, .95, 'mt#8a5a3a', lm=0); [k.box(.25 + j * .16, .4, .85, .31 + j * .16, 1.7, .87, 'mt#8a8478', lm=0) for j in range(9)]; [k.box(a, -.75, .0, a + .07, 0, .07, 'mt#7a4a30', lm=0) for a in (.05, 1.75)]; k.tube([(.08, -.7, .05), (.08, .0, .8)], .03, 'mt#7a4a30', n=5); k.tube([(1.8, -.7, .05), (1.8, .0, .8)], .03, 'mt#7a4a30', n=5)          # the transformer's box
            with k.at(5.2, 0, .32): k.box(-.14, 0, -.14, .14, 8.4, .14, 'concrete#a89a86', lm=12); k.box(-.05, 2.0, .14, .32, 2.62, .36, 'pl#d8c484', r=.01, lm=10); k.box(.0, 1.55, .14, .30, 1.95, .34, 'pl#cfc8b4', r=.01, lm=8)
            with k.at(8.6, 0, .28): k.box(-.12, 0, -.12, .12, 8.2, .12, 'concrete#a29888', lm=12)
        forecourt14(k, SG)
        with k.at(4.6, 0, -21.7): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 12.6, 9.9, old, [(1.9, 1.9, 2.5, 2.9), (4.2, 4.6, 5.4, 6.0), (8.6, 4.6, 9.8, 6.0)], lm=8); [window(k, a, 4.6, a + 1.2, 6.0, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a in (4.2, 8.6)]; k.quad((1.9, 1.9, -.12), (2.5, 1.9, -.12), (2.5, 2.9, -.12), (1.9, 2.9, -.12), 'mt#3a2a20', lm=0); k.box(.0, 4.3, 0, 12.6, 4.45, .35, 'concrete#9a948a', lm=4)
        # the way in to the centre and its gate at the end
        with k.at(16.6, 0, -21.7, ry=-90): k.box(0, 0, -.2, .35, 2.7, .2, 'stucco#e6d8a8', lm=10); k.box(1.75, 0, -.2, 2.1, 2.7, .2, 'stucco#e6d8a8', lm=10); SG.put(k, 'gdtxgate', -.3, 2.7, .1, w=2.7, h=.62, lm=16); k.box(.95, .05, -.04, 1.75, 2.5, .0, 'mt#e2d6ae', lm=10); [k.box(.98 + j * .09, .1, .0, 1.01 + j * .09, 2.45, .02, 'mt#cfc090', lm=0) for j in range(9)]; [k.net(np.array([[(-.1 + i * .36 + .16 * u, 3.4 + .62 * v - .1 * u, .15 + .03 * np.sin(u * 4 + i)) for u in (0, .5, 1)] for v in (0, .5, 1)]), 'cloth2#' + q, lm=0) for i, q in enumerate(('d2322a', '2a5ab0', 'a83a8a', 'e23a2a', 'e8c22a', '3a9a4a', 'd2322a'))]
        with k.at(17.5, 0, -24): tree(k, 2.2, 2.6, 0, 5.5, 2.4, 170, 'broad', 1.0, seed=12, trunk=.12)
        # Café Ngọc: white below, a rounded balcony over the corner, yellow above
        with east(k, 4.6, 19.7):
            w = 'stucco#dedcd2'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.0, 3.2, w, [(.5, .85, 1.15, 2.15), (1.6, 0, 2.9, 2.35), (3.2, .85, 3.7, 2.1)], lm=12); [window(k, a, .85, a + b, 2.12, z=-.08, n=1, mat='mt#cfc8b8', glass='gl#4a4038') for a, b in ((.5, .65), (3.2, .5))]
            with k.at(0, 0, -.1): inside(k, 1.6, 2.9, 2.35, 3.4, np.random.default_rng(61), 'stucco#c9a888', 'terracotta', 'eat')
            k.box(-.1, 3.2, -.0, 4.05, 3.42, 1.0, 'stucco#e6e6e2', lm=10, skip='z'); k.box(-.1, 3.42, .82, 4.05, 4.3, .95, 'greywash#cfcac0', lm=10, skip='y'); [bars(k, (a, .88), (a + 1.2, .88), 3.5, 4.3, .13, 'mt#8a8c88') for a in ()]
            for i in range(2): floor_(k, 4.0, 3.42 + i * 3.1, 3.1, [dict(k='balc', out=0, dc='mt#3a3a3c'), dict(k='balc', rail='bars', out=.9)][i], np.random.default_rng(62 + i), 'stucco#e6bf6a', 'stucco#efe6cc')
            k.box(0, 9.6, -8, 4.0, 10.3, 0, 'stucco#e2ba66', lm=4, skip='y'); sides(k, 4.0, 9.6, 'stucco#dcc58a', 8, which='r'); awning(k, .9, 4.0, 3.05, 1.35, .6, 'awn#6a4c3a', z=.02, hem=.0)
            with k.at(.02, 1.85, .05, ry=0): SG.put(k, 'cafe', .0, .1, .55, lm=14, thick=.06, side='mt#6a2a30')
            for a, b in ((1.0, 1.1), (3.0, 1.15)):
                with k.at(a, 0, b): table(k, .6, .6, .68, 'mt#4a3426', 'mt#2a2420')
                for c_ in (-.55, .55):
                    with k.at(a + c_, 0, b + .05, ry=90 if c_ < 0 else -90): chair(k)
        with k.at(4.6, 0, -19.7, ry=180):
            with k.at(-9.6, 0, 0): 
                k.panel((5.6, 0, 0), (1, 0, 0), (0, 1, 0), 4.0, 3.2, 'stucco#dedcd2', [(2.1, .02, 2.95, 2.2), (.4, .9, 1.4, 2.1)], lm=12)
                with k.at(7.71, .03, -.06): leaf(k, .83, 2.15, 'mt#d8cfb4', panels=2, glass=1, gmat='gl#3a3630', lm=10)
                window(k, 6.0, .9, 7.0, 2.1, z=-.08, n=2, rows=2, mat='pl#e8e8e2'); k.panel((5.6, 3.2, 0), (1, 0, 0), (0, 1, 0), 4.0, 7.1, 'stucco#e2ba66', lm=6); awning(k, 5.7, 9.3, 3.0, 1.3, .5, 'awn#8ab0e0', z=.02, hem=.2)
                m = 'stucco#a8cdb8'; k.panel((2.2, 0, 0), (1, 0, 0), (0, 1, 0), 3.4, 6.4, m, [(.5, 0, 2.7, 2.5)], lm=10); [k.box(2.2 + a, 0, 0, 2.42 + a, 3.4, .08, 'stucco#7ab0b0', lm=8) for a in (.0, 3.18)]
                for i in range(4):
                    with k.at(2.72 + i * .55, .05, -.06): leaf(k, .53, 2.4, 'mt#4a2626', panels=4, lm=8)
                k.tube([(2.6, 3.35, .1), (3.9, 4.6, .1), (5.2, 3.35, .1)], .07, 'mt#5a9a98', n=4); k.panel((-1.2, 0, 0), (1, 0, 0), (0, 1, 0), 3.4, 6.4, 'stucco#e8dcc0', [(.9, 0, 2.3, 2.4)], lm=8); [_lf(k, -.28 + i * .69, .67, 2.35) for i in range(2)]
        with east(k, 4.6, 15.7):                                                # yellow houses, brown striped cloths, steel doors
            tube(k, 5.6, 9, 4, '#e2bd72', '#efe4c6', 'eat', 3.4, 3.2, [dict(k='win', fr='pl#e8e8e4', w=1.4, ac=1), dict(k='balc', rail='bars'), dict(k='win')], seed=8, gq=dict(x0=1.6, x1=4.6, in_='stucco#cfc6b0'), awn=dict(y=3.0, out=1.5, drop=.5, mat='awn#7a5a48'))
            with k.at(5.6, 0, 0): tube(k, 5.6, 9, 4, '#dcb668', '#e9dcb8', 'door', 3.3, 3.2, [dict(k='win', fr='pl#e8e8e4', w=1.5), dict(k='win', fr='pl#e8e8e4', w=1.3)], seed=9, gq=dict(x0=2.2, x1=3.9, dc='me#a8a49a', n=4), top='flat')
        with k.at(4.75, 0, -4.4, ry=-84):                                        # the shop at the bend, its long striped cloth, a rounded balcony
            tube(k, 7.4, 8, 3, '#e0c89a', '#ece6d8', 'goods', 3.5, 3.3, [dict(k='balc', rail='balus', out=1.25, dc='mt#4a3a2c', pots=1), dict(k='balc', rail='balus', out=.9)], seed=11, gq=dict(x0=.6, x1=6.6, in_='stucco#c9b88a'), awn=dict(y=3.25, out=2.0, drop=1.05, mat='awn#4a4a50', hem=.35))
        with k.at(4.5, 0, 3.1): k.box(-.13, 0, -.13, .13, 8.6, .13, 'concrete#a29888', lm=12); meters_(k)
def _lf(k, x, w, h):
    with k.at(x, .03, -.06): leaf(k, w, h, 'mt#5a2a28', panels=4, lm=8)
def meters_(k):
    for i, y in enumerate((2.3, 2.85, 3.4)): k.box(-.42, y, .14, .42, y + .5, .34, 'pl#d8d2bc', r=.01, lm=8); [k.box(-.36 + j * .27, y + .15, .341, -.16 + j * .27, y + .4, .345, 'gl#3a4448', lm=0) for j in range(3)]
def chair(k): k.box(-.2, .40, -.2, .2, .43, .2, 'mt#c9a050', lm=0); [k.box(a - .015, 0, b - .015, a + .015, .42 if b > 0 else .85, b + .015, 'mt#1c1a18', lm=0) for a in (-.18, .18) for b in (-.18, .18)]; k.box(-.18, .66, -.2, .18, .82, -.18, 'mt#c9a050', lm=0)
def south14(k, SG):
    """the south side of the last stretch: two shops with shutters before the gate, pale walls, the low old shop, the pink corner house"""
    z = 5.45
    with sside(k, 31.3, z):                                                      # x to the west: 0 the wall's end … 4.6 the gate's post
        c = 'stucco#d6cfa8'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.7, 3.2, c, [(.15, 0, 2.2, 3.0), (2.45, 0, 4.55, 2.9)], lm=12); g = np.random.default_rng(81)
        with k.at(0, 0, -.1): inside(k, .15, 2.2, 2.35, 3.2, g, 'stucco#d3dc9a', 'whitetile#c9c4b6', 'eat'); inside(k, 2.45, 4.55, 2.65, 2.6, g, 'stucco#cfc9a8', 'whitetile#b8a88c', 'none')
        k.quad((.15, 2.4, -.08), (2.2, 2.4, -.08), (2.2, 3.0, -.08), (.15, 3.0, -.08), 'gl#c9cf7a', lm=6); [k.box(.15 + j * .17, 2.4, -.06, .17 + j * .17, 3.0, -.03, 'mt#3a3a2c', lm=0) for j in range(13)]; [k.box(.15, y, -.06, 2.2, y + .02, -.03, 'mt#3a3a2c', lm=0) for y in (2.42, 2.58, 2.74, 2.9)]; roll(k, 2.45, 1.95, 4.55, 2.65, -.06, '#d2d4d0', box=.28)
        with k.at(2.35, 2.78, .35): k.lathe([(.05, -.06), (.17, -.06), (.17, .06), (.05, .06)], 'mt#2a2a2c', 14)
        k.box(-.1, 3.1, 0, 4.8, 3.24, 1.35, 'stucco#dcd8cc', lm=10, skip='z'); [k.lathe if 0 else ell(k, (a, 3.08, .75), (.13, .05, .13), 'pl#d8d8d0', 10, 5) for a in (1.2, 3.5)]
        with k.at(4.42, 1.25, .02): meters(k, 1)
        for i in range(2): floor_(k, 4.7, 3.24 + i * 3.2, 3.2, [dict(k='balc', out=1.35, rail='balus'), dict(k='win')][i], np.random.default_rng(83 + i), 'stucco#d8cba0', 'stucco#e6dfca')
        k.box(0, 9.64, -9, 4.7, 10.3, 0, 'greywash#d8d0b8', lm=4, skip='y'); sides(k, 4.7, 9.64)
        with k.at(3.3, 0, .95, ry=6): foodstall(k)
    with sside(k, 37.2, z):
        c = 'stucco#cdd3d0'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 5.9, 3.3, c, [(.5, 0, 2.6, 2.6), (3.0, 1.95, 3.6, 2.15)], lm=12); xepgate(k, .5, 0, 2.6, 2.6, -.08, col='#a8a49c'); k.box(3.0, 1.95, -.05, 3.6, 2.15, -.03, 'mt#4a4a44', lm=0); [k.cyl((x, 0, .07), (x, 9.6, .07), .05, 'pl#c8ccc8', n=7) for x in (4.25, 4.42)]; k.box(.3, 0, 0, 2.8, .14, .5, 'concrete#a8a298', lm=8, skip='yz')
        for i in range(2): floor_(k, 5.9, 3.3 + i * 3.2, 3.2, [dict(k='cage', out=1.05, x0=.3, x1=3.9, rm='mt#8a948e', wash=1, pots=1), dict(k='win', w=1.2)][i], np.random.default_rng(87 + i), 'stucco#c8d2ce', 'stucco#dce0dc')
        k.box(0, 9.7, -9, 5.9, 10.3, 0, 'greywash#cfd0c8', lm=4, skip='y'); sides(k, 5.9, 9.7, 'greywash#ccd2cc'); slope(k, [(-.1, 9.4, 1.4), (4.1, 9.4, 1.4), (4.1, 10.2, 0), (-.1, 10.2, 0)], 'tin#4a8a80', 6)
    with sside(k, 41.6, z):                                                      # low and old: a tiled lip with flower pots, clothes for sale or drying under a blue sheet
        c = 'ochrewall#e8d0b0'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.4, 3.0, c, [(.9, 0, 3.6, 2.35)], lm=12)
        with k.at(0, 0, -.1): inside(k, .9, 3.6, 2.35, 3., np.random.default_rng(91), 'greywash#c8bca8', 'oldcement#a8a094', 'none')
        [k.box(1.2 + j * .15, 1.05 + .3 * (j % 3 == 0), .05, 1.26 + j * .15, 1.92, .45, 'cl#' + q, lm=0) for j, q in enumerate(('2c2c34', '3a3a48', '23232a', '4a5a72', '5a3a3a', '2a3a4a', '6a6a72', '2f2f36', '3a2a2a', '4a4a58', '26262c', '3a4a5a'))]; k.cyl((1.0, 1.93, .25), (3.2, 1.93, .25), .014, 'me#a0a2a4', n=5)
        k.box(-.1, 2.95, 0, 4.5, 3.1, 1.0, 'concrete#b0a494', lm=8, skip='z'); slope(k, [(-.1, 2.98, 1.12), (4.5, 2.98, 1.12), (4.5, 3.22, .72), (-.1, 3.22, .72)], 'scales', 10); g = np.random.default_rng(92); [pot_plant(k, x, 3.1, .5, g) for x in np.arange(.4, 3.4, .42)]; [ell(k, (g.uniform(.3, 3.4), 3.55 + g.uniform(0, .2), .5 + g.uniform(-.15, .2)), (.03, .03, .03), 'mt#d2322a', 6, 4) for _ in range(26)]
        k.sheet(lambda u, v: np.array([-.4 + 4.2 * u, 2.85 - .25 * u - .35 * v - .25 * np.sin(np.pi * u) * v, .05 + 1.9 * v + .4 * u]), 10, 4, 'cloth2#3a4a8a', lm=8); k.box(.0, 3.1, -.6, 4.4, 5.9, -.5, 'tin#4f9088', lm=6); k.box(.0, 3.1, -7, 4.4, 5.9, -.6, 'greywash#cfc6b4', lm=4, skip='y'); sides(k, 4.4, 3.05, 'ochrewall#e0ccb0', 7); slope(k, [(-.2, 5.7, .2), (4.6, 5.7, .2), (4.6, 6.6, -7), (-.2, 6.6, -7)], 'tin#5a948a', 5)
        with k.at(.45, 0, .5): table(k, .8, .5, .7, 'pl#9a3a2c', 'mt#5a3a2c')
    with sside(k, 47.6, z):                                                      # pink, granite posts, a glazed shop under a rounded lip
        p, t, gr = 'stucco#e2a596', 'stucco#c97f68', 'granite#b98070'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 6.0, 3.5, 'stucco#cfcfc6', [(.55, 0, 5.4, 2.55)], lm=12); ground_glass(k, .55, 5.4, 2.55); [k.box(a, 0, 0, a + .5, 2.9, .10, gr, lm=12) for a in (.02, 5.45)]
        a = np.linspace(0, np.pi / 2, 7); P = [(2.62 + .55 * np.sin(q), .12 + .55 * (1 - np.cos(q)) + .0) for q in a]; k.net(np.array([[(x, 2.62 + .62 * np.sin(q), .16 + .50 * (1 - np.cos(q)) + .1) for x in np.linspace(.3, 5.7, 7)] for q in a]), 'stucco#d2d3cc', lm=8); k.box(-.05, 3.3, 0, 6.05, 3.55, .9, t, lm=8, skip='z')
        for i in range(3):
            y = 3.55 + i * 3.2; k.box(-.05, y, -.0, 6.05, y + 1.0, .85, p, lm=8, skip='z', mats={'Y': 'concrete'}); [k.box(-.05, y + .2 + j * .22, .85, 6.05, y + .22 + j * .22, .865, t, lm=0) for j in range(3)]; floor_(k, 6.0, y, 3.2, dict(k='balc', out=0, dc='mt#7a4a34'), np.random.default_rng(95 + i), p, 'stucco#efd4c8')
        k.box(0, 13.15, -9, 6.0, 13.8, 0, p, lm=4, skip='y'); sides(k, 6.0, 13.15, 'greywash#d8c8bc', 9, which='r'); skin(k, [(0, 0, 0), (0, 0, -9), (0, 13.15, -9), (0, 13.15, 0)], None, (-9, 5, -4), p, 5)
        with k.at(.08, 1.95, .11): SG.put(k, 'ngach', 0, 0, 0, w=.4, lm=0, thick=.006)
    with k.at(50.9, 0, 5.0): tube_block(k, 0, 0, 8, 7, 9.8, 'stucco#dcc27e'); 
def ground_glass(k, x0, x1, y1):
    k.quad((x0, .14, -.12), (x1, .14, -.12), (x1, y1, -.12), (x0, y1, -.12), 'gl#39483f', lm=8); m = 'mt#b8924a'; frame(k, x0, .02, x1, y1, -.06, .07, m); [k.box(x0 + (x1 - x0) * i / 5 - .03, .05, -.12, x0 + (x1 - x0) * i / 5 + .03, y1, -.06, m, lm=0) for i in range(1, 5)]; k.box(x0, 1.0, -.12, x1, 1.05, -.06, m, lm=0); k.box(x0, 2.1, -.12, x1, 2.16, -.06, m, lm=0); k.box(x0 - .1, 0, 0, x1 + .1, .14, .3, 'granite#b98070', lm=8, skip='yz')
def tube_block(k, x0, z0, x1, z1, h, c):
    """a plain neighbour with windows north and west"""
    block(k, x0, z0, x1, z1, 0, h, c, lm=5, par=.7)
    for y in (4.2, 7.3):
        for x in (1.2, 4.4): k.quad((x + 1.5, y, z0 - .01), (x, y, z0 - .01), (x, y + 1.5, z0 - .01), (x + 1.5, y + 1.5, z0 - .01), 'gl#39464c', lm=4); 
        for z in (1.4, 4.4): k.quad((x0 - .01, y, z), (x0 - .01, y, z + 1.4), (x0 - .01, y + 1.5, z + 1.4), (x0 - .01, y + 1.5, z), 'gl#39464c', lm=4)
    k.quad((x0 + 3.2, .05, z0 - .02), (x0 + .4, .05, z0 - .02), (x0 + .4, 2.7, z0 - .02), (x0 + 3.2, 2.7, z0 - .02), 'roller#b8bcba', lm=8)
def foodstall(k):
    table(k, 1.0, .65, .70, 'pl#b5653a', 'mt#4a3a30'); k.box(-.38, .70, -.2, .12, .73, .2, 'steelm', lm=0); g = np.random.default_rng(3); [ell(k, (g.uniform(-.33, .08), .75, g.uniform(-.15, .15)), (.05, .02, .014), 'mt#6a3220', 6, 4) for _ in range(24)]; k.cyl((.30, .70, -.05), (.30, .88, -.05), .035, 'gl#d2501e', n=9); k.cyl((.30, .88, -.05), (.30, .94, -.05), .014, 'gl#c8321e', n=7); k.box(.10, .70, .08, .28, .78, .24, 'pl#e8ecec', lm=0)
    with k.at(.95, 0, -.1): k.lathe([(1e-3, 0), (.24, 0), (.25, .48), (.27, .5), (.22, .5), (1e-3, .42)], 'mt#2f4a40', 16)
def stuff14(k, SG):
    """bikes, stalls, wires, flags: what stood about on 1 March 2014"""
    with here_bikes(k): pass
    # overhead: the bundles of cable from post to post and along the fronts
    with north(k):
        A = [(4.05, 6.6, -30.7), (4.1, 6.4, -27.4), (4.0, 6.0, -18.5), (4.15, 6.2, -9.0), (4.4, 6.4, 3.1)]
        for i, (a, b) in enumerate(zip(A[:-1], A[1:])): wires(k, a, b, 10, .55, .013, .34, i + 3)
        for i, (y, z0, z1) in enumerate(((5.4, -30.7, -34.), (5.2, -27.4, -20.), (5.6, -18.5, -13.), (5.3, -9., -5.))): wires(k, (4.05, y, z0), (.3, y - .3, z1), 4, .4, .009, .15, i + 20)
        for L, s in ((18.0, 1), (12.5, -1)): flagstaff(k, 4.0 if s > 0 else .9, 4.4, -L, s)
    with north(k): slamp(k, 4.05, 7.1, -30.7, -1, .1); slamp(k, 4.35, 7.0, 3.1, -1, -.25)
    with north(k): slamp(k, 4.55, 5.9, -13.0, -1, 0, .7)
    slamp(k, 31.5, 5.6, 5.4, 0, -1, .7)
    P = [(51.6, 6.4, 2.4), (45.6, 5.6, 4.6), (38.6, 5.2, 4.6), (31.6, 4.8, 4.3), (25.8, 4.3, 4.4)]
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])): wires(k, a, b, 13, .5, .014, .30, i + 40)
    wires(k, (31.6, 4.8, 4.3), (29.8, 4.6, .1), 4, .3, .008, .12, 61); wires(k, (38.6, 5.2, 4.6), (36.0, 5.0, -.4), 4, .4, .008, .12, 62)
    for x, z in ((34.4, 4.1), (29.9, 3.9)): flagstaff(k, x, 4.5, z, 1, down=True)
def flagstaff(k, x, y, z, s, down=False):
    d = np.array([s * .5, .8, 0]); p = np.array([x, y, z]); k.cyl(tuple(p), tuple(p + d * 1.2), .012, 'mt#8a6a4a', n=4); q = p + d * 1.15
    k.net(np.array([[q + [-s * .16 * v + .10 * np.sin(u * 5) * (1 - v), -.95 * u - .1, .55 * v + .07 * np.sin(u * 7 + v * 2)] for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)]), 'flag', lm=8, uv=np.array([[(1 - u, v) for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)]))
@contextmanager
def here_bikes(k):
    for x, z, a, c, kd in ((28.6, .9, 118, '#2a3a5a', 'wave'), (29.9, .95, 104, '#23252a', 'wave'), (35.6, .55, 28, '#e4e6e4', 'scooter'), (38.8, 4.2, 200, '#c8a028', 'wave'), (40.9, 3.9, 150, '#1c2c5a', 'scooter'), (44.9, .75, 186, '#b8242a', 'wave')):
        with k.at(x, 0, z, ry=a): moto(k, c, kd)
    with north(k):
        for x, L, a, c, kd in ((3.55, 31.0, 100, '#15508a', 'scooter'), (3.5, 29.5, 102, '#1f3a34', 'wave'), (.75, 21.9, 250, '#2f3436', 'scooter'), (.7, 6.4, 262, '#8a1a1c', 'wave'), (.75, 4.9, 268, '#23252a', 'wave'), (.8, 34.6, 20, '#ece8dc', 'wave')):
            with k.at(x, 0, -L, ry=a): moto(k, c, kd)
        for x, L in ((3.7, 6.5),):
            with k.at(x, 0, -L, ry=80): xe_cycle(k)
    with k.at(33.4, 0, .15, ry=8): xe_cycle(k, 'me#2a5a9a')
    with k.at(43.6, 0, .55, ry=2): k.box(-.9, .42, -.2, .9, .50, .2, 'mt#4a4642', lm=8); [k.box(q - .03, 0, -.17, q + .03, .42, .17, 'mt#4a4642', lm=0) for q in (-.8, .8)]                                 # the carpenter's bench under the window
    with north(k), k.at(1.35, 0, -33.0, ry=90): stall(k, None)
    with north(k):
        k.sheet(lambda u, v: np.array([-.1 + 3.4 * v, 3.35 - .75 * v - .22 * np.sin(np.pi * v) - .10 * np.sin(np.pi * u), -28.6 - 6.4 * u]), 12, 8, 'awn#e8c8c8', lm=12)
        k.sheet(lambda u, v: np.array([4.5 - 1.9 * v, 3.0 - .35 * v - .2 * np.sin(np.pi * v), -31.6 - 4.2 * u]), 8, 5, 'cloth2#3a3066', lm=8)
        for i, (x, L) in enumerate(((3.95, 33.3), (3.8, 34.5))):
            with k.at(x, 0, -L): table(k, .75, .5, .5, 'pl#2a62b0', 'pl#2a62b0'); [stool_at(k, a, b, '#b8322a') for a, b in ((-.55, .05), (.5, -.1), (0, .5))]
    yield
from xe import cycle as xe_cycle
def lane14(k, SG): ground14(k, '14'); gate(k, SG, '14'); north_row14(k, SG); west14(k, SG); mouth14(k, SG); east14(k, SG); south14(k, SG); stuff14(k, SG)
def lane98(k, SG):
    """the same plots some fifteen years earlier: lower, limewashed, wooden shutters, few boards"""
    ground14(k, '98'); gate(k, SG, '98'); O = dict(top='pitch', tank_=False); W2 = [dict(k='shut', dc='mt#3a6a52'), dict(k='win', fr='mt#8a7a5a', gr='mt#4a4a44')]; B2 = [dict(k='balc', rail='solid', dc='mt#3a6a52'), dict(k='win', fr='mt#8a7a5a')]
    for x0, w, fl, col, gk, z, up, s in ((22.6, 4.0, 2, '#e6dfca', 'door', -.45, B2, 1), (26.6, 2.8, 2, '#dcc99a', 'door', -.35, W2, 2), (29.4, 2.7, 1, '#d8d2c0', 'goods', -1.05, W2, 3), (32.1, 2.8, 2, '#cfd6c8', 'door', -1.65, B2, 4), (34.9, 2.9, 2, '#e2c08a', 'door', -1.65, W2, 5), (37.8, 5.0, 1, '#d8ceb4', 'door', -.95, W2, 6), (42.8, 4.4, 2, '#e4cf96', 'door', -.5, B2, 7)):
        with nside(k, x0, z): tube(k, w, 9, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    for x1, w, fl, col, gk, up, s in ((31.3, 4.7, 1, '#d8cc9e', 'goods', W2, 11), (37.2, 5.9, 2, '#cdd2c4', 'door', B2, 12), (41.6, 4.4, 1, '#dcc6a0', 'door', W2, 13), (47.6, 6.0, 2, '#e2b89a', 'goods', B2, 14)):
        with sside(k, x1, 5.45): tube(k, w, 9, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    with north(k):
        with west(k, 0, 36):
            for a, w, fl, col, gk, up, s in ((0, 7.6, 2, '#e4cf96', 'door', W2, 21), (7.6, 8.6, 2, '#dcd6c0', 'door', B2, 22), (16.2, 4.5, 2, '#d8dcd2', 'door', W2, 23), (20.7, 3.9, 1, '#e0c49a', 'goods', W2, 24), (24.6, 7.2, 2, '#b9b6aa', 'door', B2, 25), (31.8, 4.0, 2, '#c4c0b2', 'none', W2, 26)):
                with k.at(a, 0, 0):
                    if gk == 'none': k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), w, 6.8, 'greywash#cfc8b8', [(1.0, 0, 2.4, 1.95)], lm=10); k.quad((1.0, 0, -.16), (2.4, 0, -.16), (2.4, 1.95, -.16), (1.0, 1.95, -.16), 'greywash#a8a090', lm=6)
                    else: tube(k, w, 8, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(x0=w * .5 - 1.1, x1=w * .5 + 1.1, dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
        with k.at(0, 0, -35.8, ry=180): tube(k, 4.6, 9, 2, '#d8cda8', '#e8e0cc', 'goods', 3.4, 3.2, B2, seed=131, SG=SG, sign='hd98', **O)
        old = 'greywash#c9c2b4'
        with east(k, 4.6, 36.0): k.panel((4.0, 0, 0), (1, 0, 0), (0, 1, 0), 10.3, 6.0, old, [(5.6, .15, 6.6, 2.35), (.6, 4.0, 1.7, 5.3), (7.2, 3.9, 8.2, 5.2)], lm=10); [window(k, a, b, a + w_, b + h_, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a, b, w_, h_ in ((4.6, 4.0, 1.1, 1.3), (11.2, 3.9, 1., 1.3))]; _lf(k, 9.62, .96, 2.15); [k.box(q - .12, 0, .2, q + .12, 7.6, .44, 'concrete#a29888', lm=10) for q in (5.2,)]
        with k.at(17.2, 0, -32.0, ry=180):
            for a, w, fl, col, gk, up, s in ((0, 6.9, 1, '#d8c69a', 'door', W2, 61), (6.9, 5.7, 2, '#dcd6c0', 'door', B2, 62)):
                with k.at(a, 0, 0): tube(k, w, 10.2, fl, col, '#e8e0cc', gk, 3.4, 3.1, up, seed=s + 100, wall='limewhite', gq=dict(x0=w * .5 - 1.2, x1=w * .5 + 1.2, dc='mt#7a4a30' if s % 2 else 'mt#3f6a54'), par=0, **O)
        with k.at(4.6, 0, -21.7): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 12.6, 4.2, old, lm=8)
        for L1, w, fl, col, gk, up, s in ((19.7, 4.0, 2, '#e2dccb', 'door', B2, 41), (15.7, 5.6, 2, '#e0c07a', 'door', W2, 42), (10.1, 5.6, 1, '#d8c69a', 'door', W2, 43)):
            with east(k, 4.6, L1): tube(k, w, 8, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
        with k.at(4.6, 0, -19.7, ry=180), k.at(-13, 0, 0): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 13, 4.6, 'limewhite#d8d0bc', [(3., 0, 4.6, 2.3), (7.6, 0, 8.6, 2.2)], lm=8); [_lf(k, a, b, 2.2) for a, b in ((3.02, .78), (3.8, .78), (7.62, .96))]
        with k.at(4.75, 0, -4.4, ry=-84): tube(k, 7.4, 8, 2, '#d8c69a', '#e8e0cc', 'goods', 3.3, 3.1, B2, seed=151, SG=SG, gq=dict(x0=1.8, x1=5.6), **O)
        for x in (.05, 4.35):
            with k.at(x + .27, 0, -36.2): k.box(-.27, 0, -.27, .27, 2.42, .27, 'limewhite', lm=16, skip='y'); k.box(-.34, 2.42, -.34, .34, 2.58, .34, 'stucco#d8d2c4', lm=8)
        for i, (a, b) in enumerate((((4.05, 6.2, -30.7), (4.1, 6., -14.)), ((4.1, 6., -14.), (4.4, 6., 3.1)))): wires(k, a, b, 4, .6, .010, .25, i + 3)
        with k.at(4.2, 0, -14): k.box(-.11, 0, -.11, .11, 7.4, .11, 'concrete#a29888', lm=10)
        with k.at(4.5, 0, 3.1): k.box(-.12, 0, -.12, .12, 7.4, .12, 'concrete#a29888', lm=10)
        slamp(k, 4.2, 6.6, -14, -1, 0, .8, old=True); slamp(k, 4.5, 6.6, 3.1, -1, -.2, .9, old=True); slamp(k, 4.4, 6.4, -30.8, -1, 0, .9, old=True)
        for x, L, a in ((3.6, 24., 95), (.7, 12., 262), (3.7, 8., 85)):
            with k.at(x, 0, -L, ry=a): xe_cycle(k, 'me#3a4a5a')
        with k.at(.8, 0, -27.5, ry=265): moto(k, '#7a1c22', 'wave')
    with k.at(50.9, 0, 5.0): tube_block(k, 0, 0, 8, 7, 6.4, 'stucco#dcc99a')
    slamp(k, 31.6, 5.4, 5.4, 0, -1, .7, old=True)
    for x, z, h, r_, s_ in ((44.5, 13., 6.5, 2.6, 3), (36., 12.5, 5.8, 2.2, 8)): tree(k, x, z, 0, h, r_, 240, 'broad', .95, seed=s_, trunk=.13)
    for i, (a, b) in enumerate((((51.6, 6., 2.4), (38.6, 5.4, 4.6)), ((38.6, 5.4, 4.6), (26.4, 4.6, 4.4)))): wires(k, a, b, 4, .5, .010, .2, i + 40)
    with k.at(30.6, 0, .6, ry=14): xe_cycle(k)
    with k.at(29.2, 0, 4.4, ry=170): foodstall(k); stool_at(k, -.6, .5, '#8a5a34'); stool_at(k, .3, .6, '#8a5a34')
def shapes(k, SG, era):
    with school.here(k): (lane14 if era == '14' else lane98)(k, SG)
