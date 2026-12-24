"""a flat thing cut square out of a photograph: by its four corners, or as the ground under a camera whose lens is known"""
import cv2, glob, json, math, numpy as np, os
SRC = '/home/claude/nh'
NAMES = json.load(open(f'{SRC}/names.json')) if os.path.exists(f'{SRC}/names.json') else {}      # (which photograph is meant by a word: kept outside the repository)
def photo(i, big=False):
    i = NAMES.get(i, i)
    f = (glob.glob(f'{SRC}/orig/{i}*.jpg') if big else []) or glob.glob(f'{SRC}/img1280/{i}*.jpg'); return cv2.imread(f[0])[..., ::-1]
def quad(i, pts, W, H, big=False):
    """pts: the corners in the photo's own pixels at 1280 wide, from the lower left round to the upper left (as in kit.quad) → W × H picture, upright"""
    im = photo(i, big); k = im.shape[1] / 1280.; a = np.float32(pts) * k; b = np.float32([[0, H], [W, H], [W, 0], [0, 0]]); return cv2.warpPerspective(im, cv2.getPerspectiveTransform(a, b), (W, H), flags=cv2.INTER_AREA)
def even(im, s, keep=.0):
    """the light on it taken out: divided by itself blurred s pixels wide"""
    f = im.astype(np.float32) + 1; h, w = im.shape[:2]; k = max(1, int(s / 12)); q = cv2.resize(f, (max(2, w // k), max(2, h // k)), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), s / k, borderType=cv2.BORDER_REFLECT); q = cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC); m = f.reshape(-1, 3).mean(0); return f / q * m * (1 - keep) + f * keep
