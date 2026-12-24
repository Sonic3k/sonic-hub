/* What moves in the flat: the clock's hands, the pendulum of the clock of 2017, the fairy lights on the first Tết's peach tree. The parts come with the shapes (engine/glow.js: nodes). */
const CLOCK = { sang: [7, 45], chieu: [18, 5], toi: [21, 0] };
export function liven(set, phase) {
  const N = set.nodes.map(g => ({ g, q: g.userData.node })), hands = N.filter(n => n.q.kind === 'hand'), swing = N.filter(n => n.q.kind === 'pendulum'), fairy = set.mats.filter(m => /^f[bvg]$/.test(m.name)); let clock = 0, hour = 'chieu';
  /* a part's own frame, as it was laid down: turned about its own z */
  const turn = (n, a) => { const f = n.q.frame; n.g.quaternion.setFromAxisAngle({ x: f[0][2], y: f[1][2], z: f[2][2] }, a); };
  return {
    setHour(id) { hour = id; const [h, m] = CLOCK[id] || CLOCK.chieu; for (const n of hands) turn(n, -(n.q.turn === 12 ? ((h % 12) + m / 60) / 12 : m / 60) * Math.PI * 2); },
    animate(dt) { clock += dt; for (const n of swing) turn(n, Math.sin(clock * 4.4) * 0.11); if (phase === 'moi') fairy.forEach((m, i) => { m.emissiveIntensity = (hour === 'toi' ? 4 : 1.2) * (0.35 + 0.65 * Math.max(0, Math.sin(clock * 1.7 + i * 2.1)) ** 2); }); },
  };
}
