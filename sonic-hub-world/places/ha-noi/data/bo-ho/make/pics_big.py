"""python3 pics_big.py : what the large houses round the lake wear: shutters, ashlar, the post office's pierced screen and its clock, letters of public houses. All drawn here"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_square import *
if __name__ == '__main__':
    S = 256; s, c = surf(128, S, 'ffffff'); rect(c, 0, 0, 128, S, 'd8d8d8'); [rect(c, 14, y, 100, 7, 'ffffff') or rect(c, 14, y + 7, 100, 4, '8a8a8a') for y in list(range(14, 118, 12)) + list(range(136, 240, 12))]; save('m_shut', grain(arr(s), 4, 1, 1), 82)
    s, c = surf(768, 512, 'b89a5e'); q = np.random.default_rng(3)
    for j in range(4):
        for i in range(-1, 3): x = (i + .5 * (j % 2)) * 256; k = q.uniform(.92, 1.08); c.rectangle(x + 4, j * 128 + 4, 248, 120); c.set_source_rgb(.86 * k, .74 * k, .50 * k); c.fill()
    save('m_ashlar', grain(arr(s), 6, 1.4, 4), 82)
    s, c = surf(512, 512, 'dad9d3')                                                                 # the screen: a net of concrete with small deep openings
    for j in range(6):
        for i in range(6): x, y = i * 85.33, j * 85.33; rect(c, x + 14, y + 16, 58, 52, '33383a'); rect(c, x + 14, y + 16, 58, 12, '55595a'); rect(c, x + 14, y + 60, 58, 8, 'b9b8b2')
    [rect(c, x, 0, 9, 512, 'eceae4') for x in (0, 170, 341)]; save('m_latt', grain(arr(s), 5, 1.2, 5), 82)
    s, c = surf(256, 256, 'e8e6de'); rect(c, 0, 0, 256, 256, '3c4144'); rect(c, 12, 12, 232, 232, 'ece9df')
    for k in range(12): a = k * math.pi / 6; c.save(); c.translate(128, 128); c.rotate(a); rect(c, -6, -104, 12, 30 if k % 3 == 0 else 20, '1c1c1c'); c.restore()
    save('m_clock', arr(s), 86)
    sheet_letters('l_big', [('BƯU ĐIỆN HÀ NỘI', '1c4fa0', 'Fira Sans'), ('BÁCH HOÁ TỔNG HỢP', 'b0201c', 'Fira Sans'), ('TRÀNG TIỀN PLAZA', '7a5a2a', 'Gelasio'), ('NHÀ HÁT LỚN', 'caa040', 'Gelasio'), ('LÝ THÁI TỔ  974 – 1028', 'e0b850', 'Gelasio'), ('BƯU ĐIỆN QUỐC TẾ', 'f4d040', 'Fira Sans', '8a1f1c'), ('THUỶ TẠ', 'b8242a', 'Gelasio'), ('MÚA RỐI NƯỚC THĂNG LONG', '2a4a7a', 'Fira Sans'), ('CUNG THIẾU NHI HÀ NỘI', 'c4281e', 'Fira Sans'), ('QUYẾT TỬ ĐỂ TỔ QUỐC QUYẾT SINH', 'b8241c', 'Fira Sans')])
    s, c = surf(512, 512); unit(c, 0, -145, 512, 657, 'bank', np.random.default_rng(21)); save('s_shopw', grain(arr(s), 4, 1.1, 22), 80); im = cv2.imread(OUT + '/s_terrace.webp'); save('s_terr1', im[:, :300], 80); paving('m_slates', 512, lambda c, S, q: ngoi(c, S, q, ('7d8894', '6f7b88', '8a949e', '66717e', '7a8088')), '5a646e', 15, mott=8, fine=4); print('drawn')
