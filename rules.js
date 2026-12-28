/* Rules help search. Data comes from rules-data.js (built by tools/build.py). */
{
  const q = document.querySelector('#q'), g = document.querySelector('#g'), out = document.querySelector('#out'), n = document.querySelector('#n');
  const STOP = ['the', 'how', 'do', 'does', 'what', 'can', 'an', 'in', 'is', 'of', 'to', 'my', 'for', 'and', 'with', 'game', 'if', 'you', 'when', 'it'];
  const txt = h => h.replace(/<[^>]+>/g, ' ');
  const esc = s => s.replace(/[&<>"]/g, c => '&#' + c.charCodeAt(0) + ';');
  const rx = w => new RegExp('(' + w.map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'gi');
  // Highlight only inside text, never inside tags.
  const mark = (h, w) => w.length ? h.replace(/(^|>)([^<]*)/g, (m, a, t) => a + t.replace(rx(w), '<mark>$1</mark>')) : h;
  function run() {
    const w = q.value.toLowerCase().split(/[^a-z0-9’']+/).filter(x => x.length > 1 && !STOP.includes(x));
    const pick = g.value;
    let hits = RULES.filter(r => !pick || r.g === pick).map(r => {
      const t = (r.g + ' ' + r.t + ' ' + txt(r.h)).toLowerCase();
      let s = 0;
      for (const x of w) if (t.includes(x)) s += 1 + (r.t.toLowerCase().includes(x) ? 1 : 0) + (r.g.toLowerCase().includes(x) ? 2 : 0);
      return [s, r];
    });
    if (w.length) hits = hits.filter(h => h[0] > 0).sort((a, b) => b[0] - a[0]);
    else if (!pick) hits = hits.filter(h => h[1].c === 'General');
    hits = hits.slice(0, 40);
    n.textContent = w.length || pick ? (hits.length ? hits.length + (hits.length === 1 ? ' answer' : ' answers') : 'No answers') : 'Popular questions';
    out.innerHTML = hits.length
      ? hits.map(([, r]) => `<article class="cut"><p class="kind">${esc(r.g)}${r.c === 'Coming soon' ? ' · Coming soon' : ''}</p><h3>${mark(esc(r.t), w)}</h3><div>${mark(r.h, w)}</div></article>`).join('')
      : '<p class="none">Nothing matches that yet. Try a simpler word like “tie”, “fuel” or “cardstock”, or email <a href="mailto:chris@printableboardgame.com">chris@printableboardgame.com</a> and we’ll answer.</p>';
  }
  q.oninput = run; g.onchange = run;
  const u = new URLSearchParams(location.search);
  if (u.get('q')) q.value = u.get('q');
  if (u.get('game')) g.value = u.get('game');
  run();
}
