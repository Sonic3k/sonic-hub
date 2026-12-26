"""python3 tn_nen.py <places/ha-noi/world/b> → tn_nen.webp: a map of the school's ground, a quarter of a metre a point, over BOX of the region (north up), for engine/ground.js: green where leaves lie, blue where it is damp and mossy"""
import sys, numpy as np, cv2; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']; import tn, tn_town
BOX = [284, -185, 374, -101]; W, H = [int((b - a) * 4) for a, b in ((BOX[0], BOX[2]), (BOX[1], BOX[3]))]; x, z = np.meshgrid(BOX[0] + (np.arange(W) + .5) / 4, BOX[1] + (np.arange(H) + .5) / 4); u, v = tn_town.loc(x, z); r = np.random.default_rng(4)
def cloud(s): g = cv2.resize(r.random((max(2, H // s), max(2, W // s))).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); return (g - g.mean()) / g.std()
S = lambda q, a, b: np.clip((q - a) / (b - a), 0, 1)
leaf = np.zeros((H, W)); damp = np.zeros((H, W))
for a, b, kind, h in tn.TREES: R = h * (.42 if kind in ('xa-cu', 'muong', 'da') else .34); k = np.clip(1.25 - np.hypot(u - a, v - b) / R, 0, 1); leaf = np.maximum(leaf, k * (.8 if h > 10 else .5)); damp = np.maximum(damp, k * .35)
yard = (u > -28) & (v > -8.7) & (v < 25.6); leaf *= np.where(yard, .42, 1.); leaf += np.where(~yard & (u < -28), .22, 0)      # (the yard is swept every morning)
for a in (np.abs(v + 16.6), np.abs(v - 34.4), np.abs(u - 16.6), np.abs(u + 51.5), np.abs(v - 40.4)): damp = np.maximum(damp, .55 * np.clip(1 - a / 1.6, 0, 1))
damp = np.maximum(damp, np.where(u < -28, .30, .10)); im = np.dstack([damp + .10 * cloud(14) + .06 * cloud(4), leaf * (1 + .35 * cloud(9)), np.zeros((H, W))]); cv2.imwrite(sys.argv[1] + '/tn_nen.webp', (np.clip(cv2.GaussianBlur(im.astype(np.float32), (0, 0), 1.), 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82]); print(im.shape, BOX)
