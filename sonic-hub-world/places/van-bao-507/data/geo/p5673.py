"""his own photograph of the street, January 2011 (IMG_5673, 35 mm equivalent): where he stood, and where in it things stand"""
import numpy as np; from scipy.optimize import least_squares
F=35/36*1600; g=-13.4
O={'pillar51':((28.12,g+1.8,23.66),(460,605)),'pillar51 base':((28.12,g,23.66),(460,776)),'post49 S':((29.76,g+2.2,20.72),(122,570)),'post49 base':((29.76,g,20.72),(122,808)),'pole51':((27.72,g+3.,24.5),(518,585)),'villa corner':((31.45,-3.5,24.35),(240,40)),'wall34 S end':((19.05,g+2.1,22.7),(1157,583)),'wall34 S base':((19.05,g+.1,22.7),(1157,790)),'gate34 pillar base':((19.42,g+.05,12.75),(1300,1105)),'tall N corner':((28.9,6.4,38.7),(765,-20))}
def cam(p): 
    a,b,r=np.radians(p[3:6]); f=np.array([np.sin(a)*np.cos(b),np.sin(b),-np.cos(a)*np.cos(b)]); s=np.array([np.cos(a),0,np.sin(a)]); u=np.cross(s,f); s,u=s*np.cos(r)+u*np.sin(r),u*np.cos(r)-s*np.sin(r); return np.array(p[:3]),s,u,f
def px(P,p,F=F): c,s,u,f=cam(p); v=np.array(P,float)-c; z=v@f; return np.array([800+F*(v@s)/z,600-F*(v@u)/z])
def ray(x,y,p,F=F): c,s,u,f=cam(p); d=f+s*(x-800)/F-u*(y-600)/F; return c,d
def res(p): return np.concatenate([(px(P,p)-np.array(q))/20 for P,q in O.values()])
r=least_squares(res,[21.0,g+1.55,11.0,170,0,0],loss='soft_l1'); P=r.x
if __name__=='__main__':
    print(np.round(P,2)); [print(n,np.round(px(w,P)-np.array(q),0)) for n,(w,q) in O.items()]
    def ground(x,y,h=g): c,d=ray(x,y,P); t=(h-c[1])/d[1]; return np.round((c+d*t)[[0,2]],2)
    for n,x,y in (('pole R base',1110,833),('kerb near',870,1050),('kerb mid',1000,850),('kerb far',1060,745),('dash1 a',0,1115),('dash1 b',265,1010),('dash2 a',565,880),('dash2 b',660,842),('dash3 a',765,792),('51 plinth',475,775),('shutter L base',622,728),('shutter R base',668,722),('E kerb far',820,700),('W next post',1120,740),('shadow edge',300,850)): print(n,ground(x,y))
    def atx(x,y,X): c,d=ray(x,y,P); t=(X-c[0])/d[0]; return np.round((c+d*t)[1:],2)
    print('villa upper loggia',atx(255,75,31.45),atx(360,150,31.45),atx(360,225,31.45),atx(253,190,31.45),'lower',atx(245,345,31.45),atx(360,360,31.45),'green room',atx(420,40,33.4),atx(530,120,33.4),'caged',atx(540,30,28.9),atx(660,105,28.9),atx(655,155,28.9),'tall L edge',atx(765,100,28.9),atx(790,250,28.9))
