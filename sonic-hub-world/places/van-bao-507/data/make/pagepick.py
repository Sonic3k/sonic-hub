"""python3 pagepick.py t x,y …: what a pixel of the page's picture (960×540, pairst.py) shows"""
import sys, json; sys.path.insert(0,'/home/claude/vb/make')
import numpy as np, block32 as B
from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
from view import look
J={j['out']:j for j in json.load(open('/tmp/pairst.json'))}; j=J[f'ps_{float(sys.argv[1]):g}']; P=[];T=[];N=[];n=0
for tag,m in (('5',B.fifth().done()),('L',B.lower().done())): P.append(m['P']); T.append(m['T']+n); n+=len(m['P']); N+=[tag+' '+str(m['mats'][k]) for k in m['M']]
V=np.concatenate(P).astype(np.float32)[np.concatenate(T)]; sc=rtcs.EmbreeScene(); TriangleMesh(sc,V); e=np.array(j['eye'],float); R=look(e,np.array(j['at'],float)); f=270/np.tan(np.radians(j['fov'])/2)
for a in sys.argv[2:]:
    x,y=[float(v) for v in a.split(',')]; d=np.array([(x-480)/f,(y-270)/f,1.])@R; d/=np.linalg.norm(d); o=e.copy(); out=[]
    for _ in range(3):
        r=sc.run(np.float32([o]),np.float32([d]),query='INTERSECT',output=True); p=r['primID'][0]
        if p<0: out.append('open'); break
        o=o+d*(r['tfar'][0]+1e-3); out.append(N[p]+' '+str(o.round(3).tolist()))
    print(a,' | '.join(out))
