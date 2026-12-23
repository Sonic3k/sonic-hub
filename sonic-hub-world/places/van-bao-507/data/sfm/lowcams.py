"""the cameras of the lower flight's frames again, the sizes as drawn now (make/block32.py) → s/fit.json, s/cams.json without what hung on the old ones. The part above the landing keeps the sizes it was drawn with (s/fit_up.json: the same solve before the lower flight was counted right; they differ by 2 to 6 cm)"""
from sfin5 import *; import sys; sys.path.insert(0,'/home/claude/vb/make'); import block32 as B
s=fresh(True); s.load('s/fit_c1.json'); f=json.load(open('s/fit_up.json')); q=s.q; q.update({k:v for k,v in f['q'].items() if k in q})
ye=B.line((B.ES,-.635),(B.LN,-B.ST+.957)); yo=B.line((B.MS,-.52),(B.LN,-B.ST+.965)); CH=.165
q.update(WX=B.WX,FX=B.FX,FO=B.FO,M0=B.M0,M2=B.M2,E1=B.E1,ZL=B.ZL,WS=B.WS,MS=B.MS,ES=B.ES,WN=B.WN,XN=B.XN,XS_=B.XS,LN=B.LN,EN=B.LN,ZU=B.ZU,TU=B.TU,ZD=B.ZD,TD=B.TD,LD=B.LAND,H=B.ST,C2s=B.P2[0],C2n=B.P2[1],C3s=B.P3[0],C3n=B.P3[1],GB=-.58,XB=-.37,CH=CH,EH0=B.LAND+ye(B.ES)+CH,EH1=B.ST+ye(B.LN)+CH,LH0=B.LAND+yo(B.MS)+CH,LH1=B.ST+yo(B.LN)+CH)
b1=dict(s.cam); s.cam.update({float(k):np.array(v) for k,v in f['cam'].items()})
def rms(s,t): return round(float(np.sqrt(np.mean([np.hypot(*r)**2 for r in s.r]))),2)
for t in (24.0,72.8,98.4,103.4,104.4,105.2,107.4,135.6,139.2,142.6):
    keep=s.ob; s.ob=[o for o in keep if o[0]==t]; res=[]
    for c0 in (b1[t],np.array(f['cam'][str(t)])):
        cm=s.cam; s.cam={t:np.array(c0,float).copy()}; c=s.solve(it=60,loss=3.,free=[],verbose=False); res.append((c,s.cam[t],s.pos(t).round(2),np.median(np.hypot(*(s.r/s.w[:,None]).T)))); s.cam=cm
    s.ob=keep; k=min(res,key=lambda r:r[0]); print(t,'cost',[round(r[0],1) for r in res],'at',k[2],'middle miss %.1f px'%k[3])
    if t>104: s.cam[t]=k[1]
s.save('s/fit.json'); C=json.load(open('s/cams.json')); C={k:v for k,v in C.items() if not (103.5<float(k)<111 or 111<float(k))}; C.update({str(t):list(map(float,c)) for t,c in s.cam.items()}); json.dump(C,open('s/cams.json','w')); print(len(C),'frames kept')
