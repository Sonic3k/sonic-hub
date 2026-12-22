from fit import *
F=Fit(); zN=2.98; a,b=5.56,6.24; f=1037
F.par(zS=(6.2,.8),xW=(4.65,.5),xE=(10.6,1.0),H=(2.6,.05),yt=(2.43,.05),zt=(4.6,1.),xf=(7.5,.5),hw=(1.88,.08),zw=(4.0,.5),za=(5.8,1.),zb=(5.0,1.),s0=(6.35,.3),s1=(8.4,.6),sd=(.3,.06),p0=(8.8,.8),pl=(1.5,.03),wz0=(3.7,.6),w1=(4.0,.6),w2=(5.4,.8),wz1=(6.0,.8),hs=(.88,.12),pw=(.22,.08),pd=(.28,.1),kb=(.62,.03),kh=(.73,.04),tx=(10.3,.7),tz=(6.4,.8),yb=(1.45,.3),pz=(.62,.05))
F.frame('Q',(9.4,1.5,4.8),(278,-5,0),np.array([[f,0,640],[0,f,480],[0,0,1]]),np.array([-.03,0,0,0]),f)
F.frame('V',(9.0,1.45,4.2),(265,-10,0)); F.frame('U',(7.4,1.5,4.3),(95,-10,0)); F.frame('T',(6.7,1.5,4.0),(95,-12,0))
F.see('Q',[((425,40),lambda q:(q['xW']+.05,q['yt'],q['zt']+1.23)),((675,55),lambda q:(q['xW']+.05,q['yt'],q['zt'])),((245,None),lambda q:(q['xW'],2.45,q['zS'])),((845,None),lambda q:(q['xW'],2.45,zN)),((835,133),lambda q:(q['xf'],q['hw'],q['zw'])),((325,None),lambda q:(q['xf'],1.5,q['za'])),((540,None),lambda q:(q['xf'],1.5,q['zb'])),
 ((948,106),lambda q:(a-.03,2.05,zN)),((1143,None),lambda q:(q['s0'],1.75,zN+q['sd'])),((1100,None),lambda q:(q['s0'],.9,zN+q['sd']))])
F.see('V',[((815,None),lambda q:(a-.03,1.6,zN)),((950,None),lambda q:(b+.03,1.6,zN)),((1040,None),lambda q:(q['s0'],1.8,zN+q['sd'])),((1005,None),lambda q:(q['s0'],.9,zN+q['sd'])),((455,None),lambda q:(q['xf'],1.4,q['zw'])),((487,30),lambda q:(q['xf']-.58,q['hw'],q['zw'])),((775,635),lambda q:(a-q['pw'],0,zN+q['pd'])),((748,None),lambda q:(a-q['pw'],1.6,zN+q['pd']))])
F.see('U',[((80,None),lambda q:(q['s1'],1.3,zN+q['sd'])),((165,None),lambda q:(q['p0'],2.0,zN)),((222,None),lambda q:(q['p0'],.4,zN)),((470,None),lambda q:(q['xE'],1.3,q['wz0'])),((572,None),lambda q:(q['xE'],1.1,q['w1'])),((837,None),lambda q:(q['xE'],1.1,q['w2'])),((942,None),lambda q:(q['xE'],1.6,q['wz1'])),((700,395),lambda q:(q['xE'],q['hs'],q['w1']+.6)),((1155,607),lambda q:(q['tx'],0,q['tz'])),((505,582),lambda q:(q['p0'],q['kh'],zN+q['pz'])),((490,441),lambda q:(q['p0']+q['pl'],q['kh'],zN+q['pz'])),((340,362),lambda q:(q['p0'],1.24,zN+.38)),((740,592),lambda q:(q['xE'],0,q['w1']+.9))])
F.see('T',[((440,None),lambda q:(q['s1'],1.9,zN+q['sd'])),((465,None),lambda q:(q['s1'],1.2,zN+q['sd'])),((492,None),lambda q:(q['p0'],1.9,zN)),((545,None),lambda q:(q['p0'],.4,zN)),((727,None),lambda q:(q['xE'],1.3,q['wz0'])),((800,None),lambda q:(q['xE'],1.5,q['w1'])),((1075,None),lambda q:(q['xE'],1.5,q['w2'])),((1187,None),lambda q:(q['xE'],1.4,q['wz1'])),((870,308),lambda q:(q['xE'],q['hs'],q['w1']+.4)),((764,450),lambda q:(q['p0'],q['kh'],zN+q['pz'])),((737,346),lambda q:(q['p0']+q['pl'],q['kh'],zN+q['pz'])),((622,254),lambda q:(q['p0'],1.24,zN+.38)),((975,472),lambda q:(q['xE'],0,q['w1']+.9))])
_r=F.res
def res(v):
    q,C,G=F.unpack(v); return np.r_[_r(v),[(C[f][1]-1.5)/.12 for f in C],(q['xE']-q['p0']-q['pl']-.15)/.12]
F.res=res
q=F.solve()
