// Renders every sound and piece of music from scripts/game_audio.js and measures it.
// node scripts/test_audio.cjs [folder for .wav copies and spectrograms]
const fs=require('fs'),path=require('path'),zlib=require('zlib');
const {ashSynth}=require('./game_audio.js'),A=ashSynth(),out=process.argv[2],only=process.argv[3];
if(out)fs.mkdirSync(out,{recursive:true});
const dB=x=>x>0?20*Math.log10(x):-99,fails=[];
function wav(name,ch,rate){
 const n=ch[0].length,c=ch.length,b=Buffer.alloc(44+n*c*2);
 b.write('RIFF');b.writeUInt32LE(36+n*c*2,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(c,22);b.writeUInt32LE(rate,24);b.writeUInt32LE(rate*c*2,28);b.writeUInt16LE(c*2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(n*c*2,40);
 for(let i=0,o=44;i<n;i++)for(const x of ch){b.writeInt16LE(Math.max(-1,Math.min(1,x[i]))*32767|0,o);o+=2}
 fs.writeFileSync(path.join(out,name+'.wav'),b)
}
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
 for(let l=2;l<=n;l<<=1){const a=-2*Math.PI/l,wr=Math.cos(a),wi=Math.sin(a);for(let i=0;i<n;i+=l){let cr=1,ci=0;for(let k=0;k<l/2;k++){const p=i+k,q=p+l/2,x=re[q]*cr-im[q]*ci,y=re[q]*ci+im[q]*cr;re[q]=re[p]-x;im[q]=im[p]-y;re[p]+=x;im[p]+=y;[cr,ci]=[cr*wr-ci*wi,cr*wi+ci*wr]}}}}
function spectrum(x,at,N){const re=new Float64Array(N),im=new Float64Array(N);for(let i=0;i<N;i++)re[i]=(x[at+i]||0)*(.5-.5*Math.cos(2*Math.PI*i/N));fft(re,im);return re.map((r,i)=>Math.hypot(r,im[i])).subarray(0,N/2)}
// Log-frequency spectrogram, 30 Hz to 12 kHz, brightest = loud. Rows are 1/12 octave.
function spectro(x,rate,W,H){const N=4096,img=Array.from({length:H},()=>new Uint8Array(W));for(let c=0;c<W;c++){const m=spectrum(x,Math.floor(c/W*x.length)-N/2,N);for(let r=0;r<H;r++){const f0=30*Math.pow(400,(H-1-r)/H),f1=30*Math.pow(400,(H-r)/H);let p=0;const a=Math.max(1,Math.floor(f0*N/rate)),b=Math.max(a+1,Math.ceil(f1*N/rate));for(let k=a;k<b&&k<N/2;k++)p=Math.max(p,m[k]);img[r][c]=Math.max(0,Math.min(255,(dB(p/N*4)+75)*4))}}return img}
function png(name,rows){const H=rows.length,W=rows[0].length,raw=Buffer.alloc(H*(W+1));rows.forEach((r,y)=>raw.set(r,y*(W+1)+1));const T=Array.from({length:256},(_,n)=>{let c=n;for(let k=0;k<8;k++)c=c&1?0xedb88320^c>>>1:c>>>1;return c>>>0}),crc=b=>{let c=~0;for(const x of b)c=T[(c^x)&255]^c>>>8;return~c>>>0},chunk=(t,d)=>{const l=Buffer.alloc(4);l.writeUInt32BE(d.length);const body=Buffer.concat([Buffer.from(t),d]),k=Buffer.alloc(4);k.writeUInt32BE(crc(body));return Buffer.concat([l,body,k])},h=Buffer.alloc(13);h.writeUInt32BE(W);h.writeUInt32BE(H,4);h[8]=8;
 fs.writeFileSync(path.join(out,name+'.png'),Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',h),chunk('IDAT',zlib.deflateSync(raw)),chunk('IEND',Buffer.alloc(0))]))}
function measure(ch,rate){let pk=0,e=0,bad=0,dc=0;for(const x of ch)for(const v of x){if(!Number.isFinite(v))bad++;const a=Math.abs(v);if(a>pk)pk=a;e+=v*v;dc+=v}const n=ch.length*ch[0].length;return{pk,rms:Math.sqrt(e/n),bad,dc:dc/n}}
const centre=(x,rate)=>{const m=spectrum(x,0,8192);let a=0,b=0;m.forEach((v,i)=>{a+=v*v*i;b+=v*v});return Math.round(a/b*rate/8192)};
let total=0,bytes=0;const sheet=[];
for(const name of A.FX){if(only&&only!==name&&only!=='fx')continue;const t=Date.now(),{rate,takes}=A.make('fx',name),ms=Date.now()-t;total+=ms;
 const m=takes.map(c=>measure(c,rate)),x=takes[0][0],end=Math.max(...takes.map(([c])=>{let p=0;for(let i=c.length-160;i<c.length;i++)p=Math.max(p,Math.abs(c[i]));return p})),start=Math.max(...takes.map(([c])=>Math.abs(c[0])));
 bytes+=takes.reduce((n,[c])=>n+c.length*4,0);const pk=Math.max(...m.map(q=>q.pk)),worst=[];
 if(m.some(q=>q.bad))worst.push('not a number');if(pk>.98)worst.push('clips');if(pk<.02)worst.push('silent');if(end>.03)worst.push('cut off at the end '+end.toFixed(3));if(start>.12)worst.push('starts with a click '+start.toFixed(3));if(m.some(q=>Math.abs(q.dc)>.01))worst.push('offset');
 if(worst.length)fails.push(name+': '+worst.join(', '));
 console.log(name.padEnd(14),(x.length/rate).toFixed(2)+'s x'+takes.length,'peak',dB(pk).toFixed(1).padStart(6),'centre',String(centre(x,rate)).padStart(5)+'Hz',ms+'ms',worst.join(', '));
 if(out){wav('fx_'+name,takes[0],rate);sheet.push([name,x])}}
for(const name of A.SCORE){if(only&&only!==name&&only!=='music')continue;const t=Date.now(),{rate,takes}=A.make('music',name),ms=Date.now()-t,ch=takes[0],m=measure(ch,rate),n=ch[0].length;total+=ms;bytes+=n*8;
 // The seam: the step from last to first sample against ordinary steps, and level across the join.
 let step=0;for(let i=1;i<n;i++)step=Math.max(step,Math.abs(ch[0][i]-ch[0][i-1]));const seam=Math.max(...ch.map(c=>Math.abs(c[0]-c[n-1])));
 let same=0,l2=0,r2=0;for(let i=0;i<n;i++){same+=ch[0][i]*ch[1][i];l2+=ch[0][i]**2;r2+=ch[1][i]**2}const corr=same/Math.sqrt(l2*r2),worst=[];
 if(m.bad)worst.push('not a number');if(m.pk>.98)worst.push('clips');if(seam>step)worst.push('audible seam');if(Math.abs(dB(Math.sqrt(l2/r2)))>2)worst.push('leans to one side');if(worst.length)fails.push(name+': '+worst.join(', '));
 console.log('music '+name.padEnd(12),(n/rate).toFixed(3)+'s','rms',dB(m.rms).toFixed(1),'peak',dB(m.pk).toFixed(1),'seam',seam.toFixed(3)+'/'+step.toFixed(3),'width',(1-corr).toFixed(2),'L/R',dB(Math.sqrt(l2/r2)).toFixed(1)+'dB',ms+'ms',worst.join(', '));
 if(out){wav('music_'+name,ch,rate);png('music_'+name,spectro(ch[0],rate,1100,210))}}
if(out&&sheet.length){const cols=10,w=108,h=84,R=Math.ceil(sheet.length/cols),img=Array.from({length:R*(h+6)},()=>new Uint8Array(cols*(w+6)).fill(60));sheet.forEach(([,x],i)=>spectro(x,A.SR,w,h).forEach((r,y)=>img[(i/cols|0)*(h+6)+y].set(r,i%cols*(w+6))));png('fx_sheet',img);fs.writeFileSync(path.join(out,'fx_sheet.txt'),sheet.map(([n],i)=>(i%cols?'':'\nrow '+(i/cols|0)+': ')+n).join(' '))}
if(!only){for(const p of ['road','crypt']){const a=A.make('music',p).takes[0][0].length,b=A.make('music',p+'_fight').takes[0][0].length;const k=a/b;if(Math.abs(k-Math.round(k))>1e-4)fails.push(p+': battle layer drifts, ratio '+k);console.log(p,'quiet / battle length',k)}}
console.log('render',total+'ms','memory',(bytes/1048576).toFixed(0)+'MB',fails.length?'FAILED\n'+fails.join('\n'):'all passed');process.exitCode=fails.length?1:0;
