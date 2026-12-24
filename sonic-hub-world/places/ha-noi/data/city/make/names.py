"""python3 names.py : every street and alley of the squares by its name, with where one is put down in it: on its walk (or in the middle of an alley), looking along it → ../kit/names.json: [[name, x, z, heading], …]. A name that
several streets far from each other share (Ngõ Trại Cá …) comes once for each. What lies close to a house or a wall is moved to the open by the page itself (city.js: walk.nearest)"""
import json, pickle, os, numpy as np, ground as G
from scipy.cluster.hierarchy import fcluster, linkage
def main():
    F = pickle.load(open('../out/fronts.pkl', 'rb')); W = F['ways']; by = {}; o = []
    for i, w in enumerate(W):
        if w['name'] and not w['bridge'] and not w['tunnel'] and '_link' not in w['cls'] and len(F['q'][i]) > 8 and np.abs(w['p']).max() < 7500: by.setdefault(w['name'].strip(), []).append(i)
    for nm, L in by.items():
        c = np.array([F['q'][i][len(F['q'][i]) // 2] for i in L]); g = fcluster(linkage(c, 'single'), 1100., 'distance') if len(L) > 1 else np.array([1])
        for k in np.unique(g):
            S = [L[j] for j in np.flatnonzero(g == k)]; m = np.average(np.array([F['q'][i][len(F['q'][i]) // 2] for i in S]), 0, [len(F['q'][i]) for i in S]); i = min(S, key=lambda i: np.hypot(*(F['q'][i] - m).T).min() - min(len(F['q'][i]), 200) * .4); q, t = F['q'][i], F['t'][i]; j = int(np.clip(np.argmin(np.hypot(*(q - m).T)), 5, len(q) - 6)); hw, a, b = G.widths(W[i], F['L'][i], F['R'][i])
            n = np.array([-t[j][1], t[j][0]]); r = None if b is None else float(b[j]); p = q[j] + n * (0 if r is None or r - hw < 1.2 else min(hw + 1.3, (hw + r) / 2)); o.append([nm, round(float(p[0]), 1), round(float(p[1]), 1), round(float(np.degrees(np.arctan2(t[j][0], -t[j][1])) % 360))])
    o.sort(key=lambda r: (r[0], r[1])); json.dump(o, open('../kit/names.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(o), 'names', os.path.getsize('../kit/names.json') // 1000, 'kB', sum(r[0].startswith(('Ngõ', 'Ngách', 'Hẻm')) for r in o), 'of them alleys')
if __name__ == '__main__': main()
