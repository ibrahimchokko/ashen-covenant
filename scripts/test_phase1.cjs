// Run from the project root. Staged combat uses the game's normal simulation.
const fs=require('fs');
const harness=fs.readFileSync('scripts/test_act1.js','utf8').split(' for(const cls of CLASS_IDS)')[0];
const cases=`
 function setup(fam,tier='basic'){
  newGame('templar');enterRefuge();leaveRefuge();S.look={body:'Masculine'};
  S.equipped=S.gear.weapon1=makeWeapon(0,tier,fam);S.phase='smith';
  S.enemies=[];S.p.x=600;S.p.y=950;S.p.invuln=0;mouse.wx=880;mouse.wy=950;
  spawnEnemy('risen_skeleton',656,950,false);
  const e=S.enemies[0];Object.assign(e,{hp:99999,hpMax:99999,atkCd:100,speed:0,range:60,dmg:0});
  return [arms(),S.p,e]
 }
 const step=n=>{for(let i=0;i<n;i++)update(.04)};
 const save=()=>{checkpoint();assert(!saveFailed);resumeHero(readSlot(S.slot))};
 let [b,p,e]=setup('sword');
 armAlt(b);hurtPlayer(20,e);assert.equal(p.hp,p.hpMax);assert(b.rip>S.t);
 basicAttack(e);assert.equal(e.hp,99999);step(8);assert(e.hp<99999);assert.equal(b.rip,0);
 [b,p,e]=setup('sword');armAlt(b);step(8);assert(b.ready>S.t);
 step(6);mouse.wx=900;mouse.wy=950;armHold(b);hurtPlayer(25,e);assert(p.hp>p.hpMax-16);armRelease();
 [b,p,e]=setup('sword');mouse.wx=e.x;useSkill2();assert(e.oath>S.t);step(12);mouse.wx=900;mouse.wy=950;const origin=p.x;useSkill();assert.equal(p.x,origin);step(2);assert(Math.abs(p.x-origin-120)<1);step(3);assert(!b.flight&&Math.abs(p.x-origin-240)<1);
 [b,p,e]=setup('greatsword');
 for(let i=0;i<5;i++){e.x=655;e.y=950;e.kb.x=e.kb.y=0;basicAttack(e);while(p.atkCd>0)step(1)}
 assert.equal(b.m,5);useSkill();assert.equal(b.m,3);step(12);basicAttack(e);assert(b.swing);step(Math.ceil((b.swing.at-S.t)/.04)+1);assert.equal(b.cinder,0);
 step(50);assert.equal(b.m,0);
 [b,p,e]=setup('greatsword');armAlt(b);assert(p.x>700);useSkill2();step(13);assert(!b.flight&&p.hop===0);
 [b,p,e]=setup('spear');useSkill2();step(13);mouse.wx=900;mouse.wy=950;armAlt(b);assert.equal(b.poles.length,1);assert(e.hp<99999);
 save();b=arms();assert.equal(b.poles.length,1);step(8);armAlt(b);armContext(b);assert(b.m>0&&b.poles.length===0);useSkill();step(13);assert.equal(b.poles.length,1);
 [b,p,e]=setup('cleaver');armAlt(b);hurtPlayer(25,null,{vx:-200,vy:0});assert.equal(p.hp,p.hpMax);
 armHold(b);step(26);assert.equal(armWeight(b),3);armRelease();assert(b.swing);step(Math.ceil((b.swing.at-S.t)/.04)+1);assert(b.cracks.length===3&&e.fracture>S.t);
 [b,p,e]=setup('cleaver');armContext(b);armHold(b);step(85);assert.equal(b.hold.points.length,2);armRelease();assert.equal(b.cracks.length,2);
 [b,p,e]=setup('cleaver');useSkill();step(12);mouse.wx=900;mouse.wy=950;assert(b.seal>S.t);useSkill2();step(12);assert(e.hp<99999);
 for(const fam of Object.keys(armsBook)){
  [b,p,e]=setup(fam);basicAttack(e);save();const restored=S.enemies[0],hp=restored.hp;step(32);assert.equal(restored.hp,hp,fam+' replayed hit');
  [b,p,e]=setup(fam);basicAttack(e);dodge();step(30);assert.equal(e.hp,99999);
  for(const tier of ['legendary','mythic','god-slayer']){
   [b,p,e]=setup(fam,tier);wmOf(fam).pts=3;assert.equal(arms().rank,3);basicAttack(e);step(35);assert(Number.isFinite(e.hp)&&e.hp<99999)
  }
 }
 console.log('Phase 1 combat, timings, signatures, state recovery, cancellation and rarity smoke tests passed')
})`;
new Function('require',harness+cases+'`,env)')(require)

