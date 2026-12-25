"""matnhin.py <hour> …: how far an eye opens in each room (bake.py: EYES, TOI), found again and written into the heads of vm-<hour>.glow; the light in them stays as it is"""
import sys, json, gzip, struct; from bake import *
def head(f): b = gzip.open(f, 'rb').read(); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n]), b[8 + n:]
if __name__ == '__main__':
    [M.setdefault(k, dict(color='#ffffff', rough=r, **({'metal': .55} if k[:5] == 'g_kim' else {}), **({'two': True} if k[-1] == '2' else {}))) for a, r in (('g_tho', .88), ('g_bong', .40), ('g_kim', .42)) for k in (a, a + '2')]
    m = SETS['vm'](); W, H, sc = W0['vm']; pl = Place(m, M, '/home/claude/vm/make/tex', W, H, sc, near=.0012, zone=zone); oth = [SETS[n]() for n in WITH['vm']] + list(pickle.load(open('/home/claude/vm/make/quanh.pkl', 'rb')))
    for h in sys.argv[1:]:
        q = light.hour(h, True); L = sum((lampsof(x, DEN[h]) for x in (m, *oth)), []) + (pho.forTracer(RINGS) if h == 'toi' else []); g = np.array(WB[h], np.float32) * GAIN[h]; pl.scene(q['sun'], q['sky'], L, (), 0, others=oth); e = eyes(pl.sc, g); f = f'{OUT}/vm-{h}.glow'; k, b = head(f); was = k['eye']
        for n, v in e['eye'].items(): print(h, f'{n:11}', was.get(n), '->', v, flush=True)
        k.update(e); j = json.dumps(k, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8); open(f, 'wb').write(gzip.compress(b'GLOW' + struct.pack('<I', len(j)) + j + b, 9, mtime=0))
