// Last Cast rules: data and scoring only, no screen code. Each new game gets a file like this one.
const LC = (() => {
  // n name, w water, lb weight, e eats, t card text, tide [tide index, lb added], x [label, lb added] when the captain must say so
  const FISH = {
    redfish: { n: 'Redfish', w: 0, lb: 7, e: 'Shrimp, Mullet', t: 'No special text.' },
    trout: { n: 'Speckled Trout', w: 0, lb: 5, e: 'Shrimp, Jig', t: 'On a rising tide, add 1 lb.', tide: [0, 1] },
    flounder: { n: 'Flounder', w: 0, lb: 4, e: 'Mullet, Jig', t: 'On a falling tide, add 2 lb.', tide: [2, 2] },
    snook: { n: 'Snook', w: 0, lb: 9, e: 'Shrimp, Mullet', t: 'It also counts as a snag.' },
    drum: { n: 'Black Drum', w: 0, lb: 8, e: 'Shrimp, Crab', t: 'Caught on crab, add 2 lb.', x: ['Caught on crab', 2] },
    sheepshead: { n: 'Sheepshead', w: 1, lb: 6, e: 'Shrimp, Crab', t: 'It steals your bait. You can’t use that bait next hour.' },
    mackerel: { n: 'Spanish Mackerel', w: 1, lb: 5, e: 'Mullet, Jig', t: 'On a rising tide, add 2 lb.', tide: [0, 2] },
    bluefish: { n: 'Bluefish', w: 1, lb: 6, e: 'Mullet, Jig', t: 'It steals your bait. You can’t use that bait next hour.' },
    pompano: { n: 'Pompano', w: 1, lb: 4, e: 'Shrimp, Crab', t: 'Caught at Surf Trough, add 3 lb.', x: ['At Surf Trough', 3] },
    jack: { n: 'Jack Crevalle', w: 1, lb: 11, e: 'Mullet, Jig', t: 'You’re done casting this hour.' },
    snapper: { n: 'Red Snapper', w: 2, lb: 7, e: 'Mullet, Jig', t: 'No special text.' },
    gag: { n: 'Gag Grouper', w: 2, lb: 9, e: 'Mullet, Crab', t: 'It also counts as a snag.' },
    mahi: { n: 'Mahi', w: 2, lb: 10, e: 'Mullet, Jig', t: 'Ignore your next snag this hour.' },
    kingfish: { n: 'Kingfish', w: 2, lb: 12, e: 'Mullet, Jig', t: 'No special text.' },
    cobia: { n: 'Cobia', w: 2, lb: 13, e: 'Crab, Jig', t: 'No special text.' },
    wahoo: { n: 'Wahoo', w: 2, lb: 15, e: 'Mullet, Jig', t: 'Only two in the deck.' },
  };
  const WATERS = ['Inshore', 'Inlet', 'Offshore'], TIDES = ['Rising', 'High', 'Falling', 'Low'];
  const HOURS = ['6 AM', '7 AM', '8 AM', '9 AM', '10 AM', '11 AM', 'Noon', '1 PM', '2 PM'];
  // name, water, boats, best tide, fuel from the Marina
  const SPOTS = [['Oyster Creek', 0, 1, 2, 1], ['Old Bridge', 0, 2, 0, 1], ['Dock Lights', 0, 1, 3, 2], ['Skinny Flats', 0, 1, 1, 2], ['The Jetties', 1, 2, 2, 2], ['The Pier', 1, 2, 1, 3], ['Surf Trough', 1, 1, 0, 3], ['The Wreck', 2, 2, 3, 4], ['The Ledge', 2, 2, 1, 5], ['Weed Line', 2, 1, 0, 6]];
  const CONDITIONS = [['Wind Against Tide', 'Routes marked 2 or 3 cost 1 extra fuel this hour.'], ['Slick Calm', 'Routes marked 2 or 3 cost 1 less fuel this hour.'], ['Small Craft Advisory', 'No boat may enter an offshore spot this hour. Boats already out there may stay.'], ['Fog', 'Each captain may spend only 2 fuel this hour.'], ['Birds Diving', 'At inlet spots, ignore one snag this hour.'], ['Cloud Cover', 'At inshore spots, ignore one snag this hour.'], ['Bait Ball', 'Each captain may land up to four fish this hour.', 4], ['Cold Front', 'Each captain may land only two fish this hour.', 2], ['Boat Traffic', 'Spots with room for two boats hold only one this hour. Boats already there may stay.'], ['Muddy Water', 'Jigs catch nothing this hour.'], ['Mullet Run', 'Mullet catches every kind of fish this hour.'], ['Pinfish Everywhere', 'Shrimp catches nothing this hour.'], ['Strong Current', 'A spot’s best tide gives no help this hour.'], ['Tailwind', 'Each captain gains 2 fuel now.'], ['Radio Chatter', 'Before anyone picks bait, flip the top card of each catch deck. Leave them face up on top.'], ['Perfect Morning', 'Nothing to fix and nothing to fear. Go fish.']];
  const TACKLE = [['Landing Net', 'Play after your second snag. Keep your heaviest fish from this hour.'], ['Fluorocarbon Leader', 'Play when you flip a snag. Ignore it.'], ['Fish Finder', 'Look at the top three cards of the deck you’re fishing. Put them back in any order.'], ['Spare Fuel Can', 'Gain 3 fuel, up to a full tank of 12.'], ['Cast Net', 'Play after baits are revealed. Swap your bait for another one in your hand.'], ['Extra-Sharp Hook', 'Land a fish that doesn’t eat your bait.'], ['Tide Chart', 'Fish your spot as if it were on its best tide this hour.'], ['Big Outboard', 'You may spend up to 5 fuel this hour.']];
  const BONUS = { slam: { n: 'Inshore slam', first: 22, other: 12 }, mix: { n: 'Inlet mix', first: 20, other: 10 } };
  const SLAM = ['redfish', 'trout', 'flounder'];

  const wt = f => FISH[f.k].lb + f.add;
  const inletKinds = fs => new Set(fs.filter(f => FISH[f.k].w === 1).map(f => f.k)).size;
  const slamKinds = fs => SLAM.filter(k => fs.some(f => f.k === k));
  const has = { slam: fs => slamKinds(fs).length === 3, mix: fs => inletKinds(fs) >= 4 };
  const pts = (b, i, claims) => claims[b] === i ? BONUS[b].first : BONUS[b].other;

  function* subsets(fs, max) {
    for (let m = 0; m < 1 << fs.length; m++) { const s = fs.filter((_, i) => m >> i & 1); if (s.length <= max) yield s; }
  }
  // Best legal five for captain i: at most one offshore fish, plus any bonus those five earn.
  function best(fs, i, claims) {
    let top = { total: 0, fishLb: 0, bonus: null, bonusLb: 0, five: [] };
    for (const s of subsets(fs, 5)) {
      if (s.filter(f => FISH[f.k].w === 2).length > 1) continue;
      const fishLb = s.reduce((a, f) => a + wt(f), 0);
      const bonus = has.slam(s) ? 'slam' : has.mix(s) ? 'mix' : null, bonusLb = bonus ? pts(bonus, i, claims) : 0;
      if (fishLb + bonusLb > top.total) top = { total: fishLb + bonusLb, fishLb, bonus, bonusLb, five: s };
    }
    return top;
  }
  // Which five to keep when a livewell is over the limit: best score now, then most weight.
  function suggestKeep(fs, i, claims) {
    let top = null;
    for (const s of subsets(fs, 5)) {
      if (s.length < Math.min(5, fs.length)) continue;
      const v = best(s, i, claims).total * 1000 + s.reduce((a, f) => a + wt(f), 0);
      if (!top || v > top.v) top = { v, s };
    }
    return top.s.map(f => f.id);
  }
  const tide = g => (g.startTide + Math.min(3, Math.floor(g.hour / 2))) % 4;
  // Casting order: lead captain, then clockwise (the order captains were entered).
  const order = g => g.players.map((_, i) => (g.lead + i) % g.players.length);
  function nextLead(g) {
    const n = g.players.length;
    if (n !== 3) return (g.lead + 1) % n;
    const load = p => p.fish.reduce((a, f) => a + wt(f), 0);
    const low = Math.min(...g.players.map(load));
    for (let s = 1; s <= n; s++) if (load(g.players[(g.lead + s) % n]) === low) return (g.lead + s) % n;
  }
  // First captain to hold a full set takes that marker for the whole game.
  function claim(g, i) {
    const won = [];
    for (const b of ['slam', 'mix']) if (g.claims[b] == null && has[b](g.players[i].fish)) { g.claims[b] = i; won.push(b); }
    return won;
  }
  // A boat that misses the Marina throws back its heaviest fish. Between equal fish, drop the one that costs least.
  function throwBack(fs, i, claims) {
    if (!fs.length) return fs;
    const h = Math.max(...fs.map(wt));
    return fs.filter(f => wt(f) === h).map(f => fs.filter(x => x !== f)).sort((a, b) => best(b, i, claims).total - best(a, i, claims).total)[0];
  }
  function results(g) {
    const r = g.players.map((p, i) => {
      const fs = p.home ? p.fish : throwBack(p.fish, i, g.claims), b = best(fs, i, g.claims);
      return { i, name: p.name, color: p.color, fish: fs, lost: p.home ? null : p.fish.find(f => !fs.includes(f)) || null, ...b, big: Math.max(0, ...fs.map(wt)), fuel: p.fuel ?? 0 };
    });
    const cmp = (a, b) => b.total - a.total || b.big - a.big || b.fuel - a.fuel;
    r.sort(cmp);
    r.forEach((x, n) => x.place = n && !cmp(r[n - 1], x) ? r[n - 1].place : n + 1);
    // Fuel only matters when the leaders are level on pounds and on their biggest fish.
    r.needFuel = r.filter(x => x.total === r[0].total && x.big === r[0].big).map(x => x.i);
    if (r.needFuel.length < 2) r.needFuel = [];
    return r;
  }
  return { FISH, WATERS, TIDES, HOURS, SPOTS, CONDITIONS, TACKLE, BONUS, SLAM, wt, best, has, slamKinds, inletKinds, suggestKeep, tide, order, nextLead, claim, throwBack, results };
})();
if (typeof module !== 'undefined') module.exports = LC;
