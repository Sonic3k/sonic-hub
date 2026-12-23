"""where the later street pictures (C south, D north of the first two) stood: by things already placed"""
import numpy as np; from scipy.optimize import least_squares
from svfit import eyes
def px(P,c,h,p):
    v=np.array(P)-c; a=np.radians(h-28); r=np.array([np.cos(a),0,np.sin(a)]); q=np.radians(p); f=np.array([np.sin(a)*np.cos(q),np.sin(q),-np.cos(a)*np.cos(q)]); u=np.cross(r,f); z=v@f; return np.array([520+496*(v@r)/z,496-496*(v@u)/z])
A,B,w,P=eyes()
OB={'C':((25.3,20.),335,10,{'5 S edge top':(565,243),'re-entrant':(797,357),'N wing corner':(873,345),'S1':(757,598),'S2':(813,593),'lamp':(845,592),'pole2':(886,590)}),
    'D':((23.66,-10.6),240,10,{'5 S edge top':(545,290),'5 party top':(658,215),'307 bottom R':(645,455),'lamp':(372,591),'pole1':(388,591),'cab L':(446,636),'S1':(357,598)})}
def fit(n):
    c0,h,p,O=OB[n]
    def f(q):
        o=[]
        for k,(x,y) in O.items(): a=px(P[k],np.array([q[0],-10.67+q[3],q[1]]),h+q[2],p); o+=[(a[0]-x)/8,(a[1]-y)/(12 if k in('5 S edge top','re-entrant','N wing corner','5 party top','307 bottom R') else 60)]
        return np.array(o+[(q[0]-c0[0])/.8,(q[1]-c0[1])/.8,q[2]/1.5,q[3]/.1])
    r=least_squares(f,[*c0,0,0],loss='soft_l1'); return r.x,f(r.x)
if __name__=='__main__':
    for n in OB: x,o=fit(n); print(n,np.round(x,2),np.round(o,1))
