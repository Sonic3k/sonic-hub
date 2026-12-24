import xml.etree.ElementTree as E, math, json
A=27.3*math.pi/180; LAT=21.0345-9.3/110574; LON=105.8175-33.6/103904; KX=103949; KZ=110717.5; F0=(5.70,6.32)
def ll2f(lat,lon): e=(lon-LON)*KX; s=(LAT-lat)*KZ; return (e*math.cos(A)+s*math.sin(A)+F0[0], -e*math.sin(A)+s*math.cos(A)+F0[1])
def f2ll(x,z): a=x-F0[0]; b=z-F0[1]; e=a*math.cos(A)-b*math.sin(A); s=a*math.sin(A)+b*math.cos(A); return (LAT-s/KZ, LON+e/KX)
r=E.parse('/home/claude/vm/data/osm.xml').getroot(); N={}; NT={}; W=[]; R=[]
for n in r.findall('node'):
    N[n.get('id')]=(float(n.get('lat')),float(n.get('lon'))); t={q.get('k'):q.get('v') for q in n.findall('tag')}
    if t: NT[n.get('id')]=t
for w in r.findall('way'): W.append((w.get('id'),{q.get('k'):q.get('v') for q in w.findall('tag')},[q.get('ref') for q in w.findall('nd')]))
for w in r.findall('relation'): R.append((w.get('id'),{q.get('k'):q.get('v') for q in w.findall('tag')},[(q.get('type'),q.get('ref'),q.get('role')) for q in w.findall('member')]))
if __name__=='__main__':
    print(len(N),len(NT),len(W),len(R)); print('VM gate',ll2f(21.0270,105.8355))
    box=(21.0253,21.0312,105.8325,105.8385)
    for i,t,ns in W:
        p=[N[k] for k in ns if k in N]
        if not p or not t: continue
        la=sum(q[0] for q in p)/len(p); lo=sum(q[1] for q in p)/len(p)
        if box[0]<la<box[1] and box[2]<lo<box[3] and not (set(t)<= {'building','source'} ): print(i,round(la,5),round(lo,5),len(p),{k:v for k,v in t.items() if not k.startswith('name:') or k in('name:en',)})
