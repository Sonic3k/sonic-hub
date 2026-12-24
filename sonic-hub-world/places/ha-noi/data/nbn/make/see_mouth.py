"""python3 see_mouth.py <98|14> <out> <spp> <hour> "x,y,z,heading,pitch,fov" … (the region's metres and headings): Đội Cấn and the lane together"""
import sys, school, lane, doican, signs, numpy as np, cv2, time; from common import *; from look import *; import stsets
A_ = stsets.atlas(); SG = signs.Atlas('b_school', 2048); school.boards(SG); lane.boards(SG); SG.pack(); print('atlas', [round(v) for v in np.array(cv2.imread('/home/claude/nbn/make/tex/b_school.webp').shape)]); M.update(SG.mat()); M['tubes'] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='tube')
era, out, spp, hour = sys.argv[1:5]; k = Kit(lm=14); t = time.time(); lane.shapes(k, SG, era); (doican.shapes14 if era == '14' else doican.shapes98)(k, A_); m = k.done(); print(len(m['T']), 'triangles', round(time.time() - t, 1), 's'); L = Look(m, hour); ims = []
for q in sys.argv[5:]: x, y, z, h, p, f = [float(v) for v in q.split(',')]; ims.append(L.pic(x, y, z, h, p, f, W=900, H=560, spp=int(spp)))
while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(f'/home/claude/nbn/shots/{out}.jpg', np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]), [1, 90]); print(round(time.time() - t, 1), 's')
