// The button "Đi đâu" on a place's own page (engine/ui.js): it opens a sheet with the place's years (or the stretches of its days), "Ra vùng" when the
// atlas puts the place in a region with outdoors, and "Nơi chốn". Used by the places' own checks.
export async function goSheet(page) {
  return page.evaluate(() => {
    const b = document.getElementById('b-go'); if (!b) return null;
    const r = b.getBoundingClientRect(); b.click();
    const sheet = document.getElementById('go-sheet'), on = sheet.classList.contains('on'), s = sheet.getBoundingClientRect();
    const years = [...document.querySelectorAll('#go-years button')].map(x => x.textContent), links = [...document.querySelectorAll('#go-links a')].map(a => ({ text: a.firstChild.firstChild.textContent, href: a.getAttribute('href'), note: a.textContent }));
    const pick = document.querySelector('#go-years button[aria-pressed="false"]'); let picked = null;
    if (pick) { pick.click(); const out = document.getElementById('year-out') || document.getElementById('phase-out'); picked = [pick.firstChild.textContent, out ? out.textContent : null]; }
    document.querySelector('[data-close="go-sheet"]').click();
    return { button: r.width >= 44 && r.height >= 40 && r.right <= innerWidth, on, fits: s.left >= 0 && s.right <= innerWidth && s.top >= 0, years, links, picked, shut: !sheet.classList.contains('on') };
  });
}

/** How well each note of the sheet can be read on its row, in every era's colours: the lowest contrast found (WCAG's ratio; 4.5 is the least for small letters). The page has to be served
    (http): one opened from a file dims the links that lead nowhere from there. → { linked, notes: [{ era, text, ratio }] } */
export async function noteContrast(page, eras) {
  return page.evaluate(eras => {
    if (!document.getElementById('go-sheet').classList.contains('on')) document.getElementById('b-go').click();
    const root = document.documentElement, was = root.dataset.era, notes = [], rgb = s => { const m = s.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2], m[3] ?? 1]; };
    const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1), lum = c => { const [r, g, b] = c.slice(0, 3).map(v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
    const under = el => { const st = []; for (let e = el; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c[3]) st.push(c); if (c[3] === 1) break; } return st.reverse().reduce((b, c) => over(c, b), [255, 255, 255, 1]); };
    for (const era of eras) { root.dataset.era = era; for (const n of document.querySelectorAll('#go-sheet small')) { const bg = under(n); let c = rgb(getComputedStyle(n).color); for (let e = n; e && e.id !== 'go-sheet'; e = e.parentElement) c = [c[0], c[1], c[2], c[3] * +getComputedStyle(e).opacity]; const a = lum(over(c, bg)), b = lum(bg); notes.push({ era, text: n.textContent, ratio: +((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)).toFixed(2) }); } }
    root.dataset.era = was; document.querySelector('[data-close="go-sheet"]').click();
    return { linked: !!document.querySelector('#go-links a.main[href]'), notes };
  }, eras);
}
