"""python3 pick.py t x,y x,y …: what the ray through a pixel of the 800×450 picture of frame t meets (shapes as drawn now)"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); sys.path.insert(0,'/home/claude/vb/make')
import numpy as np, block32 as B, sortho as SO; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
S=SO.load(); ms=[B.fifth().done(),B.lower().done()]+([B.outside_all(2013).done()] if 'far' in sys.argv else []); P=[];T=[];N=[];n=0
for i,m in enumerate(ms):
    P.append(m['P']); T.append(m['T']+n); n+=len(m['P']); N+=[('5 ' if i==0 else 'L ' if i==1 else 'far ')+(m['mats'][k] if 'mats' in m else str(k)) for k in m['M']]
V=np.concatenate(P).astype(np.float32)[np.concatenate(T)]; sc=rtcs.EmbreeScene(); TriangleMesh(sc,V)
t=float(sys.argv[1]); R,tv=S.rt(S.cam[t]); eye=-R.T@tv; print('camera',eye.round(2)); f=1075*800/1280
for a in sys.argv[2:]:
    if ',' not in a: continue
    x,y=[float(v) for v in a.split(',')]; d=np.array([(x-400)/f,(y-225)/f,1.])@R; d/=np.linalg.norm(d); o=eye.copy(); out=[]
    for _ in range(3):
        r=sc.run(np.float32([o]),np.float32([d]),query='INTERSECT',output=True); p=r['primID'][0]
        if p<0: break
        h=o+d*r['tfar'][0]; out.append(f"{N[p]} {h.round(2)}"); o=h+d*1e-3
    print(a,' | '.join(out))
