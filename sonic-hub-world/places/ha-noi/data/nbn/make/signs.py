"""boards, plates and posters, lettered anew (no telephone numbers, no trade marks): each a small picture on one page. A = Atlas('school'); A.add('gate', 3.1, .77, [...]); A.pack(); A.put(k, 'gate') draws it as an upright sheet from its lower left corner in the present frame (x right, y up)."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/'; L = '/usr/share/fonts/truetype/liberation/'
F = dict(han=('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', None), anton=(G + 'ofl/anton/Anton-Regular.ttf', None), black=(G + 'ofl/montserrat/Montserrat[wght].ttf', 'Black'), mont=(G + 'ofl/montserrat/Montserrat[wght].ttf', 'Bold'), sans=(L + 'LiberationSans-Bold.ttf', None), thin=(L + 'LiberationSans-Regular.ttf', None), serif=(L + 'LiberationSerif-Bold.ttf', None), ital=(L + 'LiberationSerif-BoldItalic.ttf', None))
_c = {}
def font(n, s):
    s = max(4, int(s))
    if (n, s) not in _c:
        f = ImageFont.truetype(F[n][0], s)
        if F[n][1]:
            try: f.set_variation_by_name(F[n][1])
            except Exception: pass
        _c[n, s] = f
    return _c[n, s]
class Atlas:
    def __init__(s, name, W=1024): s.name, s.W, s.items, s.at = name, W, {}, None
    def add(s, key, w, h, ops, bg='#ffffff', px=150, edge=None, old=.12):
        s.items[key] = (w, h, ops, bg, px, edge, old)
    def draw(s, key):
        w, h, ops, bg, px, edge, old = s.items[key]; Q = 3; W, H = int(round(w * px)), int(round(h * px)); im = Image.new('RGB', (W * Q, H * Q), bg); d = ImageDraw.Draw(im)
        for o in ops:
            k = o[0]
            if k == 't':                                 # ('t', text, font, colour, x, y (middle, shares from the top left), height as share of the board, [align l c r], [widest share])
                _, t, f, c, x, y, a = o[:7]; al = o[7] if len(o) > 7 else 'c'; mx = o[8] if len(o) > 8 else .96; fo = font(f, a * H * Q * 1.38); b = d.textbbox((0, 0), t, font=fo); tw = b[2] - b[0]
                cap = d.textbbox((0, 0), 'H', font=fo); T = Image.new('L', (tw + 8, b[3] + 8), 0); ImageDraw.Draw(T).text((4 - b[0], 4), t, font=fo, fill=255); mid = 4 + (cap[1] + cap[3]) / 2
                if tw > mx * W * Q: T = T.resize((int(mx * W * Q), T.size[1]), Image.LANCZOS); tw = T.size[0]
                X = x * W * Q - (tw / 2 if al == 'c' else tw if al == 'r' else 0); im.paste(Image.new('RGB', T.size, c), (int(X), int(y * H * Q - mid)), T)
            elif k == 'r': _, x0, y0, x1, y1, c = o[:6]; d.rectangle([x0 * W * Q, y0 * H * Q, x1 * W * Q, y1 * H * Q], fill=c)
            elif k == 'f': _, m, wd, c = o; q = m * H * Q; [d.rectangle([q + i, q + i, W * Q - 1 - q - i, H * Q - 1 - q - i], outline=c) for i in range(max(1, int(wd * H * Q)))]
            elif k == 'e': _, x, y, rx, ry, c = o[:6]; d.ellipse([(x * W - rx * H) * Q, (y - ry) * H * Q, (x * W + rx * H) * Q, (y + ry) * H * Q], fill=c)
            elif k == 'p': _, P, c = o; d.polygon([(x * W * Q, y * H * Q) for x, y in P], fill=c)
            elif k == 'l': _, P, c, wd = o; d.line([(x * W * Q, y * H * Q) for x, y in P], fill=c, width=max(1, int(wd * H * Q)))
            elif k == 'rows':                            # lines that stand for small print
                _, x0, y0, x1, y1, n, c, seed = o; r = np.random.default_rng(seed); hh = (y1 - y0) / n
                for i in range(n):
                    x = x0
                    while x < x1 - .01: q = min(x1, x + r.uniform(.02, .10)); d.rectangle([x * W * Q, (y0 + (i + .22) * hh) * H * Q, q * W * Q, (y0 + (i + .70) * hh) * H * Q], fill=c) if r.random() < .93 else None; x = q + .012
                    
        a = np.array(im.resize((W, H), Image.LANCZOS), np.float32)
        if old: r = np.random.default_rng(len(key) * 7 + W); n = cv2.resize(r.random((6, max(4, 6 * W // max(H, 1)))).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); a = a * (1 - old * .8 * np.clip(n, 0, 1))[..., None] + np.array([150, 140, 120]) * (old * .25 * np.clip(n, 0, 1))[..., None]
        return np.clip(a, 0, 255).astype(np.uint8)
    def pack(s, q=86):
        P = {k: s.draw(k) for k in s.items}; pad = 3; x = y = row = 0; s.at = {}
        for k in sorted(P, key=lambda k: (-P[k].shape[0], k)):
            h, w = P[k].shape[:2]; assert w + 2 * pad <= s.W, (k, w)
            if x + w + 2 * pad > s.W: x, y, row = 0, y + row, 0
            s.at[k] = (x + pad, y + pad, w, h); x += w + 2 * pad; row = max(row, h + 2 * pad)
        s.H = int(np.ceil((y + row) / 64) * 64); im = np.full((s.H, s.W, 3), 128, np.uint8)
        for k, (x, y, w, h) in s.at.items(): im[y - pad:y + h + pad, x - pad:x + w + pad] = cv2.copyMakeBorder(P[k], pad, pad, pad, pad, cv2.BORDER_REPLICATE)
        cv2.imwrite(f'tex/{s.name}.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, q]); print('boards', s.name, im.shape, len(P), os.path.getsize(f'tex/{s.name}.webp') // 1000, 'kB'); return s
    def uv(s, key): x, y, w, h = s.at[key]; return [[x / s.W, 1 - (y + h) / s.H], [(x + w) / s.W, 1 - (y + h) / s.H], [(x + w) / s.W, 1 - y / s.H], [x / s.W, 1 - y / s.H]]
    def size(s, key): return s.items[key][:2]
    def put(s, k, key, x=0, y=0, z=0, w=None, h=None, lm=24, thick=.03, side='mt#8a8a88', back=None, two=False):
        """upright, seen from +z; lower left corner at x, y"""
        W, H = s.size(key); w, h = w or W, h or H
        k.quad((x, y, z), (x + w, y, z), (x + w, y + h, z), (x, y + h, z), s.name, s.uv(key), lm)
        if thick: k.box(x, y, z - thick, x + w, y + h, z - .001, side, skip='Z', lm=0)
        if two: k.quad((x + w, y, z - thick - .001), (x, y, z - thick - .001), (x, y + h, z - thick - .001), (x + w, y + h, z - thick - .001), s.name, s.uv(back or key), lm)
    def mat(s): return {s.name: dict(map=s.name, color='#ffffff', tile=[1, 1], clamp=True, rough=.55)}
