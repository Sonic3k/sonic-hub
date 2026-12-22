"""the street as the balcony video saw it, in the flat's metres: x east, y up, z south"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from pick import *; from plot import *
K_=.25; MF=np.array([[0,0,-1.],[0,-1,0],[-1,0,0]]); OF=np.array([10.9,1.5,1.5])
def I0(k=K_,o=OF): return Piece('/home/claude/vb/sfm/I0.npz',k,MF,o)
def pts(p): return p.sc*p.P@p.M.T+p.o
class Seen:
    """rays from the parents' balcony into the street, in the flat's axes (x east, y up, z south): the turns from the video's model, set upright by the houses' own edges; where the camera stood from the cage"""
    def __init__(s, k=.25):
        z=np.load('/home/claude/vb/sfm/I0.npz'); u=np.load('/home/claude/vb/sfm/I0_up.npz'); s.n=z['n']/29.97; dn=u['down']; so=np.array([-1.,0,0]); so-=dn*(so@dn); so/=np.linalg.norm(so); ea=np.cross(-dn,so)*1.; ea=ea if ea[2]<0 else -ea
        s.M=np.stack([ea,-dn,so]); s.R=z['R']; c=z['c']; s.c=c@s.M.T*k; s.c=s.c-s.c.mean(0)+np.array([10.98,1.5,1.62]); al=s.M@u['along']; s.along=al/np.linalg.norm(al)*np.sign(al[2])
    def i(s,t): return np.abs(s.n-t).argmin()
    def ray(s,t,x,y): i=s.i(t); q=cv2.undistortPoints(np.array([[[x,y]]],float),K,D).reshape(2); d=s.M@(s.R[i].T@np.array([q[0],q[1],1])); return s.c[i],d/np.linalg.norm(d)
    def on(s,t,x,y,n,d): """where the ray meets the plane n·p = d"""; c,r=s.ray(t,x,y); n=np.array(n,float); return c+r*((d-n@c)/(n@r))
    def ground(s,t,x,y,h=-11.7): return s.on(t,x,y,(0,1,0),h)
    def px(s,t,X):
        i=s.i(t); p=s.R[i]@(s.M.T@(np.asarray(X,float)-s.c[i])); return cv2.projectPoints(p.reshape(1,1,3),np.zeros(3),np.zeros(3),K,D)[0].reshape(2) if p[2]>0 else np.array([np.nan,np.nan])
