"""the street's south stretch from three standpoints at once: Street View C (April 2017), his photograph of 3 February 2011 (IMG_5673), the film from the balcony (S2, 9 June 2013)"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); sys.path.insert(0,'/home/claude/vb/make')
import numpy as np, svfit2, str2; from scipy.optimize import least_squares
A,B,w,PN=svfit2.eyes(); S=str2.S2; g=-13.4; FL=1590.
OBC=svfit2.OB['C'][3]                                              # C/335: things already placed
# name: guess (x, z) · C: (x, y of its foot or None, heading, pitch) … · photo: (x, y foot) · film 259.5: x, y
F={'post49S':((29.76,20.72),[(500,932,135,14),(117,None,170,14)],(122,808),None),'post49N':((29.5,16.98),[(592,868,85,10)],None,None),'wall49R':((29.9,23.5),[(745,880,135,14),(420,845,170,14)],(310,775),None),
   'pillar51':((28.1,23.9),[(935,975,135,14),(543,935,170,14)],(460,776),None),'pole51':((27.7,24.5),[(1035,985,135,14),(603,908,170,14)],(515,752),None),'villa':((31.45,24.35),[(683,None,135,14),(394,None,170,14)],(240,None),None),
   'wall34S':((19.05,22.7),[(564,862,265,14)],(1157,790),None),'gate34S':((19.4,12.75),[(636,770,335,10)],(1302,1108),None),'poleR':((20.2,19.),[],(1110,833),None)}
N=list(F)
def raydir(px,py,h,p):
    a=np.radians(h-28); q=np.radians(p); s=np.array([np.cos(a),0,np.sin(a)]); f=np.array([np.sin(a)*np.cos(q),np.sin(q),-np.cos(a)*np.cos(q)]); u=np.cross(s,f); return f+s*(px-520)/496-u*(py-496)/496
def photo(p,x,y):
    a,b,r=np.radians(p); f=np.array([np.sin(a)*np.cos(b),np.sin(b),-np.cos(a)*np.cos(b)]); s=np.array([np.cos(a),0,np.sin(a)]); u=np.cross(s,f); s,u=s*np.cos(r)+u*np.sin(r),u*np.cos(r)-s*np.sin(r); return f+s*(x-800)/FL-u*(y-600)/FL
az=lambda d:np.degrees(np.arctan2(d[0],-d[2])); W=lambda a:(a+180)%360-180
def res(q,full=False):
    cx,cz,ct,cy,x,z,h,p,r,y=q[:10]; P=q[10:].reshape(-1,2); o=[]; t=[]
    for k,(u,v) in OBC.items(): a=svfit2.px(PN[k],np.array([cx,cy,cz]),335+ct,10); o.append((a[0]-u)/8); t.append('C '+k)
    for i,n in enumerate(N):
        X=np.array([P[i,0],g,P[i,1]])
        for (u,v,hh,pp) in F[n][1]:
            d=raydir(u,v if v else 500,hh+ct,pp); e=X-np.array([cx,cy,cz]); o.append(W(az(d)-az(e))/.5); t.append('C '+n+' az')
            if v: el=np.degrees(np.arctan2(d[1],np.hypot(d[0],d[2]))); o.append((el-np.degrees(np.arctan2(e[1],np.hypot(e[0],e[2]))))/1.0); t.append('C '+n+' foot')
        if F[n][2]:
            u,v=F[n][2]; d=photo((h,p,r),u,v if v else 600); e=X-np.array([x,y,z]); o.append(W(az(d)-az(e))/.35); t.append('P '+n+' az')
            if v: el=np.degrees(np.arctan2(d[1],np.hypot(d[0],d[2]))); o.append((el-np.degrees(np.arctan2(e[1],np.hypot(e[0],e[2]))))/.5); t.append('P '+n+' foot')
    o+=[(cx-25.3)/.8,(cz-20)/.8,ct/1.5,(cy+10.67)/.12,(y+11.85)/.12,(P[N.index('gate34S'),0]-19.3)/.3,(P[N.index('gate34S'),1]-12.8)/.4]; t+=['cx','cz','ct','cy','py','g34x','g34z']
    return (np.array(o),t) if full else np.array(o)
q0=np.concatenate([[24.6,19.37,-.6,-10.67,20.3,9.,168,2,1,-11.85],np.array([F[n][0] for n in N]).ravel()]); r=least_squares(res,q0,loss='soft_l1',max_nfev=600); q=r.x
print('C',np.round(q[:4],2),'photo',np.round(q[4:10],2),'cost',round(r.cost,2)); [print(f'{n:9s}',np.round(q[10+2*i:12+2*i],2),'was',F[n][0]) for i,n in enumerate(N)]
o,t=res(q,True); print([(t[i],round(float(o[i]),1)) for i in np.argsort(-abs(o))[:12]])
np.save('joint.npy',q)
def pg(u,v,h0=g): d=photo(q[6:9],u,v); c=np.array([q[4],q[9],q[5]]); k=(h0-c[1])/d[1]; return np.round((c+d*k)[[0,2]],2)
if __name__=='__main__':
    for n,u,v in (('kerb near',870,1050),('kerb mid',1000,850),('kerb far',1060,745),('dash1 a',0,1115),('dash1 b',265,1010),('dash2 a',565,880),('dash2 b',660,842),('dash3 a',765,792),('dash3 b',805,778),('E edge',480,790),('shutter L',622,728),('shutter R',668,722),('E far',760,712),('W next door L',1125,740),('ramp S edge',1290,1150)): print(n,pg(u,v))
