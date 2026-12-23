import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('fit_liv.py').read())
for p in ((345,250),(365,255),(487,265),(628,265),(790,270),(905,270),(500,232),(500,298),(500,322),(650,325),(650,232),(650,292)): print(p,F.hit('B',*p,0,5.5))
