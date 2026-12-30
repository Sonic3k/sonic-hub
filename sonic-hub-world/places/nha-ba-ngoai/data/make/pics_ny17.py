"""python3 pics_ny17.py : the wire of a bicycle's basket, and what the table of New Year's Day 2017 wears, on one sheet of 4 x 3 (the great dish takes four of them). By rows: the great oval dish with a brick-red edge, navy and orange fields under a lattice; a white plate
with sprays of blue flowers; the soup; a cream plate with a red ring, eaten empty; meat cooked in caramel; wings from the grill; potatoes fried in wedges; the flesh of a fish; the blue on the big bowl, the lid of the green bottle and its label
(grey strokes, nothing to read). Drawn, never cut from a photograph. The brushes are those of pics.py"""
from pics import *
from pics_fine import rs
S_ = 320
def sheet():
    s, c = surf(4 * S_, 3 * S_, '#808080'); C = S_; T = 2 * math.pi
    def cell(i, j, bg, seed, w=1, h=1): c.save(); c.translate(i * C, j * C); c.rectangle(0, 0, w * C, h * C); c.clip(); c.set_source_rgb(*hx(bg)); c.paint(); return rs(seed)
    def dot(x, y, a, b, h, al=1., t=0.): c.save(); c.translate(x, y); c.rotate(t); c.scale(a, b); c.new_path(); c.arc(0, 0, 1, 0, T); c.restore(); c.set_source_rgba(*hx(h), al); c.fill()
    def ring(x, y, r0, r1, h, al=1.): c.new_path(); c.arc(x, y, r1, 0, T); c.new_sub_path(); c.arc_negative(x, y, r0, T, 0); c.set_source_rgba(*hx(h), al); c.fill()
    def wedge(o, r0, r1, a, b, h): c.new_path(); c.arc(o, o, r1, a, b); c.arc_negative(o, o, r0, b, a); c.close_path(); c.set_source_rgb(*hx(h)); c.fill()
    # the great dish
    g = cell(0, 0, '#b4513a', 301, 2, 2); o = 320; R = 316; P = lambda r, a: (o + R * r * math.cos(a), o + R * r * math.sin(a)); ring(o, o, 0, R, '#b9563e'); ring(o, o, 0, R * .930, '#e8cdbd'); n = 96
    for i in range(n):
        a = i / n * T
        for k, h in ((0, '#c4685a'), (.5, '#3b4a86')): x, y = P(.888, a + k * T / n); c.save(); c.translate(x, y); c.rotate(a + k * T / n + math.pi / 4); q = 5.6 if k else 7.4; c.rectangle(-q / 2, -q / 2, q, q); c.restore(); c.set_source_rgb(*hx(h)); (c.fill if k else c.stroke)()
    for i in range(8): x, y = P(.888, (i + .5) / 8 * T); c.save(); c.translate(x, y); c.rotate((i + .5) / 8 * T); c.rectangle(-13, -13, 26, 26); c.set_source_rgb(*hx('#232b4e')); c.fill(); c.set_source_rgb(*hx('#f0e4d6')); c.set_line_width(3.4); c.move_to(-7, -7); c.line_to(7, 7); c.move_to(-7, 7); c.line_to(7, -7); c.stroke(); c.restore()
    ring(o, o, R * .835, R * .848, '#5d7c4a'); ring(o, o, 0, R * .835, '#232c50')
    for i in range(8):
        a, b = i / 8 * T, (i + 1) / 8 * T; m = (a + b) / 2
        if i % 2:
            wedge(o, R * .42, R * .835, a + .03, b - .03, '#d5652c'); c.save(); c.new_path(); c.arc(o, o, R * .82, a + .05, b - .05); c.arc_negative(o, o, R * .62, b - .05, a + .05); c.close_path(); c.clip(); c.set_source_rgb(*hx('#56784a')); c.set_line_width(3.2)
            for k in range(-40, 41): x = o + k * 15; c.move_to(x - 330, 0); c.line_to(x + 330, 660); c.move_to(x + 330, 0); c.line_to(x - 330, 660)
            c.stroke(); c.restore()
            for k in range(3): x, y = P(.52, m + (k - 1) * .22); dot(x, y, 13, 13, '#efe0c8'); dot(x, y, 8, 8, '#c23c2a'); dot(x, y, 3.4, 3.4, '#e8c04a')
        else:
            x, y = P(.70, m); dot(x, y, 27, 27, '#efe6d8'); c.set_source_rgb(*hx('#3b4a86')); c.set_line_width(2.2)
            for k in range(16): t = k / 16 * T; c.move_to(x + 9 * math.cos(t), y + 9 * math.sin(t)); c.line_to(x + 26 * math.cos(t), y + 26 * math.sin(t))
            c.stroke(); dot(x, y, 8, 8, '#d5652c')
            for dr, da in ((.56, .20), (.56, -.20), (.79, .24), (.79, -.24), (.46, 0)): x, y = P(dr, m + da); dot(x, y, 8, 5, '#6f93a8', 1, m); dot(x, y, 3, 3, '#efe6d8')
    ring(o, o, R * .405, R * .425, '#d8a94a')
    for i in range(12): x, y = P(.24, i / 12 * T); dot(x, y, 20, 11, '#d5652c' if i % 2 else '#efe0c8', 1, i / 12 * T)
    dot(o, o, 34, 34, '#c23c2a'); c.restore()
    # a white plate, blue flowers on its border
    g = cell(2, 0, '#efeeea', 302); o = 160
    z = cairo.RadialGradient(o, o, 30, o, o, 118); z.add_color_stop_rgba(0, *hx('#cdbb9a'), .75); z.add_color_stop_rgba(.8, *hx('#dccfb6'), .55); z.add_color_stop_rgba(1, *hx('#efeeea'), 0); c.set_source(z); c.paint()
    for m in (.75, 2.75, 4.75):
        for i in range(26): a = m + g.normal(0, .20); r = 112 + g.normal(0, 13); x, y = o + r * math.cos(a), o + r * math.sin(a); dot(x, y, g.uniform(4, 9), g.uniform(2.4, 4.4), ('#26336c', '#33468c', '#26336c', '#8fbcd8')[i % 4], .95, g.uniform(0, T))
        for q in (-.13, .10): a = m + q; x, y = o + 114 * math.cos(a), o + 114 * math.sin(a); [dot(x + 9 * math.cos(t), y + 9 * math.sin(t), 6.4, 4.6, '#b9d3e4', 1, t) for t in np.arange(5) / 5 * T]; dot(x, y, 4, 4, '#e7e2c8')
        c.set_source_rgba(*hx('#4a5066'), .8); c.set_line_width(1.1)
        for i in range(4): a = m + .30 + i * .03; x, y = o + 104 * math.cos(a), o + 104 * math.sin(a); c.move_to(x, y); c.curve_to(x + g.normal(0, 24), y + g.normal(0, 24), x + g.normal(0, 24), y + g.normal(0, 24), x + g.normal(0, 16), y + g.normal(0, 16)); c.stroke()
    c.restore()
    # the soup: brown, oily, thick with herbs
    g = cell(3, 0, '#6b4a16', 303)
    for i in range(260): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(6, 34), g.uniform(4, 16), ('#8a621c', '#5a3e14', '#a57822', '#4a4418', '#7a5a1a')[i % 5], .32, g.uniform(0, T))
    for i in range(130): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(3, 12), g.uniform(1.4, 4), ('#33381a', '#4a4a1c', '#26280f')[i % 3], .75, g.uniform(0, T))
    for i in range(12): x, y = g.uniform(30, C - 30, 2); dot(x, y, g.uniform(9, 20), g.uniform(6, 11), '#b8502a' if i % 2 else '#c8b874', .85, g.uniform(0, T))
    for i in range(90): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(1.2, 4), g.uniform(.8, 1.8), '#f0dcae', .75, g.uniform(0, T))
    c.restore()
    # the cream plate with its ring, eaten empty
    g = cell(2, 1, '#e9e0d0', 304); ring(o, o, 100, 119, '#98463c'); ring(o, o, 0, 100, '#d6c2a0')
    for i in range(46): a, r = g.uniform(0, T), g.uniform(0, 62); dot(o + 12 + r * math.cos(a), o + r * math.sin(a), g.uniform(6, 20), g.uniform(4, 11), ('#a88a60', '#8a6844', '#bfa278', '#6e5034')[i % 4], .40, g.uniform(0, T))
    c.restore()
    # meat in caramel
    g = cell(3, 1, '#40200f', 305)
    for i in range(420): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(4, 20), g.uniform(2, 7), ('#5c2e18', '#2a120a', '#7c4424', '#371a0e', '#1c0c07')[i % 5], .60, .35 + g.normal(0, .4))
    for i in range(120): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(1.5, 7), g.uniform(.9, 2.2), '#c08a58', .60, .35 + g.normal(0, .5))
    c.restore()
    # wings from the grill
    g = cell(0, 2, '#c08c50', 306)
    for i in range(240): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(10, 42), g.uniform(6, 20), ('#d3a266', '#a86c34', '#c99658', '#94582a', '#dcb27a')[i % 5], .36, g.uniform(0, T))
    for i in range(24): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(8, 22), g.uniform(5, 11), '#33200f', .62, g.uniform(0, T)); dot(x, y, g.uniform(4, 10), g.uniform(2, 6), '#1c110a', .75, g.uniform(0, T))
    for i in range(80): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(2, 9), g.uniform(1, 3), '#f2d6a4', .55, g.uniform(0, T))
    c.restore()
    # potatoes: yellow, browned at the edges of the picture
    g = cell(1, 2, '#e4c058', 307); z = cairo.LinearGradient(0, 0, 0, C); [z.add_color_stop_rgba(t, *hx(h), a) for t, h, a in ((0, '#a8701e', .9), (.16, '#cf9c3a', .6), (.4, '#f0d684', .5), (.62, '#e6c45e', .3), (.86, '#cc9434', .6), (1, '#9c641a', .9))]; c.set_source(z); c.paint()
    for i in range(170): x, y = g.uniform(0, C, 2); dot(x, y, g.uniform(10, 40), g.uniform(2, 7), '#f4dc92' if i % 2 else '#c08a30', .26, g.normal(0, .15))
    for i in range(9): x, y = g.uniform(0, C, 2); dot(x, y, 4, 3, '#4a3014', .8)
    c.restore()
    # the flesh of a fish: strands along it, the brown line in its middle, a rest of its skin along one side
    g = cell(2, 2, '#c9b096', 308)
    for i in range(520): x, y = g.uniform(0, C, 2); c.set_source_rgba(*hx(('#e2d2bc', '#a88e74', '#d6bea2', '#8e745c', '#eee2ce')[i % 5]), .50); c.set_line_width(g.uniform(1, 4)); c.move_to(x, y); c.curve_to(x + 26, y + g.normal(0, 3), x + 52, y + g.normal(0, 4), x + g.uniform(50, 110), y + g.normal(0, 6)); c.stroke()
    for y0, w, h, al in ((158, 20, '#7a5c44', .55), (300, 34, '#5d676c', .85), (278, 12, '#8d9490', .7)): dot(160, y0, 230, w / 2, h, al)
    c.restore()
    # the blue on the big bowl (upper half); the bottle's lid and its label (lower half)
    g = cell(3, 2, '#e4eaf0', 309); [(c.set_source_rgba(*hx('#56789e'), .9), c.set_line_width(w), c.move_to(0, y), c.line_to(C, y), c.stroke()) for y, w in ((8, 3.6), (17, 1.6))]
    for i in range(70): x = g.uniform(0, C); y = 146 - 80 * abs(math.sin(x / C * T)) * g.uniform(.2, 1.); dot(x, y, g.uniform(7, 26), g.uniform(3, 9), ('#7c9fc4', '#4f76a4', '#a9c2da', '#3c5f90')[i % 4], .50, g.normal(0, .3))
    for i in range(26): x = g.uniform(0, C); y = g.uniform(84, 140); c.set_source_rgba(*hx('#33558a'), .8); c.set_line_width(1.6); c.move_to(x, y); c.line_to(x + g.normal(0, 4), y - g.uniform(10, 24)); c.stroke(); dot(x, y - 18, 8, 5, '#4f76a4', .7)
    c.rectangle(0, 160, 160, 160); c.set_source_rgb(*hx('#cfe0e6')); c.fill(); c.save(); c.rectangle(0, 160, 160, 160); c.clip()
    for i in range(90): dot(g.uniform(0, 160), g.uniform(196, 262), g.uniform(5, 18), g.uniform(3, 8), ('#4f7a3a', '#7ba04e', '#2f5a30', '#a8bc6a')[i % 4], .8, g.normal(0, .3))
    dot(80, 214, 26, 5, '#e8eef0', .9); c.set_source_rgb(*hx('#c8322c')); c.set_line_width(20); c.new_path(); c.arc(80, 240, 70, .55, 2.6); c.stroke(); c.restore()
    c.rectangle(160, 160, 160, 160); c.set_source_rgb(*hx('#e9e8e0')); c.fill()
    for i in range(7):
        for k in range(17): y = 166 + k * 9; L = g.uniform(3, 7); c.rectangle(166 + i * 15, y, 8 * g.uniform(.6, 1.), L); c.set_source_rgba(*hx('#3f4346'), .80); c.fill()
    for i in range(22): c.rectangle(276, 220 + i * 3.8, 36, g.uniform(1, 2.8)); c.set_source_rgb(*hx('#2b2d2f')); c.fill()
    c.restore(); save('ny17', arr(s), 88)
def basket():
    """the wire of a bicycle's basket: black, in upright lozenges"""
    S, nx, ny = 384, 12, 8; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; d = np.minimum(*[abs(((x * nx + z * y * ny) % 1) - .5) / math.hypot(nx, ny) * S for z in (1, -1)]); a = np.zeros((S, S, 4), np.uint8); a[..., :3] = (26, 24, 24); a[..., 3] = (np.clip(3.4 - d, 0, 1) * 255).astype(np.uint8); save('basketwire', a, 90)
if __name__ == '__main__': sheet(); basket()
