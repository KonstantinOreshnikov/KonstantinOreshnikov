// Offline art bake. Use the existing game palette and sphere shader for the selector.
// Region textures are original synthetic height fields, not measured topography.
'use strict';
const fs=require('node:fs'),cp=require('node:child_process'),path=require('node:path');
process.chdir(path.join(__dirname,'..'));
const art={};
function pack(name,w,h,data,quality=82){
 const bytes=cp.execFileSync('convert',['-size',w+'x'+h,'-depth','8','rgba:-','-quality',String(quality),'webp:-'],{input:Buffer.from(data)});
 art[name]='url(data:image/webp;base64,'+bytes.toString('base64')+')';
 console.log(name,bytes.length);
}
let seed=702;
const rand=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296);
const source=fs.readFileSync('play/GenesisOfWorlds_Atlas.html','utf8').split('<script>')[1].split('function hdFrame(');
const bake=new Function(source[0]+'function hdFrame('+source[1].split('\n')[0]+
 '\nreturn (id,N)=>{const s=makeCampaign("c1","normal",id).planet; return hdFrame(hdGeometry(N),hdTexture(id,s,true,768,384),id==="earth"?1.6:0.6,id,s)}') ;
const paint=bake();
for(const id of ['mars','earth','mercury','luna','venus','titan','europa','pluto']){
 const N=id==='mars'?740:480;
 const data=paint(id,N);
 for(let k=0;k<N*N;k++){
  const x=(k%N/N-.5)/.425,y=(Math.floor(k/N)/N-.5)/.425,r=Math.hypot(x,y);
  if(r>1)continue;
  const light=Math.sqrt(1-r*r)*.46-.68*x-.45*y;
  const rim=Math.pow(r,19)*Math.max(0,.6-x-y);
  const grain=rand()*7-3;
  for(let c=0;c<3;c++)data[k*4+c]=data[k*4+c]*(.23+1.04*Math.min(1,Math.max(0,light+.31)))+rim*[66,87,112][c]+grain;
 }
 pack(id,N,N,data,89);
}
const clamp=x=>Math.max(0,Math.min(1,x));
const grid=Float32Array.from({length:512*512},()=>rand()-.5);
function noise(x,y){
 let i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j;
 u=u*u*(3-2*u);v=v*v*(3-2*v);
 const at=(a,b)=>grid[(a&511)+((b&511)<<9)];
 return (at(i,j)*(1-u)+at(i+1,j)*u)*(1-v)+(at(i,j+1)*(1-u)+at(i+1,j+1)*u)*v;
}
for(let r=0;r<2;r++){
 const W=1080,H=620,h=new Float32Array(W*H),data=new Uint8ClampedArray(W*H*4);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const i=y*W+x;
  let v=0,a=x*.004+10*r,b=y*.004;
  for(let f=1;f<256;f*=2){
   const n=noise(a*f,b*f);
   v+=(r?n:Math.abs(n))*65/Math.pow(f,.83);
   a+=.22*n/f;b+=.32*n/f;
  }
  if(r)v+=24*Math.tanh((Math.hypot((x-520)*.68,y-230)-226+v*.8)/25);
  else v+=16*Math.tanh((y-310+80*Math.sin(x*.009)+v*1.4)/14);
  h[i]=v;
 }
 function crater(cx,cy,R){
  for(let y=Math.max(0,cy-2*R);y<Math.min(H,cy+2*R);y++)for(let x=Math.max(0,cx-2*R);x<Math.min(W,cx+2*R);x++){
   const i=y*W+x,d=Math.hypot(x-cx,y-cy)/R+noise(x/20,y/20)*.05;
   h[i]+=R*(.115*Math.exp(-((d-1)**2)/.017)-.17*clamp((1-d)*3)+.055*Math.exp(-d*d/.021));
  }
 }
 for(let k=0;k<460;k++)crater(Math.floor(rand()*W),Math.floor(rand()*H),Math.ceil(2+rand()**5*29));
 for(const c of r?[[804,199,94],[240,43,62],[461,420,46]]:[[536,94,104],[824,477,80],[308,294,55]])crater(...c);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const i=y*W+x,dx=(h[i+1]??h[i])-h[i],dy=(h[i+W]??h[i])-h[i];
  const sun=(.71*dx+.56*dy+.38)/Math.hypot(dx,dy,1),shade=clamp(.39+sun*.55+.06*rand());
  const t=clamp(.5+(h[i]-(r?0:22))*.018);
  const c0=r?[30,72,98]:[95,42,38],c1=r?[205,174,136]:[234,144,86];
  for(let j=0;j<3;j++)data[4*i+j]=(c0[j]*(1-t)+c1[j]*t)*shade+[7,12,19][j];
  data[4*i+3]=255;
 }
 pack('basin'+r,W,H,data,77);
}
let stars=new Uint8ClampedArray(512*512*4);
for(let i=0;i<580;i++){
 const x=Math.floor(rand()*510)+1,y=Math.floor(rand()*510)+1,b=rand();
 for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)stars.set([185+rand()*70,214,255,210*b*b/(1+6*(k*k+j*j))],4*((y+j)*512+x+k));
}
pack('stars',512,512,stars);
fs.writeFileSync('assets/atlas-visual.json',JSON.stringify(art));
