# cloths, papers and screens of the bedrooms, drawn after the frames they were seen in
from tex import *
hx=lambda s:tuple(int(s.lstrip('#')[i:i+2],16) for i in (0,2,4)); r=np.random.default_rng(7)
woods()
# his mattress: bands of blue, green, grey and white under thin violet lines (video 0:14-0:20)
S=1024; im=np.zeros((S,S,3),np.float32); y=0; cs=['#eef4f4','#5fb8c9','#e8f1ee','#7f7a5f','#f2f6f4','#3f9fc0','#d6ece4','#6fc4a8','#eef4f2','#565a50','#cfe6ec','#8f8a6a']; i=0
while y<S: h=int(r.uniform(14,54)); im[y:y+h]=hexc(cs[i%len(cs)]); y+=h; i+=1
for x in range(64,S,205): im[:,x:x+26]=im[:,x:x+26]*.25+hexc('#8f97c9')*.75
save('plaid',im*(.96+.08*noise(S,S,256,256,3)[...,None]),88)
# his quilt: yellow-green checks
S=512; a=np.zeros((S,S,3),np.float32); a[:]=hexc('#b9b468'); 
for k,c,w in ((0,'#8f9a4a',70),(170,'#d8cf94',60),(330,'#c98f3a',26)): a[k:k+w]=a[k:k+w]*.5+hexc(c)*.5; a[:,k:k+w]=a[:,k:k+w]*.5+hexc(c)*.5
save('quilt',a*(.92+.12*fbm(S,S,20,20,5,3)[...,None]),86)
a=np.zeros((256,256,3),np.uint8); a[:]=hx('26304a')
for i in range(8):
    for j in range(8): cv2.circle(a,(16+i*32+(j%2)*16,16+j*32),5,hx('c9cfd8'),-1,cv2.LINE_AA)
save('dots',a,86)
def floral(name,bg,leaves,n,S=768,sz=(26,60),seed=1,flowers=(),q=84):
    g=np.random.default_rng(seed); im=np.zeros((S*3,S*3,3),np.uint8); im[:]=hx(bg)
    for _ in range(n):
        x,y=g.uniform(0,S,2); L=g.uniform(*sz); w=L*.36; an=g.uniform(0,360); c=hx(leaves[g.integers(len(leaves))]); 
        for dx in (0,S,2*S):
            for dy in (0,S,2*S): cv2.ellipse(im,(int(x+dx),int(y+dy)),(int(L/2),int(w/2)),an,0,360,c,-1,cv2.LINE_AA); d=np.radians(an); cv2.line(im,(int(x+dx-L*.7*np.cos(d)),int(y+dy-L*.7*np.sin(d))),(int(x+dx+L*.4*np.cos(d)),int(y+dy+L*.4*np.sin(d))),tuple(int(v*.8) for v in c),1,cv2.LINE_AA)
    for _ in range(n//4 if flowers else 0):
        x,y=g.uniform(0,S,2); R_=g.uniform(*sz)*.42; c=hx(flowers[g.integers(len(flowers))]); 
        for dx in (0,S,2*S):
            for dy in (0,S,2*S):
                for k in range(5): cv2.circle(im,(int(x+dx+R_*.6*np.cos(k*1.257)),int(y+dy+R_*.6*np.sin(k*1.257))),int(R_*.5),c,-1,cv2.LINE_AA)
                cv2.circle(im,(int(x+dx),int(y+dy)),int(R_*.3),hx('e8d08a'),-1,cv2.LINE_AA)
    im=im[S:2*S,S:2*S].astype(np.float32); save(name,im*(.94+.1*fbm(S,S,40,40,seed+3,3)[...,None]),q)
floral('mauve','#a6a2ab',['#978c9f','#9d8fa1','#8f97ab','#b0a4b0'],230,sz=(30,70),seed=2)
floral('greenfl','#56695f',['#66796c','#4c5f55','#7f907e'],150,sz=(24,56),seed=4,flowers=['#d8dccb','#c3c9b4'])
floral('yellowfl','#cfcf8a',['#b7bd6a','#a8b05a'],90,sz=(40,90),seed=6,flowers=['#d8705a','#c98a4a','#e8e2c8'])
floral('bluefl','#dfe6ee',['#9db4d8','#7f9fd0','#c3d3e8'],200,sz=(30,80),seed=8,flowers=['#8fa8d8','#b8c8e8'])
floral('goldleaf','#d6caa2',['#cabd92','#dfd4b0','#c6b98c'],90,sz=(40,110),seed=9)
g_=cv2.imread('/home/claude/vb/make/tex/goldleaf.webp').astype(np.float32); yy,xx=np.mgrid[0:768,0:768].astype(np.float32); w_=np.sin(yy/768*2*np.pi*48+1.6*np.sin(xx/768*2*np.pi*3))*.5+.5; cv2.imwrite('/home/claude/vb/make/tex/goldleaf.webp',np.clip(g_*(.93+.09*w_[...,None]),0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
floral('jacquard','#e6d6a4',['#ebddb2','#dfcd98','#eee2ba'],90,sz=(70,170),seed=10)
# the plastic drawers' grey flowers
S=512; a=np.zeros((S,S,3),np.uint8); a[:]=(238,240,241); g=np.random.default_rng(3)
for _ in range(34):
    x,y=g.uniform(0,S,2); R_=g.uniform(14,26)
    for dx in (-S,0,S):
        for dy in (-S,0,S):
            for k in range(8): an=k*45; c=(int(x+dx+R_*.62*np.cos(np.radians(an))),int(y+dy+R_*.62*np.sin(np.radians(an)))); cv2.ellipse(a,c,(int(R_*.42),int(R_*.2)),an,0,360,(120,110,112),1,cv2.LINE_AA)
            cv2.circle(a,(int(x+dx),int(y+dy)),int(R_*.2),(150,140,140),-1,cv2.LINE_AA)
save('tabi',a,88)
# calendars: the lotus one by his desk, from the video itself (1:19); a plain one for the parents
c=cv2.VideoCapture('/home/claude/vb/vid/MVI_3109.MOV'); best=None
for t in np.arange(78.6,79.6,.0334):
    c.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=c.read(); q=f[60:270,470:600]; s=cv2.Laplacian(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.CV_64F).var()
    if best is None or s>best[0]: best=(s,t,f)
print('sharpest',best[1],best[0]); cv2.imwrite('/home/claude/vb/sheets/cal.jpg',cv2.resize(best[2][40:290,440:640],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
