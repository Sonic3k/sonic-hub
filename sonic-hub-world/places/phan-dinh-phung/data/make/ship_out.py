"""python3 ship_out.py <folder of the bake> <places folder>: the school's outside, for the streets of Hà Nội (places/ha-noi/world/b/)"""
import sys, os, json, gzip, struct, shutil, glob
src, places = sys.argv[1:3]; W = places + '/ha-noi/world/b'; P = places + '/phan-dinh-phung/world'; os.makedirs(W, exist_ok=True); t = 0; pics = set()
def head(f): b = gzip.open(f).read(); return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
for a, b in (('oa', 'pdp'), ('ob', 'pdp-cu'), ('oc', 'pdp-dang'), ('od', 'pdp-moi')):
    for f in glob.glob(f'{src}/{a}.glow') + glob.glob(f'{src}/{a}-*.*'): n = os.path.basename(f).replace(a, b, 1); shutil.copy(f, f'{W}/{n}'); t += os.path.getsize(f)
    for m in head(f'{src}/{a}.glow')['mats']: pics |= {m[k] for k in ('map', 'nmap', 'rmap', 'emap') if m.get(k)}
miss = [p for p in sorted(pics) if not os.path.exists(f'{P}/{p}.webp')]
for p in miss: shutil.copy(f'/home/claude/sch/tex/{p}.webp', P)
print(round(t / 1e6, 2), 'MB in', W, '· pictures', len(pics), '· not worn inside:', miss)
