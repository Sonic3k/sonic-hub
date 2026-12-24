"""python3 seen.py : which of the city's houses show from its streets → ../out/seen.npy (one byte a house of lots.pkl). From every 6 m of every way, all round, 320 m far, a house counts when it rises over all that stands
before it; towers and whatever stands round a place that is looked out of from upstairs (HIGH) count always. What never shows is not sent to the page: half the numbers, half the work of building a square"""
import ctypes, pickle, time, numpy as np; from frame import *
HIGH = [(0, 0, 680.)]                                                             # x, z, how far round it all houses stay: the estate at 32 Vạn Bảo, its five galleries
def main():
    t0 = time.time(); F = pickle.load(open('../out/fronts.pkl', 'rb')); O = pickle.load(open('../out/lots.pkl', 'rb')); P, H = O['P'], np.asarray(O['H'], np.float32); n = np.array([len(p) for p in P], np.int32); X = np.concatenate(P).astype(np.float32); cs = 2.; lo = -7700.; w = 7700; hh = np.zeros((w, w), np.uint8); ids = np.zeros((w, w), np.uint32)
    L = ctypes.CDLL('/home/claude/hn/c/seen.so'); f = ctypes.c_float; p = lambda a: a.ctypes.data_as(ctypes.c_void_p); L.lay(len(n), p(n), p(X), p(H), w, f(cs), f(lo), f(lo), p(hh), p(ids)); print(len(n), 'houses laid', round(time.time() - t0), 's', flush=True)
    E = []
    for o in F['ways']:
        q = np.asarray(o['p'], float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        if d[-1] < 1: continue
        s = np.linspace(0, d[-1], max(2, int(d[-1] / 6) + 1)); E.append(np.stack([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1]), np.full(len(s), 1.7)], 1))
    E = np.concatenate(E).astype(np.float32); print(len(E), 'spots', flush=True); seen = np.zeros(len(n) + 1, np.uint8); L.look(w, f(cs), f(lo), f(lo), p(hh), p(ids), p(E), len(E), f(320.), 300, p(seen)); seen = seen[1:]; c = np.array([q.mean(0) for q in P]); a = seen.mean()
    seen |= (H > 24).astype(np.uint8)
    for x, z, r in HIGH: seen |= (np.hypot(c[:, 0] - x, c[:, 1] - z) < r).astype(np.uint8)
    np.save('../out/seen.npy', seen); print('%.3f of the houses show, %.3f stay' % (a, seen.mean()), round(time.time() - t0), 's')
if __name__ == '__main__': main()
