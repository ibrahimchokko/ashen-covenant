// Run from project root. Uses an isolated Chrome profile and never reloads an existing tab.
const {spawn}=require('node:child_process'), path=require('node:path'),fs=require('node:fs');
const tool=require('node:module').createRequire(path.resolve(process.argv[2]||'D:/AshenTools/web','package.json'));
const url='http://127.0.0.1:8765/act1_prototype.html', out=process.argv[3]||'phase3-preview';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 let server,b;
 const errors=[];
 try {
  for(const file of ['acolyte_wren.glb','assassin_f.glb','bone_colossus.glb']){
   const bytes=fs.readFileSync(path.join('assets/web',file));
   const {issues}=await tool('gltf-validator').validateBytes(bytes);
   if(issues.numErrors || bytes.length>=fs.statSync(path.join('assets',file)).size)throw Error('Invalid or oversized '+file);
   console.log(file,bytes.length,'bytes',issues.numWarnings,'warnings');
  }
  const source=fs.readFileSync('act1_prototype.html','utf8');
  async function serving(){
    const res=await fetch(url,{signal:AbortSignal.timeout(4000)}).catch(()=>null);
    if(!res)return false;
    if((await res.text())!==source)throw Error('Different server on port 8765');
    return true;
  }
  if(!await serving()){
   server=spawn('python',['-m','http.server','8765','--bind','127.0.0.1'],{windowsHide:true,stdio:'ignore'});
   for(let i=0;i<30&&!await serving();i++)await sleep(300);
   if(!await serving())throw Error('Server unavailable');
  }
  fs.mkdirSync(out,{recursive:true});
  b=await tool('playwright').chromium.launch({channel:'chrome',timeout:90000});
  const page=await b.newPage({viewport:{width:1366,height:768}});
  page.on('pageerror',e=>{console.error(e.message);errors.push(e.message)});
  const shot=name=>page.screenshot({path:path.join(out,name+'.jpg'),quality:88});
  page.setDefaultTimeout(45000);
  page.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
  page.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log(m.text().slice(0,160))});
  await page.goto(url);
  await page.locator('#newHero').click();
  await page.locator('#classes .cls').first().click();
  await page.waitForFunction(()=>dressed.get(CREATOR)?.solid&&CREATOR.renderedModel===dressed.get(CREATOR).name);
  await shot('creation');
  await page.locator('#nextPose').click();
  await page.waitForFunction(()=>CREATOR.poseName==='Walk');
  await page.locator('#cGo').click();
  await page.waitForFunction(()=>dressed.get(S?.p)?.solid&&S.p.renderedModel===dressed.get(S.p).name);
  await sleep(1500);await shot('arrival');
  await page.keyboard.press('j');
  await page.locator('[data-bell="Oswin"]').click();
  await page.evaluate(()=>{
   S.paused=true;closePanel();
   for(const d of deeds.slice(0,6))for(let i=0;i<d[3][0];i++)markDeed(d[0]);
   openPanel('journal')
  });
  for(const k of ['kills','skills','rolls','strikes','elite'])await page.locator('[data-wear="'+k+'"]').click();
  if(!await page.locator('[data-wear=boss]').isDisabled())throw Error('six titles');
  await page.locator('[data-wear=elite]').click();await page.locator('[data-wear=boss]').click();
  await page.locator('[data-pin=kills]').click();await shot('journal');
  console.log(await page.evaluate(()=>{
    closePanel();const before=pStats().dmg;
    for(let i=0;i<20;i++)markDeed('kills');
    if(pStats().dmg<=before)throw Error('upgrade');
    checkpoint();const data=readSlot(String(S.slot));resumeHero(data);
    if(S.chronicle.active.length!==5||S.chronicle.pin!=='kills'||rankOf(deeds[0])!==2)throw Error('save');
    S.paused=true;spawnEnemy('risen_skeleton',S.p.x+90,S.p.y,false);
    for(const kind of ['rolls','strikes','skills']){
     for(let i=0;i<12;i++)observeMove(kind);
     if(tactic()!==kind)throw Error(kind)
    }
    return [S.chronicle.active,pressure(),tactic()]
  }));
  await page.evaluate(()=>{setView('painted');for(const id of Object.keys(ART))likeness(id,S.p,S.p.x,S.p.y,110,S.t)});
  await page.waitForFunction(()=>[...effigies.values()].filter(Boolean).length===39);
  const sheet=await page.evaluate(()=>{
   const c=surface(910,750),g=c.getContext('2d'),old=ctx;ctx=g;g.fillStyle='#22242b';g.fillRect(0,0,910,750);
   try{Object.keys(ART).forEach((id,i)=>{
    const h=Math.min(111,122*ART[id].height/ART[id].width);
    likeness(id,S.p,i%7*130+65,Math.floor(i/7)*125+117,h,S.t);
   })}finally{ctx=old}
   return c.toDataURL()
  });
  fs.writeFileSync(path.join(out,'cast.png'),Buffer.from(sheet.split(',')[1],'base64'));
  console.log('All 39 rigs loaded');
  if(errors.length)throw Error(errors.join('\n'));
 }finally{if(b)await b.close();if(server)server.kill()}
})().catch(e=>{console.error(e);process.exitCode=1});
