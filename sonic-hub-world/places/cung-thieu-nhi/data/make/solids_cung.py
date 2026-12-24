"""python3 solids_cung.py [plan.png] : writes ../../solids.js from the model (cung.py)"""
import sys; from cung import *; import bakeset
bakeset.solids(made, PH, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'solids.js'), 'data/make/solids_cung.py', sys.argv[1] if len(sys.argv) > 1 else None, (0, DOWN))
