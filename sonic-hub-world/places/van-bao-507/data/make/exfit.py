"""python3 exfit.py: how much brighter the film stood than the page, view by view, and which of the page's eyes each view falls to"""
import sys, json, subprocess, os, struct, gzip, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
lin = lambda x: np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
def inv(x): x = np.maximum(lin(x) - .002, 1e-4); x = x / (1 - .8 * np.minimum(x, 1.1)); l = x @ [.3, .5, .2]; return x * ((l / 2.25) ** (1 / 1.3) / l)[..., None]
def head(p):
    b = gzip.decompress(open(p, 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n])
if __name__ == '__main__':
    h = head('/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/world/fifth-chieu.glow'); eyes, box = h['eye'], h['box']; import cv2
    A = [('24,43,60,66,72.8,80,98.4,105.2,120,139.2', None), ('166.5,168,170.3,173.2,189.2,190.8,194.8,206.2', '/tmp/hallflat.json')]
    for ts, cams in A:
        import pairst_ as P; rows = P.run(ts, cams)
        for t, a, b, e, d in rows:
            n = next((n for n, q in box.items() if q[0] <= e[0] < q[3] and q[1] <= e[1] < q[4] and q[2] <= e[2] < q[5]), None); g = eyes.get(n) if n else None
            x, z = d[0], d[2]; m = np.hypot(x, z); x /= m; z /= m; w = np.array([max(0, -z) ** 2, max(0, x) ** 2, max(0, z) ** 2, max(0, -x) ** 2]); k = float(np.exp((np.log(g) * w).sum() / w.sum())) if g else None
            f, p = (cv2.GaussianBlur(q, (0, 0), 6)[::6, ::6, ::-1].astype(np.float32) / 255 for q in (a, b)); ok = (f.max(-1) < .97) & (p.max(-1) < .97) & (f.min(-1) > .03) & (p.min(-1) > .02); ok[-14:, -34:] = False
            r = np.median(np.log(inv(f[ok]) / inv(p[ok])), 0); print('%6.1f %-9s eye %s at %5.2f  film/page %s  mean %.2f  (n %d)  e %s' % (t, n, g and [round(v, 2) for v in g], k or 0, np.exp(r).round(2), np.exp(r.mean()), ok.sum(), np.round(e, 1)))
