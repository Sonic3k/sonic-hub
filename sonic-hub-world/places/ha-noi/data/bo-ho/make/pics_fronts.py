"""python3 pics_fronts.py : the palace's pierced screen, its yard, the painted boats of its roundabout; what phố Cầu Gỗ and its neighbours wear to the street. All drawn here"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_big import *
if __name__ == '__main__':
    S = 512; s, c = surf(S, S, 'e9e3cf')                                                            # upright slots, row against row, 1.6 m square
    for j in range(8):
        for i in range(-1, 12):
            x = (i + .5 * (j % 2)) * S / 11; y = j * S / 8; rect(c, x + 13, y + 7, 21, 50, '2e3336'); rect(c, x + 13, y + 7, 21, 8, '6d6c62'); rect(c, x + 13, y + 7, 5, 50, '58574f')
    save('m_screen', grain(arr(s), 5, 1.2, 41), 82)
    s, c = surf(1024, 1024, '8d8c86'); q = np.random.default_rng(42)                                # the yard: worn grey ground cast in fields, faint lines of courts on it
    for j in range(4):
        for i in range(4): k = q.uniform(.92, 1.07); c.rectangle(i * 256, j * 256, 256, 256); c.set_source_rgb(.55 * k, .545 * k, .52 * k); c.fill()
    [rect(c, 0, k * 256 - 2, 1024, 4, '5f5e59') or rect(c, k * 256 - 2, 0, 4, 1024, '5f5e59') for k in range(5)]; save('g_yard', wear(arr(s), 43, mott=17, fine=7), 82)
    s, c = surf(512, 128); cols = ['c8352a', 'f0c030', '2a6fb0', 'f4f0e4', '2f9a6a', 'e88aa8']
    for i in range(16): c.rectangle(i * 32, 0, 32, 128); c.set_source_rgb(*hx(cols[i % 6])); c.fill()
    save('m_gay', arr(s), 86)
    s, c = surf(512, 448, 'cfd6d6')                                                                 # a cage of flat iron before a room: bars across, pale tin below, a window behind
    rect(c, 0, 0, 512, 448, '9fb0b4'); rect(c, 0, 0, 512, 300, '3c474c'); [rect(c, 40 + k * 108, 60, 100, 190, '56666c') for k in range(4)]; [rect(c, 36 + k * 108, 56, 8, 200, 'e6e8e4') for k in range(5)]; rect(c, 36, 56, 440, 8, 'e6e8e4'); rect(c, 36, 250, 440, 8, 'e6e8e4'); [rect(c, x, 300, 6, 148, '8b9ca0') for x in range(0, 512, 20)]
    [rect(c, 0, y, 512, 5, 'c9d0d0') for y in range(6, 300, 21)]; [rect(c, x, 0, 6, 448, 'b9c2c2') for x in (0, 126, 253, 380, 506)]; save('m_cage', grain(arr(s), 5, 1.2, 44), 82)
    s, c = surf(384, 512, '6a4630'); rect(c, 0, 0, 384, 512, '5a3a26'); [(rect(c, 10 + k * 92, 14, 84, 484, '70482f'), rect(c, 20 + k * 92, 30, 64, 190, '4a2e1e'), rect(c, 20 + k * 92, 250, 64, 220, '4a2e1e')) for k in range(4)]; save('m_planks', grain(arr(s), 6, 1.2, 45), 82)
    s, c = surf(1024, 128); text(c, 'KEM TRÀNG TIỀN', 512, 104, 104, 'c0202a', 'Fira Sans', out='f4eee6', ow=9, fit=980, sx=1.3); save('k_letters', arr(s, True), 88); print('drawn')
