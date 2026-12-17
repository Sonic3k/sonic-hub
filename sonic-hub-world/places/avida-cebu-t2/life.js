/* What says somebody lives here: his shirts drying on wire hangers on the curtain rod by the window, the way he hung
   them there at night and in the early morning (IMG_5050 of 25/2/2021, IMG_5056 of 26/2) — the teal T-shirt in front,
   a black one behind, stirring a little in the air from the air conditioner; his backpack against the desk by the
   window, its blue straps on the floor (IMG_4537, IMG_4538); on the desk the clear plastic bag of odds and ends, a
   packet of crisps, a face mask (IMG_4522, IMG_4532, IMG_4538, IMG_2815). Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { Builder } from '../../engine/kit.js';
import { M, canvasTex } from '../../engine/tex.js';
import { soft, tube, cloth, waves } from './shapes.js';

const { W, ROD, DESK } = P;

/** the garments' outlines (a T-shirt, twice) on one picture: the teal one on the left half, the black on the right;
 *  across the garment from sleeve to sleeve, down from its shoulders (the picture's top) to its hem */
function garmentsTex() {
  return canvasTex(512, 256, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    const tee = (x0, col, dark) => {
      const W2 = w / 2, X = u => x0 + u * W2, Y = v => v * h;
      g.fillStyle = col; g.beginPath();
      g.moveTo(X(0.42), Y(0.0)); g.quadraticCurveTo(X(0.5), Y(0.07), X(0.58), Y(0.0));    // the neck
      g.lineTo(X(0.8), Y(0.03)); g.lineTo(X(1.0), Y(0.2)); g.lineTo(X(0.9), Y(0.33)); g.lineTo(X(0.79), Y(0.24));   // a sleeve
      g.lineTo(X(0.8), Y(0.99)); g.lineTo(X(0.2), Y(0.99)); g.lineTo(X(0.21), Y(0.24));    // down to the hem and up
      g.lineTo(X(0.1), Y(0.33)); g.lineTo(X(0.0), Y(0.2)); g.lineTo(X(0.2), Y(0.03)); g.closePath(); g.fill();
      g.strokeStyle = dark; g.lineWidth = 3;                                                // the seams: neck band, hem, sleeves' ends
      g.beginPath(); g.moveTo(X(0.42), Y(0.0)); g.quadraticCurveTo(X(0.5), Y(0.09), X(0.58), Y(0.0)); g.stroke();
      g.beginPath(); g.moveTo(X(0.2), Y(0.96)); g.lineTo(X(0.8), Y(0.96)); g.stroke();
      g.lineWidth = 2; g.beginPath(); g.moveTo(X(0.21), Y(0.24)); g.lineTo(X(0.2), Y(0.04)); g.moveTo(X(0.79), Y(0.24)); g.lineTo(X(0.8), Y(0.04)); g.stroke();
    };
    tee(0, '#2b8d8b', 'rgba(10,50,50,0.5)');
    tee(w / 2, '#1d1f22', 'rgba(70,72,76,0.6)');
  }, { repeat: false });
}

/** a wire hanger hooked on the rod, a shirt on it (or none): built about the hook, as a group of its own (it sways) */
function hung(scene, shared, mats, at, side, seed, zH = 0.034) {
  const grp = new THREE.Group(); grp.position.set(at[0], ROD.y, at[1]); grp.name = 'hanger';
  const b = new Builder(shared), wv = waves(seed, 6);
  /* the hanger: a hook over the rod, the wire down to the neck, out along both shoulders and the bar across */
  const yN = -0.075, yS = -0.15, half = 0.19;
  tube(b, mats.wire, [[0.0, 0.0, -0.012], [0.0, 0.022, -0.012], [0.0, 0.03, 0.0], [0.0, 0.02, 0.012], [0.0, -0.03, 0.022], [0.0, -0.065, zH]], 0.0018, { smooth: true, seg: 14, radial: 5, caps: false });
  tube(b, mats.wire, [[0, -0.065, zH], [0, yN, zH], [-half, yS, zH], [half, yS, zH], [0, yN, zH]], 0.0019, { bend: 0.012, radial: 5 });
  if (side !== null) {
    /* the shirt over it: a sheet that falls from the shoulders, its outline (sleeves, neck, hem) in the picture; it
       folds as it falls and hangs a little fuller at the hem */
    const Wd = 0.68, Ln = 0.66, top = u => yN - 0.012 - Math.min(Math.abs(u), half) / half * (yN - yS) - Math.max(0, Math.abs(u) - half) * 0.9;
    cloth(b, mats.shirts, (s, t) => {
      const u = (s - 0.5) * Wd, fold = 0.014 * wv(u * 4, t * 2.5) * (0.25 + t) + 0.008 * Math.sin(u * 40 + seed) * t;
      return [u * (1 + 0.04 * t), top(u) - t * Ln, zH + 0.008 + fold + 0.016 * t * t];
    }, 26, 22, { atlas: side ? [0.5, 0, 1, 1] : [0, 0, 0.5, 1] });
  }
  b.build(grp);
  /* the picture runs down from the shoulders (the cloth's v grows downwards): turned the right way up */
  grp.traverse(o => { if (o.isMesh && o.material === mats.shirts) { const uv = o.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - uv.getY(i)); uv.needsUpdate = true; } });
  scene.add(grp);
  return grp;
}

export function buildLife(b, m, scene, shared) {
  /* ── the shirts on the rod (their own groups: they move) ── */
  const shirts = garmentsTex();
  const mats = { wire: M.plain('#f2f2ef', 0.4, 0.3), shirts: new THREE.MeshStandardMaterial({ map: shirts, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.95 }) };
  /* the black one in front, the teal one behind it and a little to the left; two empty hangers by them (IMG_5007).
     He hung them there in the evening (his pictures of them are of the night, the dawn and the dusk): by day the rod
     holds only the hangers */
  const hangers = [hung(scene, shared, mats, [1.88, ROD.z], 0, 5, 0.03), hung(scene, shared, mats, [1.8, ROD.z], 1, 11, 0.085),
    hung(scene, shared, mats, [2.1, ROD.z], null, 3), hung(scene, shared, mats, [2.14, ROD.z + 0.01], null, 4)];

  /* ── his backpack against the desk's end by the window, the straps down on the floor ── */
  const bx = DESK.x0 - 0.11, bz = DESK.z0 + 0.2;
  b.push(bx, 0, bz, 90);
  soft(b, m.pack, -0.16, 0.0, -0.1, 0.16, 0.44, 0.1, { r: 0.07, bulge: 0.05, crown: 0.03, lean: [0, 0.07], step: 0.05, wobble: 0.006, seed: 21, uv: [0.04, 0.04] });
  soft(b, m.pack, -0.12, 0.04, -0.16, 0.12, 0.25, -0.07, { r: 0.04, pinch: 0.3, lean: [0, 0.02], step: 0.04, uv: [0.04, 0.04] });
  tube(b, m.zip, [[-0.11, 0.24, -0.15], [0, 0.262, -0.168], [0.11, 0.24, -0.15]], 0.003, { smooth: true, radial: 5 });
  tube(b, m.strap, [[-0.06, 0.46, 0.06], [0, 0.5, 0.075], [0.06, 0.46, 0.06]], 0.008, { smooth: true, radial: 6 });
  for (const sx of [-0.1, 0.1]) tube(b, m.strap, [[sx, 0.4, 0.11], [sx * 1.1, 0.2, 0.14], [sx * 1.3, 0.04, 0.12], [sx * 1.6, 0.006, -0.06], [sx * 1.9, 0.006, -0.22]], 0.007, { smooth: true, seg: 20, radial: 6 });
  b.solid(-0.17, 0, -0.17, 0.17, 0.45, 0.17);
  b.pop();

  /* ── on the desk: the clear plastic bag of odds and ends — leads, a blue box, something yellow — a packet of crisps,
     a blue face mask (IMG_4522, IMG_4532, IMG_4538, IMG_2815) ── */
  const D = DESK, gx = D.x0 + 0.2, gz = D.z0 + 0.18;
  soft(b, M.plain('#e3c23a', 0.5), gx - 0.07, D.h, gz - 0.05, gx + 0.03, D.h + 0.05, gz + 0.05, { r: 0.015, ry: 20, step: 0.03, ny: 3 });
  soft(b, M.plain('#3667c4', 0.5), gx - 0.02, D.h, gz - 0.02, gx + 0.08, D.h + 0.06, gz + 0.07, { r: 0.012, ry: -10, step: 0.03, ny: 3 });
  tube(b, m.cable, [[gx - 0.06, D.h + 0.06, gz - 0.03], [gx, D.h + 0.09, gz + 0.04], [gx + 0.05, D.h + 0.05, gz - 0.02], [gx - 0.02, D.h + 0.03, gz + 0.03]], 0.004, { smooth: true, radial: 5 });
  soft(b, m.clearBag, gx - 0.12, D.h, gz - 0.09, gx + 0.12, D.h + 0.19, gz + 0.09, { r: 0.06, crown: 0.03, bulge: 0.07, wobble: 0.02, seed: 33, step: 0.03, ry: 20 });
  for (const s of [-1, 1]) tube(b, m.clearBag, [[gx + s * 0.06, D.h + 0.17, gz], [gx + s * 0.035, D.h + 0.26, gz + 0.01], [gx - s * 0.01, D.h + 0.22, gz + 0.02]], 0.008, { smooth: true, radial: 6 });
  const cx = D.x0 + 0.14, cz = D.z0 + 0.72;
  soft(b, M.plain('#e6b928', 0.32), cx - 0.09, D.h, cz - 0.07, cx + 0.09, D.h + 0.04, cz + 0.07, { r: 0.012, pinch: 0.6, wobble: 0.006, seed: 8, ry: 35, step: 0.03, ny: 3 });
  const kx = D.x0 + 0.3, kz = D.z0 + 0.86;
  soft(b, M.plain('#8fc1e6', 0.9), kx - 0.085, D.h, kz - 0.05, kx + 0.085, D.h + 0.012, kz + 0.05, { r: 0.005, crown: 0.006, wobble: 0.003, seed: 2, ry: -20, step: 0.02, ny: 2 });
  for (const s of [-1, 1]) tube(b, M.plain('#f2f2ef', 0.8), [[kx + s * 0.08, D.h + 0.006, kz - 0.03], [kx + s * 0.12, D.h + 0.003, kz], [kx + s * 0.08, D.h + 0.006, kz + 0.03]], 0.0018, { smooth: true, radial: 4 });

  /* the shirts stir: a slow swing of a degree or two each, out of step */
  let t = 0;
  return {
    setHour(id) { hangers[0].visible = hangers[1].visible = id !== 'sang'; },
    animate(dt) {
      t += Math.min(dt, 0.1);
      hangers.forEach((g, i) => { g.rotation.z = 0.022 * Math.sin(t * 0.9 + i * 1.7) + 0.008 * Math.sin(t * 2.3 + i); g.rotation.x = 0.03 * Math.sin(t * 0.7 + i * 2.1) + 0.02; });
    },
  };
}
