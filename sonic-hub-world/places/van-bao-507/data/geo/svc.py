"""more street pictures of April 2017, taken at 1040x992: where a pixel's ray meets the ground, or stands over a spot. Cameras in the flat's axes"""
import numpy as np
R=lambda v,n=2: round(float(v),n)
F=496.; CAM={'A':(24.2,6.66),'B':(23.9,.51),'C':(24.6,19.37),'D':(23.67,-10.52)}; TURN={'A':.62,'B':.09,'C':-.6,'D':.5}; CY=-10.67; G=-13.4
def d(px,py,h,p=0):
    v=np.array([px-520,-(py-496),F]); p=np.radians(p); c,s=np.cos(p),np.sin(p); up=v[1]*c+v[2]*s; fw=-v[1]*s+v[2]*c; a=np.radians(h-28)+np.arctan2(v[0],fw); r=np.hypot(v[0],fw); return np.array([np.sin(a)*r,up,-np.cos(a)*r])
def ground(cam,px,py,h,p=0,y=G): q=d(px,py,h+TURN[cam],p); t=(y-CY)/q[1]; x,z=CAM[cam]; return R(x+q[0]*t,2),R(z+q[2]*t,2)
def onx(cam,px,py,h,p,X): q=d(px,py,h+TURN[cam],p); x,z=CAM[cam]; t=(X-x)/q[0]; return R(z+q[2]*t,2),R(CY+q[1]*t,2)      # (z, y) on a wall at x = X
def onz(cam,px,py,h,p,Z): q=d(px,py,h+TURN[cam],p); x,z=CAM[cam]; t=(Z-z)/q[2]; return R(x+q[0]*t,2),R(CY+q[1]*t,2)
