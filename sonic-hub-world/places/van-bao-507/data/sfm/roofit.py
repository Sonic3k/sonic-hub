import around as A, numpy as np, cv2
from scipy.optimize import least_squares
G=A.LOG; M0=G.M.copy(); i=G.p.near(173.5); R=G.p.R[i]
O=dict(NW=(1097,387,3),NE=(282,298,4),SE=(35,281,4),FN=(722,213,3),FS=(328,232,3))
def P(q):
    x,y,z,D,rise,th,rr=q[:7]; t=np.radians(th); e=np.array([np.cos(t),0,np.sin(t)]); w=np.array([-np.sin(t),0,np.cos(t)]); up=np.array([0,1.,0]); NW=np.array([x,y,z]); return dict(NW=NW,NE=NW+e,SE=NW+e+w*D,FN=NW+e*.5+w*rr+up*rise,FS=NW+e*.5+w*(D-rr)+up*rise)
def px(X,tilt=(0,0)):
    a,b=np.radians(tilt); T=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])@np.array([[np.cos(b),-np.sin(b),0],[np.sin(b),np.cos(b),0],[0,0,1.]]); r=R@(M0.T@(T@X)); return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
for rr0,pr in ((.5,.02),(.42,.02),(.5,9.),):
  for tl in (0,1):
    f=lambda q: np.concatenate([np.concatenate([(px(X,q[7:9])-O[n][:2])/O[n][2] for n,X in P(q).items()]),[(q[6]-rr0)/pr,q[7]/(1.5 if tl else .01),q[8]/(1.5 if tl else .01)]])
    best=None
    for th in (-25,-10,0,10,25):
        for z in (.8,1.2,1.8,2.6):
            try: r=least_squares(f,[-1.,-.05,z,1.4,.14,th,rr0,0,0],loss='soft_l1')
            except Exception: continue
            if best is None or r.cost<best.cost: best=r
    q=best.x; W=6.2; print('run/W',rr0,'tilt free' if tl else 'tilt 0','cost',round(best.cost,2),dict(zip('x y z D rise th run tx tz'.split(),[round(float(v),3) for v in q])),{n:(px(X,q[7:9])-O[n][:2]).round(0).tolist() for n,X in P(q).items()}); print('   for W 6.2: NW from the camera',(q[:3]*W).round(2),'D',round(q[3]*W,2),'rise',round(q[4]*W,2))
