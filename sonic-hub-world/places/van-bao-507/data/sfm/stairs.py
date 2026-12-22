"""gallery and stair (3110:0.1-45) in metres: x east (0 = about the middle of the gallery), y up from the gallery's floor, z south as in the flat (0 = x_p 0)"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); from ortho import *; from plot import *
U=.438
def J2(): return Piece('/home/claude/vb/sfm/J2r.npz',U,np.array([[0,0,1.],[0,-1,0],[1,0,0]]),np.array([0,3.2*U,0]))
def pts(p): return p.sc*p.P@p.M.T+p.o
