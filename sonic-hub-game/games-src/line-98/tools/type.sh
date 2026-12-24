#!/bin/sh
# The letters of the looks, cut down to the signs the game writes (needs npm, and fonttools with brotli for Python).
#   sh tools/type.sh      writes game/type/*.woff2, which are kept in the repo: building the game needs none of this
set -e; here="$(cd "$(dirname "$0")/.." && pwd)"; tmp="$(mktemp -d)"; cd "$tmp"; npm init -y >/dev/null
cut() { npm i --no-audit --no-fund --silent "@fontsource/$2@5"; pyftsubset "node_modules/@fontsource/$2/files/$2-latin-$3-normal.woff2" --unicodes="U+0020-007E,U+00D7,U+2019" --layout-features='kern,liga,lnum,tnum' --flavor=woff2 --output-file="$here/game/type/$1.woff2"; }
cut glass gabriela 400
cut billiards limelight 400
cut stone marcellus 400
cut ink mansalva 400
cut neon tilt-neon 400
cut planets michroma 400
cut chart b612 400
cut wool dynapuff 500
cut pixel dotgothic16 400
cut pool jost 700
npm i --no-audit --no-fund --silent dseg@0.46.0; pyftsubset node_modules/dseg/fonts/DSEG7-Classic/DSEG7Classic-Bold.ttf --unicodes="U+0030-0039" --flavor=woff2 --output-file="$here/game/type/led.woff2"
ls -l "$here/game/type"; rm -rf "$tmp"
