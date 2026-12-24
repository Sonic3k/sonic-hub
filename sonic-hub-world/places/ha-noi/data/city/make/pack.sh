#!/bin/sh
# pack.sh [folder]: the kit's files beside the squares, as the page looks for them (the folder: city, cityfull)
cd /home/claude/hn/kit && for f in kit.json kit.webp kit-mask.webp kit-night.webp kit.bin kit-light.webp kit-mats.webp boards.webp ground.webp trees.json trees.bin trees.webp trees-leaves.webp far.bin names.json; do [ -f $f ] && cp $f ../${1:-city}/; done; ls ../${1:-city} | tr '\n' ' '
