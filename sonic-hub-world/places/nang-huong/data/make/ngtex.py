"""python3 ngtex.py [name …]: the pictures of the lane and the compound, all drawn here"""
import sys, cv2, numpy as np, math; from tex import save, hexc, fbm; from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/ofl/'; LIB = '/usr/share/fonts/truetype/liberation/LiberationSans-'; import os
FN = dict(b=LIB + 'Bold.ttf', r=LIB + 'Regular.ttf', i=LIB + 'BoldItalic.ttf', n='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf', s='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', a=G + 'anton/Anton-Regular.ttf')
FN = {k: (v if os.path.exists(v) else FN['b']) for k, v in FN.items()}
def face(f, s):
    if f != 'n': return ImageFont.truetype(FN[f], s)
    F = ImageFont.truetype(G + 'roboto/Roboto[wdth,wght].ttf', s); F.set_variation_by_axes([{b'Weight': 760, b'Width': 75}.get(a['name'] if isinstance(a['name'], bytes) else a['name'].encode(), a['default']) for a in F.get_variation_axes()]); return F
def text(d, box, t, c, f='b', al='c', k=1.):
    """one line as big as the box lets it be"""
    x, y, w, h = box; s = int(h * 1.4 * k); F = face(f, s); b = d.textbbox((0, 0), t, font=F); q = min(1, w / max(1, b[2] - b[0]), h / max(1, b[3] - b[1]))
    if q < 1: F = face(f, max(6, int(s * q))); b = d.textbbox((0, 0), t, font=F)
    X = x + (w - (b[2] - b[0])) / 2 if al == 'c' else x; d.text((X - b[0], y + (h - (b[3] - b[1])) / 2 - b[1]), t, font=F, fill=c)
B = {}                                                                               # name → its rectangle on the sheet (u0, v0, u1, v1)
def signs():
    W, H = 2048, 1760; im = Image.new('RGB', (W, H), '#888888'); d = ImageDraw.Draw(im); X = [0, 0, 0]
    def board(n, w, h, bg, rows, edge=None, pat=None):
        if X[0] + w > W: X[0] = 0; X[1] += X[2]; X[2] = 0
        x, y = X[0], X[1]; X[0] += w; X[2] = max(X[2], h); d.rectangle([x, y, x + w - 1, y + h - 1], fill=bg); pat and pat(x, y)
        if edge: d.rectangle([x + 5, y + 5, x + w - 6, y + h - 6], outline=edge, width=5)
        for (a, b, c, e), t, col, f, *al in rows: text(d, (x + a * w, y + b * h, c * w, e * h), t, col, f, *al)
        B[n] = [(x + 1.5) / W, 1 - (y + h - 1.5) / H, (x + w - 1.5) / W, 1 - (y + 1.5) / H]
    board('mouth', 1100, 300, '#eef1f4', [((.16, .07, .80, .15), 'KHU VĂN PHÒNG, TT THƯƠNG MẠI VÀ NHÀ Ở', '#26407c', 'n'), ((.17, .27, .78, .40), 'NÀNG HƯƠNG', '#b8432c', 'b'), ((.20, .77, .70, .15), 'SỐ 583 NGUYỄN TRÃI', '#26407c', 'b')])
    board('glasses', 940, 300, '#f1efe8', [((.05, .10, .90, .40), 'KÍNH MẮT', '#a8281e', 'a'), ((.06, .58, .88, .15), 'CẬN · VIỄN · LOẠN · ĐA TRÒNG', '#2a2a2a', 'n'), ((.20, .79, .60, .11), 'đo mắt, cắt kính lấy ngay', '#2a5a3a', 'r')])
    board('film', 480, 400, '#b0241c', [((.05, .05, .90, .40), 'DÁN', '#ece6da', 'a'), ((.05, .47, .90, .16), 'Ô TÔ – XE MÁY', '#ece6da', 'b'), ((.05, .67, .90, .12), 'PHIM CÁCH NHIỆT', '#ffd23a', 'n'), ((.05, .82, .90, .11), 'DÁN NHÀ – KÍNH VĂN PHÒNG', '#ffd23a', 'n')])
    board('fix', 560, 400, '#c0211c', [((.05, .06, .90, .19), 'TRUNG TÂM BẢO DƯỠNG', '#f4efe6', 'n'), ((.05, .29, .90, .24), 'SỬA CHỮA XE MÁY', '#f4efe6', 'b'), ((.08, .59, .84, .12), 'CHUYÊN XE GA – XE SỐ', '#ffe066', 'n'), ((.08, .77, .84, .13), 'THAY DẦU · RỬA XE · VÁ XĂM', '#f4efe6', 'n')])
    board('cloth', 560, 400, '#6e675c', [((.08, .28, .84, .26), 'THỜI TRANG', '#e3dccd', 's'), ((.20, .62, .60, .10), 'NAM – NỮ', '#e3dccd', 'r')], '#8f8778')
    board('elec', 448, 400, '#e3b416', [((.05, .08, .90, .14), 'CỬA HÀNG', '#3a2a10', 'n'), ((.05, .27, .90, .24), 'THIẾT BỊ ĐIỆN', '#a81c14', 'b'), ((.05, .60, .90, .11), 'DÂY · Ổ CẮM · BÓNG ĐÈN', '#1f3f80', 'n'), ((.05, .78, .90, .11), 'BÁN BUÔN – BÁN LẺ', '#1f3f80', 'n')])
    for n, w, bg, a, ca, b, cb, f in (('grocer', 512, '#1f6a3c', 'TẠP HOÁ', '#fff3b0', 'nước ngọt · bia · thuốc lá · gạo', '#ffffff', 'b'), ('photo', 512, '#1d4f9a', 'PHOTOCOPY – IN ẤN', '#ffffff', 'văn phòng phẩm · đóng quyển', '#ffe27a', 'b'), ('hair', 512, '#7a2a5e', 'CẮT TÓC NAM NỮ', '#ffe9f2', 'gội đầu · uốn · nhuộm', '#f5c4dc', 'i'), ('pho', 512, '#f0e6cc', 'PHỞ BÒ – BÚN CHẢ', '#a5221a', 'phục vụ từ 6 giờ sáng', '#4a3a2a', 's'), ('laundry', 512, '#d9eef4', 'GIẶT LÀ LẤY NGAY', '#1c5f8a', 'giặt khô · là hơi', '#1c5f8a', 'b'), ('room', 512, '#f4d53a', 'NHÀ TRỌ', '#b5201a', 'phòng cho thuê · khép kín', '#2a2a2a', 'a'), ('cafe', 512, '#4a2f22', 'CÀ PHÊ', '#f3e0b8', 'cơm văn phòng', '#f3e0b8', 's'), ('keys', 512, '#d8421c', 'SỬA KHOÁ – CẮT CHÌA', '#fff6da', 'mở khoá tại nhà', '#fff6da', 'n'), ('drug', 512, '#e9f3ec', 'HIỆU THUỐC TÂY', '#157a44', 'bán thuốc theo đơn', '#157a44', 'b'), ('phone', 512, '#cf2a22', 'ĐIỆN THOẠI – THẺ CÀO', '#ffffff', 'sửa chữa · mua bán', '#ffe27a', 'b')): board(n, w, 170, bg, [((.04, .12, .92, .46), a, ca, f), ((.10, .68, .80, .19), b, cb, 'r')])
    board('no', 220, 170, '#1a4aa0', [((.08, .16, .84, .28), 'NGÕ 583', '#ffffff', 'b'), ((.08, .56, .84, .20), 'NGUYỄN TRÃI', '#ffffff', 'n')], '#ffffff'); board('ct1', 330, 170, '#e8e2da', [((.1, .16, .8, .68), 'CT1', '#5a4238', 'a')]); board('ct2', 330, 170, '#2c2a29', [((.1, .16, .8, .68), 'CT2', '#d9b46a', 'a')]); board('office', 512, 110, '#8b8680', [((.03, .14, .94, .72), 'VĂN PHÒNG CHO THUÊ', '#3c3a3a', 'b')]); board('tower2', 900, 110, '#2c2a29', [((.03, .12, .94, .76), 'TOÀ NHÀ VĂN PHÒNG CT2', '#d9b46a', 'b')])
    for n, bg, c, t in (('v1', '#b51f1a', '#f6efe0', ('KÍNH', 'THUỐC', 'KÍNH', 'RÂM')), ('v2', '#b51f1a', '#f6efe0', ('RỬA', 'XE', 'THAY', 'DẦU')), ('v3', '#d8a81c', '#a01a14', ('PHÔ', 'TÔ', 'IN', 'ẢNH')), ('v4', '#1d6a3c', '#fff3b0', ('CHÈ', 'KEM', 'NƯỚC', 'MÍA'))): board(n, 110, 340, bg, [((.08, .04 + i * .24, .84, .19), q, c, 'n') for i, q in enumerate(t)])
    for i, t in enumerate(('1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12')): board('n' + t, 90, 70, '#1c3f86', [((.12, .16, .76, .66), t, '#ffffff', 'b')])
    def stop(x, y): d.rectangle([x, y, x + 169, y + 169], fill='#9aa0a0'); d.ellipse([x + 5, y + 5, x + 164, y + 164], fill='#c8201c'); d.rectangle([x + 28, y + 68, x + 141, y + 101], fill='#f4f2ec')
    board('stop', 170, 170, '#9aa0a0', [], pat=stop); board('guard', 340, 110, '#d9dcd8', [((.05, .16, .9, .66), 'BẢO VỆ', '#a8241c', 'b')]); board('park', 512, 110, '#2a5a9a', [((.03, .14, .94, .72), 'XE CƯ DÂN ĐỖ TẠI ĐÂY', '#ffffff', 'n')])
    a = np.asarray(im)[..., ::-1].astype(np.float32); f = fbm(H, W, 12, 16, 511, 4); a = a * (.90 + .14 * f)[..., None]; cv2.imwrite('tex/ngsign.webp', a.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 84]); import json; json.dump(B, open('ngsign.json', 'w')); print('signs', X)
def windows():
    """sixteen windows and doors as they stand in such houses: aluminium, painted shutters, curtains behind, bars before"""
    S = 256; im = np.zeros((S * 4, S * 4, 3), np.float32); r = np.random.default_rng(521)
    def cell(i): y, x = i // 4 * S, i % 4 * S; return im[y:y + S, x:x + S]
    def rect(c, x0, y0, x1, y1, col): cv2.rectangle(c, (int(x0), int(y0)), (int(x1), int(y1)), tuple(float(v) for v in hexc(col)), -1)
    def glass(c, x0, y0, x1, y1, base, cur=None):
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1); h, w = y1 - y0, x1 - x0; g = np.linspace(1.25, .75, h)[:, None] * np.ones(w); f = fbm(h, w, 3, 4, int(r.integers(1e4)), 3); q = hexc(base) * (g * (.8 + .5 * f))[..., None]
        if cur: k = np.sin(np.arange(w) * .55 + 3 * fbm(1, w, 1, 8, 7, 2)[0]) * .10 + .92; q = q * .25 + hexc(cur) * (k[None, :] * np.linspace(.95, .8, h)[:, None])[..., None] * .75
        c[y0:y1, x0:x1] = q
    kinds = [('alu', 2, '#4b565b', '#cfd8d8', '#9a9288'), ('alu', 2, '#39444a', None, '#8c7f72'), ('alu', 3, '#46545a', '#8fb0a8', '#cfd0cc'), ('alu', 2, '#2c363b', '#c8b48a', '#7d6f64'), ('louv', 2, '#6a3f2a', None, '#5a3322'), ('louv', 2, '#4a6a58', None, '#3c5648'), ('louv', 4, '#5d3a28', None, '#4c2e20'), ('wood', 2, '#3a4246', '#d8c8a0', '#6e452e'), ('wood', 4, '#30383c', None, '#7a5236'), ('barsh', 2, '#3a4448', '#dfd8c4', '#8e9698'), ('barsh', 3, '#323c40', None, '#c9cdcc'), ('door', 2, '#6e452e', None, '#5a3724'), ('door', 1, '#8a9094', None, '#70787c'), ('doorg', 2, '#38444a', '#b8c4be', '#c9cdcc'), ('off', 3, '#5d7376', '#dfe8e6', '#7a746c'), ('off', 4, '#42565a', '#c4d4d0', '#7a746c')]
    for i, (kd, n, base, cur, fr) in enumerate(kinds):
        c = cell(i); c[:] = hexc(fr) * .92; m = 12; w = (S - 2 * m) / n
        for j in range(n):
            x0, x1 = m + j * w + (0 if j == 0 else 4), m + (j + 1) * w - (0 if j == n - 1 else 4)
            if kd in ('alu', 'wood', 'barsh', 'off', 'doorg'): glass(c, x0, m, x1, S - m, base, cur if (j + i) % 3 != 1 or n > 3 else None); kd in ('alu', 'off') and rect(c, x0, m + (S - 2 * m) * .26, x1, m + (S - 2 * m) * .26 + 7, fr)
            if kd == 'louv':
                rect(c, x0, m, x1, S - m, base)
                for y in range(m + 14, S - m - 14, 9): cv2.line(c, (int(x0 + 10), y), (int(x1 - 10), y), tuple(float(v) for v in hexc(base) * .52), 3); cv2.line(c, (int(x0 + 10), y + 4), (int(x1 - 10), y + 4), tuple(float(v) for v in hexc(base) * 1.25), 2)
            if kd == 'wood':
                for y in (.33, .66): rect(c, x0, m + (S - 2 * m) * y - 4, x1, m + (S - 2 * m) * y + 4, fr)
            if kd == 'door':
                rect(c, x0, m, x1, S - 2, base)
                for a, b in ((.06, .34), (.40, .66), (.72, .95)): y0, y1 = m + (S - m) * a, m + (S - m) * b; rect(c, x0 + 14, y0, x1 - 14, y1, fr); cv2.rectangle(c, (int(x0 + 20), int(y0 + 6)), (int(x1 - 20), int(y1 - 6)), tuple(float(v) for v in hexc(base) * 1.12), 3)
        if kd == 'barsh':
            for x in range(m + 10, S - m, 19): cv2.line(c, (x, m), (x, S - m), tuple(float(v) for v in hexc('#b8bcbc')), 3)
            for y in (.2, .5, .8): cv2.line(c, (m, int(S * y)), (S - m, int(S * y)), tuple(float(v) for v in hexc('#b8bcbc')), 3)
    save('ngwin', im, 86)
def backs():
    """the wall at the back of a balcony, four of them: a door and a window, sliding panes"""
    w = cv2.imread('tex/ngwin.webp')[..., ::-1].astype(np.float32); S = 256; cell = lambda i: w[i // 4 * S:i // 4 * S + S, i % 4 * S:i % 4 * S + S]; W, H = 512, 512; o = np.zeros((H * 2, W * 2, 3), np.float32); wl = [hexc(q) for q in ('e6dac6', 'dfe0da', 'e8dfcc', 'd9d2c4')]
    def lay(im, i, x0, y0, x1, y1): im[y0:y1, x0:x1] = cv2.resize(cell(i), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    for j, rows in enumerate((((13, 40, 142, 200, 512), (1, 250, 142, 470, 360)), ((14, 60, 130, 452, 505),), ((11, 312, 142, 470, 512), (3, 40, 142, 262, 360)), ((15, 90, 130, 422, 505),))):
        im = np.full((H, W, 3), wl[j]) * (.90 + .16 * fbm(H, W, 5, 5, 580 + j, 3))[..., None]; [lay(im, *r) for r in rows]; im[:26] *= .8; o[j // 2 * H:j // 2 * H + H, j % 2 * W:j % 2 * W + W] = im
    save('ngback', o, 84)
def goods():
    """what an open shop shows on its shelves, four walls of it: clothes on rails, tins and packets, tyres and bottles of oil, glasses in cases"""
    S = 512; im = np.zeros((S * 2, S * 2, 3), np.float32); r = np.random.default_rng(531); P = ('b8433a', 'd8a83a', '3a6aa0', '4f8a58', 'e6e0d2', '7a4a82', 'c86a8a', '2c343c', '8a9aa4', 'd4703a', 'f0e6b0', '5aa0a8')
    a = im[:S, :S]; a[:] = hexc('4a443e')
    for row in (30, 270):
        x = 14; cv2.line(a, (8, row), (S - 8, row), tuple(float(v) for v in hexc('b8bcc0')), 5)
        while x < S - 40: w = r.integers(16, 34); h = r.integers(130, 205); c = hexc(P[r.integers(12)]) * r.uniform(.6, 1.1); g = np.linspace(1.1, .7, w)[None, :, None] * np.linspace(1.05, .85, h)[:, None, None]; a[row + 6:row + 6 + h, x:x + w] = c * g; x += w + r.integers(0, 5)
    a = im[:S, S:]; a[:] = hexc('3c3a36')
    for y in range(0, S, 64):
        x = 6
        while x < S - 30: w = r.integers(14, 40); h = r.integers(26, 52); c = hexc(P[r.integers(12)]) * r.uniform(.7, 1.15); w = min(w, S - x); a[y + 56 - h:y + 56, x:x + w] = c * np.linspace(1.1, .8, w)[None, :, None]; a[y + 56 - h // 2 - 4:y + 56 - h // 2 + 4, x + 3:x + w - 3] = hexc('ece8dc') * .9; x += w + 2
        a[y + 56:y + 64] = hexc('b8b2a4')
    a = im[S:, :S]; a[:] = hexc('54504a')
    for y in range(40, S, 118):
        for x in range(46, S, 88): cv2.circle(a, (x, y), 40, tuple(float(v) for v in hexc('1c1d1f')), 20); cv2.circle(a, (x, y), 28, tuple(float(v) for v in hexc('9aa0a4')), 2)
        a[y + 52:y + 58] = hexc('a8a296')
    a = im[S:, S:]; a[:] = hexc('d8d8d2')
    for y in range(20, S, 60):
        for x in range(14, S - 50, 62): cv2.ellipse(a, (x + 12, y + 18), (13, 10), 0, 0, 360, tuple(float(v) for v in hexc(P[r.integers(12)]) * .5), 3); cv2.ellipse(a, (x + 40, y + 18), (13, 10), 0, 0, 360, tuple(float(v) for v in hexc('2a2c30')), 3); cv2.line(a, (x + 25, y + 16), (x + 28, y + 16), tuple(float(v) for v in hexc('2a2c30')), 3)
        a[y + 40:y + 44] = hexc('a4b4b8')
    save('nggoods', im, 84)
def grounds():
    S = 1024; f = lambda a, b, s, o=4: fbm(S, S, a, b, s, o)
    # the pavement before the towers: small grey blocks laid in bond, darker joints (2.4 m)
    def blocks(c, j, seed, bw=16, bh=32, var=.12):
        r = np.random.default_rng(seed); y, x = np.mgrid[0:S, 0:S]; h, w = S // bw, S // bh; yy = y * bw // S; xx = (x + (yy % 2) * h // 2); X = xx % S * bh // S; jo = ((y % h) < 3) | ((xx % w) < 3) if False else ((y % (S // bw)) < 3) | ((xx % (S // bh)) < 3); T = r.uniform(1 - var, 1 + var, (bw, bh + 1)); im = hexc(c) * T[yy, X][..., None]; im[jo] = hexc(j); return im * (.90 + .2 * f(6, 6, seed + 1))[..., None]
    save('yardpave', blocks('b9b4ac', '#8a857d', 541, 24, 12), 82); save('pinkpave', blocks('b98c80', '#8c6a62', 543, 20, 20), 82)
    a = np.full((S, S, 3), hexc('959086')) * (.90 + .11 * f(5, 5, 545, 5) + .10 * f(48, 48, 546, 3))[..., None]; r = np.random.default_rng(6); [cv2.polylines(a, [np.cumsum(np.vstack([[r.uniform(0, S), r.uniform(0, S)], r.normal(0, 26, (14, 2)) + r.normal(0, 14, 2)]), 0).astype(np.int32)], False, tuple(float(v) for v in hexc('6e6a62')), 2, cv2.LINE_AA) for _ in range(9)]; a[:4] = a[:4] * .6; a[S // 2:S // 2 + 4] *= .6; save('lanecon', a, 82)
    q = cv2.imread('/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/asphalt.webp'); q = cv2.resize(q, (640, 640), interpolation=cv2.INTER_AREA); cv2.imwrite('tex/asph.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 72])
    # the offices' stone: slabs of grey granite, 0.9 by 0.6 m, each a little its own
    r = np.random.default_rng(547); W, H = 1024, 683; g = r.normal(0, 1, (H, W)).astype(np.float32); g = g * .6 + cv2.GaussianBlur(g, (0, 0), 1.4) * 1.8; im = np.full((H, W, 3), hexc('9b9690')) * (1 + .055 * g)[..., None]; T = r.uniform(.93, 1.07, (4, 4)); im = im * np.kron(T, np.ones((H // 4 + 1, W // 4)))[:H, :W, None]
    for i in range(4): im[int(i * H / 4):int(i * H / 4) + 2] *= .62; im[:, int(i * W / 4):int(i * W / 4) + 2] *= .66
    save('podium', im, 80); im = np.full((256, 512, 3), hexc('8e5f4c')); g = r.normal(0, 1, (256, 512)).astype(np.float32); g = g * .6 + cv2.GaussianBlur(g, (0, 0), 1.2) * 1.8; im = im * (1 + .07 * g)[..., None]; im[:2] *= .6; im[:, :2] *= .6; save('stepst', im, 80)
def tiles():
    """glazed floor and wall tiles, two by two in the picture: a faint cloud in each, thin grey joints"""
    S = 512; r = np.random.default_rng(551); im = np.full((S, S, 3), hexc('f2efe8')) * (.955 + .09 * fbm(S, S, 14, 14, 552, 4))[..., None]; T = r.uniform(.985, 1.015, (2, 2)); im = im * np.kron(T, np.ones((S // 2, S // 2)))[..., None]
    for q in (0, S // 2): im[q:q + 3] *= .74; im[:, q:q + 3] *= .74
    save('tile_', im, 84)
def rails():
    """what fills an iron railing half a metre wide: upright bars; crossed ones. What lies between is clear"""
    S = 256
    for n, x in (('rails', False), ('railx', True)):
        a = np.zeros((S, S), np.float32)
        if x: [cv2.line(a, p, q, 1., 9, cv2.LINE_AA) for p, q in (((0, 0), (S // 2, S)), ((S // 2, S), (S, 0)), ((0, S), (S // 2, 0)), ((S // 2, 0), (S, S)))]
        else: [cv2.rectangle(a, (int(S * (i + .5) / 4) - 4, 0), (int(S * (i + .5) / 4) + 4, S), 1., -1) for i in range(4)]
        im = np.full((S, S, 3), 235, np.float32); save(n, np.dstack([im, a * 255]), 80)
def copies():
    for n in ('stucco', 'clay', 'clay_n'): open(f'tex/{n}.webp', 'wb').write(open(f'/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/{n}.webp', 'rb').read())
if __name__ == '__main__':
    for f in sys.argv[1:] or ('signs', 'windows', 'backs', 'goods', 'grounds', 'tiles', 'rails', 'copies'): globals()[f]()
