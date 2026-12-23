import pycolmap,numpy as np
def load(p):
    r=pycolmap.Reconstruction(p); F={}
    for i in r.images.values():
        if not i.has_pose: continue
        n=int(i.name.split('.')[0]); T=i.cam_from_world() if callable(i.cam_from_world) else i.cam_from_world
        F[n]=(np.array(T.rotation.matrix()),np.array(T.translation),i)
    return r,F
def runs(ns,step=6):
    ns=sorted(ns); o=[]; s=p=ns[0]
    for n in ns[1:]:
        if n-p>step*3: o.append((s,p)); s=n
        p=n
    o.append((s,p)); return o
