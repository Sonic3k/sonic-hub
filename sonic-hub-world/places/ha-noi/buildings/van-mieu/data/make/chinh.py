"""python3 chinh.py <set> <hour> <r> <g> <b>: a set's light at an hour times a factor for each colour, without tracing it again (the page and the corners read, multiplied, written back)"""
import sys, gzip, json, struct, numpy as np; from PIL import Image; sys.path.insert(0, '/home/claude/vm/make'); import glowpack as gp
OUT = '/home/claude/vm/out/'; n, h, *f = sys.argv[1:]; f = np.array([float(x) for x in f]); k = float(f.max()); f /= k; base = f'{OUT}{n}-{h}'
dec = lambda a: (2. ** (a / 255. * gp.RANGE) - 1) / (2 ** gp.RANGE - 1); enc = lambda l: np.round(gp.code(l, 1.) * 255).clip(0, 255).astype(np.uint8)
im = np.asarray(Image.open(base + '.webp').convert('RGB')).astype(np.float64); Image.fromarray(enc(dec(im) * f)).save(base + '.webp', quality=94, method=6)
b = gzip.open(base + '.glow').read(); m = struct.unpack('<I', b[4:8])[0]; H = json.loads(b[8:8 + m]); s = np.frombuffer(b, np.uint8, offset=8 + m); N = len(s) // 3; s = s[:3 * N].reshape(3, N).astype(np.int64); a = (np.cumsum((s >> 1) ^ -(s & 1), 1) & 255).T.astype(np.int64); a[:, 0] = (a[:, 0] + a[:, 1]) & 255; a[:, 2] = (a[:, 2] + a[:, 1]) & 255
v = enc(dec(a.astype(np.float64)) * f).astype(np.int64); H['scale'] = round(H['scale'] * k, 4)
for q in ('ref',): H[q] = round(H[q] * k * float(f @ [.3, .59, .11]), 4)
H['refs'] = {q: round(w * k * float(f @ [.3, .59, .11]), 4) for q, w in H.get('refs', {}).items()}
if 'eye' in H: g = (k * float(f @ [.3, .59, .11])) ** -.78; H['eye'] = {q: [round(w * g, 4) for w in e] for q, e in H['eye'].items()}
v[:, 0] = (v[:, 0] - v[:, 1]) & 255; v[:, 2] = (v[:, 2] - v[:, 1]) & 255; d = np.diff(v, axis=0, prepend=0) & 255; d = np.where(d > 127, d - 256, d); z = ((d << 1) ^ (d >> 63)) & 255; j = json.dumps(H, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8)
o = b[:4] + struct.pack('<I', len(j)) + j + z.T.astype(np.uint8).tobytes(); open(base + '.glow', 'wb').write(gzip.compress(o, 9, mtime=0)); print(n, h, 'times', (f * k).round(3), 'scale', H['scale'], N, 'corners')
