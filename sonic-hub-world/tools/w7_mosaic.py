"""Round 7 survey: contact sheets of pictures of any size, their labels written on.
python3 tools/w7_mosaic.py <list.json> <dir> <out-prefix> [cols rows [scale]]  (items {name, label?})"""
import json, sys
from PIL import Image, ImageDraw
L = json.load(open(sys.argv[1])); d = sys.argv[2]; pre = sys.argv[3]
cols, rows = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (3, 3)
sc = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
per = cols * rows
w0, h0 = Image.open(f"{d}/{L[0]['name']}.png").size; W, H = int(w0 * sc), int(h0 * sc)
for k in range(0, len(L), per):
    S = Image.new('RGB', (W * cols, H * rows), '#000')
    for i, it in enumerate(L[k:k + per]):
        try: im = Image.open(f"{d}/{it['name']}.png").convert('RGB').resize((W, H))
        except FileNotFoundError: continue
        x, y = (i % cols) * W, (i // cols) * H; S.paste(im, (x, y)); g = ImageDraw.Draw(S)
        lab = it.get('label', it['name']); g.rectangle([x, y, x + 7 * len(lab) + 6, y + 14], fill='#000'); g.text((x + 3, y + 2), lab, fill='#fff')
    S.save(f"{pre}{k // per + 1}.png"); print(f"{pre}{k // per + 1}.png")
