"""straight-on pictures of the houses across the street, out of the balcony video"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from around import *
X0=lambda z,dx=0: 25.25+.04*z+dx
def front(z0,z1,y0,y1,dx,ts,ppm=52,ref=0,view=STR,align=True):
    """a piece of the row's front between z0 and z1, y0 and y1, dx behind (+) or before (-) the line"""
    n=np.hypot(1,.04); X=grid((X0(z0,dx),y1,z0),(.04/n,0,1/n),(0,-1,0),(z1-z0)*n,y1-y0,ppm); return fuse(view,ts,X,ref,align)
if __name__=='__main__':
    S=dict(a37=(-15.2,-11.2,-12.6,3.5,0,(272.,273.,274.5,275.2)),a39u=(-11.4,-5.8,-7.2,3.,0,(272.,271.4,273.,274.5)),a39l=(-11.4,-5.8,-12.6,-6.8,0,(262.,262.6,263.2,264.4)),a41u=(-5.9,-1.9,-4.6,8.,0,(267.2,267.6,243.2,244.)),a41l=(-5.9,-1.9,-12.6,-3.,0,(262.,261.6,262.6,256.5)),
     a43u=(-2.0,2.2,-4.2,3.,0,(267.2,266.9,267.6)),a43l=(-2.0,2.2,-12.6,-3.,0,(262.,261.6,262.6,256.5)),a45u=(2.0,6.1,-5.,2.,0,(261.,262.,240.2,240.8)),a45l=(2.0,6.1,-12.6,-3.,0,(262.,261.6,262.6,256.5)),a47=(5.9,9.8,-12.6,-2.,0,(256.5,256.,257.,262.)),a49l=(9.6,15.2,-12.6,-4.4,0,(256.5,256.,257.)),a49u=(9.6,15.2,-8.,1.5,0,(260.5,260.2,260.8,259.8)))
    want=sys.argv[1].split(',') if len(sys.argv)>1 else list(S); rows=[]
    for n in want:
        z0,z1,y0,y1,dx,ts=S[n]; im,m,k=front(z0,z1,y0,y1,dx,ts); print(n,im.shape,k,[round(float(STR.p.n[STR.p.near(t)]/29.97),2) for t in ts]); np.savez_compressed(f'/home/claude/vb/make/pic/{n}.npz',im=im,m=m); cv2.putText(im,n,(4,14),0,.45,(0,0,255),1,cv2.LINE_AA); rows.append(im)
    H=max(r.shape[0] for r in rows); cur=[];w=0;L=[]
    for r in rows:
        if w+r.shape[1]>1700: L.append(cur);cur=[];w=0
        cur.append(cv2.copyMakeBorder(r,0,H-r.shape[0],0,8,cv2.BORDER_CONSTANT,value=(60,60,60))); w+=r.shape[1]+8
    L.append(cur); W=max(sum(c.shape[1] for c in l) for l in L); s=np.vstack([(lambda q:cv2.copyMakeBorder(q,0,8,0,W-q.shape[1],cv2.BORDER_CONSTANT))(np.hstack(l)) for l in L]); cv2.imwrite('/home/claude/vb/sheets/fr1.jpg',s,[1,90]); print(s.shape)
