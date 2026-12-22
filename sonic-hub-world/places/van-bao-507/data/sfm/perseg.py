from axes import *
m='a/glob/0'; r,F=load(m); cam=list(r.cameras.values())[0]
prev=None
for a in range(40,300,8):
    G={n:F[n] for n in F if a<=n/29.97<a+8}
    if len(G)<8: continue
    up=-np.mean([R[1] for R,t,_ in G.values()],0); up/=np.linalg.norm(up)
    N,W=normals(G,cam,'img/a',2)
    v,h,g,q,s=frame(N,W,up)
    # share of vertical
    qv=((np.abs(N@v)<.012)*np.minimum(W,300)).sum()/np.minimum(W,300).sum()
    print(a,len(G),'up',up.round(2),'v',v.round(3),'%.2f'%qv,'h',h.round(3),'%.2f'%q)
