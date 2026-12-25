// Exercise every playable skill against a controlled Act II target.
const fs=require('fs');
const pre=fs.readFileSync('scripts/test_act1.js','utf8').split(' for(const cls of CLASS_IDS)')[0];
const body=`
 let count=0;
 const setup=cls=>{
   newGame(cls);enterRefuge();leaveRefuge();S.look={body:'Masculine'};
   while(S.p.level<4)gainXp(S.p.xpNext-S.p.xp);
   startAct2();S.campsFor='2:fonts';S.p.x=780;S.p.y=480;
   mouse.wx=850;mouse.wy=480;
 };
 for(const s of Object.values(LIB.skills)){
   const isClass=CLASS_IDS.includes(s.owner);
   setup(isClass?s.owner:'ranger');
   S.prog.testUnlock=true;
   if(isClass)S.prog.classPick=s.id;
   else {S.gear.weapon1=S.equipped=makeWeapon(0,'basic',s.owner);loadoutOf(s.owner).q=s.id;if(arms())arms().legacy=true}
   const built=isClass?classSkill():weaponSkill(),p=S.p,cd=isClass?'clsCd':'skCd';
   assert.equal(built.id,s.id);if(built.params.distance<0)mouse.wx=p.x-100;
   const start=p.res;
   if(isClass)useClassSkill();else useSkill();
   assert(p[cd]>0&&p.motion?.name,s.id+' did not cast');
   assert.equal(p.res,start-built.cost,s.id);
   for(let i=0;i<80;i++)update(.04);
   assert(Number.isFinite(p.hp+p.res+p.x+p.y+S.stats.dmgDealt+pStats().aspd),s.id);
   if(built.mechanic!=='frenzy'&&S.stats.dmgDealt===0)assert.fail('Missed target '+s.id);
   checkpoint();assert(!saveFailed);resumeHero(readSlot(S.slot));
   assert.equal((isClass?classSkill():weaponSkill()).id,s.id);
   count++;
 }
 console.log(count,'skills cast, resource and cooldown payments, motions and saved loadouts passed');
 for(const cls of ['summoner','necromancer']){
   setup(cls);useClassSkill();assert(S.minions.length>=3);
   const hp=S.minions[0].hp,life=S.minions[0].life;
   checkpoint();resumeHero(readSlot(S.slot));
   assert.equal(S.minions[0].hp,hp);assert.equal(S.minions[0].life,life);
   assert(S.minions[0].ctx.fus instanceof Set);
   for(let i=0;i<25;i++)update(.04);
   assert(S.stats.dmgDealt>0);
 }
 setup('blood_mage');useClassSkill();for(let i=0;i<25;i++)update(.04);useSkill();
 assert.equal(S.p.frenzyP.leechPct,18);checkpoint();resumeHero(readSlot(S.slot));
 for(let i=0;i<105;i++)update(.04);assert.equal(S.p.frenzyP.leechPct,8);
 setup('assassin');S.p.x=855;S.p.y=650;mouse.wx=1050;mouse.wy=650;useClassSkill();assert(S.p.x<=882);
 console.log('Summon recovery, independent Frenzy timers and charge collision passed');
})`;
new Function('require',pre+body+'`,env)')(require)

