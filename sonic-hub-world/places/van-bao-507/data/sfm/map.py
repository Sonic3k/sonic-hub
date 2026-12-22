import pycolmap,sys,time,os
d,imgs,how=sys.argv[1],sys.argv[2],sys.argv[3]; t=time.time(); out=f'{d}/{how}'; os.makedirs(out,exist_ok=True)
if how=='glob':
    o=pycolmap.GlobalPipelineOptions(); 
    try: o.num_threads=2
    except Exception: pass
    R=pycolmap.global_mapping(d+'/db.db',imgs,out,o)
else:
    o=pycolmap.IncrementalPipelineOptions(); o.ba_refine_focal_length=False; o.ba_refine_extra_params=False; o.ba_refine_principal_point=False; o.min_model_size=12; o.max_num_models=40; o.multiple_models=True
    for k,v in dict(ba_global_frames_ratio=1.25,ba_global_points_ratio=1.25,ba_global_max_num_iterations=25,ba_local_max_num_iterations=15,num_threads=2).items():
        try: setattr(o,k,v)
        except Exception as e: print(k,e)
    R=pycolmap.incremental_mapping(d+'/db.db',imgs,out,o)
print('%.0f s'%(time.time()-t))
for k,r in R.items():
    n=sorted(int(i.name.split('.')[0]) for i in r.images.values() if i.has_pose); print(k,r.num_reg_images(),r.num_points3D(),n[0],n[-1],'%.2f px'%r.compute_mean_reprojection_error()); r.write(f'{out}/{k}') if os.path.isdir(f'{out}/{k}') or not os.makedirs(f'{out}/{k}') else 0
