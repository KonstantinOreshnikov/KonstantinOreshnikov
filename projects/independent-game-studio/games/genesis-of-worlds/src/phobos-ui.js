const PH_TEXT={
 en:["Phobos • Seed colony","Orbital lift required","Crew busy","Resolve the decision","Complete both sets","Needs waste","Check capacity","Year limit","Restock","Hull","Biomes","Waste","Meridian • Cast two","Meridian • Assemble one","Haven • Grow biome","Launch colony","Each hull makes one waste. Haven turns one waste into one biome. Store up to two waste. Pay upfront and advance time. Launch all four pairs for +6 food and water per year.","Colony established","Year","Advance time","Choose an order"],
 ru:["Фобос • Первая колония","Нужен лифт","Бригада занята","Примите решение","Соберите оба комплекта","Нужны отходы","Нет места","Лимит лет","Пополните запасы","Секции","Биомы","Отходы","Меридиан • Отлить две","Меридиан • Собрать одну","Гавань • Вырастить биом","Запустить колонию","Каждая секция даёт единицу отходов. Гавань превращает её в биом. Склад вмещает две единицы. Оплатите заказ и запустите время. Отправьте четыре пары на Фобос, чтобы получать по 6 еды и воды в год.","Колония основана","Год","Запустите время","Выберите заказ"],
 az:["Fobos • İlk koloniya","Orbital lift lazımdır","Heyət məşğuldur","Qərar verin","Hər iki dəsti tamamlayın","Tullantı lazımdır","Yer yoxdur","İl həddi","Ehtiyatı artırın","Bölmə","Biom","Tullantı","Meridian • İki bölmə tök","Meridian • Bir bölmə yığ","Liman • Biom yetişdir","Koloniyanı göndər","Hər bölmə bir tullantı yaradır. Liman onu bioma çevirir. Anbar iki vahid tutur. Əvvəl ödəyin və vaxtı başladın. Dörd cüt göndərin və ildə 6 qida və 6 su alın.","Koloniya quruldu","İl","Vaxtı başladın","Sifariş seçin"]
};
let phKey="";
function renderPhobos(c){
 const box=$("phobos");
 box.hidden=!c.atlas?.lift;
 if(box.hidden){phKey="";return}
 const p=c.phobos||{hull:0,bio:0,job:0,left:0},L=PH_TEXT[lang];
 const reasons=PH_COST.map((_,i)=>phReason(c,i));
 const key=[lang,p.hull,p.bio,p.job,p.left,p.settled,...reasons].join("/");
 if(key===phKey)return;
 phKey=key;
 const track=el("div",undefined,"ph-track");
 const A=ATLAS_TEXT[lang];
 for(const [i,title] of [A.names[2],A.names[5],"PHOBOS"].entries()){
  const node=el("span",title);
  node.className=(i===0?p.hull===4:i===1?p.bio===4:p.settled)?"lit":"";
  if(p.job&&(p.job<3?0:p.job-2)===i)node.className="working";
  track.append(node);
 }
 const meters=el("div",undefined,"ph-level");
 [p.hull,p.bio,p.hull-p.bio].forEach((v,i)=>{
  const m=el("div",L[9+i]+" "+v+"/"+(i===2?2:4));
  const bar=el("progress");bar.max=i===2?2:4;bar.value=v;m.append(bar);meters.append(m);
 });
 const title=el("h2",L[0]);
 box.replaceChildren(title,track,meters);
 if(p.settled){
  box.append(el("strong",L[17]+" · "+L[18]+" "+p.settled),el("p","+6 "+t("food")+" · +6 "+t("water")+" / "+A.year));
  return;
 }
 box.append(el("p",L[16]));
 if(p.job){
  box.append(el("strong",L[11+p.job]+" · "+p.left+" "+A.year+" · "+L[19]));
  return;
 }
 const orders=el("div",undefined,"ph-orders");
 PH_COST.forEach((cost,i)=>{
  const b=button(L[i+12],()=>action(x=>phOrder(x,i)),{"data-ph":i},!!reasons[i]);
  b.append(el("small",ATLAS_KEYS.map((k,j)=>cost[j]?cost[j]+" "+t(k):"").filter(Boolean).concat(cost[4]+" "+A.year).join(" · ")));
  if(reasons[i])b.append(el("small",L[reasons[i]]));
  orders.append(b);
 });
 box.append(el("strong",L[20]),orders);
}
