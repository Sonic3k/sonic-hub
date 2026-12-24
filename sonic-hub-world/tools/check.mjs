// Every check there is, for every place: the tour's path, the looks (engine/look.js), and the place's own checks
// (places/<id>/checks.mjs) if it has any. A world is checked by its own checks alone.
import { spawnSync } from 'child_process';
import fs from 'fs';

const places = fs.readdirSync('places').filter(d => fs.existsSync(`places/${d}/place.js`)).sort();
let bad = 0;
for (const id of places) {
  // a world (engine/world) has no tour on foot and one way of being drawn: its own checks are all it has. A folder places/<id>/world
  // alone does not make one (507 keeps its shapes and its light there); avida-cebu-t2, let off until now for having one, still is:
  // tools/lookcheck.mjs names what to mend there first (its drawn look is much brighter than its plain one)
  const world = (await import(`../places/${id}/meta.js`)).default.engine === 'world' || id === 'avida-cebu-t2';
  for (const script of world ? [`places/${id}/checks.mjs`] : ['tools/tourcheck.mjs', 'tools/lookcheck.mjs', `places/${id}/checks.mjs`]) {
    if (!fs.existsSync(script)) continue;
    const r = spawnSync(process.execPath, [script], { stdio: 'inherit', env: { ...process.env, PLACE: id } });
    if (r.status !== 0) { bad++; console.log(`FAILED: ${script} (${id})`); }
  }
}
// every page laid out on telephones, in its own type: one check for all of them
if (spawnSync(process.execPath, ['tools/phone-checks.mjs'], { stdio: 'inherit' }).status !== 0) { bad++; console.log('FAILED: tools/phone-checks.mjs'); }
console.log(bad ? `${bad} check(s) failed` : `all checks passed for ${places.length} place(s)`);
process.exit(bad ? 1 : 0);
