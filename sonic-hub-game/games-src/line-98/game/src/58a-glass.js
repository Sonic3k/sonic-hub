look({
  key: 'glass', name: 'Glass',
  pal: ['#b8001c', '#ff8a00', '#f7e22a', '#0a8c3e', '#0e46cc', '#a81cc8', '#e9eef0'],
  ink: '#24140a', faint: '#38230f', back: '#fbe9c8', go: '#ecd2a4', edge: '#dccbb0', type: "Glass", glow: .07,
  // small, hard and clear: the partials of a struck glass ball, and the walnut under it
  voice: {
    root: 587.33, wet: .22, note: { parts: [[1, .62, .42], [2.32, .20, .20], [4.25, .16, .10], [6.63, .08, .05]], knock: [.10, 7000, .006], long: 1.6 },
    touch: { hz: 3650, gain: .20, parts: [[1, .5, .016], [1.47, .35, .011], [2.09, .25, .008]], knock: [.35, 9000, .004] },
    land: { hz: 205, gain: .34, parts: [[1, .7, .050], [2.41, .35, .028], [4.9, .16, .014], [17.2, .16, .010]], knock: [.30, 2600, .008] },
    no: { hz: 128, gain: .42, parts: [[1, .8, .07], [2.2, .3, .04]], knock: [.2, 900, .02] },
  },
});
