const fs=require('node:fs');
const root='assets/world/';
const materials=new Set();
// Local Y is height. Each face carries a material, shared by the OBJ exporter and canvas projection.
function buildProp(name){
 const faces=[];
 function beam(x,y,z,w,h,d,color,angle=0){
  const points=[];
  for(let i=0;i<8;i++){
   const u=(i&1?.5:-.5)*w,v=(i&2?.5:-.5)*h;
   points.push([x+u*Math.cos(angle)-v*Math.sin(angle),y+u*Math.sin(angle)+v*Math.cos(angle),z+(i&4?.5:-.5)*d])
  }
  for(const ids of [[0,2,3,1],[4,5,7,6],[0,4,6,2],[1,3,7,5],[0,1,5,4],[2,6,7,3]])faces.push({color,v:ids.map(i=>points[i])})
 }
 const wood='#714833',iron='#41454b',gold='#c98945',trim='#97643d';
 if(name==='crate'){
  for(let i=-2;i<=2;i++)beam(i*8,20,0,7.6,39,38,i%2?wood:trim);
  for(const s of [-1,1]){
   beam(0,20,s*21,48,5,3,wood,s*.72);
   for(const j of [-1,1]){
    beam(0,20+j*17,s*21,44,6,5,trim);
    beam(j*18,20,s*21,5,40,4,wood);
    beam(j*18,20,0,4,42,41,iron);
    beam(j*18,20+s*17,24,2,2,2,gold)
   }
  }
 }else if(name==='lantern'){
  beam(0,5,0,20,10,20,iron);beam(0,52,0,7,94,7,wood);
  beam(10,93,0,42,5,7,trim);beam(12,82,0,30,4,4,wood,.75);
  beam(26,82,0,2,23,2,iron);beam(26,61,0,12,18,12,'#ffbd57');
  for(const s of [-1,1]){
   beam(26,61+s*10,0,17,3,17,iron);beam(0,51+s*36,0,10,5,10,gold);
   for(const j of [-1,1])beam(26+s*6,61,j*6,1.5,18,1.5,iron)
  }
  beam(26,74,0,10,4,10,gold)
 }else{
  for(let i=0;i<5;i++)beam(0,4+i*8,0,44-i*5,8,38-i*5,i%2?iron:'#60605c');
  beam(0,60,0,17,54,15,'#7b786b');beam(0,70,0,44,12,16,'#807c6e');
  beam(0,70,9,12,12,3,gold,.785);beam(0,70,11,7,7,2,iron,.785)
 }
 return faces
}
for(const name of ['crate','lantern','memorial']){
 let i=1, out='mtllib ashfall.mtl\no '+name+'\n';
 for(const {color,v} of buildProp(name)){
  materials.add(color);
  out+='usemtl m'+color.slice(1)+'\n'+v.map(p=>'v '+p.map(x=>(x/100).toFixed(5)).join(' ')+'\n').join('')+'f '+v.map(()=>i++).join(' ')+'\n'
 }
 fs.writeFileSync(root+name+'.obj',out)
}
fs.writeFileSync(root+'ashfall.mtl',[...materials].map(c=>'newmtl m'+c.slice(1)+'\nKd '+c.slice(1).match(/../g).map(x=>parseInt(x,16)/255).join(' ')+'\n').join('\n'))
