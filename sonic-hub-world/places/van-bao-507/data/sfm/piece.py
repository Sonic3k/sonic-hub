# one rigid piece of a model: frames of a time span, turned square to the rooms
from axes import *
from collections import Counter
def piece(m,imgs,spans,seed=0,maxerr=1.5,minlen=3):
    r,F=load(m); cam=list(r.cameras.values())[0]
    G={n:F[n] for n in F if any(a<=n/29.97<b for a,b in spans)}
    up=-np.mean([R[1] for R,t,_ in G.values()],0); up/=np.linalg.norm(up)
    N,W=normals(G,cam,imgs,max(1,len(G)//200)); 
    v,h,g,q,s=frame(N,W,up,seed=seed)
    A=np.stack([h,-v,g]); 
    if np.linalg.det(A)<0: A[2]*=-1
    ids={G[n][2].image_id for n in G}; P=[];C=[];Q=[]
    for k,p in r.points3D.items():
        c=len({e.image_id for e in p.track.elements}&ids)
        if c>=minlen and p.error<maxerr: P.append(p.xyz); C.append(p.color); Q.append(c)
    P=np.array(P)@A.T; cams={n:(R@A.T,t,-(A@(R.T@t))) for n,(R,t,_) in G.items()}
    return A,P,np.array(C),np.array(Q),cams,cam
if __name__=='__main__':
    import sys
