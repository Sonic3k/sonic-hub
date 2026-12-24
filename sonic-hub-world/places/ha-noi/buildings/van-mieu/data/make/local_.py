import numpy as np, math
import sys; sys.path.insert(0,'/home/claude/vm'); from osm import *
TH=math.radians(6.9); O=np.array([2043.5,-202.1])
E=np.array([math.cos(TH),-math.sin(TH)]); NN=np.array([-math.sin(TH),-math.cos(TH)])
def to_uv(x,z): d=np.array([x,z]).T-O; return np.stack([d@E,d@NN],-1)
def uv2r(u,v): return O+np.multiply.outer(np.asarray(u,float),E)+np.multiply.outer(np.asarray(v,float),NN)
def uvof(i):
    w=next(q for q in W if q[0]==str(i)); return np.array([to_uv(*ll2f(*N[k])) for k in w[2]])
if __name__=='__main__':
    pick=[]
    for i,t,ns in W:
        p=[N[k] for k in ns if k in N]
        if not p: continue
        q=np.array([to_uv(*ll2f(*a)) for a in p]); c=q.mean(0)
        if not(-75<c[0]<45 and -10<c[1]<320): continue
        if any(k in t for k in('building','barrier','natural','building:part')) or t.get('landuse') or t.get('leisure'):
            lo,hi=q.min(0),q.max(0); nm=t.get('name') or t.get('barrier') or t.get('natural') or t.get('landuse') or t.get('leisure') or 'nhà'
            pick.append((c[1],f"{nm:16s} u {lo[0]:7.1f} {hi[0]:7.1f}  v {lo[1]:7.1f} {hi[1]:7.1f}  ({len(p)}) {i}"))
    for _,s in sorted(pick): print(s)
