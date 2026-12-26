"""python3 tn_ship.py <places/ha-noi/world/b> [set,set]: the school's sets, their light, its walk net and the pictures they wear, those no larger than a wall seen from the yard asks for. A picture that lies there already is another building's too and is left as it is"""
import sys, os, json, gzip, struct, shutil, cv2; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']; import tn_bake
W = sys.argv[1]; S = sys.argv[2].split(',') if len(sys.argv) > 2 else [*tn_bake.SETS, 'sq-cong']; O = '/home/claude/tn/out'; pics, t = set(), 0
KEEP = dict(tn_dat=768, tn_san=768, tn_vang=768, tn_cam=768, tn_cong=768, tn_ngo=256, tn_chu=768, tn_le02=512, tn_le03=512, tn_le05=512, tn_so=512, tn_hoa=384, tn_xm=512, tn_bang=512, tn_den=1024, notice=256, spokes=256, wire=256, xvent=128, leafmass=512)
def read(f): b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n])
for n in S:
    h = read(f'{O}/{n}.glow'); pics |= {q[a] for q in h['mats'] for a in ('map', 'nmap', 'rmap', 'emap') if q.get(a)}
    for f in [f'{n}.glow'] + [f'{n}-{q}.{e}' for q in ('sang', 'chieu', 'toi') for e in ('glow', 'webp')]:
        if os.path.exists(f'{O}/{f}'): shutil.copy(f'{O}/{f}', W); t += os.path.getsize(f'{W}/{f}'); print(f, os.path.getsize(f'{W}/{f}') // 1024, 'kB')
shutil.copy(f'{O}/tn-di.bin', W); new = []
for p in sorted(pics):
    g = f'{W}/{p}.webp'
    if os.path.exists(g) and not p.startswith('tn_') and p not in KEEP: continue
    im = cv2.imread(f'/home/claude/tn/tex/{p}.webp', cv2.IMREAD_UNCHANGED); s = KEEP.get(p, 512) / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im; cv2.imwrite(g, im, [cv2.IMWRITE_WEBP_QUALITY, 82]); t += os.path.getsize(g); new.append(f'{p} {os.path.getsize(g) // 1024}')
print(round(t / 1e6, 2), 'MB; pictures', new)
