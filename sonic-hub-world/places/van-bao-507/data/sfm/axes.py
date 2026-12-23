# the three main directions of the rooms, from the straight lines in the frames and the solved rotations
import cv2,sys
from lib import *
def segs(img,cam,n=90):
    g=cv2.imread(img,0); L=cv2.createLineSegmentDetector(0).detect(g)[0]
    if L is None: return np.zeros((0,4))
    L=L.reshape(-1,4); l=np.hypot(L[:,0]-L[:,2],L[:,1]-L[:,3]); k=np.argsort(-l)[:n]; k=k[l[k]>45]; return L[k]
def und(cam,P):
    K=np.array([[cam.params[0],0,cam.params[2]],[0,cam.params[1],cam.params[3]],[0,0,1]]); D=np.array(cam.params[4:8])
    q=cv2.undistortPoints(P.reshape(-1,1,2).astype(np.float64),K,D).reshape(-1,2); return np.c_[q,np.ones(len(q))]
def normals(F,cam,imgs,step=1):
    N=[];W=[]
    for n in sorted(F)[::step]:
        R,t,i=F[n]; L=segs(f'{imgs}/{i.name}',cam)
        if len(L)==0: continue
        a=und(cam,L[:,:2]);b=und(cam,L[:,2:]); c=np.cross(a,b); c/=np.linalg.norm(c,axis=1)[:,None]
        N.append(c@R); W.append(np.hypot(L[:,0]-L[:,2],L[:,1]-L[:,3]))
    return np.concatenate(N),np.concatenate(W)
def frame(N,W,up0,tol=.012,seed=0):
    # up0: rough up (from the cameras); vertical = direction best at right angles to the most line normals, near up0
    rng=np.random.default_rng(seed); W=np.minimum(W,300)
    def score(D): return ((np.abs(N@D.T)<tol)*W[:,None]).sum(0)
    def best(cands):
        s=np.concatenate([score(cands[i:i+400]) for i in range(0,len(cands),400)]); return cands[s.argmax()],s.max()
    def refine(d,within=None):
        for tl in (.02,.012,.008,.006):
            k=np.abs(N@d)<tl; A=(N[k]*W[k][:,None]).T@N[k]; w,v=np.linalg.eigh(A); e=v[:,0]; d=e*np.sign(e@d)
        return d
    c=up0+rng.normal(0,.12,(6000,3)); c/=np.linalg.norm(c,axis=1)[:,None]; v,_=best(c); v=refine(v)
    a=np.cross(v,[1,.123,.2]); a/=np.linalg.norm(a); b=np.cross(v,a); th=np.linspace(0,np.pi,3600,endpoint=False)
    H=np.cos(th)[:,None]*a+np.sin(th)[:,None]*b; s=np.concatenate([score(H[i:i+400]) for i in range(0,3600,400)])
    s2=s+np.roll(s,1800); i=s2.argmax(); h=H[i]; g=np.cross(v,h)
    return v,h,g,s2.max()/W.sum(),s
if __name__=='__main__':
    m,imgs=sys.argv[1],sys.argv[2]; r,F=load(m); cam=list(r.cameras.values())[0]
    up=-np.mean([R[1] for R,t,_ in F.values()],0); up/=np.linalg.norm(up)
    N,W=normals(F,cam,imgs,max(1,len(F)//350)); v,h,g,q,s=frame(N,W,up); print(len(N),'vertical',v.round(4),'h',h.round(4),'g',g.round(4),'share %.2f'%q)
    np.save(m+'/axes.npy',np.stack([h,v,g]))
