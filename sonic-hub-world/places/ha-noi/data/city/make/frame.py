"""The city in the estate's own metres: x east, z south, y up from the fifth floor of 32 Vạn Bảo, turned 27.3° (places/ha-noi)."""
import math, numpy as np
A = math.radians(27.3); LAT, LON = 21.0345 - 9.3 / 110574, 105.8175 - 33.6 / 103904; KX, KZ = 103949., 110717.5; F0 = np.array([5.70, 6.32])
EX = np.array([math.cos(A), math.sin(A)]); EZ = np.array([-math.sin(A), math.cos(A)])      # the frame's x and z on the compass' (east, south)
def ll2f(lat, lon): d = np.stack([(np.asarray(lon, float) - LON) * KX, (LAT - np.asarray(lat, float)) * KZ], -1); return np.stack([d @ EX, d @ EZ], -1) + F0
def f2ll(p): q = np.asarray(p, float) - F0; m = q[..., :1] * EX + q[..., 1:2] * EZ; return LAT - m[..., 1] / KZ, LON + m[..., 0] / KX
if __name__ == '__main__':
    import sys; sys.path.insert(0, '/home/claude/vb/geo')
    a = math.radians(90 + 27.3); b = math.radians(180 + 27.3); print(EX, (math.sin(a), -math.cos(a)), EZ, (math.sin(b), -math.cos(b))); print(ll2f(21.0345, 105.8175), f2ll(ll2f(21.02, 105.85)))
