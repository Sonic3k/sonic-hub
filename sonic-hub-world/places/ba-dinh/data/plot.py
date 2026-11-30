#!/usr/bin/env python3
"""Draws the baked squares (../world) as a map, to see what the page will build: python3 plot.py out.png [x0 x1 z0 z1]
Roads grey (lanes lighter), walks pale, medians green, houses from the map brown and made-up ones orange, trees as
green dots, poles and their wires black, the hand-built sites outlined in red."""
import json, os, sys, glob
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from city import SITES, offset

W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'world')
idx = json.load(open(os.path.join(W, 'index.json'))); T = idx['tile']
x0, x1, z0, z1 = map(float, sys.argv[2:6]) if len(sys.argv) > 5 else idx['bounds']
fig, ax = plt.subplots(figsize=(14, 14 * (z1 - z0) / (x1 - x0)), dpi=110)
def pts(k, a):
    ox, oz = k[0] * T, k[1] * T
    return [(ox + a[i] / 10, oz + a[i + 1] / 10) for i in range(0, len(a) - 1, 2)]
def ribbon(p, hw, **kw):
    if len(p) < 2: return
    l = offset(p, -hw); r = offset(p, hw)
    ax.add_patch(Polygon(l + r[::-1], closed=True, **kw))
for f in glob.glob(os.path.join(W, 'tiles', '*.json')):
    k = tuple(map(int, os.path.basename(f)[:-5].split('_'))); d = json.load(open(f))
    if k[0] * T > x1 or (k[0] + 1) * T < x0 or k[1] * T > z1 or (k[1] + 1) * T < z0: continue
    for a in d.get('a', []): ax.add_patch(Polygon(pts(k, a[1:]), closed=True, fc=['#cfe3b8', '#d9d4c8', '#efe0a8', '#9cc3dc', '#d8c8a8'][a[0]], ec='none', zorder=0))
    for r in d.get('r', []): ribbon(pts(k, r[2:]), r[0] / 10, fc=['#6d6d6d', '#a9a59b', '#c9c3b5', '#c9c3b5'][r[1]], ec='none', zorder=1)
    for w in d.get('w', []): ribbon(pts(k, w[1:]), w[0] / 10, fc='#e2d6c4', ec='#8d8270', lw=0.2, zorder=2)
    for m in d.get('d', []): ribbon(pts(k, m[1:]), m[0] / 10, fc='#7fb069', ec='none', zorder=2)
    for m in d.get('m', []):
        p = pts(k, m[1:]); xs, zs = zip(*p); ax.plot(xs, zs, color='#ffffff', lw=0.6 if m[0] != 2 else 2.2, ls='--' if m[0] == 0 else '-', zorder=3)
    for b in d.get('b', []):
        ax.add_patch(Polygon(pts(k, b[4:]), closed=True, fc='#f0a050' if b[3] == 1 else ['#b39b85', '#8f8f9a', '#7aa0c8', '#9aa6b8', '#c97a5a', '#e8c86a', '#c0504d', '#bbbbbb', '#999999'][b[1]], ec='#4a3a2a', lw=0.25, zorder=4))
    for t in d.get('t', []): ax.add_patch(plt.Circle((k[0] * T + t[0] / 10, k[1] * T + t[1] / 10), t[2] / 10, fc='#3f7f3a', ec='none', alpha=0.55, zorder=5))
    for p in d.get('p', []):
        q = pts(k, p); xs, zs = zip(*q); ax.plot(xs, zs, color='#222', lw=0.4, zorder=6); ax.plot(xs, zs, 'k.', ms=2, zorder=6)
for s in SITES.values():
    for b in s['boxes']: ax.add_patch(Polygon(b, closed=True, fc='none', ec='red', lw=1.2, zorder=7))
ax.set_xlim(x0, x1); ax.set_ylim(z1, z0); ax.set_aspect('equal'); ax.grid(alpha=0.25)
plt.savefig(sys.argv[1], bbox_inches='tight'); print(sys.argv[1])
