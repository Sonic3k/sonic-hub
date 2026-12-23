import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('fit_liv.py').read())
H=lambda n,f,x,y,ax,v: print(n,f,F.hit(f,x,y,ax,v))
for p in ((1100,498),(1165,496),(1185,495)): H('table W edge','E',*p,1,.45)
for p in ((395,652),(530,610),(560,606)): H('table W edge','A',*p,1,.45)
H('box on corner table W','E',1112,425,1,.62); H('corner table S edge','E',1115,455,1,.47); H('corner table SE','E',1275,475,1,.47)
H('cushion','A',680,650,1,.45); H('small sofa N arm','A',510,575,1,.55); H('small sofa S arm','A',232,600,1,.55)
H('pier top','A',627,200,2,.07); H('tube W','A',870,65,2,.05)
