"""Where things are: the kit and the tracer are the Vạn Bảo flat's (places/van-bao-507/data: README there says how to build the tracer, and that
/home/claude/vb is its working folder); this place's own working folder is /home/claude/ft, not in the repository."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = '/home/claude/ft'; TEX = WORK + '/make/tex'; OUT = WORK + '/out'
sys.path[:0] = [HERE, os.path.normpath(HERE + '/../../../van-bao-507/data/make')]
for d in (TEX, OUT): os.makedirs(d, exist_ok=True)
