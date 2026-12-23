/* What moves in the flat: fans, the fish in their tank, the pendulum, the hands of the clocks — and what was there in some
   of a set's years only. These parts come with the shapes (engine/glow.js: nodes), each with what it is; this only turns them. */
export function liven(set) {
  const N = set.nodes.map(g => ({ g, q: g.userData.node, home: g.position.clone(), ph: Math.random() * 6 })), of = k => N.filter(n => n.q.kind === k);
  const fans = of('fan'), hands = of('hand'), swing = of('pendulum'), fish = of('fish');
  let hh = 18, mm = 5, clock = 0;
  /* a part's own frame, as it was laid down: turned about its own z */
  const turn = (n, a) => { const f = n.q.frame, x = [f[0][2], f[1][2], f[2][2]]; n.g.quaternion.setFromAxisAngle({ x: x[0], y: x[1], z: x[2] }, a); };
  return {
    setClocks(h, m) { hh = h; mm = m; for (const n of hands) turn(n, -(n.q.turn === 12 ? ((hh % 12) + mm / 60) / 12 : mm / 60) * Math.PI * 2); },
    /** the year shown: a part of kind `only` stands from its year `since` to its year `until` */
    setYear(y) { for (const n of of('only')) n.g.visible = !(n.q.since > y) && !(n.q.until < y); },
    /** which fans are on: { name: turns a second } */
    animate(dt, fansOn) {
      clock += dt; for (const n of fans) { const v = fansOn[n.q.name] ?? 0; n.a = (n.a || 0) + dt * v * Math.PI * 2; turn(n, -n.a); }
      for (const n of swing) turn(n, Math.sin(clock * 5.2) * 0.12);
      for (const n of fish) {
        const [x0, y0, z0, x1, y1, z1] = n.q.box, f = n.q.frame, u = (clock * (0.035 + 0.011 * (n.ph % 3)) + n.ph) % 2, k = u < 1 ? u : 2 - u, e = k * k * (3 - 2 * k), lx = x0 + (x1 - x0) * e, ly = y0 + (y1 - y0) * (0.5 + 0.5 * Math.sin(clock * 0.23 + n.ph * 2)), lz = z0 + (z1 - z0) * (0.5 + 0.5 * Math.sin(clock * 0.41 + n.ph));
        const o = n.q.org, d = [lx - o[0], ly - o[1], lz - o[2]]; n.g.position.set(n.home.x + f[0][0] * d[0] + f[0][1] * d[1] + f[0][2] * d[2], n.home.y + f[1][0] * d[0] + f[1][1] * d[1] + f[1][2] * d[2], n.home.z + f[2][0] * d[0] + f[2][1] * d[1] + f[2][2] * d[2]);
        n.g.quaternion.setFromAxisAngle({ x: 0, y: 1, z: 0 }, (u < 1 ? Math.PI : 0) + Math.sin(clock * 7 + n.ph) * 0.12);
      }
    },
  };
}
