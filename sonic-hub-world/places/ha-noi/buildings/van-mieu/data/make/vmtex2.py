"""the second half of what the temple wears: carvings, lattices, letters. python3 vmtex2.py [name …]"""
import numpy as np, cv2, sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from vmtex import noise, hexc, save, normal, rng, OUT, bleed
WK='/home/claude/vm/fonts/wk.ttf'; T={}
def tex(f): T[f.__name__]=f; return f
def font(s): return ImageFont.truetype(WK,s)
def cut(name,a,rgb,bump=True,q=90,s=5):
    """a cut-out: a 0…1 what is there, rgb a colour or a picture"""
    h,w=a.shape; n=max(w,h); f=cv2.resize(noise(512,24,s,4),(w,h)); c=(np.ones((h,w,3),np.float32)*hexc(rgb) if isinstance(rgb,str) else rgb)*(.80+.34*f)[...,None]; e=cv2.GaussianBlur(a.astype(np.float32),(0,0),2.2); c=c*(.55+.45*np.clip(e*1.15,0,1))[...,None]; save(name,c,np.clip(a,0,1)*255,q)
@tex
def vm_rui():
    """a roof from below: rafters down the slope, pale tiles laid between them; .96 m"""
    n=512; y,x=np.mgrid[0:n,0:n].astype(np.float32)+.5; p=n/4; fx=(x/p)%1; raf=(fx<.34); f=noise(n,30,201,4); g=noise(n,6,202,3); wood=hexc('#4a2f22')*(.7+.5*cv2.resize(noise(512,60,203,3,ar=1),(n,n)))[...,None]; ty=(y/(n/5))%1; tile=hexc('#a98f7c')*(.62+.5*f)[...,None]; tile*=(1-.5*np.clip((ty-.88)*9,0,1))[...,None]; tile=tile*(1-.35*np.clip(g-.5,0,1)*2)[...,None]; c=np.where(raf[...,None],wood,tile); d=np.minimum(abs(fx-.34),np.minimum(fx,1-fx))*p; c*=np.where(raf,1,np.clip(.45+d/22,0,1))[...,None]; save('vm_rui',c); normal('vm_rui_n',raf*7.+(~raf)*(ty*2),.8)
HIEN='賢才國家之元氣元氣盛則國勢強以隆元氣餒則國勢弱以污是以聖帝明王莫不以育才取士培植元氣為先務也蓋士之關係於國家也如此其重故所以崇尚之者無所不至矣'
@tex
def vm_bia():
    """the face of a stele: a border of tendrils, the sun among clouds over it, close rows of letters; 1 by 1.5 (the whole face)"""
    w,h=640,960; im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); f=font(17); k=0
    for i,x in enumerate(range(w-78,60,-21)):
        for y in range(205,h-70,19): d.text((x,y),HIEN[k%len(HIEN)],255,font=f); k+=1
    big=font(44); s='大寶三年壬戌科進士題名記'[::-1]
    for i,ch in enumerate(s): d.text((60+i*44,140),ch,255,font=big)
    a=np.array(im,np.float32)/255; y,x=np.mgrid[0:h,0:w].astype(np.float32); b=np.zeros((h,w),np.uint8)
    for m in (18,52): cv2.rectangle(b,(m,m+100),(w-m,h-m),255,2,cv2.LINE_AA)
    for yy in range(140,h-30,36):
        for xx in (35,w-35): cv2.ellipse(b,(xx,yy),(13,13),0,20,300,255,2,cv2.LINE_AA)
    for xx in range(60,w-40,36): cv2.ellipse(b,(xx,h-35),(13,13),0,20,300,255,2,cv2.LINE_AA)
    cv2.circle(b,(w//2,66),30,255,3,cv2.LINE_AA)
    for s_ in (-1,1):
        for q in range(5): cv2.ellipse(b,(w//2+s_*(62+q*44),74+int(6*math.sin(q*2))),(24,18),0,0,330,255,2,cv2.LINE_AA)
    e=np.maximum(a*.8,b/255.); ff=cv2.resize(noise(512,40,211,4),(w,h)); g=cv2.resize(noise(512,5,212,4),(w,h)); c=hexc('#b3b0a7')*(.78+.32*ff)[...,None]; t=np.clip((y/h-.72)*3,0,1); c=c*(1-.30*t[...,None]*(.6+.8*g[...,None])); c=c*(1-.18*np.clip(g-.4,0,1)[...,None]*2); c*=(1-.36*e)[...,None]; save('vm_bia',c); normal('vm_bia_n',ff*2-e*4,.8)
def board(name,text,w,h,size,bg,fg,rim=None,vertical=False,s=1,inset=8,wear=.2,lines=None):
    k=2; im=Image.new('RGB',(w*k,h*k),bg); d=ImageDraw.Draw(im)
    if rim: d.rectangle([inset*k,inset*k,(w-inset)*k,(h-inset)*k],outline=rim,width=int(3*k))
    f=font(size*k); n=len(text)
    if vertical:
        st=(h-2*inset-size*.5)/n
        for i,ch in enumerate(text): b=d.textbbox((0,0),ch,font=f); d.text((w*k/2-(b[0]+b[2])/2,(inset+size*.25+st*(i+.5))*k-(b[1]+b[3])/2),ch,fill=fg,font=f,stroke_width=k//2,stroke_fill=fg)
    else:
        st=(w-2*inset-size*.3)/n
        for i,ch in enumerate(text): b=d.textbbox((0,0),ch,font=f); d.text(((inset+size*.15+st*(i+.5))*k-(b[0]+b[2])/2,h*k/2-(b[1]+b[3])/2),ch,fill=fg,font=f,stroke_width=k,stroke_fill=fg)
    a=np.array(im.resize((w,h),Image.LANCZOS),np.float32); nn=cv2.resize(noise(512,14,300+s,4),(w,h)); a*=(1-wear+2*wear*nn)[...,None]; save(name,a)
LIME,INK='#d9d5ca','#23211e'
# (texts of the gate and its pillars as they are widely quoted; which hand wrote them is not shown)
@tex
def vm_doi1(): board('vm_doi1','大國不易教不變俗且尊崇之亦信斯文原有用',72,1024,44,LIME,INK,'#8e8a80',True,1,5)
@tex
def vm_doi2(): board('vm_doi2','吾儒要通經要識時無拘固也尚思聖訓永相敦',72,1024,44,LIME,INK,'#8e8a80',True,2,5)
@tex
def vm_doi3(): board('vm_doi3','東西南北由斯道',128,896,92,'#bdb9ae',INK,'#7d796f',True,3,8)
@tex
def vm_doi4(): board('vm_doi4','公卿夫士出此途',128,896,92,'#bdb9ae',INK,'#7d796f',True,4,8)
@tex
def vm_kvdoi1(): board('vm_kvdoi1','奎星天朗人文闡',80,512,52,'#7c2219','#c99a3e',None,True,5,6)
@tex
def vm_kvdoi2(): board('vm_kvdoi2','璧水春深道脈長',80,512,52,'#7c2219','#c99a3e',None,True,6,6)
@tex
def vm_b_vmm(): board('vm_b_vmm','門廟文',512,170,120,'#cfcabd','#2c2925','#8a857a',False,7)
@tex
def vm_b_dtm(): board('vm_b_dtm','門中大',512,200,140,'#5e1d16','#d2a24a','#c08f3c',False,8,wear=.12)
@tex
def vm_b_kvc(): board('vm_b_kvc','閣文奎',384,160,112,'#7a2018','#d9ab4c','#c79743',False,9,wear=.12)
@tex
def vm_b_dthm(): board('vm_b_dthm','門成大',512,200,140,'#5e1d16','#d2a24a','#c08f3c',False,10,wear=.12)
@tex
def vm_b_vtsb(): board('vm_b_vtsb','表師世萬',768,240,168,'#3a120f','#e2b456','#d0a047',False,11,14,wear=.1)
@tex
def vm_b_dat(): board('vm_b_dat','才達',256,128,92,'#cfcabd','#2c2925','#8a857a',False,12)
@tex
def vm_b_thanh(): board('vm_b_thanh','德成',256,128,92,'#cfcabd','#2c2925','#8a857a',False,13)
@tex
def vm_b_hien(): board('vm_b_hien','氣元之家國才賢',768,180,96,'#3b1d14','#d6a94f','#b98d3c',False,14,12,wear=.1)
@tex
def vm_b_thtoc(): board('vm_b_thtoc','基肇學國',768,240,168,'#b78a36','#1d1610','#8a6424',False,15,14,wear=.1)
@tex
def vm_gdoi1(): board('vm_gdoi1','至誠至聖與天地參',128,1024,92,'#b8893a','#2a1712','#8f6526',True,16,8,wear=.12)
@tex
def vm_gdoi2(): board('vm_gdoi2','可法可傳為帝王師',128,1024,92,'#b8893a','#2a1712','#8f6526',True,17,8,wear=.12)
@tex
def vm_rdoi1(): board('vm_rdoi1','萬世師表德配天地',128,1024,92,'#7a1b14','#dcae4e','#c2923c',True,18,8,wear=.1)
@tex
def vm_rdoi2(): board('vm_rdoi2','千秋俎豆道冠古今',128,1024,92,'#7a1b14','#dcae4e','#c2923c',True,19,8,wear=.1)
# ── lattices ──
def fret(w,h,lw,fn):
    a=np.zeros((h*2,w*2),np.uint8); fn(lambda *p,t=lw,c=255: cv2.polylines(a,[np.array(p,float).reshape(-1,1,2).__mul__(2*16).astype(np.int32)],False,c,int(t*2),cv2.LINE_AA,4),a); return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)/255.
@tex
def vm_tho():
    """a leaf of the iron gate before the well: two round 'thọ' in a frame; 1 by 1.2"""
    w,h=384,460
    def f(L,a):
        L((8,8),(w-8,8),(w-8,h-8),(8,h-8),(8,8),t=9); L((8,300),(w-8,300),t=7); L((w/2,8),(w/2,20),t=6)
        for cx,cy,r in ((w/2,154,128),(w/4+4,380,68),(3*w/4-4,380,68)):
            cv2.circle(a,(int(cx*2),int(cy*2)),int(r*2),255,14,cv2.LINE_AA); q=r/128
            for y in(-76,-38,0,38,76): x=math.sqrt(max(0,1-(y/112)**2))*92; L((cx-x*q,cy+y*q),(cx+x*q,cy+y*q),t=8*max(q,.7))
            L((cx,cy-112*q),(cx,cy+112*q),t=8*max(q,.7))
            for s in(-1,1): L((cx+s*56*q,cy-76*q),(cx+s*56*q,cy-38*q),t=8*max(q,.7)); L((cx+s*56*q,cy+38*q),(cx+s*56*q,cy+76*q),t=8*max(q,.7)); L((cx+s*r,cy),(cx+s*92*q,cy),t=7*max(q,.7))
    cut('vm_tho',fret(w,h,8,f),'#5a2a22')
@tex
def vm_hoachanh():
    """the pierced panels of the well's parapet: three glazed green squares of four petals; .9 by .3"""
    w,h=384,128; a=np.ones((h,w),np.float32); y,x=np.mgrid[0:h,0:w].astype(np.float32)+.5; fx=(x%128-64)/64; fy=(y-64)/64; r=np.hypot(fx,fy); th=np.arctan2(fy,fx); hole=np.zeros_like(a)
    for k in range(4): cx,cy=.40*math.cos(k*math.pi/2+math.pi/4),.40*math.sin(k*math.pi/2+math.pi/4); q=np.hypot(fx-cx,fy-cy); hole=np.maximum(hole,np.clip((.25-q)*30,0,1))
    for k in range(4): cx,cy=.62*math.cos(k*math.pi/2),.62*math.sin(k*math.pi/2); q=np.hypot(fx-cx,fy-cy); hole=np.maximum(hole,np.clip((.16-q)*30,0,1))
    a=1-hole; cut('vm_hoachanh',a,'#8fa184')
@tex
def vm_trien():
    """the red-brown meander rail that kept people off the steles from 2016 on; 1.6 by .8"""
    w,h=768,384
    def f(L,a):
        L((0,14),(w,14),t=14); L((0,66),(w,66),t=9); L((0,h-24),(w,h-24),t=12); 
        for k in range(4): 
            o=k*192; L((o+8,0),(o+8,h),t=15)
            for s in(0,1): X=lambda x:o+16+88+(x-88 if s else 88-x) ; Y=lambda y:78+y*.84; L((X(6),Y(120)),(X(40),Y(120)),(X(40),Y(30)),(X(82),Y(30)),t=9); L((X(6),Y(200)),(X(64),Y(200)),(X(64),Y(80)),(X(88),Y(80)),t=9); L((X(24),Y(0)),(X(24),Y(70)),(X(6),Y(70)),t=9); L((X(40),Y(280)),(X(40),Y(240)),(X(88),Y(240)),t=9); L((X(20),Y(160)),(X(88),Y(160)),t=9)
    cut('vm_trien',fret(w,h,9,f),'#5b2b22')
@tex
def vm_votrien():
    """the pierced window of the gate's front: 'thọ' in squares; 1 by 1.5"""
    w,h=256,384
    def f(L,a):
        L((6,6),(w-6,6),(w-6,h-6),(6,h-6),(6,6),t=13)
        for cy in(74,h/2,h-74):
            for s in(-1,1): X=lambda x:w/2+s*x; L((X(0),cy-50),(X(0),cy+50),t=11); L((X(0),cy-50),(X(96),cy-50),(X(96),cy+50),(X(0),cy+50),t=11); L((X(0),cy-22),(X(66),cy-22),(X(66),cy+4),t=11); L((X(0),cy+24),(X(70),cy+24),t=11); L((X(30),cy-2),(X(30),cy+24),t=10); L((X(96),cy),(X(122),cy),t=10)
        for y in(12,h/3,2*h/3,h-12): L((w/2,y-14),(w/2,y+14),t=10)
    cut('vm_votrien',fret(w,h,11,f),'#cdc9be')
@tex
def vm_vothung():
    """the small square openings in the white walls: a fret of lime; .6 by .6"""
    n=256
    def f(L,a):
        L((8,8),(n-8,8),(n-8,n-8),(8,n-8),(8,8),t=18); c=n/2
        for k in range(4): 
            R=lambda x,y:(c+(x*[1,0,-1,0][k]-y*[0,1,0,-1][k]),c+(x*[0,1,0,-1][k]+y*[1,0,-1,0][k])); L(R(0,0),R(48,0),R(48,48),R(84,48),t=16); L(R(48,0),R(84,-20),R(118,-20),t=14); L(R(20,84),R(20,118),t=14)
    cut('vm_vothung',fret(n,n,16,f),'#9fb0ab')
@tex
def vm_lancan():
    """the pierced parapet over the gate and beside it: overlapping scales; 1.2 by .5"""
    w,h=384,160; a=np.zeros((h*2,w*2),np.uint8)
    for j in range(-1,5):
        for i in range(-1,9): cv2.ellipse(a,(int((i*48+(j%2)*24+24)*2),int((j*40+40)*2)),(46,46),0,180,360,255,17,cv2.LINE_AA)
    cv2.rectangle(a,(0,0),(w*2,18),255,-1); cv2.rectangle(a,(0,h*2-18),(w*2,h*2),255,-1); cut('vm_lancan',cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)/255.,'#c4c0b5')
@tex
def vm_rao():
    """the iron fence of the forecourt: upright bars with spear heads, two rails; 1.5 by 1.6"""
    w,h=480,512
    def f(L,a):
        for k in range(12): x=k*40+20; L((x,34),(x,h),t=8); cv2.fillPoly(a,[np.array([[x*2,8],[x*2-14,60],[x*2,84],[x*2+14,60]],np.int32)],255,cv2.LINE_AA)
        for y in(74,150,430): L((0,y),(w,y),t=10)
        for k in range(12): cv2.circle(a,(int((k*40+40)%w*2),224),22,255,7,cv2.LINE_AA)
    cut('vm_rao',fret(w,h,8,f),'#2f4038')
@tex
def vm_song():
    """a door leaf of the great hall: turned bars above, boards below; .75 by 2.4"""
    w,h=192,614; a=np.ones((h,w),np.float32); y,x=np.mgrid[0:h,0:w].astype(np.float32)+.5; k=(x-22)/((w-44)/7); fx=(k%1)-.5; r=.25+.10*np.cos(y/9.); win=(y>30)&(y<350)&(x>22)&(x<w-22); a=np.where(win&(abs(fx)>r),0,1.); c=np.ones((h,w,3),np.float32)*hexc('#5b1f17'); g=cv2.resize(noise(512,50,411,3),(w,h)); c*=(.75+.45*g)[...,None]
    for y0,y1 in((372,470),(486,590)): q=(y>y0)&(y<y1)&(x>26)&(x<w-26); e=np.minimum(np.minimum(y-y0,y1-y),np.minimum(x-26,w-26-x)); c*=np.where(q,np.clip(.6+e/16,.6,1.08),1)[...,None]
    c*=np.clip(.45+np.minimum(x,w-x)/7,0,1)[...,None]; cut('vm_song',a,c)
@tex
def vm_buc():
    """leaves of dark wood in the new halls: a pierced band on top, boards below, set in a sill; four leaves, 3 by 2.7"""
    w,h=768,691; y,x=np.mgrid[0:h,0:w].astype(np.float32)+.5; g=cv2.resize(noise(512,40,421,4),(w,h)); g2=cv2.resize(noise(512,64,422,3,ar=8),(w,h)); c=np.ones((h,w,3),np.float32)*hexc('#6b4530'); c*=(.62+.35*g+.35*g2)[...,None]; L=w/4; fx=(x%L); e=np.minimum(fx,L-fx); c*=np.clip(.35+e/6,0,1)[...,None]
    for y0,y1 in((22,100),(120,330),(350,430),(450,660)): q=(y>y0)&(y<y1)&(fx>20)&(fx<L-20); d=np.minimum(np.minimum(y-y0,y1-y),np.minimum(fx-20,L-20-fx)); c*=np.where(q,np.clip(.5+d/14,.5,1.1),1)[...,None]
    save('vm_buc',c); h_=np.clip(e/4,0,1)*2; normal('vm_buc_n',h_+g2*1.2,1.)
@tex
def vm_vang():
    """gilt carving on red: scrolls, clouds; .8 m"""
    n=512; r=rng(431); a=np.zeros((n,n),np.uint8)
    for k in range(90):
        x,y=r.integers(0,n,2); R=int(r.integers(14,34)); t=r.uniform(0,360)
        for ox in(-n,0,n):
            for oy in(-n,0,n): cv2.ellipse(a,(int(x+ox),int(y+oy)),(R,R),t,0,270,255,6,cv2.LINE_AA); cv2.ellipse(a,(int(x+ox),int(y+oy)),(R//2,R//2),t+90,0,300,255,5,cv2.LINE_AA)
    e=a/255.; f=noise(n,30,432,3); b=cv2.GaussianBlur(e.astype(np.float32),(0,0),2.4); c=hexc('#6b1510')*(.7+.4*f)[...,None]*(1-e[...,None])+hexc('#c89338')*(.62+.6*f)[...,None]*e[...,None]*(.6+.6*b)[...,None]; save('vm_vang',c); normal('vm_vang_n',b*7,1.)
def relief(name,draw,w,h,col,s,k=1.):
    a=np.zeros((h,w),np.uint8); draw(a); e=cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),2.2); f=cv2.resize(noise(512,26,s,4),(w,h)); g=cv2.resize(noise(512,5,s+1,4),(w,h)); H=e*9+f*1.6; gx=np.gradient(H,axis=1); gy=np.gradient(H,axis=0); c=hexc(col)*(.80+.24*f)[...,None]*np.clip(1+(-gx*.10+gy*.16),.55,1.3)[...,None]; q=np.clip(g-.5,0,1)*1.1; c=c*(1-q[...,None])+hexc('#5d5d55')*q[...,None]; save(name,c); normal(name+'_n',H,k)
def wyrm(a,pts,w0,w1,scale=True):
    P=np.array(pts,float); t=np.linspace(0,len(P)-1,160); i=np.clip(t.astype(int),0,len(P)-2); f=(t-i)[:,None]; g=lambda k:P[np.clip(i+k,0,len(P)-1)]; q=.5*(2*g(0)+(g(1)-g(-1))*f+(2*g(-1)-5*g(0)+4*g(1)-g(2))*f**2+(3*g(0)-g(-1)-3*g(1)+g(2))*f**3)
    for k in range(159): W=w0+(w1-w0)*k/159; cv2.line(a,tuple(q[k].astype(int)),tuple(q[k+1].astype(int)),int(150+90*(k//4%2)),max(2,int(W)),cv2.LINE_AA)
    return q
@tex
def vm_longho():
    """a carp or a dragon among waves and clouds, in stucco: the panels beside the great gate; 1.1 by 2"""
    def d(a):
        h,w=a.shape; r=rng(441); q=wyrm(a,[(150,60),(70,110),(120,190),(200,240),(110,320),(60,380),(150,430)],34,12); cv2.circle(a,(160,58),30,255,-1,cv2.LINE_AA); cv2.line(a,(150,40),(90,14),240,6,cv2.LINE_AA); cv2.line(a,(175,40),(215,20),240,6,cv2.LINE_AA)
        for k in range(16): x,y=int(r.integers(20,w-20)),int(r.integers(20,h-20)); cv2.ellipse(a,(x,y),(18,12),float(r.uniform(0,360)),0,290,200,5,cv2.LINE_AA)
        for k in range(7): cv2.ellipse(a,(k*44,h-20),(26,30),0,180,360,230,5,cv2.LINE_AA)
    relief('vm_longho',d,256,480,'#b3b0a6',443)
@tex
def vm_mayda():
    """clouds cut in the four piers of the pavilion; 1 by 3"""
    def d(a):
        h,w=a.shape; r=rng(451); wyrm(a,[(60,40),(130,120),(60,220),(130,320),(60,420),(120,520),(70,600)],20,8)
        for k in range(26): x,y=int(r.integers(14,w-14)),int(r.integers(14,h-14)); cv2.ellipse(a,(x,y),(16,11),float(r.uniform(0,360)),0,300,190,4,cv2.LINE_AA); cv2.line(a,(x,y+10),(x+int(r.integers(-30,30)),y+34),150,3,cv2.LINE_AA)
    relief('vm_mayda',d,200,640,'#c9c6bd',453)
@tex
def vm_tuong():
    """the front of the forecourt pillars' heads: a panel with a flower; .8"""
    def d(a):
        n=a.shape[0]; cv2.rectangle(a,(16,16),(n-16,n-16),220,8,cv2.LINE_AA)
        for k in range(8): t=k*math.pi/4; cv2.ellipse(a,(int(n/2+math.cos(t)*46),int(n/2+math.sin(t)*46)),(30,15),math.degrees(t),0,360,230,-1 if k%2 else 5,cv2.LINE_AA)
        cv2.circle(a,(n//2,n//2),20,255,-1,cv2.LINE_AA)
    relief('vm_tuong',d,256,256,'#aeaba0',461)
@tex
def vm_co1():
    """the five-coloured festival flag; 1 by 1"""
    n=384; im=np.zeros((n,n,3),np.uint8); cols=['#2b3f8f','#d9b62e','#2f7a45','#e6e2d6','#b9231c']; r0=n//2
    for k,c in enumerate(cols): m=int(k*n*.088); cv2.rectangle(im,(m,m),(n-m,n-m),tuple(float(v) for v in hexc(c)),-1)
    f=noise(n if n==512 else 512,10,471,3); save('vm_co1',im.astype(np.float32)*(.86+.24*cv2.resize(f,(n,n)))[...,None])
@tex
def vm_la():
    """a spray of leaves: long ones round a tip (frangipani, small trees in pots); 1 by 1"""
    n=384; r=rng(481); im=np.zeros((n,n,3),np.uint8); im[:]=(70,96,44); a=np.zeros((n,n),np.uint8)
    for k in range(34):
        t=r.uniform(0,2*math.pi); c=(n/2+math.cos(t)*r.uniform(10,70),n/2+math.sin(t)*r.uniform(10,70)); L=r.uniform(70,118); w=r.uniform(15,23); d=t+r.normal(0,.35); q=[]
        for s in np.linspace(0,1,9): W=w*math.sin(math.pi*min(1,s*.92+.06))**.8; q.append((c[0]+math.cos(d)*L*s-math.sin(d)*W,c[1]+math.sin(d)*L*s+math.cos(d)*W))
        for s in np.linspace(1,0,9): W=w*math.sin(math.pi*min(1,s*.92+.06))**.8; q.append((c[0]+math.cos(d)*L*s+math.sin(d)*W,c[1]+math.sin(d)*L*s-math.cos(d)*W))
        p=(np.array(q)*8).astype(np.int32); col=hexc(r.choice(['#5c7f36','#6d9140','#4b6e30','#82a24c']))*r.uniform(.8,1.15); cv2.fillPoly(im,[p],tuple(float(v) for v in np.clip(col,0,255)),cv2.LINE_AA,3); cv2.fillPoly(a,[p],255,cv2.LINE_AA,3); e=(c[0]+math.cos(d)*L,c[1]+math.sin(d)*L); cv2.line(im,(int(c[0]),int(c[1])),(int(e[0]),int(e[1])),tuple(float(v) for v in np.clip(col*1.25,0,255)),2,cv2.LINE_AA)
    save('vm_la',bleed(im,a),a)
@tex
def vm_lathong():
    """a branch of a Norfolk pine from above: a rib with combs of needles; 1 long by .5"""
    w,h=512,256; r=rng(491); im=np.zeros((h,w,3),np.uint8); im[:]=(52,80,46); a=np.zeros((h,w),np.uint8); cv2.line(im,(0,h//2),(w-20,h//2),(90.,74.,54.),6,cv2.LINE_AA); cv2.line(a,(0,h//2),(w-20,h//2),255,6,cv2.LINE_AA)
    for k in range(46):
        x=8+k*10.6; L=(h*.46)*(1-(x/w)**2.2)*r.uniform(.8,1)+6
        for s in(-1,1):
            e=(x+L*.55,h/2+s*L*.92); col=tuple(float(v) for v in np.clip(hexc(r.choice(['#4f7a44','#3f6a3a','#5f8a50']))*r.uniform(.8,1.15),0,255)); cv2.line(im,(int(x),h//2),(int(e[0]),int(e[1])),col,8,cv2.LINE_AA); cv2.line(a,(int(x),h//2),(int(e[0]),int(e[1])),255,8,cv2.LINE_AA)
    save('vm_lathong',bleed(im,a),a)
@tex
def vm_bien1(): board('vm_bien1','NỘI DUNG TRƯNG BÀY',512,320,30,'#33383b','#d9d5c8','#6d6f6c',False,31,16,wear=.15)
@tex
def vm_loira():
    """the dark posts that point the way (2017 on)"""
    im=Image.new('RGB',(160,512),'#2f3437'); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28); d.text((18,40),'LỐI RA',fill='#eef0ee',font=f); d.text((18,80),'Exit',fill='#c9ccca',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)); d.line([(30,140),(120,140)],fill='#eef0ee',width=6); d.line([(96,118),(122,140),(96,162)],fill='#eef0ee',width=6); save('vm_loira',np.array(im,np.float32))
@tex
def vm_chu():
    """red papers with one great letter each, as the ông đồ hang them at New Year: eight sheets, 4 by 2"""
    im=Image.new('RGB',(768,512),'#a81c16'); d=ImageDraw.Draw(im); f=font(150)
    for k,ch in enumerate('福祿壽心德智忍學'): x,y=(k%4)*192,(k//4)*256; d.rectangle([x+6,y+6,x+186,y+250],fill=('#b3201a' if k%3 else '#c9a24a')); d.rectangle([x+14,y+14,x+178,y+242],outline='#d9b04c',width=3); b=d.textbbox((0,0),ch,font=f); d.text((x+96-(b[0]+b[2])/2,y+118-(b[1]+b[3])/2),ch,fill='#17110e',font=f,stroke_width=3,stroke_fill='#17110e')
    save('vm_chu',np.array(im,np.float32))
@tex
def vm_nam2013():
    """the arch of leaves at the well, New Year 2013"""
    w,h=768,420; im=np.zeros((h,w,3),np.float32); im[:]=hexc('#35522c'); g=cv2.resize(noise(512,60,501,3),(w,h)); im*=(.6+.8*g)[...,None]; a=np.zeros((h,w),np.uint8); cv2.ellipse(a,(w//2,h),(330,400),0,180,360,255,-1,cv2.LINE_AA); cv2.ellipse(a,(w//2,h),(190,235),0,180,360,0,-1,cv2.LINE_AA)
    for s in(-1,1): cv2.ellipse(a,(w//2+s*318,h),(64,150),0,180,360,255,-1,cv2.LINE_AA)
    P=Image.fromarray(np.zeros((h,w),np.uint8)); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',78)
    for k,ch in enumerate('NĂM2013'):
        t=math.radians(155-(k*18.5+(9 if k>2 else 0))); x,y=w/2+math.cos(t)*262,h-math.sin(t)*322; q=Image.new('L',(120,120),0); ImageDraw.Draw(q).text((60,60),ch,fill=255,font=f,anchor='mm'); q=q.rotate(math.degrees(t)-90,resample=Image.BICUBIC); P.paste(255,(int(x-60),int(y-60)),q)
    m=np.array(P,np.float32)[...,None]/255; im=im*(1-m)+hexc('#d2362c')*(.7+.6*g[...,None])*m; save('vm_nam2013',im,a)
@tex
def vm_hoaphang(): 
    """a slope of flowers seen from before it: chrysanthemums, close"""
    n=512; r=rng(511); im=np.zeros((n,n,3),np.uint8); im[:]=(74,96,42)
    for _ in range(1500): x,y=r.integers(0,n,2); q=int(r.integers(8,14)); c=np.array([238,236,230])*r.uniform(.72,1.04); cv2.circle(im,(int(x),int(y)),q,tuple(float(v) for v in np.minimum(c,255)),-1,cv2.LINE_AA); cv2.circle(im,(int(x),int(y)),q//3,(180.,175.,150.),-1,cv2.LINE_AA)
    save('vm_hoaphang',im); normal('vm_hoaphang_n',cv2.GaussianBlur(im.mean(-1).astype(np.float32),(0,0),2)/22,1.)
if __name__=='__main__':
    for k in (sys.argv[1:] or T): T[k]()
