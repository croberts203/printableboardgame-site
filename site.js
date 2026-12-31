/* Store settings. Paste the checkout link between the quotes to open the store. */
const STORE = {
  lastCast: { url: 'https://payhip.com/b/uY4LC', price: '$12' },
  deadhead: { url: 'https://payhip.com/b/Z47h6', price: '$12' },
  'kids-bundle': { url: 'https://payhip.com/b/EwId7', price: '$18', label: 'Buy the bundle' },
  // Add one line here for each new game.
  // Coming soon games: paste each game's Payhip link between the quotes once its files are ready.
  'dragonsworn': { url: '', price: '$8' },  // Dragonsworn
  'hawker-row': { url: '', price: '$8' },  // Hawker Row
  'blurry-photo': { url: '', price: '$6' },  // Blurry Photo
  'liftoff-ledger': { url: '', price: '$6' },  // Liftoff Ledger
  'off-the-scale': { url: '', price: '$6' },  // Off the Scale
  'the-sealed-file': { url: '', price: '$8' },  // The Sealed File
  'party-crate': { url: '', price: '$20' },  // Party Crate
  'wild-web': { url: '', price: '$8' },  // Wild Web
  'seed-secrets': { url: '', price: '$6' },  // Seed Secrets
  'shower-party-pack': { url: '', price: '$12' },  // Shower Party Pack
  'close-call': { url: '', price: '$6' },  // Close Call
  'home-on-wheels': { url: '', price: '$10' },  // Home on Wheels
  'basket-bust': { url: '', price: '$6' },  // Basket Bust
  'trail-log': { url: '', price: '$6' },  // Trail Log
  'sled-dog-derby': { url: '', price: '$8' },  // Sled Dog Derby
  'ember-watch': { url: '', price: '$8' },  // Ember Watch
  'bushel-split': { url: 'https://payhip.com/b/VSRUw', price: '$5' },  // Bushel Split
  'mudpaw-dam': { url: 'https://payhip.com/b/5Gfjo', price: '$5' },  // Mudpaw Dam
  'lily-pad-lineup': { url: 'https://payhip.com/b/MRIZQ', price: '$5' },  // Lily Pad Lineup
  'teacup-street': { url: 'https://payhip.com/b/jn1te', price: '$5' },  // Teacup Street
  'my-name-adventure': { url: '', price: '$9' },  // My Name Adventure
  'paws-home': { url: '', price: '$5' },  // Paws Home
  'bone-rumble': { url: '', price: '$5' },  // Bone Rumble
  'meteor-match': { url: 'https://payhip.com/b/Az7by', price: '$4' },  // Meteor Match
  'siren-squad': { url: '', price: '$5' },  // Siren Squad
  'rocket-pups': { url: '', price: '$4' },  // Rocket Pups
  'alien-pet-roundup': { url: '', price: '$4' },  // Alien Pet Roundup
  'unicorn-cupcake-shop': { url: '', price: '$4' },  // Unicorn Cupcake Shop
  'capybara-bath-time': { url: 'https://payhip.com/b/Wfck2', price: '$4' },  // Capybara Bath Time
  'mud-pit-rally': { url: '', price: '$4' },  // Mud Pit Rally
  'shark-snack': { url: 'https://payhip.com/b/U2Kpf', price: '$4' },  // Shark Snack
  'bug-block-party': { url: '', price: '$4' },  // Bug Block Party
  'doubloon-showdown': { url: '', price: '$5' },  // Doubloon Showdown
  'fox-at-the-gate': { url: 'https://payhip.com/b/DHUI2', price: '$5' },  // Fox at the Gate
  'puppy-playground': { url: '', price: '$4' },  // Puppy Playground
  'rainbow-railway': { url: '', price: '$4' },  // Rainbow Railway
  'kitty-crayon-party': { url: '', price: '$4' },  // Kitty Crayon Party
  'hard-hat-crew': { url: '', price: '$5' },  // Hard Hat Crew
  'ice-cream-orders': { url: '', price: '$4' },  // Ice Cream Orders
  'seashell-sort': { url: '', price: '$4' },  // Seashell Sort
  'beep-boop-boogie': { url: 'https://payhip.com/b/QfBGp', price: '$4' },  // Beep Boop Boogie
  'fishing-hole-penguins': { url: '', price: '$4' },  // Fishing Hole Penguins
  'warm-carrot-cold-carrot': { url: 'https://payhip.com/b/9ZOJP', price: '$4' },  // Warm Carrot, Cold Carrot
  'bow-and-stern': { url: '', price: '$6' },  // Bow and Stern
  'spotty-garden': { url: '', price: '$4' },  // Spotty Garden
  email: 'chris@printableboardgame.com',
};
{
  for (const b of document.querySelectorAll('[data-buy]')) {
    const g = STORE[b.dataset.buy];
    if (!g) continue;
    if (g.url) { b.href = g.url; b.textContent = `${g.label || 'Buy the files'}, ${g.price}`; }
    else { b.setAttribute('aria-disabled', 'true'); b.removeAttribute('href'); b.textContent = 'On sale soon'; }
  }
  for (const p of document.querySelectorAll('[data-price]')) p.textContent = STORE[p.dataset.price].price;
  for (const m of document.querySelectorAll('[data-email]')) {
    if (STORE.email) { m.innerHTML = ''; const a = document.createElement('a'); a.href = 'mailto:' + STORE.email; a.textContent = STORE.email; m.append(a); }
  }
}
