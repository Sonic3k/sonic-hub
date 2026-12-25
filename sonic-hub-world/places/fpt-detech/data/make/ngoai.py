"""python3 ngoai.py <folder of ngoai.mjs> <out>: the squares of each floor, day and hour in one file for the page (view.js: ROW in a row), and what the walls round the yard behind wear"""
import base, sys, glob, shutil, cv2, numpy as np; from PIL import Image
src, out = sys.argv[1:3]; [shutil.copy(f'{base.TEX}/ngoai-{n}.webp', out) for n in ('vach', 'san', 'ton')]
for y in ('2009', '2012'):
    for h in ('sang', 'chieu', 'toi'):
        for f, R in (('duoi', 4), ('tren', 5)):
            q = [cv2.imread(f'{src}/ngoai-{y}-{h}-{f}{i}.png')[..., ::-1] for i in range(len(glob.glob(f'{src}/ngoai-{y}-{h}-{f}[0-9].png')))]; q += [np.zeros_like(q[0])] * (-len(q) % R)
            Image.fromarray(np.ascontiguousarray(np.vstack([np.hstack(q[i:i + R]) for i in range(0, len(q), R)]))).save(f'{out}/ngoai-{y}-{h}-{f}.webp', quality=78, method=6)
