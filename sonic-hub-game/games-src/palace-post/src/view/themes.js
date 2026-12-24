/* The hour, the weather and the soil of every place. sky: overhead, middle, horizon · sun: where from, colour, how strong ·
   fill: light from above and from the ground · air: colour of the distance, towards the sun, low down · fog: from how far,
   how thick. */
export const THEMES = {
  coast: { sky: ['#2f8fdc', '#9fd8f3', '#fff0cc'], sun: [[-0.55, 0.72, 0.62], '#fff0cf', 3.0], fill: ['#cfe9ff', '#e6d8a8', 1.35], air: ['#cfe9f5', '#fff0d0', '#eef5ea'], fog: [42, 0.0085], rim: '#d8efff', land: { grass: ['#6fae3a', '#b7dc58'], soil: ['#e0b878', '#a8734a'], stone: '#f0dcb4' }, hill: { grass: ['#3f8f4c', '#93c65c'], rock: ['#dcc19a', '#a08468'] }, far: [{ z: -90, h: 15, c: { grass: ['#5c9f6e', '#8fc78a'], rock: ['#9db7a4', '#6f8f94'] } }, { z: -190, h: 38, c: { grass: ['#7fb0a8', '#a8cfc0'], rock: ['#a9c3c4', '#8aa9b8'] } }], water: { deep: '#0f6f9c', shoal: '#45c9c2', foam: '#ffffff' }, clouds: { n: 16, y: [14, 40], z: [-260, -110], s: [16, 34], lit: '#ffffff', shade: '#a9cbe6' }, birds: 5, grade: { expo: 0.98, sat: 1.1, con: 0.28, bloom: 0.5, vig: 0.4 } },
};
export const themeOf = k => THEMES[k] || THEMES.coast;
