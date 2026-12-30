"""python3 pics_dining.py [name …] : what the dining room wears, drawn after the family's photographs of it (never cut from them): the upright white tiles, the fine mesh and the rose wall behind its window,
the iron behind the panes of its back door, the two cards on the refrigerator. The brushes are those of pics.py"""
import sys; from pics import *; from pics_more import spiral
rs = lambda n: np.random.default_rng(n)
def walltile():
    """white tiles set upright, 25 x 40 cm: four by three on a picture, a hair's joint gone a little grey"""
    W, H = 800, 960; w, h = W // 4, H // 3; r = rs(301); a = np.full((H, W, 3), (241, 238, 238), np.float32) + cloud(960, 60, 302)[:H, :W, None] * 1.4
    for i in range(3):
        for j in range(4): a[i * h:(i + 1) * h, j * w:(j + 1) * w] += r.normal(0, 1.3)
    J = np.zeros((H, W), np.float32); [cv2.line(J, (0, i * h), (W, i * h), 1, 2, cv2.LINE_AA) for i in range(4)]; [cv2.line(J, (i * w, 0), (i * w, H), 1, 2, cv2.LINE_AA) for i in range(5)]; J = cv2.GaussianBlur(J, (0, 0), .7)[..., None]
    a = a * (1 - J) + np.array((198, 204, 206), np.float32) * J + cv2.GaussianBlur(J, (0, 0), 2.2)[..., None] * -5; save('walltile', a.clip(0, 255).astype(np.uint8), 84)
def finemesh():
    """the mesh against mosquitoes and mice: thin dark wire, a hole a centimetre and a half"""
    S, n = 256, 8; q = S // n; y, x = np.mgrid[0:S, 0:S]; d = np.minimum(np.minimum(x % q, q - x % q), np.minimum(y % q, q - y % q)).astype(np.float32); k = np.clip(2.1 - d, 0, 1); a = np.zeros((S, S, 4), np.uint8); a[..., :3] = (44, 50, 46); a[..., 3] = (k * 225).astype(np.uint8); save('finemesh', a, 90)
def paneiron():
    """behind the three panes of the back door: level rods a hand apart, and in each field a pair of scrolls that turn their backs to the sides and curl in again toward the middle"""
    W, H = 700, 1230; s, c = surf(W, H); c.set_source_rgb(*hx('#8b9184')); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9)
    for i in range(12): y = H * (.045 + i * .0828); c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.set_line_width(12)
    for f in range(3):
        y0 = H * (.02 + f * .3335); h = H * .285; m = W / 2
        for q in (-1, 1):
            X = lambda u: m + q * W * u; c.new_path(); c.move_to(X(.03), y0 + h * .96); c.curve_to(X(.10), y0 + h * .60, X(.20), y0 + h * .52, X(.30), y0 + h * .30); c.curve_to(X(.36), y0 + h * .16, X(.49), y0 + h * .22, X(.485), y0 + h * .52); c.curve_to(X(.48), y0 + h * .86, X(.30), y0 + h * .92, X(.27), y0 + h * .68)
            c.curve_to(X(.25), y0 + h * .50, X(.37), y0 + h * .44, X(.385), y0 + h * .60); c.stroke()
            c.move_to(X(.03), y0 + h * .04); c.curve_to(X(.05), y0 + h * .34, X(.20), y0 + h * .36, X(.19), y0 + h * .17); c.curve_to(X(.18), y0 + h * .02, X(.07), y0 + h * .06, X(.10), y0 + h * .18); c.stroke()
    save('paneiron', arr(s, True), 88)
def rosewall():
    """the neighbour's wall across the gap: rose paint gone lilac, blistered, whole plates of it fallen from the grey plaster; two metres and a half by one and a half"""
    S = 1024; H = 640; r = rs(311); g = cloud(S, 46, 312) * .8 + cloud(S, 12, 313) * .7 + cloud(S, 4, 314) * .45; g = g[:H]; f = cloud(S, 60, 315)[:H]; base = np.full((H, S, 3), (170, 154, 180), np.float32) + f[..., None] * [6, 7, 5] + cloud(S, 2, 316)[:H, :, None] * 4
    x = np.linspace(0, 1, S)[None, :]; gone = np.clip((g - 1.02 - .30 * np.cos(x * 6.283)) * 3.2, 0, 1)[..., None]; rim = cv2.dilate(gone[..., 0], np.ones((5, 5), np.uint8)) - gone[..., 0]; old = np.full((H, S, 3), (188, 184, 188), np.float32) + cloud(S, 7, 317)[:H, :, None] * 9 + cloud(S, 1.6, 318)[:H, :, None] * 6
    a = base * (1 - gone) + old * gone + rim[..., None] * 26; a -= np.clip(np.roll(gone, (3, 2), (0, 1)) - gone, 0, 1) * 46
    for _ in range(26): p = r.integers(0, [S, H]); P = [p]; [P.append(P[-1] + r.normal(0, 14, 2) + [0, 12]) for _ in range(int(r.integers(4, 12)))]; cv2.polylines(a, [np.array(P, np.int32)], False, (138, 112, 138), 1, cv2.LINE_AA)
    save('rosewall', a.clip(0, 255).astype(np.uint8), 80)
def cards_():
    """a small enamelled badge with a bow at its foot; the sheet that came with the refrigerator: a cut melon on green, six little signs down its side (no maker's name)"""
    s, c = surf(150, 180, '#8a8f92'); c.set_source_rgb(*hx('#a8281e')); c.move_to(10, 8); [c.line_to(*p) for p in ((140, 8), (146, 120), (112, 150), (110, 174), (40, 174), (38, 150), (4, 120))]; c.close_path(); c.fill(); c.set_source_rgb(*hx('#e9dcc0')); c.set_line_width(4); c.move_to(16, 14); [c.line_to(*p) for p in ((134, 14), (139, 117), (75, 146), (11, 117))]; c.close_path(); c.stroke()
    c.rectangle(34, 32, 82, 82); c.fill(); g = cairo.RadialGradient(75, 70, 4, 75, 70, 44); g.add_color_stop_rgb(0, *hx('#b98a4a')); g.add_color_stop_rgb(1, *hx('#6a4a24')); c.set_source(g); c.arc(75, 74, 30, 0, 7); c.fill(); c.set_source_rgb(*hx('#e0452e')); [(c.move_to(75, 158), c.line_to(75 + q * 30, 146), c.line_to(75 + q * 30, 172), c.close_path(), c.fill()) for q in (-1, 1)]; save('badge', arr(s), 86)
    s, c = surf(280, 170, '#56a83a'); g = cairo.LinearGradient(0, 0, 0, 170); g.add_color_stop_rgb(0, *hx('#7cc44e')); g.add_color_stop_rgb(1, *hx('#3f8f34')); c.set_source(g); c.paint()
    c.set_source_rgb(*hx('#1f6a2c')); c.arc(84, 96, 78, 0, 7); c.fill(); c.set_source_rgb(*hx('#eef4d8')); c.arc(84, 96, 70, 0, 7); c.fill(); c.set_source_rgb(*hx('#d8323a')); c.arc(84, 96, 64, 0, 7); c.fill(); r = rs(9); c.set_source_rgb(*hx('#2a1014'))
    for i in range(22): t, q = r.uniform(0, 6.28), r.uniform(14, 52); c.save(); c.translate(84 + math.cos(t) * q, 96 + math.sin(t) * q); c.rotate(t); c.scale(1.6, 1); c.arc(0, 0, 2.2, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hx('#f4f6f2')); c.rectangle(186, 8, 84, 154); c.fill()
    for i in range(6): x, y = 194 + (i % 2) * 37, 14 + (i // 2) * 49; c.set_source_rgb(*hx('#2f5fa8')); c.rectangle(x, y, 31, 31); c.fill(); c.set_source_rgb(1, 1, 1); c.arc(x + 15.5, y + 15.5, 8 + (i % 3), 0, 7); c.fill(); c.set_source_rgb(*hx('#8a97a8')); c.rectangle(x, y + 35, 31, 3); c.fill(); c.rectangle(x + 4, y + 41, 23, 3); c.fill()
    save('melonsheet', arr(s), 86)
DIN = dict(walltile=walltile, finemesh=finemesh, paneiron=paneiron, rosewall=rosewall, cards=cards_)
if __name__ == '__main__': [DIN[n]() for n in (sys.argv[1:] or DIN)]
