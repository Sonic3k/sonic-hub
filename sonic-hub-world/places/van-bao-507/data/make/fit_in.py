"""python3 fit_in.py [spp]: what colour the things in the flat have: frames of the film against the modelled rooms seen from the same places, with the tubes as strong as such tubes are
(a 36 watt tube: about 7 times what the first look gave it). Every frame is set to the walls it shows; what is left over between film and model is the paint's own error"""
import sys, pickle, time; sys.path.insert(0, '/home/claude/vb/sfm')
import light, block32 as B; from flatall import *; from glowpack import *; import mats, see3, see2; from see import vframe; M = mats.M
T = dict(R1=64.4, R2=70.9, R3=79.0, S3=283.6, H1=16, H2=4, B=122.6, A=110.6, E=291.6, K1=127.6, K2=131.9, K3=150.2); W, H = 480, 270
LAMP = dict(tube=T_ * 3.5, tubeb=T_ * 3.5, tubeg=T_ * 3.5, tubep=T_ * .4, screen=np.array([.5, .75, 1.]) * .02)
if __name__ == '__main__':
    spp = int(sys.argv[1]) if len(sys.argv) > 1 else 40; t0 = time.time(); OTH = [B.outside_all(2013).done(), B.fifth().done(), B.lower().done()]; m = flat('2013').done(); pl = Place(m, M, '/home/claude/vb/make/tex', 1024, 2048, 1, None); q = light.hour('chieu')
    ids = {}; P, TT, C_, nv = [], [], [], 0
    for x in (m, *OTH):
        K = np.round(x['K'][x['T'][:, 0]] * 255).astype(int); key = [(x['mats'][a], *k) for a, k in zip(x['M'], K)]; r = np.array([ids.setdefault(k, len(ids)) for k in key]); P.append(x['P']); TT.append(x['T'] + nv); C_.append(r); nv += len(x['P'])
    mt = [dict(alb=((i % 32) / 32 + .01, (i // 32 % 32) / 32 + .01, (i // 1024) / 32 + .01), flag=0) for i in range(len(ids))]
    for i, k in enumerate(ids):
        if M[k[0]].get('alpha') == 'cut' or (M[k[0]].get('opacity') is not None and not M[k[0]].get('shade')): mt[i]['flag'] = SKIP
    S = Scene(np.concatenate(P), np.concatenate(TT), np.concatenate(C_), np.zeros((nv, 2)), mt, (), sky=np.ones((2, 4, 3))); names = list(ids); out = {}; cams = {n: see3.cam(n, W / 1280) for n in T}; V = {}
    for n, c in cams.items(): o, al, nn, z = S.image(np.array(c['eye'], float), c['R'], c['f'], W, H, None, 1, 1); g = np.round((al - .01) * 32).astype(int); V[n] = g[..., 0] + g[..., 1] * 32 + g[..., 2] * 1024, nn      # (one scene is open at a time: who is seen first, the light after)
    pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMP) for x in (m, *OTH)), []), portals(), .5, others=OTH)
    for n, c in cams.items():
        fr = cv2.resize(vframe(3109, T[n]), (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1]; im, alb, _, _ = pl.sc.image(np.array(c['eye'], float), c['R'], c['f'], W, H, None, spp, 6); out[n] = dict(id=V[n][0], im=denoise(im, alb, V[n][1]), fr=fr, alb=alb); print(n, round(time.time() - t0), flush=True)
    pickle.dump(dict(names=names, out=out), open('/home/claude/vb/fit/in.pkl', 'wb'))
