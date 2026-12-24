"""the last word on the stair's sizes: the steps of the lower flight counted again (105.2 s: eleven edges from the light line at the picture's foot to the fourth floor, so that line is the first step's, not the landing's), the feet of the parapets' north ends hidden behind the last step, the landing's edge read in frame 24"""
from sclick import *; import sfit
def miss(s):
    """how far each frame's readings lie off, in their own uncertainties"""
    o={}
    for x,r in zip(s.uo,s.r): o.setdefault(x[0],[]).append(float(np.hypot(*r)))
    return ' '.join(f'{k}:{np.sqrt(np.mean(np.square(v))):.1f}' for k,v in sorted(o.items(),key=lambda a:float(str(a[0]).split("_")[0])))
def fresh(bay=True,start='s/fit.json'):
    s=clicks(model()); s.load(start); slots(s,40.4,s.slots40,3); slots(s,44.2,s.slots44,7)
    s.P(eWs=lambda q:(q['XO'],-q['LD']+q['EH0'],q['ES']))
    o=[]
    for x in s.ob:
        if x[0]==105.2 and x[1][0]=='d' and x[1][1].isdigit(): continue
        if x[0]==139.2 and x[1]=='lLn': continue
        if x[0]==135.6 and x[1]=='eLn': continue
        if x[0] in (104.4,105.2,107.4) and x[1] in ('lFn','eFn') and x[2] is None: s_=x[1][0]; o.append((x[0],s_+'Ln',s_+'Fn',x[3],x[4],2.5)); continue
        o.append(x)
    s.ob=o
    for j,a,b in ((2,(190,712),(1000,716.5)),(3,(253.8,583),(988.5,596.9)),(4,(296,503),(915.4,520)),(5,(334.6,454.6),(863,468.5)),(6,(361.5,416.9),(830.8,422)),(7,(380.8,383),(800,386)),(8,(394.6,355),(776.9,359.5)),(9,None,(765,338.8)),(10,(437.5,308.8),(751,317.8)),(11,(448.8,287.5),(742.5,300)),(12,(457.5,277.5),(735,286))):
        for p in (a,b):
            if p: s.line(105.2,f'd{j}mt',f'd{j}et',[p],2.5)
    s.line(24.0,'d1mt','d1et',[(957.7,626.4),(1010,636.4),(1055.5,656.8),(1090,677)],1.5); s.see(98.4,3.,eWs=(354,655)); s.see(103.4,4.,eWs=(1236,684)); s.line(105.2,'eLs','eEf',[(1065,707)],4.); s.P(eEf=lambda q:(q['E1'],-q['LD']-.15,q['ES']))
    s.sd['ZD']=.5; s.sd['TD']=.06; s.prior['ZD']=-5.874; s.prior['TD']=.353
    if bay:
        for n,v,d in (('C3s',-9.73,.06),('C3n',-10.14,.06)): s.prior[n]=v; s.sd[n]=d; s.q[n]=v
    return s
if __name__=='__main__':
  for bay in (False,True):
    s=fresh(bay); c=s.solve(it=200,loss=3.); print('== bays held' if bay else '== free','cost',round(c,1)); print('  '.join(f'{n}={s.q[n]:.3f}±{np.sqrt(s.cov[i,i]):.3f}' for i,n in enumerate(s.names) if n[0] not in 'cd')); print({t:s.pos(t).round(2).tolist() for t in (98.4,101.0,103.4,104.4,105.2,107.4,135.6,139.2)}); print(miss(s)); s.save(f's/fit_c{int(bay)}.json')
    for i in np.argsort(-np.hypot(*s.r.T)):
        o=s.uo[i]
        if o[0]>60 and np.hypot(*s.r[i])>2.6: print('  off',o[0],o[1],o[2] or '',o[3:5],(s.r[i]/s.w[i]).round(1),end=';')
    print()
