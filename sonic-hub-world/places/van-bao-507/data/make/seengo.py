"""python3 seengo.py <out> <spp> [--hour=chieu|sang|toi] x,z,heading[,pitch[,fov[,eye height]]] …: the alley, the lanes and the estate together, seen by a walker"""
import sys, cv2; from seealley import *; import light
A = [a for a in sys.argv[1:] if a[:2] != '--']; H = next((a[7:] for a in sys.argv if a[:7] == '--hour='), None); out, spp = A[0], int(A[1])
if H:
    from flatall import LAMPS
    from bake_out import without; ks = [N.ngo(), B.outside_all(2013)]; ms = [k.done() for k in ks]; ms[1] = without(ms[1], 'beyond'); q = light.hour(H, True); m = join(ms); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=sum((lampsof(x, LAMPS[H]) for x in ms), []), portals=(), pshare=0); L.auto = True
else: L = looker()
I = []
for a in A[2:]:
    v = [float(q) for q in a.split(',')]; x, z, h = v[:3]; p, f, e = (v[3:] + [0, 72, 1.6][len(v) - 3:]); r, t = np.radians(h), np.radians(p); d = np.array([np.sin(r) * np.cos(t), np.sin(t), -np.cos(r) * np.cos(t)]); s = np.array([np.cos(r), 0, np.sin(r)]); W, Q = (640, 400) if "--small" in sys.argv else (960, 600)
    im = L.pic(eye=np.array([x, G + e if e < 5 else e - 100, z]), R=np.stack([s, np.cross(d, s), d]), f=W / 2 / np.tan(np.radians(f / 2)), W=W, H=Q, spp=spp, ex=1., depth=5).copy(); cv2.putText(im, a, (8, 24), 0, .6, (0, 255, 255), 2); I.append(im); print(a, flush=True)
while len(I) % 2: I.append(np.zeros_like(I[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([np.hstack(I[i:i + 2]) for i in range(0, len(I), 2)]), [1, 86])
