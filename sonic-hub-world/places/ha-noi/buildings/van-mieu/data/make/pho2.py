from matpho import *
from collections import Counter
F=[f for f in fronts() if f['kind'] in (0,1,2,3,4,5,8,10)]
SEL=dict(
 vm=lambda f: f['street']=='Phố Văn Miếu' and f['out'][0]<-.8 and f['c'][0]>2080 and -520<f['c'][1]<-150,
 qtg=lambda f: f['street']=='Phố Quốc Tử Giám' and f['out'][1]<-.7 and 1925<f['c'][0]<2260,
 tdt=lambda f: f['street']=='Phố Tôn Đức Thắng' and f['out'][0]>.8 and -520<f['c'][1]<-20,
 nth=lambda f: f['street']=='Phố Nguyễn Thái Học' and f['out'][1]>.7 and 1880<f['c'][0]<2140)
def order(L):
    e=(L[0]['b']-L[0]['a'])/L[0]['L']; return sorted(L,key=lambda f:(f['a']+f['b'])@e/2)
def one(f,P,s,top):
    m=(f['a']+f['b'])/2; e=(f['b']-f['a'])/f['L']; q=[]
    for k,p in enumerate(P):
        d=(p['xz']-m)@f['out']; o=abs((p['xz']-m)@e)
        if d>3 and d<45: q.append((d*.6+1.6*o,k))
    if not q or min(q)[0]>60: return None
    k=min(q)[1]; im,_=flat(f['a'],f['b'],f['out'],[P[k]],top=top,s=s,cost=lambda d,o:0); return im,P[k]
def sheet(name,srcs,s=20,top=15.,W=1900,tag=''):
    L=order([f for f in F if SEL[name](f)]); PS=[panos(x) for x in srcs]; rows=[]; row=[]; w=0; out=[]
    for f in L:
        cols=[]
        for P in PS:
            r=one(f,P,s,top); im=r[0] if r else np.zeros((int((top+.6)*s),int(f['L']*s),3),np.uint8); im=im.copy(); y=int((top-f['h'])*s); cv2.line(im,(0,y),(6,y),(0,255,255),2); cv2.line(im,(0,0),(0,im.shape[0]),(0,0,255),1)
            if r: cv2.putText(im,r[1]['date'][2:7],(3,im.shape[0]-4),0,.36,(0,255,255),1,cv2.LINE_AA)
            cols.append(im)
        b=np.vstack([np.zeros((14,cols[0].shape[1],3),np.uint8)]+cols); cv2.putText(b,f"{f['sq'][0]}.{-f['sq'][1]}.{f['n']} {f['h']:.0f}m",(2,11),0,.36,(255,255,255),1,cv2.LINE_AA)
        if w+b.shape[1]>W and row: rows.append(np.hstack(row)); row=[]; w=0
        row.append(b); w+=b.shape[1]
    rows.append(np.hstack(row)); M=max(r.shape[1] for r in rows)
    for i,r in enumerate(rows): r=np.hstack([r,np.zeros((r.shape[0],M-r.shape[1],3),np.uint8)]); cv2.imwrite(f'/home/claude/vm/pano/h_{name}{tag}{i}.jpg',r,[cv2.IMWRITE_JPEG_QUALITY,86]); out.append(r.shape)
    print(name,len(L),out)
if __name__=='__main__':
    for n in SEL: sheet(n,['wonav','google2017','google2018'])
