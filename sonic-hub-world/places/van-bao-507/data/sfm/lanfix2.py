import around as A, numpy as np, cv2, lanfix as L0
from scipy.optimize import least_squares
p=A.LAN.p; M0=A.LAN.M; O=L0.O
def setup(q): k,x,y,z,yaw=q[:5]; M=A.ry(-yaw)@M0; i0=p.near(84.5); return k,M,np.array([x,y,z])-k*M@p.c[i0]
def px(q,t,X):
    k,M,o=setup(q); i=p.near(t); c=k*M@p.c[i]+o; r=p.R[i]@(M.T@(np.asarray(X,float)-c)); return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
def res(q):
    Lc,yb=q[5],q[6]; NW,SW=np.array([-1.22,yb,.1]),np.array([-1.22,yb,.1+Lc]); r=[]
    for t,(a,b) in O.items(): r+=[*(px(q,t,NW)-a),*(px(q,t,SW)-b)]
    # slats: pitch at the two corners at 84.5
    a=[px(q,84.5,NW+[0,.135*j,0]) for j in (1,2,3)]; b=[px(q,84.5,SW+[0,.135*j,0]) for j in (1,2,3)]
    r+=[3*((a[0]-a[2])[1]-70),3*((b[0]-b[2])[1]-40)]; return np.array(r)
for yaw0 in (-8.,-4.):
    r=least_squares(res,[1.,-3.3,.0,-3.5,yaw0,2.9,-.03],loss='soft_l1',f_scale=5); print('k,x,y,z,yaw,L,yb',r.x.round(3),'cost',round(r.cost,1)); print(res(r.x)[:-2].reshape(-1,4).round(0).tolist(),res(r.x)[-2:].round(1))
q=r.x; L0.k,L0.M,L0.o=setup(q)
for t in (62,64.6,72,73,74,75,76,78,80,82,84.5,87,89): print(t,L0.cam(t).round(2),end='; ')
print(); print('post NE',L0.upright((77,813,360),(78,843,360),(79,925,360),(80,944,360),(81,989,360),(82,1160,360))); print('post SE',L0.upright((77,794,360),(78,816,360),(79,909,360),(80,892,360),(81,915,360),(82,1064,360))); print('post NW',L0.upright((77,877,360),(78,912,360),(79,1045,360),(80,1066,360),(81,1147,360))); print('papers',L0.upright((76,1053,360),(77,1219,360)))
np.save('/home/claude/vb/sfm/lanq.npy',q)
