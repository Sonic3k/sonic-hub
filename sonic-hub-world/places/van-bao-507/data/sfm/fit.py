# fit rooms to pictures: cameras and sizes together, from corners read off frames
import numpy as np,cv2
from scipy.optimize import least_squares
KV=np.array([[1074.8,0,640],[0,1076.7,360],[0,0,1]]); DV=np.array([-0.03703,0.03039,0.00123,-0.00006])
def euler(h,p,r):   # heading (0 = -z north, 90 = +x east), pitch up, roll → rows right, down, forward
    h,p,r=np.radians([h,p,r]); f=np.array([np.sin(h)*np.cos(p),np.sin(p),-np.cos(h)*np.cos(p)]); ri=np.array([np.cos(h),0,np.sin(h)]); d=-np.cross(ri,f)*1.0; d=np.cross(f,ri); c,s=np.cos(r),np.sin(r); return np.array([c*ri+s*d,-s*ri+c*d,f])
class Fit:
    def __init__(s): s.p={}; s.pri={}; s.fr={}; s.ob=[]
    def par(s,**k):
        for n,(v,sd) in k.items(): s.p[n]=v; s.pri[n]=(v,sd)
    def frame(s,n,pos,hpr,K=KV,D=DV,f=None): s.fr[n]=dict(x=[*pos,*hpr],K=K,D=D,f=f)
    def see(s,fr,pts,sd=3.):
        for (px,py),X in pts: s.ob.append((fr,px,py,X,sd))
    def pack(s): s.names=list(s.p); s.fn=list(s.fr); return np.array([s.p[n] for n in s.names]+[v for f in s.fn for v in s.fr[f]['x']]+[s.fr[f]['f'] or 0 for f in s.fn])
    def unpack(s,v):
        q=dict(zip(s.names,v)); i=len(s.names); C={f:v[i+6*j:i+6*j+6] for j,f in enumerate(s.fn)}; i+=6*len(s.fn); F={f:v[i+j] for j,f in enumerate(s.fn)}; return q,C,F
    def proj(s,f,X,C,F):
        R=euler(*C[f][3:]); P=R@(np.asarray(X,float)-C[f][:3]); K=s.fr[f]['K'].copy(); D=s.fr[f]['D']
        if s.fr[f]['f']: K[0,0]=K[1,1]=F[f]
        if P[2]<.05: return np.array([1e4,1e4])
        return cv2.projectPoints(P.reshape(1,1,3),np.zeros(3),np.zeros(3),K,np.array(D,float))[0].reshape(2)
    def res(s,v):
        q,C,F=s.unpack(v); r=[]
        for f,px,py,X,sd in s.ob:
            u=s.proj(f,X(q),C,F); 
            if px is not None: r.append((u[0]-px)/sd)
            if py is not None: r.append((u[1]-py)/sd)
        for n in s.names: a,sd=s.pri[n]; r.append((q[n]-a)/sd if sd else 0)
        for f in s.fn:
            if s.fr[f]['f']: r.append((F[f]-s.fr[f]['f'])/12)
            r.append(C[f][5]/6)
        return np.clip(np.array(r),-300,300)
    def solve(s,show=True):
        v=s.pack(); 
        for l in ('soft_l1','soft_l1'): o=least_squares(s.res,v,loss=l,f_scale=1.5,x_scale='jac',max_nfev=400); v=o.x
        s.v=v; s.q,s.C,s.F=s.unpack(v); J=o.jac; cov=np.linalg.pinv(J.T@J); sd=np.sqrt(np.diag(cov))
        if show:
            print(' '.join(f'{n}={s.q[n]:.3f}±{sd[i]:.3f}' for i,n in enumerate(s.names)))
            for f in s.fn: print(f,'cam',np.round(s.C[f],2),'f %.0f'%s.F[f])
            for f,px,py,X,sd_ in s.ob:
                u=s.proj(f,X(s.q),s.C,s.F); e=np.array([0 if px is None else u[0]-px,0 if py is None else u[1]-py])
                if np.abs(e).max()>6: print('  off',f,(px,py),e.round(1))
        return s.q
    def hit(s,f,px,py,ax,val):
        K=s.fr[f]['K'].copy(); 
        if s.fr[f]['f']: K[0,0]=K[1,1]=s.F[f]
        q=cv2.undistortPoints(np.array([[[px,py]]],float),K,np.array(s.fr[f]['D'],float)).reshape(2); R=euler(*s.C[f][3:]); d=R.T@np.array([q[0],q[1],1]); c=s.C[f][:3]; k=(val-c[ax])/d[ax]; return (c+k*d).round(3)
    def _none(s): pass
def tri(F,*obs):
    """a point seen in two or more fitted frames"""
    A=np.zeros((3,3));b=np.zeros(3)
    for f,px,py in obs:
        K=F.fr[f]['K'].copy()
        if F.fr[f]['f']: K[0,0]=K[1,1]=F.F[f]
        q=cv2.undistortPoints(np.array([[[px,py]]],float),K,np.array(F.fr[f]['D'],float)).reshape(2); d=euler(*F.C[f][3:]).T@np.array([q[0],q[1],1]); d/=np.linalg.norm(d); m=np.eye(3)-np.outer(d,d); A+=m; b+=m@F.C[f][:3]
    X=np.linalg.solve(A,b); return X.round(3),[np.hypot(*(F.proj(f,X,F.C,F.F)-[px,py])).round(1) for f,px,py in obs]
