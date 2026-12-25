"""what lies uppermost in the temple's grounds, seen from above, a quarter of a metre a point → khudat.npz (names, picture; u from -112 to 74, v from -172 to 304, north up)"""
import sys, numpy as np; sys.path[:0] = ['/home/claude/vm', '/home/claude/vm/make']
from cay import top; from vuon import *; from tk import TK
g = TK(); core(g); c = g.done(); g = TK(); hoc(g); h = g.done(); g = TK(seed=8); vuongiam(g, 'd'); v = g.done(); g = TK(seed=9); hovan(g, 'c'); w = g.done(); names, t = top([c, h, v, w], (-112, -172, 74, 304), 4); u, i = np.unique(t, return_inverse=True); np.savez_compressed('/home/claude/vm/trees/khudat.npz', names=np.array([names[k] for k in u]), t=i.reshape(t.shape).astype(np.uint8)); print(t.shape, [(names[k], int((t == k).sum() / 16)) for k in u][:60])
