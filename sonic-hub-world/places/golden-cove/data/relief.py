# The ground at Golden Cove: asks the U.S. Geological Survey's height model (3DEP, public domain) for it, cuts it into grids and writes ../relief.js. Run in an empty folder, which keeps the rasters:
#   python3 -I <repo>/sonic-hub-world/places/golden-cove/data/relief.py <repo>/sonic-hub-world/places/golden-cove/relief.js
import urllib.request,urllib.parse,json,math,os,sys,base64
import numpy as np
from PIL import Image
from scipy import ndimage
S='https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/'
LA0,LO0=33.7548,-118.4146; KX=111320*math.cos(math.radians(LA0))*1.0011; KY=110922.
def get(name,x0,x1,y0,y1,res):   # metres east/north of where he stood
    bb=(LO0+x0/KX,LA0+y0/KY,LO0+x1/KX,LA0+y1/KY); w,h=round((x1-x0)/res),round((y1-y0)/res)
    q=dict(bbox=','.join(map(str,bb)),bboxSR=4326,imageSR=4326,size=f'{w},{h}',format='tiff',pixelType='F32',interpolation='RSP_BilinearInterpolation',f='image',adjustAspectRatio='false')
    b=urllib.request.urlopen(urllib.request.Request(S+'exportImage?'+urllib.parse.urlencode(q),headers={'User-Agent':'places-check/1'}),timeout=200).read(); open(name,'wb').write(b); print(name,len(b),w,h)
for a in (('near.tif',-520,520,-1020,1020,1.0),('mid.tif',-1600,2400,-1600,2400,4),('cat.tif',-22000,14000,-52000,-24000,125),('smm.tif',-90000,12000,25000,52000,300)):
    if not os.path.exists(a[0]): get(*a)
def land(a,lim):   # where the model has nothing (far out at sea) the answer holds numbers that mean nothing: what is not joined to the coast and stands over 6 m is no rock but such a number, and so is all that lies among them
    a=np.where(np.isfinite(a)&(a>-5)&(a<lim),a,0.); lab,n=ndimage.label(a>1.05,np.ones((3,3))); top=ndimage.maximum(a,lab,range(n+1)); size=ndimage.sum(a>1.05,lab,range(n+1)); keep=np.array(top)<6; keep[int(np.argmax(size))]=True; bad=ndimage.binary_dilation(~keep[lab],iterations=60)&(lab!=int(np.argmax(size))); return np.where(bad,0.,a)
Z=land(np.array(Image.open('near.tif')),450); X0,Y1=-520,1020
def h(x,y):
    c=np.clip(np.asarray(x)-X0-.5,0,Z.shape[1]-1.01); r=np.clip(Y1-np.asarray(y)-.5,0,Z.shape[0]-1.01); i,j=r.astype(int),c.astype(int); a,b=r-i,c-j
    return (Z[i,j]*(1-b)+Z[i,j+1]*b)*(1-a)+(Z[i+1,j]*(1-b)+Z[i+1,j+1]*b)*a
def grid(x0,x1,y0,y1,s,f): xs=np.arange(x0,x1+.01,s); ys=np.arange(y0,y1+.01,s); return f(*np.meshgrid(xs,ys))
def raster(p,ox,oy,s,lim):
    a=np.array(Image.open(p)); a=land(a,lim) if p=='mid.tif' else np.where(np.isfinite(a)&(a>-5)&(a<lim),a,0.)
    def f(x,y):
        c=np.clip((x-ox)/s-.5,0,a.shape[1]-1.01); r=np.clip((oy-y)/s-.5,0,a.shape[0]-1.01); i,j=r.astype(int),c.astype(int); u,v=r-i,c-j; return (a[i,j]*(1-v)+a[i,j+1]*v)*(1-u)+(a[i+1,j]*(1-v)+a[i+1,j+1]*v)*u
    return f
mid=raster('mid.tif',-1600,2400,4,420); cat=raster('cat.tif',-22000,-24000,125,700); smm=raster('smm.tif',-90000,52000,300,1300)
G=[('near',-120,50,-70,150,1,.01,h),('south',-60,150,-420,-66,2,.01,h),('north',-230,-60,90,340,2,.01,h),('coast',-496,496,-1000,1000,8,.02,h),('hills',-1600,2400,-1600,2400,40,.05,mid),('catalina',-21000,13000,-51000,-25000,400,.05,cat),('monica',-88000,10000,26000,51000,1000,.05,smm)]
o=[]
for n,x0,x1,y0,y1,s,k,f in G:
    g=grid(x0,x1,y0,y1,s,f); g=np.where(g<1.05,-1.5 if s<20 else -2,g); q=np.round(g/k).astype('<i2'); o.append(dict(id=n,x=x0,n=y0,step=s,w=g.shape[1],h=g.shape[0],unit=k,data=base64.b64encode(q.tobytes()).decode())); print(n,g.shape,round(float(g.max()),1),len(o[-1]['data'])//1024,'KB')
open(sys.argv[1],'w').write('''/* The ground at Golden Cove, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 26/12/2026 of elevation.nationalmap.gov), cut into grids. Written by a script
   (EVIDENCE.md says how): do not edit. Each grid: its south-west corner in metres east (x) and north (n) of the place's own point (33.7548, -118.4146), its step, its size, and heights in
   `unit` metres as little-endian int16 in base64, row by row from the south. What the model has under 1.05 m is water it flew over: written as -1.5 or -2. */
export const RELIEF = '''+json.dumps(o,indent=1)+';\n')
