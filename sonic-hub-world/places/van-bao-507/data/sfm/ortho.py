"""a plane in a solved piece, seen squarely: ortho(piece, times, origin, u, v, (W, H) in units, px per unit) → pictures"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from pick import *
caps={}
def frame(v,n):
    c=caps.setdefault(v,cv2.VideoCapture(f'/home/claude/vb/vid/MVI_{v}.MOV')); c.set(cv2.CAP_PROP_POS_FRAMES,int(n)); return c.read()[1]
def ortho(p,v,t,o,u,w,size,k):
    """o + a u + b w, a across (right), b down"""
    W,H=int(size[0]*k),int(size[1]*k); a,b=np.meshgrid((np.arange(W)+.5)/k,(np.arange(H)+.5)/k); X=np.asarray(o,float)+a[...,None]*np.asarray(u,float)+b[...,None]*np.asarray(w,float); i=p.near(t); X=((X-p.o)/p.sc)@p.M; c=(X-p.c[i])@p.R[i].T; z=c[...,2]; q=cv2.projectPoints(c.reshape(-1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(H,W,2).astype(np.float32); q[z<=.05]=-1e4; im=frame(v,p.n[i]); return cv2.remap(im,q[...,0],q[...,1],cv2.INTER_CUBIC,borderValue=(0,0,0)),q
