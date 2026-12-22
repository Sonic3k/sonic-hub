"""A baked South Bay world against another commit's, in one look (B0b, 22/12/2026; into the repo with B0c). No libraries, some 5 s.

    python3 tools/probe-rebase.py [--from <commit>] [--archive <osm-….tar.gz>] [<sonic-hub-world folder>]

--from: the commit whose world it is set against (default: origin/main); --archive: the kept copy of the map's 52 files, set
against data/osm/ here. What was LOST between two worlds is not this script's: tools/census.mjs falls."""
import sys, os, json, gzip, csv, tarfile, hashlib, subprocess, glob
a_ = sys.argv[1:]; opt = lambda k, d: (a_.pop(a_.index(k) + 1), a_.remove(k))[0] if k in a_ else d
REF, ARC = opt('--from', 'origin/main'), opt('--archive', None); D = os.path.abspath(a_[0] if a_ else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); P = D + '/places/south-bay/'; bad = 0
def ok(n, c, d=''):
    global bad; bad += not c; print('PASS' if c else 'FAIL', '·', n, '—', d)
old = lambda f: subprocess.run(['git', '-C', D, 'show', REF + ':sonic-hub-world/places/south-bay/' + f], capture_output=True, check=True).stdout
if ARC:
    with tarfile.open(ARC) as t: A = {m.name: hashlib.sha256(t.extractfile(m).read()).hexdigest() for m in t}
    C = {os.path.basename(f): hashlib.sha256(open(f, 'rb').read()).hexdigest() for f in glob.glob(P + 'data/osm/*.osm')}
    ok('the kept archive holds the map\'s 52 files; the cache here, if any, is the same', len(A) == 52 and (not C or A == C), '%d in the archive, %d in the cache' % (len(A), len(C)))
a, b = json.loads(old('world/index.json')), json.load(open(P + 'world/index.json')); ra, rb = json.loads(old('world/routes.json')), json.load(open(P + 'world/routes.json')); ia, ib = ({r['id'] for r in r_} for r_ in (ra, rb))
ok('no route offered there is missing here', not ia - ib, '%d there, %d here; missing %s, new %s; held %d → %d' % (len(ia), len(ib), sorted(ia - ib), sorted(ib - ia), len(a['held']), len(b['held'])))
R = list(csv.reader(gzip.open(P + 'data/frontage_table.csv.gz', 'rt'))); ids = {r[0].split('#')[0] for r in R[2:] if r}; S = json.load(open(P + 'data/frontage_seen.json')); ref = set(S['buildings']) | set(S['lots'])
ok('every building a seen row names is built', not (ref - ids), '%d ids, missing: %s' % (len(ref), sorted(ref - ids)))
fr = b['frontage'].get('fronts', {}); ok('every lot a seen row gives a front is laid, or was not laid there either', len(fr.get('laid', [])) >= a['frontage']['audit']['lot fronts: rows laid · map'], '%d laid, %d there; not laid: %s; by the walk beside the middle: %s; cut by a drive: %s' % (len(fr.get('laid', [])), a['frontage']['audit']['lot fronts: rows laid · map'], sorted(set(S['lots']) - set(fr.get('laid', []))), fr.get('beside_the_middle'), fr.get('cut_by_a_drive')))
Z = {**json.load(open(P + 'world/zones.json'))[0], **json.load(open(P + 'world/zones/anza.json'))}; ok("the walk zone holds the shops' block", bool(Z['block']), str(Z['block'])); f = hashlib.sha1()
for n in Z['tile_list']: f.update(n.encode() + open(P + 'world/tiles/' + n, 'rb').read())
ok('the zone was written from these tiles', f.hexdigest() == Z['tiles'], Z['tiles'][:12])
moved = [q for q in S['trees'] if 'B0b, 22/12' in q['src']]
def stands(q):
    i, j = int(q['at'][0] // 500), int(q['at'][1] // 500); return any(p[0] in (0, 1) and abs(p[1] / 10 + i * 500 - q['at'][0]) < 0.6 and abs(p[2] / 10 + j * 500 - q['at'][1]) < 0.6 for p in json.load(open(P + 'world/tiles/%d_%d.json' % (i, j)))['p'])
ok('the trees moved clear of the drives the map drew on 30/11/2026 stand', all(map(stands, moved)), '%d; not standing: %s' % (len(moved), [q['at'] for q in moved if not stands(q)]))
print('all passed' if not bad else '%d FAILED' % bad); sys.exit(bool(bad))
