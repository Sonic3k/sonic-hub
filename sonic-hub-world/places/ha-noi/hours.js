/* What the open sky gives over the estate at the three hours it is shown at (places/van-bao-507/data/make/light.py), read off its own lit world: light over π on a
   face that looks up, north, east, south, west (the frame's own), the sun's way and what it gives squarely, over π too, with what the lit walls round about add to it (data/city/make/lightfit.py: the
   city's quick light laid beside the estate's traced one); `gain` is the scale those pages are written in;
   `open`: how much further the eye opens than the light on the ground alone would have it (measured on thirty views with web2's eyefit: a good part of the way to the rule of bake_out.py's eyes)
   `grey`, `wet`: the same hour under a closed sky (bo-ho/days.js: weather), reckoned, not traced: no sun, a white light from everywhere above, about half of what a clear morning gives the ground; `damp`: how wet that ground is */
const grey = (gain, up, side) => { const v = side.map((c, i) => c * up[i]); return { gain, up, n: v, e: v, s: v, w: v, sun: { dir: [0, 1, 0], rgb: [0, 0, 0] }, open: 1.5 }; };
const MORNING = grey(22, [0.60, 0.625, 0.655], [0.46, 0.46, 0.47]), EVENING = grey(34, [0.36, 0.375, 0.405], [0.46, 0.46, 0.47]);
export const HOURS = {
  sang: { gain: 22, up: [0.322, 0.495, 0.747], n: [0.275, 0.336, 0.409], e: [0.283, 0.342, 0.413], s: [0.18, 0.26, 0.36], w: [0.18, 0.26, 0.36], sun: { dir: [0.625, 0.53, -0.573], rgb: [2.0, 1.77, 1.38] }, glow: 0, open: 1.4, fog: '#cdd9e4', grey: MORNING, wet: { ...MORNING, damp: 0.85 } },
  chieu: { gain: 34, up: [0.491, 0.554, 0.716], n: [0.263, 0.293, 0.356], e: [0.154, 0.206, 0.296], s: [0.326, 0.342, 0.389], w: [0.801, 0.714, 0.642], sun: { dir: [-0.991, 0.098, 0.095], rgb: [1.19, 0.94, 0.63] }, glow: 0, open: 1.4, fog: '#d3d6da', grey: EVENING, wet: { ...EVENING, damp: 0.85 } },
  toi: { gain: 60, up: [0.0012, 0.0011, 0.0013], n: [0.0012, 0.0011, 0.0012], e: [0.0012, 0.0011, 0.0012], s: [0.0012, 0.0011, 0.0012], w: [0.0012, 0.0011, 0.0012], lamp: [0.034, 0.021, 0.009], glow: 0.012, open: 1.5, fog: '#33303c' },
};
