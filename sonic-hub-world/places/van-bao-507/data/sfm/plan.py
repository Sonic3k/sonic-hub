import numpy as np,cv2,sys
def dens(P,C,ax,s,lo,hi,path=None,ns=None,step=1.0):
    W=int((hi[0]-lo[0])*s);H=int((hi[1]-lo[1])*s); im=np.zeros((H,W,3),np.float32);cn=np.zeros((H,W),np.float32)
    u=((P[:,ax[0]]-lo[0])*s).astype(int); v=((P[:,ax[1]]-lo[1])*s).astype(int); k=(u>=0)&(u<W)&(v>=0)&(v<H)
    np.add.at(im,(v[k],u[k]),C[k].astype(np.float32)); np.add.at(cn,(v[k],u[k]),1)
    o=im/np.maximum(cn,1)[...,None]; a=np.clip(cn/3,0,1)[...,None]*.85+.15*(cn>0)[...,None]; o=np.clip(o*1.1+25,0,255); o=(255*(1-a)+o*a*.8)
    o=o[...,::-1].astype(np.uint8).copy()
    for g in np.arange(np.ceil(lo[0]/step)*step,hi[0],step): x=int((g-lo[0])*s); cv2.line(o,(x,0),(x,H),(225,215,200),1); cv2.putText(o,f'{g:g}',(x+2,10),0,.38,(150,80,30),1,cv2.LINE_AA)
    for g in np.arange(np.ceil(lo[1]/step)*step,hi[1],step): y=int((g-lo[1])*s); cv2.line(o,(0,y),(W,y),(225,215,200),1); cv2.putText(o,f'{g:g}',(2,y-2),0,.38,(150,80,30),1,cv2.LINE_AA)
    o2=o.copy(); m=cn>0; 
    if path is not None:
        q=np.c_[(path[:,ax[0]]-lo[0])*s,(path[:,ax[1]]-lo[1])*s]
        for i,p in enumerate(q): cv2.circle(o,(int(p[0]),int(p[1])),2,(0,0,230),-1,cv2.LINE_AA)
        if ns is not None:
            for i in range(0,len(q),10): cv2.putText(o,'%.0f'%(ns[i]/29.97),(int(q[i][0])+3,int(q[i][1])),0,.36,(0,120,0),1,cv2.LINE_AA)
    return o
if __name__=='__main__':
    f=np.load(sys.argv[1]); P,C=f['P'],f['C']; ax={'top':(0,2),'xy':(0,1),'zy':(2,1)}[sys.argv[2]]; s=float(sys.argv[3]); b=[float(v) for v in sys.argv[4].split(',')]
    k=np.ones(len(P),bool)
    if len(sys.argv)>6:
        o=3-ax[0]-ax[1]; a,z=[float(v) for v in sys.argv[6].split(',')]; k=(P[:,o]>a)&(P[:,o]<z)
    im=dens(P[k],C[k],ax,s,(b[0],b[1]),(b[2],b[3]),f['c'],f['n']); 
    if ax[1]==1: im=im
    cv2.imwrite(sys.argv[5],im)
