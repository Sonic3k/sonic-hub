/* What stands on the waterfront, a row each: at [E, N], the picture that shows it, how its place was found ('map' OpenStreetMap · 'solve' · 'ray' a line of sight · 'eye'), what is guessed. */
import { BENCHES, PIERS } from './measured.js';
const t = (id, kind, at, seen, src, o = {}) => ({ id, kind, at, seen, src, ...o });
export const THINGS = [
  t('lighthouse', 'lighthouse', [0, 0], 'IMG_3541, 3542, 3543, 3544, 3545, 1365, 1370, 0236', 'map', { guess: 'its colours stand still here; the pictures show that they changed' }),
  ...BENCHES.map((p, i) => t('bench-' + (i + 1), 'bench', p, i === 4 ? 'IMG_3541, 3542, 3543' : i === 1 ? 'IMG_3544, 3545' : 'IMG_3541: the same kind', 'map', i === 4 || i === 1 ? {} : { guess: 'its shape: as the two he photographed' })),
  t('pier-1', 'pier', PIERS[1][0], 'IMG_1361, 1362', 'map', { line: PIERS[1] }), t('pier-2', 'pier', PIERS[0][0], 'IMG_1361: the same kind', 'map', { line: PIERS[0], guess: 'its shape: as the other' }),
  t('liner', 'liner', [400, -814], 'IMG_3519-3537, 1360, 1363, 1365', 'solve', { guess: 'the side turned from him' }),
  t('bridge', 'bridge', [-489, -53], 'IMG_1359, 1361, 1362, 1367', 'map', { guess: 'how high its deck stands: from IMG_1361' }),
  t('barge', 'barge', [655.2, -924.6], 'IMG_3518, 3522, 3540: the sparks rise from there', 'solve', { day: '2020-01-01', guess: 'the barge itself was not seen' }),
];
