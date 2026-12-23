import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('fit_liv.py').read())
from fit import tri
T=lambda n,*o: print(n,*tri(F,*o))
T('showcase top front S corner',('P',430,354),('B',378,283)); T('showcase top front N corner',('P',332,354),('B',240,283)); T('showcase top back S',('P',452,352),('B',474,283))
T('showcase bottom glass front S',('P',430,530),('B',380,585))
T('altar shelf front S corner',('P',432,290),('B',448,190)); T('altar W end',('P',299,284),('B',163,160))
T('TV cab top S front',('B',900,583),('G',555,360)); T('drawer top S corner front',('B',810,632),('G',468,408)); 
T('statue top',('B',820,345),('G',435,95)); T('statue foot',('B',820,588),('G',455,368)); T('statue L',('B',772,480),('G',392,200)); T('statue R',('B',868,480),('G',496,200))
T('TV top N',('B',470,401),('P',474,423)); T('TV top S',('B',732,411),('P',632,420),('G',334,180)); T('TV bot S',('B',730,583),('P',632,517),('G',360,380))
T('sofa back top W',('A',733,500),('C',1012,102)); T('sofa back top E',('A',1096,582)) if False else None
print('sofa top E on z=.05',F.hit('A',1096,582,2,.05),'W',F.hit('A',733,500,2,.05))
T('small sofa back top N',('A',476,488),('C',672,97),('E',1072,1060-720)); T('small sofa back top S',('A',242,510),('C',365,127),('E',812,1063-720)); T('small sofa foot SE',('C',472,503),('E',845,1352-720)); T('small sofa foot SW',('C',405,443),('E',812,1305-720))
T('table corner NW',('C',800,283),('E',1100,1160-720)) if False else None
T('table corner SW',('C',630,333),('E',960,1220-720)); T('table corner SE',('C',1075,563),('E',1190,1392-720)); print('table NW on y=.47',F.hit('C',805,282,1,.47),'NE',F.hit('C',1280,455,1,.47))
print('bottle bottom',F.hit('E',470,1035-720,2,2.6)); print('cooler foot',F.hit('E',545,1350-720,1,0),F.hit('E',425,1350-720,1,0),'cooler top front',F.hit('E',540,1035-720,0,2.0))
print('clock',F.hit('A',725,205,2,.0),F.hit('A',735,300,2,0),'switch',F.hit('A',680,367,2,0)); print('picture',F.hit('E',388,60,2,2.86)); print('handle front door',F.hit('A',538,420,2,.1))
print('corner table: front edge',F.hit('C',700,190,1,.5),F.hit('C',805,265,1,.0),F.hit('C',975,210,1,.5)); print('vase',F.hit('C',850,200,1,.5))
print('fan base',F.hit('B',205,1360-720,0,4.6)); print('ceiling lamp',F.hit('P',632,20,1,2.4)); print('downlights',F.hit('P',420,102,1,2.58),F.hit('P',865,88,1,2.58),F.hit('A',403,85,1,2.58),F.hit('A',597,13,1,2.58),F.hit('A',12,28,1,2.58))
print('fridge front 2012',F.hit('P',1145,455,0,3.75),F.hit('P',1145,345,0,3.75)); print('cooler 2012',F.hit('P',1262,500,0,1.9))
