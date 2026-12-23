from fit import *
F=Fit(); zS=2.86; H=2.6; xW=6.42
F.par(xE=(9.3,.8),pw0=(.97,.3),pw1=(2.3,.4),hs=(.85,.1),bw=(6.75,.3),be=(8.35,.4),bs=(2.05,.3),bt=(.48,.08),bn=(.1,.1),wx=(6.38,.1),wn=(.75,.3),ws=(1.75,.15),wm=(.2,.3),hb=(.95,.15),pe=(8.6,.4),dh=(.75,.03),dw=(7.9,.6),dn=(2.26,.15),de=(9.1,.6),sk=(1.3,.5),ry=(1.0,1.0),dl=(9.0,.6))
F.frame('1',(6.9,1.5,2.3),(40,-15,0)); F.frame('2',(7.0,1.5,1.8),(103,-14,0)); F.frame('3',(8.9,1.5,1.7),(292,-20,0))
F.see('1',[((75,520),lambda q:(q['bw'],q['bt'],q['bn'])),((255,None),lambda q:(q['bw'],q['bt'],q['ry'])) if False else ((65,340),lambda q:(q['bw'],q['hb'],.05)),((650,262),lambda q:(q['be'],q['hb'],.05)),((870,445),lambda q:(q['be'],q['bt'],q['bn']+.3)) if False else ((655,100),lambda q:(q['be'],1.45,.05)) if False else ((655,None),lambda q:(q['be'],1.5,.05)),((710,None),lambda q:(q['pe'],1.5,.05)),((1240,None),lambda q:(q['xE'],.1,q['pw0'])) if False else ((1255,458),lambda q:(q['xE'],0,q['pw0']+.15))])
F.see('2',[((765,None),lambda q:(q['xE'],1.6,zS)),((237,None),lambda q:(q['xE'],1.3,q['pw0'])),((320,324),lambda q:(q['xE'],q['hs'],q['pw0']+.3)),((330,513),lambda q:(q['xE'],0,q['pw0']+.35)),((650,436),lambda q:(q['dw'],q['dh'],q['dn'])),((873,415),lambda q:(q['dw'],q['dh'],zS)),((655,708),lambda q:(q['dw'],0,q['dn'])),((862,690),lambda q:(q['dw'],0,zS)),((598,340),lambda q:(q['dl'],q['dh'],q['dn'])),((938,718),lambda q:(q['ry']+6.5,0,zS))])
F.see('3',[((177,350),lambda q:(xW+.014,.62,2.02-.035)) if False else ((177,None),lambda q:(xW+.014,.6,1.985)),((97,None),lambda q:(xW+.014,1.75,1.985)),((262,None),lambda q:(q['wx'],.55,q['ws'])),((175,None),lambda q:(q['wx'],1.6,q['ws'])),((585,None),lambda q:(q['wx'],.7,q['wn'])),((545,None),lambda q:(q['wx'],1.6,q['wn'])),((152,362),lambda q:(q['bw'],q['bt'],q['bs'])),((18,700),lambda q:(q['be'],q['bt'],q['bs'])),((1030,460),lambda q:(q['be'],q['bt'],q['bn'])),((1160,None),lambda q:(q['be'],q['hb']-.05,.05))])
F.par(mat=(1.6,.05)); F.see('3',[],1); 
F.ob.append(('3',None,None,lambda q:(q['bw'],q['bt'],q['bs']),1))
_r=F.res
def res(v):
    q,C,G=F.unpack(v); return np.r_[_r(v),[(C[f][1]-1.5)/.1 for f in C],(q['be']-q['bw']-1.62)/.04,(q['bs']-q['bn']-1.95)/.06,(q['dl']-q['dw']-1.3)/.12]
F.res=res
q=F.solve()
