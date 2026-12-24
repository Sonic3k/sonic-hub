"""What stands along the streets, by rule where the map has nothing: trees of the street's own kind, poles with their wires, lamps. → rows (x, z, …) of a square"""
import json, os, numpy as np, zlib; D = '/home/claude/hn/data/'
# kinds of tree: 0 xà cừ (khaya: huge, grey, high) 1 sấu (dracontomelon: tall, dense, round) 2 bàng (terminalia: tiers) 3 bằng lăng (small, vase) 4 phượng (flame tree: wide, flat) 5 hoa sữa (alstonia: tiers of whorls) 6 sao đen (hopea: a straight tall column) 7 liễu (willow) 8 lộc vừng 9 cau vua / palm 10 muồng / keo (light, feathery) 11 bồ đề / đa (banyan)
KIND = {'Phan Đình Phùng': 1, 'Hoàng Diệu': 0, 'Nguyễn Thái Học': 0, 'Kim Mã': 0, 'Điện Biên Phủ': 1, 'Trần Phú': 1, 'Trần Hưng Đạo': 1, 'Lý Thường Kiệt': 1, 'Hai Bà Trưng': 1, 'Bà Triệu': 1, 'Hàng Bài': 1, 'Phố Huế': 3, 'Quang Trung': 5, 'Nguyễn Du': 5, 'Lò Đúc': 6, 'Thanh Niên': 4, 'Hoàng Hoa Thám': 0, 'Láng': 0, 'Nguyễn Trãi': 0, 'Nguyễn Chí Thanh': 5, 'Liễu Giai': 3, 'Văn Cao': 3, 'Đội Cấn': 1, 'Giảng Võ': 0, 'Ngọc Khánh': 3, 'Trần Duy Hưng': 10, 'Lê Duẩn': 0, 'Giải Phóng': 0, 'Đại Cồ Việt': 0, 'Tràng Thi': 1, 'Tràng Tiền': 1, 'Đinh Tiên Hoàng': 8, 'Hàng Khay': 8, 'Lê Thái Tổ': 8, 'Lê Hồng Phong': 0, 'Chùa Một Cột': 0, 'Hùng Vương': 1, 'Bắc Sơn': 0, 'Độc Lập': 11, 'Quán Thánh': 1, 'Cửa Bắc': 1, 'Phó Đức Chính': 1, 'Thụy Khuê': 3, 'Xuân Thủy': 0, 'Cầu Giấy': 0, 'Hồ Tùng Mậu': 0, 'Phạm Hùng': 10, 'Tây Sơn': 0, 'Tôn Đức Thắng': 1, 'Nguyễn Lương Bằng': 0, 'Cát Linh': 0, 'Tố Hữu': 10, 'Lê Văn Lương': 10, 'Láng Hạ': 3, 'Thái Hà': 3, 'Chùa Bộc': 0, 'Phạm Ngọc Thạch': 3, 'Trường Chinh': 0, 'Ngọc Hà': 1, 'Vạn Bảo': 1, 'Vạn Phúc': 3, 'Núi Trúc': 3, 'Trần Huy Liệu': 2, 'Nam Cao': 2, 'Sơn Tây': 1, 'Ông Ích Khiêm': 1, 'Lê Trực': 1, 'Hàng Đậu': 1, 'Yên Phụ': 4, 'Trần Nhật Duật': 1, 'Trần Quang Khải': 1, 'Trần Khánh Dư': 0, 'Ngô Quyền': 1, 'Lý Thái Tổ': 1, 'Phan Chu Trinh': 1, 'Lê Thánh Tông': 1, 'Nguyễn Khuyến': 1}
KIND.update(json.load(open(D + 'species.json'))) if os.path.exists(D + 'species.json') else None
# how much of each street lay under trees, read off the picture from the air of 13/6/2013 (its mean of Trần Phú takes in the piece that was houses then)
CANOPY = {**json.load(open(D + 'canopy.json')), 'Trần Phú': .5} if os.path.exists(D + 'canopy.json') else {}
bare = lambda name: name.replace('Phố ', '').replace('Đường ', '').replace('Đại lộ ', '')
def kind_of(name):
    n = bare(name)
    if n in KIND: return KIND[n]
    return int(np.array([1, 1, 2, 3, 3, 2, 0, 5])[zlib.crc32(n.encode()) % 8])
SIZE = {0: (15, 20), 1: (11, 16), 2: (7, 11), 3: (5, 7.5), 4: (7, 10), 5: (10, 14), 6: (16, 23), 7: (6, 9), 8: (6, 9), 9: (9, 13), 10: (7, 11), 11: (13, 18)}
def along(o, q, t, hw, a, b, L, R, mapped, busy):
    """trees and poles of one way, all along it: a, b: how far its walks reach (left, right); mapped: the map's own trees near it; busy(x, z): is that spot taken (road, house)"""
    rng = np.random.default_rng(o['id'] % 2 ** 32); n = np.stack([-t[:, 1], t[:, 0]], 1); T, S = [], []
    m = len(q)
    if a is None:                                                                      # an alley: poles hard against the houses of one side, with their lamp and their tangle of wires
        if o['bridge'] or o['tunnel'] or m < 14: return T, S
        sg, F = ((1, R), (-1, L))[o['id'] % 2]; s = rng.uniform(5, 11); run = int(rng.integers(1, 250))
        while s < m - 2:
            i = int(s); s += 23. * rng.uniform(.9, 1.15); d = float(F[0][i]) if F[2][i] == 0 else hw + .5; p = q[i] + n[i] * sg * np.clip(d - .22, hw - .15, hw + .8); S.append((*p, 2, np.degrees(np.arctan2(-n[i][0] * sg, n[i][1] * sg)) % 360, run))
        return T, S
    sp = kind_of(o['name']) if o['name'] else None; shade = CANOPY.get(bare(o['name']), .15); some, tall = min(.97, shade * 1.9), .82 + .5 * min(shade, .6)
    for d, sg, F in ((a, -1, L), (b, 1, R)):
        c = F[2]; w = d - hw
        if sp is not None and o['kind'] != 'alley' and not o['bridge']:
            step = 8.5 if o['kind'] == 'big' else 7.5 if o['kind'] == 'mid' else 9.; s = rng.uniform(2, step)
            while s < m - 1:
                i = int(s); s += step * rng.uniform(.75, 1.5)
                if w[i] < 1.5 or c[i] == 2 or rng.random() > some: continue
                p = q[i] + n[i] * sg * (hw + .85); 
                if len(mapped) and (np.hypot(*(mapped - p).T) < 5.5).any(): continue
                if busy(p): continue
                k = sp if rng.random() < .8 else int(rng.choice([1, 2, 3, 0])); lo, hi = SIZE[k]; T.append((*p, k, rng.uniform(lo, hi) * tall * (.8 if w[i] < 2.4 and k < 2 else 1.), rng.integers(256)))
    # poles: the small and middling streets' concrete ones in one row, with the wires, on the right where there is room, else on the left; tall steel lamps on both sides of the big ones
    if o['bridge']: return T, S
    big = o['kind'] == 'big'; gap = 32. if big else 28.; sides = ((b, 1, R), (a, -1, L))
    for row in ([(q_,) for q_ in sides] if big else [sides]):
        s = rng.uniform(4, 12); run = int(rng.integers(1, 250))
        while s < m - 1:
            i = int(s); s += 3.5
            for d, sg, F in row:
                if F[2][i] == 2 or d[i] - hw < .7: continue
                p = q[i] + n[i] * sg * (hw + .45)
                if busy(p): continue
                S.append((*p, 1 if big else 0, np.degrees(np.arctan2(-n[i][0] * sg, n[i][1] * sg)) % 360, run)); s += gap * rng.uniform(.9, 1.1) - 3.5; break
    return T, S
