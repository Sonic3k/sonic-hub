"""bakes what stands in ../out/queue.txt, one line a set (name [hours] [spp]), the first first; lines may be moved while it runs"""
import subprocess, time, os
Q = '/home/claude/nbn/out/queue.txt'
while True:
    L = [l.strip() for l in open(Q) if l.strip()]
    if not L: time.sleep(5); continue
    open(Q, 'w').write('\n'.join(L[1:]) + '\n'); a = L[0].split(); n = a[0]; t = time.time()
    if n == 'stop': break
    r = subprocess.run(['nice', '-n', '6', 'python3', 'bake.py', n, a[1] if len(a) > 1 else 'sang,chieu,toi', a[2] if len(a) > 2 else '12'], stdout=open(f'/home/claude/nbn/out/{n}.log', 'w'), stderr=subprocess.STDOUT); print(time.strftime('%H:%M'), n, r.returncode, round(time.time() - t), 's', flush=True)
