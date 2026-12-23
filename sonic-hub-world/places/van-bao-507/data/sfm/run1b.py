import pycolmap,sys,time,os
d,imgs=sys.argv[1],sys.argv[2]; os.makedirs(d,exist_ok=True); db=d+'/db.db'
t=time.time(); say=lambda *a: print('%7.1f'%(time.time()-t),*a,flush=True)
if os.path.exists(db): os.remove(db)
ro=pycolmap.ImageReaderOptions(); ro.camera_model='OPENCV'; ro.camera_params='1036,1036,640,360,0,0,0,0'
eo=pycolmap.FeatureExtractionOptions(); eo.sift.max_num_features=5000; eo.sift.peak_threshold=0.0035; eo.num_threads=1
pycolmap.extract_features(db,imgs,camera_mode=pycolmap.CameraMode.SINGLE,reader_options=ro,extraction_options=eo); say('features')
po=pycolmap.SequentialPairingOptions(); po.overlap=10; po.quadratic_overlap=True; po.loop_detection=False
mo=pycolmap.FeatureMatchingOptions(); mo.num_threads=1
pycolmap.match_sequential(db,matching_options=mo,pairing_options=po); say('matched')
