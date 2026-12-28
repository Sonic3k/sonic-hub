"""python3 tt_ship.py <places/ha-noi/world/b> [set,set]: the school's sets, their light, its walk net and the pictures they wear, those no larger than a wall seen from the yard asks for. A picture that lies there already is another building's too and is left as it is"""
import sys, os, json, gzip, struct, shutil, cv2; sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']; import tt_bake
W = sys.argv[1]; S = sys.argv[2].split(',') if len(sys.argv) > 2 else [*tt_bake.SETS]; O = '/home/claude/tt/out'; pics, t = set(), 0
KEEP = dict(tt_vang=768, tt_san=1024, tt_thap=384, tt_da=768, tt_datdo=1024, tt_co=768, tt_vong=512, tt_mon=1280, tt_bien=1024, tt_thongbao=768, tt_banco=768, tt_treo=768, tt_bangvang=512, tt_khung=768, tt_cua=512, tt_bg08=1024, tt_bg11=1024, tt_bg01=1024, tt_gachbe=1000, tt_gachnho=512, tt_gachtuong=512, tt_sannuoc=768, tt_tranbe=768, tt_moc=576, tt_noiquy=768, tt_dongho=320, tt_so=384, tt_phuhuynh=768, tt_toe=192, tt_nuoi=1280, tt_son=512, tt_gachsan=768, tt_matban=768, tt_cotuong=512, tt_dongho2=320, tt_bat=768, tt_sango=1024, tt_buoc=384, tt_baihoc=768, tt_tin=768, tt_luoi=256, xvent=128, leafmass=512)
def read(f): b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n])
for n in S:
    h = read(f'{O}/{n}.glow'); pics |= {q[a] for q in h['mats'] for a in ('map', 'nmap', 'rmap', 'emap') if q.get(a)}
    for f in [f'{n}.glow'] + [f'{n}-{q}.{e}' for q in ('sang', 'chieu', 'toi') for e in ('glow', 'webp')]:
        if os.path.exists(f'{O}/{f}'): shutil.copy(f'{O}/{f}', W); t += os.path.getsize(f'{W}/{f}'); print(f, os.path.getsize(f'{W}/{f}') // 1024, 'kB')
shutil.copy(f'{O}/tt-di.bin', W); new = []; pics |= {'tt_nuoi'} if 'tt-boi' in S else set()      # (who is under the water: engine/city/pool.js asks for it, no shape wears it)
for p in sorted(pics):
    g = f'{W}/{p}.webp'
    if os.path.exists(g) and not p.startswith('tt_') and p not in KEEP: continue
    im = cv2.imread(f'/home/claude/tt/tex/{p}.webp', cv2.IMREAD_UNCHANGED); s = KEEP.get(p, 512) / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im; cv2.imwrite(g, im, [cv2.IMWRITE_WEBP_QUALITY, 82]); t += os.path.getsize(g); new.append(f'{p} {os.path.getsize(g) // 1024}')
print(round(t / 1e6, 2), 'MB; pictures', new)
