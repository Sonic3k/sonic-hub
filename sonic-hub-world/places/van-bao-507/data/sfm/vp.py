"""which way the building runs in a view: the point the most line segments run to, near a guess"""
import around as A, cv2, numpy as np
lsd=cv2.createLineSegmentDetector()
def vp(view,t,b0,half=14,minlen=38,e0=0.):
    im=cv2.cvtColor(A.shot(view,t),cv2.COLOR_BGR2GRAY); S=lsd.detect(im)[0].reshape(-1,4); S=S[np.hypot(S[:,2]-S[:,0],S[:,3]-S[:,1])>minlen]; N=[];L=[]
    for x0,y0,x1,y1 in S:
        n=np.cross(view.ray(t,x0,y0)[1],view.ray(t,x1,y1)[1]); N.append(n/np.linalg.norm(n)); L.append(min(200,np.hypot(x1-x0,y1-y0)))
    N,L=np.array(N),np.array(L); lev=np.abs(N[:,1])<.985; best=[]
    for b in np.arange(b0-half,b0+half+.01,.25):
        for e in np.arange(e0-3,e0+3.1,.5):
            r,q=np.radians(b),np.radians(e); d=np.array([np.sin(r)*np.cos(q),np.sin(q),-np.cos(r)*np.cos(q)]); s=np.degrees(np.arcsin(np.abs(N@d).clip(0,1))); best.append(((L*np.exp(-(s/.7)**2))[lev].sum(),b,e))
    best.sort(reverse=True); return tuple(round(float(v),2) for v in best[0])
if __name__=='__main__':
    print('LOG Lotte left edge',A.LOG.bearing(173.5,795,150),A.LOG.bearing(176.,524,60))
    for t in (170.5,172,173.5,175,176,177,178): print('LOG',t,'south',vp(A.LOG,t,180),'west',vp(A.LOG,t,270))
    for t in (1.2,3,4.6,8,18.3,36.8,40.8): print('GAL',t,'north',vp(A.GAL,t,0),'west',vp(A.GAL,t,270),'south',vp(A.GAL,t,180))
    for t in (93,96,98,101,104.6,107.6): print('YAR',t,'north',vp(A.YAR,t,0),'east',vp(A.YAR,t,90))
    for t in (262,266,268,272,274): print('STR',t,'north',vp(A.STR,t,0),'east',vp(A.STR,t,90))
