export default { n: 11, name: "Cannon Road", theme: 'road', pace: 1, main: 303, strips: [`
width 82
start 3.9 0 door
letter 59 9
castle 4.4
g 0 13
g 15 16
e cannon 15 0
g 19 20
g 21 28
e cannon 26 0 h=3
e wtort 24 1
o 14 7 3
g 32 40
b 32 3 BB
b 26 7 ?M?
e pot 36 0
e pot 38 0
pipe p1 40 2
g 40 47
e helm 45 0
g 48 54
st 49 5 1
e helm 52 3
b 54 3 ??
b 57 3 ??
b 55 6 LL
b 58 6 LL
g 55 63
e tortp 58 0
g 66 77
pipe p2 66 3
e crow 73 0
o 72 6 3
g 81 82
mt 54.3 5.6 46.1 67.3`, `
width 82
chk 38
letter 51 9
g 0 12
o 4 5 3
pipe p3 10 3
g 15 24
e tortp 20 0
b 20 3 ??
b 23 3 ??
b 20 6 LL
b 23 6 LL
g 26 30
st 26 4 -1
g 31 40
e helm 33 0
pipe p4 35 1
g 40 45
e pot 40 0
e pot 42 0
b 43 3 BB
b 50 6 ???
g 49 58
e cannon 50 0 h=3
e wtort 56 1
g 59 60
g 62 63
e cannon 62 0
g 65 75
e crow 68 0
b 74 0 #/#/#
o 61 6 3
g 78 82
e tort 80 0
o 78 5 3`, `
width 82
chk 56
letter 43 8
g 0 4
b 3 0 #/#
pipe down 5 3 base=-4 to=in col=1
g 8 17
b 8 0 #/#
o 4 7 4
e pot 12 0
g 20 32
e cannon 20 0
e crow 27 0
o 27 4 2
g 33 34
e cannon 33 0 h=3
g 38 40
b 33 5 ?
b 42 2 ##
pipe p6 42 5 base=3
e wtort 42 1
g 40 54
pipe out 47 1 col=1
e helm 51 0
b 53 0 #/#
g 55 61
e tortp 58 0
g 62 63
e cannon 62 0
g 66 74
e pot 70 0
e cannon 73 0 h=3
g 75 82
e tort 79 0
b 62 4 U
b 78 3 C
o 73 6 3`, `
width 57
exit walk
g 0 5
e pot 3 0
g 6 13
g 16 24
b 17 0 #/#
b 23 0 #/#
e helm 21 0
b 20 3 ?
b 20 6 ?
g 28 39
o 28 0 2
b 28 3 BBBB
st 37 3 1
e crow 37 2
g 43 44
g 46 57
palm 51.6
box 12 48 3`, `
width 28
zone cellar 0 28 -1 13
w 0 1 0 13
w 27 28 0 13
g 1 27 0 cellar
w 0 28 12 13
pipe in 2 9 dir=d base=12
b 7 3 ##
b 11 3 .########/........#/........#/#ooooo..#/#ooooooo#/#ooooooo#/#########B
b 22 6 ##C
o 7 0 3
pipe back 24 2 to=out col=1`] };
