/* What is behind the glass along eBloc 2's foot, on the way from his flat to the office: two milk-tea counters, a burger place, a
   fried-chicken one, a pharmacy. The names and their order are the map's of today (ArmyNavy and Libertea give eBloc 2's ground floor
   as their address too); which of them were open in his months, and everything within, is GUESSED. The building itself, its glass
   and boards are towers.js's. */
import { shop } from './mall.js';
import { STREET } from './lay.js';
import { rise } from './towers.js';

const D = 180 / Math.PI, A = [-34.3, 0.3], C = [28.1, 31];
export function eb2shops(b, env) {
  b.frame(A[0], A[1], Math.atan2(C[1] - A[1], C[0] - A[0]) * D, () => {
    for (const [x, w, o] of [
      [17.05, 8.9, { kind: 'food', bg: '#b4262c', fg: '#ffffff', wall: '#e9ddc8', wood: '#a63a30', chair: '#c0392f', top: '#d9c9a8', lamp: '#c0392f', k: 1 }],
      [26.05, 8.9, { kind: 'tea', name: 'CHATIME', bg: '#5b2b7b', fg: '#ffffff', clad: '#f2eef4', clad2: '#cdbfd6', wall: '#e9e2ee', side: '#ddd2e4', lamp: '#7a4a9a', k: 6 }],
      [35.05, 8.9, { kind: 'food', bg: '#2d3a2b', fg: '#f1e8cf', wall: '#c9b99a', wood: '#7a6244', chair: '#3a4a36', top: '#9a7a52', lamp: '#3a4a36', k: 0 }],
      [44.05, 8.9, { kind: 'tea', name: 'LIBERTEA', bg: '#b3322e', fg: '#ffffff', wood: '#c9a878', wall: '#f2e6d4', side: '#e6d6be', lamp: '#b3322e', fruit: true, k: 3 }],
      [53.05, 8.9, { kind: 'shelves', bg: '#1d6b45', fg: '#ffffff', wall: '#eceeea', side: '#e2e6e2' }],
    ]) { b.push(x, 0.02 + Math.max(rise(b, x - 0.05), rise(b, x + 8.95)), 3.5, 0); shop(b, env, w, { ...o, indoor: o.kind !== 'tea', shut: true, inside: true }); b.pop(); }
  }, STREET);
}
