"""python3 groundtars.py <world> : the roadway of what stands on ground of its own (the estate's Vạn Bảo: asphalt.webp; Liễu Giai, Đội Cấn: asph2.webp) in the same smooth pale asphalt as the city's (groundstreet.py, cell 0), so that no seam shows where one runs into the other.
Their shapes lay a colour over the picture (#dadad8, #c4c1bb): the picture is as much paler"""
import sys, numpy as np, cv2
S = 1024; W = sys.argv[1].rstrip('/') + '/'; enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055); lin = lambda h: np.where((c := np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])) <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def noise(lo, hi, seed, p=1.):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); y, x = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(x, y); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
clip = lambda a, lo=0., hi=1.: np.clip(a, lo, hi); st = noise(100, 260, 11, 0.); m = 1 + .045 * noise(80, 290, 1, .1) + .022 * noise(26, 100, 2, .5) + .010 * noise(6, 22, 3) + .20 * clip((st - 1.15) * 1.6) - .20 * clip((-st - 1.25) * 1.6); m *= 1 - .28 * clip(1 - np.abs(noise(2, 11, 21, 1.5)) * 90) * (noise(1, 3, 22) > .95)
for f, over in (('asphalt', '#dadad8'), ('asph2', '#c4c1bb')): cv2.imwrite(W + f + '.webp', (enc(clip((lin('#777673') / lin(over))[None, None] * m[..., None]))[..., ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])
