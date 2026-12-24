"""python3 groundmore.py <the sheet groundtex.py wrote> <out> : one more row of grounds under its sixteen: 16 the six-sided blocks (12) in the dull red that Phan Đình Phùng and Quán Thánh are paved with (all-round pictures of 9/2014 and 1/2017). The three beside it are free (grey)"""
import sys, cv2, numpy as np
g = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED); assert g.shape[:2] == (2048, 2048), 'the sheet has its fifth row already'
h = g[1536:2048, 0:512].astype(np.float32); l = h @ np.array([.114, .587, .299]); cell = cv2.GaussianBlur(np.random.default_rng(3).random((9, 9)).astype(np.float32), (0, 0), .8); c = cv2.resize(np.tile(cell[:8, :8], (3, 3)), (1536, 1536), interpolation=cv2.INTER_CUBIC)[512:1024, 512:1024]
row = np.full((512, 2048, 3), 120, np.uint8); row[:, :512] = (np.stack([l * .60, l * .655, l * .83], -1) * (.92 + .18 * (c - c.min()) / (c.max() - c.min()))[..., None]).clip(0, 255); cv2.imwrite(sys.argv[2], np.concatenate([g, row], 0), [cv2.IMWRITE_WEBP_QUALITY, 80])
