"""python3 boards3.py : the rice dealer's red board at the mouth of alley 34 (September 2018), drawn afresh with the trade's words alone, no name, no number: tex/boards3.webp; laid out for itself, so that the boards of boards2.py stay where they are"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, glob, os
files = {os.path.basename(p): p for p in glob.glob('/usr/share/fonts/**/*.[to]tf', recursive=True)}; W, H = 512, 1024
t = np.linspace(0, 1, H)[:, None, None]; im = Image.fromarray(np.broadcast_to(np.array([186, 40, 46.]) * (1 - t) + np.array([164, 30, 38.]) * t, (H, W, 3)).astype(np.uint8)); d = ImageDraw.Draw(im)
def fit(s, cy, w, h, c, f='Inter-ExtraBold.otf', sc=None):
    z = int(h * 1.3)
    while d.textbbox((0, 0), s, font=ImageFont.truetype(files[f], z))[2] > w: z -= 2
    d.text((W / 2, cy), s, font=ImageFont.truetype(files[f], z), fill=c, anchor='mm', stroke_width=3 if sc else 0, stroke_fill=sc)
fit('ĐẠI LÝ GẠO', 92, 440, 92, '#5fa0cf', sc='#8a1f26'); fit('NGON', 214, 330, 120, '#4f94c9', sc='#8a1f26'); fit('BÁN BUÔN · BÁN LẺ', 330, 430, 52, '#eceae2'); fit('CÁC LOẠI', 432, 400, 90, '#c3c94a'); fit('GẠO', 656, 440, 270, '#c6cb46'); fit('PHỤC VỤ TẬN NHÀ', 890, 420, 56, '#eceae2')
a = np.asarray(im).astype(float); r = np.random.default_rng(7); f = lambda s: np.asarray(Image.fromarray((r.random((H // s, W // s)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255
a = a * (.80 + .16 * f(32) + .06 * f(8))[..., None] + 10 * (1 - f(64))[..., None]; Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((256, 512), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex/boards3.webp'), quality=88)
