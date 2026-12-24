"""python3 st_all.py [squares [folder]] : everything street.js reads, for every square that tiles.py made (default ../cityall): the shapes and their pictures (st_kit.py), then what stands where (signs.py) → ../kit/{street-kit.bin,street.json,street.webp,street.bin},
and a copy of the four in the folder the page fetches its squares from (default ../cityfull). To be run after tiles.py and pack.py: it reads the squares, ../out/roads.pkl, ../out/fronts.pkl and the modules of mods.py, and the numbers in street.bin go with those squares' own pieces of way."""
import os, shutil, sys, st_kit, signs
FILES = ('street-kit.bin', 'street.json', 'street.webp', 'street.bin')
def main(src='../cityall', to='../cityfull'):
    st_kit.main(); signs.main(src)
    for f in FILES: shutil.copyfile('../kit/' + f, f'{to}/{f}'); print(f, round(os.path.getsize(f'{to}/{f}') / 1e3, 1), 'kB →', to)
if __name__ == '__main__': main(*sys.argv[1:])
