"""on(t, px, axis, value): where the ray through a pixel (1280×720) of frame t meets a plane; cameras of fit.json, else cams.json"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); sys.path.insert(0,'/home/claude/vb/make')
import json, numpy as np, cv2
from sfit import und
C={float(k):np.array(v) for k,v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}
def on(t,px,ax,val):
    c=C[t]; p=np.array(px,float)
    if len(c)>6: p=p-np.asarray(c[6:8])*(p[1]-360)/360
    q=und([p])[0]; R=cv2.Rodrigues(c[:3])[0]; tv=c[3:6]; d=R.T@np.array([*q,1.]); o=-R.T@tv; return (o+(val-o[ax])/d[ax]*d).round(2)
