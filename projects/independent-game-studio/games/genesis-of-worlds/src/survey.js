const SURVEY={
 en:["Destination","Start","Stations","Available","In progress","Locked","Operational","Years left","Regional survey"],
 ru:["Мир","Начать","Станции","Доступно","В работе","Закрыто","Работает","Осталось лет","Карта региона"],
 az:["Dünya","Başla","Stansiyalar","Mümkündür","İş gedir","Bağlıdır","İşləyir","Qalan il","Bölgənin xəritəsi"]
};
function surveyMenu(){
 const L=SURVEY[lang],label=chosen==="earth"?{ru:"Земля",az:"Yer",en:"Earth"}[lang]:t(chosen);
 const row=WORLDS.find(x=>x[0]===chosen);
 const start=WORLD_DATA[chosen].start;
 $("briefing").dataset.planet=chosen;
 $("destination").textContent=label;
 $("destination-hint").textContent=t(chosen+"Hint");
 $("telemetry").textContent=start[0]+" °C   /   "+start[1]+" kPa";
 $("tier").textContent=L[0]+"  ·  "+t("difficulty")+" "+row[1]+"/5";
 $("new").textContent=L[1]+" · "+t(chosen);
 $("atlas-new").textContent=ATLAS_TEXT[lang].launch;
 for(const b of $("worlds").children){
  const id=b.dataset.world;
  b.firstChild.textContent=id==="earth"?{ru:"Земля",az:"Yer",en:"Earth"}[lang]:t(id);
  b.title=t(id+"Hint");
  b.setAttribute("aria-label",t(id)+" · "+t(id+"Hint"));
 }
}
const SURVEY_ICONS=[
 "M-18 13L-8-5 0 5 7-10 19 13Z M-12-15Q0-22 13-11 M2-16L-11 4",
 "M0-20V20 M-17-10L17 10 M17-10L-17 10 M-5-15L0-10 5-15 M-5 15L0 10 5 15 M10-12L9-5 16-3 M-10 12L-9 5-16 3 M-10-12L-9-5-16-3 M10 12L9 5 16 3",
 "M-19 14H19 M-16 14V-3H-7V14 M-6 14V-13H6V14 M0-13V-19 M7 14V2H16V14 M0-7V-4 M0 2V5",
 "M0-19C-3-12-13-3-13 5A13 13 0 0 0 13 5C13-3 3-12 0-19Z M-7 5Q-7 11 0 12",
 "M0 18V0 M0 9Q-16 9-17-7Q0-7 0 9 M0 1Q0-16 17-17Q17 0 0 1 M-15 18Q0 12 15 18",
 "M-19 8V2A19 18 0 0 1 19 2V8Z M-8 8Q-9-8 0-16Q9-8 8 8 M-18 15H18 M-18 0H18"
];
function atlasMap(a,r,L){
 const words=SURVEY[lang],ns="http://www.w3.org/2000/svg";
 function mark(parent,tag,attrs,text){
  const e=document.createElementNS(ns,tag);
  for(const [key,v] of Object.entries(attrs))e.setAttribute(key,v);
  if(text)e.textContent=text;
  parent?.append(e);return e;
 }
 const svg=mark(null,"svg",{viewBox:"0 0 540 310",role:"group","aria-label":words[8]+" · "+L.regions[r],"data-terrain":r});
 const points=r?[[126,63],[411,83],[255,217]]:[[121,81],[414,58],[290,219]];
 const city=points[2];
 for(let i=0;i<2;i++){
  const [x,y]=points[i],sign=i?1:-1,mid=city[0]+sign*50;
  const path="M"+x+" "+y+" l"+(sign*45)+" 22 V171 L"+mid+" 212 L"+city.join(" ");
  const open=!!(a.built&(1<<(r*3+i)));
  mark(svg,"path",{d:path,stroke:"#041221","stroke-width":10,fill:"none","stroke-linejoin":"round",opacity:.77});
  mark(svg,"path",{d:path,stroke:open?"#79ffd7":"#ffce8c","stroke-width":4,"stroke-dasharray":open?"none":"10 6",fill:"none"});
  mark(svg,"circle",{cx:x+sign*45,cy:171,r:6,fill:open?"#79ffd7":"#ffce8c",stroke:"#122231","stroke-width":3});
 }
 points.forEach(([x,y],i)=>{
  const n=r*3+i,done=!!(a.built&(1<<n)),busy=a.job===n;
  const locked=!done&&!busy&&i===2&&(a.built&ATLAS_MASK[n])!==ATLAS_MASK[n];
  const tint=done?"#75f7c9":busy?"#ffbd69":locked?"#c2c9d7":"#94e4ff";
  const name=L.names[n],state=words[done?6:busy?4:locked?5:3];
  const pin=mark(svg,"g",{transform:"translate("+x+" "+y+")",role:"button",tabindex:0,"data-pin":n,"aria-label":name+" · "+state});
  mark(pin,"circle",{r:39,fill:"#05101cc9",stroke:"#fff6","stroke-width":1});
  mark(pin,"circle",{r:32,fill:"#0b2131",stroke:tint,"stroke-width":4,"stroke-dasharray":busy?"8 4":locked?"3 3":"none"});
  mark(pin,"path",{d:SURVEY_ICONS[n],fill:"none",stroke:tint,"stroke-width":3.2,"stroke-linecap":"round","stroke-linejoin":"round"});
  mark(pin,"rect",{x:-109,y:39,width:218,height:38,rx:9,fill:"#071624",stroke:tint,"stroke-width":1.5});
  const title=mark(pin,"text",{y:65,"text-anchor":"middle",fill:"#fff","font-size":21,"font-weight":700},name);
  if(name.length>15){title.setAttribute("textLength",200);title.setAttribute("lengthAdjust","spacingAndGlyphs")}
  const badge=mark(pin,"g",{transform:"translate(27 -23)"});
  mark(badge,"circle",{r:14,fill:tint,stroke:"#081728","stroke-width":2});
  mark(badge,"path",{d:done?"M-7 0L-2 5 7-5":busy?"M0-7V0L5 3 M-9 0A9 9 0 1 0 9 0A9 9 0 1 0 -9 0":locked?"M-6 0H6V7H-6Z M-4 0V-3A4 4 0 0 1 4-3V0":"M-6 0H6 M0-6V6",stroke:"#081728","stroke-width":2.8,fill:"none","stroke-linejoin":"round","stroke-linecap":"round"});
  pin.onclick=()=>{const card=$("atlas-site-"+n);card.scrollIntoView({block:"center"});card.focus({preventScroll:true})};
  pin.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();pin.onclick()}};
 });
 return svg;
}
