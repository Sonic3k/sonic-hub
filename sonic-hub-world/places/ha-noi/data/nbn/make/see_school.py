"""python3 see_school.py <98|14> <out> <spp> <hour> [over] [part=school,lane] "u,y,v,heading,pitch,fov" … (the school's own metres and headings: 0 its north)"""
import sys, school, lane, signs, numpy as np, cv2, time; from common import *; from look import *
SG = signs.Atlas('b_school', 2048); school.boards(SG); lane.boards(SG); SG.pack(); M.update(SG.mat()); M['tubes'] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='tube')
def world(q):
    if q[0] == 'N': t_, y, L_, h, p, f = [float(x) for x in q[2:].split(',')]; q = f'{47.2 + t_ * .995 + L_ * .0993},{y},{-.5 + t_ * .0993 - L_ * .995},{h + 5.7},{p},{f}'
    u, y, v, h, p, f = [float(x) for x in q.split(',')]; c, s = np.cos(np.radians(school.RY)), np.sin(np.radians(school.RY)); return school.OX + u * c + v * s, y, school.OZ - u * s + v * c, h - school.RY, p, f
if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if '=' not in a]; O = dict(a.split('=') for a in sys.argv[1:] if '=' in a); era, out, spp, hour = A[:4]; a = A[4:]; over = a[0] == 'over'; a = a[1:] if over else a; k = Kit(lm=14); t = time.time(); part = O.get('part', 'school,lane').split(',')
    if 'school' in part: school.shapes(k, SG, era)
    if 'lane' in part: lane.shapes(k, SG, era)
    m = k.done(); print(len(m['T']), 'triangles', round(time.time() - t, 1), 's'); import bake; L = Look(m, hour, lamps=bake.lampsof(m, bake.lampset('nbn', hour)), over=over); ims = []; W, H = [int(v) for v in O.get('size', '720x480').split('x')]
    for q in a: x, y, z, h, p, f = world(q); ims.append(L.pic(x, y, z, h, p, f, W=W, H=H, spp=int(spp)))
    while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'/home/claude/nbn/shots/{out}.jpg', np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]), [1, 90]); print(round(time.time() - t, 1), 's')
