# The ground at the Esplanade, Redondo Beach: asks the U.S. Geological Survey's height model (3DEP, public domain) for it, cuts it into grids and writes ../relief.js. Run in an empty folder, which keeps the rasters:
#   python3 -I <repo>/sonic-hub-world/places/esplanade/data/relief.py <repo>/sonic-hub-world/places/esplanade/relief.js
import urllib.request,urllib.parse,json,math,os,sys,base64
import numpy as np
from PIL import Image
from scipy import ndimage
S='https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/'
LA0,LO0=33.8262,-118.3902; KX=111320*math.cos(math.radians(LA0))*1.0011; KY=110922.
def get(name,x0,x1,y0,y1,res):   # metres east/north of the place's point
    bb=(LO0+x0/KX,LA0+y0/KY,LO0+x1/KX,LA0+y1/KY); w,h=round((x1-x0)/res),round((y1-y0)/res)
    q=dict(bbox=','.join(map(str,bb)),bboxSR=4326,imageSR=4326,size=f'{w},{h}',format='tiff',pixelType='F32',interpolation='RSP_BilinearInterpolation',f='image',adjustAspectRatio='false')
    b=urllib.request.urlopen(urllib.request.Request(S+'exportImage?'+urllib.parse.urlencode(q),headers={'User-Agent':'places-check/1'}),timeout=200).read(); open(name,'wb').write(b); print(name,len(b),w,h)
R={'near.tif':(-300,300,-1000,600,1.0),'mid.tif':(-3000,3000,-6000,6000,8),'pv.tif':(-14000,4000,-16000,0,60),'smm.tif':(-60000,6000,10000,40000,300)}
for n,a in R.items():
    if not os.path.exists(n): get(n,*a)
def raster(name,lim):
    x0,x1,y0,y1,s=R[name]; a=np.array(Image.open(name)); a=np.where(np.isfinite(a)&(a>-5)&(a<lim),a,0.)
    def f(x,y):
        c=np.clip((np.asarray(x,float)-x0)/s-.5,0,a.shape[1]-1.01); r=np.clip((y1-np.asarray(y,float))/s-.5,0,a.shape[0]-1.01); i,j=r.astype(int),c.astype(int); u,v=r-i,c-j; return (a[i,j]*(1-v)+a[i,j+1]*v)*(1-u)+(a[i+1,j]*(1-v)+a[i+1,j+1]*v)*u
    return f,a
near,A=raster('near.tif',60); mid,_=raster('mid.tif',200); pv,_=raster('pv.tif',500); smm,_=raster('smm.tif',1300)
# The model has the water flat at 0.4 m. Its edge, smoothed along the shore:
N=np.arange(-1000,600)+.5; edge=np.array([ (lambda r: -300+np.argmax(r>0.55))(A[int(600-n),:]) for n in N],float); edge=ndimage.gaussian_filter1d(ndimage.median_filter(edge,31),14)
def shore(y): return np.interp(y,N,edge)
def beach(x,y):   # the sand by the water as his pictures of 2019 and 2022 have it (EVIDENCE.md): from 1.45 m, six metres up from the model's edge, a metre down in 22, and on under the water; above that it runs into the measured beach
    z=near(x,y); e=shore(y); low=np.maximum(1.45-(e+6-x)/22.,-3.5); up=near(e+15,y); t=np.clip((x-e-6)/9.,0,1); return np.where(x<e+6,low,np.where(x<e+15,1.45+(up-1.45)*t,z))
def grid(x0,x1,y0,y1,s,f): xs=np.arange(x0,x1+.01,s); ys=np.arange(y0,y1+.01,s); return f(*np.meshgrid(xs,ys))
far=lambda f,low: (lambda x,y: (lambda z: np.where(z<low,-2.,z))(f(x,y)))
def whole(g,least):   # far out over the water the model has scraps of other tiles, hills of one cell: only what hangs together is land
    q,n=ndimage.label(g>0); size=ndimage.sum(g>0,q,range(n+1)); return np.where(size[q]>=least,g,-2.)
G=[('bac',-46,34,-130,176,1,.01,beach),('nam',-36,34,-560,-420,1,.01,beach),('giua',-46,34,-420,-130,2,.01,beach),('cat',-152,32,-900,500,4,.01,beach),
   ('pho',-600,1400,-2600,2200,20,.05,far(mid,1.05)),('pv',-9600,2400,-13200,-2600,80,.05,far(pv,2.)),('monica',-59500,5500,12000,39500,500,.05,far(smm,2.))]
o=[]
for n,x0,x1,y0,y1,s,k,f in G:
    g=grid(x0,x1,y0,y1,s,f); g=whole(g,{'pv':400,'monica':12}.get(n,0)) if n in ('pv','monica') else g; q=np.round(g/k).astype('<i2'); o.append(dict(id=n,x=x0,n=y0,step=s,w=g.shape[1],h=g.shape[0],unit=k,data=base64.b64encode(q.tobytes()).decode())); print(n,g.shape,round(float(g.min()),1),round(float(g.max()),1),len(o[-1]['data'])//1024,'KB')
E=[[round(float(shore(n)),1),int(n)] for n in range(-900,501,20)]
open(sys.argv[1],'w').write('''/* The ground at the Esplanade, Redondo Beach, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 27/12/2026 of elevation.nationalmap.gov), cut into grids. Written by a
   script (EVIDENCE.md says how): do not edit. Each grid: its south-west corner in metres east (x) and north (n) of the place's own point (33.8262, -118.3902), its step, its size, and heights in `unit` metres as
   little-endian int16 in base64, row by row from the south. The model has the water flat at 0.4 m: round its edge (EDGE: [east, north]) the sand is laid as his pictures have it, a metre down in 22, and carried on under the water. */
export const EDGE = '''+json.dumps(E).replace(' ','')+';\nexport const RELIEF = '+json.dumps(o,indent=1)+';\n')
