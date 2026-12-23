"""surfaces of the neighbourhood out of the two videos: each a flat polygon found by its corners in one frame and the planes they lie on, and its straight-on picture"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from around import *
V=dict(LOG=LOG,LAN=LAN,GAL=GAL,STR=STR); P={}
def corner(v,t,px,pl):
    if isinstance(pl,(tuple,list)) and len(pl)==2 and isinstance(pl[0],str): ax,c=pl; n=[0,0,0]; n['xyz'.index(ax)]=1; return v.on(t,*px,n,c)
    n,c=pl; return v.on(t,*px,n,c)
def vplane(a,b):
    """the upright plane through two points (x, z)"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; n=np.array([d[1],0,-d[0]])/np.hypot(*d); return n,n[0]*a[0]+n[2]*a[1]
def patch(name,view,t,px,planes,ts=None,ppm=40,gain=1.,flip=False,pts=None):
    v=V[view]; pl=planes if isinstance(planes,list) else [planes]*len(px); X=np.array(pts,float) if pts is not None else np.array([corner(v,t,p,q) for p,q in zip(px,pl)])
    n=np.cross(X[1]-X[0],X[-1]-X[0]); n/=np.linalg.norm(n); up=np.array([0,1.,0]); W=up-n*(up@n)
    if np.linalg.norm(W)<.2: W=np.array([0,0,-1.])-n*(n@np.array([0,0,-1.]))
    W/=np.linalg.norm(W); U=np.cross(W,n); c,_=v.ray(t,640,360)
    if (c-X[0])@n<0: n=-n; U=-U
    U=np.cross(W,n); a=(X-X[0])@U; b=(X-X[0])@W; O=X[0]+a.min()*U+b.max()*W; w,h=a.max()-a.min(),b.max()-b.min(); G=grid(O,U,-W,w,h,ppm); im,m,k=fuse(v,[t]+list(ts or []),G); im=np.clip(im*gain,0,255).astype(np.uint8)
    P[name]=dict(X=X,uv=np.stack([(a-a.min())/w,1-(b.max()-b)/h],1),n=n,size=(w,h),im=im,m=m); print(f'{name:14s} {w:5.1f} × {h:4.1f} m  {im.shape[1]}×{im.shape[0]}  {k} frames  seen {m.mean():.2f}  at {X.mean(0).round(1)}')
def sheet(out,names=None,W=1800):
    names=names or list(P); H=0; rows=[];cur=[];w=0
    for n in names:
        im=P[n]['im'].copy(); im[~P[n]['m']]=im[~P[n]['m']]//3; k=min(1,420/im.shape[0],900/im.shape[1]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); cv2.putText(im,n,(3,12),0,.42,(0,0,255),1,cv2.LINE_AA)
        if w+im.shape[1]>W: rows.append(cur);cur=[];w=0
        cur.append(im);w+=im.shape[1]+6
    rows.append(cur); o=[]
    for r in rows: h=max(i.shape[0] for i in r); q=np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0]+6,0,6,cv2.BORDER_CONSTANT,value=(70,70,70)) for i in r]); o.append(cv2.copyMakeBorder(q,0,0,0,W+60-q.shape[1],cv2.BORDER_CONSTANT))
    s=np.vstack(o); cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg',s,[1,90]); print(s.shape)
def save(f): import pickle; pickle.dump(P,open(f,'wb'))
