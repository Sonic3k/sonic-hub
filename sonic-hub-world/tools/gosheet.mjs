// The button "Đi đâu" on a place's own page (engine/ui.js): it opens a sheet with the place's years, "Ra vùng" when the
// atlas puts the place in a region with outdoors, and "Nơi chốn". Used by the places' own checks.
export async function goSheet(page) {
  return page.evaluate(() => {
    const b = document.getElementById('b-go'); if (!b) return null;
    const r = b.getBoundingClientRect(); b.click();
    const sheet = document.getElementById('go-sheet'), on = sheet.classList.contains('on'), s = sheet.getBoundingClientRect();
    const years = [...document.querySelectorAll('#go-years button')].map(x => x.textContent), links = [...document.querySelectorAll('#go-links a')].map(a => ({ text: a.firstChild.firstChild.textContent, href: a.getAttribute('href'), note: a.textContent }));
    const pick = document.querySelector('#go-years button[aria-pressed="false"]'); let picked = null;
    if (pick) { pick.click(); picked = [pick.textContent, document.getElementById('year-out') ? document.getElementById('year-out').textContent : null]; }
    document.querySelector('[data-close="go-sheet"]').click();
    return { button: r.width >= 44 && r.height >= 40 && r.right <= innerWidth, on, fits: s.left >= 0 && s.right <= innerWidth && s.top >= 0, years, links, picked, shut: !sheet.classList.contains('on') };
  });
}
