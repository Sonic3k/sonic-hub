"""python3 atlas_in.py : the places of the city (../data/atlas_hn.json, each spot tried on the squares: atlas_feet.mjs) → the atlas of the site (atlas/atlas.json), after the estate's own entry. Told as the site tells: no counts of his pictures, nobody's home"""
import json, re, sys; R = '/home/claude/hn/repo/sonic-hub-world/'
WHAT = {'trường tiểu học của anh; về thăm lại': 'trường tiểu học, về thăm lại', 'trường cấp 2 của anh; về thăm lại': 'trường cấp 2, về thăm lại', 'trường cấp 3 của anh': 'trường cấp 3', 'trường đại học của anh, học ở toà Detech': 'học đại học, toà Detech', 'toà nhà FPT nơi anh làm việc': 'chỗ làm, toà nhà FPT'}
q = lambda v: json.dumps(v, ensure_ascii=False)
def entry(p):
    o = [f'    {{\n      "id": {q(p["id"])}, "region": "ha-noi", "name": {q(p["name"])}, "short": {q(p["short"])}, "address": {q(p["address"])},\n      "kind": {q(p["kind"])}, "level": {p["level"]}, "site": {q(p.get("site"))},']
    if p.get('times'):
        T = [{k: v for k, v in dict(t, what=WHAT.get(t['what'], t['what'])).items() if k in ('from', 'to', 'what', 'guess')} for t in p['times']]; assert not any(re.search(r'\banh\b', t['what']) for t in T), (p['id'], T)
        o.append('      "times": [\n' + ',\n'.join('        ' + re.sub(r'^\{', '{ ', re.sub(r'\}$', ' }', q(t))) for t in T) + '\n      ],')
    o.append('      "spots": [\n' + ',\n'.join(f'        {{ "id": {q(s["id"])}, "name": {q(s["name"])}, "foot": {q([round(v, 1) for v in s["foot"][:2]] + [round(s["foot"][2])])}, "car": null, "src": {q(re.sub(r" \(out/fronts.pkl[^)]*\)", "", s["src"]))} }}' for s in p['spots']) + '\n      ],')
    o.append(f'      "src": {q("OpenStreetMap; times: the days of his pictures near there, parted where more than 200 days lie between two" if p.get("times") else "OpenStreetMap; he walked by there often, no picture says when")}\n    }}')
    return '\n'.join(o)
f = R + 'atlas/atlas.json'; t = open(f).read(); P = json.load(open('/home/claude/hn/data/atlas_hn.json')); assert not any(p['kind'] == 'nhà' or 'nang-huong' in p['id'] for p in P)
i = t.index('"id": "van-bao-507", "region": "ha-noi"'); d, k = 1, i
while d: c = t[k]; k += 1; d += (c == '{') - (c == '}')
j = t.index('    {\n      "id":', k)      # (from the end of the estate's entry to the next that is not of the city)
while '"region": "ha-noi"' in t[j:j + 200]: j = t.index('    {\n      "id":', j + 10)
t = t[:k] + ',\n' + ',\n'.join(entry(p) for p in P) + ',\n' + t[j:]
t = re.sub(r'(\{ "id": "ha-noi", "name": "Hà Nội", "short": "Hà Nội", "page": "ha-noi", "start": "2013-06-09")(, "stands": \{[^}]*\})?', r'\1, "stands": { "from": "2005", "to": "2013", "as": "2013-06" }', t)
A = json.loads(t); print(len([p for p in A['places'] if p['region'] == 'ha-noi']), 'places of Hà Nội,', len(A['places']), 'in all'); open(f, 'w').write(t)
