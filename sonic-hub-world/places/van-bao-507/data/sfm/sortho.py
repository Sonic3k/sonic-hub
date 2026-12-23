"""planes of the stair laid straight out of the film, by the fitted cameras"""
import sys; sys.path.insert(0,'/home/claude/vb/make'); from smodel import *; from see import vframe
_f={}
def shot(t):
    if t not in _f: _f[t]=vframe(3110,t)
    return _f[t]
def grid(O,U,V,W,H,ppm):
    a,b=np.meshgrid((np.arange(int(W*ppm))+.5)/ppm,(np.arange(int(H*ppm))+.5)/ppm); return np.asarray(O,float)+a[...,None]*np.asarray(U,float)+b[...,None]*np.asarray(V,float)
def project(s,t,X):
    R,tv=s.rt(s.cam[t]); p=X.reshape(-1,3)@R.T+tv; z=p[:,2]; u=dist(p[:,:2]/np.maximum(z,.03)[:,None]); u=s.lean(t,u); u[z<.05]=-1e4; return u.reshape(X.shape[:-1]+(2,)),z.reshape(X.shape[:-1])
def rect(s,t,X,interp=cv2.INTER_CUBIC):
    uv,z=project(s,t,X); im=shot(t); m=(uv[...,0]>2)&(uv[...,0]<im.shape[1]-3)&(uv[...,1]>2)&(uv[...,1]<im.shape[0]-3); u=uv.astype(np.float32); r=cv2.remap(im,u[...,0],u[...,1],interp,borderMode=cv2.BORDER_CONSTANT); r[~m]=0; return r,m
def on(s,t,u,v,ax,val):
    """where the ray through a pixel meets x, y or z = val"""
    c=s.cam[t]; p=np.array([u,v],float); 
    if len(c)>6: p=p-np.asarray(c[6:8])*(v-360)/360
    q=und([p])[0]; R,tv=s.rt(c); d=R.T@np.array([*q,1.]); o=-R.T@tv; k=(val-o[ax])/d[ax]; return o+k*d
def ticks(im,ppm,u0,v0,du=1,dv=-1,step=.2,fu='{:.1f}',fv='{:.1f}',grid_=False):
    """marks along a straightened picture: its left edge is at u0, its top at v0"""
    h,w=im.shape[:2]; o=im.copy(); us=np.arange(np.ceil(min(u0,u0+du*w/ppm)/step)*step,max(u0,u0+du*w/ppm),step); vs=np.arange(np.ceil(min(v0,v0+dv*h/ppm)/step)*step,max(v0,v0+dv*h/ppm),step)
    for u in us:
        x=int((u-u0)/du*ppm); cv2.line(o,(x,0),(x,h if grid_ else 10),(0,255,255),1); cv2.putText(o,fu.format(u),(x+2,20),0,.4,(0,0,255),1,cv2.LINE_AA)
    for v in vs:
        y=int((v-v0)/dv*ppm); cv2.line(o,(0,y),(w if grid_ else 10,y),(0,255,255),1); cv2.putText(o,fv.format(v),(12,y+4),0,.4,(0,0,255),1,cv2.LINE_AA)
    return o
def load(fn='/home/claude/vb/sfm/s/fit.json'): s=model(); s.load(fn); return s
