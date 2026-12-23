"""the gallery's tiles (repeat .40 m) as the ruler: where the uprights stand along it"""
import numpy as np, cv2, sys; sys.path.insert(0,'/home/claude/vb/make')
from pick import K,D; from see import vframe
S={ # t: stars (column, row): pixel
 1.0:{(1,2):(602,557),(2,2):(710.4,561.7),(3,2):(818.8,565.4),(0,2):(495.8,555),(0,3):(525,518.3),(1,3):(623,520.8),(2,3):(720.8,523),(3,3):(820.8,523.8),(0,4):(552,486),(1,4):(639.6,488.3),(2,4):(725.8,489),(0,5):(570.8,459),(1,5):(650,460),(2,5):(730.4,462),(0,6):(585,435),(1,6):(658,436),(2,6):(733,437),(1,7):(664.6,416),(2,7):(735.4,417.5)},
}
def pose(t,pts=None):
    P=pts or S[t]; k=list(P); O=np.array([[c*.4,0,-r*.4] for c,r in k],float); I=np.array([P[q] for q in k],float); ok,rv,tv=cv2.solvePnP(O,I,K,D,flags=cv2.SOLVEPNP_IPPE if False else cv2.SOLVEPNP_ITERATIVE); e=cv2.projectPoints(O,rv,tv,K,D)[0].reshape(-1,2)-I; R=cv2.Rodrigues(rv)[0]; return R,tv.ravel(),np.hypot(*e.T)
def cam(R,t): return -R.T@t
def on(R,t,x,y,Y=0.):
    q=cv2.undistortPoints(np.array([[[x,y]]],float),K,D).reshape(2); d=R.T@np.array([*q,1]); c=cam(R,t); return c+d*(Y-c[1])/d[1]
def rect(t,R,tv,x0,x1,z0,z1,ppm,Y=0.):
    a,b=np.meshgrid(np.arange(x0,x1,1/ppm),np.arange(z0,z1,1/ppm)); X=np.stack([a,np.full_like(a,Y),b],-1); q=(X-cam(R,tv))@R.T; uv=cv2.projectPoints(np.where(q[...,2:]>.05,q,1.).reshape(-1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(a.shape+(2,)).astype(np.float32); return cv2.remap(vframe(3110,t),uv[...,0],uv[...,1],cv2.INTER_CUBIC)
if __name__=='__main__':
    R,t,e=pose(1.0); print('misses px',e.round(1),'camera',cam(R,t).round(3)); f=vframe(3110,1.0)
    im=rect(1.0,R,t,-1.2,2.,-7.2,1.2,160); 
    for x in np.arange(-1.2,2,.4): cv2.line(im,(int((x+1.2)*160),0),(int((x+1.2)*160),im.shape[0]),(0,255,255),1)
    for z in np.arange(-7.2,1.2,.4): cv2.line(im,(0,int((z+7.2)*160)),(im.shape[1],int((z+7.2)*160)),(0,255,255),1); cv2.putText(im,f'{z:.1f}',(2,int((z+7.2)*160)-3),0,.4,(80,255,80),1)
    cv2.imwrite('/home/claude/vb/sheets/gt1.jpg',im,[1,92]); print(im.shape)
    for n,p in dict(wallend=(373,642.5),slot1=(429,569.6),slot2=(445.8,552),pipe=(591.7,394.6),pilaster=(850,394.6),east1=(885,601),east2=(900,676),lightline_w=(658,300),lightline_e=(827,305),C4=(691.7,258),endwall=(766,259)).items(): print('%-12s'%n,on(R,t,*p).round(2))
