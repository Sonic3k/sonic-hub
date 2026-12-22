"""two street pictures of April 2017 as a pair of eyes: places of things in metres (east, north of the first), from Google's own distance between them; to measure with only"""
import numpy as np
S=1305/1400; H=990*S; CX=1305/2; CY=H/2
def ray(x,y,h,p=0,fov=90):
    f=(H/2)/np.tan(np.radians(fov/2)); v=np.array([x-CX,-(y-CY),f]); p=np.radians(p); c,s=np.cos(p),np.sin(p); up=v[1]*c+v[2]*s; fw=-v[1]*s+v[2]*c; a=np.radians(h)+np.arctan2(v[0],fw); r=np.hypot(v[0],fw); return np.array([np.sin(a),np.cos(a),up/r])     # per metre on the ground
A=np.zeros(2); B=np.array([2.629,5.606])
def meet(a,b):
    M=np.stack([a[:2],-b[:2]],1); t=np.linalg.solve(M,B-A); P=A+a[:2]*t[0]; return P,t[0]*a[2],t[1]*b[2],t       # where, height over each camera, distances
def flat(P,north=28.):
    a=np.radians(north); e,n=P; return np.array([e*np.cos(a)-n*np.sin(a), -(e*np.sin(a)+n*np.cos(a))])       # x east, z south in the flat's own axes, about the first camera
if __name__=='__main__':
    T=[('N wing SE corner top',(833,133,341),(750,110,348,24,45)),('re-entrant corner top',(752,170,341),(583,187,348,24,45)),
       ('507 S edge top (roof awning)',(667,0,296),(387,97,296,22,60)),('507 S edge, 4th cage top',(672,82,296),(372,212,296,22,60)),
       ('pillar S1 mid top',(498,496,296),(566,487,251)),('pillar S2 mid top',(774,495,296),(697,498,251)),('lamp post mid',(834,480,296),(703,480,251)),('pole 1 mid',(906,480,296),(768,480,251)),('pole 2 mid',(1117,480,296),(925,480,251)),('cabinet left top',(1140,560,296),(1027,593,251)),('cabinet right top',(1217,560,296),(1160,603,251))]
    for n,a,b in T: P,ha,hb,t=meet(ray(*a),ray(*b)); print(f'{n:30s} E {P[0]:7.2f} N {P[1]:7.2f}  flat axes from A {np.round(flat(P),2)}  over cam {ha:6.2f} {hb:6.2f}  from A {t[0]:.1f} B {t[1]:.1f}')
