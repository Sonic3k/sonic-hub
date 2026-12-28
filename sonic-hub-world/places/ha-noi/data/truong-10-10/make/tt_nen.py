"""python3 tt_nen.py <places/ha-noi/world/b> → tt_nen.webp: a map of the school's ground, a quarter of a metre a point, over BOX of the region (north up), for engine/ground.js: green where leaves lie, blue where it is damp and mossy"""
import sys, numpy as np, cv2; sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']; import tt, tt_town
BOX = [836, 340, 962, 432]; W, H = [int((b - a) * 4) for a, b in ((BOX[0], BOX[2]), (BOX[1], BOX[3]))]; x, z = np.meshgrid(BOX[0] + (np.arange(W) + .5) / 4, BOX[1] + (np.arange(H) + .5) / 4); u, v = tt_town.loc(x, z); r = np.random.default_rng(4)
def cloud(s): g = cv2.resize(r.random((max(2, H // s), max(2, W // s))).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); return (g - g.mean()) / g.std()
leaf = np.zeros((H, W)); damp = np.zeros((H, W))
for a, b, kind, h in tt.OLDT + tt.LANET: R = h * (.42 if kind in ('xa-cu', 'muong') else .34); k = np.clip(1.25 - np.hypot(u - a, v - b) / R, 0, 1); leaf = np.maximum(leaf, k * (.7 if h > 10 else .45)); damp = np.maximum(damp, k * .30)
swept = (v > -19) & (u < 31) | (u > 31) & (u < 62) & (v > -38) & (v < 4); leaf *= np.where(swept, .30, 1.)      # (yard and field are swept)
for a in (np.abs(v + 41.2), np.abs(v - 8.05), np.abs(u + 31.7), np.abs(u - 75.7)): damp = np.maximum(damp, .50 * np.clip(1 - a / 1.6, 0, 1))
damp = np.maximum(damp, np.where((v < -36) & (u < 30), .32, .06)); im = np.dstack([damp + .10 * cloud(14) + .06 * cloud(4), leaf * (1 + .35 * cloud(9)), np.zeros((H, W))]); cv2.imwrite(sys.argv[1] + '/tt_nen.webp', (np.clip(cv2.GaussianBlur(im.astype(np.float32), (0, 0), 1.), 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82]); print(im.shape, BOX)
