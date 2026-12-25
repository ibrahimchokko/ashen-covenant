/* Ashen Covenant — sound and music.
   Every sound is synthesised by this file: no samples, no downloads, no licences.
   ashSynth()  the instruments and the score. Pure maths, runs in a worker (and in node for tests).
   SND         the player: SND.on(event, at, info) from gameplay, SND.tick() once a frame.
   It keeps its own random stream, so sound never disturbs seeded gameplay tests. */
function ashSynth(){
'use strict';
const TAU=Math.PI*2,SR=32000,MR=24000;
const rnd=seed=>{let s=seed|0;return()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};

// ---------------------------------------------------------------- one-shot kit
function kit(sec,seed){
 const o=new Float32Array(Math.round(sec*SR)),r=rnd(seed);
 const env=(i,n,a,c)=>(i<a?i/a:Math.exp(-c*(i-a)/(n-a)))*Math.min(1,(n-i)/(n*.1+1));
 const bell=(i,n,p)=>{const u=Math.pow(i/n,p);return Math.sin(Math.PI*u)**2};
 const path=(f,u)=>{if(typeof f==='number')return f;const x=u*(f.length-1),j=Math.min(f.length-2,x|0);return f[j]*Math.pow(f[j+1]/f[j],x-j)};
 const svf=()=>{let a=0,b=0,g=0,k=1,a1=0,lp=0,bp=0,hp=0;return{set(fc,q){g=Math.tan(Math.PI*Math.min(fc,SR*.46)/SR);k=1/q;a1=1/(1+g*(g+k))},
  run(x){const v3=x-b,v1=a1*(a+g*v3),v2=b+g*v1;a=2*v1-a;b=2*v2-b;lp=v2;bp=v1*k;hp=x-k*v1-v2;return bp},lp:()=>lp,hp:()=>hp}};
 const k={o,r,v:(x,s=.07)=>x*(1+(r()*2-1)*s),
  tone({t=0,d=.2,f=200,to=f,bend=5,a=.002,g=1,c=5,fm=0,ratio=1.5,fmc=4,vib=0,vr=6,shape}){
   const s=Math.round(t*SR),n=Math.round(d*SR),A=Math.max(1,a*SR);let ph=r()*.01,mp=0;
   for(let i=0;i<n&&s+i<o.length;i++){const u=i/n,fr=to*Math.pow(f/to,Math.exp(-bend*u))*(vib?1+vib*Math.sin(TAU*vr*i/SR):1);
    mp+=fr*ratio/SR;ph+=fr/SR;
    o[s+i]+=g*(shape==='bell'?bell(i,n,.8):env(i,n,A,c))*Math.sin(TAU*ph+(fm?fm*Math.exp(-fmc*u)*Math.sin(TAU*mp):0))}
  },
  hiss({t=0,d=.2,f=1000,q=.8,mode='bp',a=.002,g=1,c=5,shape,p=.8}){
   const s=Math.round(t*SR),n=Math.round(d*SR),A=Math.max(1,a*SR),F=svf();
   for(let i=0;i<n&&s+i<o.length;i++){if(!(i&15))F.set(path(f,i/n),q);const x=F.run(r()*2-1);
    o[s+i]+=g*(shape==='bell'?bell(i,n,p):env(i,n,A,c))*(mode==='bp'?x:mode==='lp'?F.lp():F.hp())}
  },
  // Struck objects: [frequency, level, decay seconds]
  modal({t=0,parts,g=1,rate=1}){
   const s=Math.round(t*SR);
   for(const [f,l,dec] of parts){let ph=r(),e=l*g;const n=Math.min(o.length-s,dec*5*SR|0),m=Math.exp(-1/(dec*SR)),w=f*rate/SR;
    if(f*rate>SR*.45)continue;for(let i=0;i<n;i++){o[s+i]+=e*Math.min(1,i/24)*Math.min(1,(n-i)/600)*Math.sin(TAU*ph);ph+=w;e*=m}}
  },
  grit({t=0,d=.3,rate=300,f=1800,q=1.5,g=1,c=4}){
   const s=Math.round(t*SR),n=Math.round(d*SR),F=svf();F.set(f,q);
   for(let i=0;i<n&&s+i<o.length;i++){const u=i/n,x=r()<rate/SR*(1-u*.6)?(r()*2-1)*6:0;o[s+i]+=g*Math.exp(-c*u)*F.run(x)*Math.min(1,(n-i)/800)}
  },
  // Throats: a rough pulse train and breath through moving formants
  throat({t=0,d=.6,f=90,jit=.04,form=[[500,5,1],[1100,7,.6],[2300,8,.3]],breath=.25,g=1,a=.05,c=2,rough=.35,shape}){
   const s=Math.round(t*SR),n=Math.round(d*SR),A=Math.max(1,a*SR),F=form.map(()=>svf());let ph=0,cyc=0,j=1;
   for(let i=0;i<n&&s+i<o.length;i++){const u=i/n;
    ph+=path(f,u)*j/SR;if(ph>=1){ph-=1;cyc++;j=1+(r()*2-1)*jit}
    const pulse=(1-ph)*(1-ph)*(1+rough*(cyc&1?1:-1))-.33,x=pulse*(1-breath)+(r()*2-1)*breath;let y=0;
    for(let m=0;m<form.length;m++){if(!(i&31))F[m].set(path(form[m][0],u),form[m][1]);y+=F[m].run(x)*form[m][2]}
    o[s+i]+=g*y*(shape==='bell'?bell(i,n,.7):env(i,n,A,c))}
  },
  pluck({t=0,d=1,f=220,g=1,bright=.5}){
   const s=Math.round(t*SR),n=Math.min(o.length-s,d*SR|0),N=Math.max(2,Math.round(SR/f)),b=new Float32Array(N);let z=0;
   for(let i=0;i<N;i++)b[i]=z+=bright*((r()*2-1)-z);
   for(let i=0,j=0;i<n;i++){const x=b[j],y=b[(j+1)%N];o[s+i]+=g*x*Math.min(1,i/40)*Math.min(1,(n-i)/800);b[j]=(x+y)*.498;j=(j+1)%N}
  },
  drive(x){const c=1/Math.tanh(x);for(let i=0;i<o.length;i++)o[i]=Math.tanh(o[i]*x)*c},
  // Short stone tail for the big moments
  hall(sec,mix){room(o,null,SR,sec,mix)}
 };
 return k
}
// Four crossed delay lines. Works in place on one or two channels.
function room(L,R,sr,sec,mix,damp=.35){
 const T=[.0297,.0371,.0411,.0437].map(x=>Math.round(x*sr*1.35)),B=T.map(n=>new Float32Array(n)),p=[0,0,0,0],z=[0,0,0,0],G=T.map(n=>Math.pow(.001,n/sr/sec));
 for(let i=0;i<L.length;i++){
  const x=R?(L[i]+R[i])*.5:L[i],a=B[0][p[0]],b=B[1][p[1]],c=B[2][p[2]],d=B[3][p[3]],m=(a+b+c+d)*.5,y=[a-m,b-m,c-m,d-m];
  for(let j=0;j<4;j++){z[j]+=(1-damp)*(y[j]*G[j]-z[j]);B[j][p[j]]=x*.5+z[j];if(++p[j]>=T[j])p[j]=0}
  L[i]+=mix*(a+c);if(R)R[i]+=mix*(b+d)
 }
}
// Same loudness for everything (loudest 50 ms, bass discounted), then a soft ceiling.
function level(o,db){
 let z=0,e=0,best=1e-9;const n=SR*.05|0,q=new Float32Array(n),h=1-Math.exp(-TAU*140/SR);let dc=0;
 for(let i=0;i<o.length;i++){dc+=.0008*(o[i]-dc);o[i]-=dc;z+=h*(o[i]-z);const x=(o[i]-z)+z*.45,s=x*x;e+=s-q[i%n];q[i%n]=s;if(e>best)best=e}
 const g=Math.pow(10,db/20)/Math.sqrt(best/n);
 for(let i=0;i<o.length;i++){let x=o[i]*g;const a=Math.abs(x);if(a>.7)x=Math.sign(x)*(.7+.27*Math.tanh((a-.7)/.27));o[i]=x}
 return o
}

// ---------------------------------------------------------------- sound recipes: [seconds, variants, loudness dB, recipe]
const steel=[[1480,.8,.22],[2210,1,.3],[3180,.7,.24],[4460,.5,.16],[5920,.35,.1]],bone=[[640,1,.03],[1120,.8,.024],[1830,.7,.018],[2710,.4,.012]],glass=[[2350,.8,.16],[3620,1,.2],[5180,.7,.13],[7100,.5,.09]];
const chime=(k,t,f,g=1,d=.7)=>k.modal({t,g,parts:[[f,1,d],[f*2.76,.45,d*.5],[f*5.4,.2,d*.22],[f*.5,.35,d*1.1]]});
const thump=(k,f,d,g=1,t=0)=>k.tone({t,d,f:f*2.6,to:f,bend:9,g,c:5});
const FX={
 swing:[.26,4,-23,k=>{k.hiss({d:k.v(.23),f:[420,k.v(2300),700],q:1.1,shape:'bell',p:.75});k.hiss({d:.2,f:[2500,5200,2500],q:.7,g:.25,shape:'bell',p:.8})}],
 heave:[.46,3,-20,k=>{k.hiss({d:k.v(.42),f:[140,k.v(820),220],q:1,shape:'bell',p:.8});k.hiss({d:.4,f:[700,2100,600],q:.8,g:.35,shape:'bell',p:.85});k.tone({d:.4,f:58,to:74,g:.35,shape:'bell'})}],
 thrust:[.2,3,-23,k=>{k.hiss({d:k.v(.16),f:[700,k.v(4200)],q:1.3,shape:'bell',p:.6})}],
 bow:[.42,3,-20,k=>{k.pluck({d:.16,f:k.v(150),g:.8,bright:.7});k.hiss({d:.03,f:2600,q:.8,g:.8,c:7});k.hiss({t:.012,d:.26,f:[3400,1300],q:1.6,g:.4,shape:'bell',p:.45})}],
 boltshot:[.4,2,-18,k=>{k.modal({parts:[[310,1,.03],[720,.7,.02],[1650,.5,.014]]});thump(k,75,.14,.8);k.hiss({t:.01,d:.24,f:[3000,1000],q:1.5,g:.4,shape:'bell',p:.4})}],
 gun:[.75,2,-13,k=>{k.hiss({d:.32,f:[5200,500],q:.6,g:1.2,c:9});thump(k,44,.36,1.3);k.hiss({t:.02,d:.7,f:[900,180],q:.6,mode:'lp',g:.6,c:5});k.drive(2.2)}],
 orb:[.4,3,-22,k=>{const f=k.v(330);k.tone({d:.32,f:f*2.2,to:f,bend:4,g:.6,fm:1.6,ratio:2.01,c:5});k.hiss({d:.3,f:[1200,3600],q:2,g:.35,shape:'bell',p:.6})}],
 cut:[.24,4,-17,k=>{k.hiss({d:.07,f:[5200,2200],q:.8,g:.9,c:6});thump(k,k.v(82),.13,.9);k.hiss({t:.008,d:.16,f:[1500,420],q:.9,g:.75,c:6})}],
 bash:[.34,4,-15,k=>{thump(k,k.v(58),.24,1.3);k.hiss({d:.1,f:[1700,320],q:.7,g:.9,c:6});k.grit({t:.01,d:.2,rate:240,f:900,g:.5})}],
 thunk:[.22,3,-18,k=>{thump(k,k.v(110),.1,.9);k.modal({parts:[[430,.6,.02],[980,.4,.012]]});k.hiss({d:.05,f:2600,q:.8,g:.6,c:7})}],
 m_flesh:[.2,3,-23,k=>{k.hiss({d:.16,f:[900,240],q:1.4,c:5});k.tone({d:.09,f:260,to:95,g:.4,fm:2,ratio:.7})}],
 m_bone:[.2,4,-22,k=>{const w=k.v(1,.14);k.modal({parts:bone,rate:w});k.modal({t:.028+k.r()*.02,parts:bone,rate:w*1.24,g:.5})}],
 m_steel:[.6,3,-22,k=>{k.modal({parts:steel.map(([f,g,d])=>[f*.72,g,d*.7]),rate:k.v(1)});k.hiss({d:.03,f:4200,q:.8,g:.8,c:7})}],
 m_glass:[.6,3,-21,k=>{k.modal({parts:glass,rate:k.v(.8)});k.hiss({d:.04,f:5200,q:.7,g:.5,c:6});k.modal({t:.03,parts:glass,rate:k.v(1.1),g:.4})}],
 m_wood:[.22,3,-21,k=>{k.modal({parts:[[270,1,.034],[610,.8,.025],[1240,.45,.014]],rate:k.v(1,.12)});k.grit({d:.14,rate:260,f:2100,g:.35})}],
 crit:[.5,3,-14,k=>{thump(k,40,.4,1.4);k.hiss({d:.05,f:[7000,2600],q:.7,g:1,c:6});k.modal({t:.004,parts:steel,rate:1.18,g:.22});k.hiss({t:.01,d:.3,f:[1400,240],q:.7,g:.6,c:6});k.drive(1.6)}],
 slam:[1.25,3,-10,k=>{thump(k,34,.85,1.7);thump(k,62,.3,.8);k.hiss({d:.55,f:[1500,130],q:.6,mode:'lp',g:1.3,c:6});k.grit({t:.05,d:.95,rate:420,f:1100,q:1,g:.75,c:4});k.grit({t:.09,d:.8,rate:180,f:3000,g:.3});k.drive(1.9)}],
 parry:[1,3,-13,k=>{k.modal({parts:steel,rate:k.v(1,.04)});k.modal({parts:steel.map(([f,g,d])=>[f*1.013,g*.7,d*1.3])});k.hiss({d:.035,f:6200,q:.6,g:1.6,c:7});thump(k,96,.09,.5)}],
 dodge:[.34,3,-25,k=>{k.hiss({d:.28,f:[260,1150,360],q:.7,shape:'bell',p:.65});k.grit({t:.16,d:.16,rate:300,f:1500,g:.25})}],
 step_grass:[.16,5,-35,k=>{k.hiss({d:.12,f:[k.v(2600,.2),1300],q:.7,a:.012,c:4});k.tone({d:.05,f:120,to:70,g:.25});k.grit({d:.1,rate:260,f:3600,g:.3})}],
 step_stone:[.13,5,-33,k=>{k.tone({d:.05,f:k.v(190),to:88,g:.7});k.hiss({d:.05,f:k.v(1500,.2),q:1,g:.6,c:6});k.grit({t:.02,d:.08,rate:260,f:2400,g:.35})}],
 step_wet:[.26,4,-31,k=>{k.hiss({d:.2,f:[700,1900,800],q:1.2,a:.012,c:4});k.tone({t:.03,d:.08,f:k.v(380,.2),to:760,bend:3,g:.3});k.tone({t:.09,d:.06,f:520,to:980,bend:3,g:.16})}],
 hurt:[.42,3,-15,k=>{thump(k,k.v(64),.26,1.2);k.hiss({d:.12,f:[2200,420],q:.8,g:.8,c:6});k.modal({t:.01,parts:steel.map(([f,g,d])=>[f*.5,g*.3,d*.5])});k.throat({t:.02,d:.24,f:[150,104],form:[[620,5,1],[1080,7,.6],[2500,8,.2]],breath:.3,g:.5,a:.02,c:4});k.drive(1.4)}],
 heart:[.6,1,-24,k=>{thump(k,42,.16,1);thump(k,36,.2,.7,.2)}],
 potion:[.95,2,-20,k=>{k.hiss({d:.03,f:900,q:3,g:1.3,c:6});for(let i=0;i<4;i++)k.tone({t:.1+i*.105,d:.08,f:k.v(230,.1),to:k.v(500,.1),bend:3,g:.6});chime(k,.46,1174.7,.16,.3);chime(k,.56,1760,.13,.3)}],
 level:[2.8,1,-12,k=>{[293.7,440,587.3,698.5,880].forEach((f,i)=>chime(k,i*.1,f,.5,.9));for(const f of [146.8,220,293.7,349.2])k.tone({t:.32,d:2.2,f,a:.45,g:.24,c:2.6,vib:.004});thump(k,46,.7,1.1,.4);k.hiss({t:.1,d:1.2,f:[1500,6500],q:1,g:.18,shape:'bell',p:.7});k.hall(1.8,.4)}],
 die:[3,1,-12,k=>{thump(k,36,1,1.4);k.tone({t:.05,d:2.6,f:146.8,to:69,bend:1.3,a:.06,g:.5,fm:.8,ratio:.5,c:2.4});k.tone({t:.05,d:2.6,f:155.6,to:73.4,bend:1.3,a:.06,g:.4,c:2.4});chime(k,.2,220,.32,1.3);k.hall(2.2,.5)}],
 kill_bone:[.8,4,-19,k=>{for(let i=0;i<9;i++)k.modal({t:.02+i*i*.0062+k.r()*.025,parts:bone,rate:k.v(1.05,.3),g:1-i*.075});thump(k,86,.13,.7)}],
 kill_flesh:[.55,3,-19,k=>{k.hiss({d:.3,f:[1300,220],q:1.6,g:1,c:4});k.throat({t:.03,d:.4,f:[118,64],form:[[420,4,1],[900,6,.5],[2100,7,.2]],breath:.4,g:.9,a:.03,c:3});thump(k,60,.2,.8,.14)}],
 kill_beast:[.62,3,-18,k=>{k.throat({d:.5,f:[330,470,180],form:[[[900,1400,700],4,1],[[2100,2700,1700],6,.55]],breath:.3,g:1,a:.02,c:3,rough:.2});thump(k,64,.2,.7,.2)}],
 kill_husk:[.6,3,-20,k=>{k.grit({d:.42,rate:700,f:2300,q:1.3,g:1.1,c:3});k.hiss({d:.2,f:[1100,300],q:1.4,g:.8,c:4});k.modal({parts:[[390,.6,.04],[860,.4,.025]],rate:k.v(1)})}],
 alert_bone:[.6,3,-25,k=>{for(let i=0;i<7;i++)k.modal({t:i*.062+k.r()*.02,parts:bone,rate:k.v(1.35,.2),g:.5+.5*Math.sin(i)});k.throat({d:.5,f:[82,66],form:[[380,5,1],[820,7,.4]],breath:.55,g:.5,a:.08,shape:'bell'})}],
 alert_beast:[.95,3,-20,k=>{k.throat({d:.86,f:[58,96,70],form:[[[320,620,380],4,1],[[980,1500,1000],6,.6],[2400,7,.25]],breath:.28,g:1,rough:.6,jit:.1,shape:'bell'})}],
 alert_flesh:[1,3,-23,k=>{k.throat({d:.9,f:[92,124,80],form:[[[430,650,360],6,1],[[1000,1250,850],8,.5],[2500,9,.2]],breath:.35,g:1,rough:.3,jit:.06,shape:'bell'})}],
 alert_husk:[.55,3,-25,k=>{for(let i=0;i<11;i++)k.modal({t:i*.036+k.r()*.012,parts:[[1900,.8,.009],[3300,.7,.007],[4800,.4,.005]],rate:k.v(1,.2)});k.hiss({d:.45,f:[2500,4200,2600],q:2,g:.25,shape:'bell'})}],
 alert_caster:[1.1,3,-25,k=>{k.hiss({d:1,f:[1100,2500,900],q:3.2,shape:'bell'});k.hiss({t:.05,d:.9,f:[2900,3700,2400],q:4,g:.5,shape:'bell'});k.tone({d:1,f:110,to:116,g:.35,vib:.02,shape:'bell'});k.tone({d:1,f:116.5,to:110,g:.3,shape:'bell'})}],
 alert_giant:[1.3,2,-18,k=>{k.throat({d:1.2,f:[40,54,34],form:[[[210,340,200],4,1],[[620,820,540],6,.6],[1700,7,.2]],breath:.25,g:1,rough:.6,jit:.1,shape:'bell'});thump(k,40,.3,.6)}],
 foe_swing:[.3,3,-28,k=>k.hiss({d:.26,f:[330,k.v(1350),480],q:1,shape:'bell',p:.7})],
 foe_shot:[.42,3,-24,k=>{k.tone({d:.36,f:720,to:210,bend:3,g:.5,fm:2.4,ratio:1.37,c:4});k.hiss({d:.3,f:[2400,700],q:1.6,g:.7,c:4})}],
 // magic
 fire:[.85,3,-16,k=>{k.hiss({d:.7,f:[240,1500,320],q:.7,g:1.1,shape:'bell',p:.5});k.hiss({d:.3,f:[3600,900],q:.7,g:.5,c:5});k.grit({t:.06,d:.7,rate:120,f:2600,q:1,g:.9,c:3});thump(k,52,.35,.9)}],
 frost:[.85,3,-19,k=>{for(let i=0;i<7;i++)k.modal({t:i*.034+k.r()*.02,parts:glass,rate:k.v(.62+i*.085,.05),g:.4});k.hiss({d:.6,f:[6800,3000],q:.8,g:.3,a:.03,c:4});k.grit({t:.02,d:.3,rate:300,f:4600,g:.5})}],
 storm:[.7,3,-14,k=>{for(let i=0;i<6;i++)k.hiss({t:i*.034*k.v(1,.5),d:.05+k.r()*.05,f:[k.v(5200,.4),1500],q:.7,g:1.1-i*.13,c:5});k.tone({d:.36,f:118,to:96,g:.45,fm:7,ratio:3.02,fmc:3,c:5});k.hiss({t:.05,d:.6,f:[800,140],q:.6,mode:'lp',g:.8,c:4});k.drive(1.7)}],
 blood:[.7,3,-18,k=>{k.hiss({d:.55,f:[300,1100,190],q:1.8,g:1,shape:'bell',p:.55});for(let i=0;i<5;i++)k.tone({t:.03+i*.06,d:.09,f:k.v(210,.25),to:k.v(120,.2),g:.5,fm:1.2,ratio:.5});thump(k,48,.3,.9,.1)}],
 void:[1.05,3,-17,k=>{k.tone({d:.95,f:104,to:46,bend:2,a:.12,g:.8,fm:3,ratio:1.007,fmc:.6,c:3});k.tone({d:.95,f:110,to:49,bend:2,a:.12,g:.6,fm:2,ratio:2.01,c:3});k.hiss({d:.7,f:[3400,280],q:2.6,g:.5,shape:'bell',p:.45})}],
 holy:[1.4,2,-17,k=>{for(const [f,g] of [[293.7,.5],[440,.45],[587.3,.4],[740,.26]]){k.tone({d:1.2,f,a:.05,g:g*.7,c:3,vib:.005});chime(k,.01,f*2,g*.35,.5)}k.hiss({d:.8,f:[2600,7200],q:1,g:.2,shape:'bell',p:.5});k.hall(1.4,.3)}],
 poison:[.75,3,-20,k=>{for(let i=0;i<9;i++)k.tone({t:.02+i*.06*k.v(1,.3),d:.07,f:k.v(260,.35),to:k.v(640,.3),bend:3,g:.55});k.hiss({d:.65,f:[1700,3300,1500],q:1.2,g:.4,shape:'bell',p:.6})}],
 physical:[.5,3,-18,k=>{k.hiss({d:.34,f:[260,1700,500],q:.9,g:.9,shape:'bell',p:.6});thump(k,58,.26,1,.03)}],
 warp:[.75,2,-18,k=>{k.hiss({d:.34,f:[400,4600],q:1.6,g:.8,shape:'bell',p:1.7});k.tone({d:.34,f:170,to:640,bend:-2.2,g:.4,shape:'bell'});thump(k,54,.3,.9,.32);k.hiss({t:.32,d:.34,f:[3200,500],q:1,g:.5,c:5})}],
 beam:[.9,2,-13,k=>{k.tone({d:.7,f:196,to:92,bend:2,g:.8,fm:5,ratio:1.5,fmc:2,c:4});k.hiss({d:.6,f:[6200,900],q:.8,g:.8,c:4});thump(k,44,.5,1.2);k.drive(1.6)}],
 // spoils and menus
 drop:[.5,3,-25,k=>{thump(k,150,.05,.5);k.modal({parts:steel.map(([f,g,d])=>[f*.8,g*.6,d*.45]),rate:k.v(1,.12)});k.modal({t:.09,parts:steel.map(([f,g,d])=>[f*.86,g*.3,d*.3])})}],
 drop_rare:[1.4,1,-19,k=>{chime(k,0,587.3,.6,.6);chime(k,.11,880,.5,.6);k.modal({parts:steel,rate:.8,g:.12});k.hall(1.2,.25)}],
 drop_epic:[2,1,-16,k=>{[587.3,740,880,1174.7].forEach((f,i)=>chime(k,i*.085,f,.5,.8));k.tone({d:1.5,f:146.8,a:.08,g:.4,c:3});k.hall(1.8,.35)}],
 drop_god:[3.6,1,-11,k=>{k.modal({parts:[[73.4,1.2,1.5],[146.8,.8,1.2],[203,.6,1],[311,.5,.8],[467,.35,.6],[742,.25,.4]]});[293.7,440,587.3,880,1174.7].forEach((f,i)=>chime(k,.25+i*.12,f,.36,1));k.hiss({t:.1,d:2,f:[1400,7600],q:1,g:.15,shape:'bell'});thump(k,36,1,1.2);k.hall(2.6,.5)}],
 pick:[.3,3,-24,k=>{k.hiss({d:.15,f:[1500,720],q:.9,g:.7,a:.02,c:4});k.modal({t:.05,parts:steel.map(([f,g,d])=>[f,g*.4,d*.3]),rate:k.v(.9)})}],
 pick_flask:[.4,2,-24,k=>{k.modal({parts:glass.map(([f,g,d])=>[f*.55,g,d*.6]),rate:k.v(1)});k.tone({t:.06,d:.08,f:320,to:560,bend:3,g:.4})}],
 equip:[.42,3,-22,k=>{k.hiss({d:.16,f:[900,1900,700],q:.8,g:.8,shape:'bell'});k.modal({t:.14,parts:steel.map(([f,g,d])=>[f*.62,g*.6,d*.35]),rate:k.v(1)});thump(k,120,.06,.6,.14)}],
 anvil:[1.6,1,-13,k=>{for(const [t,g] of [[0,.8],[.24,1]]){k.modal({t,g,parts:steel.map(([f,l,d])=>[f*.83,l,d*1.4])});thump(k,92,.1,.9,t);k.hiss({t,d:.03,f:5200,q:.7,g:1,c:6})}chime(k,.34,1174.7,.2,.6);k.hall(1,.2)}],
 salvage:[.6,2,-20,k=>{k.grit({d:.36,rate:600,f:1700,g:1.2,c:3});k.modal({parts:steel.map(([f,g,d])=>[f*.56,g*.6,d*.3])});chime(k,.18,1568,.18,.25);chime(k,.25,1975,.14,.25)}],
 shard:[.5,3,-28,k=>chime(k,0,k.v(1760,.12),.6,.2)],
 deny:[.3,1,-23,k=>{thump(k,104,.1,1);thump(k,92,.12,1,.12);k.hiss({d:.04,f:500,q:1,g:.4})}],
 click:[.09,2,-28,k=>{k.modal({parts:[[620,1,.012],[1420,.6,.008],[2900,.3,.004]],rate:k.v(1)});k.hiss({d:.012,f:3200,q:.8,g:.4})}],
 open:[.32,2,-26,k=>{k.hiss({d:.24,f:[600,1900],q:.8,g:.9,shape:'bell',p:.7});k.modal({t:.13,parts:[[340,.8,.025],[790,.5,.016]]})}],
 close:[.28,2,-27,k=>{k.hiss({d:.2,f:[1700,520],q:.8,g:.9,shape:'bell',p:.55});k.modal({t:.1,parts:[[280,.8,.028],[640,.5,.016]]})}],
 rune:[.8,2,-21,k=>{chime(k,0,k.v(880,.01),.5,.4);chime(k,.07,1318.5,.3,.35);k.grit({d:.14,rate:260,f:3300,g:.4})}],
 // places and bosses
 beacon:[2.6,1,-13,k=>{k.hiss({d:1.5,f:[170,1150,300],q:.6,g:1.2,shape:'bell',p:.42});k.grit({t:.2,d:2.2,rate:90,f:2300,q:1,g:.9,c:2.4});thump(k,46,.6,1.2,.08);for(const f of [146.8,220,293.7])k.tone({t:.35,d:2,f,a:.4,g:.2,c:2.6});k.hall(1.8,.3)}],
 font:[2.4,1,-10,k=>{for(let i=0;i<13;i++)k.modal({t:i*.028+k.r()*.05,parts:glass,rate:k.v(.7,.35),g:.7-i*.035});thump(k,38,.9,1.6);k.hiss({d:1.3,f:[2300,240],q:.8,g:.9,c:4});k.hiss({t:.12,d:1.5,f:[420,1050,300],q:1.6,g:.5,shape:'bell',p:.6});k.throat({t:.06,d:1.6,f:[392,233],form:[[700,5,1],[1150,7,.6],[2700,9,.3]],breath:.3,g:.4,a:.08,c:2.4});k.hall(2.4,.4)}],
 gate:[3,1,-12,k=>{for(let i=0;i<22;i++)k.modal({t:.05+i*.092*k.v(1,.06),parts:steel.map(([f,g,d])=>[f*.34,g,d*.35]),rate:k.v(1,.12),g:.32});k.throat({d:2.5,f:[34,47,30],form:[[190,3,1],[430,5,.6],[1250,9,.22]],breath:.2,g:1,rough:.7,jit:.2,shape:'bell'});thump(k,36,.8,1.6,2.15);k.hall(1.8,.3)}],
 attune:[2.2,1,-17,k=>{for(const [f,t] of [[220,0],[329.6,.16],[440,.32],[659.3,.48]]){k.tone({t,d:1.6,f,a:.16,g:.3,c:3,vib:.006,vr:4});chime(k,t,f*2,.2,.8)}k.hall(2,.4)}],
 travel:[1.5,1,-15,k=>{k.hiss({d:.8,f:[260,5200],q:1.2,g:.9,shape:'bell',p:1.6});k.tone({d:.8,f:110,to:440,bend:-2,g:.4,shape:'bell'});thump(k,48,.5,1.1,.74);chime(k,.76,880,.3,.7);k.hiss({t:.74,d:.6,f:[4800,600],q:.9,g:.5,c:4});k.hall(1.6,.35)}],
 quest:[2.4,1,-15,k=>{const horn=(t,f,d,g)=>{for(const [m,l] of [[1,1],[2,.55],[3,.32],[4,.15]])k.tone({t,d,f:f*m*.985,to:f*m,bend:8,a:.07,g:g*l,c:1.7,vib:.003})};horn(0,146.8,.8,.5);horn(.42,220,1.6,.5);horn(.42,146.8,1.6,.35);thump(k,52,.5,.9,.42);k.hall(2,.4)}],
 malakor:[2.6,1,-8,k=>{k.throat({d:1.9,f:[46,78,38],form:[[[300,560,260],3.5,1],[[820,1280,700],5,.75],[2300,7,.3]],breath:.24,g:1.3,rough:.7,jit:.14,shape:'bell'});k.throat({d:1.9,f:[69,104,57],form:[[[420,700,380],5,1]],breath:.3,g:.5,rough:.5,jit:.1,shape:'bell'});k.modal({t:.05,parts:steel.map(([f,g,d])=>[f*.3,g*.5,d*1.6])});thump(k,34,1.2,1.4,.1);k.drive(1.8);k.hall(2,.35)}],
 vespera:[3,1,-9,k=>{for(const [f,g] of [[[415,466,392],1],[[440,494,415],.8],[[622,698,587],.55]])k.throat({d:2.3,f,form:[[850,5,1],[1250,7,.7],[2900,9,.4]],breath:.2,g,rough:.06,jit:.012,shape:'bell'});k.tone({d:2.3,f:58,to:49,g:.9,fm:1,ratio:.5,shape:'bell'});thump(k,38,1,1.2,.9);k.hall(2.6,.55)}],
 dread:[1.2,1,-20,k=>{k.tone({d:1.15,f:73.4,to:146.8,bend:-1.6,g:.8,fm:1.4,ratio:1.01,shape:'bell'});k.hiss({d:1.15,f:[300,1900],q:1.8,g:.5,shape:'bell',p:1.7})}],
 cleave:[1,2,-11,k=>{k.hiss({d:.42,f:[180,1500,260],q:.8,g:1.3,shape:'bell',p:.6});k.modal({t:.13,parts:steel.map(([f,g,d])=>[f*.45,g*.6,d*1.1])});thump(k,42,.5,1.4,.12);k.grit({t:.16,d:.5,rate:260,f:1500,g:.6});k.drive(1.5)}],
 lash:[.9,2,-12,k=>{k.hiss({d:.3,f:[400,3800,700],q:1,g:1.2,shape:'bell',p:.7});k.hiss({t:.17,d:.08,f:[6400,2000],q:.7,g:1.3,c:6});k.hiss({t:.18,d:.5,f:[900,200],q:1.5,g:.7,c:4});thump(k,50,.4,1.1,.17);k.hall(1.2,.2)}],
 bossdown:[4.6,1,-8,k=>{thump(k,30,1.6,1.8);k.hiss({d:2,f:[1600,110],q:.6,mode:'lp',g:1.2,c:4});k.grit({t:.1,d:2.6,rate:420,f:1300,q:1,g:.8,c:2.6});k.modal({t:.3,parts:[[73.4,1.1,2],[146.8,.8,1.6],[220,.6,1.3],[349.2,.4,1],[587.3,.3,.7]]});for(const f of [146.8,220,293.7,440])k.tone({t:.9,d:3.3,f,a:.7,g:.22,c:2,vib:.004});k.drive(1.3);k.hall(2.8,.45)}]
};
function fx(name){const [sec,n,db,make]=FX[name];return Array.from({length:n},(_,i)=>{const k=kit(sec,i*7919+[...name].reduce((h,c)=>h*31+c.charCodeAt(0)|0,17));make(k);const o=k.o,n=o.length,q=Math.min(n*.12,SR*.5)|0;for(let i=1;i<=q;i++)o[n-i]*=.5-.5*Math.cos(Math.PI*i/q);return level(o,db)})}

// ---------------------------------------------------------------- the score
// Wavetables: [harmonic levels]; higher notes use fewer harmonics, so nothing folds back.
const WT={};
function wave(name,f){
 const nh=Math.min(48,Math.max(1,Math.floor(9500/f))),key=name+(nh>24?48:nh>12?24:nh>6?12:nh>3?6:3);
 if(WT[key])return WT[key];
 const top=+key.slice(name.length),t=new Float32Array(2049),fo=(h,c,w)=>Math.exp(-(((h*170-c)/w)**2));
 const amp={string:h=>1/h**1.25*(1+.7*(h===3||h===5)),choir:h=>(fo(h,520,260)+.6*fo(h,1000,260)+.18*fo(h,2700,500)+.5*(h===1))/h**.35,oo:h=>(h===1?1:h===2?.42:h===3?.13:.03/h),drone:h=>1/h**1.6*(h&1?1:.6),horn:h=>Math.exp(-h*.42)*(h===1?.8:1.15)}[name];
 let pk=0;for(let h=1;h<=top;h++){const a=amp(h),p=h*h*.7;for(let i=0;i<2049;i++)t[i]+=a*Math.sin(TAU*h*i/2048+p)}
 for(const x of t)pk=Math.max(pk,Math.abs(x));for(let i=0;i<2049;i++)t[i]/=pk;return WT[key]=t
}
const hz=m=>440*Math.pow(2,(m-69)/12);
function desk(sec,seed){
 const tail=3.5,n=Math.round(sec*MR),N=n+Math.round(tail*MR),L=new Float32Array(N),R=new Float32Array(N),wl=new Float32Array(N),wr=new Float32Array(N),r=rnd(seed);
 const put=(i,x,pl,pr,wet)=>{L[i]+=x*pl;R[i]+=x*pr;wl[i]+=x*pl*wet;wr[i]+=x*pr*wet};
 const lr=p=>[Math.cos((p+1)*Math.PI/4),Math.sin((p+1)*Math.PI/4)];
 return {r,
  // sustained voice: three slightly detuned players
  hold(w,t,d,m,{g=.1,a=.4,rel=.8,pan=0,det=.0035,vib=0,vr=5.1,wet=.5,n:un=3,width=.5}={}){
   const f=hz(m),T=wave(w,f),s=Math.round(t*MR),len=Math.round((d+rel)*MR),A=a*MR,D=d*MR,Q=rel*MR;
   for(let u=0;u<un;u++){const off=un>1?u/(un-1)*2-1:0,inc=f*(1+off*det)*2048/MR,[pl,pr]=lr(Math.max(-1,Math.min(1,pan+off*width)));let ph=r()*2048;const vp=r()*6;
    for(let i=0;i<len&&s+i<N;i++){const e=(i<A?.5-.5*Math.cos(Math.PI*i/A):1)*(i>D?.5+.5*Math.cos(Math.PI*Math.min(1,(i-D)/Q)):1);
     ph+=inc*(vib?1+vib*Math.min(1,i/(MR*.6))*Math.sin(TAU*vr*i/MR+vp):1);while(ph>=2048)ph-=2048;const j=ph|0;put(s+i,(T[j]+(T[j+1]-T[j])*(ph-j))*e*g/un,pl,pr,wet)}}
  },
  // plucked string
  pluck(t,m,{g=.2,pan=0,d=2.4,bright=.35,wet=.4}={}){
   const f=hz(m),s=Math.round(t*MR),len=Math.min(N-s,d*MR|0),P=MR/f,B=Math.floor(P-.5),fr=P-.5-B,b=new Float32Array(B+2),[pl,pr]=lr(pan);let z=0,ap=0,px=0,lpz=0;
   for(let i=0;i<=B;i++)b[i]=z+=bright*((r()*2-1)-z);const c=(1-fr)/(1+fr);
   for(let i=0,j=0;i<len;i++){const x=b[j],y=c*x+px-c*ap;px=x;ap=y;const o=(y+lpz)*.4985;lpz=y;b[j]=o;if(++j>=B)j=0;put(s+i,x*g*2.4*Math.min(1,(len-i)/2000),pl,pr,wet)}
  },
  bell(t,m,{g=.1,pan=0,d=1.6,wet=.7}={}){
   const f=hz(m),s=Math.round(t*MR),[pl,pr]=lr(pan);
   for(const [q,l,k] of [[.5,.4,1.3],[1,1,1],[1.19,.5,.8],[2,.45,.6],[2.74,.3,.45],[4.07,.15,.25]]){let ph=0,e=l*g;const w=f*q/MR,mm=Math.exp(-1/(d*k*MR));if(f*q>10000)continue;
    for(let i=0;i<d*k*6*MR&&s+i<N;i++){put(s+i,e*Math.min(1,i/60)*Math.sin(TAU*ph),pl,pr,wet);ph+=w;e*=mm}}
  },
  drum(t,{f=52,d=.6,g=.5,pan=0,skin=.35,wet=.3,from=3}={}){
   const s=Math.round(t*MR),len=d*MR|0,[pl,pr]=lr(pan);let ph=0,z=0;
   for(let i=0;i<len&&s+i<N;i++){const u=i/len;ph+=f*(1+(from-1)*Math.exp(-u*22))/MR;z+=.22*((r()*2-1)-z);put(s+i,g*(Math.sin(TAU*ph)*Math.exp(-5*u)+skin*3*z*Math.exp(-26*u))*Math.min(1,(len-i)/300)*Math.min(1,i/12),pl,pr,wet)}
  },
  tick(t,{g=.08,pan=0,d=.06,wet=.3,tone=.6}={}){const s=Math.round(t*MR),len=d*MR|0,[pl,pr]=lr(pan);let z=0;for(let i=0;i<len&&s+i<N;i++){const x=r()*2-1;z+=tone*(x-z);put(s+i,g*(x-z)*Math.exp(-6*i/len),pl,pr,wet)}},
  // hall, then fold the tail over the start so the loop has no seam
  done(db,sec2=2.6,mix=.55){
   room(wl,wr,MR,sec2,mix,.45);
   const l=new Float32Array(n),q=new Float32Array(n);let dry=0;
   for(let i=0;i<N;i++){const j=i%n;l[j]+=L[i]*.8+wl[i]*.55;q[j]+=R[i]*.8+wr[i]*.55}
   for(let i=0;i<n;i++)dry+=l[i]*l[i]+q[i]*q[i];
   const g=Math.pow(10,db/20)/Math.sqrt(dry/(2*n)+1e-12);
   for(const c of [l,q])for(let i=0;i<n;i++){let x=c[i]*g;const a=Math.abs(x);if(a>.6)x=Math.sign(x)*(.6+.35*Math.tanh((a-.6)/.35));c[i]=x}
   return [l,q]
  }
 }
}
// Melodies: [note, beats] with 0 as a rest.
const sing=(D,w,t0,B,line,o)=>{let t=t0;for(const [m,b] of line){if(m)D.hold(w,t*B,b*B*.94,m,o);t+=b}};
const chord=(D,w,t,d,notes,o)=>notes.forEach((m,i)=>D.hold(w,t,d,m,{...o,pan:(i/(notes.length-1||1)*2-1)*.45}));
const SCORE={
 // Title: the Roll of the Dead. A slow D minor theme, half cello and half choir.
 title(){const B=60/58,D=desk(32*B,11),C=[[38,45,53,57],[34,46,53,58],[43,50,55,58],[33,45,52,57],[38,45,53,62],[41,48,53,57],[43,50,58,62],[33,45,49,52]];
  C.forEach((c,i)=>{chord(D,'string',i*4*B,3.8*B,c,{g:.12,a:1.1,rel:1.4});chord(D,'oo',i*4*B,3.8*B,c.slice(1).map(m=>m+12),{g:.05,a:1.4,rel:1.5,wet:.9})});
  sing(D,'string',0,B,[[62,3],[65,1],[64,2],[62,2],[58,3],[60,1],[57,4]],{g:.17,a:.18,rel:.5,vib:.006,pan:-.15,width:.2});
  sing(D,'choir',16,B,[[69,3],[67,1],[65,2],[69,2],[70,3],[69,1],[64,4]],{g:.13,a:.35,rel:.9,vib:.005,pan:.15,wet:.9});
  sing(D,'string',16,B,[[50,4],[53,4],[55,4],[57,4]],{g:.12,a:.4,rel:.6,vib:.004,pan:-.3});
  D.bell(0,50,{g:.16,d:2.4});D.bell(16*B,45,{g:.14,d:2.4});for(const b of [0,16])D.drum(b*B,{f:41,d:1.6,g:.4,wet:.6});
  return D.done(-19,3,.6)},
 // Ashfall Refuge: a lute by the hearth, in three.
 refuge(){const B=60/92,D=desk(48*B,23),C=[[38,57,62,65],[36,55,60,64],[34,58,62,65],[33,57,61,64]];
  for(let bar=0;bar<16;bar++){const c=C[bar>>1&3],t=bar*3*B;[[0,0],[1,2],[1.5,1],[2,3],[2.5,2]].forEach(([b,i])=>D.pluck(t+b*B+D.r()*.012,c[i]+(i?0:12),{g:i?.13:.2,pan:-.25+i*.12}));if(bar%2===0)chord(D,'string',t,5.7*B,[c[0],c[1]],{g:.055,a:1,rel:1})}
  const tune=[[69,2],[67,1],[65,3],[64,2],[65,1],[67,3],[65,2],[64,1],[62,3],[61,2],[64,1],[57,3]];let t=0;for(const pass of [0,1])for(const [m,b] of tune){D.pluck(t*B+D.r()*.015,m+(pass&&t%6===0?12:0),{g:.24,pan:.2,d:3,bright:.45});t+=b}
  return D.done(-22,1.6,.4)},
 // Ashfall Road, quiet layer: drone, harp and a lone cello.
 road(){const B=60/72,D=desk(64*B,37),C=[[38,50,53,57],[34,50,53,58],[43,50,55,58],[33,49,52,57],[38,50,53,57],[41,48,53,57],[43,50,57,58],[33,50,52,57]];
  C.forEach((c,i)=>{const t=i*8*B;D.hold('drone',t,7.8*B,c[0],{g:.17,a:1.2,rel:1.6});chord(D,'string',t,7.6*B,c.slice(1),{g:.075,a:2,rel:2,wet:.7});
   for(const [b,j] of [[0,1],[1.5,2],[3,3],[4.5,2],[6,1+(i&1)]])if(D.r()<.85)D.pluck((i*8+b)*B+D.r()*.02,c[j]+12,{g:.12,pan:(D.r()-.5)*.9,bright:.3})});
  sing(D,'string',0,B,[[0,8],[53,2],[50,1],[52,1],[53,4],[55,2],[58,1],[57,1],[55,3],[53,1],[52,6],[49,2],[57,2],[62,2],[60,1],[57,3],[60,2],[57,1],[55,1],[53,4],[58,2],[57,1],[55,1],[50,4],[52,3],[53,1],[52,4]],{g:.16,a:.22,rel:.6,vib:.006,pan:-.1,width:.18,wet:.6});
  for(let b=0;b<64;b+=16)D.drum(b*B,{f:44,d:1.4,g:.28,wet:.7});return D.done(-22,2.6,.5)},
 // Ashfall Road, battle layer: half as long, same chords, always in step with the quiet layer.
 road_fight(){const B=60/72,D=desk(32*B,41),root=[38,41,43,45];
  for(let bar=0;bar<8;bar++){const m=root[bar>>1],t=bar*4;
   for(let i=0;i<8;i++){const n=[0,0,7,0,0,12,7,0][i];D.hold('string',(t+i*.5)*B,.26*B,m+n,{g:i%4?.12:.17,a:.012,rel:.12,det:.005,wet:.25,pan:-.2})}
   for(const [b,g] of [[0,.62],[1.5,.4],[2,.5],[3,.34],[3.5,.46]])D.drum((t+b)*B,{g,f:b?58:48,pan:b%1?.2:-.05,d:.55});
   for(let i=0;i<16;i++)D.drum((t+i*.25)*B,{g:i%4===2?.13:.055,f:150,d:.12,from:1.6,skin:.9,pan:.35});
   if(bar%4===3)for(let i=0;i<6;i++)D.drum((t+3+i/6)*B,{g:.2+.06*i,f:74-i*3,d:.35,pan:-.4+i*.16})}
  return D.done(-19,1.4,.3)},
 // Sunken Ossuary, quiet layer: choir on a flat second, a tolling bell, glass.
 crypt(){const B=60/58,D=desk(48*B,53),C=[[36,48,51,55],[36,48,51,56],[37,49,53,56],[31,47,50,55]];
  C.forEach((c,i)=>{const t=i*12*B;D.hold('drone',t,11.6*B,c[0],{g:.2,a:2,rel:2});chord(D,'oo',t,11.2*B,c.slice(1),{g:.12,a:2.4,rel:2.4,vib:.003,wet:1});chord(D,'choir',t+3*B,8*B,[c[2]+12,c[3]+12],{g:.03,a:2.4,rel:2.4,vib:.005,wet:1})});
  sing(D,'choir',12,B,[[67,3],[68,1],[67,2],[65,2],[63,4],[61,3],[63,1],[65,4],[68,4],[67,5],[65,1],[62,6]],{g:.08,a:.5,rel:1.2,vib:.007,pan:.12,wet:1.1,width:.25});
  D.bell(0,48,{g:.22,d:2.8});D.bell(24*B,49,{g:.18,d:2.8});for(let i=0;i<9;i++)D.bell((3+i*5+D.r()*2)*B,[84,87,91,85][D.r()*4|0],{g:.018,d:.9,pan:(D.r()-.5)*1.4,wet:1.2});
  return D.done(-22,3.4,.7)},
 crypt_fight(){const B=60/58,D=desk(48*B,59),root=[36,36,37,31];
  for(let bar=0;bar<12;bar++){const m=root[bar/3|0]+(bar>8?12:0),t=bar*4;
   for(let i=0;i<16;i++){const n=[0,0,12,0,1,0,12,0,0,0,7,0,1,0,0,7][i];D.hold('string',(t+i*.25)*B,.13*B,m+n,{g:i%4?.1:.15,a:.01,rel:.1,det:.006,wet:.35,pan:.15})}
   for(const [b,g] of [[0,.62],[.75,.34],[1.5,.4],[2,.52],[3.25,.36]])D.drum((t+b)*B,{g,f:b===0||b===2?46:62,d:.65,wet:.5});
   for(let i=0;i<8;i++)D.tick((t+i*.5+.25)*B,{g:.1,pan:-.4,d:.09});
   if(bar%3===2)D.bell((t+3)*B,m+24,{g:.07,d:.6,pan:.4})}
  return D.done(-19.5,2.2,.4)},
 malakor(){return boss(0)},
 vespera(){return boss(1)}
};
// Boss theme: one skeleton, two temperaments. Malakor gets horns, Vespera gets the choir and bells.
function boss(v){
 const B=60/(v?100:106),up=v?-2:0,D=desk(64*B,71+v),root=[38,38,34,34,43,43,45,45,38,38,39,39,43,43,45,45],third=[3,3,4,4,3,3,4,4,3,3,4,4,3,3,4,4];
 for(let bar=0;bar<16;bar++){const m=root[bar]+up,t=bar*4,hi=m+24+(m<37?12:0);
  for(let i=0;i<8;i++)D.hold('string',(t+i*.5)*B,.27*B,m+[0,0,12,0,third[bar],0,7,1][i]-(bar%2&&i===7?1:0),{g:i%4?.13:.19,a:.01,rel:.09,det:.006,wet:.22,pan:-.2});
  for(const [b,g] of bar%4===3?[[0,.7],[1,.5],[2,.6],[2.5,.42],[3,.55],[3.25,.4],[3.5,.6],[3.75,.45]]:[[0,.7],[.75,.36],[1.5,.46],[2,.6],[3,.42],[3.5,.36]])D.drum((t+b)*B,{g,f:b===0||b===2?44:60,d:.6,pan:b%1?.2:0});
  for(let i=0;i<16;i++)D.drum((t+i*.25)*B,{g:i%4===2?.15:.06,f:160,d:.1,from:1.5,skin:1,pan:.4});
  if(bar%2===0){const c=[m+12,m+12+third[bar],m+19];if(v){chord(D,'choir',t*B,7.4*B,c.map(x=>x+12),{g:.15,a:.3,rel:.7,vib:.006,wet:.9});D.bell(t*B,m+24,{g:.14,d:1.4,pan:-.3})}
   else{chord(D,'horn',t*B,1.6*B,c,{g:.2,a:.04,rel:.35,wet:.5});chord(D,'horn',(t+3)*B,.8*B,c,{g:.15,a:.03,rel:.25,wet:.5});chord(D,'oo',t*B,7.4*B,c.map(x=>x+12),{g:.06,a:1,rel:1,wet:.9})}}
 }
 const lead=[[0,16],[69,3],[70,1],[69,2],[65,2],[64,4],[61,4],[62,3],[65,1],[69,4],[70,3],[67,1],[63,4],[67,2],[70,2],[69,2],[67,2],[69,4],[73,4]];
 sing(D,v?'choir':'string',0,B,lead.map(([m,b])=>[m&&m+up,b]),{g:v?.15:.18,a:.06,rel:.3,vib:.007,pan:.1,width:.25,wet:.6});
 return D.done(-17,v?2.4:1.7,v?.42:.32)
}
function space(sec,bright,seed,SR){const n=sec*SR|0,r=rnd(seed),out=[];for(let c=0;c<2;c++){const o=new Float32Array(n);let z=0;for(let i=0;i<n;i++){const u=i/n;z+=(bright*(1-u*.8)+.03)*((r()*2-1)-z);o[i]=z*Math.pow(1-u,2)*Math.exp(-3.2*u)*Math.min(1,i/200)}for(const t of [.011,.019,.031,.047])o[(t*(1+c*.13)*SR|0)%n]+=.5*(1-t*12);let e=0;for(const x of o)e+=x*x;const g=1/Math.sqrt(e);for(let i=0;i<n;i++)o[i]*=g;out.push(o)}return out}
return {SR,MR,FX:Object.keys(FX),SCORE:Object.keys(SCORE),
 make(kind,name,rate=SR){if(kind==='fx')return{rate:SR,takes:fx(name).map(x=>[x])};if(kind==='music')return{rate:MR,takes:[SCORE[name]()]};return{rate,takes:[name==='crypt'?space(2.3,.5,5,rate):space(.7,.35,9,rate)]}}}
}

// ================================================================ player
const inWorker=typeof document==='undefined'&&typeof importScripts==='function';
if(inWorker){const A=ashSynth();onmessage=e=>{const d=A.make(...e.data);postMessage(d,d.takes.flat().map(x=>x.buffer))}}
else globalThis.SND=(()=>{
 'use strict';
 const FILE=typeof document!=='undefined'&&document.currentScript?.src;
 const KEY='ashfall.sound',st={on:true,master:.8,music:.6,effects:.85,ambience:.7};
 try{Object.assign(st,JSON.parse(localStorage.getItem(KEY)||'{}'));if(!localStorage.getItem(KEY)&&localStorage.getItem('ashfall.ambience')==='off')st.ambience=0}catch{}
 let ctx=null,bus={},local=null,bank={},live=0,verb='',seed=77;
 const R=()=>{seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 const store=()=>{try{localStorage.setItem(KEY,JSON.stringify(st));localStorage.setItem('ashfall.ambience',st.ambience>0?'on':'off')}catch{}};
 const glide=(p,v,t=.08)=>p.setTargetAtTime(v,ctx.currentTime,t);

 // ---- rendering: two background workers, so short sounds never wait behind a long piece of music
 const lane=()=>({queue:[],busy:null,worker:null}),LANES={fx:lane(),music:lane()},laneOf=kind=>LANES[kind==='music'?'music':'fx'];
 const toBuffers=({rate,takes})=>takes.map(ch=>{const b=new AudioBuffer({numberOfChannels:ch.length,length:ch[0].length,sampleRate:rate});ch.forEach((d,i)=>b.copyToChannel(d,i));return b});
 function next(q){
  if(q.busy||!q.queue.length)return;const [kind,name]=q.busy=q.queue.shift(),rate=ctx?.sampleRate;
  if(q.worker)q.worker.postMessage([kind,name,rate]);
  else setTimeout(()=>{local||=ashSynth();got(q,local.make(kind,name,rate))},30)
 }
 function got(q,data){const [kind,name]=q.busy;q.busy=null;try{bank[kind+':'+name]=toBuffers(data);if(kind==='space')setSpace()}catch(e){fault(e)}next(q)}
 function want(kind,name,first){
  const k=kind+':'+name,q=laneOf(kind);if(bank[k]||q.busy?.join(':')===k)return;
  const at=q.queue.findIndex(j=>j.join(':')===k);if(at>=0){if(!first)return;q.queue.splice(at,1)}
  first?q.queue.unshift([kind,name]):q.queue.push([kind,name]);next(q)
 }
 function setSpace(){const w=verb||'road',b=bank['space:'+w];if(b&&bus.verb.buffer!==b[0])bus.verb.buffer=b[0]}

 // Rendering starts as soon as the page has loaded, so the first click already has something to play.
 let ready=false;
 function prepare(){
  if(ready||!st.on)return;ready=true;
for(const q of Object.values(LANES))try{q.worker=new Worker(FILE);q.worker.onmessage=e=>got(q,e.data);q.worker.onerror=()=>{q.worker=null;if(q.busy){q.queue.unshift(q.busy);q.busy=null}next(q)}}catch{q.worker=null}
  // Most needed first, then everything else.
  for(const n of 'click open close step_stone step_grass swing cut thunk m_bone m_flesh bow orb hurt crit dodge physical kill_bone kill_flesh heave bash'.split(' ').concat(ashSynth().FX))want('fx',n);
  want('music','title');want('music','refuge')
 }
 function start(){
  if(ctx){if(ctx.state==='suspended'&&!document.hidden)ctx.resume().catch(()=>{});return}
  const AC=globalThis.AudioContext||globalThis.webkitAudioContext;if(!AC||!st.on)return;
  try{ctx=new AC({latencyHint:'interactive'})}catch{return}
  const G=(to,v=1)=>{const g=ctx.createGain();g.gain.value=v;g.connect(to);return g};
  const guard=ctx.createDynamicsCompressor();guard.threshold.value=-9;guard.knee.value=6;guard.ratio.value=8;guard.attack.value=.003;guard.release.value=.18;
  guard.connect(ctx.destination);bus.guard=guard;bus.master=G(guard,0);bus.effects=G(bus.master);bus.ui=G(bus.master);bus.ambience=G(bus.master);
  bus.musicLevel=G(bus.master);bus.tone=ctx.createBiquadFilter();bus.tone.type='lowpass';bus.tone.frequency.value=11000;bus.tone.connect(bus.musicLevel);bus.music=G(bus.tone);
  bus.verb=ctx.createConvolver();bus.verb.normalize=false;bus.send=G(bus.verb);bus.verb.connect(bus.effects);
  prepare();want('space','road',true);
  levels();if(ctx.state==='suspended')ctx.resume().catch(()=>{})
 }
 function levels(){if(!ctx)return;glide(bus.master.gain,st.on?st.master**1.6:0);glide(bus.effects.gain,st.effects**1.4*1.1);glide(bus.ui.gain,st.effects**1.4);glide(bus.ambience.gain,st.ambience**1.4*1.5)}

 // ---- one voice
 const last={},LIMIT=26,played={},late={};
 function play(name,{at,gain=1,rate=1,spread=.06,delay=0,gap=.035,send=.12,to,must}={}){
  if(!ctx||!st.on||ctx.state!=='running')return;
  const b=bank['fx:'+name];if(!b){late[name]=(late[name]||0)+1;want('fx',name,true);return}
  const now=ctx.currentTime+Math.max(0,delay);if(now-(last[name]??-9)<gap||live>=LIMIT&&!must)return;last[name]=now;
  let pan=0,g=gain;
  if(at&&typeof S!=='undefined'&&S){const dx=at.x-S.p.x,dy=at.y-S.p.y,d=Math.hypot(dx,dy);if(d>900&&!must)return;pan=Math.max(-.75,Math.min(.75,dx/620));g*=1/(1+Math.max(0,d-140)/330)}
  const s=ctx.createBufferSource(),v=ctx.createGain(),p=ctx.createStereoPanner?.();
  s.buffer=b[R()*b.length|0];s.playbackRate.value=rate*(1+(R()*2-1)*spread);v.gain.value=g*(1+(R()*2-1)*.12);
  s.connect(v);if(p){p.pan.value=pan;v.connect(p);p.connect(to||bus.effects);if(!to)p.connect(sendGain(send))}else v.connect(to||bus.effects);
  live++;played[name]=(played[name]||0)+1;s.onended=()=>{live--;v.disconnect();p?.disconnect()};s.start(now);return s
 }
 const sends={};
 function sendGain(v){const k=v.toFixed(2);if(!sends[k]){const g=ctx.createGain();g.gain.value=v;g.connect(bus.send);sends[k]=g}return sends[k]}
 function duck(depth=.5,sec=.5){if(!ctx)return;const g=bus.music.gain,t=ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(depth,t,.03);g.setTargetAtTime(1,t+sec,.45)}

 // ---- what each event sounds like
 const KIND={risen_skeleton:'bone',bone_colossus:'giant',crypt_lich:'caster',blood_priestess:'caster',crimson_choir_inquisitor:'caster',blight_wolf:'beast',mire_arachnid:'husk',thorn_stalker:'husk',plague_ghoul:'flesh',font:'glass'};
 const kind=e=>e?.isBoss?(S.act===2?'flesh':'steel'):KIND[e?.id]||'flesh';
 const SKIN={bone:'m_bone',giant:'m_bone',caster:'m_flesh',beast:'m_flesh',husk:'m_wood',flesh:'m_flesh',glass:'m_glass',steel:'m_steel'};
 const HIT={greatsword:'bash',cleaver:'bash',gauntlets:'bash',firearm:'thunk',bow:'thunk',crossbow:'thunk',wand:'thunk',staff:'thunk',artifact:'thunk'};
 const SWING={greatsword:'heave',cleaver:'heave',halberd:'heave',spear:'thrust'};
 const fam=()=>S?.equipped?.fam||'sword';
 const EV={
  hit(e,{crit,el}){const big=S.shots.length>6;const magic=el&&el!=='physical';play(magic?'thunk':HIT[fam()]||'cut',{at:e,gain:big?.7:1,gap:.05});play(SKIN[kind(e)],{at:e,gain:.9,gap:.05});if(crit)play('crit',{at:e,gap:.12});if(magic)play(el,{at:e,gain:.36,rate:1.5,gap:.13,send:.2})},
  swing(p,{heavy,at=0,kind:k}={}){const n=k==='thrust'?'thrust':k&&k!=='cut'&&k!=='kick'?'heave':SWING[fam()]||'swing';const m=heavy&&n==='swing'?'heave':n;play(m,{rate:fam()==='daggers'||fam()==='claws'?1.3:1,delay:at-(m==='heave'?.18:m==='thrust'?.05:.09),gap:.06})},
  shot(){const f=fam();play(f==='bow'?'bow':f==='crossbow'?'boltshot':f==='firearm'?'gun':'orb',{rate:f==='staff'?.72:1,gap:.06})},
  cast(p,{el='physical',mech}={}){play(el in{fire:1,frost:1,storm:1,blood:1,void:1,holy:1,poison:1}?el:'physical',{gap:.08,send:.3});if(mech==='blink_strike'||mech==='dash_strike')play('warp',{gain:.7})},
  land(p){play('slam',{at:p,must:1,send:.3});duck(.6,.35)},beam(p){play('beam',{at:p,must:1,send:.3})},spin(p){play('swing',{at:p,rate:.86,gain:.85})},
  rain(p,{el}){play(el&&el!=='physical'?el:'thunk',{at:p,gain:.5,rate:1.25,gap:.09})},
  parry(){play('parry',{must:1,send:.3})},dodge(){play('dodge')},potion(){play('potion',{must:1})},throw(){play('thrust',{rate:.85})},catch(){play('thunk',{rate:1.2})},
  boom(p,{el}){play(el&&el!=='physical'?el:'fire',{at:p,gain:.6,gap:.08,send:.2})},buy(){play('pick_flask',{to:bus.ui})},test(){play('cut',{gap:.14,must:1})},
  hurt(){play('hurt',{gap:.16,must:1})},die(){play('die',{must:1,send:.35,spread:0});duck(.15,2)},level(){play('level',{must:1,spread:0});duck(.45,1.4)},
  kill(e){const k=kind(e);if(e.isBoss){play('bossdown',{at:e,must:1,spread:0,send:.4});duck(.1,3);return}if(k==='glass')return;play(k==='bone'||k==='giant'?'kill_bone':k==='beast'?'kill_beast':k==='husk'?'kill_husk':'kill_flesh',{at:e,rate:e.elite||k==='giant'?.75:1,gap:.07,send:.18})},
  alert(e){const k=kind(e);play('alert_'+(k==='glass'||k==='steel'?'flesh':k),{at:e,rate:e.elite?.8:1,gap:.5,send:.2})},
  foe(e,{shot,at=0}={}){play(shot?'foe_shot':'foe_swing',{at:e,delay:at-.1,rate:kind(e)==='giant'?.62:1})},
  equip(){play('equip',{to:bus.ui,gap:.12})},anvil(){play('anvil',{to:bus.ui,spread:0,must:1})},salvage(){play('salvage',{to:bus.ui})},shard(){play('shard',{delay:.12})},deny(){play('deny',{to:bus.ui,spread:0,gap:.3})},rune(){play('rune',{to:bus.ui})},click(){play('click',{to:bus.ui})},
  attune(){play('attune',{must:1,spread:0});duck(.55,1.2)},travel(){play('travel',{must:1,spread:0});duck(.5,.8)}
 };
 function on(name,at,info){if(ctx&&st.on&&ctx.state==='running')try{EV[name]?.(at,info||{})}catch(err){fault(err)}}

 // ---- music: a quiet layer and a battle layer that start together and stay in step
 let song=null;const old=[];
 const TRACK={title:['title'],refuge:['refuge'],road:['road','road_fight'],crypt:['crypt','crypt_fight'],malakor:['malakor'],vespera:['vespera']};
 function setSong(id){
  if(song?.id===id)return;const parts=TRACK[id];for(const n of parts)want('music',n,true);
  if(!bank['music:'+parts[0]])return; // keep the old piece until the new one is ready
  const t=ctx.currentTime+.06;if(song){const o=song;for(const l of o.parts){l.g.gain.cancelScheduledValues(t);l.g.gain.setTargetAtTime(0,t,id==='malakor'||id==='vespera'?.35:1.1);l.s.stop(t+6)}old.push(...TRACK[o.id].filter(n=>!parts.includes(n)))}
  song={id,at:t,parts:[],heat:0};addPart(0);
  // Only the current act stays in memory.
  while(old.length>2){const n=old.shift();if(!TRACK[id].includes(n))delete bank['music:'+n]}
 }
 function addPart(i){const b=bank['music:'+TRACK[song.id][i]]?.[0];if(!b)return;const s=ctx.createBufferSource(),g=ctx.createGain(),t=Math.max(ctx.currentTime+.05,song.at);s.buffer=b;s.loop=true;g.gain.value=0;s.connect(g).connect(bus.music);s.start(t,(t-song.at)%b.duration);if(!i)g.gain.setTargetAtTime(1,t,song.id==='title'?.9:.7);song.parts[i]={s,g}}
 const visible=id=>{const e=document.getElementById(id);return!!e&&!e.classList.contains('hidden')};

 // ---- once a frame: music, footsteps, boss wind-ups and anything best read from the world itself
 let W0=null,seen=new WeakSet(),step=0,foot=0,lastBeat=0,hot=0,tickAt=0,ui0={};
 function snapshot(){return{S,fonts:S.fontsLeft||0,lit:BEACONS.filter(b=>b.lit).length,gate:!!S.gateOpen,phase:S.phase,act:S.act,wps:Object.keys(S.wps||{}).length,drops:S.stats.drops,flasks:S.p.potions,shards:S.shards||0,boss:S.boss,rage:!!S.boss?.enraged||S.boss?._vespera?.phase==='final',call:!!S.boss?.summoned||!!S.boss?._vespera?.summoned,atk:null,hit:false,x:S.p.x,y:S.p.y,zone:S.zone}}
 let faults=0;const fault=e=>{if(faults++<5)console.warn('sound',e)};
 function tick(){if(faults<200)try{beat()}catch(e){fault(e)}}
 function beat(){
  if(!ctx)return;const now=ctx.currentTime,play0=typeof S!=='undefined'&&S,dt=Math.min(.1,now-tickAt);tickAt=now;
  if(ctx.state!=='running'||!st.on)return;
  // panels opening and closing
  for(const id of ['inv','panel','dialog','break']){const v=visible(id);if(id in ui0&&ui0[id]!==v&&(v||id!=='dialog'))play(v?'open':'close',{to:bus.ui,gap:.09});ui0[id]=v}
  const calm=!play0||menuOpen||S.paused;glide(bus.tone.frequency,calm&&play0?900:11000,.25);glide(bus.musicLevel.gain,st.music**1.4*(calm&&play0?.55:1)*1.25,.3);
  if(!play0){W0=null;setSong('title');return}
  if(typeof REFUGE!=='undefined'){const w=S.act===2?'crypt':'road';if(w!==verb){verb=w;want('space',w);setSpace()}}
  const bossUp=S.boss&&!S.boss.dead&&S.zone!=='refuge'&&S.phase==='boss';
  setSong(bossUp?(S.act===2?'vespera':'malakor'):S.act===2?'crypt':S.zone==='refuge'?'refuge':'road');
  if(S.phase==='smith'||S.phase==='clear'&&S.kills>12)want('music','malakor');if(S.act===2&&S.phase==='crypt')want('music','vespera');if(S.act!==2&&S.phase==='boss'&&song?.id==='malakor')want('music','crypt');
  if(song&&TRACK[song.id][1]){if(!song.parts[1])addPart(1);
   const near=!S.over&&S.enemies.some(e=>!e.dead&&e.id!=='font'&&(e.state==='alert'||!e.state)&&Math.hypot(e.x-S.p.x,e.y-S.p.y)<520);if(near)hot=now;
   const heat=now-hot<3.5&&hot?1:0;if(song.parts[1]&&song.heat!==heat){song.heat=heat;song.parts[1].g.gain.setTargetAtTime(heat,now,heat?.35:1.3)}}
  if(!W0||W0.S!==S||W0.act!==S.act){W0=snapshot();seen=new WeakSet(S.loot);step=0;return}
  const p=S.p,w=W0;
  // footsteps follow distance walked, not time
  const moved=Math.hypot(p.x-w.x,p.y-w.y);w.x=p.x;w.y=p.y;
  if(moved<60&&!p.dodgeT&&!p.air&&!(p.hop>0)&&!S.paused){step+=moved;const len=p.walkOnly?34:46;if(step>len){step%=len;foot^=1;
   const wet=S.act===2&&POOLS.some(([x,y,a,b])=>((p.x-x)/a)**2+((p.y-y)/b)**2<.95),hard=S.act===2||S.zone==='refuge'||Math.abs(p.y-roadY(p.x))<58;
   play(wet?'step_wet':hard?'step_stone':'step_grass',{rate:foot?1:.93,gain:p.walkOnly?.6:1,gap:.1,send:S.act===2?.3:.04})}}
  // new things on the ground
  if(w.zone!==S.zone){w.zone=S.zone;seen=new WeakSet(S.loot)}
  for(const l of S.loot)if(!seen.has(l)){seen.add(l);if(l.t>.5)continue;const tier=l.item?.rarity?.tier??-1;play(tier>=6?'drop_god':tier>=4?'drop_epic':tier>=3?'drop_rare':'drop',{at:l,delay:.12,must:tier>=4,spread:tier>=3?0:.06,gap:.09});if(tier>=6)duck(.35,1.6)}
  if(S.stats.drops>w.drops)play('pick');w.drops=S.stats.drops;if(p.potions>w.flasks&&!S.paused)play('pick_flask');w.flasks=p.potions;if((S.shards||0)>w.shards&&!S.paused&&!ui0.inv)EV.shard();w.shards=S.shards||0;
  // the world changing
  const lit=BEACONS.filter(b=>b.lit).length;if(lit>w.lit){play('beacon',{must:1,spread:0,send:.25});duck(.5,1.4)}w.lit=lit;
  if((S.fontsLeft||0)<w.fonts){play('font',{must:1,spread:0,send:.3});duck(.35,1.4)}w.fonts=S.fontsLeft||0;
  if(S.gateOpen&&!w.gate)play('gate',{must:1,spread:0});w.gate=!!S.gateOpen;
  if(S.phase!==w.phase){if(['smith','crypt','boss'].includes(S.phase))play('quest',{must:1,spread:0,delay:S.phase==='boss'&&S.act!==2?1.6:.5});w.phase=S.phase}
  const n=Object.keys(S.wps||{}).length;if(n>w.wps)EV.attune();w.wps=n;
  // bosses: rise, wind up, strike. Read from the attack itself, so both boss scripts work unchanged.
  const b=S.boss;if(b!==w.boss){if(b)play(S.act===2?'vespera':'malakor',{must:1,spread:0,send:.4});w.boss=b;w.atk=null;w.rage=w.call=false}
  if(b&&!b.dead){
   const v=b._vespera,cry=S.act===2?'vespera':'malakor';
   if((b.enraged||v?.phase==='final')&&!w.rage){w.rage=true;play(cry,{must:1,rate:1.16,spread:0,send:.4})}
   if((b.summoned||v?.summoned)&&!w.call){w.call=true;play(cry,{must:1,rate:.86,gain:.8,spread:0,send:.4});play('kill_bone',{at:b,delay:.35,rate:.7})}
   const a=b.attack;if(a&&a!==w.atk){w.atk=a;w.hit=false;play('dread',{at:b,must:1,rate:1.2/a.wind,spread:0,gap:.1,gain:1.25})}
   if(a&&a.done&&!w.hit){w.hit=true;const n=a.kind==='slam'||a.kind==='ring'?'slam':a.kind==='pulse'?'beam':a.kind==='sweep'?'lash':'cleave';play(n,{at:b,must:1,send:.35});if(a.kind==='ring')play('blood',{at:b,must:1,gain:.8,rate:.8});duck(.6,.3)}
  }
  // low health: a heartbeat. The red globe carries the same warning on screen.
  if(p.hp<p.hpMax*.28&&!S.paused&&now-lastBeat>.95){lastBeat=now;play('heart',{must:1,spread:0,send:0})}
 }

 if(typeof document!=='undefined'){
  for(const t of ['pointerdown','keydown','click','touchend'])addEventListener(t,start,{passive:true});
  addEventListener('load',()=>setTimeout(prepare,400));
  document.addEventListener('visibilitychange',()=>{if(ctx)document.hidden?ctx.suspend():st.on&&ctx.resume()});
  document.addEventListener('click',e=>{if(e.target.closest?.('button,.btn,.choice,.cls,summary,select'))on('click')},true)
 }
 return {st,on,tick,start,play,
  get ctx(){return ctx},get bus(){return bus},get song(){return song&&{id:song.id,heat:song.heat}},get state(){return{ready:Object.keys(bank).length,queue:LANES.fx.queue.length+LANES.music.queue.length,live,worker:!!LANES.fx.worker,played,late,faults}},
  set(k,v){st[k]=v;store();if(k==='on'){if(v)start();else levels();if(ctx)setTimeout(()=>{if(!document.hidden)st.on?ctx.resume():ctx.suspend()},v?0:250)}levels()}}
})();
if(typeof module!=='undefined')module.exports={ashSynth};
