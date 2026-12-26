"""python3 solids_house.py [plan.png] : writes ../../solids.js from the model (house_make.py)"""
import sys; from house_make import *; import bakeset
bakeset.solids(made, PH, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'solids.js'), 'data/make/solids_house.py', sys.argv[1] if len(sys.argv) > 1 else None, (0, UP, TP))
