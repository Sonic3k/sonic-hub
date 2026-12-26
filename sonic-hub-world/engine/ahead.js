/* Files a page will want, asked for before whoever reads them is ready to. A page put up step by step asks for each thing when its turn comes, and the line lies idle between: a city's list of squares, then its pictures, then what was
   measured of its streets, then its trees, one round trip after another. ahead(url) asks; take(url) is fetch(url), or the answer that is on its way already (each is given out once). */
const on = new Map();
export function ahead(...urls) { for (const u of urls) if (!on.has(u)) { const p = fetch(u); p.catch(() => {}); on.set(u, p); } }
export function take(url) { const p = on.get(url); if (!p) return fetch(url); on.delete(url); return p.catch(() => fetch(url)); }
