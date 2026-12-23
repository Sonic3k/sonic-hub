"""the shops' boards of the street, drawn afresh: what kind of shop, never a name or a number of anyone's: tex/boards.webp, and where each lies on it"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, os, numpy as np
W, H = 1024, 512; F = lambda s, n='Inter-ExtraBold': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf', s)
im = Image.new('RGB', (W, H), '#777'); d = ImageDraw.Draw(im); at = {}
def board(name, x, y, w, h, bg, lines, edge=None):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=bg)
    if edge: d.rectangle([x + 3, y + 3, x + w - 4, y + h - 4], outline=edge, width=max(3, h // 22))
    for t, cx, cy, s, c, *o in lines:
        f = F(s, o[0] if o else 'Inter-ExtraBold'); d.text((x + cx * w, y + cy * h), t, font=f, fill=c, anchor='mm')
    at[name] = [x / W, 1 - (y + h) / H, (x + w) / W, 1 - y / H]
board('cafe', 0, 0, 420, 150, '#3a2a25', [('Cà Phê', .5, .40, 78, '#e9dcc4', 'Inter-BoldItalic'), ('32 VẠN BẢO', .36, .84, 24, '#d9c7a6')])
board('clinic', 420, 0, 360, 200, '#e4e4e0', [('PHÒNG KHÁM', .5, .40, 46, '#c0272d'), ('32 VẠN BẢO', .5, .68, 22, '#7a2a4a')], None); d.rectangle([420, 172, 779, 199], fill='#a8325e')
board('land', 780, 0, 116, 344, '#e2c02c', [('32', .5, .10, 40, '#7a6a1a'), ('NHÀ', .5, .36, 42, '#b8321f'), ('ĐẤT', .5, .52, 42, '#b8321f'), ('MUA BÁN', .5, .74, 20, '#7a2a1a'), ('CHO THUÊ', .5, .84, 20, '#7a2a1a')])
board('grocer', 0, 200, 640, 104, '#7da83a', [('TẠP HÓA', .27, .50, 54, '#c4261d'), ('HOA QUẢ', .74, .50, 54, '#c4261d')], '#2f55a8')
board('porridge', 0, 304, 400, 96, '#cfd8d8', [('CHÁO', .30, .5, 52, '#c43a2a'), ('35', .72, .5, 52, '#c43a2a')], '#8aa0a4')
board('hotel', 400, 304, 200, 96, '#5f8f8a', [('HOTEL', .5, .5, 46, '#f0ead8')])
board('gold', 0, 400, 400, 80, '#5a2320', [('MAY ĐO', .28, .5, 40, '#d9a53a'), ('SỬA CHỮA', .72, .5, 34, '#d9a53a')])
board('n51', 640, 200, 100, 75, '#1f3a86', [('51', .5, .5, 46, '#f2f2ee')], '#f2f2ee'); board('n32', 640, 276, 100, 75, '#1f3a86', [('32', .5, .5, 46, '#f2f2ee')], '#f2f2ee'); board('n35', 640, 352, 100, 75, '#1f3a86', [('35', .5, .5, 46, '#f2f2ee')], '#f2f2ee'); board('n37', 740, 352, 100, 75, '#1f3a86', [('37', .5, .5, 46, '#f2f2ee')], '#f2f2ee')
board('ngo49', 780, 472, 150, 40, '#2a4f9a', [('NGÕ 49', .5, .34, 17, '#eef0f4'), ('PHỐ VẠN BẢO', .5, .76, 11, '#eef0f4')])
board('gate', 640, 428, 136, 40, '#1f332b', [('CẤM Ô TÔ VÀO SÂN', .5, .5, 14, '#e2822a')])
board('red', 400, 400, 240, 112, '#a8443a', [('PHỞ', .5, .5, 62, '#f0d25a')], None)
board('paper', 840, 352, 92, 120, '#d9c95a', [('CHO THUÊ', .5, .2, 15, '#9a2a1a')]); [d.rectangle([852, 392 + i * 14, 852 + 60 + (i * 13) % 14, 397 + i * 14], fill='#8a8250') for i in range(5)]
a = np.asarray(im).astype(float); r = np.random.default_rng(3); n = np.asarray(Image.fromarray((r.random((H // 16, W // 16)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255; a = a * (.86 + .2 * n[..., None]) * .97; Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5)).save('tex/boards.webp', quality=86); json.dump(at, open('boards.json', 'w')); print(os.path.getsize('tex/boards.webp'), list(at))
# the hairdresser's black board at 49, what it says and not whose it is
im = Image.new('RGB', (768, 192), '#18181a'); d = ImageDraw.Draw(im); d.rectangle([236, 34, 532, 160], outline='#e2e2e0', width=9); d.text((292, 37), 'Hair', font=F(30, 'Inter-Bold'), fill='#ecebe8', anchor='mm', stroke_width=8, stroke_fill='#18181a'); d.text((384, 102), 'CẮT TÓC', font=F(56), fill='#ecebe8', anchor='mm'); im.save('/home/claude/vb/make/tex/sign49.webp', quality=86)
