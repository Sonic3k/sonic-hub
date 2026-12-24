"""python3 hallmap.py name a b step: the film from a to b seconds as one model of its own (pycolmap), every step-th frame, the sharper of each pair → h/<name>/"""
import pycolmap, os, sys, time, shutil, cv2, numpy as np
name, a, b, st = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); d = 'h/' + name; img = d + '/img'; shutil.rmtree(d, ignore_errors=True); os.makedirs(img); t0 = time.time(); say = lambda *q: print('%6.0f' % (time.time() - t0), *q, flush=True)
c = cv2.VideoCapture('/home/claude/vb/vid/MVI_3110.MOV'); i0, i1 = int(a * 29.97), int(b * 29.97); c.set(cv2.CAP_PROP_POS_FRAMES, i0); best = None; n = 0
for i in range(i0, i1):
    ok, f = c.read()
    if not ok: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); q = cv2.Laplacian(cv2.resize(g, (640, 360), interpolation=cv2.INTER_AREA), cv2.CV_64F).var()
    if best is None or q > best[0]: best = (q, i, f)
    if (i - i0) % st == st - 1: cv2.imwrite(f'{img}/{best[1]:05d}.jpg', best[2], [1, 95]); best = None; n += 1
say(n, 'frames'); db = d + '/db.db'
ro = pycolmap.ImageReaderOptions(); ro.camera_model = 'OPENCV'; ro.camera_params = '1074.8171,1076.7262,640,360,-0.0370295,0.0303929,0.0012326,-0.0000578'
eo = pycolmap.FeatureExtractionOptions(); eo.sift.max_num_features = 6000; eo.sift.peak_threshold = 0.0025; eo.num_threads = 2; pycolmap.extract_features(db, img, camera_mode=pycolmap.CameraMode.SINGLE, reader_options=ro, extraction_options=eo); say('features')
mo = pycolmap.FeatureMatchingOptions(); mo.num_threads = 2; po = pycolmap.SequentialPairingOptions(); po.overlap = 10; po.quadratic_overlap = True; po.loop_detection = False; pycolmap.match_sequential(db, matching_options=mo, pairing_options=po); say('matched')
o = pycolmap.IncrementalPipelineOptions(); o.ba_refine_focal_length = False; o.ba_refine_extra_params = False; o.ba_refine_principal_point = False; o.min_model_size = 8; o.max_num_models = 6; o.multiple_models = True; o.num_threads = 2; o.ba_global_frames_ratio = 1.2; o.ba_global_points_ratio = 1.2; o.ba_global_max_num_iterations = 30; o.mapper.init_min_tri_angle = 5; o.mapper.abs_pose_min_num_inliers = 25; o.mapper.filter_max_reproj_error = 3.
R = pycolmap.incremental_mapping(db, img, d, o); say('mapped')
for k, r in R.items(): n = sorted(int(i.name.split('.')[0]) / 29.97 for i in r.images.values() if i.has_pose); print(k, len(n), r.num_points3D(), '%.2f px' % r.compute_mean_reprojection_error(), round(n[0], 1), round(n[-1], 1), [round(q, 1) for q in n if 0][:3])
