"""the cement tiles of the galleries again, their figure read off an average of nineteen repeats laid straight out of the film (3110: 198-200 s): an eight-pointed star over the corner where four tiles meet, a leaf on every diagonal, the brown lines that run round them, an X between two stars. Red on the fifth and the fourth, green on the third and the second; one repeat = .42 m → tex/gtile5.webp, tex/gtile3.webp"""
import cairocffi as cairo, numpy as np, cv2; import tex; from tex import *
S = 1024; hx = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (1, 3, 5))
STAR = [(-.186, -.186), (-.067, -.186), (0, -.243), (.067, -.186), (.186, -.186), (.186, -.067), (.243, 0), (.186, .067), (.186, .186), (.067, .186), (0, .243), (-.067, .186), (-.186, .186), (-.186, .067), (-.243, 0), (-.186, -.067)]
def pic(ground, cream, line, heart, bars, lw=.0135):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S); c = cairo.Context(s); c.scale(S, S); c.set_source_rgb(*hx(ground)); c.paint(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ox in (0, 1):
        for oy in (0, 1):
            c.save(); c.translate(ox, oy)
            for q in range(4):
                c.save(); c.rotate(q * np.pi / 2)
                # an X between two stars: its two strokes on this side
                c.set_source_rgb(*hx(bars)); c.set_line_width(.036)
                for m in (-1, 1): c.move_to(m * .045, -.5 + .045); c.line_to(m * .168, -.5 + .168); c.stroke()
                # the leaf on the diagonal, the two lines round it on to the next repeat
                c.set_source_rgb(*hx(cream)); c.move_to(.196, -.196); c.line_to(.312, -.196); c.curve_to(.332, -.203, .336, -.207, .345, -.216); c.line_to(.406, -.292); c.curve_to(.414, -.305, .416, -.32, .416, -.335); c.line_to(.416, -.416); c.line_to(.335, -.416); c.curve_to(.32, -.416, .305, -.414, .292, -.406); c.line_to(.216, -.345); c.curve_to(.207, -.336, .203, -.332, .196, -.312); c.close_path(); c.fill()
                c.set_source_rgb(*hx(line)); c.set_line_width(lw)
                for m in (0, 1):
                    P = [(.186, -.06), (.190, -.315), (.205, -.335), (.300, -.412), (.33, -.420), (.52, -.420)]; P = [(-b, -a) for a, b in P] if m else P
                    c.move_to(*P[0]); c.line_to(*P[1]); c.curve_to(*P[2], *P[2], (P[2][0] + P[3][0]) / 2, (P[2][1] + P[3][1]) / 2); c.line_to(*P[3]); c.curve_to(*P[4], *P[4], (P[4][0] * .7 + P[5][0] * .3), (P[4][1] * .7 + P[5][1] * .3)); c.line_to(*P[5]); c.stroke()
                c.restore()
            c.move_to(*STAR[0]); [c.line_to(*p) for p in STAR[1:]]; c.close_path(); c.set_source_rgb(*hx(cream)); c.fill_preserve(); c.set_source_rgb(*hx(line)); c.set_line_width(lw); c.stroke()
            c.set_source_rgb(*hx(heart)); P = [((.097 if i % 4 == 0 else .076 if i % 2 == 0 else .034) * np.cos(i * np.pi / 8), (.097 if i % 4 == 0 else .076 if i % 2 == 0 else .034) * np.sin(i * np.pi / 8)) for i in range(16)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
            c.restore()
    c.set_source_rgb(*hx(cream)); c.rectangle(.5 - .030, .5 - .030, .060, .060); c.fill()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(S, S, 4)[..., :3][..., ::-1].copy(); return a
def aged(name, a, seed, dirt, k, dust, joint='#4a4038'):
    im = a.astype(np.float32); im = cv2.GaussianBlur(im, (0, 0), 1.6); im = mix(im, hexc(dust[0]), np.full((S, S), dust[1], np.float32)); d = np.zeros((S, S), np.float32)
    for q in (0, S // 2): d[max(0, q - 2):q + 2] = 1; d[:, max(0, q - 2):q + 2] = 1
    d[-2:] = 1; d[:, -2:] = 1; im = mix(im, hexc(joint), cv2.GaussianBlur(d, (0, 0), 1.2) * .6); f = fbm(S, S, 5, 5, seed, 5); g = fbm(S, S, 40, 40, seed + 5, 3); im = mix(im, hexc(dirt), np.clip((f - .42) * 1.7, 0, 1) * k); im = im * (.88 + .22 * g[..., None]); save(name, cv2.resize(im, (768, 768), interpolation=cv2.INTER_AREA), 84)
if __name__ == '__main__':
    aged('gtile5', pic('#83544a', '#c1b398', '#523029', '#74322c', '#b3a288'), 3, '#857a6e', .80, ('#958a7e', .22))
    aged('gtile3', pic('#7a8b79', '#bfaa8c', '#6a4637', '#6b5a45', '#a5a68f'), 13, '#7a7264', .62, ('#8f8a7e', .16))
    a = np.hstack([cv2.imread(f'/home/claude/vb/make/tex/{n}.webp') for n in ('gtile5', 'gtile3')]); cv2.imwrite('/home/claude/vb/sheets/h/newtiles.jpg', np.tile(cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (2, 2, 1))[:, :]); print([cv2.imread(f'/home/claude/vb/make/tex/{n}.webp').reshape(-1, 3).mean(0)[::-1].round() for n in ('gtile5', 'gtile3')])
