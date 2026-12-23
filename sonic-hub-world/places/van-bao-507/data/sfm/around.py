"""views out of the house, in the flat's axes (x east, y up, z south; metres): the turns from the solved pieces, set by the Lotte tower; where the camera stood by hand"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from ortho import *
def ry(a): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
class View:
    def __init__(s,f,v,E,S,turn,at,scale):
        """E, S: the piece's directions to the east and to the south; turn: degrees added to every bearing; at: (time, where the camera was then)"""
        s.p=Piece(f); s.v=v; s.M=ry(-turn)@np.stack([np.array(E,float),[0,-1.,0],np.array(S,float)]); t0,o=at; s.k=scale; s.o=np.array(o,float)-scale*s.M@s.p.c[s.p.near(t0)]
    def cam(s,t): return s.k*s.M@s.p.c[s.p.near(t)]+s.o
    def ray(s,t,x,y): c,d,i=s.p.ray(t,x,y); return s.cam(t),s.M@d
    def bearing(s,t,x,y): c,d=s.ray(t,x,y); return np.degrees(np.arctan2(d[0],-d[2]))%360,np.degrees(np.arcsin(d[1]))
    def px(s,t,X): return s.p.px(s.p.near(t),s.p.c[s.p.near(t)]+s.M.T@((np.asarray(X,float)-s.cam(t))),raw=True) if False else s._px(t,X)
    def _px(s,t,X):
        i=s.p.near(t); q=s.p.R[i]@(s.M.T@(np.asarray(X,float)-s.cam(t))); return cv2.projectPoints(q.reshape(1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(2) if q[2]>0 else np.array([np.nan]*2)
    def on(s,t,x,y,n,d): c,r=s.ray(t,x,y); n=np.array(n,float); return c+r*((d-n@c)/(n@r))
def meet(*obs):
    """where rays (view, t, x, y) come nearest each other, and how far they miss"""
    A=np.zeros((3,3));b=np.zeros(3); R=[]
    for v,t,x,y in obs: c,d=v.ray(t,x,y); m=np.eye(3)-np.outer(d,d); A+=m; b+=m@c; R.append((c,d))
    X=np.linalg.solve(A,b); return X,[round(float(np.linalg.norm(np.cross(X-c,d))),2) for c,d in R]
LOG=View('/home/claude/vb/sfm/L1.npz',3109,(0,0,1),(1,0,0),-7.0,(175.,(2.9,1.55,7.05)),.142)
LAN=View('/home/claude/vb/sfm/J0.npz',3110,(1,0,0),(0,0,-1),-3.0,(84.5,(-3.3,-.14,-3.4)),.95)      # turned between what the building's own lines say (-5.3, vp.py) and Lotte on the map (-2.6); stood by the corners of 507's cage (lanfix3.py)
GAL=View('/home/claude/vb/sfm/J2r.npz',3110,(0,0,1),(1,0,0),0,(1.,(1.2,1.55,-.4)),.47)
class Street:
    """the street from the parents' balcony (I0), upright by the houses' own edges"""
    def __init__(s,k=.22,at=(10.98,1.45,1.62)):
        z=np.load('/home/claude/vb/sfm/I0.npz'); u=np.load('/home/claude/vb/sfm/I0_up.npz'); s.p=Piece('/home/claude/vb/sfm/I0.npz'); s.v=3109; dn=u['down']; so=np.array([-1.,0,0]); so-=dn*(so@dn); so/=np.linalg.norm(so); ea=np.cross(-dn,so); ea=ea if ea[2]<0 else -ea
        s.M=np.stack([ea,-dn,so]); s.k=k; c=z['c']@s.M.T; s.o=np.array(at,float)-k*c.mean(0)
    cam=View.cam; ray=View.ray; bearing=View.bearing; on=View.on; _px=View._px
STR=Street()
def project(view,t,X):
    """points (…,3) → pixels (…,2) and depth"""
    X=np.asarray(X,float); i=view.p.near(t); q=((X-view.cam(t))@view.M)@view.p.R[i].T; z=q[...,2]; uv=cv2.projectPoints(np.where(z[...,None]>.05,q,1.).reshape(-1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(X.shape[:-1]+(2,)); return np.where(z[...,None]>.05,uv,-1e4),z
def grid(O,U,V,W,H,ppm):
    w,h=int(round(W*ppm)),int(round(H*ppm)); a,b=np.meshgrid((np.arange(w)+.5)/ppm,(np.arange(h)+.5)/ppm); return np.asarray(O,float)+a[...,None]*np.asarray(U,float)+b[...,None]*np.asarray(V,float)
_fr={}
def shot(view,t):
    n=int(view.p.n[view.p.near(t)]); 
    if (view.v,n) not in _fr: _fr[view.v,n]=frame(view.v,n)
    return _fr[view.v,n]
def rect(view,t,X):
    uv,z=project(view,t,X); im=shot(view,t); m=(uv[...,0]>3)&(uv[...,0]<im.shape[1]-4)&(uv[...,1]>3)&(uv[...,1]<im.shape[0]-4); u=uv.astype(np.float32); return cv2.remap(im,u[...,0],u[...,1],cv2.INTER_AREA if False else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT),m
def fuse(view,ts,X,ref=0,align=True,how='median',motion=cv2.MOTION_HOMOGRAPHY):
    """the same surface out of several frames, set onto the ref-th, the middle value of each point"""
    S=[rect(view,t,X) for t in ts]; R,M=S[ref]; g0=cv2.GaussianBlur(cv2.cvtColor(R,cv2.COLOR_BGR2GRAY),(0,0),1.2).astype(np.float32); out=[];ms=[]
    for j,(im,m) in enumerate(S):
        if align and j!=ref:
            w=np.eye(3,dtype=np.float32) if motion==cv2.MOTION_HOMOGRAPHY else np.eye(2,3,dtype=np.float32); mk=((M&m)*255).astype(np.uint8)
            if mk.mean()<12: continue
            try: cc,w=cv2.findTransformECC(g0,cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(0,0),1.2).astype(np.float32),w,motion,(3,60,1e-5),mk,5)
            except cv2.error: continue
            if cc<.6: continue
            f=cv2.warpPerspective if motion==cv2.MOTION_HOMOGRAPHY else cv2.warpAffine; im=f(im,w,(im.shape[1],im.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); m=f(m.astype(np.uint8)*255,w,(im.shape[1],im.shape[0]),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)>0
        a,b=cv2.meanStdDev(im,mask=((M&m)*255).astype(np.uint8)); a0,b0=cv2.meanStdDev(R,mask=((M&m)*255).astype(np.uint8)); im=np.clip((im-a.T)*(b0/np.maximum(b,1)).T.clip(.6,1.6)+a0.T,0,255) if (M&m).any() else im; out.append(im.astype(np.float32)); ms.append(m)
    A=np.stack(out); B=np.stack(ms); A[~B]=np.nan
    import warnings; warnings.simplefilter('ignore'); r=np.nanmedian(A,0); return np.nan_to_num(r).astype(np.uint8),B.any(0),len(out)
YAR=View('/home/claude/vb/sfm/J3.npz',3110,(0,0,-1),(-1,0,0),0,(91.,(-2.9,-.46,-2.63)),.51)
