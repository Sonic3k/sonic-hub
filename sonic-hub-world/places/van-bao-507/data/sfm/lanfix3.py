import around as A, numpy as np, cv2
from scipy.optimize import least_squares
p=A.LAN.p; M0=A.LAN.M; K=1075.
NWo={76.:(418,357),77.:(378,499),78.:(363,583),79.:(412,568),80.:(295,405),81.:(240,322),82.:(349,297),84.5:(230,360)}
SWo={75.:(510,None),76.:(481,330),77.:(452,470),78.:(446,555),79.:(503,555),80.:(418,398),81.:(396,317),82.:(549,293),84.5:(514,353)}
EE={76.:312,77.:273,78.:255,79.:293,80.:157,84.5:60}
GW={76.:252,77.:207,78.:187,79.:220}                       # the gate's west edge
C1={76.:180,77.:97,78.:57}                                # the first pillar's south edge
PT={76.:15.62,77.:16.45,78.:17.8,79.:18.85,80.:21.33,84.5:33.7}
def setup(q): k,x,y,z,yaw=q[:5]; M=A.ry(-yaw)@M0; i0=p.near(84.5); return k,M,np.array([x,y,z])-k*M@p.c[i0]
def cam(S,t): return S[0]*S[1]@p.c[p.near(t)]+S[2]
def cs(S,t,X): return p.R[p.near(t)]@(S[1].T@(np.asarray(X,float)-cam(S,t)))
def px(S,t,X): r=cs(S,t,X); return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
import os; YAWS=float(os.environ.get('YAWS','.4'))
N=['k','x','y','z','yaw','xe','zn','xw','zs','yb','xg','c1x','c1z']; q0=np.array([.95,-3.6,-.05,-3.6,-7.7,-.22,.1,-1.22,3.1,-.03,.10,-.30,-3.08]); pr=np.array([9,9,9,9,YAWS,.06,.06,9,9,.05,.05,.12,.4]); 
def res(q):
    S=setup(q); xe,zn,xw,zs,yb,xg,c1x,c1z=q[5:]; r=[]
    for t,(x,y) in NWo.items(): u=px(S,t,(xw,yb,zn)); r+=[(u[0]-x)/3,(u[1]-y)/8]
    for t,(x,y) in SWo.items(): u=px(S,t,(xw,yb,zs)); r+=[(u[0]-x)/3]+([(u[1]-y)/8] if y is not None else [])
    for t,x in EE.items(): r.append((px(S,t,(xe,1.,zn))[0]-x)/4)
    for t,x in GW.items(): r.append((px(S,t,(xg,1.8,-.30))[0]-x)/4)
    for t,x in C1.items(): r.append((px(S,t,(c1x,.9,c1z))[0]-x)/5)
    for t,v in PT.items(): r.append((K*.135/cs(S,t,((xe+xw)/2,1.,zn))[2]-v)/(v*.02))
    return np.concatenate([r,(q-q0)/pr])
r=least_squares(res,q0,loss='soft_l1',f_scale=1.5); q=r.x; J=np.linalg.pinv(r.jac.T@r.jac); sd=np.sqrt(np.diag(J))
if __name__=='__main__':
    print('cost',round(r.cost,1)); [print(f'{n:4s} {v:7.3f} ± {s:.3f}') for n,v,s in zip(N,q,sd)]
S=setup(q); np.save('/home/claude/vb/sfm/lanq.npy',q)
def ray(t,x,y): c,d,i=p.ray(t,x,y); return cam(S,t),S[1]@d
def upright(*obs):
    a=np.zeros((2,2)); b=np.zeros(2); R=[]
    for t,x,y in obs: c,d=ray(t,x,y); d2=np.array([d[0],d[2]]); d2/=np.linalg.norm(d2); m=np.eye(2)-np.outer(d2,d2); c2=np.array([c[0],c[2]]); a+=m; b+=m@c2; R.append((c2,d2))
    X=np.linalg.solve(a,b); return X.round(2),[round(float(abs((X-c)[0]*d[1]-(X-c)[1]*d[0])),2) for c,d in R]
def meet(*obs):
    a=np.zeros((3,3)); b=np.zeros(3); R=[]
    for t,x,y in obs: c,d=ray(t,x,y); m=np.eye(3)-np.outer(d,d); a+=m; b+=m@c; R.append((c,d))
    X=np.linalg.solve(a,b); return X.round(2),[round(float(np.linalg.norm(np.cross(X-c,d))),2) for c,d in R]
if __name__=='__main__':
    for t in (62,64.6,72,73,74,75,76,78,80,82,84.5,87,89): print(t,cam(S,t).round(2),end='; ')
    print(); print('post NE',upright((77,813,360),(78,843,360),(79,925,360),(80,944,360),(81,989,360),(82,1160,360))); print('post SE',upright((77,794,360),(78,816,360),(79,909,360),(80,892,360),(81,915,360),(82,1064,360))); print('post NW',upright((77,877,360),(78,912,360),(79,1045,360),(80,1066,360),(81,1147,360))); print('papers',upright((76,1053,360),(77,1219,360)))
    print('tin roof SW corner',meet((76,505,92),(77,487,232),(78,487,305),(79,545,280),(80,458,105))); print('rail end post',meet((76,330,262),(77,280,395),(78,255,470),(79,298,438),(80,167,268)))
    print('Lotte left edge bearing',round(float(np.degrees(np.arctan2(ray(78,1203,200)[1][0],-ray(78,1203,200)[1][2]))%360),1))
