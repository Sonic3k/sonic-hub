# The ground and the map of the waterfront at Long Beach: the U.S. Geological Survey's height model (3DEP, public domain) and OpenStreetMap (ODbL), cut into ../measured.js. Run in an empty folder, which keeps what was read:
#   python3 -I <repo>/sonic-hub-world/places/long-beach/data/measured.py <repo>/sonic-hub-world/places/long-beach/measured.js
import urllib.request,urllib.parse,json,math,os,sys,base64,xml.etree.ElementTree as E
import numpy as np
from PIL import Image
LA0,LO0=33.76024,-118.19411; KX=111320*math.cos(math.radians(LA0))*1.0011; KY=110922.; UA={'User-Agent':'places-check/1'}
S='https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage?'
def dem(name,x0,x1,y0,y1,res):
    if not os.path.exists(name):
        q=dict(bbox=','.join(map(str,(LO0+x0/KX,LA0+y0/KY,LO0+x1/KX,LA0+y1/KY))),bboxSR=4326,imageSR=4326,size=f'{round((x1-x0)/res)},{round((y1-y0)/res)}',format='tiff',pixelType='F32',interpolation='RSP_BilinearInterpolation',f='image',adjustAspectRatio='false')
        open(name,'wb').write(urllib.request.urlopen(urllib.request.Request(S+urllib.parse.urlencode(q),headers=UA),timeout=200).read())
    a=np.array(Image.open(name)); return np.where(np.isfinite(a)&(a>-5)&(a<500),a,0.4),x0,y1,res
def at(R,x,y):
    a,x0,y1,s=R; c=np.clip((x-x0)/s-.5,0,a.shape[1]-1.01); r=np.clip((y1-y)/s-.5,0,a.shape[0]-1.01); i,j=r.astype(int),c.astype(int); u,v=r-i,c-j; return (a[i,j]*(1-v)+a[i,j+1]*v)*(1-u)+(a[i+1,j]*(1-v)+a[i+1,j+1]*v)*u
near=dem('near.tif',-700,500,-300,500,1.0); wide=dem('wide.tif',-3000,4000,-4000,3000,8)
G=[]
for n,x0,x1,y0,y1,s,R in (('park',-330,100,-76,108,2,near),('town',-700,500,-300,500,10,near),('port',-2400,2400,-3200,2400,60,wide)):
    X,Y=np.meshgrid(np.arange(x0,x1+.1,s),np.arange(y0,y1+.1,s)); g=at(R,X,Y); g=np.where(g<.75,-1.2,g); q=np.round(g/.02).astype('<i2'); G.append(dict(id=n,x=x0,n=y0,step=s,w=g.shape[1],h=g.shape[0],unit=.02,data=base64.b64encode(q.tobytes()).decode())); print(n,g.shape,round(float(g.max()),1))
N={}; W=[]
for i,b in enumerate(((-118.204,33.752,-118.196,33.766),(-118.196,33.757,-118.188,33.766),(-118.196,33.748,-118.186,33.757),(-118.188,33.757,-118.180,33.766),(-118.203,33.7655,-118.183,33.7725))):
    f=f'osm{i}.osm'
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox=%s'%','.join(map(str,b)),headers=UA),timeout=150).read())
    r=E.parse(f).getroot()
    for n in r.iter('node'): N[n.get('id')]=((float(n.get('lon'))-LO0)*KX,(float(n.get('lat'))-LA0)*KY,{q.get('k'):q.get('v') for q in n.iter('tag')})
    for w in r.iter('way'): W.append((w.get('id'),{q.get('k'):q.get('v') for q in w.iter('tag')},[q.get('ref') for q in w.findall('nd')]))
W=list({w[0]:w for w in W}.values()); pts=lambda n,k=1:[[round(N[q][0],k),round(N[q][1],k)] for q in n if q in N]
inp=lambda p:p and all(-330<x<105 and -76<y<108 for x,y in p)
paths=[[t.get('highway'),pts(n)] for i,t,n in W if t.get('highway') in('footway','cycleway','path','pedestrian') and inp(pts(n))]
trees=[[round(p[0],1),round(p[1],1)] for p in N.values() if p[2].get('natural')=='tree' and -330<p[0]<105 and -76<p[1]<108]
bench=[[round(p[0],1),round(p[1],1)] for p in N.values() if p[2].get('amenity')=='bench' and -60<p[0]<80 and -60<p[1]<70 and math.hypot(p[0],p[1])>30]
def high(t):
    try: return float(t.get('height','0').split()[0]) or 3.4*float(t.get('building:levels','0'))
    except ValueError: return 0
build=[]
for i,t,n in W:
    p=pts(n,0)
    if not('building' in t or 'building:part' in t) or len(p)<4 or i in('438331516','1054968664'): continue
    c=[sum(q[k] for q in p)/len(p) for k in(0,1)]; H=high(t); d=math.hypot(*c)
    if H>=24 or (d<480 and c[0]>-40 and c[1]<420): build.append([round(H or 6),p])
piers=[pts(n) for i,t,n in W if i in('494500753','494500754')]; bridge=[pts(n) for i,t,n in W if i=='885302186'][0]; ship=[pts(n) for i,t,n in W if i=='438331516'][0]; wall=[pts(n) for i,t,n in W if i=='428829749'][0]
print(len(paths),'paths',len(trees),'trees',len(bench),'benches',len(build),'buildings')
J=lambda o:json.dumps(o,separators=(',',':'))
open(sys.argv[1],'w').write('''/* The waterfront at Long Beach as measured. Written by data/measured.py: do not edit. RELIEF: the height model of the U.S. Geological Survey (3DEP, public domain), grids of heights in `unit` metres as little-endian int16 in base64, row by row
   from the south; -1.2 is water. The rest: OpenStreetMap (c) OpenStreetMap contributors, ODbL, read 24/12/2026. All in metres east and north of the lighthouse's middle (33.76024, -118.19411). */
export const RELIEF = '''+J(G)+';\nexport const PATHS = '+J(paths)+';\nexport const TREES = '+J(trees)+';\nexport const BENCHES = '+J(bench)+';\nexport const BUILDINGS = '+J(build)+';\nexport const PIERS = '+J(piers)+';\nexport const BRIDGE = '+J(bridge)+';\nexport const SHIP = '+J(ship)+';\nexport const BREAKWATER = '+J(wall)+';\n')
