"""does the way down hang together: 103.4 carried on to 104.4 through the frames between, and 105.2 carried back"""
from stpose import *
S=SO.load(); cams={t:np.array(c) for t,c in S.cam.items()}; R_=Rays(B.fifth().done(),B.lower().done()); at=lambda c:(-rt(c)[0].T@rt(c)[1]).round(2)
def go(ts):
    c={ts[0]:cams[ts[0]]}; 
    for a,b in zip(ts,ts[1:]):
        r=carry(R_,c,a,b)
        if r is None: print('  lost',a,b); return
        c[b]=r[0]; print('  %g→%g fits %d of %d, %.1f px'%(a,b,*r[1:4]),at(r[0]),end=' ')
    print('\n   given:',at(cams[ts[-1]]))
print('down'); go([103.4,103.6,103.8,104.0,104.2,104.4]); go([103.4,103.8,104.2,104.4])
print('back'); go([105.2,105.0,104.8,104.6,104.4]); go([104.4,104.2,104.0,103.8,103.6,103.4])
print('on'); go([105.2,105.6,106.0,106.4,106.8,107.2,107.4])
