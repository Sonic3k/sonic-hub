"""the neighbours to the south, out of the loggia's view and the stair's (corner by corner)"""
import around as A, numpy as np
L,G=A.LAN,A.LOG
def m(n,*o): X,e=A.meet(*o); print(f'{n:28s}',X.round(2),'miss',e); return X
O=dict(
 finialN=((L,84.5,636,237),(L,87.5,194,122),(G,173.5,722,213)), eaveNW=((L,84.5,832,276),(L,87.5,412,180),(G,173.5,1097,387)),
 railNW=((L,84.5,808,378),(L,87.5,385,288),(G,173.5,928,590)), greenApex=((L,84.5,816,168),(L,87.5,403,72),(G,173.5,585,128)), greenR=((L,84.5,921,205),(L,87.5,507,112),(G,173.5,703,207)),
 creamRoofR=((L,84.5,1090,338),(L,87.5,652,257),(G,173.5,922,430)), creamRidgeL=((L,84.5,926,271),(L,87.5,510,190)), dApex=((L,87.5,775,180),(G,173.5,1105,362)), dEaveL=((L,84.5,1183,312),(L,87.5,737,245),(G,173.5,1010,425)), eCorner=((L,87.5,1182,83),(G,173.5,1236,250)))
if __name__=='__main__':
    print('cams',L.cam(84.5).round(2),L.cam(87.5).round(2),G.cam(173.5).round(2))
    for n,o in O.items(): m(n,*o)
    print('bearings of the villa skirt left/right at 84.5'); 
    for n,t,x,y in (('skirt foot left',84.5,567,503),('skirt foot right',84.5,800,496),('window arch',84.5,610,520),('white house left',84.5,747,215),('white right',84.5,925,215),('D left',84.5,1185,300)): print(n,L.bearing(t,x,y))
