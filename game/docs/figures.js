// Shows the game's sculpted figures on the Armoury and Bestiary pages: drag to turn, scroll to zoom, one button per movement.
import * as T from 'three';
import {GLTFLoader} from '../assets/vendor/three/loaders/GLTFLoader.js';
const loader=new GLTFLoader(),files=new Map(),get=name=>{if(!files.has(name)){const p=loader.loadAsync('../assets/sculpt/'+name+'.glb');p.catch(()=>files.delete(name));files.set(name,p)}return files.get(name)};
// Hair stops at the brim of a hat: hairTop is a height on the unposed figure.
const top={value:9},trim=m=>{if(m.userData.trim)return;m.userData.trim=true;m.onBeforeCompile=s=>{s.uniforms.uTop=top;s.vertexShader='varying float vRest;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vRest=position.y;');s.fragmentShader='uniform float uTop;varying float vRest;\n'+s.fragmentShader.replace('#include <map_fragment>','if(vRest>uTop)discard;\n#include <map_fragment>')};m.needsUpdate=true};
// The same overcast sky the game lets its metal mirror.
function sky(){
 const w=128,h=64,d=new Uint16Array(w*h*4),half=T.DataUtils.toHalfFloat;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const up=y/(h-1)*2-1,a=x/w*Math.PI*2,lamp=Math.exp(-((up-.55)**2)*16-(Math.sin((a-2.2)/2)**2)*9)*3.4,edge=Math.exp(-up*up*26)*.42,v=up<0?.11+.12*(1+up):.42+.3*up;
  d.set([half(v*.94+edge*1.1+lamp),half(v+edge+lamp*.95),half(v*1.14+edge*.86+lamp*.86),half(1)],(y*w+x)*4)
 }
 const t=new T.DataTexture(d,w,h,T.RGBAFormat,T.HalfFloatType);t.mapping=T.EquirectangularReflectionMapping;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t
}
export function figures(canvas,actions,say=()=>{}){
 let gl;try{gl=new T.WebGLRenderer({canvas,alpha:true,antialias:true})}catch{say('This page needs WebGL to show the figures.');return{show:async()=>{}}}
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(26,1,.1,60),turn=new T.Group(),key=new T.DirectionalLight(0xffe6c4,2.7),rim=new T.DirectionalLight(0xa9d2ff,2.6);
 gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.05;scene.environment=sky();scene.environmentIntensity=.85;key.position.set(-2,3.4,4);rim.position.set(2.6,3,-3.4);scene.add(key,rim,new T.HemisphereLight(0xdfe6ff,0x4a3f3a,.75),turn);
 const g=Object.assign(document.createElement('canvas'),{width:256,height:256}).getContext('2d'),s=g.createRadialGradient(128,128,0,128,128,128);s.addColorStop(0,'#000c');s.addColorStop(.55,'#0007');s.addColorStop(1,'#0000');g.fillStyle=s;g.fillRect(0,0,256,256);
 const floor=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:new T.CanvasTexture(g.canvas),transparent:true,depthWrite:false}));floor.rotation.x=-Math.PI/2;scene.add(floor);
 let yaw=.32,zoom=1,mixer=null,acts={},clip='Idle',playing=true,box=null,stamp=0,then=0;
 const fit=()=>{const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;gl.setPixelRatio(Math.min(2,devicePixelRatio));gl.setSize(w,h,false);cam.aspect=w/h;if(!box)return;
  const size=box.getSize(new T.Vector3()),mid=(box.min.y+box.max.y)/2,t=Math.tan(13*Math.PI/180),wide=Math.max(size.x,size.z),far=Math.max(size.y*.72/t,wide*.62/t/cam.aspect)/zoom,low=mid-far*t*.17;cam.position.set(0,low+far*.13,far);cam.lookAt(0,low,0);cam.updateProjectionMatrix()};
 const play=name=>{const next=acts[name],old=acts[clip];if(!next)return;if(old&&old!==next)old.fadeOut(.18);const loop=/Idle|Walk|Run|Work/.test(name);next.reset().setLoop(loop?T.LoopRepeat:T.LoopOnce,Infinity).fadeIn(.18);next.clampWhenFinished=name==='Death';next.play();clip=name;playing=true;buttons()};
 const buttons=()=>{actions.replaceChildren();for(const name of [...Object.keys(acts),playing?'Pause':'Play']){const b=document.createElement('button');b.textContent=name;b.classList.toggle('on',name===clip);b.onclick=()=>{if(acts[name])play(name);else{playing=!playing;buttons()}};actions.append(b)}};
 // files: the figure first, then pieces worn on the same skeleton; weapon: held in the right hand, or in both
 async function show({files:names,weapon,hands=[17],hide=()=>false,hairTop=9}){
  const token=++stamp;say('');let all;try{all=await Promise.all([...names,...weapon?[weapon]:[]].map(get))}catch{if(token===stamp)say('This figure could not be loaded. Check your connection and pick it again.');return}
  if(token!==stamp)return;const W=weapon&&all.pop(),[body,...worn]=all,root=body.scene;turn.clear();turn.add(root);top.value=hairTop;let bones;
  for(const f of all)f.scene.traverse(m=>{if(m.isMesh){m.frustumCulled=false;m.visible=!hide(m.material.name);if(m.material.name.startsWith('hair:'))trim(m.material)}});
  root.traverse(m=>{if(m.isSkinnedMesh)bones??=m.skeleton});root.traverse(m=>{if(m.isSkinnedMesh)m.bind(bones,m.bindMatrix)});
  for(const old of root.userData.worn||[])old.removeFromParent();root.userData.worn=[];
  for(const f of worn)f.scene.traverse(p=>{if(!p.isSkinnedMesh)return;const m=new T.SkinnedMesh(p.geometry,p.material);m.bind(bones,p.bindMatrix);m.frustumCulled=false;m.visible=p.visible;root.userData.worn.push(m)});for(const m of root.userData.worn)root.add(m);
  if(W)for(const h of hands){const w=W.scene.clone(true);if(h===10)w.scale.x=-1;bones.bones[h].add(w);root.userData.worn.push(w)}
  mixer=new T.AnimationMixer(root);acts={};for(const c of body.animations)acts[c.name]=mixer.clipAction(c);
  mixer.addEventListener('finished',e=>{if(e.action.getClip().name!=='Death'&&acts.Idle)play('Idle')});clip='';play(acts.Idle?'Idle':Object.keys(acts)[0]);mixer.update(0);root.updateMatrixWorld(true);
  box=new T.Box3().setFromObject(root,true);const size=box.getSize(new T.Vector3());floor.scale.setScalar(Math.max(size.x,size.z)*1.5);fit()
 }
 (function frame(now=0){requestAnimationFrame(frame);const dt=Math.min(.08,(now-then)/1000);then=now;if(document.hidden||!mixer)return;if(playing)mixer.update(dt);turn.rotation.y=yaw;gl.render(scene,cam)})();
 let last=null;canvas.onpointerdown=e=>{last=e.clientX;canvas.setPointerCapture(e.pointerId)};canvas.onpointermove=e=>{if(last!==null){yaw+=(e.clientX-last)*.011;last=e.clientX}};canvas.onlostpointercapture=()=>last=null;
 canvas.onwheel=e=>{e.preventDefault();zoom=Math.max(.7,Math.min(2.6,zoom-e.deltaY*.001));fit()};new ResizeObserver(fit).observe(canvas);return{show}
}
