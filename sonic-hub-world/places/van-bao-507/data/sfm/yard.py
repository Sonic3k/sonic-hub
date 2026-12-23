import yar2, around as A, numpy as np
Y=yar2.Y2; L=A.LAN
P={'slab NW':[(Y,90,252,357),(Y,93.6,655,408),(Y,94.1,1000,632)],'slab NE at ledge':[(Y,93.6,443,262),(Y,94.1,803,447)],'slab SW':[(L,88.7,317,422),(Y,93.6,890,180),(Y,90,355,22)],'ring':[(L,88.7,115,420),(Y,93.6,745,100),(Y,94.1,1130,325),(Y,90,150,14)],
'red awning SW':[(Y,90,140,432),(Y,93.6,538,405),(Y,94.1,878,605)],'red awning SE':[(Y,93.6,430,275),(Y,94.1,795,460)],'407 cage foot S':[(L,88.7,150,230),(Y,94.1,1120,245)],'307 post foot':[(Y,90,322,652),(Y,91,335,252),(Y,93.6,540,668)],
'tank corner SE':[(Y,90,537,357),(Y,93.6,850,553)],'tarp corner':[(L,88.7,500,562),(Y,90,548,181),(Y,93.6,962,407)],'tarp apex':[(L,88.7,367,470),(Y,90,410,85),(Y,93.6,872,252)],'villa window2 sill W':[(L,88.7,320,372)],}
for n,o in P.items():
    if len(o)>1: X,e=A.meet(*o); print(f'{n:18s}',X.round(2),'miss',e)
# the same from one ray each, on a chosen plane
def on(v,t,x,y,ax,val): n=[0,0,0]; n[ax]=1; return v.on(t,x,y,n,val)
for n,o in P.items(): print(f'{n:18s}', {lev:[ [round(float(q),2) for q in on(*w,1,lev)[[0,2]]] for w in o] for lev in (-3.0,-3.3)})
