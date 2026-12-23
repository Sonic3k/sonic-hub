"""the true vertical of each frame, from its own upright edges; and what the solved piece says it is"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from ortho import *
lsd=cv2.createLineSegmentDetector()
def segs(im,minl=60):
    s=lsd.detect(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY))[0]
    if s is None: return np.zeros((0,3)),np.zeros(0)
    s=s.reshape(-1,4); l=np.hypot(s[:,2]-s[:,0],s[:,3]-s[:,1]); s=s[l>minl]; l=l[l>minl]
    a=cv2.undistortPoints(s[:,:2].reshape(-1,1,2).astype(float),K,D).reshape(-1,2); b=cv2.undistortPoints(s[:,2:].reshape(-1,1,2).astype(float),K,D).reshape(-1,2); m=np.cross(np.c_[a,np.ones(len(a))],np.c_[b,np.ones(len(b))]); return m/np.linalg.norm(m,axis=1)[:,None],l
def vert(im,guess,lim=30,tol=.012,seed=0,k=1500):
    """down, in the camera's axes, near guess (degrees)"""
    N,L=segs(im); r=np.random.default_rng(seed); best=(0,None); c=np.cos(np.radians(lim))
    if len(N)<6: return None,0
    for _ in range(k):
        i,j=r.integers(len(N),size=2); v=np.cross(N[i],N[j]); q=np.linalg.norm(v)
        if q<.03: continue
        v/=q; v*=np.sign(v@guess)
        if v@guess<c: continue
        w=(L*(np.abs(N@v)<tol)).sum()
        if w>best[0]: best=(w,v)
    if best[1] is None: return None,0
    v=best[1]
    for _ in range(4): s=np.abs(N@v)<tol; vt=np.linalg.svd(N[s]*np.sqrt(L[s])[:,None])[2]; v=vt[-1]*np.sign(vt[-1]@v)
    return v,best[0]/L.sum()
if __name__=='__main__':
    f,v=sys.argv[1],int(sys.argv[2]); p=Piece(f); np.set_printoptions(precision=2,suppress=True)
    for i in range(0,len(p.n),max(1,len(p.n)//22)):
        im=frame(v,p.n[i]); g=p.R[i]@np.array([0,1.,0]); d,w=vert(im,g)
        if d is None: print(round(p.n[i]/29.97,1),'-'); continue
        q=p.R[i].T@d; print(round(p.n[i]/29.97,1),'share',round(float(w),2),'down in the piece',q,'off',round(float(np.degrees(np.arccos(np.clip(q[1],-1,1)))),1))
