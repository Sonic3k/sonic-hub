"""python3 page.py: what the walker's plan (plan.js) takes from the same numbers as the shapes → land.js: the ground's height on a net of 1.5 m, where the paving ends, the lawns, the closed lawn's fence, the beds"""
import os, sys, json, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import ground as G, plan as P
x0, z0, c, nx, nz = -54., -174., 1.5, 67, 139; ROAD = G.Polygon(G.road()).buffer(0).difference(G.Polygon(G.ISLAND).buffer(0)); WIDE = G.FIRM.buffer(2.2)
def ground(x, z):
    """as it is drawn: the paving's height as far as the paving goes and a net's width beyond it (not the slope that falls away there), the road a hand lower"""
    p = G.shapely.Point(x, z); return (float(G.hp(x, z)) if WIDE.contains(p) else float(G.h(x, z))) - (.10 if ROAD.contains(p) else 0.)
Y = [[int(round(ground(x0 + c * i, z0 + c * j) * 100)) for i in range(nx)] for j in range(nz)]; r = lambda L: [[round(float(x), 2), round(float(z), 2)] for x, z in L]
J = lambda v: json.dumps(v, separators=(',', ':'))
open(os.path.join(HERE, '../land.js'), 'w').write('/* Written by data/page.py from the numbers the shapes are made of. LAND: the height of the ground over the lawn, cm, every 1.5 m (laser survey of 2016, U.S. Geological Survey, public domain). */\n'
    f'export const LAND = {{ x0: {x0:g}, z0: {z0:g}, c: {c:g}, nx: {nx}, y: {J(sum(Y, []))} }};\nexport const EDGE = {J(r(G.edge()))};\nexport const CLOSED = {J(r(P.lawns()["w"]))};\nexport const BEDS = {J([[round(v, 2) for v in b] for b in P.BEDS])};\n')
print(os.path.getsize(os.path.join(HERE, '../land.js')) // 1024, 'KB')
