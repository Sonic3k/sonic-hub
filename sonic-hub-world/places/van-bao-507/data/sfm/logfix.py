"""the villa's hipped roof is regular: that says where in the loggia the camera stood, and how the villa lies"""
import around as A, numpy as np, cv2
from scipy.optimize import least_squares
G,L=A.LOG,A.LAN; M0=G.M.copy(); c0=G.p.c[G.p.near(175.)]
def cam(q,t): M=A.ry(-q[3])@M0; return G.k*M@(G.p.c[G.p.near(t)]-c0)+np.array([q[0],q[1],q[2]]),M
def px(q,t,X): c,M=cam(q,t); r=G.p.R[G.p.near(t)]@(M.T@(np.asarray(X,float)-c)); return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
N=['x','y','z','turn','th','ex','ez','ey','W','rise','D','rail_in','rail_y','Lx','run','Lz','Ly','Lturn']
q0=np.array([3.2,1.6,7.1,0.,-5.,-4.3,15.,1.27,6.4,.95,8.,.6,-.33,0.,0.,0.,0.,0.]); pr=np.array([.8,.12,.25,1.3,2.5,.8,.8,.4,.8,.5,2.,.25,.4,.35,.35,.35,.2,1.3])
def pts(q):
    th=np.radians(q[4]); e=np.array([np.cos(th),0,np.sin(th)]); w=np.array([-np.sin(th),0,np.cos(th)]); nw=np.array([q[5],q[7],q[6]]); W,rise,D,ri,ry_=q[8:13]; run=W/2+q[14]; up=np.array([0,1.,0])
    return dict(NW=nw,NE=nw+e*W,SE=nw+e*W+w*D,FN=nw+e*W/2+w*run+up*rise,FS=nw+e*W/2+w*(D-run)+up*rise,RW=nw+e*ri+w*ri+up*(ry_-q[7]),RE=nw+e*(W-ri)+w*ri+up*(ry_-q[7]))
Lo=[('FN',84.5,636,237),('FN',87.5,194,122),('NW',84.5,832,276),('NW',87.5,412,180),('RW',84.5,808,378),('RW',87.5,385,288)]
Go=[('FN',173.5,722,213,4),('NW',173.5,1097,387,4),('NE',173.5,322,316,16),('SE',173.5,35,283,6),('FS',173.5,328,232,5),('RW',173.5,928,590,8),('RE',173.5,235,622,8),('FN',175.5,640,80,4),('NW',175.5,1040,208,4),('RE',175.5,236,555,8)]
def lpx(t,X,dx): 
    i=L.p.near(t); q=dx; Mm=A.ry(-q[17])@L.M; c=L.k*Mm@(L.p.c[i]-L.p.c[L.p.near(84.5)])+L.cam(84.5)+np.array([q[13],q[16],q[15]]); r=L.p.R[i]@(Mm.T@(np.asarray(X,float)-c)); return cv2.projectPoints(r.reshape(1,1,3),np.zeros(3),np.zeros(3),A.K,A.D)[0].reshape(2)
def res(q):
    P=pts(q); r=[]
    for n,t,x,y in Lo: r+=list((lpx(t,P[n],q)-[x,y])/5)
    for n,t,x,y,s in Go: r+=list((px(q,t,P[n])-[x,y])/s)
    return np.concatenate([r,(q-q0)/pr])
r=least_squares(res,q0,loss='soft_l1',f_scale=1.5,x_scale=pr); q=r.x; sd=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)))
if __name__=='__main__':
    print('cost',round(r.cost,1)); print({n:(round(float(v),2),round(float(s),2)) for n,v,s in zip(N,q,sd)}); P=pts(q); print({k:v.round(2).tolist() for k,v in P.items()})
    for n,t,x,y in Lo: print(n,t,(lpx(t,P[n],q)-[x,y]).round(0),end=' ')
    for n,t,x,y,s in Go: print(n,t,(px(q,t,P[n])-[x,y]).round(0),end=' ')
np.save('/home/claude/vb/sfm/logq.npy',q)
