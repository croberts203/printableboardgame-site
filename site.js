/* Store settings. Paste the checkout link between the quotes to open the store. */
const STORE = {
  lastCast: { url: 'https://payhip.com/b/uY4LC', price: '$12' },
  deadhead: { url: '', price: '$12' },
  // Add one line here for each new game.
  email: 'chris@printableboardgame.com',
};
{
  for (const b of document.querySelectorAll('[data-buy]')) {
    const g = STORE[b.dataset.buy];
    if (g.url) { b.href = g.url; b.textContent = `Buy the files, ${g.price}`; }
    else { b.setAttribute('aria-disabled', 'true'); b.removeAttribute('href'); b.textContent = 'On sale soon'; }
  }
  for (const p of document.querySelectorAll('[data-price]')) p.textContent = STORE[p.dataset.price].price;
  for (const m of document.querySelectorAll('[data-email]')) {
    if (STORE.email) { m.innerHTML = ''; const a = document.createElement('a'); a.href = 'mailto:' + STORE.email; a.textContent = STORE.email; m.append(a); }
  }
}
