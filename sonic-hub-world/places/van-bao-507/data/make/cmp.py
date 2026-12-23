"""python3 cmp.py <out> <names,…> <hour> [evaluate js]: the page from the places the camera stood in, the video's frame under each"""
import sys, subprocess, os, cv2, numpy as np
sys.path.insert(0, '/home/claude/vb/make'); from see3 import *; from see import *
from see2 import *
def main():
    out, names, hour = sys.argv[1], sys.argv[2].split(','), sys.argv[3]; T = dict(R1=(3109, 64.4), R2=(3109, 70.9), R3=(3109, 79.0), S1=(3109, 224.6), S2=(3109, 228.4), S3=(3109, 283.6), H1=(3109, 16), H2=(3109, 4)); T.update(B=(3109, 122.6), A=(3109, 110.6), E=(3109, 291.6), K1=(3109, 127.6), K2=(3109, 131.9), K3=(3109, 150.2))
    poses = [];
    for n in names: e, h, f, (w, H) = POSE[n]; poses.append(','.join(str(round(float(v), 3)) for v in (*e, h[0], h[1])))
    f, H = POSE[names[0]][2], POSE[names[0]][3][1]; fov = 2 * np.degrees(np.arctan(H / 2 / f)); env = dict(os.environ, PLAYWRIGHT='/opt/npm-tools', FOV=str(fov)); subprocess.run(['node', '/home/claude/vb/shot2.mjs', 'van-bao-507', 'cmp', '960', '540', ';'.join(poses), hour, ''], env=env, timeout=500)
    a = [cv2.imread(f'/home/claude/vb/sheets/cmp_{i}.png') for i in range(len(names))]; b = [cv2.resize(vframe(*T[n]), (960, 540), interpolation=cv2.INTER_AREA) for n in names]; c = 2; rows = []
    for i in range(0, len(names), c):
        A, B = a[i:i + c], b[i:i + c]
        while len(A) < c: A.append(np.zeros_like(A[0])); B.append(np.zeros_like(A[0]))
        rows += [np.hstack(A), np.hstack(B)]
    cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack(rows), [1, 90])
main()
