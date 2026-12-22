"""the sharpest frame of every stretch: python3 frames.py <video> <out dir> <stretch in frames>"""
import cv2,sys,os,numpy as np
src,out,step=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(out,exist_ok=True)
c=cv2.VideoCapture(src); n=0; best=None; kept=[]
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); s=cv2.Laplacian(cv2.GaussianBlur(g,(0,0),1),cv2.CV_32F).var()
    if best is None or s>best[0]: best=(s,n,f)
    n+=1
    if n%step==0:
        cv2.imwrite('%s/%05d.jpg'%(out,best[1]),best[2],[cv2.IMWRITE_JPEG_QUALITY,95]); kept.append(best[:2]); best=None
if best: cv2.imwrite('%s/%05d.jpg'%(out,best[1]),best[2],[cv2.IMWRITE_JPEG_QUALITY,95]); kept.append(best[:2])
np.save(out+'.npy',np.array(kept)); print(src,n,'frames ->',len(kept),'median sharp',np.median([k[0] for k in kept]))
