"""python3 vmtex.py [name …] : what the temple wears, all of it drawn here (no photograph goes in): tex/<name>.webp, <name>_n.webp the bumps"""
import numpy as np, cv2, sys, os
from PIL import Image, ImageDraw, ImageFont
from hat import hat, HAT
OUT='tex/'; WK='/home/claude/vm/fonts/wk.ttf'
def rng(s): return np.random.default_rng(s)
def noise(n,cells,s,oct=4,gain=.5,ar=1):
    """smooth noise that joins at its edges, 0…1: cells across the picture; ar: stretched upright so many times"""
    r=rng(s); o=np.zeros((n,n),np.float32); a=1.; t=0
    for k in range(oct):
        c=int(cells*2**k); d=max(1,int(round(c/ar)))
        if c>n: break
        g=r.random((d,c)).astype(np.float32); g=np.pad(g,2,mode='wrap'); big=cv2.resize(g,None,fx=n/c,fy=n/d,interpolation=cv2.INTER_CUBIC); fx,fy=int(round(2*n/c)),int(round(2*n/d)); q=big[fy:fy+n,fx:fx+n]
        if q.shape!=(n,n): q=cv2.resize(q,(n,n))
        o+=a*q; t+=a; a*=gain
    o/=t; return np.clip((o-o.min())/(o.max()-o.min()+1e-9),0,1)
def hexc(h): return np.array([int(h.lstrip('#')[i:i+2],16) for i in (0,2,4)],np.float32)
def save(name,rgb,a=None,q=90):
    if name in HAT and a is None: k=dict(HAT[name]); q=k.pop('q'); rgb=hat(rgb,**k)
    rgb=np.clip(rgb,0,255).astype(np.uint8); im=Image.fromarray(rgb if a is None else np.dstack([rgb,np.clip(a,0,255).astype(np.uint8)])); im.save(f'{OUT}{name}.webp',quality=q,method=6); print(name,im.size,os.path.getsize(f'{OUT}{name}.webp')//1000,'kB')
def normal(name,h,k=1.,q=88):
    """h: height in texels"""
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); save(name,(n*.5+.5)*255,q=q)
def blocks(n,rows,cols,joint,shift=.5,s=1,wob=0.,vary=0.):
    """courses of blocks: (which block each point is of, how far in from its joint 0…1, row, col); joint in texels"""
    r=rng(s); y,x=np.mgrid[0:n,0:n].astype(np.float32)+.5
    if wob: x=x+(noise(n,14,s+7)-.5)*wob*2; y=y+(noise(n,14,s+8)-.5)*wob*2
    H=n/rows; j=np.floor(y/H).astype(int)%rows; fy=(y/H)%1; off=(np.arange(rows)*shift)%1; W=n/cols; u=(x/W+off[j])
    if vary:
        e=np.concatenate([np.zeros((rows,1)),np.cumsum(r.uniform(1-vary,1+vary,(rows,cols)),1)],1); e=e/e[:,-1:]*cols; k=np.zeros((n,n),int); fx=np.zeros((n,n),np.float32); wd=np.ones((n,n),np.float32); q=u%cols
        for c in range(cols): m=(q>=e[j,c])&(q<e[j,c+1]); k[m]=c; w=(e[j,c+1]-e[j,c]); fx[m]=((q-e[j,c])/w)[m]; wd[m]=w[m]
        dx=np.minimum(fx,1-fx)*wd*W
    else: k=np.floor(u).astype(int)%cols; fx=u%1; dx=np.minimum(fx,1-fx)*W
    dy=np.minimum(fy,1-fy)*H; d=np.minimum(dx,dy); e=d+(noise(n,n//7,s+77,2)-.5)*min(joint,7)*.62-np.clip((noise(n,n//18,s+78,3)-.70)*4,0,1)*6; return j*cols+k,np.clip((e-joint/2)/1.5,0,1),d,j,k      # (edges knocked off here and there)
def pick(ids,cols,wts,s,jit=8):
    r=rng(s); m=ids.max()+1; C=np.stack([hexc(c) for c in cols]); w=np.array(wts,float); w/=w.sum(); c=C[r.choice(len(cols),m,p=w)]+r.normal(0,jit,(m,1))+r.normal(0,jit*.35,(m,3)); return c[ids]
T={}
def tex(f): T[f.__name__]=f; return f
# ── floors ──
def floor(name,n,rows,cols,joint,cols_,w,s,jc,dirt,wob=1.2,shift=.5,ed=.9):
    ids,m,d,_,_=blocks(n,rows,cols,joint,shift,s,wob); c=pick(ids,cols_,w,s,7); f=noise(n,24,s+1,4); g=noise(n,5,s+2,4); c*=(.84+.30*f)[...,None]; e=np.clip(1-d/(n/rows*.16),0,1)*noise(n,40,s+3,3); c*=(1-.30*ed*e)[...,None]
    j=hexc(jc)*(.75+.5*noise(n,60,s+4,3))[...,None]; o=j+(c-j)*m[...,None]; k=hexc(dirt); a=np.clip((g-.52)*2.4,0,1)*.55; o=o*(1-a[...,None])+k*a[...,None]*(.7+.5*f)[...,None]; save(name,o); normal(name+'_n',m*2.2+f*.9-np.clip(noise(n,18,s+5)-.72,0,1)*5,1.)
@tex
def vm_gach(): floor('vm_gach',1024,8,8,7,['#ad6e57','#a06450','#b47c64','#96685a','#aa8a78','#85716a','#8f8074','#a0705f'],[5,5,4,4,3,2.6,2.6,3],11,'#8b8377','#6f685e')            # 2.4 m: red Bát Tràng squares of 30 cm
@tex
def vm_san(): floor('vm_san',1024,8,8,6,['#a3917a','#998671','#ab9a83','#8f7f6d','#a88a72','#9a7c67','#877b6c'],[5,5,4,3,2,1.5,2],23,'#7d7568','#6a6458')                               # the worn floor of the fourth court
@tex
def vm_dalat(): floor('vm_dalat',512,4,3,5,['#8f9088','#9a9a91','#84857e','#a1a097'],[1,1,1,1],37,'#6c6c64','#5f6056',wob=.8,ed=.6)                                                   # flags of stone, 60 × 45 cm in 1.8 m
# ── walls ──
@tex
def vm_vo():
    """the old wall: big burnt bricks 26 by 11 cm in pale mortar, weathered brown, orange, soot; 2.1 m"""
    n=1024; ids,m,d,_,_=blocks(n,18,8,8,.5,41,3.0,.22); c=pick(ids,['#a0654a','#8a5a48','#b57550','#6f5a4e','#5e544c','#94705a','#7c6a5e','#c08558','#4f4a45'],[4,4,3,3,2.4,3,3,2,1.2],41,10); f=noise(n,26,42,5); g=noise(n,4,43,4); c*=(.70+.55*f)[...,None]; j=hexc('#a29a8a')*(.62+.6*noise(n,50,44,3))[...,None]; o=j+(c-j)*m[...,None]; a=np.clip((g-.45)*2,0,1)*.50; o=o*(1-a[...,None])+hexc('#4c4a40')*(a*(.7+.6*f))[...,None]; w=np.clip(noise(n,9,45,4)-.62,0,1)*1.6; o=o*(1-w[...,None])+hexc('#b9b3a4')*w[...,None]; save('vm_vo',o); normal('vm_vo_n',m*3.2+f*2.6,1.1)
@tex
def vm_moi():
    """the new halls' brick: long, 27 by 5 cm, thick pale joints; 1.56 m"""
    n=1024; ids,m,d,_,_=blocks(n,20,5,13,.5,51,1.2,.05); c=pick(ids,['#b5684c','#a95f47','#c17a58','#b98062','#9f6350','#c08a6c'],[5,4,4,2,3,1.5],51,7); f=noise(n,30,52,4); c*=(.82+.34*f)[...,None]; j=hexc('#b3a796')*(.8+.35*noise(n,60,53,3))[...,None]; o=j+(c-j)*m[...,None]; a=np.clip(noise(n,4,54,4)-.6,0,1)*.6; o=o*(1-a[...,None])+hexc('#7f7468')*a[...,None]; save('vm_moi',o); normal('vm_moi_n',m*2.6+f*1.2,1.)
@tex
def vm_voi():
    """old lime plaster: off-white gone grey, rain's black runs, patches fallen; 3 m"""
    n=1024; f=noise(n,20,61,5); g=noise(n,4,62,5); v=noise(n,26,63,4,ar=9); c=hexc('#d9d6cc')*np.ones((n,n,3),np.float32); c*=(.92+.15*f)[...,None]; a=np.clip((g*.55+v*.6-.60)*2.1,0,1)*.46; c=c*(1-a[...,None])+hexc('#6f6e66')*a[...,None]; b=np.clip((noise(n,7,64,5)-.66)*7,0,1)*.55; c=c*(1-b[...,None])+hexc('#a59c8b')*b[...,None]; k=np.clip((v-.74)*6,0,1)*np.clip((g-.35)*2,0,1)*.6; c=c*(1-k[...,None])+hexc('#3f3f3a')*k[...,None]; save('vm_voi',c); normal('vm_voi_n',f*2.2-b*2.4,1.)
@tex
def vm_trang():
    """limewash of some years: near white, a little grey below and under the coping; 3 m across, 1.8 high"""
    n=1024; y=(np.arange(n)[:,None]+.5)/n*np.ones((1,n)); f=noise(n,18,65,5); v=noise(n,22,66,4,ar=7); g=noise(n,4,67,4); c=hexc('#e6e4dc')*np.ones((n,n,3),np.float32); c*=(.94+.09*f)[...,None]; lo=np.clip((y-.72)*3.2,0,1)*(.35+.9*g); hi=np.clip((.16-y)*6,0,1)*(.2+1.1*v); a=np.clip(lo*.42+hi*.5+np.clip((v-.7)*3,0,1)*.22,0,.62); c=c*(1-a[...,None])+hexc('#77766c')*a[...,None]; save('vm_trang',c); normal('vm_trang_n',f*1.6,1.)
@tex
def vm_da():
    """grey stone, tooled; 1.2 m"""
    n=512; f=noise(n,60,71,3); g=noise(n,6,72,4); c=hexc('#a5a59b')*(.82+.24*f+.12*g)[...,None]; a=np.clip((noise(n,5,73,4)-.55)*2,0,1)*.45; c=c*(1-a[...,None])+hexc('#6d6f62')*a[...,None]; save('vm_da',c); normal('vm_da_n',f*3.,1.)
# ── roofs ──
def scales(name,n,rows,cols,cs,w,s,lich,tip=.55):
    """tiles with a rounded, lifted tip laid over one another like scales, seen from straight above their slope"""
    y,x=np.mgrid[0:n,0:n].astype(np.float32)+.5; H,W=n/rows,n/cols; h=np.full((n,n),-1e9,np.float32); ids=np.zeros((n,n),int); r=rng(s); jx=r.normal(0,.035,(rows,cols)); jy=r.normal(0,.05,(rows,cols)); up=r.uniform(.75,1.25,(rows,cols))
    for k in range(rows+2):                                            # (each course lies over the one below it: v runs down the slope)
        j=k%rows; Y=y-(k-1)*H; u=(x/W+(j%2)*.5)%cols; c=np.floor(u).astype(int)%cols; fx=u-np.floor(u)-.5+jx[j,c]; L=1.0+tip*(1-np.minimum(1,(abs(fx)*2)**2.1))*.62+jy[j,c]; v=Y/H; on=(v>=-.4)&(v<L)&(abs(fx)<.478); z=np.where(on,(v/2.2)*3.2*up[j,c]+np.clip(1-abs(fx)*2,0,1)**.5*.7+(k*0),-1e9); top=np.where(on,z+v*0+0.,-1e9); m=on&(v>L-1.12-.0); hh=np.where(on,(v)*2.6*up[j,c]+np.clip(1-(abs(fx)*2)**4,0,1)*.6,-1e9); q=on&(hh>-1e8); better=q&((v>0)|(h<-1e8)); h=np.where(better,hh+0*top,h); ids=np.where(better,(j*cols+c),ids)
    h=np.where(h<-1e8,0,h); c=pick(ids,cs,w,s,9); f=noise(n,34,s+1,4); c*=(.78+.42*f)[...,None]; edge=np.clip(cv2.GaussianBlur(h,(0,0),1.6)-h,0,3)/3; c*=(1-.75*np.clip(edge*2.2,0,1))[...,None]; a=np.clip((noise(n,7,s+2,4)-.5)*2.2,0,1)*lich; c=c*(1-a[...,None])+hexc('#4a453a')*(a*(.6+.8*f))[...,None]; save(name,c); normal(name+'_n',h*1.5+f*.8,1.)
@tex
def vm_ngoi(): scales('vm_ngoi',1024,14,8,['#a9583a','#9c5038','#b86a45','#8f4c38','#a4644a','#7d4a3a'],[5,5,3,3,3,1.5],81,.38)                    # 1.28 m across, 1.26 m down the slope: the shoe-tip tile
@tex
def vm_ngoiold(): scales('vm_ngoiold',1024,14,8,['#7d5442','#6f4c3e','#8c5f48','#5f463c','#574a42','#94694e'],[5,5,3,4,3,1.4],83,.85)
@tex
def vm_ngoiong():
    """the tube tiles of the pavilion: ridges 14 cm apart, courses of 20 cm; 1.12 by 1.2 m"""
    n=512; y,x=np.mgrid[0:n,0:n].astype(np.float32)+.5; W=n/8; H=n/6; fx=(x/W)%1-.5; r=np.sqrt(np.clip(1-(fx/.30)**2,0,1)); tube=abs(fx)<.30; fy=(y/H+.0)%1; gy=(y/H+.5)%1; h=np.where(tube,r*11+fy*2.2,gy*3.4+abs(fx)*6-3); ids=(np.floor(x/W).astype(int)%8)*2+np.where(tube,0,1)+16*(np.floor(y/H).astype(int)%6); c=pick(ids,['#7f7468','#8d8272','#6d655b','#978a76','#5f5a52'],[4,3,4,2,3],91,8); f=noise(n,30,92,4); c*=(.72+.5*f)[...,None]; c*=np.where(tube,.72+.40*r,.52)[...,None]; c*=(1-.4*np.clip((np.where(tube,fy,gy)-.9)*10,0,1))[...,None]; a=np.clip(noise(n,6,93,4)-.5,0,1)*1.1; c=c*(1-a[...,None])+hexc('#454538')*a[...,None]; save('vm_ngoiong',c); normal('vm_ngoiong_n',h,1.)
# ── wood, paint ──
@tex
def vm_go():
    """dark ironwood, its grain along u; 1.6 by .8 m"""
    n=512; y,x=np.mgrid[0:n,0:n].astype(np.float32); g=noise(n,30,101,4,ar=1/14.) if False else cv2.resize(noise(n,64,101,4),(n,n)); s=rng(102).random((n,12)).astype(np.float32); s=np.tile(cv2.resize(np.pad(s,((0,0),(2,2)),mode='wrap'),(int(n*16/12),n),interpolation=cv2.INTER_CUBIC)[:,int(n*2/12):int(n*2/12)+n],(1,1)); s=cv2.GaussianBlur(s,(0,0),.7); c=hexc('#5d3c2a')*(.62+.55*s+.22*g)[...,None]; k=np.clip((s-.80)*6,0,1); c*=(1-.35*k)[...,None]; save('vm_go',c); normal('vm_go_n',s*1.6,1.)
# ── ground ──
@tex
def vm_co():
    """a lawn trodden here and there; 3 m"""
    n=1024; r=rng(111); f=noise(n,90,112,3); g=noise(n,5,113,4); m=noise(n,16,114,4); c=hexc('#5f7434')*np.ones((n,n,3),np.float32); c*=(.55+.85*f)[...,None]; c=c+(hexc('#8a8a45')-c)*(np.clip(g-.45,0,1)*.9)[...,None]*.8; b=np.clip((m*.6+g*.5-.72)*4,0,1)*.55; c=c*(1-b[...,None])+hexc('#84705a')*(b*(.7+.5*f))[...,None]
    im=np.clip(c,0,255).astype(np.uint8).copy()
    for _ in range(9000): x,y=r.integers(0,n,2); a=r.uniform(-.7,.7); l=r.uniform(5,12); t=r.uniform(.6,1.35); col=tuple(float(v) for v in np.clip(hexc('#74893c')*t+r.normal(0,8,3),0,255)); cv2.line(im,(int(x),int(y)),(int(x+np.sin(a)*l),int(y-np.cos(a)*l)),col,1,cv2.LINE_AA)
    save('vm_co',im); normal('vm_co_n',f*4,.8)
@tex
def vm_dat():
    """bare earth with grit and dead leaves; 3 m"""
    n=512; r=rng(121); f=noise(n,60,122,4); g=noise(n,5,123,4); c=hexc('#8f7a62')*(.72+.42*f+.16*g)[...,None]; im=np.clip(c,0,255).astype(np.uint8).copy()
    for _ in range(420): x,y=r.integers(0,n,2); a=r.uniform(0,180); col=tuple(float(v) for v in hexc(r.choice(['#a08a4a','#7a5a36','#94703c','#6d6244']))*r.uniform(.8,1.2)); cv2.ellipse(im,(int(x),int(y)),(int(r.integers(3,6)),2),a,0,360,col,-1,cv2.LINE_AA)
    save('vm_dat',im); normal('vm_dat_n',f*3,.8)
@tex
def vm_nhua():
    n=512; f=noise(n,120,131,2); g=noise(n,4,132,4); c=hexc('#77756f')*(.75+.30*f+.18*g)[...,None]; save('vm_nhua',c); normal('vm_nhua_n',f*2,.7)
# ── leaves and flowers (cut out) ──
def blades(n,w,h,count,s,cols,bend=.5,wid=(2,4)):
    r=rng(s); im=np.zeros((h,w,3),np.uint8); im[:]=hexc(cols[0]).astype(np.uint8); al=np.zeros((h,w),np.uint8)
    for k in range(count):
        x0=r.uniform(-.02,1.02)*w; L=r.uniform(.55,.98)*h; b=r.normal(0,bend)*h; t=np.linspace(0,1,9); X=x0+b*t**2.2; Y=h-L*np.sin(t*np.pi/2*r.uniform(.8,1.)); q=np.stack([X,Y],1).astype(np.float32); c=hexc(cols[r.integers(len(cols))])*r.uniform(.72,1.25); W=r.uniform(*wid)
        for i in range(8): ww=max(1,int(round(W*(1-(t[i])**2*.8)))); p,q2=tuple(int(v) for v in q[i]),tuple(int(v) for v in q[i+1]); cv2.line(im,p,q2,tuple(float(v) for v in np.clip(c*(.62+.5*t[i]),0,255)),ww,cv2.LINE_AA); cv2.line(al,p,q2,255,ww,cv2.LINE_AA)
    return im,al
def bleed(im,al):
    """the colour of what is cut out runs on into what is not, so that no dark rim shows"""
    m=(al>100).astype(np.float32); c=im.astype(np.float32)*m[...,None]
    for s in (2,6,20): g=cv2.GaussianBlur(c,(0,0),s); w=cv2.GaussianBlur(m,(0,0),s); f=g/np.maximum(w,1e-4)[...,None]; k=(m<.5)&(w>.004); c[k]=f[k]*1.; m[k]=1.
    c[m<.5]=im.reshape(-1,3).mean(0); return c
@tex
def vm_toc():
    """the dark grass along the paths (tóc tiên): 1 m by .25"""
    im,al=blades(0,1024,256,520,141,['#3c5a3c','#47683f','#2f4a34','#5a7a48'],.30,(3,6)); save('vm_toc',bleed(im,al),al)
@tex
def vm_labui():
    """a bush of long leaves (riềng, lan ý) from the side, 1.2 m by .8"""
    im,al=blades(0,768,512,70,151,['#4f7c33','#5f8f3a','#3f6a30','#78a048'],.35,(14,30)); save('vm_labui',bleed(im,al),al)
@tex
def vm_hoa():
    """a bed of low flowers from the side: 1 m by .33: leaves below, heads above, white where the bed's own colour goes"""
    r=rng(161); w,h=768,256; im=np.zeros((h,w,3),np.uint8); al=np.zeros((h,w),np.uint8)
    for _ in range(900): x=r.integers(0,w); y=int(h-r.uniform(0,.62)*h); c=hexc(r.choice(['#3f6a2f','#4f7d38','#34592c','#5d8a40']))*r.uniform(.75,1.15); cv2.ellipse(im,(int(x),y),(int(r.integers(9,18)),int(r.integers(5,9))),float(r.uniform(0,180)),0,360,tuple(float(v) for v in np.clip(c,0,255)),-1,cv2.LINE_AA); cv2.ellipse(al,(int(x),y),(int(13),6),0.,0,360,255,-1,cv2.LINE_AA)
    for _ in range(130): x=r.integers(0,w); y=int(h-r.uniform(.42,.90)*h); q=int(r.integers(11,17)); c=tuple(float(v) for v in np.array([235,235,235])*r.uniform(.82,1.05)); cv2.circle(im,(int(x),y),q,tuple(min(255.,v) for v in c),-1,cv2.LINE_AA); cv2.circle(al,(int(x),y),q,255,-1,cv2.LINE_AA); cv2.circle(im,(int(x),y),q//3,(170.,170.,150.),-1,cv2.LINE_AA)
    save('vm_hoa',bleed(im,al),al)
@tex
def vm_sung():
    """a raft of water-lily leaves from above, 2 m"""
    r=rng(171); n=512; im=np.zeros((n,n,3),np.uint8); im[:]=(70,96,58); al=np.zeros((n,n),np.uint8)
    for _ in range(80):
        a=r.uniform(0,2*np.pi); q=r.uniform(0,1)**.6*.40*n; x,y=int(n/2+np.cos(a)*q),int(n/2+np.sin(a)*q); R=int(r.integers(20,40)); t=r.uniform(0,360); c=hexc(r.choice(['#5f8a44','#6d9a4c','#4f7a40','#86a558','#7a6a48'],p=[.3,.28,.24,.12,.06]))*r.uniform(.85,1.12); cv2.ellipse(im,(x,y),(R+2,R+2),t,14,346,(48.,66.,40.),-1,cv2.LINE_AA); cv2.ellipse(im,(x,y),(R,R),t,14,346,tuple(float(v) for v in np.clip(c,0,255)),-1,cv2.LINE_AA); cv2.ellipse(al,(x,y),(R+1,R+1),t,14,346,255,-1,cv2.LINE_AA)
        for k in range(7): b=np.radians(t+40+k*46); cv2.line(im,(x,y),(int(x+np.cos(b)*R*.85),int(y+np.sin(b)*R*.85)),tuple(float(v) for v in np.clip(c*1.13,0,255)),1,cv2.LINE_AA)
    save('vm_sung',bleed(im,al),al)
if __name__=='__main__':
    for k in (sys.argv[1:] or T): T[k]()
