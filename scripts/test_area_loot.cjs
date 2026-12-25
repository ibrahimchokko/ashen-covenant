// Run from the game directory. Uses the existing isolated game harness.
const src=require('fs').readFileSync('scripts/test_act1.js','utf8');
const pre=src.slice(0,src.indexOf(' for(const cls of CLASS_IDS)'));
const body=`
 newGame('ranger');enterRefuge();leaveRefuge();S.look={body:'Masculine'};
 const phases=['fonts','crypt','boss'];
 const saved=Math.random;
 for(const level of [8,11,14]){
  for(const [i,phase] of phases.entries()){
   const weights=ACT2.areas[i].lootWeights;
   const total=weights.reduce((a,w,j)=>a+(RARITIES[j].minLvl<=level?w:0),0);
   let sample=0;
   Math.random=()=> (sample+++.5)/100000;
   const counts=RARITIES.map(()=>0);
   for(let j=0;j<100000;j++)counts[areaRarity(level,phase).tier]++;
   counts.forEach((n,j)=>assert(Math.abs(n-(level>=RARITIES[j].minLvl?100000*weights[j]/total:0))<1.01));
   console.log(level,phase,counts.join(','));
  }
 }
 Math.random=saved;
 const trace=[],old=areaRarity;
 areaRarity=(level,phase)=>{trace.push([level,phase]);return old(level,phase)};
 dropLoot(100,100,10);assert.equal(trace.length,0);
 startAct2();S.p.level=8;dropLoot(100,100,10);
 assert.equal(trace.length,2);assert(S.loot.some(l=>l.item?.type==='armor'));
 S.phase='crypt';S.kills=14;S.killGoal=15;
 spawnEnemy('risen_skeleton',700,900,true);const last=S.enemies.at(-1);
 last.elite=true;killEnemy(last);
 assert.equal(S.phase,'boss');assert.equal(trace.at(-1)[1],'crypt');
 S.loot=[];trace.length=0;spawnBoss();killEnemy(S.boss);
 assert.equal(S.loot.length,4);assert.equal(S.loot[0].item.rarity.id,'legendary');
 assert.equal(trace.length,3);assert(trace.every(([level,phase])=>level===S.p.level+8&&phase==='boss'));
 console.log('Act I isolation, gear, transition kill and Vespera rewards passed');
})`;
new Function('require',pre+body+'`,env)')(require);
