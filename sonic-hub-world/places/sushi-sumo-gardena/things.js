/* What rode on the belt and what stood on the table, a row each, with the pictures that show it. src: 'solve' (a point of the one solve) · 'ray' (a pixel of a solved picture laid on
   the surface the thing stands on) · 'eye' (set beside things that were measured).

   BELT: the order in which they pass him, first to last, and where each stands on the belt: `s` metres along it (plan.js: along) from the seventh gyoza plate of the row, worked out from seven
   pictures at once (0.13 m apart on the whole; off by 1.3 cm at most on the mean). Nobody saw more of the belt than these 23: after the last the row begins again, a GUESS. */
import { RUN } from './plan.js';
const ride = (id, s, kind, seen, o = {}) => ({ id, s, kind, seen, src: 'ray', ...o });
export const BELT_ROW = [
  ride('tempura', 1.945, 'tempura', 'IMG_0049', { plate: 'green' }),
  ride('straws-1', 1.833, 'mug', 'IMG_0049'),
  ride('roll-red-1', 1.680, 'roll', 'IMG_0049', { plate: 'red', top: '#e59a5e', n: 5, sauce: true }),
  ride('roll-yellow-1', 1.527, 'roll', 'IMG_0049', { plate: 'yellow', top: '#e8875a', n: 4 }),
  ride('gyoza-1', 1.371, 'gyoza', 'IMG_0049, 0050', { plate: 'lines' }),
  ride('avocado', 1.222, 'roll', 'IMG_0050', { plate: 'red', top: '#9db254', top2: '#eab28c', n: 5 }),
  ride('shumai', 1.094, 'shumai', 'IMG_0050, 0051', { plate: 'blue' }),
  ride('gyoza-2', 0.961, 'gyoza', 'IMG_0050, 0051', { plate: 'blue' }),
  ride('sandwich-1', 0.808, 'sandwich', 'IMG_0050, 0051', { plate: 'dark', sauce: true }),
  ride('roll-red-2', 0.646, 'roll', 'IMG_0050, 0051, 0052', { plate: 'red', top: '#eda263', n: 4 }),
  ride('gyoza-3', 0.467, 'gyoza', 'IMG_0050, 0051, 0052', { plate: 'lines' }),
  ride('soap', 0.342, 'soap', 'IMG_0050, 0051, 0052: a pump bottle, its label left blank', { side: 0.018 }),
  ride('gyoza-4', 0.228, 'gyoza', 'IMG_0050, 0051, 0052', { plate: 'lines' }),
  ride('straws-2', 0.112, 'mug', 'IMG_0050, 0051, 0052'),
  ride('gyoza-5', 0, 'gyoza', 'IMG_0051, 0052', { plate: 'lines' }),
  ride('ginger-1', -0.130, 'pot', 'IMG_0052: a black pot of red pickle with tongs'),
  ride('roll-yellow-2', -0.257, 'roll', 'IMG_0052', { plate: 'yellow', top: '#ece7da', n: 4 }),
  ride('eggrolls', -0.394, 'eggrolls', 'IMG_0052', { plate: 'lines' }),
  ride('onions', -0.522, 'heap', 'IMG_0052', { plate: 'lines', guess: 'what the pale heap on it was' }),
  ride('sandwich-2', -0.678, 'sandwich', 'IMG_0052', { plate: 'dark', sauce: true }),
  ride('edamame', -0.853, 'edamame', 'IMG_0052'),
  ride('ginger-2', -1.001, 'pot', 'IMG_0052'),
  ride('wraps', -1.106, 'wraps', 'IMG_0052', { plate: 'yellow', src: 'eye', guess: 'its place: seen only half, behind the pot' }),
];
/** the row's length: from the first to the last and one more gap (a GUESS: nothing shows where the row begins again) */
export const ROW = 1.945 + 1.106 + 0.14;
/** where the belt stands at a moment ("2022-04-16T19:32:07.8"): how far on from the beginning of his clip, in seconds */
export const beltAt = d => { const t = Date.parse(d.length > 10 ? d + 'Z' : d + 'T19:32:06Z') - Date.parse(RUN.begins + 'Z'); return Math.abs(t) < 36e5 ? t / 1000 : 0; };

/** on the table and behind the belt, which does not move: at [x, z], y over the counter's top */
export const THINGS = [
  { id: 'pink-plate', kind: 'pink', at: [-0.026, 0.082], src: 'solve', seen: 'IMG_0049–0052: a pink plate, a prawn in an orange sauce on it, two sticks' },
  { id: 'soy-green', kind: 'soy', at: [0.088, 0.060], colour: '#1f9b50', src: 'solve', seen: 'IMG_0049–0052 (its label left blank)' },
  { id: 'soy-red', kind: 'soy', at: [-0.242, 0.058], colour: '#d9402c', src: 'ray', seen: 'IMG_0049–0052' },
  { id: 'glass', kind: 'tumbler', at: [-0.135, 0.184], src: 'solve', seen: 'IMG_0049–0052: a blue tumbler of iced water' },
  { id: 'sake', kind: 'sake', at: [-0.234, 0.153], src: 'solve', seen: 'IMG_0050–0052: a green bottle (its label left blank)' },
  { id: 'dish-right', kind: 'dish', at: [0.236, 0.096], turn: 14, src: 'ray', seen: 'IMG_0049–0052: a red dish of two hollows' },
  { id: 'dish-left', kind: 'dish', at: [-0.383, 0.149], turn: -3, soy: true, src: 'solve', seen: 'IMG_0050–0052: the same, soy sauce in one hollow' },
  { id: 'sheet', kind: 'paper', at: [0.055, 0.225], turn: 1, size: [0.325, 0.21], colour: '#efe9e6', src: 'ray', seen: 'IMG_0049–0052: the printed sheet (left blank)' },
  { id: 'sheet-2', kind: 'paper', at: [0.325, 0.235], turn: -38, size: [0.10, 0.26], colour: '#f1ece6', src: 'ray', seen: 'IMG_0052 (left blank)' },
  { id: 'sheet-3', kind: 'paper', at: [-0.47, 0.175], turn: 8, size: [0.215, 0.27], colour: '#ece6e0', src: 'ray', seen: 'IMG_0050–0052 (left blank)' },
  { id: 'wrap', kind: 'paper', at: [-0.431, 0.043], turn: 36, size: [0.185, 0.034], y: 0.003, colour: '#f6f3ee', src: 'ray', seen: 'IMG_0050, 0051: a folded paper sleeve (its print left out)' },
  { id: 'cap', kind: 'cap', at: [-0.507, -0.002], src: 'ray', seen: 'IMG_0050, 0051: the bottle’s metal cap' },
  { id: 'plate-left', kind: 'eaten', at: [-0.537, 0.085], src: 'ray', seen: 'IMG_0050–0052: a yellow plate with rolls, a pair of chopsticks across it' },
  { id: 'plate-right', kind: 'mochi', at: [0.425, 0.120], src: 'ray', seen: 'IMG_0052: a green plate of four white pieces' },
  { id: 'sake-2', kind: 'sake', at: [0.400, 0.222], src: 'ray', seen: 'IMG_0052: a second bottle at the picture’s edge' },
  { id: 'stack-dark', kind: 'stack', at: [-0.145, -0.300], y: 0.05, n: 11, plate: 'dark', src: 'solve', seen: 'IMG_0049–0052: eleven rims counted' },
  { id: 'stack-yellow', kind: 'stack', at: [-0.265, -0.463], y: 0.05, n: 10, plate: 'yellow', src: 'solve', seen: 'IMG_0049–0052: nine rims seen', guess: 'its lowest, hidden' },
  { id: 'stack-mixed', kind: 'stack', at: [-0.072, -0.468], y: 0.05, n: 6, plate: 'yellow', src: 'solve', seen: 'IMG_0049–0052', guess: 'how many: half hidden' },
  { id: 'bag', kind: 'bag', at: [0.088, -0.245], y: 0.05, src: 'solve', seen: 'IMG_0049–0052: a sealed silver bag' },
  { id: 'crate', kind: 'crate', at: [0.29, -0.40], y: 0, src: 'eye', seen: 'IMG_0050, 0051: a brown carton behind the bag' },
  { id: 'tray', kind: 'tray', at: [0.36, -1.50], y: 0.045, src: 'ray', seen: 'IMG_0049–0051: a black tray, two small salads and a bowl on it' },
  { id: 'cloth', kind: 'cloth', at: [0.80, -1.45], y: 0.045, src: 'eye', seen: 'IMG_0050, 0051: a white cloth on the board' },
  { id: 'shelf-stacks', kind: 'under', at: [0.55, -1.25], y: -0.42, src: 'ray', seen: 'IMG_0050, 0051: stacks of red and white plates under the board' },
];
