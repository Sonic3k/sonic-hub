"""a parametric stair laid onto the film: sizes and cameras together, from corners and edges read off the frames"""
import numpy as np, cv2, json, sys
from scipy.optimize import least_squares
K=np.array([[1074.8171320991491,0,640],[0,1076.7262219113802,360],[0,0,1]]); D=np.array([-0.037029535055936605,0.03039293318231398,0.0012325746683475773,-5.7842666635231005e-05])
def dist(q):
    """normalised → pixels, with the lens's bending (n,2)"""
    x,y=q[:,0],q[:,1]; r=x*x+y*y; k=1+D[0]*r+D[1]*r*r; X=x*k+2*D[2]*x*y+D[3]*(r+2*x*x); Y=y*k+D[2]*(r+2*y*y)+2*D[3]*x*y; return np.stack([X*K[0,0]+K[0,2],Y*K[1,1]+K[1,2]],1)
def und(p): return cv2.undistortPoints(np.asarray(p,float).reshape(-1,1,2),K,D).reshape(-1,2)
class SFit:
    def __init__(s): s.q={}; s.sd={}; s.pt={}; s.ob=[]; s.cam={}; s.edges=[]; s.shsd=5.
    def par(s,**k):
        for n,v in k.items(): s.q[n],s.sd[n]=(v if isinstance(v,tuple) else (v,0)); 
        s.prior=dict(s.q)
    def P(s,**k): s.pt.update(k)
    def xyz(s,n,q=None):
        q=q or s.q; f=s.pt[n] if isinstance(n,str) else n; return np.array(f(q),float)
    def see(s,fr,sd=2.,**k):
        """name=(u,v): a corner; name__other=(u,v): the frame's point lies on the line through the two"""
        for n,v in k.items():
            for uv in (v if isinstance(v,list) else [v]): s.ob.append((fr,*(n.split('__') if '__' in n else (n,None)),float(uv[0]) if uv[0] is not None else None,float(uv[1]) if uv[1] is not None else None,sd))
    def line(s,fr,a,b,uv,sd=2.): 
        for p in (uv if isinstance(uv,list) else [uv]): s.ob.append((fr,a,b,float(p[0]),float(p[1]),sd))
    def rt(s,c): return cv2.Rodrigues(np.asarray(c[:3],float))[0],np.asarray(c[3:6],float)
    def px(s,fr,X):
        R,t=s.rt(s.cam[fr]); p=np.asarray(X,float).reshape(-1,3)@R.T+t; z=p[:,2]; u=dist(p[:,:2]/np.maximum(z,.02)[:,None]); u=s.lean(fr,u); u[z<.05]=np.nan; return u
    def lean(s,fr,u): c=s.cam[fr]; return u+np.asarray(c[6:8])*((np.clip(u[:,1:2],-400,1100)-360)/360) if len(c)>6 else u
    def pnp(s,fr,guess=None):
        o=[x for x in s.ob if x[0]==fr and x[2] is None and x[3] is not None and x[4] is not None]; O=np.array([s.xyz(x[1]) for x in o]); I=np.array([x[3:5] for x in o])
        if guess is not None: ok,r,t=cv2.solvePnP(O,I,K,D,np.array(guess[:3],float).reshape(3,1).copy(),np.array(guess[3:],float).reshape(3,1).copy(),True,cv2.SOLVEPNP_ITERATIVE)
        else:
            best=None
            for fl in (cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP):
                try: ok,r,t=cv2.solvePnP(O,I,K,D,flags=fl)
                except cv2.error: continue
                ok,r,t=cv2.solvePnP(O,I,K,D,r,t,True,cv2.SOLVEPNP_ITERATIVE); e=np.hypot(*(cv2.projectPoints(O,r,t,K,D)[0].reshape(-1,2)-I).T); R=cv2.Rodrigues(r)[0]
                if best is None or np.median(e)<best[0]: best=(np.median(e),r,t)
            _,r,t=best
        s.cam[fr]=np.r_[r.ravel(),t.ravel()]; e=np.hypot(*(s.px(fr,O)-I).T); return e.round(1)
    def pos(s,fr): R,t=s.rt(s.cam[fr]); return (-R.T@t)
    def setup(s,free=None):
        s.names=[n for n in s.q if s.sd[n]>0 and (free is None or n in free)]; s.frs=sorted({o[0] for o in s.ob if o[0] in s.cam},key=lambda f:float(str(f).split('_')[0])); s.uo=[o for o in s.ob if o[0] in s.cam]; s.pn=sorted({n for o in s.uo for n in o[1:3] if n}); ix={n:i for i,n in enumerate(s.pn)}; fi={f:i for i,f in enumerate(s.frs)}
        s.a=np.array([ix[o[1]] for o in s.uo]); s.b=np.array([ix[o[2]] if o[2] else -1 for o in s.uo]); s.f=np.array([fi[o[0]] for o in s.uo]); s.uv=np.array([[np.nan if v is None else v for v in o[3:5]] for o in s.uo]); s.w=np.array([1/o[5] for o in s.uo])
    def pts(s,th):
        q=dict(s.q); q.update(zip(s.names,th)); return np.array([s.pt[n](q) for n in s.pn],float)
    def resid(s,X,C,sel=slice(None)):
        a,b,f,uv,w=s.a[sel],s.b[sel],s.f[sel],s.uv[sel],s.w[sel]; Rs=np.stack([cv2.Rodrigues(c[:3])[0] for c in C]); ts=C[:,3:6]
        def pj(i): p=np.einsum('nij,nj->ni',Rs[f],X[i])+ts[f]; return p
        pa=pj(a); za=np.maximum(pa[:,2],.05); ua=dist(pa[:,:2]/za[:,None]); v0=(np.nan_to_num(uv[:,1],nan=360.)-360)/360; sh=C[f,6:8]*v0[:,None]; r=np.nan_to_num(ua+sh-uv)*w[:,None]; L=b>=0
        if L.any():
            pb=np.einsum('nij,nj->ni',Rs[f[L]],X[b[L]])+ts[f[L]]; A=pa[L].copy(); B=pb.copy(); m=.1
            for P_,Q_ in ((A,B),(B,A)): k=P_[:,2]<m; t_=((m-P_[k,2])/(Q_[k,2]-P_[k,2]+1e-9))[:,None]; P_[k]=P_[k]+(Q_[k]-P_[k])*t_
            n=np.cross(A,B); n/=np.linalg.norm(n[:,:2],axis=1)[:,None]+1e-12; h=np.c_[s.uvn[sel][L]-sh[L]/np.array([K[0,0],K[1,1]]),np.ones(L.sum())]; r[L]=np.c_[(n*h).sum(1)*K[0,0]*w[L],np.zeros(L.sum())]
        r[pa[:,2]<.05]=20; return r.ravel()
    def solve(s,it=30,loss=2.,free=None,fixcam=(),verbose=True):
        s.setup(free); s.uvn=und(np.nan_to_num(s.uv)); th=np.array([s.q[n] for n in s.names]); C=np.stack([np.r_[s.cam[f],np.zeros(8-len(s.cam[f]))] for f in s.frs]); p0=np.array([s.prior[n] for n in s.names]); psd=np.array([s.sd[n] for n in s.names]); nt,nc=len(th),len(s.frs); lam=1e-3
        fc=np.array([f in fixcam for f in s.frs])
        def cost(r): e=(r.reshape(-1,2)**2).sum(1); return (loss*loss*np.log1p(e/loss**2)).sum()
        r=s.resid(s.pts(th),C); c0=cost(r)+(((th-p0)/psd)**2).sum()+((C[:,6:8]/s.shsd)**2).sum()
        for k in range(it):
            X=s.pts(th); r=s.resid(X,C); e=(r.reshape(-1,2)**2).sum(1); w=np.repeat(1/np.sqrt(1+e/loss**2),2); J=np.zeros((len(r),nt+8*nc)); h=1e-5
            for i in range(nt): t2=th.copy(); t2[i]+=h; J[:,i]=(s.resid(s.pts(t2),C)-r)/h
            for j in range(8):
                C2=C.copy(); e_=1e-6 if j<6 else 1e-3; C2[:,j]+=e_; d=(s.resid(X,C2)-r)/e_; J[np.arange(len(r)),nt+8*np.repeat(s.f,2)+j]=d*(~np.repeat(fc[s.f],2))
            Jw=J*w[:,None]; H=Jw.T@Jw; g=Jw.T@(r*w); H[np.arange(nt),np.arange(nt)]+=1/psd**2; g[:nt]+=(th-p0)/psd**2; si=np.array([nt+8*i+j for i in range(nc) for j in (6,7)]); H[si,si]+=1/s.shsd**2; g[si]+=C[:,6:8].ravel()/s.shsd**2; ok=False
            for _ in range(8):
                try: dlt=-np.linalg.solve(H+lam*np.diag(np.diag(H)+1e-6),g)
                except np.linalg.LinAlgError: lam*=10; continue
                t2=th+dlt[:nt]; C2=C+dlt[nt:].reshape(nc,8); c1=cost(s.resid(s.pts(t2),C2))+(((t2-p0)/psd)**2).sum()+((C2[:,6:8]/s.shsd)**2).sum()
                if c1<c0: ok=True; break
                lam*=6
            if not ok: break
            th,C=t2,C2; lam=max(lam/6,1e-9); 
            if c0-c1<1e-4*c0: c0=c1; break
            c0=c1
        s.q.update(zip(s.names,th)); 
        for f,c in zip(s.frs,C): s.cam[f]=c
        s.r=s.resid(s.pts(th),C).reshape(-1,2); s.cov=np.linalg.pinv(H)[:nt,:nt]; e=np.hypot(*s.r.T)
        if verbose: print('cost %.1f  obs %d  frames %d  sizes %d  median miss %.2f sd  >3sd: %d'%(c0,len(e),nc,nt,np.median(e),(e>3).sum()))
        return c0
    def report(s,k=3.,pars=True):
        if pars: print('  '.join(f'{n}={s.q[n]:.3f}±{np.sqrt(s.cov[i,i]):.3f}' for i,n in enumerate(s.names)))
        e=np.hypot(*s.r.T)
        for i in np.argsort(-e):
            if e[i]<k: break
            o=s.uo[i]; print('  off',o[0],o[1],o[2] or '',o[3:5],(s.r[i]/s.w[i]).round(1))
        for f in s.frs: m=np.array([o[0]==f for o in s.uo]); print(f,'n',m.sum(),'rms %.1f px'%np.sqrt(((s.r[m]/s.w[m][:,None])**2).sum(1).mean()),'at',s.pos(f).round(2),'lean',np.round(s.cam[f][6:],1),end=' | ')
        print()
    def save(s,fn): json.dump(dict(q=s.q,cam={str(k):list(map(float,v)) for k,v in s.cam.items()}),open(fn,'w'))
    def load(s,fn):
        d=json.load(open(fn)); s.q.update({k:v for k,v in d['q'].items() if k in s.q}); s.cam.update({(float(k)):np.array(v) for k,v in d['cam'].items()})
def clipline(a,b,m=.06):
    if a[2]<m and b[2]<m: return None
    if a[2]<m: a=a+(b-a)*(m-a[2])/(b[2]-a[2])
    if b[2]<m: b=b+(a-b)*(m-b[2])/(a[2]-b[2])
    return a,b
def overlay(s,fr,im,edges,k=1.3,off=(0,0),step=50):
    """the model's edges over the frame: edges [(A,B,colour)] as points or names"""
    o=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); R,t=s.rt(s.cam[fr])
    for e in edges:
        A,B=[(s.xyz(x) if isinstance(x,str) else np.asarray(x,float)) for x in e[:2]]; col=e[2] if len(e)>2 else (0,255,0); c=clipline(R@A+t,R@B+t)
        if c is None: continue
        T=np.linspace(0,1,24)[:,None]; P=1/(1/c[0][2]+(1/c[1][2]-1/c[0][2])*T); Q=(c[0]/c[0][2]+(c[1]/c[1][2]-c[0]/c[0][2])*T); u=s.lean(fr,dist(Q[:,:2]))*k
        if not np.isfinite(u).all() or np.abs(u).max()>2e4: continue
        cv2.polylines(o,[np.round((u-np.array(off)*k)*8).astype(np.int32)],False,col,1,cv2.LINE_AA,3)
    return o
def look(pos,h,p,r=0.):
    """a camera at pos looking to heading h (0 = -z, 90 = +x), pitch p up, roll r → (rvec, tvec)"""
    h,p,r=np.radians([h,p,r]); f=np.array([np.sin(h)*np.cos(p),np.sin(p),-np.cos(h)*np.cos(p)]); ri=np.array([np.cos(h),0,np.sin(h)]); d=np.cross(f,ri); c,s=np.cos(r),np.sin(r); R=np.array([c*ri+s*d,-s*ri+c*d,f]); return np.r_[cv2.Rodrigues(R)[0].ravel(),-R@np.asarray(pos,float)]
def place(s,fr,starts):
    """one camera alone, the sizes held: the best of several starts (pos, heading, pitch)"""
    keep=(s.ob,s.cam); s.ob=[o for o in keep[0] if o[0]==fr]; best=None
    for st in starts:
        s.cam={fr:look(*st)}; 
        try: c=s.solve(it=40,free=[],verbose=False)
        except Exception as e: continue
        if best is None or c<best[0]: best=(c,s.cam[fr],np.hypot(*s.r.T))
    s.ob,s.cam=keep; s.cam[fr]=best[1]; print(fr,'cost %.1f'%best[0],'median %.1f max %.1f sd'%(np.median(best[2]),best[2].max()),'at',s.pos(fr).round(2)); return best[0]
