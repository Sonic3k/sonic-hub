from fit import *
F=Fit(); K0,K1=2.52,3.685; z0,z1=2.862,3.015
F.par(zS=(6.1,.5),xE=(4.2,.4),cd=(.6,.03),ch=(.82,.025),d1=(3.3,.4),dt=(2.1,.12),fx=(2.6,.4),fz=(5.2,.6),fh=(1.75,.12),fw=(1.75,.3),tx=(3.0,.4),tz=(4.2,.6),th=(.76,.025),l0=(3.5,.5),l1=(3.9,.5),l2=(4.4,.5),l3=(4.8,.5),bt=(1.5,.2),u0=(1.5,.15),uh=(2.1,.15),ud=(.34,.05),cb=(3.4,.4))
F.frame('1',(3.3,1.5,1.4),(172,-12,0)); F.frame('2',(3.4,1.5,2.7),(150,-14,0)); F.frame('3',(2.3,1.5,4.0),(125,-14,0))
F.see('1',[((421,328),lambda q:(q['xE']-q['cd'],q['ch'],q['zS'])),((425,512),lambda q:(q['xE']-q['cd']+.03,0,q['zS'])),((512,500),lambda q:(q['d1'],0,q['zS'])),((498,None),lambda q:(q['d1'],1.7,q['zS'])),((1017,None),lambda q:(K0,1.95,z1)),((991,None),lambda q:(K0,.35,z1)),((1077,None),lambda q:(K0,1.95,z0)),((1038,None),lambda q:(K0,.35,z0)),((660,437),lambda q:(q['tx'],q['th'],q['tz'])),((770,53),lambda q:(q['fx'],q['fh'],q['fz'])),((974,58),lambda q:(q['fw'],q['fh'],q['fz'])),((255,None),lambda q:(q['xE']-q['cd']+.02,.5,q['l1'])),((310,None),lambda q:(q['xE']-q['cd']+.02,.5,q['l2'])),((492,165),lambda q:(q['d1'],q['u0'],q['zS']-.0))])
F.see('2',[((983,197),lambda q:(q['xE']-q['cd'],q['ch'],q['zS'])),((778,None),lambda q:(q['xE'],1.4,q['zS'])),((1103,None),lambda q:(q['d1'],1.4,q['zS'])),((1085,425),lambda q:(q['d1'],0,q['zS'])),((160,None),lambda q:(q['xE'],1.3,q['cb'])),((33,None),lambda q:(K1,1.7,z1)),((112,None),lambda q:(K1,.95,z1)),((625,None),lambda q:(q['xE']-q['cd']+.02,.6,q['l0'])),((748,None),lambda q:(q['xE']-q['cd']+.02,.55,q['l1'])),((834,None),lambda q:(q['xE']-q['cd']+.02,.5,q['l2'])),((968,435),lambda q:(q['xE']-q['cd']+.03,0,q['zS']))])
F.see('3',[((862,197),lambda q:(q['xE']-q['cd'],q['ch'],q['zS'])),((642,None),lambda q:(q['xE'],1.4,q['zS'])),((966,None),lambda q:(q['d1'],1.3,q['zS'])),((525,532),lambda q:(q['tx'],q['th'],q['tz'])),((140,None),lambda q:(q['xE']-q['cd']+.02,.55,q['l1'])),((350,None),lambda q:(q['xE']-q['cd']+.02,.55,q['l2'])),((525,None),lambda q:(q['xE']-q['cd']+.02,.5,q['l3'])),((575,575),lambda q:(q['xE']-q['cd']+.03,0,q['l3']+.12)),((350,690),lambda q:(q['xE']-q['cd']+.03,0,q['l2']-.0))])
_r=F.res
def res(v):
    q,C,G=F.unpack(v); return np.r_[_r(v),[(C[f][1]-1.42)/.12 for f in C]]
F.res=res
import itertools
best=None
for a in (0,8):
  for cz in (1.2,1.8):
    F.frame('1',(3.2,1.45,cz),(176+a,-12,0)); F.frame('2',(3.3,1.45,2.7),(148+a,-14,0)); F.frame('3',(2.6,1.45,3.7),(125+a,-14,0)); q=F.solve(show=False); c=np.abs(F.res(F.v)).clip(0,6).sum(); print(a,cz,round(c,1))
    if best is None or c<best[0]: best=(c,dict(F.fr),F.v.copy())
F.p.update({}); 
for f in F.C: pass
F.v=best[2]; q,C,G=F.unpack(F.v); F.q,F.C,F.F=q,C,G
for i,f in enumerate(F.fn): F.fr[f]['x']=list(C[f])
for n in F.names: F.p[n]=q[n]
q=F.solve()
