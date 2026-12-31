"""What the pictures of a place are drawn with: leaves, noise that tiles, a pen, a height turned into which way a face looks. to(folder) first."""
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def hexc(h): return tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
def mixc(a, b, t): return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))
OUT = '.'
def to(folder):
    global OUT; OUT = folder; os.makedirs(folder, exist_ok=True)
def save(im, name, q=88): im.save(f'{OUT}/{name}.webp', quality=q, method=6, exact=True)
def rgb(a, name, q=86): Image.fromarray(np.asarray(a).clip(0, 255).astype(np.uint8)).save(f'{OUT}/{name}.webp', quality=q, method=6)
def bleed(im, n=24):
    """what lies round a cut-out shape takes the shape's own colour, so that its rim does not turn pale or dark far off"""
    a = np.asarray(im).astype(np.float32); A = a[..., 3:] / 255; c = a[..., :3] * A; w = A.copy()
    for r in (3, 9, 27, 81): c2, w2 = cv2.blur(c, (r, r)), cv2.blur(w, (r, r))[..., None]; k = (w < .02); c = np.where(k, c2, c); w = np.where(k, w2, w)
    o = c / np.maximum(w, 1e-4); a[..., :3] = np.where(A > .5, a[..., :3], o); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def noise(h, w, cell, seed, octaves=4, wrap=True):
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1; t = 0
    for k in range(octaves):
        n = max(2, int(round(h / cell * 2 ** k))), max(2, int(round(w / cell * 2 ** k))); g = r.random(n).astype(np.float32); g = np.pad(g, 2, mode='wrap'); y = (np.arange(h) + .5) / h * n[0] + 1.5; x = (np.arange(w) + .5) / w * n[1] + 1.5; o += a * cv2.remap(g, np.tile(x[None].astype(np.float32), (h, 1)), np.tile(y[:, None].astype(np.float32), (1, w)), cv2.INTER_CUBIC); t += a; a *= .5
    return o / t
def nmap(H, k, name, q=90):
    """a height in dots → which way the face looks (tiles)"""
    dx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * k; dy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * k; n = np.dstack([-dx, dy, np.ones_like(H)]); n /= np.linalg.norm(n, axis=2)[..., None]; Image.fromarray(((n * .5 + .5) * 255).round().astype(np.uint8)).save(f'{OUT}/{name}.webp', quality=q, method=6)
class Pen:
    def __init__(s, w, h, k=3, bg=(0, 0, 0, 0)): s.k = k; s.im = Image.new('RGBA', (w * k, h * k), bg); s.d = ImageDraw.Draw(s.im); s.w, s.h = w, h
    def poly(s, P, c): s.d.polygon([(x * s.k, y * s.k) for x, y in P], fill=tuple(c) + ((255,) if len(c) == 3 else ()))
    def line(s, P, c, w): s.d.line([(x * s.k, y * s.k) for x, y in P], fill=tuple(c) + ((255,) if len(c) == 3 else ()), width=max(1, int(round(w * s.k))), joint='curve')
    def dot(s, x, y, r, c, ry=None): ry = ry or r; k = s.k; s.d.ellipse([(x - r) * k, (y - ry) * k, (x + r) * k, (y + ry) * k], fill=tuple(c) + ((255,) if len(c) == 3 else ()))
    def done(s): return s.im.resize((s.w, s.h), Image.LANCZOS)
def leaf(p, x, y, L, W, a, c, vein=None, tip=0., heart=0., n=14, side=.5, dark=.12):
    """a leaf from its stalk at (x, y), L long, W wide, pointing along a; tip: how drawn out its end is; heart: how far it hangs back round the stalk. Two halves, one a shade darker, a line down its middle"""
    t = np.linspace(0, 1, n); w = np.sin(np.pi * np.clip(t, 0, 1) ** (.62 if heart else .85)) ** (.8 if heart else 1.) * W / 2
    if tip: b = 1 - tip; w = np.where(t > b, w[np.argmin(abs(t - b))] * ((1 - t) / tip) ** 1.6 * .55, w * np.where(t > b - .25, 1 - .45 * np.clip((t - b + .25) / .25, 0, 1), 1))
    ca, sa = math.cos(a), math.sin(a); at = lambda u, v: (x + ca * u - sa * v, y + sa * u + ca * v); s = np.linspace(0, 1, n); back = -heart * W * np.sin(np.pi * np.clip(s * 2.6, 0, 1)) * .5 * 0
    U = t * L; bow = .06 * L * np.sin(t * math.pi) * (side - .5) * 2; L1 = [at(u, b - q) for u, q, b in zip(U, w, bow)]; R1 = [at(u, b + q) for u, q, b in zip(U, w, bow)]; M = [at(u, b) for u, b in zip(U, bow)]
    if heart: h = heart * W; L1 = [at(0, 0), at(-h * .5, -W * .16), at(-h * .55, -W * .32), at(h * .1, -W * .46)] + L1[3:]; R1 = [at(0, 0), at(-h * .5, W * .16), at(-h * .55, W * .32), at(h * .1, W * .46)] + R1[3:]
    p.poly(L1 + M[::-1], c); p.poly(R1 + M[::-1], mixc(c, (0, 0, 0), dark))
    if vein:
        p.line(M, vein, max(.5, W * .022))
        for i in range(2, n - (4 if tip else 2), 2):
            for q in (-1, 1): e = min(n - 1, i + 3); p.line([M[i], at(U[e], bow[e] + q * w[e] * .86)], mixc(c, vein, .55), max(.35, W * .010))
