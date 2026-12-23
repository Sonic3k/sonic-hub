"""the two street pictures, the film from the parents' balcony and the block, all in the flat's axes at once: where each stood, how the street runs, how high a storey is"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); sys.path.insert(0,'/home/claude/vb/make')
import numpy as np, around as ar
from scipy.optimize import least_squares
from sv import ray
def ae(r): return np.degrees(np.arctan2(r[0],r[1])), np.degrees(np.arctan(r[2]))
# name: A picture (x, y, heading, pitch, fov), B picture, film (t, x, y)
BW=.4
F={'43 grille TL':((519,437,61,20,90),(388,122,101,10,90),(262,558.7,295)),'43 grille TR':((601,372,61,20,90),(763,35,101,10,90),(262,793.6,320)),
   '43 grille BL':((511,546,61,20,90),(381,373,101,10,90),(262,555,420.7)),'43 grille BR':((601,513,61,20,90),(771,345,101,10,90),(262,782,451)),
   'N wing corner':((833,133,341,0,90),(750,110,348,24,45),None),'re-entrant':((752,170,341,0,90),(583,187,348,24,45),None),
   'S1':((498,496,296,0,90),(566,487,251,0,90),None),'S2':((774,495,296,0,90),(697,498,251,0,90),None),'lamp':((834,480,296,0,90),(703,480,251,0,90),None),
   'pole1':((906,480,296,0,90),(768,480,251,0,90),None),'pole2':((1117,480,296,0,90),(925,480,251,0,90),None),'cab L':((1140,560,296,0,90),(1027,593,251,0,90),None),
   '5 party top':((774,150,316,24,50),(703,97,296,22,60),None),'5 S edge top':((421,22,316,24,50),(387,97,296,22,60),None),
   '307 bottom R':((838,562,316,24,50),(716,484,296,22,60),None),'307 awning R':((836,386,316,24,50),(713,320,296,22,60),None),
   '506/505 top':((1060,210,316,24,50),(1018,85,296,22,60),None),'505 bottom L':((1063,330,316,24,50),(1031,222,296,22,60),None),'406 bottom R':((1083,440,316,24,50),(1052,335,296,22,60),None)}
N=list(F); I={n:i for i,n in enumerate(N)}
def unpack(p): return p[:3],p[3:6],p[6],p[7:10],p[10:].reshape(-1,3)     # A: x z turn; B: x z turn; y of both; the film's turn about y, its lean about z and about x (degrees); points
def Rf(w):
    a,b,c=np.radians(w); cy,sy=np.cos(a),np.sin(a); Ry=np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]]); cz,sz=np.cos(b),np.sin(b); Rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]); cx,sx=np.cos(c),np.sin(c); Rx=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]); return Rx@Rz@Ry      # Ry adds a to a bearing; Rz lifts what lies east
def tosight(P,x,y,z,d): v=P-np.array([x,y,z]); return (np.degrees(np.arctan2(v[0],-v[2]))+28-d), np.degrees(np.arctan2(v[1],np.hypot(v[0],v[2])))
W=lambda a:(a+180)%360-180
def res(p,parts=False):
    a,b,yc,phi,P=unpack(p); o=[]; tag=[]
    for n in N:
        q=P[I[n]]
        for c,ob in ((a,F[n][0]),(b,F[n][1])):
            az,el=ae(ray(*ob)); A,E=tosight(q,c[0],yc,c[1],c[2]); w=1/.35 if n not in('lamp','pole1','pole2','S1','S2') else 1/.5; o+=[W(A-az)*w,(E-el)*w*(.3 if n in('lamp','pole1','pole2') else 1)]; tag+=[n+' az',n+' el']
        if F[n][2]:
            t,x,y=F[n][2]; cam=ar.STR.cam(t); c,r=ar.STR.ray(t,x,y); r=Rf(phi)@r; az=np.degrees(np.arctan2(r[0],-r[2])); el=np.degrees(np.arcsin(r[1])); v=q-cam; o+=[W(np.degrees(np.arctan2(v[0],-v[2]))-az)/.3,(np.degrees(np.arctan2(v[1],np.hypot(v[0],v[2])))-el)/.3]; tag+=[n+' film az',n+' film el']
    for v,e in (((.9965,-.068,.0485),(1,0,0)),((.058,-.0065,-.998),(0,0,-1))): r=Rf(phi)@np.array(v); o+=list((r-np.array(e))[[1]]/np.radians(1.)); tag+=['bars level '+str(e)]
    o+=[(phi[0]+3.3)/1.5]; tag+=['bars turn']
    d=np.array([b[0]-a[0],b[1]-a[1]]); o+=[(np.hypot(*d)-6.19)/BW,W(np.degrees(np.arctan2(d[0],-d[1]))+28-25.1)/1.5,a[2]/1.5,b[2]/1.5,(a[2]-b[2])/1.0]; tag+=['base','base dir','turn A','turn B','turns']
    o+=[(P[I['5 party top']][2]+.11)/.15,(P[I['307 bottom R']][2]+.11)/.25,(P[I['5 S edge top']][2]-6.4)/.2,(P[I['5 party top']][0]-11.55)/.15,(P[I['5 S edge top']][0]-11.55)/.15]; tag+=['5 party z','307 z','S edge z','5 x','5 x S']; o+=[(P[I['S1']][1]-P[I['S2']][1])/.1]; tag+=['pillars']
    return (np.array(o),tag) if parts else np.array(o)
if __name__=='__main__':
    p=np.concatenate([[24.7,6.6,0],[24.4,.4,0],[-11.5],[-4.,3.9,0.],np.array([[28,-8,-1.]]*4+[[15,4,-14],[11,4,-14],[19,-12,8.7],[19,-12,5.3],[19,-11.7,4.7],[19,-11.7,3.8],[19.5,-11.7,1.8],[19,-12.5,1.],[11.5,2.5,0],[11.5,2.5,6.3],[12,-6.6,0],[12,-4,0],[11.5,2.5,-6.6],[11.5,0,-6.6],[11.5,-3,-6.6]]).ravel()])
    r=least_squares(res,p,loss='soft_l1',max_nfev=400); a,b,yc,phi,P=unpack(r.x); print('A',np.round(a,2),'B',np.round(b,2),'cameras at y',round(yc,2),'film turned',np.round(phi,2),'cost',round(r.cost,2))
    for n in N: print(f'{n:14s}',np.round(P[I[n]],2))
    o,t=res(r.x,True); print([(t[i],round(o[i],1)) for i in np.argsort(-abs(o))[:12]])
def solve(quiet=True):
    p=np.concatenate([[24.7,6.6,0],[24.4,.4,0],[-11.5],[-4.,3.9,0.],np.array([[28,-8,-1.]]*4+[[15,4,-14],[11,4,-14],[19,-12,8.7],[19,-12,5.3],[19,-11.7,4.7],[19,-11.7,3.8],[19.5,-11.7,1.8],[19,-12.5,1.],[11.5,2.5,0],[11.5,2.5,6.3],[12,-6.6,0],[12,-4,0],[11.5,2.5,-6.6],[11.5,0,-6.6],[11.5,-3,-6.6]]).ravel()])
    return least_squares(res,p,loss='soft_l1',max_nfev=400).x
class Eye:
    """a street picture set where it was taken: ray of a pixel in the flat's axes, and where it meets a plane or stands over a point"""
    def __init__(s,x,z,turn,y): s.c=np.array([x,y,z]); s.t=turn
    def d(s,px,py,h,p=0,fov=90): r=ray(px,py,h,p,fov); az,el=ae(r); a=np.radians(az-28+s.t); return np.array([np.sin(a),r[2],-np.cos(a)])
    def on(s,ob,n,k): n=np.array(n,float); d=s.d(*ob); return s.c+d*((k-n@s.c)/(n@d))
    def over(s,ob,x,z): d=s.d(*ob); r=np.hypot(x-s.c[0],z-s.c[2]); return s.c[1]+d[1]/np.hypot(d[0],d[2])*r
def eyes():
    a,b,yc,w,P=unpack(solve()); return Eye(a[0],a[1],a[2],yc),Eye(b[0],b[1],b[2],yc),w,{n:P[I[n]] for n in N}
