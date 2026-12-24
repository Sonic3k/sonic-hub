"""python3 see_st.py <dc|…> <98|10|14> <out> <spp> <hour> [over] "x,y,z,heading,pitch,fov" … (the region's frame; G: before = Liễu Giai's own u,y,v,heading)"""
import sys, signs, sboards, numpy as np, cv2, time; from common import *; from look import *; import gr
LG = gr.Frame(-330.7, -150, 11.14)
def spot(q):
    if q[:2] == 'G:': u, y, v, h, p, f = [float(x) for x in q[2:].split(',')]; x, z = LG.pt(u, v); return x, y, z, h - 11.14, p, f
    return [float(x) for x in q.split(',')]
if __name__ == '__main__':
    what, era, out, spp, hour = sys.argv[1:6]; a = sys.argv[6:]; over = 'over' in a; a = [q for q in a if q != 'over']; SG = signs.Atlas('b_pho', 4096); sboards.boards(SG); SG.pack(); M.update(SG.mat()); k = Kit(lm=14); t = time.time()
    import streets; streets.draw(k, SG, what, era); m = k.done(); print(len(m['T']), 'triangles', round(time.time() - t, 1), 's'); L = Look(m, hour, over=over); ims = [L.pic(*spot(q)[:3], *spot(q)[3:], W=720, H=480, spp=int(spp)) for q in a]
    while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'/home/claude/nbn/shots/{out}.jpg', np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]), [1, 88]); print(round(time.time() - t, 1), 's')
