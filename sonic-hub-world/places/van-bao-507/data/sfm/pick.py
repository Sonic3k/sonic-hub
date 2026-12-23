# a point clicked in two or more frames -> where it is; and back again
import numpy as np,cv2
K=np.array([[1074.8171320991491,0,640],[0,1076.7262219113802,360],[0,0,1]]); D=np.array([-0.037029535055936605,0.03039293318231398,0.0012325746683475773,-5.7842666635231005e-05])
class Piece:
    def __init__(s,f,sc=1,M=np.eye(3),o=(0,0,0)):
        z=np.load(f); s.n=z['n']; s.R=z['R']; s.t=z['t']; s.c=z['c']; s.P=z['P']; s.C=z['C']; s.f=f
        s.set(sc,M,o)
    def set(s,sc,M,o): s.sc=sc; s.M=np.array(M,float); s.o=np.array(o,float)       # real = sc*M@p + o
    def near(s,t):
        i=np.abs(s.n/29.97-t).argmin(); return i
    def ray(s,t,x,y):
        i=s.near(t); q=cv2.undistortPoints(np.array([[[x,y]]],float),K,D).reshape(2); d=s.R[i].T@np.array([q[0],q[1],1]); d/=np.linalg.norm(d); return s.c[i],d,i
    def at(s,*obs):
        A=np.zeros((3,3));b=np.zeros(3); 
        for t,x,y in obs:
            c,d,i=s.ray(t,x,y); m=np.eye(3)-np.outer(d,d); A+=m; b+=m@c
        X=np.linalg.solve(A,b); e=[np.hypot(*(s.px(t,X,raw=True)-[x,y])) for t,x,y in obs]
        ang=0
        for a in obs:
            for c in obs: ang=max(ang,np.degrees(np.arccos(np.clip(s.ray(*a)[1]@s.ray(*c)[1],-1,1))))
        return s.sc*s.M@X+s.o,np.round(e,1),round(ang,1)
    def px(s,t,X,raw=False):
        i=s.near(t) if not isinstance(t,(int,np.integer)) else t
        if not raw: X=s.M.T@((np.array(X)-s.o)/s.sc)
        p=s.R[i]@(X-s.c[i]); 
        if p[2]<=0: return np.array([np.nan,np.nan])
        return cv2.projectPoints(p.reshape(1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(2)
    def hit(s,t,x,y,ax,v):   # where the ray through a pixel meets the plane (real coordinate ax = v)
        c,d,i=s.ray(t,x,y); c=s.sc*s.M@c+s.o; d=s.M@d; k=(v-c[ax])/d[ax]; return c+k*d
    def cam(s,t): return s.sc*s.M@s.c[s.near(t)]+s.o
