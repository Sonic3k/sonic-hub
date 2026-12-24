"""python3 ngoai.py <folder of ngoai.mjs> <out>: the five squares of each floor, day and hour, side by side in one file for the page"""
import sys, cv2, numpy as np; from PIL import Image
src, out = sys.argv[1:3]
for y in ('2009', '2012'):
    for h in ('sang', 'chieu', 'toi'):
        for f in ('duoi', 'tren'): Image.fromarray(np.ascontiguousarray(np.hstack([cv2.imread(f'{src}/ngoai-{y}-{h}-{f}{i}.png')[..., ::-1] for i in range(5)]))).save(f'{out}/ngoai-{y}-{h}-{f}.webp', quality=78, method=6)
