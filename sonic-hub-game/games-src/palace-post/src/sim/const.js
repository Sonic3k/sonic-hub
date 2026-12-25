/* The numbers the whole game stands on. One tile is one unit, y goes up, time is in seconds. Nothing in src/sim knows
   about pictures or sound: the same code plays the game in the page and in Node, where tools/solve.mjs plays every level. */

export const DT = 1 / 60;

/** What can stand in a square of the grid. */
export const T = {
  NONE: 0, GROUND: 1, STONE: 2, BRICK: 3, PRIZE: 4, USED: 5, FRAGILE: 6, BOUNCE: 7, CRATE: 8, SEMI: 9,
  SPIKE: 10, SPIKE_DOWN: 11, LADDER: 13, PIPE: 14, BUTTON: 15, GUN: 16, COIN: 20,
};
export const SOLID = new Uint8Array(32);
for (const c of [T.GROUND, T.STONE, T.BRICK, T.PRIZE, T.USED, T.FRAGILE, T.BOUNCE, T.CRATE, T.PIPE, T.BUTTON, T.GUN]) SOLID[c] = 1;

/** Rows kept under the ground line (y = 0): a gap is this deep. */
export const BELOW = 4;

/** How the hero moves. A jump from standing clears four squares, a running one five, as in the games these levels were
 *  drawn after. */
export const HERO = {
  walk: 5.5, run: 8.9, accWalk: 19, accRun: 12.5, stop: 17, skid: 38, airAcc: 17, airStop: 5,
  jump: 16.7, jumpRun: 18.3, rise: 31, cut: 82, fall: 60, maxFall: 17,
  coyote: 0.09, buffer: 0.13, stomp: 11.5, stompHigh: 17.4, bounce: 12.5, bounceHigh: 23.8,
  glide: 3.1, climb: 4.6,
  swimAcc: 13, swimMax: 5, swimUp: 6.4, swimSink: 2.3, swimGrav: 9.5,
  smallH: 0.95, bigH: 1.62, crouchH: 0.95, hw: 0.34,
};

export const GRAV = 46;          // for everybody else
export const FOE_FALL = 15;
export const WAKE = 23;          // a foe wakes when the hero is this near
export const SLEEP = 34;         // and is put away when this far behind
