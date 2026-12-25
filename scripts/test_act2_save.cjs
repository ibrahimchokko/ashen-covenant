const src=require('fs').readFileSync('scripts/test_act1.js','utf8');
const pre=src.slice(0,src.indexOf(' for(const cls of CLASS_IDS)'));
const body=`
 newGame('ranger');enterRefuge();leaveRefuge();S.look={body:'Masculine'};
 S.completed=true;S.phase='done';checkpoint();const slot=S.slot;
 const restore=()=>{checkpoint();assert(!saveFailed);const d=readSlot(slot);assert(d);resumeHero(d);assert.equal(S.act,2);assert.equal(S.slot,slot);assert(!S._nave);assert.equal(BOSS.id,ACT2.boss.id)};
 startAct2();assert(!S.completed);assert.equal(readSlot(slot).act,2);
 S._nave={};S._nave.circular=S._nave;
 const fonts=S.enemies.filter(e=>e.id==='font');
 dealDamage(fonts[0],99999);S.p.x=726;S.p.y=855;restore();
 assert.equal(S.fontsLeft,2);assert.equal(S.props.length,1);assert.equal(S.p.x,726);
 for(const e of S.enemies.filter(e=>e.id==='font'))dealDamage(e,99999);
 assert.equal(S.phase,'crypt');S.kills=7;restore();assert.equal(S.kills,7);
 for(let i=7;i<15;i++){spawnEnemy('risen_skeleton',900,650,false);dealDamage(S.enemies.at(-1),99999)}
 assert.equal(S.phase,'boss');spawnBoss();S.boss.hp-=130;const hp=S.boss.hp;S.boss._vespera={phase:'test',next:2};restore();
 assert.equal(S.boss.hp,hp);assert(S.enemies.includes(S.boss));assert.equal(S.boss._vespera.next,2);
 dealDamage(S.boss,999999);restore();assert.equal(S.phase,'done');assert(!S.boss);
 victory();restore();assert(S.completed&&S.over);
 localStorage.setItem(SAVE_PREFIX+slot,'{');assert(readSlot(slot)?.act===2);
 newGame('paladin');assert.equal(BOSS.id,BOSS1.id);
 console.log('Act II entrance, fonts, crypt, boss, loot, completion, corrupted primary and new hero passed');
})`;
new Function('require',pre+body+'`,env)')(require);

