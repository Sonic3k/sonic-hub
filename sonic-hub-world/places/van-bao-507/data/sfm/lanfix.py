"""where the camera was on the stair (view LAN): scale, place and turn out of the corners of 507's west cage, then the landing's post and what else stands near"""
import around as A, numpy as np
from scipy.optimize import least_squares
p=A.LAN.p; M0=A.LAN.M; O={76:((419,349),(477,328)),77:((378,499),(451,488)),78:((368,579),(440,560)),79:((413,568),(501,565)),80:((296,403),(413,397)),81:((240,320),(395,317)),82:((349,296),(549,293)),84.5:((228,360),(514,353))}
NW,SW=np.array([-1.22,-.03,.1]),np.array([-1.22,-.03,2.8])
def setup(q): k,x,y,z,yaw=q; M=A.ry(-yaw)@M0; i0=p.near(84.5); return k,M,np.array([x,y,z])-k*M@p.c[i0]
def px(q,t,X):
    k,M,o=setup(q); i=p.near(t); c=k*M@p.c[i]+o; r=p.R[i]@(M.T@(np.asarray(X,float)-c)); import cv2; return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
def res(q): return np.concatenate([[*(px(q,t,NW)-a),*(px(q,t,SW)-b)] for t,(a,b) in O.items()])
r=least_squares(res,[.9,-2.9,.0,-4.1,0.],loss='soft_l1',f_scale=6); print('k, x, y, z, yaw',r.x.round(3)); print(res(r.x).reshape(-1,4).round(0))
q=r.x; k,M,o=setup(q)
def cam(t): return k*M@p.c[p.near(t)]+o
def ray(t,x,y): c,d,i=p.ray(t,x,y); return cam(t),M@d
def meet(*obs):
    a=np.zeros((3,3)); b=np.zeros(3); R=[]
    for t,x,y in obs: c,d=ray(t,x,y); m=np.eye(3)-np.outer(d,d); a+=m; b+=m@c; R.append((c,d))
    X=np.linalg.solve(a,b); return X.round(2),[round(float(np.linalg.norm(np.cross(X-c,d))),2) for c,d in R]
def upright(*obs):
    """an upright edge seen at (t, x) at about mid height: where it stands (x, z)"""
    a=np.zeros((2,2)); b=np.zeros(2); R=[]
    for t,x,y in obs: c,d=ray(t,x,y); d2=np.array([d[0],d[2]]); d2/=np.linalg.norm(d2); m=np.eye(2)-np.outer(d2,d2); c2=np.array([c[0],c[2]]); a+=m; b+=m@c2; R.append((c2,d2))
    X=np.linalg.solve(a,b); return X.round(2),[round(float(abs((X-c)[0]*d[1]-(X-c)[1]*d[0])),2) for c,d in R]
if __name__=='__main__':
    for t in (75,76,77,78,79,80,81,82,83,84.5,86): print(t,cam(t).round(2))
    print('post NE',upright((77,813,360),(78,843,360),(79,925,360),(80,944,360),(81,989,360),(82,1160,360)))
    print('post SE (left edge)',upright((77,794,360),(78,816,360),(79,909,360),(80,892,360),(81,915,360),(82,1064,360)))
    print('post NW (right edge)',upright((77,877,360),(78,912,360),(79,1045,360),(80,1066,360),(81,1147,360)))
    print('upright with papers, its left edge',upright((76,1053,360),(77,1219,360)))
