import numpy as np
import json, math, sys
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..')); PARK=os.path.join(HERE,'..','..','park')
from osmload import load, xz
from shapely.geometry import Polygon, Point
O=(-112.17,-35.67); a=math.radians(26.95); c,s=math.cos(a),math.sin(a)
W=lambda u,v:[round(O[0]+u*c-v*s,2),round(O[1]+u*s+v*c,2)]
ground=[W(-7.4,31.5),W(-7.4,-41),[-100.6,-79.6],[-75.2,-133],[-69,-140.6],[-46.5,-181],[-18.6,-175],[-5.5,-170.3],[43.85,-145.7],[104.9,-113.9],[108.1,-109.6],[141.8,-89.4],[138.3,-78.2],[115.2,-40.4],[86.1,7.1],[66.4,39.4],[64.8,37.1],[33.4,16.1],[26,15.4],W(146.3,-11.6),W(146.3,-3.7),W(85.9,-3.0),W(85.9,28),W(73.5,28),W(73.5,31.2)]
# I. Villa Street with its median and the ground before Avida's podium, to the podium's own face (park/street.js, avida.js draw it)
from shapely.geometry import LineString
from shapely.ops import unary_union as _u
STRIP=Polygon([[-0.9,-168.0],[43.85,-145.7],[98.1,-117.4],[110.96,-146.0],[52.7,-172.5],[49.7,-173.9],[11.4,-191.05]])
V_S=LineString([[-4,-173.3],[45.3,-148.7],[106.6,-116.8]]); V_N=LineString([[0.8,-182.6],[50.9,-158.3],[113.4,-127.8]])
_g=_u([Polygon(ground).buffer(0),STRIP.buffer(0.02)]).buffer(0); ground=[[round(x,2),round(z,2)] for x,z in list(_g.exterior.coords)[:-1]]
MEDIAN=Polygon(list(V_S.offset_curve(3.0).coords)+list(V_N.offset_curve(-3.0).coords)[::-1]).buffer(0)
_m2=Polygon(list(V_S.offset_curve(-3.0).coords)+list(V_N.offset_curve(3.0).coords)[::-1]).buffer(0); MEDIAN=min((MEDIAN,_m2),key=lambda g:g.area)          # (between the two carriageways, not round them)
MEDIAN=MEDIAN.intersection(STRIP)
# two stretches, a gap between them where the cars turn, right before Avida's pool (the satellite; IMG_4636), their ends rounded
_g0=Polygon([[45.4,-162],[50.4,-164],[50.9,-145],[45.9,-143]]); _w=Polygon([[-20,-190],[8.6,-190],[8.6,-150],[-20,-150]]); GAP=MEDIAN.intersection(_u([_g0,_w])); GAP=[g for g in (GAP.geoms if hasattr(GAP,'geoms') else [GAP]) if g.area>.5]
MEDIANS=sorted([g.buffer(-.9).buffer(.9,quad_segs=5) for g in MEDIAN.difference(_u([_g0,_w])).geoms if g.area>5],key=lambda g:g.centroid.x)
palms=[]
P=Polygon(ground); print('valid',P.is_valid,'area',round(P.area))
M=load(); trees=[]
def rule(x,z):
    if 30<x<54 and -136<z<-90: return (7.4,13.5,'fig') if z>-125 else (5.5,10,'open')
    if 72<x<98 and -126<z<-50: return (7.6,13.5,'fig')
    if 64<x<74 and -100<z<-86: return (3.2,6.5,'broad')
    if abs(x-47)<2 and abs(z+53.2)<2: return (8.6,9.5,'fig')
    if 44<x<96 and -40<z<24: return (7.4,14,'glossy' if (int(x*3)%3==0) else 'fig')
    if 22<x<30 and -34<z<-10: return (6.4,11,'broad')
    if 15<x<22 and -42<z<-36: return (5.6,10,'broad')
    if (x,z)==(24.0,-63.8) or (27<x<29 and -66<z<-63): return (2.6,5.2,'round')
    if 20<x<24 and -80<z<-72: return (4.6,8,'broad')
    if -45<x<-34 and -82<z<-75: return (7.8,11,'broad')
    if abs(x+46.4)<1 and abs(z+99.3)<1: return (10,12.5,'fig')
    if -24<x<5 and -105<z<-93: return (3.9,8.4,'open' if x>-3 else 'rain')
    if -12<x<12 and -80<z<-46: return (5.8,10.5,'broad')
    if -25<x<3 and -153<z<-122: return (6.6 if x<-20 else 4.6,10,'broad' if x<-20 else 'open')
    v=-(x-O[0])*s+(z-O[1])*c; u=(x-O[0])*c+(z-O[1])*s
    if -26<v<-17 and 30<u<150: return (5.2 if u<120 else 3.8,10.6 if u<120 else 7,'rain')
    if -13<v<-3 and 40<u<150: return (5.8 if u<100 else 4.8,11.2,'rain')
    if u<30 and -14<v<0: return (3.9,8.2,'rain')
    if u<34 and v<-13: return (3.6,7.5,'rain')
    if -62<x<-59: return (4.6,8,'broad')
    return (3.6,7,'broad')
for k,t in M.ntags.items():
    if t.get('natural')!='tree': continue
    x,z=M.nodes[k]
    x,z=round(x,1),round(z,1)
    if abs(x+69.7)<.3 and abs(z+28.6)<.3: continue
    if abs(x+39.3)<.3 and abs(z+76.2)<.3: x,z=-34.4,-80.6          # (he stood where the map has this trunk, and no trunk shows in his pictures: a little aside)
    if abs(x+41.8)<.3 and abs(z+76.4)<.3: x,z=-44.4,-78.4
    if STRIP.contains(Point(x,z)):
        if MEDIAN.buffer(1.5).contains(Point(x,z)): palms.append([x,z])
        continue
    if P.contains(Point(x,z)): r,h,kd=rule(x,z); trees.append([x,z,r,h,kd])
# round the market the map leaves trees out; the satellite and his pictures (IMG_4635, 4636, 5135) show them, some taller than the rest; the one beside the arch is slender (nothing of its crown but a twig is in IMG_5136)
for x,z,r,h in ((0,-101.7,2.4,8.4),(-4.7,-140.1,5,12.5),(1.2,-137.5,6.2,13.5),(-18,-150.9,5.5,16),(-22.9,-131.8,7,15),(-11.7,-124,6.5,13),(45.4,-132.3,6.6,14),(90.3,-116.6,5.6,17.5),(91.9,-107.2,5.8,19.5),(93.1,-98.1,6.2,19)):
    k=min(range(len(trees)),key=lambda i:math.hypot(trees[i][0]-x,trees[i][1]-z)); assert math.hypot(trees[k][0]-x,trees[k][1]-z)<1.2,(x,z,trees[k]); trees[k]=trees[k][:2]+[r,h,'tall' if x>88 else trees[k][4]]
trees+=[[46.6,-141.4,5.4,12.5,'fig'],[54.4,-135.5,4.9,13.9,'fig'],[47.2,-103.6,5.2,14,'broad'],[56.6,-89.6,5.4,13,'broad'],[32.6,-131.4,6.6,13,'open'],[29.1,-123.3,5.2,11.5,'open'],[25.4,-113.5,4.4,10.5,'open'],[7.5,-136.5,4.7,12.5,'open'],[-20,-157.5,5.2,15.5,'broad'],[-27,-138,6.4,15,'broad'],[-47,-173,7,14,'broad'],[-52,-181,7.5,15,'broad'],[-44,-189,7,14.5,'broad'],[-55,-164,7.5,15,'broad'],[-50,-158,6,13,'broad']]
# how high they may stand: the line their crowns make against the towers in two pictures, as seen from where he stood (IMG_4635 from Avida's drop-off, IMG_5131 from the street): [the way it is seen, degrees; how high over the eye, degrees]
SKYLINE=(((68.7,-167.6),((160.7,14.5),(163.9,11.8),(164.8,8),(166.5,8.2),(169.2,7.4),(172.2,6.1),(175.4,5.9),(178.9,5.75),(181.9,5.4),(184,8.2),(187.2,10.3),(188.8,10),(191.2,17.7),(198,25))),((57.3,-163.5),((154.6,8.3),(159.1,9),(163.1,7.9),(164.9,6.8),(170.6,7),(174,6.8),(176.6,6.2))))
cut=0
for t in trees:
    if t[4]=='tall': continue
    for (ex,ez),line in SKYLINE:
        d=math.hypot(t[0]-ex,t[1]-ez); br=math.degrees(math.atan2(t[0]-ex,-(t[1]-ez)))%360; w=math.degrees(math.atan2(t[2]*.6,d))
        if d<48 or br+w<line[0][0] or br-w>line[-1][0]: continue
        el=min(float(np.interp(q,[p[0] for p in line],[p[1] for p in line])) for q in (br-w,br,br+w)); top=(1.6+(d-t[2]*.4)*math.tan(math.radians(el)))/1.1
        if t[3]>top: k=max(4.5,top)/t[3]; t[3]=round(t[3]*k,1); t[2]=round(t[2]*max(k,.7),1); cut+=1
print(len(trees),'trees',cut,'kept under the line of the pictures')
plan={
 'note':'The hand-built part of IT Park: its outline and what grows on its ground, in the map\'s metres (x east, z south). The trees stand where OpenStreetMap has them (c) OpenStreetMap contributors, ODbL; how wide and tall each is, and where there is grass, stone, litter and bare earth, is read off the aerials of August 2019 and of 9/1/2021 (looked at, not copied).',
 'ground':ground,
 'lawns':[[[[38.1,-142.1],[3.5,-157.8],[6.2,-163.9],[40.8,-148.2]],.6],[[[-24,-108],[-17.5,-113],[9,-102.8],[7,-86],[9,-72],[-11,-57],[-31,-62.8],[-34,-66.5],[-15,-84],[-26,-100]],.85],[[[-31,-59.2],[-15,-52.6],[-13.5,-56],[-32,-63.6]],.5],[[[16,-70],[44,-78],[62,-72],[58,-58],[40,-62],[22,-58]],.55],[[[14,-60],[36,-52],[34,-40],[20,-44]],.45],[[W(38,-21),W(79,-21),W(79,-29),W(38,-31)],.9],[[W(-5,-1),W(33,-1),W(33,-20),W(-5,-24)],.8],[[W(80,-21),W(142,-20.6),W(142,-25),W(80,-29)],.85],[[W(50.6,-3.4),W(73,-3.4),W(73,-12.2),W(62,-12.2)],.85],[[W(87,-4.4),W(144,-4.4),W(144,-11),W(87,-11.4)],.7]],
 'greens':[[-35.3,-72.0,2.6,.95],[-34.4,-75.4,2.2,.85],[-31,-70,5,.85],[-35.5,-64.8,3.2,.9],[-41,-63.9,3.4,.9],[-46.5,-67,3.4,.9],[-50.5,-69.5,3.5,.85],[-31,-77,5,.75],[-28,-85,5,.6],[-44.5,-73.5,2.6,.6],[-28,-47,7,.7],[-22,-46,9,.8],[-19,-39,7,.7],[-33,-37,6,.7],[-37,-33,5,.6],[-49,-37,6,.6],[-22,-52,5,.5],[-5,-46,7,.5],[14,-30,6,.4],[46,-90,8,.3],[-65,-52,6,.4],[-96,-68,9,.7],[-86,-104,7,.7],[-74,-126,8,.6],[-30,-152,8,.35],[-14,-140,5,.4],[60,0,6,.4],[104,-60,8,.35]],
 'stones':[[[[-33.6,-60.6],[-16.4,-54],[-14.4,-51.2],[-31.2,-57.2]],1],[[[-52.5,-69],[-35,-60],[-33.5,-58],[-51,-67]],1],[[[-12.6,-117.2],[0.4,-159.4],[37.6,-142.6],[37.4,-138.2],[22.6,-107.9],[16.2,-102.6],[-10.6,-115.9]],1],[[W(-4.6,-41),W(28,-36),[-69.6,-63.7],[-44,-118],[-60,-128],[-76,-126],[-92,-86]],.28]],
 'litter':[[38,-108,17,.8],[-47,-97,10,.8],[-41,-74,10,.85],[48,-53,9,.6],[70,-18,22,.85],[88,-85,18,.85],[-5,-54,9,.5],[8,-74,7,.5],[24,-20,9,.6],[-22,-131,9,.6]],
 'bare':[[-2,-95,5,.7],[-19,-104,4,.7],[-6,-80,5,.6],[-14,-70,4,.5],[2,-108,4,.5],[30,-66,7,.5],[-60,-90,16,.7],[-70,-110,12,.6],[76,-100,6,.8]],
 'trees':trees }
from shapely.ops import unary_union
def bandp(line,w):
    from shapely.geometry import LineString
    return LineString(line).buffer(w/2,cap_style='flat',join_style='mitre')
SOUTH=[[73.6,-13.2],[62,-12.6],[57,-9.6],[54,-6],[52.2,-3.95],[50.8,-2.6],[49,-1.2],[46.8,-.6],[43.9,-.85],[40.8,-2.35],[38,-3.15],[36.4,-4.65],[35.2,-5.7],[34.6,-8],[34.4,-12],[34.6,-16.8]]
NORTH=[[36.8,-20.3],[60,-20.3],[100,-19.8],[138,-18],[146.3,-18.4]]
EAST=[[146.3,-11.5],[138,-10.9],[100,-12.4],[85.7,-13.1]]
ISLAND=[[45.6,-5.9],[48,-6.2],[48.9,-7.3],[48.6,-9],[46.5,-11],[43.6,-11.9],[41.5,-11],[40.6,-8.8],[42.2,-6.7]]
w=lambda l:[W(*p) for p in l]
streets={'padriga':[w(EAST+SOUTH+[[33.2,-19.3]]+NORTH),[w(ISLAND)]],'drive':[w([[73.6,-13.2],[85.7,-13.1],[85.8,28],[73.5,28]]),[]],'ramp':[w([[33.2,-19.3],[36.8,-20.3],[29.5,-31],[24,-37],[20.6,-43.5],[16.6,-42.2],[19.4,-34.6],[26,-27]]),[]]}
pk=bandp([W(18.6,-42.8),[-83.6,-64.4],[-87.6,-67.6],[-90.8,-72.7],[-91.5,-78.9],[-89.9,-85.9],[-62.7,-136],[-41.1,-161.5],[-34,-163.5],[-24,-160.5]],2.8)
streets['parking']=[[[round(x,2),round(z,2)] for x,z in list(pk.exterior.coords)[:-1]],[]]
# before Avida the carriageway runs on to the house's own kerb, 6.3 m out from its face (his pictures of 17/12/2020 and the satellite agree: park/yard.js); on the garden's side it is 1.3 m wider than the map's middle line says
_O=(52.7,-172.5); _t=(60.9/math.hypot(60.9,27.7),27.7/math.hypot(60.9,27.7)); F=lambda s,d:(_O[0]+_t[0]*s-_t[1]*d,_O[1]+_t[1]*s+_t[0]*d)
WIDE={'villaN':Polygon([F(-75,6.3),F(75,6.3),F(75,14.5),F(-75,14.5)]),'villaS':_u([V_S.offset_curve(o).buffer(.9,cap_style='flat') for o in (3.4,-3.4)])}
_so=V_S.offset_curve(3.4); _sg=3.4 if _so.interpolate(_so.length/2).y>V_S.interpolate(V_S.length/2).y else -3.4; WIDE['villaS']=V_S.offset_curve(_sg).buffer(.9,cap_style='flat')
_all=_u([l.buffer(3.0,cap_style='flat',join_style='mitre') for l in (V_S,V_N)]+list(WIDE.values())+[MEDIAN.buffer(.05)]).intersection(STRIP.buffer(1.5,join_style='mitre')).intersection(P).buffer(0)          # both carriageways and what lies between them, less the two stretches of the median
_all=max(_all.geoms,key=lambda q:q.area) if hasattr(_all,'geoms') else _all
streets['villa']=[[[round(x,2),round(z,2)] for x,z in list(Polygon(_all.exterior).simplify(.01).exterior.coords)[:-1]],[[[round(x,2),round(z,2)] for x,z in list(g.simplify(.02).exterior.coords)[:-1]] for g in MEDIANS]]
RD=unary_union([Polygon(r).buffer(0) if k=='villa' else Polygon(r,hs).buffer(0) for k,(r,hs) in streets.items()]).buffer(.01)
EB3=Polygon(w([[-1.5,17],[72.3,17],[72.3,31.5],[-1.5,31.5]]))
YARD=Polygon([F(-23.2,-.6),F(66.8,-.6),F(66.8,6.34),F(-23.2,6.34)])          # (the ground before Tower 2 is measured and built apart: park/yard.js)
earth=P.difference(RD).difference(EB3).difference(YARD).buffer(0)
earth=[g for g in (earth.geoms if hasattr(earth,'geoms') else [earth]) if g.area>.5]
rr=lambda c:[[round(x,2),round(z,2)] for x,z in list(c)[:-1]]
plan['streets']=streets; plan['earth']=[[rr(g.simplify(.02).exterior.coords),[rr(i.coords) for i in g.simplify(.02).interiors]] for g in earth]
plan['kerbs']={'south':w(SOUTH),'north':w(NORTH),'east':w(EAST)}
def edge(l,o,back,within=STRIP):          # a kerb o metres to the left (west to east) of a carriageway's middle, cut to the strip; `back`: listed east to west (the road must lie to its right)
    q=l.offset_curve(o).intersection(within); q=max(q.geoms,key=lambda v:v.length) if hasattr(q,'geoms') else q; c=[[round(x,2),round(z,2)] for x,z in q.coords]; c=c if c[0][0]<c[-1][0] else c[::-1]; return c[::-1] if back else c
import math as _m
def north(l,o): a=l.offset_curve(o); return a.interpolate(a.length/2).y<l.interpolate(l.length/2).y
sg=1 if north(V_N,3.0) else -1
plan['kerbs'].update({'vS2':edge(V_S,-4.3*sg,True,STRIP.buffer(1.5,join_style='mitre').intersection(P))})          # (the house's own kerb: park/yard.js)
# the opening of the mall's escalators, down to the supermarket (park/mall.js M, HOLE)
_a=math.atan2(96.6-123.7,183.2-229.9); _H=[5.6,1.7,16.6,5.5]; plan['holes']=[[[round(229.9+x*math.cos(_a)-z*math.sin(_a),2),round(123.7+x*math.sin(_a)+z*math.cos(_a),2)] for x,z in ((_H[0],_H[1]),(_H[2],_H[1]),(_H[2],_H[3]),(_H[0],_H[3]))]]
# behind eBloc 2's glass along V. Padriga Street the shops' floors lie lower than the tiles' flat ground (park/towers.js shops): it is open there, seven metres deep
_A,_C=(-34.3,.3),(28.1,31); _l=math.hypot(_C[0]-_A[0],_C[1]-_A[1]); _t=((_C[0]-_A[0])/_l,(_C[1]-_A[1])/_l); plan['holes'].append([[round(_A[0]+x*_t[0]-z*_t[1],2),round(_A[1]+x*_t[1]+z*_t[0],2)] for x,z in ((-.2,-.5),(69.6,-.5),(69.6,7.1),(-.2,7.1))])
# the stretch of V. Padriga Street before the mall's front that the park dresses itself (park/padriga.js): none of the tiles' trees, lamps and lines there; in the mall's frame, x from its south-east corner, the street at -z
plan['clear']=[[[round(229.9+x*math.cos(_a)-z*math.sin(_a),2),round(123.7+x*math.sin(_a)+z*math.cos(_a),2)] for x,z in ((-8,-29.6),(80.5,-29.6),(80.5,-.4),(-8,-.4))]]
from shapely.geometry.polygon import orient
plan['medians']=[[[round(x,2),round(z,2)] for x,z in list(orient(g.simplify(.02),-1).exterior.coords)[:-1]] for g in MEDIANS]; plan['palms']=palms; print('median',[round(g.area) for g in MEDIANS],'m2,',len(palms),'palms')
print('earth',[(round(g.area),len(g.interiors)) for g in earth])
json.dump(plan,open(os.path.join(PARK,'plan.json'),'w'),separators=(',',':')); import os; print(os.path.getsize(os.path.join(PARK,'plan.json')))
