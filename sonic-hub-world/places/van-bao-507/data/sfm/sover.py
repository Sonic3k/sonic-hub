"""python3 sover.py <fit.json> <out> t,t,… [k]: the fitted stair's edges drawn over the frames"""
import sys; sys.path.insert(0,'/home/claude/vb/make'); from smodel import *; from see import vframe
s=model(); s.load(sys.argv[1]); k=float(sys.argv[4]) if len(sys.argv)>4 else .86; a=[]
for t in sys.argv[3].split(','):
    t=float(t); y=s.pos(t)[1]; E=edges(s)+edges(s,'4') if t>90 else edges(s); E=edges(s,'4')+[e for e in edges(s) if e[0] in ('lTs','lLs','lFn','eTs','eLs','eFn','gB0','xB0')] if t>110 else E
    o=overlay(s,t,vframe(3110,t),E,k); cv2.putText(o,f'{t:g}',(8,26),0,.8,(80,255,80),2); a.append(o)
if len(a)%2: a.append(np.zeros_like(a[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{sys.argv[2]}.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]),[1,90])
