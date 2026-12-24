"""the cars that stand aslant along the temple's wall on Phố Văn Miếu, as in the panoramas of 10/2014 and 10/2018 (a set `vm-xe`): the shapes that drive in the streets (world/ha-noi/city/traffic.bin), each in a paint of its own. Which car stood where is thrown by dice"""
import sys, json, gzip, struct, math, numpy as np; sys.path.insert(0, '/home/claude/vm/make')
from canh import *
B = '/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/city/'; T_ = json.load(open(B + 'traffic.json')); b = gzip.open(B + 'traffic.bin').read(); n = struct.unpack('<I', b[4:8])[0]; H = json.loads(b[8:8 + n]); nv, nq = T_['corners'], T_['quads']
get = lambda k, t: np.frombuffer(b, t, count=H['at'][k][1], offset=8 + n + H['at'][k][0]); pos = get('pos', np.int16).reshape(4, nv).T; att = get('att', np.uint8).reshape(8, nv).T; quad = get('quad', np.uint16).reshape(4, nq).T
SHAPE = {'sedan': 12, 'hatch': 13, 'van': 14}; PAINT = ['#17181b', '#c3c6c9', '#d9dadb', '#e9e9e6', '#8a8d90', '#5c1b20', '#b7ab8f', '#2a3550', '#e9e9e6', '#c3c6c9']
def car(g, name, paint, fine=0):
    """drawn at the frame's zero, its nose along x"""
    from kit import hexlin; a, k = T_['looks'][SHAPE[name]]['at'][fine]; q = quad[a * 16:(a + k) * 16]; q = q[(q[:, 0] != q[:, 1]) | (q[:, 2] != q[:, 3])]; V, inv = np.unique(q.ravel(), return_inverse=True); q = inv.reshape(-1, 4)
    P = pos[V, :3] / 1000.; w = pos[V, 3]; slot, shine = w & 15, (w >> 4) & 15; N = (att[V, :3].astype(float) - 128) / 127; c = (att[V, 4:7] / 255.) ** 2; c = np.where(slot[:, None] == 1, c * hexlin(paint), c); mat = np.where(shine[q[:, 0]] >= 2, 1, 0)
    for m, name_ in ((0, 'mt'), (1, 'pl')):
        s = q[mat == m]
        if not len(s): continue
        u, i2 = np.unique(s.ravel(), return_inverse=True); s = i2.reshape(-1, 4); T = np.concatenate([s[:, [0, 1, 2]], s[:, [0, 2, 3]]]); K = c[u]; e = P[u]; f = np.einsum('ij,ij->i', np.cross(e[T[:, 1]] - e[T[:, 0]], e[T[:, 2]] - e[T[:, 0]]), N[u][T].sum(1)); T[f < 0] = T[f < 0][:, ::-1]
        g.add(P[u] * [1, 1, 1], N[u], P[u][:, :2], T, name_, lm=0)
        g.K[-1] = K
def xe(g):
    r = np.random.default_rng(21); v = 13.
    while v < 92:
        if r.random() < .82:
            u = 33.2 + v * .026 + 2.75; name = r.choice(['sedan', 'sedan', 'hatch', 'van'])
            with g.uv(u, v, G0, ry=180 + 52 + r.normal(0, 2.5)): car(g, name, PAINT[int(r.integers(len(PAINT)))], 1)
        v += 3.35 + r.random() * .35
if __name__ == '__main__':
    g = TK(); print([k for k in vars(g) if k not in ('X',)][:20]); print(quad.shape, pos.min(0), pos.max(0)); xe(g); print(sum(len(t) for t in g.T))
