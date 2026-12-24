"""python3 spots.py out.json : places to look at the city from: on the pavement of known streets, some at each end, looking along them → {name: [x, z, heading]}; and printed as views for sheet4.sh / page.mjs"""
import sys, json, pickle, numpy as np; import ground as G
NAMES = 'Phố Vạn Bảo|Phố Kim Mã|Phố Ngọc Khánh|Phố Vạn Phúc|Phố Liễu Giai|Phố Đội Cấn|Phố Giảng Võ|Phố Núi Trúc|Phố Trần Huy Liệu|Phố Nguyễn Thái Học|Phố Hàng Đào|Phố Hàng Mã|Phố Hàng Bạc|Phố Mã Mây|Phố Lương Văn Can|Phố Cầu Gỗ|Phố Đinh Tiên Hoàng|Phố Hàng Khay|Phố Tràng Tiền|Phố Phan Đình Phùng|Phố Hoàng Diệu|Đường Thanh Niên|Phố Trúc Bạch|Phố Huế|Phố Bà Triệu|Phố Trần Hưng Đạo|Phố Lý Thường Kiệt|Phố Lò Đúc|Phố Tạ Quang Bửu|Đường Láng|Phố Chùa Láng|Phố Thái Hà|Phố Chùa Bộc|Đường Nguyễn Chí Thanh|Phố Trần Duy Hưng|Phố Hoàng Đạo Thúy|Đường Cầu Giấy|Đường Xuân Thủy|Phố Duy Tân|Phố Tôn Thất Thuyết|Đường Lê Đức Thọ|Đường Nguyễn Trãi|Phố Ngụy Như Kon Tum|Phố Nguyễn Tuân|Đường Lạc Long Quân|Phố Xuân Diệu|Phố Kim Liên|Phố Phạm Ngọc Thạch|Phố Thành Công|Phố Nguyễn Hồng'.split('|')
F = pickle.load(open('/home/claude/hn/out/fronts.pkl', 'rb')); W = F['ways']; o = {}
for nm in NAMES:
    k = [i for i, w in enumerate(W) if w['name'].replace('Phố ', '').replace('Đường ', '') == nm.replace('Phố ', '').replace('Đường ', '') and w['kind'] != 'alley' and not w['bridge']]
    if not k: print('no', nm, file=sys.stderr); continue
    c = {i: float(np.hypot(*(W[i]['p'].mean(0) - [1500, 0]))) for i in k}; k = sorted(k, key=lambda i: (c[i] > 5000) * c[i] - min(W[i]['len'], 900)); i = k[0]; q, t = F['q'][i], F['t'][i]; hw, a, b = G.widths(W[i], F['L'][i], F['R'][i])
    for tag, f, sg in (('a', .3, 1), ('b', .7, -1)):
        j = int(len(q) * f); n = np.array([-t[j][1], t[j][0]]) * sg; r = (b if sg > 0 else a)[j]; p = q[j] + n * min(hw + 1.3, (hw + r) / 2); d = t[j] * sg; o[f'{nm.split(" ", 1)[1]} {tag}'] = [round(float(p[0]), 1), round(float(p[1]), 1), round(float(np.degrees(np.arctan2(d[0], -d[1])) % 360))]
json.dump(o, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print(len(o))
