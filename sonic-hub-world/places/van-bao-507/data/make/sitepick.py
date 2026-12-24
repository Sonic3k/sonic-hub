"""python3 sitepick.py t x,y …: like pagepick.py, on every set the site loads (places/ha-noi/world)"""
import sys, json, glob, os; sys.path.insert(0, '/home/claude/vb/make')
import numpy as np, refit
from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
from view import look
W = '/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/'
def load(skip=('sky',)):
    P, N = [], []
    for f in sorted(glob.glob(W + '*-chieu.glow') + glob.glob(W + '*.glow')):
        n = os.path.basename(f)[:-5]
        try: h, b = refit.load(f)
        except Exception as e: continue
        if not h.get('meshes') or n in skip: continue
        for q in h['meshes']:
            if 'p' not in q or 'i' not in q: continue
            V = refit.points(b, q); I = refit.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3); P.append(V[I]); m = q.get('mat', q.get('m')); N += [f'{n}:{m}'] * len(I)
    return np.concatenate(P).astype(np.float32), N
if __name__ == '__main__':
    V, N = load(); sc = rtcs.EmbreeScene(); TriangleMesh(sc, V); J = {j['out']: j for j in json.load(open('/tmp/pairst.json'))}; j = J[f'ps_{float(sys.argv[1]):g}']
    e = np.array(j['eye'], float); R = look(e, np.array(j['at'], float)); f = 270 / np.tan(np.radians(j['fov']) / 2); print(len(V), 'triangles; eye', e.round(2))
    for a in sys.argv[2:]:
        x, y = [float(v) for v in a.split(',')]; d = np.array([(x - 480) / f, (y - 270) / f, 1.]) @ R; d /= np.linalg.norm(d); o = e.copy(); out = []
        for _ in range(4):
            r = sc.run(np.float32([o]), np.float32([d]), query='INTERSECT', output=True); p = r['primID'][0]
            if p < 0: out.append('open'); break
            o = o + d * (r['tfar'][0] + 1e-3); out.append(N[p] + ' ' + str(o.round(3).tolist()))
        print(a, ' | '.join(out))
