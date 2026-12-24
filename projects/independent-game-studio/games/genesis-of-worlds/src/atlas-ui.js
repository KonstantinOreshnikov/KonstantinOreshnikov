const ATLAS_TEXT={
 en:{
  launch:"Start with Mars Atlas",title:"Mars Atlas", regions:["Tharsis Ridge","Hellas Basin"],
  names:["Basalt mine","Ice gallery","Meridian City","Deep well","Terrace farms","Haven City","Meridian → Haven","Haven → Meridian","Orbital elevator"],
  guide:"Build both stations in each region to found a city. One crew serves both maps. Costs are paid at dispatch. Advance time to finish.",
  route:"Link both cities, then deliver two convoys each way. Win the base campaign to build the elevator.",
  ready:"Choose a project",start:"Dispatch",busy:"Crew deployed",locked:"Prerequisites",cost:"Missing",decision:"Resolve the event or crisis first",limit:"Year limit",
  built:"Online",year:"yr",per:"per year",city:"Founded",swap:"Switch to",network:"Freight corridor",done:"Orbital trade open",requires:"Both stations",both:"Both cities",victory:"Victory + 4 deliveries",reward:"On arrival",idle:"Explore two regions",caption:"Settlement plan · schematic",next:"Next"
 },
 ru:{
  launch:"Начать с Атласом Марса",title:"Атлас Марса", regions:["Хребет Фарсида","Равнина Эллада"],
  names:["Базальтовый рудник","Ледяная штольня","Город Меридиан","Глубокая скважина","Террасные фермы","Город Гавань","Меридиан → Гавань","Гавань → Меридиан","Орбитальный лифт"],
  guide:"Постройте обе станции в каждом регионе, чтобы основать город. На две карты выделена одна бригада. Ресурсы списываются при отправке. Запустите время, чтобы завершить работу.",
  route:"Соедините два города и доставьте по два груза в каждую сторону. После победы в основной кампании постройте лифт.",
  ready:"Выберите проект",start:"Отправить",busy:"Бригада занята",locked:"Условия",cost:"Не хватает",decision:"Сначала разрешите событие или кризис",limit:"Достигнут предел лет",
  built:"Работает",year:"г.",per:"в год",city:"Год основания",swap:"Перейти на",network:"Грузовой коридор",done:"Орбитальная торговля открыта",requires:"Обе станции",both:"Оба города",victory:"Победа и 4 доставки",reward:"По прибытии",idle:"Исследуйте два региона",caption:"Схема поселений",next:"Далее"
 },
 az:{
  launch:"Mars atlası ilə başla",title:"Mars atlası",regions:["Farsida silsiləsi","Ellada düzənliyi"],
  names:["Bazalt mədəni","Buz qalereyası","Meridian şəhəri","Dərin quyu","Pilləli fermalar","Liman şəhəri","Meridian → Liman","Liman → Meridian","Orbital lift"],
  guide:"Şəhər salmaq üçün hər bölgədə iki stansiya tikin. Hər iki xəritədə bir briqada işləyir. Resurslar göndəriş zamanı çıxılır. İşi tamamlamaq üçün vaxtı başladın.",
  route:"İki şəhəri birləşdirin və hər istiqamətə iki yük çatdırın. Əsas kampaniyada qalib gəldikdən sonra lifti tikin.",
  ready:"Layihə seçin",start:"Göndər",busy:"Briqada məşğuldur",locked:"Şərtlər",cost:"Çatışmır",decision:"Əvvəlcə hadisəni və ya böhranı həll edin",limit:"İl həddi",
  built:"İşləyir",year:"il",per:"ildə",city:"Salındığı il",swap:"Keçid",network:"Yük dəhlizi",done:"Orbital ticarət açıqdır",requires:"Hər iki stansiya",both:"Hər iki şəhər",victory:"Qələbə və 4 çatdırılma",reward:"Çatdırıldıqda",idle:"İki bölgəni araşdırın",caption:"Məskunlaşma sxemi",next:"Sonra"
 }
};
let atlasRegion=0,atlasKey="",atlasCampaign="";
function atlasMap(a,r,L){
 const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");
 svg.setAttribute("viewBox","0 0 420 160");
 svg.setAttribute("aria-label",L.caption+" · "+L.regions[r]);svg.setAttribute("role","group");
 function mark(tag,attrs,text){
  const e=document.createElementNS(svg.namespaceURI,tag);
  for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);
  if(text)e.textContent=text;
  svg.append(e);return e;
 }
 mark("rect",{width:420,height:160,rx:13,fill:r?"#143944":"#553129"});
 for(let k=0;k<13;k++){
  let d="";
  for(let j=0;j<=80;j++){
   const q=j*Math.PI/40,rad=(k+1)*(1+.09*Math.sin(5*q+.13*k)+.035*Math.sin(11*q));
   const x=(r?223:117)+rad*(r?21:15)*Math.cos(q),y=(r?84:65)+rad*(r?9:11)*Math.sin(q)+.14*(x-200);
   d+=(j?"L":"M")+x.toFixed(1)+" "+y.toFixed(1);
  }
  mark("path",{d,fill:"none",stroke:r?"#4b8993":"#be7854",opacity:.56,"stroke-width":1});
 }
 const pts=r?[[60,108],[180,33],[345,88]]:[[61,52],[208,121],[346,41]];
 for(const i of [0,1]){
  const [x1,y1]=pts[i],[x2,y2]=pts[2];
  mark("line",{x1,y1,x2,y2,stroke:"#f7da9a","stroke-width":2,"stroke-dasharray":a.built&(1<<(r*3+2))?"none":"6 5"});
 }
 pts.forEach(([x,y],i)=>{
  const n=r*3+i;
  const pin=mark("circle",{cx:x,cy:y,r:17,fill:a.built&(1<<n)?"#65e3b4":a.job===n?"#ffce75":"#182838",stroke:"#fff","stroke-width":2});
  pin.setAttribute("role","button");
  pin.setAttribute("aria-label",L.names[n]);
  pin.setAttribute("tabindex","0");
  pin.setAttribute("data-pin",n);
  pin.onclick=()=>{
    const card=$("atlas-site-"+n);
    card.scrollIntoView({block:"center"});
    card.focus({preventScroll:true});
  };
  pin.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();pin.onclick()}};
  mark("text",{"pointer-events":"none",x,y:y+5,"text-anchor":"middle",fill:(a.built&(1<<n))||a.job===n?"#0a1e2c":"#fff","font-weight":700},String(i+1));
 });
 return svg;
}
function renderAtlas(c){
 const root=$("atlas");
 if(c.worldId!=="mars"){root.hidden=true;return}
 root.hidden=false;
 if(atlasCampaign!==c.campaignId){atlasCampaign=c.campaignId;atlasRegion=0;atlasKey=""}
 const L=ATLAS_TEXT[lang],a=c.atlas,r=atlasRegion;
 const status=a?.job!=null?L.names[a.job]+" · "+a.left+" "+L.year:a?.lift?L.done:a?L.ready:L.idle;
 updateText($("atlas-title"),L.title+"  /  "+status);
 if(!root.open||tab!=="overview")return;
 const state=a||atlasState();
 const key=[lang,r,state.built,state.supply,state.job,state.loads.join(),state.founded.join(),state.lift,c.progress.wonAt,!!c.progress.event,!!c.civil.crisis,c.planet.year>999990?c.planet.year:0,...ATLAS_KEYS.map(k=>state.job===null?Math.min(k==="credits"?600:90,c[k]):0)].join("|");
 if(key===atlasKey)return;
 atlasKey=key;
 const box=$("atlas-body"),nav=el("div",undefined,"row");
 for(const i of [0,1])nav.append(button(L.regions[i],()=>{atlasRegion=i;renderAtlas(current())},{"data-region":i,"aria-pressed":String(i===r)}));
 const imageKey=[r,state.built,state.job,lang].join("|");
 let image=box.querySelector("svg");
 if(image?.dataset.regionKey!==imageKey){image=atlasMap(state,r,L);image.dataset.regionKey=imageKey}
 box.replaceChildren(el("p",L.guide),nav,image,el("small",L.caption+" · "+L.regions[r]));
 const material=(k,v)=>t(k)+" "+fmt(v);
 for(const i of [3*r,3*r+1,3*r+2,6,7,8]){
  if(i===6)box.append(el("h3",L.network),el("p",L.route));
  const row=el("div",undefined,"atlas-row"),q=atlasQuote(i),block=atlasBlocker(c,i);
  const complete=i<6?!!(state.built&(1<<i)):i<8?state.loads[i-6]===2:!!state.lift;
  row.id="atlas-site-"+i;row.tabIndex=-1;
  const prefix=i<6?(i%3+1)+" · ":"";
  row.append(el("strong",prefix+L.names[i]+(i===6||i===7?" · "+state.loads[i-6]+"/2":"")));
  const other=r?["ore",3]:["food",4],alt=!!(state.supply&(1<<r)),town=i===2||i===5;
  const output=i<6?town&&alt?other:q.slice(5):i===8?["credits",40]:[i===6?"food":"water",60];
  row.append(el("small",t(output[0])+" +"+fmt(output[1])+" · "+(i===6||i===7?L.reward:L.per)));
  if(complete){
   row.append(el("b","✓ "+(town?L.city+" "+state.founded[r]:i===8?L.done+" · "+state.lift:L.built)));
   if(town)row.append(button(L.swap+" "+t(alt?q[5]:other[0])+" +"+fmt(alt?q[6]:other[1]),()=>action(x=>atlasSwitch(x,r)),{"data-supply":r},block==="decision"));
  }else if(state.job===i)row.append(el("b",L.busy));
  else{
   const amounts=ATLAS_KEYS.map((k,j)=>q[j]?material(k,q[j]):"").filter(Boolean);
   row.append(el("small",amounts.join(" · ")+" · "+q[4]+" "+L.year));
   let label=L[block]||L.start;
   if(block==="cost")label+=" · "+ATLAS_KEYS.map((k,j)=>q[j]>c[k]?material(k,q[j]-c[k]):"").filter(Boolean).join(" · ");
   if(block==="locked")label+=" · "+(i<6?L.requires:i<8?L.both:L.victory);
   row.append(button(label,()=>action(x=>atlasStart(x,i)),{"data-atlas":i},!!block));
  }
  box.append(row);
 }
}
$("atlas").ontoggle=()=>{if(current())renderAtlas(current())};

$("atlas-new").onclick=()=>{
 if(chosen!=="mars")return;
 newGame();
 if(screen==="game"){
   $("atlas").open=true;
   renderAtlas(current());
   $("atlas-title").focus();
   $("atlas-title").scrollIntoView({block:"center"});
 }
};
