"""python3 solids_kem.py [plan.png] : writes ../../solids.js from the model (kem.py)"""
import sys; from kem import *; import bakeset
bakeset.solids(made, PH, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'solids.js'), 'data/make/solids_kem.py', sys.argv[1] if len(sys.argv) > 1 else None)
