from piece import *
import sys
# python3 cut.py model imgs out a-b,a-b
m,imgs,out,sp=sys.argv[1:5]; spans=[tuple(float(v) for v in s.split('-')) for s in sp.split(',')]
A,P,C,Q,cams,cam=piece(m,imgs,spans); ns=sorted(cams)
np.savez(out,A=A,P=P,C=C,Q=Q,n=np.array(ns),R=np.array([cams[n][0] for n in ns]),t=np.array([cams[n][1] for n in ns]),c=np.array([cams[n][2] for n in ns]))
print(P.shape,len(ns)); print(np.percentile(P,[.5,2,10,50,90,98,99.5],axis=0).round(2)); c=np.array([cams[n][2] for n in ns])
for i in range(0,len(ns),max(1,len(ns)//24)): print('%.1f'%(ns[i]/29.97),c[i].round(2),end=' | ')
print()
