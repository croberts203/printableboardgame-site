// Screens for the Cut & Deal companion. Rules and scoring live in lastcast.js.
{
const $ = s => document.querySelector(s), KEY = 'cutdeal.v1';
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
// App-store builds open Amazon without the ID: Amazon only credits apps it has approved.
const STORE_APP = (()=>{const n=!!window.ReactNativeWebView;try{if(/^(android-app:\/\/(org\.flytyingrecipes|com\.grainandkerf)\.|app-info:)/.test(document.referrer))sessionStorage.setItem('store_app','1');return n||sessionStorage.getItem('store_app')==='1'}catch(e){return n}})(), shopLink = u => STORE_APP ? u.replace(/[?&]tag=cdrstudios-20/, '') : u;
const COLORS = ['#e5484d', '#3f9ad6', '#ffc72c', '#ffffff'], ORD = ['1st', '2nd', '3rd', '4th'];
const { FISH, WATERS, TIDES, HOURS, SPOTS, CONDITIONS, TACKLE, BONUS } = LC;
// Game shelf. Same categories as CATS in tools/build.py.
const CATS = ['Kids games', 'Push your luck', 'Resource management', 'Party games', 'Puzzle games', 'Card games', 'Deduction', 'Co-op'], KIND = 'Push your luck';
let cat = 'All games';
const SITE = 'https://printableboardgame.com/last-cast.html';

// S is everything we keep. g is the tournament in progress, season is every finished one.
let S = { g: null, season: [], names: ['', ''], lead: 0, startTide: 0, screen: 'home', nid: 1 };
let sh = null, query = '';   // open sheet and rules search
const load = d => { if (d && Array.isArray(d.season) && Array.isArray(d.names)) S = { ...S, ...d }; };
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { /* private mode: the game still runs until the page closes */ } }

// Every change to a tournament goes through act(), so Undo can step back.
function act(fn) {
  const { past, ...now } = S.g; const snap = JSON.stringify(now);
  fn(S.g); S.g.past = [...(past || []), snap].slice(-40); save(); draw();
}
let tt; function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('show'), 3600); }
const pic = (k, cls = '') => `<img src="img/${k}.webp" alt="" class="${cls}" width="360" height="197">`;
const dot = c => `<i class="dot" style="background:${c}"></i>`;
const limit = g => CONDITIONS.find(c => c[0] === g.cond)?.[2] || 3;
const lbs = n => `${n} lb`;

/* ---------- screens ---------- */
const V = {
  home() {
    const g = S.g;
    const show = cat === 'All games' || cat === KIND;
    return `<h1>Game night</h1>
<div class="cats" role="group" aria-label="Game categories">${['All games', ...CATS].map(c => `<button data-a="cat" data-v="${c}" aria-pressed="${c === cat}">${c}</button>`).join('')}</div>
${show ? `<section class="card game"><img src="img/cover.webp" alt="Last Cast box art: an angler at sunrise with a redfish chasing a shrimp" width="900" height="900"><div class="in"><div><h2>Last Cast</h2><p class="soft">Score keeper, race bonuses, rules and season standings.</p></div>
${g ? `<button class="btn wide" data-a="go" data-v="play">${g.done ? 'See the weigh-in' : `Resume at ${HOURS[g.hour]}`}</button><button class="btn two wide" data-a="askNew">New tournament</button>` : `<button class="btn wide" data-a="go" data-v="setup">New tournament</button>`}
<p class="small soft">You need the printed game to play. <a href="${SITE}" target="_blank" rel="noopener">See Last Cast</a></p></div></section>` : ''}
${(() => { const list = SOON.filter(x => x.url && (cat === 'All games' || x.k === cat)); return list.length ? `<h2 class="shelfh">Print and play now</h2><p class="on small">Buy the files, print them at home and play tonight.</p><div class="later">${list.map(x => `<article class="card lg">${x.img ? `<img src="${x.img}" alt="${esc(x.n)} cover art" width="800" height="450" loading="lazy">` : ''}<div class="in"><p class="tag">${esc(x.k)} · $${x.price}</p><h3>${esc(x.n)}</h3><p class="soft">${esc(x.b)}</p><p class="small soft">${esc(x.p)} · ${esc(x.a)} · ${esc(x.t)}</p><a class="btn wide" href="${x.url}" target="_blank" rel="noopener">See the game</a></div></article>`).join('')}</div>` : ''; })()}
${(() => { const list = SOON.filter(x => !x.url && (cat === 'All games' || x.k === cat)); return list.length ? `<h2 class="shelfh">Coming soon</h2><p class="on small">Designed and tested. Each one goes on sale when its print files are ready.</p><div class="later">${list.map(x => `<article class="card lg">${x.img ? `<img src="${x.img}" alt="${esc(x.n)} cover art" width="800" height="450" loading="lazy">` : ''}<div class="in"><p class="tag">${esc(x.k)} · Coming soon · $${x.price}</p><h3>${esc(x.n)}</h3><p class="soft">${esc(x.b)}</p><p class="small soft">${esc(x.p)} · ${esc(x.a)} · ${esc(x.t)}</p><a class="small" href="https://printableboardgame.com/rules.html?game=${encodeURIComponent(x.n)}" target="_blank" rel="noopener">Rules so far</a></div></article>`).join('')}</div>` : (show || SOON.some(x => x.url && x.k === cat) ? '' : `<section class="soon"><h3>Nothing here yet</h3><p class="on">We haven’t made a game of this kind yet.</p></section>`); })()}
<p class="small on" style="margin-top:18px"><a href="https://printableboardgame.com/rules.html" target="_blank" rel="noopener">Search the rules of every game</a></p>`;
  },
  setup() {
    return `<h1>New tournament</h1>
<section class="card"><h2>Captains</h2><p class="soft">Enter names clockwise around the table.</p>
${S.names.map((n, i) => `<div class="seat">${dot(COLORS[i])}<input type="text" id="name${i}" data-name="${i}" value="${esc(n)}" maxlength="18" placeholder="Captain ${i + 1}" aria-label="Captain ${i + 1} name" autocomplete="off">${S.names.length > 2 ? `<button class="x" data-a="dropSeat" data-v="${i}" aria-label="Remove captain ${i + 1}">×</button>` : '<span></span>'}</div>`).join('')}
${S.names.length < 4 ? '<button class="btn two wide" data-a="addSeat" style="margin-top:12px">Add a captain</button>' : ''}</section>
<section class="card"><label class="f" for="lead">Lead captain</label><p class="small soft" style="margin-bottom:8px">Whoever caught a fish most recently goes first.</p><div class="row"><select id="lead" class="grow">${S.names.map((n, i) => `<option value="${i}" ${i === S.lead ? 'selected' : ''}>${esc(n.trim() || `Captain ${i + 1}`)}</option>`).join('')}</select><button class="btn two" data-a="randLead">Pick for us</button></div></section>
<section class="card"><label class="f" for="startTide">Tide at 6 AM</label><p class="small soft" style="margin-bottom:8px">Start on Rising. Once you know the game, the lead captain can choose.</p><select id="startTide">${TIDES.map((t, i) => `<option value="${i}" ${i === S.startTide ? 'selected' : ''}>${t}</option>`).join('')}</select></section>
<button class="btn wide" data-a="start">Start at 6 AM</button>`;
  },
  play() {
    const g = S.g; if (!g) return V.home();
    if (g.done) return V.results();
    if (g.hour === 8) return V.home2();
    const scores = g.players.map((p, i) => LC.best(p.fish, i, g.claims)), rank = i => scores.filter(s => s.total > scores[i].total).length;
    const t = LC.tide(g), ord = LC.order(g), left = ord.filter(i => !g.logged.includes(i)), c = CONDITIONS.find(x => x[0] === g.cond);
    const cap = i => {
      const p = g.players[i], s = scores[i], sl = LC.slamKinds(p.fish), mx = LC.inletKinds(p.fish), done = g.logged.includes(i), up = left[0] === i;
      const need = LC.SLAM.filter(k => !sl.includes(k)).map(k => FISH[k].n.toLowerCase()).join(', ').replace(/, ([^,]*)$/, ' and $1');
      return `<section class="card cap" aria-label="${esc(p.name)}"><div class="top">${dot(p.color)}<div><h2>${esc(p.name)}</h2>${g.lead === i ? '<span class="tag">Lead captain</span>' : ''}</div><p class="lb">${s.total} <small>lb</small><span>${s.bonus ? `with ${BONUS[s.bonus].n.toLowerCase()}` : s.total ? ORD[rank(i)] : 'No fish yet'}</span></p></div>
${p.fish.length ? well(p.fish, s.five, i) : ''}
${p.fish.length ? `<p class="goals"><span>${need ? `Slam: <b>needs ${need}</b>` : '<b>Slam complete</b>'}</span><span>Inlet mix: <b>${mx >= 4 ? 'complete' : mx + ' of 4 kinds'}</b></span></p>` : ''}
<button class="btn ${up ? '' : 'two'} wide" data-a="log" data-v="${i}">${done ? 'Add a missed fish' : up ? `Log ${esc(p.name)}’s catch` : 'Log catch'}</button></section>`;
    };
    return `<section class="hour"><div class="now"><p class="t">${HOURS[g.hour]}</p><p class="tide"><b>${TIDES[t]} tide</b>Best at ${SPOTS.filter(s => s[3] === t).map(s => s[0]).join(', ')}</p></div>
<div class="pips" role="img" aria-label="Hour ${g.hour + 1} of 8">${HOURS.map((_, i) => `<i class="${i < g.hour ? 'd' : i === g.hour ? 'n' : ''}"></i>`).join('')}</div>
<button class="cond" data-a="cond">${c ? `<b>${c[0]}.</b> ${c[1]}` : '<b>Which conditions card did you flip?</b> Tap to set it.'}</button></section>
${ord.map(cap).join('')}
<section class="card race"><h3>Race bonuses</h3>${['slam', 'mix'].map(b => `<button data-a="claim" data-v="${b}"><span><b>${BONUS[b].n}</b>${g.claims[b] == null ? 'Nobody has it yet' : esc(g.players[g.claims[b]].name) + ' got there first'}</span><span class="r">${BONUS[b].first} lb first, ${BONUS[b].other} after</span></button>`).join('')}</section>
<button class="btn wide" data-a="endHour">${left.length ? `End the hour (${left.length} not logged)` : g.hour === 7 ? 'Head for the weigh-in' : `Move the clock to ${HOURS[g.hour + 1]}`}</button>`;
  },
  home2() {
    const g = S.g;
    return `<h1>Last run home</h1><p class="on">Each captain makes one last run of up to 3 fuel. If you miss the Marina, you throw back your heaviest fish.</p>
${g.players.map((p, i) => { const b = p.home ? p.fish : LC.throwBack(p.fish, i, g.claims), lost = p.fish.find(f => !b.includes(f)); return `<section class="card cap"><div class="top">${dot(p.color)}<h2>${esc(p.name)}</h2><span></span></div>${p.fish.length ? well(p.fish, LC.best(b, i, g.claims).five, i) : '<p class="soft">Empty livewell</p>'}<div class="row" role="group" aria-label="Did ${esc(p.name)} make it?"><button class="chip grow" aria-pressed="${p.home}" data-a="home" data-v="${i}" data-x="1">Made the Marina</button><button class="chip grow" aria-pressed="${!p.home}" data-a="home" data-v="${i}" data-x="0">Missed it</button></div>${lost ? `<p class="small">Throws back: ${FISH[lost.k].n}, ${lbs(LC.wt(lost))}</p>` : ''}</section>`; }).join('')}
${LC.results(g).needFuel.length ? `<section class="card"><h3>It’s tied</h3><p class="soft">Same pounds and same heaviest fish, so the most fuel left wins.</p>${LC.results(g).needFuel.map(i => `<div class="seat">${dot(g.players[i].color)}<b>${esc(g.players[i].name)}</b>${stepper('fuel', i, `${g.players[i].fuel} fuel`, g.players[i].name + ' fuel')}</div>`).join('')}</section>` : ''}
<button class="btn wide" data-a="weigh">Weigh in</button>`;
  },
  results() {
    const r = LC.results(S.g), w = r.filter(x => x.place === 1);
    return `<section class="card win"><img src="img/cover.webp" alt="" width="900" height="900"><div><h2>${w.map(x => esc(x.name)).join(' and ')} ${w.length > 1 ? 'tie' : 'wins'} with ${lbs(w[0].total)}</h2></div></section>
${r.map(x => `<section class="card cap"><div class="top">${dot(x.color)}<div><h2>${esc(x.name)}</h2><span class="soft">${ORD[x.place - 1]} place</span></div><p class="lb">${x.total} <small>lb</small></p></div>${x.fish.length ? well(x.fish, x.five) : ''}<p class="small soft">${lbs(x.fishLb)} of fish${x.bonus ? ` plus ${x.bonusLb} lb for the ${BONUS[x.bonus].n.toLowerCase()}` : ''}.${x.lost ? ` Missed the Marina and threw back a ${FISH[x.lost.k].n.toLowerCase()}.` : ''}</p></section>`).join('')}
<button class="btn wide" data-a="rematch">Play again with the same captains</button><button class="btn two wide" data-a="go" data-v="season">See the season standings</button>`;
  },
  paper() {
    return `<h1>Paper and card stock</h1><p class="on">Every game prints on ordinary cardstock. Perforated card sheets save you the cutting.</p>
${PAPER.map(s => `<section class="card"><span class="tag">${s.status === 'now' ? 'Works now' : 'Files coming'}</span><h2 style="margin-top:6px">${esc(s.name)}</h2><p class="small soft">${esc(s.layout)} · poker size, 2.5 x 3.5 in</p><p>${esc(s.note)}</p>${s.links.map(([w, u]) => `<a class="btn two wide" style="margin-top:8px" href="${shopLink(u)}" target="_blank" rel="noopener${/amazon/.test(u) ? ' sponsored nofollow' : ''}">Buy at ${esc(w)}</a>`).join('')}</section>`).join('')}
<p class="small on">“Files coming” means game downloads will include a card file laid out for that sheet. Links go to the sellers’ own pages. Amazon links are paid links.</p>`;
  },
  season() {
    const T = {}; let big = null;
    for (const e of S.season) for (const x of e.r) {
      const k = x.name.trim().toLowerCase(), o = T[k] ||= { name: x.name, n: 0, w: 0, lb: 0 };
      o.n++; o.lb += x.total; if (x.place === 1) o.w++; o.name = x.name;
      for (const f of x.fish) if (!big || f.lb > big.lb) big = { ...f, who: x.name };
    }
    const rows = Object.values(T).sort((a, b) => b.w - a.w || b.lb / b.n - a.lb / a.n);
    return `<h1>Season standings</h1>${rows.length ? `<section class="card"><table><thead><tr><th>Captain</th><th>Wins</th><th>Played</th><th>Average lb</th></tr></thead><tbody>${rows.map(o => `<tr><td>${esc(o.name)}</td><td>${o.w}</td><td>${o.n}</td><td>${Math.round(o.lb / o.n)}</td></tr>`).join('')}</tbody></table></section>
${big ? `<section class="card"><h3 style="margin-bottom:10px">Biggest fish of the season</h3><div class="got">${pic(big.k)}<div><b>${FISH[big.k].n}, ${lbs(big.lb)}</b><br>${esc(big.who)}</div></div></section>` : ''}
<section class="card"><h3>Tournaments</h3>${S.season.map((e, n) => ({ e, n })).reverse().map(({ e, n }) => { const w = e.r.filter(x => x.place === 1); return `<div class="row" style="padding:10px 0;border-bottom:1px solid var(--line)"><p class="grow"><b>${w.map(x => esc(x.name)).join(' and ')}, ${lbs(w[0].total)}</b><br><span class="small soft">${new Date(e.at).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' })}: ${e.r.map(x => `${esc(x.name)} ${x.total}`).join(', ')}</span></p><button class="x" data-a="askDrop" data-v="${n}" aria-label="Delete this tournament">×</button></div>`; }).join('')}</section>
<p class="small on">Captains are matched by name, so spell names the same way each time. Standings are saved on this device only.</p><button class="btn two wide" data-a="askReset">Start a new season</button>` : `<section class="card"><h2>No tournaments yet</h2><p class="soft" style="margin:6px 0 14px">Finish a game of Last Cast and it lands here, with wins, average weight and the biggest fish.</p><button class="btn wide" data-a="go" data-v="${S.g ? 'play' : 'setup'}">${S.g ? 'Back to the game' : 'New tournament'}</button></section>`}`;
  },
  rules() {
    return `<h1>Last Cast rules</h1><input type="search" id="q" placeholder="Search rules, fish, spots and cards" aria-label="Search the rules" value="${esc(query)}" autocomplete="off"><section class="card" id="hits">${hits()}</section>`;
  },
};
const well = (fs, five, i) => `<div class="well">${[...fs].sort((a, b) => LC.wt(b) - LC.wt(a)).map(f => `<${i == null ? 'span' : `button data-a="fish" data-v="${i}" data-x="${f.id}"`} class="fi w${FISH[f.k].w} ${five.some(x => x.id === f.id) ? '' : 'out'}" aria-label="${FISH[f.k].n}, ${lbs(LC.wt(f))}${five.some(x => x.id === f.id) ? '' : ', not counted'}">${pic(f.k)}<b>${LC.wt(f)}</b></${i == null ? 'span' : 'button'}>`).join('')}${Array.from({ length: Math.max(0, 5 - fs.length) }, () => '<span class="fi slot"></span>').join('')}</div>`;
const stepper = (a, v, txt, name) => `<span class="step"><button data-a="${a}" data-v="${v}" data-x="-1" aria-label="${esc(name)} down">−</button><b>${txt}</b><button data-a="${a}" data-v="${v}" data-x="1" aria-label="${esc(name)} up">+</button></span>`;

/* ---------- rules ---------- */
const ol = a => `<ol>${a.map(x => `<li>${x}</li>`).join('')}</ol>`, ul = a => `<ul>${a.map(x => `<li>${x}</li>`).join('')}</ul>`;
const RULES = [
  ['The hour, step by step', ol(['<b>Move the clock.</b> Skip this at 6 AM. The tide also moves at 8 AM, 10 AM and noon.', '<b>Flip a conditions card.</b> It affects everyone for this hour only.', '<b>Pick bait.</b> Everyone puts one bait card face down.', '<b>Run your boats,</b> lead captain first, then clockwise. Spend no more than 3 fuel.', '<b>Reveal and cast.</b> Each captain takes a full casting turn, lead captain first.', '<b>Sort the livewell.</b> Keep any five fish, take your bait back and pass the lead.'])],
  ['Casting and snags', ul(['Flip cards from the deck that matches your spot, one at a time.', 'If the fish eats your bait, you land it. If not, discard it and ignore its text.', 'Your first snag does no harm. Your second breaks your line: lose every fish you landed this hour, and stop.', 'Fish already in your livewell are safe.', 'Stop whenever you like. You must stop when you land your third fish.', 'On your spot’s best tide, ignore your first snag. If conditions help too, ignore two.'])],
  ['Text on the fish', ul(['<b>Add weight:</b> the fish keeps the extra pounds all game.', '<b>Also counts as a snag:</b> you land it, then treat it as a snag. If that breaks your line, you lose this fish too.', '<b>Steals your bait:</b> keep casting this hour, then park that bait for the next hour.', '<b>Ignore your next snag:</b> this hour only. It adds to any others you can ignore.'])],
  ['Boats, fuel and the Marina', ul(['Follow the dashed routes and pay the fuel shown. You can’t stop partway along a route.', 'Each circle holds one boat. You can pass through a full spot, but you can’t stop there.', 'End your run at the Marina and you don’t cast. Fill up to 12 fuel and draw one tackle card.', 'Out of fuel? You can still fish your spot. A Spare Fuel Can or a Tailwind gets you moving again.', 'If Wind Against Tide makes a 3-fuel route cost 4, you need a Big Outboard to take it.'])],
  ['Race bonuses', ul(['<b>Inshore slam:</b> a redfish, a speckled trout and a flounder. First captain 22 lb, others 12 lb.', '<b>Inlet mix:</b> four different kinds of inlet fish. First captain 20 lb, others 10 lb.', 'Check at the end of your casting turn. The first to have the set takes the marker for the whole game.', 'You must still have the full set at the weigh-in to score it. Five fish can’t earn both.'])],
  ['The weigh-in', ul(['After the 1 PM hour, make one last run of up to 3 fuel with no casting. The Marina has room for everyone.', 'If you can’t reach the Marina, throw back your heaviest fish.', 'Count your best five fish. Only one can be from offshore.', 'Add any bonus you earned. The most pounds wins.', 'Ties go to the heaviest single fish, then to the most fuel left.'])],
  ['Tackle cards', ul(['Play them on your own turn, as many as you like, then discard them.', 'Hold up to three. If you draw a fourth, discard one.', 'Only a Fluorocarbon Leader or a Landing Net can help with a broken line.'])],
  ['Two or three captains', ul(['<b>Two captains:</b> every spot holds only one boat.', '<b>Three captains:</b> don’t pass the lead. The captain with the lightest livewell leads next. If tied, pick the one closest to the old lead’s left.'])],
  ['Empty decks and other questions', ul(['If a deck runs out, shuffle its discard pile.', 'You can skip casting. Stay where you are and flip nothing.', 'You can keep an extra offshore fish, but only one scores.'])],
  ['The board and routes', `<img class="map" src="img/board.webp" alt="The Last Cast board with ten spots, fuel routes, the tide track and the hour track" width="1600" height="1142" loading="lazy">`],
  ['Setting up', ol(['Put out the board. Shuffle the three catch decks separately.', 'Shuffle the conditions and tackle decks.', 'Hour marker on 6 AM, tide marker on Rising.', 'Each captain takes a mat, a boat, a fuel marker on 12 and four bait cards. Boats start at the Marina.', 'Deal two hidden tackle cards to each captain.', 'Give the lead captain marker to whoever caught a fish most recently. Set out both bonus markers.'])],
];
function hits() {
  const q = query.trim().toLowerCase(), m = s => s.replace(/<[^>]+>/g, ' ').toLowerCase().includes(q);
  const rules = RULES.filter(r => !q || m(r[0] + ' ' + r[1]));
  const fish = Object.entries(FISH).filter(([, f]) => m([f.n, f.e, f.t, WATERS[f.w]].join(' ')));
  const spots = SPOTS.filter(s => m([s[0], WATERS[s[1]], TIDES[s[3]]].join(' '))), cond = CONDITIONS.filter(c => m(c.slice(0, 2).join(' '))), tack = TACKLE.filter(c => m(c.join(' ')));
  const open = q ? 'open' : '', sec = (t, n, h) => n ? `<details ${open}><summary>${t}</summary><div>${h}</div></details>` : '';
  const list = a => ul(a.map(c => `<b>${c[0]}:</b> ${c[1]}`));
  return rules.map(r => sec(r[0], 1, r[1])).join('')
    + sec('Every fish', fish.length, `<div>${fish.map(([k, f]) => `<div class="ref">${pic(k)}<p><b>${f.n}, ${f.lb} lb</b><br>${WATERS[f.w]}. Eats ${f.e.replace(', ', ' or ').toLowerCase()}.${f.t.startsWith('No ') ? '' : '<br>' + f.t}</p></div>`).join('')}</div>`)
    + sec('Every spot', spots.length, `<table><thead><tr><th>Spot</th><th>Boats</th><th>Best tide</th><th>Fuel from Marina</th></tr></thead><tbody>${spots.map(s => `<tr><td>${s[0]}<br><span class="small soft">${WATERS[s[1]]}</span></td><td>${s[2]}</td><td>${TIDES[s[3]]}</td><td>${s[4]}</td></tr>`).join('')}</tbody></table>`)
    + sec('Conditions cards', cond.length, list(cond)) + sec('What each tackle card does', tack.length, list(tack))
    || `<p>Nothing matches “${esc(query)}”. Try a fish, a spot or a word like “snag”.</p>`;
}

/* ---------- sheets ---------- */
const frame = (title, body, foot = '') => `<div class="sh"><h2 id="sheet-title">${title}</h2><button class="x" data-a="close" aria-label="Close">×</button></div><div class="sb">${body}</div>${foot ? `<div class="sf">${foot}</div>` : ''}`;
const gotRow = (f, n, a) => `<div class="got">${pic(f.k)}<div><b>${FISH[f.k].n}</b><div class="small soft">${FISH[f.k].t.startsWith('No ') ? WATERS[FISH[f.k].w] : FISH[f.k].t}</div></div>${stepper(a, n, lbs(LC.wt(f)), FISH[f.k].n + ' weight')}</div>${FISH[f.k].x ? `<button class="chip" data-a="extra" data-v="${n}" aria-pressed="${!!f.x}">${FISH[f.k].x[0]}, +${FISH[f.k].x[1]} lb</button>` : ''}`;
const SH = {
  log() {
    const p = S.g.players[sh.i], max = limit(S.g), full = sh.got.length >= max;
    return frame(`${esc(p.name)}’s catch`, `<div class="seg" role="group" aria-label="Water">${WATERS.map((w, i) => `<button class="w${i}" data-a="water" data-v="${i}" aria-pressed="${sh.w === i}">${w}</button>`).join('')}</div>
${sh.got.map((f, n) => gotRow(f, n, 'bump')).join('')}
${sh.got.length ? `<button class="chip" data-a="unpick">Remove the last fish</button>` : ''}
<p class="soft">${full ? `That’s the limit of ${max} this hour.` : sh.got.length ? 'Tap another fish, or save.' : 'Tap each fish that was landed and kept. Tide weight is added for you.'}</p>
${full ? '' : `<div class="pick">${Object.entries(FISH).filter(([, f]) => f.w === sh.w).map(([k, f]) => `<button class="pk" data-a="pick" data-v="${k}">${pic(k)}<span>${f.n}<em>${f.lb} lb</em></span></button>`).join('')}</div>`}`,
      `<button class="btn" data-a="saveLog">${sh.got.length ? `Save ${sh.got.length} fish, ${lbs(sh.got.reduce((a, f) => a + LC.wt(f), 0))}` : 'No fish this hour'}</button>`);
  },
  keep() {
    const p = S.g.players[sh.i], b = LC.best(p.fish.filter(f => sh.ids.includes(f.id)), sh.i, S.g.claims);
    return frame(`${esc(p.name)} keeps five`, `<p class="soft">The best score right now is picked. Change it if you’re building toward a bonus.</p><div class="pick">${p.fish.map(f => `<button class="pk" data-a="keepOne" data-v="${f.id}" aria-pressed="${sh.ids.includes(f.id)}">${pic(f.k)}<span>${FISH[f.k].n}<em>${lbs(LC.wt(f))}, ${WATERS[FISH[f.k].w].toLowerCase()}</em></span></button>`).join('')}</div>`,
      `<button class="btn" data-a="saveKeep" ${sh.ids.length === 5 ? '' : 'disabled'}>${sh.ids.length === 5 ? `Keep these, ${lbs(b.total)}` : `Pick five (${sh.ids.length} picked)`}</button>`);
  },
  fish() {
    return frame('Fix this fish', gotRow(sh.f, 0, 'bump'), `<button class="btn two" data-a="dropFish">Remove it</button><button class="btn" data-a="saveFish">Save</button>`);
  },
  cond: () => frame('Conditions this hour', `<div class="opts">${CONDITIONS.map((c, i) => `<button data-a="setCond" data-v="${i}" aria-pressed="${S.g.cond === c[0]}"><b>${c[0]}</b>${c[1]}</button>`).join('')}</div>`),
  claim: () => frame(BONUS[sh.b].n, `<p class="soft">The app gives this out when a captain logs the full set. Change it here only if it’s wrong.</p><div class="opts">${S.g.players.map((p, i) => `<button data-a="setClaim" data-v="${i}" aria-pressed="${S.g.claims[sh.b] === i}"><b>${esc(p.name)}</b></button>`).join('')}<button data-a="setClaim" data-v="none" aria-pressed="${S.g.claims[sh.b] == null}"><b>Nobody yet</b></button></div>`),
  ask: () => frame(sh.title, `<p>${sh.text}</p>`, `<button class="btn two" data-a="close">Cancel</button><button class="btn" data-a="${sh.yes}">${sh.ok}</button>`),
};
function open(o) { sh = o; drawSheet(true); }
function drawSheet(fresh) {
  const d = $('#sheet'); if (!sh) { if (d.open) d.close(); d.innerHTML = ''; return; }
  const y = d.querySelector('.sb')?.scrollTop || 0; d.innerHTML = SH[sh.t]();
  if (!d.open) d.showModal(); if (!fresh) d.querySelector('.sb').scrollTop = y;
}
const close = () => { sh = null; drawSheet(); };

/* ---------- actions ---------- */
const newGame = () => {
  const names = S.names.map((n, i) => n.trim() || `Captain ${i + 1}`);
  S.g = { players: names.map((name, i) => ({ name, color: COLORS[i], fish: [], home: true, fuel: 0 })), lead: Math.min(S.lead, names.length - 1), hour: 0, startTide: S.startTide, cond: null, logged: [], claims: { slam: null, mix: null }, done: false, past: [] };
  go('play'); wake();
};
function go(v) { $('#toast').classList.remove('show'); S.screen = v; save(); draw(); scrollTo(0, 0); $('#main').focus({ preventScroll: true }); }
function endHour() {
  const i = S.g.players.findIndex(p => p.fish.length > 5);
  if (i >= 0) return open({ t: 'keep', i, ids: LC.suggestKeep(S.g.players[i].fish, i, S.g.claims) });
  close();
  act(g => { g.lead = LC.nextLead(g); g.hour++; g.cond = null; g.logged = []; });
  const g = S.g; scrollTo(0, 0); $('#toast').classList.remove('show');
  if (g.hour < 8) toast([2, 4, 6].includes(g.hour) ? `${HOURS[g.hour]}. Move the tide to ${TIDES[LC.tide(g)]}. ${g.players[g.lead].name} leads.` : `${HOURS[g.hour]}. ${g.players[g.lead].name} leads.`);
}
const clampAdd = (f, d) => { f.add = Math.max(-FISH[f.k].lb, Math.min(30, f.add + d)); };
const A = {
  go: v => go(v), close,
  cat(v) { cat = v; draw(); [...document.querySelectorAll('.cats button')].find(b => b.dataset.v === v).focus({ preventScroll: true }); },
  addSeat() { S.names.push(''); save(); draw(); $('#name' + (S.names.length - 1)).focus(); },
  dropSeat(v) { S.names.splice(+v, 1); S.lead = Math.min(S.lead, S.names.length - 1); save(); draw(); },
  randLead() { S.lead = Math.floor(Math.random() * S.names.length); save(); draw(); toast(`${S.names[S.lead].trim() || `Captain ${S.lead + 1}`} leads`); },
  start() {
    const n = S.names.map((x, i) => (x.trim() || `Captain ${i + 1}`).toLowerCase());
    if (new Set(n).size < n.length) return toast('Two captains have the same name. Change one so the standings stay right.');
    newGame();
  },
  rematch() { S.names = S.g.players.map(p => p.name); S.lead = 0; go('setup'); },
  askNew() { S.g.done ? A.rematch() : open({ t: 'ask', title: 'Start over?', text: `The tournament at ${HOURS[S.g.hour]} will be dropped when the new one starts. It won’t count in the standings.`, ok: 'Set up a new one', yes: 'toSetup' }); },
  toSetup() { close(); go('setup'); },
  undo() {
    const past = S.g.past, was = S.g; S.g = { ...JSON.parse(past[past.length - 1]), past: past.slice(0, -1) };
    if (was.done && !S.g.done) S.season = S.season.filter(e => e.id !== was.eid);
    save(); draw(); toast('Undone');
  },
  cond: () => open({ t: 'cond' }),
  setCond(v) { act(g => g.cond = g.cond === CONDITIONS[v][0] ? null : CONDITIONS[v][0]); close(); },
  claim: b => open({ t: 'claim', b }),
  setClaim(v) { const b = sh.b; act(g => g.claims[b] = v === 'none' ? null : +v); close(); },
  log(v) { open({ t: 'log', i: +v, w: sh?.w ?? S.g.players[v].w ?? 0, got: [] }); },
  water(v) { sh.w = +v; drawSheet(); },
  pick(k) {
    if (sh.got.length >= limit(S.g)) return;
    const t = FISH[k].tide; sh.got.push({ id: S.nid++, k, add: t && t[0] === LC.tide(S.g) ? t[1] : 0 }); drawSheet(); $('.sb').scrollTop = 0;
  },
  unpick() { sh.got.pop(); drawSheet(); },
  bump(v, x) { clampAdd(sh.t === 'fish' ? sh.f : sh.got[v], +x); drawSheet(); },
  extra(v) { const f = sh.t === 'fish' ? sh.f : sh.got[v]; f.x = !f.x; clampAdd(f, f.x ? FISH[f.k].x[1] : -FISH[f.k].x[1]); drawSheet(); },
  saveLog() {
    const { i, got, w } = sh; let won = [];
    act(g => { const p = g.players[i]; p.fish.push(...got); p.w = w; if (!g.logged.includes(i)) g.logged.push(i); won = LC.claim(g, i); });
    close(); if (won.length) toast(`${S.g.players[i].name} is first to the ${won.map(b => BONUS[b].n.toLowerCase()).join(' and the ')}!`);
  },
  fish(v, x) { const f = S.g.players[v].fish.find(f => f.id === +x); open({ t: 'fish', i: +v, f: { ...f } }); },
  saveFish() { const { i, f } = sh; act(g => { const a = g.players[i].fish; a[a.findIndex(x => x.id === f.id)] = f; }); close(); },
  dropFish() { const { i, f } = sh; act(g => { g.players[i].fish = g.players[i].fish.filter(x => x.id !== f.id); }); close(); },
  keepOne(v) { const id = +v; sh.ids = sh.ids.includes(id) ? sh.ids.filter(x => x !== id) : [...sh.ids, id]; drawSheet(); },
  saveKeep() { const { i, ids } = sh; act(g => { g.players[i].fish = g.players[i].fish.filter(f => ids.includes(f.id)); }); endHour(); },
  endHour() {
    const n = S.g.players.filter((_, i) => !S.g.logged.includes(i)).map(p => esc(p.name));
    n.length ? open({ t: 'ask', title: 'End the hour?', text: `Nothing is logged for ${n.join(', ').replace(/, ([^,]*)$/, ' and $1')} this hour. That’s fine if they caught nothing or were at the Marina.`, ok: 'End the hour', yes: 'endNow' }) : endHour();
  },
  endNow() { close(); endHour(); },
  home(v, x) { act(g => g.players[v].home = x === '1'); },
  fuel(v, x) { act(g => g.players[v].fuel = Math.max(0, Math.min(12, g.players[v].fuel + +x))); },
  weigh() {
    act(g => {
      g.done = true; g.eid = Date.now();
      S.season.push({ id: g.eid, at: g.eid, r: LC.results(g).map(x => ({ name: x.name, total: x.total, place: x.place, fish: x.fish.map(f => ({ k: f.k, lb: LC.wt(f) })) })) });
    }); $('#toast').classList.remove('show'); scrollTo(0, 0);
  },
  askDrop: v => open({ t: 'ask', title: 'Delete this tournament?', text: 'It comes out of the standings for good.', ok: 'Delete', yes: 'drop', n: +v }),
  drop() { S.season.splice(sh.n, 1); save(); close(); draw(); },
  askReset: () => open({ t: 'ask', title: 'Start a new season?', text: 'This clears every tournament from the standings on this device. You can’t undo it.', ok: 'Clear standings', yes: 'reset' }),
  reset() { S.season = []; save(); close(); draw(); },
};

/* ---------- wiring ---------- */
function draw() {
  if (S.screen === 'play' && !S.g) S.screen = 'home';
  $('#main').innerHTML = V[S.screen]();
  const tab = { home: 'home', setup: 'home', play: 'play' }[S.screen] || S.screen;
  $('#nav').innerHTML = [['home', 'Games'], ...(S.g ? [['play', 'Score']] : []), ['rules', 'Rules'], ['paper', 'Paper'], ['season', 'Season']].map(([v, t]) => `<button data-a="go" data-v="${v}" ${v === tab ? 'aria-current="page"' : ''}>${t}</button>`).join('');
  $('#undo').hidden = !(S.screen === 'play' && S.g?.past?.length);
}
document.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (b && !b.disabled) A[b.dataset.a](b.dataset.v, b.dataset.x); });
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.name) { S.names[t.dataset.name] = t.value; $('#lead').options[t.dataset.name].textContent = t.value.trim() || `Captain ${+t.dataset.name + 1}`; save(); }
  if (t.id === 'lead' || t.id === 'startTide') { S[t.id] = +t.value; save(); }
  if (t.id === 'q') { query = t.value; $('#hits').innerHTML = hits(); }
});
$('#sheet').addEventListener('close', () => { if (!$('#sheet').open) sh = null; });
$('#sheet').addEventListener('click', e => { if (e.target.id === 'sheet') close(); });
// Keep the screen on during a game, where the device allows it.
let lock; async function wake() { try { if (S.g && !S.g.done && document.visibilityState === 'visible') lock = await navigator.wakeLock.request('screen'); } catch { /* not supported or refused */ } }
document.addEventListener('visibilitychange', wake);

try { load(JSON.parse(localStorage.getItem(KEY))); } catch { /* nothing saved, or storage is blocked */ }
const hot = window.claude?.hot;
hot?.snapshot?.(() => ({ S }));
const boot = d => { if (d?.S) load(d.S); draw(); wake(); };
if (hot?.ready) hot.ready(boot); else boot(hot?.data);
// Offline use once the app is on its own web address. The preview page doesn't allow this, so a refusal is fine.
if ('serviceWorker' in navigator && /(^|\.)printableboardgame\.com$|^localhost$/.test(location.hostname)) navigator.serviceWorker.register('sw.js').catch(() => {});
}
