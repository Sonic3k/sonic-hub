"""the stair at 32 Vạn Bảo as sizes; metres, x east, y up from the fifth floor, z south; the ruler: the gallery's cement tiles, .42 m a repeat (20 cm ones as laid would make the storey 3.06; the flat and the estate are built on the 3.2 that the street pictures gave, 5 % more, and stay so)"""
from sfit import *
def model():
    s=SFit()
    s.par(XO=-.30, XI=(-.05,.06), XW=(1.60,.08), BT=(.97,.05), TX=(.17,.1), TZ=(-3.15,.2), C1n=(-3.51,.1), C2s=(-6.48,.2), C2n=(-6.86,.2), C3s=(-9.95,.4), C3n=(-10.25,.4), PT=(.95,.06),
          LD=(1.45,.3), H=(3.2,.012), WX=(-3.45,.3), WS=(-5.8,.4), WN=(-9.9,.4), WH0=(.95,.1), WH1=(.97,.1), CH=(.12,.03), CW=(.2,.05), M0=(-2.05,.25), M2=(-1.80,.25), MS=(-5.7,.4), XN=(-10.1,.4), XS_=(-9.95,.4), MH0=(.95,.1), MH1=(.97,.1), LH0=(.95,.1), LH1=(.92,.1), LN=(-10.1,.4), E1=(-.42,.12), ES=(-6.4,.4), EN=(-10.,.4), EH0=(.95,.15), EH1=(.92,.1),
          GB=(-.45,.12), GE=(-7.1,.4), ZL=(-3.1,.3), RT=(.72,.15), RB=(.55,.15), PX0=(-4.1,.3), PX1=(-3.75,.3), PZ0=(-3.9,.3), PZ1=(-3.55,.3), SLT=(.85,.1), SLB=(-.05,.25), FS=(-6.8,.4), FX=(-3.5,.3), FO=(-3.75,.3), HOs=(-10.2,.5), HOn=(-13.2,.6), HP=(1.0,.1), F0=(-7.4,.4), F9=(-9.6,.4), FT=(2.35,.2), SLTi=(.83,.05), WH04=(1.05,.12), WH14=(.92,.1), MH04=(1.0,.1), XB=(-.3,.12), OV=(.02,.02), EW=(.12,.05), ZU=(-6.08,.2), TU=(.35,.03), ZD=(-6.0,.3), TD=(.38,.03), U4x=(1.0,.4), U4z=(-10.5,.6), V4x=(-2.4,.4), V4z=(-13.2,.6))
    for i,z in enumerate((-3.73,-3.98,-4.29,-4.56,-4.85,-5.07,-5.33,-5.62,-5.85,-6.12)): s.par(**{f'c{i}':(z,.25),f'd{i}':(z-.13,.25)})        # the ten slots, south edge and north edge
    for i in range(-1,5):
        for j in range(-1,9): s.P(**{f'star_{i}_{j}':(lambda q,i=i,j=j:(q['TX']+.42*i,0,q['TZ']-.42*j))})
    P=s.P
    for j in range(-2,4): P(**{f'fl_{j}':(lambda q,j=j:(q['U4x'],-q['H'],q['U4z']-.42*j))})
    for i in range(6): P(**{f'ns_{i}':(lambda q,i=i:(q['V4x']+.42*i,-q['H'],q['V4z']))})
    P(bis=lambda q:(q['XI'],q['BT'],q['C1n']), bos=lambda q:(q['XO'],q['BT'],q['C1n']), bin=lambda q:(q['XI'],q['BT'],q['C2s']), bon=lambda q:(q['XO'],q['BT'],q['C2s']))
    for n,x,z in (('c1ni','XI','C1n'),('c2si','XI','C2s'),('c2so','XO','C2s'),('c2no','XO','C2n'),('c3so','XO','C3s'),('c3si','XI','C3s'),('c3no','XO','C3n')):
        for t,y in (('0',0.),('1',2.2)): P(**{n+t:(lambda q,x=x,z=z,y=y:(q[x],y,q[z]))}); P(**{n+t+'4':(lambda q,x=x,z=z,y=y:(q[x],y-q['H'],q[z]))})
    for i in range(10):
        for e in 'ab':
            for t,y in (('t','SLT'),('b','SLB')): P(**{f's{i}{e}{t}':(lambda q,i=i,e=e,y=y:(q['XO'],q[y],q[f"{'cd'['ab'.index(e)]}{i}"]))})      # a slot goes straight through: the same edges on both faces
    for i in range(10):
        for e in 'ab':
            for t,y in (('t','SLTi'),('b','')): P(**{f'r{i}{e}{t}':(lambda q,i=i,e=e,y=y:(q['XI'],q[y] if y else 0.,q[f"{'cd'['ab'.index(e)]}{i}"]))})
    for sfx,k in (('',0),('4',1)):
      def storey(sfx=sfx,k=k):
          Wa,Wb,Ma=('WH0','WH1','MH0') if k==0 else ('WH04','WH14','MH04')
          for i in range(1,14):                                                                             # the upper flight's thirteen edges, the lower one's twelve
            for t,x in (('w','WX'),('m','M0')): P(**{f'u{i}{t}'+sfx:(lambda q,i=i,x=x,k=k:(q[x],-q['LD']+i*q['LD']/13-k*q['H'],q['ZU']-(i-1)*q['TU']))})
          for j in range(1,13):
            for t,x in (('m','M2'),('e','E1')):
              for e,d in (('t',1),('f',0)): P(**{f'd{j}{t}{e}'+sfx:(lambda q,j=j,x=x,k=k,d=d:(q[x],-q['LD']-(j-d)*(q['H']-q['LD'])/12-k*q['H'],q['ZD']-(j-1)*q['TD']))})
          def Q(**kw):
              for n,f in kw.items(): P(**{n+sfx:(lambda q,f=f,k=k:tuple(np.array(f(q),float)-np.array([0,k*q['H'],0])))})
          Q(wTs=lambda q:(q['WX']-q['CW']/2,-q['LD']+q[Wa],q['WS']), wTn=lambda q:(q['WX']-q['CW']/2,q[Wb],q['WN']), wLs=lambda q:(q['WX']+q['OV'],-q['LD']+q[Wa]-q['CH'],q['WS']), wLn=lambda q:(q['WX']+q['OV'],q[Wb]-q['CH'],q['WN']), wFs=lambda q:(q['WX'],-q['LD'],q['WS']), wFn=lambda q:(q['WX'],0,q['WN']),
            mTs=lambda q:(q['M0']+.04,-q['LD']+q[Ma],q['MS']), mTn=lambda q:(q['M0']+.04,q['MH1'],q['XN']) if k==0 else (q['M0']+.04,q['LH1'],q['LN']), mLs=lambda q:(q['M0']-q['OV'],-q['LD']+q[Ma]-q['CH'],q['MS']), mLn=lambda q:(q['M0']-q['OV'],q['MH1']-q['CH'],q['XN']) if k==0 else (q['M0']-q['OV'],q['LH1']-q['CH'],q['LN']), mFs=lambda q:(q['M0'],-q['LD'],q['MS']), mA0=lambda q:(q['M0'],0,q['XN']), mA1=lambda q:(q['M0'],q['MH1']-q['CH'],q['XN']),
            lTs=lambda q:(q['M2']-.05,-q['LD']+q['LH0'],q['MS']), lLs=lambda q:(q['M2']+q['OV'],-q['LD']+q['LH0']-q['CH'],q['MS']), lFs=lambda q:(q['M2'],-q['LD'],q['MS']), lTn=lambda q:(q['M2']-.05,-q['H']+q['LH1'],q['LN']), lLn=lambda q:(q['M2']+q['OV'],-q['H']+q['LH1']-q['CH'],q['LN']), lFn=lambda q:(q['M2'],-q['H'],q['LN']),
            eTs=lambda q:(q['E1']+q['EW'],-q['LD']+q['EH0'],q['ES']), eLs=lambda q:(q['E1']-q['OV'],-q['LD']+q['EH0']-q['CH'],q['ES']), eTn=lambda q:(q['E1']+q['EW'],-q['H']+q['EH1'],q['EN']), eLn=lambda q:(q['E1']-q['OV'],-q['H']+q['EH1']-q['CH'],q['EN']), eFn=lambda q:(q['E1'],-q['H'],q['EN']),
            gB0=lambda q:(q['XO'],q['GB'],q['GE']), gB1=lambda q:(q['XO'],q['GB'],q['C3s']), xB0=lambda q:(q['M2'],q['XB'],q['XS_']), xB1=lambda q:(q['XO'],q['XB'],q['XS_']), xS0=lambda q:(q['XO'],q['XB'],q['XS_']), xS1=lambda q:(q['XO'],q['PT'],q['XS_']), pT0=lambda q:(q['XO'],q['PT'],q['C2n']), pT1=lambda q:(q['XO'],q['PT'],q['XS_']),
            zLa=lambda q:(q['PX1'],-q['LD'],q['ZL']), zLb=lambda q:(q['XO'],-q['LD'],q['ZL']), rTa=lambda q:(q['PX1'],-q['LD']+q['RT'],q['ZL']), rTb=lambda q:(q['XO'],-q['LD']+q['RT'],q['ZL']), rBa=lambda q:(q['PX1'],-q['LD']+q['RB'],q['ZL']), rBb=lambda q:(q['XO'],-q['LD']+q['RB'],q['ZL']))
          for n,x,z in (('pa','PX0','PZ1'),('pb','PX1','PZ1'),('pc','PX1','PZ0'),('pd','PX0','PZ0')):          # the post at the landing's corner: south-west, south-east, north-east edge
              for t,y in (('0',0.),('1',2.2)): Q(**{n+t:(lambda q,x=x,z=z,y=y:(q[x],-q['LD']+y,q[z]))})
          for n,x,z in (('fsi','FX','FS'),('fso','FO','FS'),('f0','FX','F0'),('f9','FX','F9'),('hsi','FX','HOs'),('hso','FO','HOs'),('hni','FX','HOn')):
              for t,y in (('0',.6),('1',2.2)): Q(**{n+t:(lambda q,x=x,z=z,y=y:(q[x],y,q[z]))})
          Q(hpS=lambda q:(q['FX'],q['HP'],q['HOs']), hpN=lambda q:(q['FX'],q['HP'],q['HOn']), hfN=lambda q:(q['WX'],0,q['HOn']))
      storey()
    return s
G,Y,C_,M_,R_,W_=(0,255,0),(0,255,255),(255,255,0),(255,0,255),(60,60,255),(255,255,255)
def edges(s,sfx=''):
    E=[('wTs','wTn',G),('wLs','wLn',Y),('wFs','wLs',Y),('wFn','wLn',Y),('mTs','mTn',G),('mLs','mLn',Y),('mFs','mLs',Y),('mA0','mA1',Y),('lTs','lTn',C_),('lLs','lLn',C_),('lFs','lLs',C_),('lFn','lLn',C_),('eTs','eTn',M_),('eLs','eLn',M_),('eFn','eLn',M_),('gB0','gB1',R_),('xB0','xB1',R_),('xS0','xS1',R_),('pT0','pT1',R_),('zLa','zLb',W_),('rTa','rTb',W_),('rBa','rBb',W_),('pa0','pa1',W_),('pb0','pb1',W_),('pc0','pc1',W_),('pd0','pd1',W_),('fsi0','fsi1',Y),('fso0','fso1',Y),('f00','f01',R_),('f90','f91',R_),('hsi0','hsi1',C_),('hso0','hso1',C_),('hni0','hni1',C_),('hpS','hpN',C_),('wFn','hfN',C_)]
    o=[(a+sfx,b+sfx,c) for a,b,c in E]
    o+=[(f'u{i}w'+sfx,f'u{i}m'+sfx,(120,255,120)) for i in range(1,14)]+[(f'd{j}mt'+sfx,f'd{j}et'+sfx,(255,200,120)) for j in range(1,13)]+[('d12mf'+sfx,'d12ef'+sfx,(255,200,120))]
    if not sfx:
        o+=[('bis','bin',G),('bos','bon',G),('c1ni0','c1ni1',W_),('c2si0','c2si1',W_),('c2so0','c2so1',W_),('c2no0','c2no1',W_),('c3so0','c3so1',W_),('c3si0','c3si1',W_),('c3no0','c3no1',W_)]
        for i in range(10): o+=[(f's{i}at',f's{i}ab',M_),(f's{i}bt',f's{i}bb',M_),(f's{i}at',f's{i}bt',M_),(f's{i}ab',f's{i}bb',M_),(f'r{i}at',f'r{i}ab',R_),(f'r{i}bt',f'r{i}bb',R_),(f'r{i}at',f'r{i}bt',R_)]
    else: o+=[(n+'04',n+'14',W_) for n in ('c3so','c3si','c3no')]
    return o
