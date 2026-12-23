# the carved Di Lac, from the photograph of 27/1/2009: his picture without the flash, and how far each part stands out
import cv2,numpy as np
im=cv2.imread('/home/claude/vb/full/62aac6_2560_IMG_1481.jpg'); im=np.rot90(im,1).copy(); H,W=im.shape[:2]; s=W/900
# in the turned picture: x = y of the sheet, y = 1200 - x of the sheet
x0,x1,y0,y1=int(372*s),int(806*s),int((1200-1118)*s),int((1200-88)*s); c=im[y0:y1,x0:x1]; print(c.shape)
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(int); m=((hsv[...,1]>95)&(hsv[...,0]<26)&(hsv[...,0]>5)).astype(np.uint8)*255
hl=((hsv[...,2]>235)&(hsv[...,1]<110)).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((17,17),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+st[1:,4].argmax(); m=(l==k).astype(np.uint8)*255
cv2.imwrite('/home/claude/vb/sheets/dl.jpg',np.concatenate([cv2.resize(c,None,fx=.35,fy=.35),cv2.resize(cv2.merge([m]*3),None,fx=.35,fy=.35),cv2.resize(cv2.merge([hl]*3),None,fx=.35,fy=.35)],1)); np.savez('/tmp/dl.npz',c=c,m=m)
z=np.load('/tmp/dl.npz'); c,m0=z['c'],z['m']; f=.5; c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); H,W=c.shape[:2]
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m=((hsv[...,1]>95)&(hsv[...,0]<26)&(hsv[...,0]>5)).astype(np.uint8); m[int(H*.985):]=0; m[int(H*.955):,int(W*.4):int(W*.6)]=1; m[int(H*.985):]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
gm=np.where(m>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8); er=cv2.erode(m,np.ones((13,13),np.uint8)); di=cv2.dilate(m,np.ones((13,13),np.uint8)); gm[er>0]=cv2.GC_FGD; gm[di==0]=cv2.GC_BGD
cv2.grabCut(c,gm,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); m=((gm==1)|(gm==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); m[int(H*.985):]=0
inv=1-m; n,l,st,_=cv2.connectedComponentsWithStats(inv); 
for i in range(1,n):
    if st[i,4]<900: m[l==i]=1
hl=((hsv[...,2]>228)&(hsv[...,1]<125)).astype(np.uint8); hl=cv2.dilate(hl,np.ones((5,5),np.uint8)); hl[int(H*.93):,int(W*.25):int(W*.62)]|=((hsv[int(H*.93):,int(W*.25):int(W*.62),1]<110)*1).astype(np.uint8)
hl=cv2.dilate(hl,np.ones((3,3),np.uint8)); t=cv2.inpaint(c,hl*m,5,cv2.INPAINT_TELEA)
g=cv2.cvtColor(t,cv2.COLOR_BGR2GRAY).astype(np.float32); mf=m.astype(np.float32); bl=lambda a,s:cv2.GaussianBlur(a*mf,(0,0),s)/np.maximum(cv2.GaussianBlur(mf,(0,0),s),1e-3)
low=bl(g,60); fine=g-bl(g,14); mid=bl(g,14)-low
dt=cv2.distanceTransform(m,cv2.DIST_L2,5); R0=46.; q=np.minimum(dt,R0); z0=np.sqrt(np.maximum(q*(2*R0-q),0))/R0              # 0…1 rounded rim
y,x=np.mgrid[0:H,0:W].astype(np.float32); X,Y=x/f/2.857,y/f/2.857                                             # the sheet's pixels (.35 of the crop)
X,Y=x/f*.35,y/f*.35; ell=lambda cx,cy,rx,ry,h:h*np.sqrt(np.clip(1-((X-cx)/rx)**2-((Y-cy)/ry)**2,0,1))
d=.055*z0+np.maximum.reduce([ell(170,440,118,98,.062),ell(163,238,62,68,.05),ell(120,340,46,40,.03),ell(205,340,46,40,.03),ell(163,95,150,60,.03),ell(80,655,60,50,.04),ell(235,660,70,60,.03)])
d=cv2.GaussianBlur(d.astype(np.float32),(0,0),3)+np.clip(fine,-28,28)*.00028+np.clip(mid,-40,40)*.00012; d*=mf
alb=t.astype(np.float32)*((np.median(low[m>0])/np.maximum(low,40))**.75)[...,None]; alb=np.clip(alb*1.0,0,255); alb=np.where(m[...,None]>0,alb,np.median(t[m>0],0))
cv2.imwrite('tex/dilac.webp',alb.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88]); np.savez_compressed('pic/dilac.npz',d=d.astype(np.float32),m=m); print(alb.shape,d.max())
hh=cv2.GaussianBlur(d,(0,0),1.0)/.62*H; dx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5; dy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5
v=np.clip(200*(.3-dx*.5-dy*.5)+60,0,255); cv2.imwrite('/home/claude/vb/sheets/dl.jpg',np.concatenate([alb.astype(np.uint8),cv2.merge([(m*255).astype(np.uint8)]*3),cv2.merge([(d/d.max()*255).astype(np.uint8)]*3),cv2.merge([v.astype(np.uint8)]*3)],1))
