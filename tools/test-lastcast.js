const L=require('../app/lastcast.js'),a=require('assert');let id=0;
const f=(k,add=0)=>({id:++id,k,add}),c={slam:null,mix:null};
// slam first/other
let s=[f('redfish'),f('trout',1),f('flounder'),f('snook'),f('wahoo')];
a.equal(L.best(s,0,{slam:0,mix:null}).total,7+6+4+9+15+22);a.equal(L.best(s,1,{slam:0,mix:null}).total,41+12);
// one offshore only
a.equal(L.best([f('wahoo'),f('cobia'),f('redfish')],0,c).total,22);
// mix needs four different
let m=[f('sheepshead'),f('mackerel'),f('bluefish'),f('pompano'),f('jack')];
a.equal(L.best(m,0,{slam:null,mix:0}).total,32+20);a(!L.has.mix([m[0],m[0],m[1],m[2]]));
// slam beats heavier fish when choosing 5 of 8
let e=[f('redfish'),f('trout'),f('flounder'),f('snook'),f('snook'),f('snook'),f('drum'),f('wahoo')];
let k=L.suggestKeep(e,0,{slam:0,mix:null});a.equal(k.length,5);[0,1,2].forEach(i=>a(k.includes(e[i].id)));
// two offshore fish kept if nothing better
a.equal(L.suggestKeep([f('wahoo'),f('cobia')],0,c).length,2);
// tide
const g=(n,o={})=>({players:Array.from({length:n},(_,i)=>({name:'p'+i,fish:[],home:true})),lead:0,hour:0,startTide:0,claims:{slam:null,mix:null},...o});
a.deepEqual([0,1,2,3,4,5,6,7].map(h=>L.TIDES[L.tide(g(2,{hour:h}))]),['Rising','Rising','High','High','Falling','Falling','Low','Low']);
// lead
a.equal(L.nextLead(g(4,{lead:3})),0);let t=g(3,{lead:1});a.equal(L.nextLead(t),2);t.players[2].fish=[f('trout')];a.equal(L.nextLead(t),0);t.players[0].fish=[f('trout')];a.equal(L.nextLead(t),1);
// claim stays with first
let q=g(2);q.players[0].fish=s;a.deepEqual(L.claim(q,0),['slam']);q.players[1].fish=s;a.deepEqual(L.claim(q,1),[]);
// miss marina
q.players[0].home=false;let r=L.results(q);let p0=r.find(x=>x.i===0);a.equal(p0.lost.k,'wahoo');a.equal(p0.total,26+22);a.equal(r[0].i,1);
// ties: big fish then fuel then shared
let z=g(2);z.players[0].fish=[f('trout'),f('trout')];z.players[1].fish=[f('mahi')];r=L.results(z);a.equal(r[0].i,1);a.equal(r.needFuel.length,0);
z.players[0].fish=[f('mahi')];r=L.results(z);a.equal(r.needFuel.length,2);a.equal(r[1].place,1);z.players[0].fuel=3;r=L.results(z);a.equal(r[0].i,0);a.equal(r[1].place,2);
console.log('rules ok');
