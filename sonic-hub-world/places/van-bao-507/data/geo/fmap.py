"""the map in the flat's axes. The drawing's own turn is 27.3° (the houses' outlines and the street agree with each other, not with the compass)"""
import json,numpy as np,cv2,math,sys
A=27.3; AN=(-33.6,9.3); F0=(5.7,6.32)      # the middle of the south face on the map and in the flat
ex=np.array([math.sin(math.radians(90+A)),-math.cos(math.radians(90+A))]); ez=np.array([math.sin(math.radians(180+A)),-math.cos(math.radians(180+A))])
def m2f(p): d=np.asarray(p,float)-AN; return np.stack([d@ex+F0[0],d@ez+F0[1]],-1)
def f2m(q): q=np.asarray(q,float)-F0; return q[...,:1]*ex+q[...,1:]*ez+AN
def ll2m(lat,lon): return np.array([(lon-105.8175)*103904,(21.0345-lat)*110574])
D=json.load(open('/home/claude/vb/geo/osm.json')); N=D['N']; W=D['W']
def ways():
    for i,(ns,t) in W.items():
        P=np.array([ll2m(N[n][0],N[n][1]) for n in ns if n in N]); 
        if len(P)>1: yield i,m2f(P),t
