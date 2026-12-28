"""Crowns for the tracer alone: a cloud of leaves over a trunk, as thick as the city's own trees are, so that the ground under them gets as little of the sky as it should (the leaves one sees, and the shadow they throw, are the city's: engine/city/shade.js)"""
import math, numpy as np
FORM = {'bang-lang': (.62, .30, .5), 'phuong': (.85, .42, .42), 'xa-cu': (.62, .40, .62), 'sao-den': (.34, .36, .62), 'muong': (.70, .42, .48), 'bang': (.72, .30, .5), 'da': (.75, .34, .62), 'nhan': (.62, .34, .56), 'sau': (.55, .34, .6), 'bang-non': (.4, .4, .4), 'cau': (.3, .75, .22), 'dai': (.8, .35, .5), 'lieu': (.62, .28, .62)}      # how wide its crown is (of its height), where it begins, how deep it is
def crowns(k, trees, seed=3, leaf=.42):
    g = np.random.default_rng(seed)
    for x, z, kind, h in trees:
        w, a, d = FORM.get(kind, (.6, .35, .55)); r = h * w / 2; y0 = h * a; c = np.array([x, y0 + h * d / 2, z]); R = np.array([r, h * d / 2, r]); n = int(2.6 * (4 * math.pi * r * r * .75) / (leaf * leaf)); u = g.normal(0, 1, (n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; p = c + u * R * (g.random(n) ** .45)[:, None]
        e = g.normal(0, 1, (n, 3)); e[:, 1] *= .35; e /= np.linalg.norm(e, axis=1)[:, None]; f = np.cross(e, u + g.normal(0, .5, (n, 3))); f /= np.linalg.norm(f, axis=1)[:, None]; s = leaf / 2; P = np.stack([p - e * s - f * s, p + e * s - f * s, p + e * s + f * s, p - e * s + f * s], 1).reshape(-1, 3); N = np.repeat(np.cross(e, f), 4, 0); i = np.arange(n) * 4
        k.add(P, N, np.zeros((len(P), 2)), np.concatenate([np.stack([i, i + 1, i + 2], 1), np.stack([i, i + 2, i + 3], 1)]), 'tan', None, 0); k.cyl((x, 0, z), (x, y0 + h * d * .4, z), .09 + h * .012, 'mt#6f6252', n=6, caps=False)
