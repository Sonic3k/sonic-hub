import numpy as np,cv2,sys
def plot(P,C,i,j,lo,hi,name,S=1300,cam=None,r=1,step=5,sel=None,neg=False):
    """axes i (right) and j (down) of the points P between lo and hi"""
    ok=np.ones(len(P),bool) if sel is None else sel; u,v=P[ok,i],P[ok,j]; cc=C[ok]; k=S/(hi[0]-lo[0]); W,H=S,int((hi[1]-lo[1])*k); im=np.full((H,W,3),22,np.uint8)
    for g in np.arange(np.ceil(lo[0]/step)*step,hi[0],step): x=int((g-lo[0])*k); cv2.line(im,(x,0),(x,H),(60,60,60) if g else (0,120,120),1); cv2.putText(im,f'{g:g}',(x+2,11),0,.36,(0,255,0),1,cv2.LINE_AA)
    for g in np.arange(np.ceil(lo[1]/step)*step,hi[1],step): y=int((g-lo[1])*k); cv2.line(im,(0,y),(W,y),(60,60,60) if g else (0,120,120),1); cv2.putText(im,f'{g:g}',(2,y-2),0,.36,(0,255,0),1,cv2.LINE_AA)
    x=((u-lo[0])*k).astype(int); y=((v-lo[1])*k).astype(int); q=(x>=0)&(x<W)&(y>=0)&(y<H)
    for a,b,t in zip(x[q],y[q],cc[q]): cv2.circle(im,(int(a),int(b)),r,tuple(int(min(255,s*1.25+12)) for s in t[::-1]),-1)
    if cam is not None:
        for a,b in zip(((cam[:,i]-lo[0])*k).astype(int),((cam[:,j]-lo[1])*k).astype(int)): cv2.circle(im,(int(a),int(b)),2,(0,255,255),-1)
    cv2.imwrite(f'/home/claude/vb/sheets/{name}.jpg',im,[1,90]); return im
