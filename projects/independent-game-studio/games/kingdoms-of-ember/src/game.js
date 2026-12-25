
'use strict';
const $=id=>document.getElementById(id);const W=16,H=12,S=64,STORE='kingdoms-ember-tactics-v1';const LANG={
ru:{subtitle:'ТАКТИЧЕСКАЯ ХРОНИКА · ВДОХНОВЛЕНО КЛАССИКОЙ',endTurn:'Завершить ход',newGame:'Новая игра',guide:'Правила',export:'Скачать JSON',import:'Загрузить JSON',yourUnits:'Ваши войска',enemyUnits:'Вражеские войска',moveTiles:'Доступные клетки',attackTiles:'Атакуемые клетки',captureTiles:'Захват',objectives:'Цели и кампания',journal:'Хроника сражения',clearLog:'Очистить',helpTitle:'ТАКТИКА И ПОДСКАЗКИ',disclaimer:'Самостоятельная игра по мотивам пошаговых стратегий середины 2000-х. Оригинальные графика, код и сюжет Ancient Empires II не используются.',inspect:'Разведка / выбранный объект',barracks:'Найм войск',command:'Командный штаб',turn:'Ход',gold:'Золото',friendly:'Союзники',hostile:'Противники',day:'Ваш ход',selectUnit:'Выберите свой отряд или замок.',selectCell:'Коснитесь своей армии или строения на карте.',unit:'Отряд',owner:'Владелец',hp:'Здоровье',power:'Атака',defense:'Защита',range:'Дальность',move:'Ход',xp:'Опыт',terrain:'Местность',building:'Строение',income:'Доход за ход',heal:'Лечение в городе',buy:'Нанять',goldNeeded:'Не хватает золота',occupied:'Клетка занята',noCastle:'Выберите свой свободный замок для найма.',moved:'Движение',attacked:'Атака',capture:'Захватить',repair:'Починить',wait:'Ожидать',cancel:'Отмена',ready:'Готов',done:'Действовал',recruited:'Отряд нанят',current:'Сейчас',next:'Следующий ход',defBonus:'Бонус защиты',damage:'Ожидаемый урон',counter:'Ответный удар',defeat:'Враг уничтожен',enemyTurn:'Ход соперника',battleOver:'Сражение окончено',victory:'Победа!',lost:'Поражение',victoryText:'Вы освободили эти земли. Следующий сценарий уже доступен.',loseText:'Армия разбита, но королевство ещё можно восстановить в новой кампании.',continue:'Далее',retry:'Повторить',close:'Закрыть',newConfirm:'Начать новую кампанию? Текущее сохранение будет заменено.',yes:'Начать',no:'Нет',rules:'Правила',rulesText:'Выберите свой отряд → зелёная клетка для перемещения → красного врага для атаки. Можно атаковать с места, либо после перемещения (если позволяет тип войск). Золотые маркеры: строения для захвата. Солдаты захватывают, инженер ремонтирует, замки нанимают бойцов. Города приносят золото каждый ход, восстанавливают здоровье стоящим на них своим войскам. Победа — захватить вражеский штаб или уничтожить всю армию при отсутствии у врага замков. Сохраняйте JSON для переноса партии.',scenario:'Сценарий',scenarios:['Пограничная застава','Перевал снов','Тень цитадели','Великая битва'],missions:['Захватите центральную сторожевую башню и победите гарнизон.', 'Овладейте лесным перевалом и сломите сопротивление.', 'Возьмите цитадель противника и удержите её.', 'Разбейте последнюю армию Сумерек.'],incomeSummary:'Доход',threat:'Угроза',tipTerrain:'Лес и холмы укрывают войска, укрепления дают самую высокую защиту.',tipCapture:'Пехота захватывает деревни и замки, если завершит ход на клетке.',tipArmy:'Покупайте войска только в свободном принадлежащем вам замке.',tipRange:'Лучники и маги бьют издалека, катапульты особенно сильны против укреплений.',tipEconomy:'Больше захваченных домов и замков — выше доход в начале следующего хода.',tipWatch:'Подсветка показывает только допустимые ходы; прогноз урона рассчитывается по текущему состоянию.',tips:['Укрытия','Здания','Вербовка','Дистанция','Экономика','Прогноз'],music:'',rank:'Звание',ranks:['Новобранец','Защитник','Тактик','Воевода','Легенда'],wins:'Побед',kills:'Поражено',wealth:'Заработано',progress:'Прогресс',sel:'Выберите',moveHint:'Зелёные клетки — переместиться. Красные — атаковать. Золотые — захватить.',noActions:'Действия закончились — завершите ход.',result:'Итог хода',saved:'Игра сохранена',loaded:'Сохранение загружено',invalid:'Некорректное сохранение',selected:'Выбран',invalidMove:'Невозможный ход',danger:'Опасность',easy:'Лёгкий',normal:'Обычный',hard:'Сложный',mode:'Сложность',chooseMode:'Выберите карту',skirmish:'Свободная битва',campaign:'Кампания',start:'Начать',endTurnConfirm:'Все отряды закончили ход?',yesEnd:'Да, продолжить',noEnd:'Продолжить играть',enemyWins:'Противник захватил вашу крепость',youWin:'Вы захватили вражескую крепость',autoturn:'Быстрый ход',turnBanner:'Ход соперника',moneyBefore:'Золото в начале',moneyAfter:'Золото в конце',allied:'Союзник',opposing:'Враг',healAction:'Лечение',foe:'Вражеский',cost:'Цена',formation:'Состав',clickBoard:'Кликните по полю для выбора или действия.',toggleThreat:'Зоны угрозы',threatTiles:'Опасные клетки',threatCount:'Враг может атаковать эту клетку',counterNone:'Без ответного удара',combatAdvice:'Выберите врага для просмотра прогноза.'},
en:{subtitle:'TACTICAL CHRONICLE · INSPIRED BY THE CLASSICS',endTurn:'End turn',newGame:'New game',guide:'How to play',export:'Export JSON',import:'Import JSON',yourUnits:'Your forces',enemyUnits:'Enemy forces',moveTiles:'Move range',attackTiles:'Attack targets',captureTiles:'Capture',objectives:'Objectives & campaign',journal:'Battle chronicle',clearLog:'Clear',helpTitle:'TACTICS & TIPS',disclaimer:'Independent game inspired by mid-2000s turn-based strategy. Does not use original Ancient Empires II code, art or story.',inspect:'Inspect / selected object',barracks:'Recruitment',command:'War council',turn:'Turn',gold:'Gold',friendly:'Allies',hostile:'Enemies',day:'Your turn',selectUnit:'Select one of your units or castles.',selectCell:'Select an allied unit or building.',unit:'Unit',owner:'Owner',hp:'Health',power:'Attack',defense:'Defense',range:'Range',move:'Move',xp:'Experience',terrain:'Terrain',building:'Building',income:'Income per turn',heal:'Healing in town',buy:'Recruit',goldNeeded:'Not enough gold',occupied:'Tile occupied',noCastle:'Select an empty allied castle to recruit.',moved:'Movement',attacked:'Attack',capture:'Capture',repair:'Repair',wait:'Wait',cancel:'Cancel',ready:'Ready',done:'Done',recruited:'Unit recruited',current:'Now',next:'Next turn',defBonus:'Defense bonus',damage:'Expected damage',counter:'Counterattack',defeat:'Enemy defeated',enemyTurn:'Enemy turn',battleOver:'Battle over',victory:'Victory!',lost:'Defeat',victoryText:'The lands are free. A new scenario awaits.',loseText:'The army has fallen, but your kingdom can rise again.',continue:'Continue',retry:'Retry',close:'Close',newConfirm:'Start a new campaign? Current progress will be replaced.',yes:'Begin',no:'Cancel',rules:'How to play',rulesText:'Select your unit → green tile to move → red enemy to attack. Some units attack after moving; heavy units must remain still. Gold markers show capturable buildings. Infantry captures, engineers repair, castles recruit. Owned towns generate gold each turn and heal their garrison. Win by taking the enemy headquarters or eliminating its army when no castles remain. Export your save as JSON to move between files.',scenario:'Scenario',scenarios:['Border Watch','Dreamwood Pass','Shadow Citadel','The Last Stand'],missions:['Capture the central watchtower and rout the garrison.','Take the wooded pass and break enemy resistance.','Seize the opposing citadel and hold it.','Defeat the last army of the Dusk.'],incomeSummary:'Income',threat:'Threat',tipTerrain:'Forests and hills protect units. Fortresses offer the strongest defense.',tipCapture:'Infantry can capture towns and castles by ending a turn on them.',tipArmy:'Recruit units only at an empty castle you own.',tipRange:'Archers and mages attack at range; catapults punish fortified targets.',tipEconomy:'Every captured town or castle increases income next turn.',tipWatch:'Legal moves are highlighted; damage preview uses the current battle state.',tips:['Cover','Capture','Recruitment','Range','Economy','Forecast'],rank:'Rank',ranks:['Recruit','Guardian','Tactician','Marshal','Legend'],wins:'Wins',kills:'Kills',wealth:'Earned',progress:'Progress',sel:'Select',moveHint:'Green — move. Red — attack. Gold — capture.',noActions:'No actions left; end the turn.',result:'Turn summary',saved:'Game saved',loaded:'Save imported',invalid:'Invalid save',selected:'Selected',invalidMove:'Illegal move',danger:'Danger',easy:'Easy',normal:'Normal',hard:'Hard',mode:'Difficulty',chooseMode:'Choose your battle',skirmish:'Skirmish',campaign:'Campaign',start:'Start',endTurnConfirm:'End turn with unused units?',yesEnd:'Yes, end turn',noEnd:'Keep playing',enemyWins:'Enemy captured your citadel',youWin:'You captured the enemy citadel',autoturn:'Fast turn',turnBanner:'Enemy turn',moneyBefore:'Starting gold',moneyAfter:'Ending gold',allied:'Ally',opposing:'Enemy',healAction:'Healing',foe:'Enemy',cost:'Cost',formation:'Forces',clickBoard:'Click the field to inspect or act.',toggleThreat:'Threat zones',threatTiles:'Threatened tiles',threatCount:'Enemy can attack this tile',counterNone:'No retaliation',combatAdvice:'Select an enemy to preview combat.'},
az:{subtitle:'TAKTİKİ SALNAMƏ · KLASSİK OYUNLARDAN İLHAMLANIB',endTurn:'Gedişi bitir',newGame:'Yeni oyun',guide:'Qaydalar',export:'JSON saxla',import:'JSON yüklə',yourUnits:'Sizin qoşunlar',enemyUnits:'Rəqib qoşunları',moveTiles:'Hərəkət xanaları',attackTiles:'Hücum xanaları',captureTiles:'Ələ keçirmə',objectives:'Məqsədlər və kampaniya',journal:'Döyüş salnaməsi',clearLog:'Təmizlə',helpTitle:'TAKTİKA VƏ MƏSLƏHƏTLƏR',disclaimer:'2000-ci illərin növbəli strategiyalarından ilhamlanan müstəqil oyun. Ancient Empires II-nin orijinal kodu, qrafikası və süjetindən istifadə olunmur.',inspect:'Kəşfiyyat / seçilmiş obyekt',barracks:'Qoşun toplama',command:'Hərbi qərargah',turn:'Gediş',gold:'Qızıl',friendly:'Müttəfiqlər',hostile:'Düşmənlər',day:'Sizin gedişiniz',selectUnit:'Öz dəstənizi və ya qalanızı seçin.',selectCell:'Xəritədən öz dəstənizi və ya tikilinizi seçin.',unit:'Dəstə',owner:'Sahib',hp:'Can',power:'Hücum',defense:'Müdafiə',range:'Məsafə',move:'Hərəkət',xp:'Təcrübə',terrain:'Ərazi',building:'Tikili',income:'Gedişlik gəlir',heal:'Şəhərdə sağalma',buy:'Yığ',goldNeeded:'Qızıl çatışmır',occupied:'Xana tutulub',noCastle:'Qoşun yığmaq üçün boş öz qalanızı seçin.',moved:'Hərəkət',attacked:'Hücum',capture:'Ələ keçir',repair:'Təmir et',wait:'Gözlə',cancel:'Ləğv et',ready:'Hazır',done:'İşləndi',recruited:'Dəstə yığıldı',current:'İndi',next:'Növbəti gediş',defBonus:'Müdafiə bonusu',damage:'Gözlənilən zərər',counter:'Əks-hücum',defeat:'Düşmən məğlub oldu',enemyTurn:'Rəqibin gedişi',battleOver:'Döyüş bitdi',victory:'Qələbə!',lost:'Məğlubiyyət',victoryText:'Torpaqlar azaddır. Növbəti ssenari hazırdır.',loseText:'Ordu məğlub oldu, amma səltənət yenidən yüksələ bilər.',continue:'Davam et',retry:'Təkrar oyna',close:'Bağla',newConfirm:'Yeni kampaniyaya başlansın? Cari oyun əvəz olunacaq.',yes:'Başla',no:'Xeyr',rules:'Oyun qaydaları',rulesText:'Öz dəstənizi seçin → yaşıl xanaya hərəkət edin → qırmızı düşmənə hücum edin. Bəzi qoşunlar hərəkətdən sonra hücum edə bilir. Qızılı nişanlar ələ keçirilən tikililərdir. Piyada qoşunlar ələ keçirir, mühəndislər təmir edir, qalalarda qoşun yığılır. Şəhərlər hər gedişdə qızıl verir və burada dayanan öz döyüşçülərinizi sağaldır. Düşmən qərargahını ələ keçirin və ya düşmənin ordusunu və qalalarını məğlub edin. Saxlamanı JSON ilə köçürün.',scenario:'Ssenari',scenarios:['Sərhəd keşikçisi','Yuxulu meşə keçidi','Kölgə qalası','Son döyüş'],missions:['Mərkəzi qülləni tutun və qarnizonu məğlub edin.','Meşə keçidini tutun və müqaviməti qırın.','Düşmən qalasını ələ keçirin və qoruyun.','Qaranlıq ordusunu məğlub edin.'],incomeSummary:'Gəlir',threat:'Təhlükə',tipTerrain:'Meşə və təpələr qoşunları qoruyur. Qalalar daha güclü müdafiə verir.',tipCapture:'Piyada dəstələri şəhər və qalaları tutmaq üçün onların üstündə gedişi bitirir.',tipArmy:'Qoşun yalnız sizə məxsus boş qalada yığıla bilər.',tipRange:'Oxçular və sehrbazlar uzaqdan vurur, mancanaqlar qalalara qarşı güclüdür.',tipEconomy:'Ələ keçirdiyiniz hər şəhər və qala növbəti gedişdə gəliri artırır.',tipWatch:'Mümkün gedişlər işarələnir; zərər proqnozu mövcud vəziyyətə əsaslanır.',tips:['Müdafiə','Ələ keçirmə','Qoşun yığma','Məsafə','İqtisadiyyat','Proqnoz'],rank:'Rütbə',ranks:['Yeni əsgər','Keşikçi','Taktik','Sərkərdə','Əfsanə'],wins:'Qələbələr',kills:'Məğlub edilənlər',wealth:'Qazanılan',progress:'İrəliləyiş',sel:'Seç',moveHint:'Yaşıl — hərəkət. Qırmızı — hücum. Qızılı — ələ keçirmə.',noActions:'Hərəkətlər bitib — gedişi bitirin.',result:'Gediş yekunu',saved:'Oyun saxlanıldı',loaded:'Saxlama yükləndi',invalid:'Yanlış saxlama',selected:'Seçildi',invalidMove:'Qanunsuz gediş',danger:'Təhlükə',easy:'Asan',normal:'Normal',hard:'Çətin',mode:'Çətinlik',chooseMode:'Döyüşü seçin',skirmish:'Sərbəst döyüş',campaign:'Kampaniya',start:'Başla',endTurnConfirm:'Bütün dəstələr gedişi tamamlasın?',yesEnd:'Bəli, bitir',noEnd:'Oyuna davam et',enemyWins:'Düşmən qalanızı tutdu',youWin:'Düşmən qalasını tutdunuz',autoturn:'Sürətli gediş',turnBanner:'Rəqibin gedişi',moneyBefore:'Əvvəlki qızıl',moneyAfter:'Sonrakı qızıl',allied:'Müttəfiq',opposing:'Düşmən',healAction:'Sağalma',foe:'Düşmən',cost:'Qiymət',formation:'Qoşunlar',clickBoard:'Seçmək və ya hərəkət etmək üçün xəritəyə klikləyin.',toggleThreat:'Təhlükəli xanalar',threatTiles:'Təhlükəli xanalar',threatCount:'Düşmən bu xanaya hücum edə bilər',counterNone:'Əks-hücum yoxdur',combatAdvice:'Döyüş proqnozu üçün düşməni seçin.'}};
const TN={ru:{grass:'Луга',forest:'Лес',hill:'Холмы',water:'Озеро',road:'Тракт',mountain:'Горы',bridge:'Мост',castle:'Замок',town:'Город',ruins:'Руины',keep:'Цитадель'},en:{grass:'Meadow',forest:'Forest',hill:'Hill',water:'Lake',road:'Road',mountain:'Mountain',bridge:'Bridge',castle:'Castle',town:'Town',ruins:'Ruins',keep:'Citadel'},az:{grass:'Çəmən',forest:'Meşə',hill:'Təpə',water:'Göl',road:'Yol',mountain:'Dağ',bridge:'Körpü',castle:'Qala',town:'Şəhər',ruins:'Xarabalıq',keep:'İstehkam'}};
const UN={ru:{soldier:'Мечник',archer:'Лучник',rider:'Всадник',spear:'Копейщик',mage:'Маг',catapult:'Катапульта',engineer:'Инженер',golem:'Голем',wisp:'Огонёк',wyvern:'Виверна',king:'Командир'},en:{soldier:'Swordsman',archer:'Archer',rider:'Rider',spear:'Spearman',mage:'Mage',catapult:'Catapult',engineer:'Engineer',golem:'Golem',wisp:'Wisp',wyvern:'Wyvern',king:'Commander'},az:{soldier:'Qılıncçı',archer:'Oxçu',rider:'Süvari',spear:'Nizəçi',mage:'Sehrbaz',catapult:'Mancanaq',engineer:'Mühəndis',golem:'Qolem',wisp:'Alov ruhu',wyvern:'Əjdaha',king:'Sərkərdə'}};
const UT={soldier:{hp:100,atk:29,def:16,mov:3,min:1,max:1,cost:190,cap:true},archer:{hp:75,atk:30,def:8,mov:2,min:2,max:3,cost:285},rider:{hp:105,atk:36,def:14,mov:5,min:1,max:1,cost:440},spear:{hp:105,atk:32,def:19,mov:3,min:1,max:1,cost:255,cap:true},mage:{hp:66,atk:43,def:7,mov:2,min:1,max:2,cost:530},catapult:{hp:82,atk:48,def:8,mov:2,min:2,max:4,cost:650,heavy:true},engineer:{hp:88,atk:18,def:13,mov:3,min:1,max:1,cost:240,cap:true,repair:true},golem:{hp:155,atk:39,def:29,mov:2,min:1,max:1,cost:760},wisp:{hp:60,atk:31,def:4,mov:5,min:1,max:2,cost:570,fly:true},wyvern:{hp:120,atk:48,def:13,mov:5,min:1,max:1,cost:950,fly:true},king:{hp:145,atk:40,def:26,mov:3,min:1,max:1,cost:0,cap:true}};
const TERR={grass:{cost:1,def:0},forest:{cost:2,def:16},hill:{cost:2,def:22},mountain:{cost:99,def:0},water:{cost:99,def:0},road:{cost:1,def:0},bridge:{cost:1,def:0}};
const BUILD={town:{income:95,def:14},castle:{income:150,def:24},keep:{income:180,def:30},ruins:{income:0,def:8}};
let lang=localStorage.getItem(STORE+'-lang')||'ru',G=null,selected=null,moves={},from=null,pending=null,lock=false,toastTimer=null,showThreat=false;if(!LANG[lang])lang='ru';
function tr(k){return LANG[lang]?.[k]??LANG.ru[k]??k}function uName(k){return UN[lang]?.[k]||k}function tName(k){return TN[lang]?.[k]||k}function comma(n){return Math.round(n).toLocaleString(lang==='ru'?'ru-RU':lang==='az'?'az-AZ':'en-US')}function inB(x,y){return x>=0&&x<W&&y>=0&&y<H}function idx(x,y){return y*W+x}function cell(x,y){return G.map[idx(x,y)]}function unitAt(x,y){return G.units.find(u=>u.x===x&&u.y===y&&u.hp>0)}function buildingAt(x,y){return G.buildings.find(b=>b.x===x&&b.y===y)}function dist(a,b){return Math.abs(a.x-b.x)+Math.abs(a.y-b.y)}function neighbors(x,y){return [[1,0],[-1,0],[0,1],[0,-1]].map(d=>[x+d[0],y+d[1]]).filter(v=>inB(...v))}function byID(id){return G.units.find(u=>u.id===id)}function aiRng(){G.seed=(Math.imul(G.seed,1664525)+1013904223)>>>0;return G.seed/4294967296}function smoothNoise(x,y,seed){return Math.sin((x+9)*11.73+(y+13)*27.8+seed*0.003)*Math.cos((x+3)*2.7+(y+2)*6.3+seed*.0002)}

// Frontier chapters use the same turn economy and save keys as the original four.
for(const [locale,labels] of Object.entries({
 ru:['Дельта фонарей','Последний перевал','Наберите 5 очков. Каждый город даёт 1 в начале вашего хода.','Защитите крепость и владейте северным замком (6,4) в конце 8-го раунда.','Разведчик','Лекарь','Болото','Разведчик пересекает болота за 1 очко вместо 3. Лекарь восстанавливает до 30 HP соседу по нажатию на раненого союзника.','Кампания завершена. Начать новый поход?'],
 en:['Lantern Delta','The Last Pass','First to 5 points. Each town scores 1 at the start of your turn.','Defend your keep and own the north castle (6,4) after round 8.','Scout','Medic','Marsh','Scouts cross marsh for 1 instead of 3. Select a medic and tap an adjacent wounded ally to restore up to 30 HP.','Campaign complete. Begin a new expedition?'],
 az:['Fənərlər deltası','Son aşırım','5 xal toplayın. Hər şəhər növbənizin əvvəlində 1 xal verir.','Qalanızı qoruyun və 8-ci raundun sonunda şimal qalasına (6,4) sahib olun.','Kəşfiyyatçı','Həkim','Bataqlıq','Kəşfiyyatçı bataqlığı 3 əvəzinə 1 xalla keçir. Həkimi seçin və yanındakı yaralı müttəfiqə toxunun (+30 HP).','Yürüş bitdi. Yeni yürüşə başlayaq?']
})){
 const [delta,pass,race,hold,scout,medic,marsh,guide,finale]=labels;
 LANG[locale].scenarios.push(delta,pass);
 LANG[locale].missions.push(race,hold);
 Object.assign(LANG[locale],{guideFrontier:guide,finale});
 Object.assign(UN[locale],{scout,medic});
 TN[locale].marsh=marsh;
}
UT.scout={hp:80,atk:24,def:9,mov:5,min:1,max:1,cost:235,cap:true};
UT.medic={hp:78,atk:16,def:9,mov:3,min:1,max:1,cost:275};
TERR.marsh={cost:3,def:6};
function frontier(){
 const delta=G.scenario===4;
 if(delta)G.points=[0,0];
 if(!delta)addUnit('wyvern',11,2,1,true);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
   let tile='grass';
   if(delta){
     if(x>=5&&x<=10)tile='marsh';
     if(x===8)tile=[2,5,9].includes(y)?'bridge':'water';
     if(x===7&&[2,5,9].includes(y))tile='road';
   }else{
     if([6,7,8].includes(x))tile=[3,7].includes(y)?'road':'mountain';
     if(x===5||x===9)tile=y===3||y===7?'hill':'forest';
     if(y===4&&(x===7||x===8))tile='hill';
     if(y>8&&x<6)tile='marsh';
   }
   G.map[idx(x,y)]=tile;
 }
 G.buildings=G.buildings.slice(0,2);
 for(const [x,y,type] of delta?[[7,2,'town'],[7,5,'town'],[9,8,'town']]:[[5,3,'castle'],[5,7,'town'],[9,7,'castle']]){
   G.buildings.push({x,y,type,owner:-1,hp:100});
   G.map[idx(x,y)]='grass';
 }
 for(const u of G.units)G.map[idx(u.x,u.y)]='grass';
 for(const side of [0,1]){
   addUnit('scout',side?11:4,side?9:2,side,true);
   addUnit('medic',side?12:3,side?6:5,side,true);
 }
}
function towns(side){return G.buildings.filter(b=>b.type==='town'&&b.owner===side).length}
function heal(u,v){
 if(!v||u.type!=='medic'||u.owner!==G.side||u.acted||G.result||
    u.owner!==v.owner||dist(u,v)!==1||v.hp>=UT[v.type].hp)return false;
 const amount=Math.min(30,UT[v.type].hp-v.hp);
 v.hp+=amount;
 u.acted=true;
 logMsg('✚ '+uName(v.type)+' +'+amount+' HP',u.owner?'ai':'econ');
 return true;
}
function newGame(scenario=0,difficulty='normal',carry=null){if(!Number.isInteger(scenario)||scenario<0||scenario>5)scenario=0;if(!['easy','normal','hard'].includes(difficulty))difficulty='normal';lock=false;showThreat=false;const seeds=[6015,9014,12035,29411,43017,52011];G={v:1,scenario,difficulty,turn:1,side:0,seed:seeds[scenario],gold:[850,790],wins:carry?.wins||0,kills:carry?.kills||0,earned:carry?.earned||0,history:[],map:[],buildings:[],units:[],nextId:1,recruitUsed:[],result:null};let salt=seeds[scenario];for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=smoothNoise(x,y,salt);let type='grass';if(v>.72)type='forest';else if(v<-.75)type='hill';else if(v>.42)type='road';else if(v<-.45)type='grass';if((x===7||x===8)&&(y<=2||y>=9)&&v>.2)type='water';if((x===7||x===8)&&y>=3&&y<=8&&v<-.25)type='mountain';G.map.push(type)}const roadY=5+scenario%3;for(let x=0;x<W;x++)G.map[idx(x,roadY)]='road';for(const x of [7,8])G.map[idx(x,roadY)]='bridge';const bds=[[2,3,'keep',0],[13,8,'keep',1],[5,5,'town',-1],[10,6,'town',-1],[7,roadY,'castle',-1],[3,9,'town',-1],[12,2,'castle',-1]];if(scenario>=2)bds.push([7,2,'ruins',-1],[9,9,'town',-1]);for(const [x,y,type,owner]of bds){G.map[idx(x,y)]='grass';G.buildings.push({x,y,type,owner,hp:type==='keep'?150:100});}for(const [type,x,y,owner]of [['king',2,3,0],['soldier',3,4,0],['archer',2,5,0],['spear',4,4,0],['king',13,8,1],['soldier',12,8,1],['archer',13,7,1],['spear',11,8,1]])addUnit(type,x,y,owner,true);if(scenario>=1){addUnit('rider',4,8,0,true);addUnit('rider',11,5,1,true);}if(scenario>=2){addUnit('mage',4,6,0,true);addUnit('mage',10,7,1,true);}if(scenario>=3){addUnit('catapult',3,6,0,true);addUnit('catapult',12,7,1,true);}if(scenario>=4)frontier();G.history=[{msg:'⚔ '+tr('scenarios')[scenario],kind:'econ'}];selected=null;moves={};from=null;save();render();}
function addUnit(type,x,y,owner,fresh=false){if(unitAt(x,y)||!inB(x,y))return null;const u={id:G.nextId++,type,x,y,owner,hp:UT[type].hp,xp:0,level:1,acted:!fresh,hasMoved:false};G.units.push(u);return u;}
function canStep(u,x,y){if(UT[u.type].fly||(u.type==='scout'&&cell(x,y)==='marsh'))return 1;const t=cell(x,y),c=TERR[t].cost;if(c>=99)return 99;let mod=(u.type==='rider'&&(t==='forest'||t==='hill'))?2:0;if(u.type==='catapult'&&t==='forest')mod=2;return c+mod;}
function getMoves(u){if(!u||u.acted||u.hasMoved)return {};const frontier=[[u.x,u.y,0]],seen={[idx(u.x,u.y)]:0};while(frontier.length){frontier.sort((a,b)=>a[2]-b[2]);const [x,y,cost]=frontier.shift();if(cost!==seen[idx(x,y)])continue;for(const [a,b]of neighbors(x,y)){const occupied=unitAt(a,b);if(occupied&&occupied.owner!==u.owner)continue;const next=cost+canStep(u,a,b);if(next<=UT[u.type].mov&&(seen[idx(a,b)]===undefined||next<seen[idx(a,b)])){seen[idx(a,b)]=next;frontier.push([a,b,next]);}}}delete seen[idx(u.x,u.y)];for(const k of Object.keys(seen)){if(unitAt((+k)%W,Math.floor((+k)/W)))delete seen[k];}return seen;}
function attackPossible(u,e){if(!u||!e||u.owner===e.owner||u.acted||u.hp<=0||e.hp<=0)return false;return dist(u,e)>=UT[u.type].min&&dist(u,e)<=UT[u.type].max&&!(UT[u.type].heavy&&u.hasMoved);}
function canCounterAttack(u,e){if(!u||!e||u.owner===e.owner||u.hp<=0||e.hp<=0)return false;const r=dist(u,e),t=UT[u.type];return r>=t.min&&r<=t.max;}
function counterDamage(u,e){return canCounterAttack(u,e)?Math.max(3,Math.floor(damageCalc(u,e)*.62)):0;}
function threatMap(side=1){const map=new Set();for(const u of G.units.filter(v=>v.owner===side)){const test={...u,acted:false,hasMoved:false};const places=[{x:u.x,y:u.y}];if(!UT[u.type].heavy){for(const k of Object.keys(getMoves(test))){places.push({x:(+k)%W,y:Math.floor((+k)/W)});}}for(const pos of places){for(let y=Math.max(0,pos.y-UT[u.type].max);y<=Math.min(H-1,pos.y+UT[u.type].max);y++)for(let x=Math.max(0,pos.x-UT[u.type].max);x<=Math.min(W-1,pos.x+UT[u.type].max);x++){const d=Math.abs(x-pos.x)+Math.abs(y-pos.y);if(d>=UT[u.type].min&&d<=UT[u.type].max)map.add(idx(x,y));}}}return map;}
function damageCalc(a,d){const tile=TERR[cell(d.x,d.y)].def||0;const b=buildingAt(d.x,d.y);let cover=tile+(b?BUILD[b.type].def:0);let typeBonus=(a.type==='spear'&&d.type==='rider'?13:0)+(a.type==='catapult'&&b?17:0)+(a.type==='mage'&&d.type==='spear'?9:0)+(a.type==='rider'&&d.type==='archer'?9:0);const eff=(UT[a.type].atk+typeBonus+Math.floor(a.level*3))*(.5+.5*a.hp/UT[a.type].hp);return Math.max(5,Math.floor(eff*(100-Math.min(65,cover))/100-UT[d.type].def*.28));}
function resolveAttack(a,d){if(G.result||!attackPossible(a,d)||!G.units.includes(a)||!G.units.includes(d)||G.side!==a.owner)return false;const dealt=damageCalc(a,d),before=d.hp;d.hp=Math.max(0,d.hp-dealt);a.acted=true;logMsg((a.owner===0?'⚔ ':'☄ ')+uName(a.type)+' → '+uName(d.type)+' −'+dealt+' HP',a.owner===1?'ai':'');if(d.hp===0){G.units=G.units.filter(u=>u.id!==d.id);if(a.owner===0)G.kills++;logMsg('✦ '+tr('defeat')+' · '+uName(d.type),a.owner===1?'ai':'');}else{const back=counterDamage(d,a);if(back>0){a.hp=Math.max(0,a.hp-back);logMsg('↩ '+tr('counter')+': −'+back+' HP',d.owner===1?'ai':'');if(a.hp===0)G.units=G.units.filter(u=>u.id!==a.id);}}if(G.units.includes(a)){a.xp+=15+(before>d.hp?5:0);if(a.xp>=a.level*45&&a.level<5){a.xp-=a.level*45;a.level++;a.hp=Math.min(UT[a.type].hp,a.hp+15);logMsg('★ '+uName(a.type)+' · Lv.'+a.level,'econ');}}checkFinish();return true;}
function moveUnit(u,x,y){if(!G||G.result||!u||u.owner!==G.side||u.acted||u.hasMoved||!Number.isInteger(x)||!Number.isInteger(y)||!inB(x,y)||!getMoves(u)[idx(x,y)])return false;u.x=x;u.y=y;u.hasMoved=true;logMsg('➜ '+uName(u.type)+' ['+(x+1)+','+(y+1)+']',u.owner===1?'ai':'');return true;}
function canSiege(u,b){return !!(G&&!G.result&&u&&b&&!(G.scenario===4&&b.type==='town')&&!(G.scenario===5&&b.x===5&&b.y===3)&&u.owner===G.side&&u.type==='catapult'&&u.owner!==b.owner&&!u.acted&&!u.hasMoved&&!unitAt(b.x,b.y)&&dist(u,b)>=UT[u.type].min&&dist(u,b)<=UT[u.type].max&&b.type!=='ruins');}
function siegeBuilding(u,b){if(!canSiege(u,b))return false;const hit=Math.max(14,Math.round(UT[u.type].atk*(.65+.35*u.hp/UT[u.type].hp)+u.level*4));b.hp=Math.max(0,b.hp-hit);u.acted=true;u.xp+=12;logMsg('✺ '+uName(u.type)+' → '+tName(b.type)+' −'+hit+' HP',u.owner===1?'ai':'');if(b.hp<=0){const was=b.type;b.originalType=was;b.type='ruins';b.owner=-1;b.hp=45;logMsg('◈ '+tName(was)+' → '+tName('ruins'),u.owner===1?'ai':'');}checkFinish();return true;}
function captureUnit(u){if(!G||G.result||!u||u.owner!==G.side||u.acted||!UT[u.type].cap||!G.units.includes(u))return false;const b=buildingAt(u.x,u.y);if(!b||b.owner===u.owner)return false;b.owner=u.owner;u.acted=true;logMsg('⚑ '+uName(u.type)+' · '+tName(b.type),u.owner===1?'ai':'econ');checkFinish();return true;}
function repairUnit(u){if(!G||G.result||!u||u.owner!==G.side||u.acted||!UT[u.type].repair||!G.units.includes(u))return false;const b=buildingAt(u.x,u.y);if(!b||b.owner!==u.owner)return false;const max=b.type==='keep'?150:100;if(b.hp>=max)return false;b.hp=Math.min(max,b.hp+35);u.acted=true;logMsg('✚ '+tr('repair')+' · +35','econ');return true;}
function recruit(type,b,side=0){if(!G||G.result||G.side!==side||!UT[type]||type==='king'||!b||b.owner!==side||!['castle','keep'].includes(b.type)||unitAt(b.x,b.y)||G.gold[side]<UT[type].cost||G.recruitUsed.includes(idx(b.x,b.y)))return false;const cost=UT[type].cost;G.gold[side]-=cost;const u=addUnit(type,b.x,b.y,side);if(!u){G.gold[side]+=cost;return false}G.recruitUsed.push(idx(b.x,b.y));logMsg('✚ '+uName(type)+' · −'+cost+' '+tr('gold'),side===1?'ai':'econ');return true;}
function income(side){return G.buildings.filter(b=>b.owner===side).reduce((s,b)=>s+BUILD[b.type].income,0)}function startSide(side){if(G.result||![0,1].includes(side)||G.side===side)return false;G.side=side;G.recruitUsed=[];const gain=income(side);G.gold[side]+=gain;if(side===0){G.earned+=gain;G.turn++;}for(const u of G.units.filter(u=>u.owner===side)){u.acted=false;u.hasMoved=false;const b=buildingAt(u.x,u.y);if(b&&b.owner===side)u.hp=Math.min(UT[u.type].hp,u.hp+Math.min(25,10+Math.floor((BUILD[b.type].def||0)/2)));}logMsg('◈ '+tr('incomeSummary')+' +'+gain+' · '+(side===0?tr('yourUnits'):tr('enemyUnits')),side===1?'ai':'econ');if(G.scenario===4)G.points[side]+=towns(side);
if(G.scenario>=4)checkFinish();return true;}
function endTurn(){if(!G||lock)return;if(G.result)return endModal(G.result);let remain=G.units.some(u=>u.owner===0&&!u.acted);if(remain){modal(tr('endTurn'),tr('endTurnConfirm'),[[tr('yesEnd'),()=>{closeModal();performTurn()}],[tr('noEnd'),closeModal]]);}else performTurn();}
function performTurn(){if(lock)return;lock=true;selected=null;moves={};startSide(1);render();const stateAtTurn=G;setTimeout(()=>{if(!G||G!==stateAtTurn||G.result){lock=false;return}aiTurn();if(!G.result)startSide(0);lock=false;save();render();},120);}
// Reverse movement costs to the objective. Mountains split the two passes.
// Occupancy is resolved by getMoves on the current turn, not treated as permanent.
function frontierDistance(unit,goal){
 const costs=Array(W*H).fill(Infinity), queue=[goal];
 costs[idx(goal.x,goal.y)]=0;
 for(let i=0;i<queue.length;i++){
  const p=queue[i],step=canStep(unit,p.x,p.y);
  if(step>=99)continue;
  const cost=costs[idx(p.x,p.y)]+step;
  for(const [x,y] of neighbors(p.x,p.y)){
   const k=idx(x,y);
   if(cost<costs[k]){costs[k]=cost;queue.push({x,y})}
  }
 }
 return p=>costs[idx(p.x,p.y)];
}
function frontierOrders(side){
 const delta=G.scenario===4;
 const targets=G.buildings.filter(b=>delta?b.type==='town':b.x===5&&b.y===3);
 const critical=p=>targets.some(b=>!dist(p,b));
 const focus=delta?targets.find(b=>b.y===5):targets[0];
 if(!focus)return;
 const enemy=()=>G.units.filter(v=>v.owner!==side);
 const own=()=>G.units.filter(v=>v.owner===side);
 const danger=threatMap(1-side);
 const cache=new Map();
 const route=(u,b)=>{
  const key=u.type+':'+idx(b.x,b.y);
  if(!cache.has(key))cache.set(key,frontierDistance(u,b));
  return cache.get(key);
 };
 // Let artillery and ranged units clear occupied sites before capturers arrive.
 const priority=u=>u.type==='medic'?4:UT[u.type].max>1?0:UT[u.type].cap?2:1;
 const army=own().sort((a,b)=>priority(a)-priority(b));
 for(const u of army){
  if(G.result)break;
  if(u.acted||!byID(u.id))continue;
  const stats=UT[u.type],foes=enemy(),friends=own();
  const sites=G.buildings.filter(b=>b.owner!==side&&b.type!=='ruins');
  const home=G.buildings.find(b=>b.owner===side&&b.type==='keep');
  const invaders=foes.filter(v=>home&&UT[v.type].cap&&dist(v,home)<=UT[v.type].mov+1);
  const guard=invaders.length&&dist(u,home)<=4&&!critical(u);
  const goal=guard?home:focus;
  const path=route(u,goal);
  const options=[u,...Object.keys(getMoves(u)).map(k=>({...u,x:k%W,y:Math.floor(k/W),hasMoved:true}))];
  let best=null;
  for(const p of options){
   const b=buildingAt(p.x,p.y),gap=path(p);
   const cover=TERR[cell(p.x,p.y)].def+(b?BUILD[b.type].def:0);
   let score=-Math.min(gap,60)*11+cover*.32;
   if(critical(p)&&b.owner===side)score+=b===focus?58:8;
   if(guard&&gap===0)score+=60;
   if(!stats.cap&&critical(p)&&b.owner!==side)score-=180;
   if(stats.cap)for(const site of sites.filter(critical)){
    score=Math.max(score,-route(u,site)(p)*11+(site===focus?0:-26));
   }
   if(danger.has(idx(p.x,p.y))){
    const exposed=foes.filter(v=>dist(p,v)>=UT[v.type].min&&dist(p,v)<=UT[v.type].max);
    score-=p.hp<45?15:3;
    if(exposed.reduce((s,v)=>s+damageCalc(v,p),0)>=p.hp)score-=45;
   }
   if(stats.max>1&&foes.some(v=>dist(p,v)<stats.min))score-=22;
   let action=null,bonus=0;
   if(stats.cap&&b&&sites.includes(b)){
    bonus=b.type==='keep'?2000:critical(p)?420:48;
    action=()=>captureUnit(u);
   }else{
    for(const v of foes)if(attackPossible(p,v)){
     const hit=damageCalc(p,v),kill=hit>=v.hp,back=kill?0:counterDamage(v,p);
     const value=Math.min(hit,v.hp)*1.45-back*.85+(kill?65:0)+(critical(v)?78:0)
       +(invaders.includes(v)?65:0)+(v.type==='medic'?12:0)-(back>=p.hp?80:0);
     if(value>bonus){bonus=value;action=()=>resolveAttack(u,v)}
    }
    if(u.type==='medic')for(const v of friends){
     if(v===u||dist(p,v)!==1||v.hp>=UT[v.type].hp)continue;
     const value=3*Math.min(30,UT[v.type].hp-v.hp)+(critical(v)?80:0);
     if(value>bonus){bonus=value;action=()=>heal(u,v)}
    }
   }
   score+=bonus;
   if(!best||score>best.score)best={p,score,action};
  }
  if(best.p!==u)moveUnit(u,best.p.x,best.p.y);
  if(best.action)best.action();
  else{
   const siege=sites.find(b=>canSiege(u,b));
   if(siege)siegeBuilding(u,siege);else u.acted=true;
  }
 }
}
function aiTurn(side=1){if(!G||G.result||G.side!==side)return false;const rival=1-side;
if(G.scenario>=4)frontierOrders(side);else {
const worth={medic:15,scout:13,king:22,mage:15,catapult:17,wyvern:21,archer:13,rider:13,spear:11,engineer:9,golem:15,soldier:10,wisp:12};
const attackScore=(u,v)=>{const dealt=damageCalc(u,v),back=dealt>=v.hp?0:counterDamage(v,u);return dealt*3-back*1.7+(dealt>=v.hp?110+worth[v.type]:0)+(v.type==='king'?38:0)+(u.hp<=back? -90:0);};
const bestAttack=u=>G.units.filter(v=>v.owner===rival&&attackPossible(u,v)).sort((a,b)=>attackScore(u,b)-attackScore(u,a))[0];
const siteAt=u=>{const b=buildingAt(u.x,u.y);return b&&b.owner!==side&&UT[u.type].cap?b:null;};
for(const source of [...G.units.filter(u=>u.owner===side)]){const u=byID(source.id);if(!u||u.acted||G.result)continue;
if(siteAt(u)){captureUnit(u);continue;}
if(u.type==='medic'&&heal(u,G.units.filter(v=>v.owner===side&&dist(u,v)===1&&v.hp<UT[v.type].hp).sort((a,b)=>a.hp-b.hp)[0]))continue;
let target=bestAttack(u);if(target){resolveAttack(u,target);continue;}
const sites=G.buildings.filter(b=>b.owner!==side&&b.type!=='ruins');const foes=G.units.filter(v=>v.owner===rival);const objectives=[...sites.filter(b=>UT[u.type].cap).map(b=>({x:b.x,y:b.y,value:G.scenario===5&&b.x===5&&b.y===3?33:G.scenario===4&&b.type==='town'?32:G.scenario===5&&side===1&&b.type==='keep'?36:b.type==='keep'?21:b.type==='castle'?15:11,kind:'site'})),...foes.map(v=>({x:v.x,y:v.y,value:v.type==='king'?16:9,kind:'unit'}))];
const positions=Object.keys(getMoves(u)).map(k=>({x:(+k)%W,y:Math.floor((+k)/W),cost:getMoves(u)[k]}));
const score=p=>{let s=-Infinity;for(const o of objectives){const d=dist(p,o);const desired=o.kind==='unit'?(UT[u.type].max>1?Math.max(UT[u.type].min,Math.min(3,UT[u.type].max)):1):0;s=Math.max(s,o.value*3-Math.abs(d-desired)*10);}if(!objectives.length)s=0;const terrain=TERR[cell(p.x,p.y)].def+(buildingAt(p.x,p.y)?.owner===side?BUILD[buildingAt(p.x,p.y).type].def:0);const unsafe=foes.filter(v=>{const d=dist(p,v);return d>=UT[v.type].min&&d<=UT[v.type].max;}).length;const onSite=sites.some(b=>b.x===p.x&&b.y===p.y&&UT[u.type].cap);s+=terrain*.23+(onSite?65:0)-unsafe*(u.hp<50?19:5);if(u.type==='catapult'&&foes.some(v=>dist(p,v)<2))s-=12;return s;};
if(positions.length){positions.sort((a,b)=>score(b)-score(a)||a.cost-b.cost);const candidate=positions[0];if(score(candidate)>score(u)+.1)moveUnit(u,candidate.x,candidate.y);}
if(siteAt(u)){captureUnit(u);continue;}
if(u.type==='medic'&&heal(u,G.units.filter(v=>v.owner===side&&dist(u,v)===1&&v.hp<UT[v.type].hp).sort((a,b)=>a.hp-b.hp)[0]))continue;
target=bestAttack(u);if(target){resolveAttack(u,target);continue;}
const siege=G.buildings.filter(b=>canSiege(u,b)).sort((a,b)=>(BUILD[b.type].income-BUILD[a.type].income))[0];if(siege){siegeBuilding(u,siege);continue;}
u.acted=true;
}
}
const castles=G.buildings.filter(b=>b.owner===side&&['castle','keep'].includes(b.type));for(const b of castles){if(G.result||G.units.filter(u=>u.owner===side).length>=14)break;const army=G.units.filter(u=>u.owner===side);const capturers=army.filter(u=>UT[u.type].cap).length;const pool=G.difficulty==='easy'?['soldier','archer','spear']:['soldier','spear','archer','rider','mage','catapult','engineer','golem','wisp','wyvern'];const candidates=pool.filter(t=>G.gold[side]>=UT[t].cost);if(!candidates.length)continue;const desired=G.difficulty==='hard'?Math.min(3,Math.floor(G.turn/3)):2;let pick=(capturers<desired&&candidates.includes('soldier'))?'soldier':null;if(!pick){const scoreType=t=>{let q={soldier:12,spear:11,archer:13,rider:14,mage:13,catapult:11,engineer:7,golem:10,wisp:8,wyvern:10}[t];if(t==='archer'&&!army.some(v=>v.type==='archer'))q+=5;if(t==='rider'&&G.turn<=4)q+=4;if(t==='catapult'&&G.turn<4)q-=6;if(t==='catapult'&&G.turn>=7&&!army.some(v=>v.type==='catapult'))q+=16;if(t==='mage'&&G.turn>=5&&!army.some(v=>v.type==='mage'))q+=7;if(t==='archer'&&army.filter(v=>v.type==='archer').length>=3)q-=13;if(t==='soldier'&&army.filter(v=>v.type==='soldier').length>=4)q-=6;if(t==='engineer'&&!G.buildings.some(v=>v.owner===side&&v.hp<100))q-=5;return q+((G.difficulty==='easy')?aiRng()*12:(G.difficulty==='normal')?aiRng()*5:0)-UT[t].cost*.004;};candidates.sort((a,b)=>scoreType(b)-scoreType(a));pick=candidates[0];}recruit(pick,b,side);}return true;}
function checkFinish(){if(G.result)return;const a=G.units.filter(u=>u.owner===0),e=G.units.filter(u=>u.owner===1);const ownKeeps=G.buildings.filter(b=>b.type==='keep'&&b.owner===0),enemyKeeps=G.buildings.filter(b=>b.type==='keep'&&b.owner===1);let result=null;if(!enemyKeeps.length||(!e.length&&!G.buildings.some(b=>b.owner===1&&['keep','castle'].includes(b.type))))result='win';else if(!ownKeeps.length||(!a.length&&!G.buildings.some(b=>b.owner===0&&['keep','castle'].includes(b.type))))result='lose';if(!result&&G.scenario===4)result=G.points[0]>=5?'win':G.points[1]>=5?'lose':null;
if(!result&&G.scenario===5&&G.turn>8)result=buildingAt(5,3)?.owner===0?'win':'lose';
if(result){G.result=result;G.side=0;lock=false;if(result==='win'){G.wins++;}save();const gameAtFinish=G;setTimeout(()=>{if(G!==gameAtFinish)return;render();endModal(result)},50);}}
function endModal(result){modal(result==='win'?tr('victory'):tr('lost'),result==='win'?tr(G.scenario===5?'finale':'victoryText'):tr('loseText'),[[result==='win'?tr('continue'):tr('retry'),()=>{closeModal();const next=result==='win'?(G.scenario+1)%6:G.scenario;const career={wins:G.wins,kills:G.kills,earned:G.earned};newGame(next,G.difficulty,result==='win'&&next?career:null);save();}],[tr('close'),closeModal]]);}
function save(){if(!G)return;try{localStorage.setItem(STORE,JSON.stringify(G));}catch{}}
function validateGame(v){if(!v||v.v!==1||!Number.isInteger(v.scenario)||v.scenario<0||v.scenario>5||!['easy','normal','hard'].includes(v.difficulty)||!Array.isArray(v.map)||v.map.length!==W*H||!Array.isArray(v.units)||!Array.isArray(v.buildings)||!Array.isArray(v.gold)||v.gold.length!==2)return false;if(v.scenario===4&&(!Array.isArray(v.points)||v.points.length!==2||v.points.some(n=>!Number.isInteger(n)||n<0||n>7)))return false;
if(v.map.some(t=>!TERR[t])||v.units.length>500||v.buildings.length>100)return false;const ids=new Set(),slots=new Set();for(const u of v.units){if(!u||!UT[u.type]||![0,1].includes(u.owner)||!Number.isInteger(u.x)||!Number.isInteger(u.y)||!inB(u.x,u.y)||!Number.isFinite(u.hp)||u.hp<=0||u.hp>UT[u.type].hp||!Number.isInteger(u.id)||u.id<1||ids.has(u.id)||!Number.isInteger(u.level)||u.level<1||u.level>5||!Number.isFinite(u.xp)||u.xp<0||typeof u.acted!=='boolean'||typeof u.hasMoved!=='boolean')return false;ids.add(u.id);if(slots.has(idx(u.x,u.y)))return false;slots.add(idx(u.x,u.y));}const buildings=new Set();for(const b of v.buildings){if(!b||!BUILD[b.type]||![-1,0,1].includes(b.owner)||!Number.isInteger(b.x)||!Number.isInteger(b.y)||!inB(b.x,b.y)||!Number.isFinite(b.hp)||b.hp<0||b.hp>(b.type==='keep'?150:100)||buildings.has(idx(b.x,b.y)))return false;buildings.add(idx(b.x,b.y));}if(v.gold.some(n=>!Number.isFinite(n)||n<0||n>1e10)||!Number.isInteger(v.turn)||v.turn<1||!Number.isInteger(v.nextId)||v.nextId<=Math.max(0,...ids)||!Number.isInteger(v.seed)||!Number.isInteger(v.side)||![0,1].includes(v.side)||!Array.isArray(v.history)||v.history.length>3000||v.history.some(e=>!e||typeof e.msg!=='string'||e.msg.length>2000)||!Array.isArray(v.recruitUsed)||new Set(v.recruitUsed).size!==v.recruitUsed.length||v.recruitUsed.some(i=>!Number.isInteger(i)||i<0||i>=W*H)||![null,'win','lose'].includes(v.result))return false;return true;}
// A completed save must keep campaign navigation available after reopening.
function restoreGame(state){
  G=state;
  selected=null;
  moves={};
  lock=false;
  closeModal();
  if(G.result){
    G.side=0;
    endModal(G.result);
  }else if(G.side===1){
    // AI income was already credited before this snapshot.
    aiTurn();
    if(!G.result)startSide(0);
    save();
  }
  render();
}
function load(){try{const o=JSON.parse(localStorage.getItem(STORE)||'null');if(validateGame(o)){restoreGame(o);return true;}}catch{}return false;}
function exportSave(){if(!G)return;const blob=new Blob([JSON.stringify(G,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='KingdomsOfEmber_save.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);}
function importSave(f){if(!f||f.size>2e6){say(tr('invalid'));return}f.text().then(text=>{try{let v=JSON.parse(text);if(!validateGame(v))throw Error('invalid');restoreGame(v);save();say(tr('loaded'));}catch{say(tr('invalid'));}});}
// Keep the original save bytes for each message. Match only complete game
// templates, including their source-language labels, on every redraw.
const journalPatterns = [];
for (const locale of ['ru','en','az']) {
  const words=LANG[locale];
  const tables={
    unit:UN[locale], site:TN[locale], chapter:words.scenarios,
    army:{blue:words.yourUnits,red:words.enemyUnits}
  };
  const escape=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  for(const pattern of [
    '⚔ {chapter}', '✚ {unit} +{n} HP',
    '⚔ {unit} → {unit} −{n} HP', '☄ {unit} → {unit} −{n} HP',
    '✦ {defeat} · {unit}', '↩ {counter}: −{n} HP',
    '★ {unit} · Lv.{n}', '➜ {unit} [{n},{n}]',
    '✺ {unit} → {site} −{n} HP', '◈ {site} → {ruins}',
    '⚑ {unit} · {site}', '✚ {repair} · +35',
    '✚ {unit} · −{n} {gold}', '◈ {incomeSummary} +{n} · {army}'
  ]){
    const parts=pattern.split(/\{(\w+)\}/);
    const source=parts.map((key,i)=>{
      if(i%2===0)return escape(key);
      if(key==='n')return '([0-9]+)';
      if(tables[key])return '('+Object.values(tables[key]).map(escape).join('|')+')';
      return '('+escape(key==='ruins'?TN[locale].ruins:words[key])+')';
    }).join('');
    journalPatterns.push({parts,tables,re:new RegExp('^'+source+'$')});
  }
}
function journalText(msg){
  for(const {re,parts,tables} of journalPatterns){
    const m=re.exec(msg);
    if(!m)continue;
    return parts.map((key,i)=>{
      if(i%2===0)return key;
      const value=m[(i+1)/2];
      if(key==='n')return value;
      if(!tables[key])return key==='ruins'?tName('ruins'):tr(key);
      const id=Object.keys(tables[key]).find(k=>tables[key][k]===value);
      if(key==='chapter')return tr('scenarios')[id];
      if(key==='army')return tr(id==='blue'?'yourUnits':'enemyUnits');
      return key==='unit'?uName(id):tName(id);
    }).join('');
  }
  return ({ru:'Оригинал',en:'Original',az:'Orijinal'})[lang]+' · '+msg;
}
function logMsg(msg,kind=''){if(!G)return;G.history.unshift({msg,kind});G.history=G.history.slice(0,120);}
function modal(title,message,actions){$('modalTitle').textContent=title;$('modalText').textContent=message;$('modalActions').replaceChildren();for(const [label,fn]of actions){const b=document.createElement('button');b.textContent=label;b.className='primary';b.onclick=fn;$('modalActions').appendChild(b);}$('overlay').classList.remove('hidden');}
function closeModal(){$('overlay').classList.add('hidden');}function say(msg){const e=$('toast');e.textContent=msg;e.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>e.classList.remove('show'),2000);}
function selectAt(x,y){if(lock||G.result)return;const u=unitAt(x,y),b=buildingAt(x,y);if(selected?.type==='unit'){let me=byID(selected.id);if(me&&me.owner===0&&!me.acted){if(heal(me,u)){selected=null;moves={};save();render();return;}if(u&&u.owner===1&&attackPossible(me,u)){resolveAttack(me,u);selected=null;moves={};save();render();return;}if(!u&&b&&canSiege(me,b)){siegeBuilding(me,b);selected=null;moves={};save();render();return;}if(!u&&moves[idx(x,y)]!==undefined){moveUnit(me,x,y);selected={type:'unit',id:me.id};moves={};const nb=buildingAt(x,y);if(nb&&nb.owner!==0&&UT[me.type].cap){captureUnit(me);selected=null;}save();render();return;}}}if(u){selected={type:'unit',id:u.id};moves=u.owner===0?getMoves(u):{};}else if(b){selected={type:'building',x,y};moves={};}else {selected={type:'tile',x,y};moves={};}render();}
function action(kind){if(!selected||selected.type!=='unit')return;let u=byID(selected.id);if(!u||u.owner!==0||u.acted)return;let success=false;if(kind==='capture')success=captureUnit(u);if(kind==='repair')success=repairUnit(u);if(kind==='wait'){u.acted=true;success=true;}if(success){selected=null;moves={};save();render();}}
function status(){if(G.result)return G.result==='win'?tr('victory'):tr('lost');if(lock)return tr('enemyTurn');if(selected?.type==='unit'){let u=byID(selected.id);if(!u)return tr('selectUnit');return uName(u.type)+' · '+(u.acted?tr('done'):tr('moveHint'));}return tr('selectUnit');}
function sanitizeText(text){return String(text).replace(/[<>&"']/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[c]));}
function infoLine(label,value){return `<div class="kv"><span>${sanitizeText(label)}</span><b>${sanitizeText(value)}</b></div>`;}
function viewUnit(u){let d=UT[u.type];let html=`<div class="rank"><span class="star">${UNIT_GLYPH[u.type]}</span><div><strong>${uName(u.type)} · Lv.${u.level}</strong><small>${u.owner===0?tr('allied'):tr('opposing')} · ${u.acted?tr('done'):tr('ready')}</small></div></div><div class="bar"><i style="width:${Math.floor(u.hp/d.hp*100)}%"></i></div>`;html+=infoLine(tr('hp'),u.hp+' / '+d.hp)+infoLine(tr('power'),d.atk)+infoLine(tr('defense'),d.def)+infoLine(tr('move'),d.mov)+infoLine(tr('range'),d.min+'–'+d.max)+infoLine(tr('xp'),u.xp)+' '+infoLine(tr('terrain'),tName(cell(u.x,u.y))+' · +'+((TERR[cell(u.x,u.y)].def||0)+(buildingAt(u.x,u.y)?BUILD[buildingAt(u.x,u.y).type].def:0))+'%');if(u.owner===0&&!u.acted&&!lock){let b=buildingAt(u.x,u.y);html+='<div class="actions">';if(b&&b.owner!==0&&d.cap)html+=`<button class="primary" onclick="action('capture')">⚑ ${tr('capture')}</button>`;if(b&&b.owner===0&&d.repair&&b.hp<(b.type==='keep'?150:100))html+=`<button onclick="action('repair')">✚ ${tr('repair')}</button>`;html+=`<button class="ghost" onclick="action('wait')">${tr('wait')}</button></div>`;}if(u.owner===1&&selected?.type==='unit'&&!lock){}if(u.owner===0&&!u.acted){const zones=threatMap(1);const enemies=zones.has(idx(u.x,u.y))?G.units.filter(e=>e.owner===1).length:0;if(enemies)html+=`<div class="notice danger">${tr('danger')}: ${enemies} × ${tr('enemyUnits').toLowerCase()}</div>`;}return html;}
function viewBuilding(b){return `<div class="rank"><span class="star">♜</span><div><strong>${tName(b.type)}</strong><small>${b.owner===-1?'—':b.owner===0?tr('allied'):tr('opposing')}</small></div></div>`+infoLine(tr('income'),BUILD[b.type].income+' '+tr('gold'))+infoLine(tr('defBonus'),BUILD[b.type].def+'%')+infoLine(tr('hp'),b.hp+'/'+(b.type==='keep'?150:100))+`<div class="small">${b.owner===0?tr('tipEconomy'):tr('tipCapture')}</div>`;}
function render(){scaleLabel();if(!G)return;document.documentElement.lang=lang;document.querySelectorAll('[data-i]').forEach(n=>{n.textContent=tr(n.dataset.i)});$('lang').value=lang;$('btnThreat').classList.toggle('selected',showThreat);$('btnThreat').setAttribute('aria-pressed',String(showThreat));$('turnBadge').textContent=tr('turn')+' '+G.turn;$('goldBadge').textContent='◆ '+comma(G.gold[0]);$('blueBadge').textContent='⚑ '+G.units.filter(u=>u.owner===0).length;$('redBadge').textContent='☠ '+G.units.filter(u=>u.owner===1).length;$('endTurn').disabled=lock;if(G.result)$('endTurn').textContent=G.result==='win'?tr('continue'):tr('retry');$('mapTitle').textContent=tr('scenarios')[G.scenario];$('mapSub').textContent=tr('missions')[G.scenario]+(G.scenario===4?'  ⚑ '+G.points[0]+' / 5 · '+G.points[1]+' / 5':G.scenario===5?'  '+Math.min(8,G.turn-1)+' / 8 · '+(buildingAt(5,3)?.owner===0?'⚑ ✓':'⚑ —'):'');$('modeTag').textContent=tr('campaign')+' '+(G.scenario+1)+'/6';$('statusLine').textContent=status();renderCanvas();const box=$('selection');if(selected?.type==='unit'){const u=byID(selected.id);box.innerHTML=u?viewUnit(u):`<div class="small">${tr('selectUnit')}</div>`;}else if(selected?.type==='building'){let b=buildingAt(selected.x,selected.y);box.innerHTML=b?viewBuilding(b):`<div class="small">${tr('selectCell')}</div>`;}else if(selected?.type==='tile'){box.innerHTML=infoLine(tr('terrain'),tName(cell(selected.x,selected.y)))+infoLine(tr('defBonus'),TERR[cell(selected.x,selected.y)].def+'%');}else box.innerHTML=`<div class="small">${tr('clickBoard')}</div>`;const ownCastle=selected?.type==='building'?buildingAt(selected.x,selected.y):selected?.type==='unit'?(()=>{let u=byID(selected.id);return u&&buildingAt(u.x,u.y)})():null;let rc=$('recruit');const ok=ownCastle&&ownCastle.owner===0&&['castle','keep'].includes(ownCastle.type)&&!unitAt(ownCastle.x,ownCastle.y)&&!G.recruitUsed.includes(idx(ownCastle.x,ownCastle.y))&&!lock&&!G.result;const names=Object.keys(UT).filter(k=>k!=='king'&&(G.scenario>=4||!['medic','scout'].includes(k)));rc.innerHTML=names.map(k=>{let d=UT[k],disabled=!ok||G.gold[0]<d.cost;return `<div class="unitcard"><strong><span class="unitbadge">${UNIT_GLYPH[k]}</span> ${uName(k)}</strong><p>${tr('hp')}: ${d.hp} · ${tr('power')}: ${d.atk}<br>${tr('move')}: ${d.mov} · ${tr('range')}: ${d.min}–${d.max}</p><span class="cost">◆ ${d.cost}</span><button ${disabled?'disabled':''} onclick="buyUnit('${k}')">${tr('buy')}</button></div>`}).join('');$('recruitTitle').textContent=ok?tr('ready'):tr('noCastle');const income0=income(0),income1=income(1);$('hq').innerHTML=infoLine(tr('incomeSummary'),'+'+income0+' / '+tr('turn'))+infoLine(tr('threat'),income1+' / '+tr('turn'))+infoLine(tr('wins'),G.wins)+infoLine(tr('kills'),G.kills)+infoLine(tr('wealth'),comma(G.earned))+infoLine(tr('rank'),tr('ranks')[Math.min(4,Math.floor((G.kills+G.wins*4)/3))]);$('objectiveArea').innerHTML=`<div class="obj"><b>${tr('scenarios')[G.scenario]}</b><span>${tr('missions')[G.scenario]} ${G.scenario>=4?tr('guideFrontier'):''}</span></div><div class="obj"><b>${tr('progress')} · ${G.buildings.filter(b=>b.owner===0).length} / ${G.buildings.length}</b><span>${tr('incomeSummary')}: +${income0} · ${tr('gold')}: ${comma(G.gold[0])}</span></div><div class="sidebody"><div class="info">${tr('tipCapture')}</div></div>`;$('log').innerHTML=G.history.slice(0,50).map(o=>`<p class="${o.kind==='ai'?'ai':o.kind==='econ'?'econ':''}">${sanitizeText(journalText(o.msg))}</p>`).join('');let tipIds=['tipTerrain','tipCapture','tipArmy','tipRange','tipEconomy','tipWatch'];$('tips').innerHTML=tr('tips').map((s,i)=>`<div><strong>${sanitizeText(s)}</strong><span>${sanitizeText(tr(tipIds[i]))}</span></div>`).join('');}
function buyUnit(k){const b=selected?.type==='building'?buildingAt(selected.x,selected.y):selected?.type==='unit'?(()=>{const u=byID(selected.id);return u&&buildingAt(u.x,u.y)})():null;if(recruit(k,b,0)){selected={type:'unit',id:unitAt(b.x,b.y).id};save();render();}else say(tr('noCastle'));}
const UNIT_GLYPH={medic:'✚',scout:'➤',soldier:'⚔',archer:'➶',rider:'♞',spear:'⚒',mage:'✧',catapult:'✺',engineer:'⚙',golem:'◆',wisp:'✶',wyvern:'♢',king:'♛'};
const cv=$('board'),ctx=cv.getContext('2d');let t=0;
function pathPoly(points,fill,stroke=null,width=1){ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.stroke();}}
function rect(x,y,w,h,fill,stroke=null){ctx.fillStyle=fill;ctx.fillRect(x,y,w,h);if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=1;ctx.strokeRect(x+.5,y+.5,w-1,h-1)}}
function line(x,y,x2,y2,stroke,width=1){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x2,y2);ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.stroke();}
function rnd(x,y,n){let v=Math.sin(x*127.13+y*23.73+n*59.12)*43758.5453;return v-Math.floor(v)}
function terrainTile(x,y,z){const px=x*S,py=y*S;let cols={marsh:['#245d60','#529b87'],grass:['#668f60','#81a06b'],forest:['#43684c','#557a53'],hill:['#837c65','#a59a77'],water:['#366f80','#357e8d'],mountain:['#74766e','#9a9a86'],road:['#a99a73','#b8aa82'],bridge:['#92764f','#b39a6c']}[z];let g=ctx.createLinearGradient(px,py,px+S,py+S);g.addColorStop(0,cols[0]);g.addColorStop(1,cols[1]);rect(px,py,S,S,g);const rand=(n)=>rnd(x,y,n);for(let i=0;i<13;i++){let cx=px+rand(i+1)*S,cy=py+rand(i+33)*S,rad=1+rand(i+74)*3;ctx.fillStyle=(i%2===0?'#c4ca9a22':'#162b2b22');ctx.beginPath();ctx.ellipse(cx,cy,rad,rad/2,0,0,Math.PI*2);ctx.fill();}
if(z==='grass'||z==='road'){for(let j=0;j<7;j++){let xx=px+rand(j+66)*60+2,yy=py+rand(j+112)*60+2;line(xx,yy,xx-1,yy-4,'#d7c58666');line(xx,yy,xx+2,yy-3,'#345b3477');}if(z==='road'){line(px+1,py+30,px+62,py+30,'#c9b58a88',8);line(px+1,py+46,px+62,py+46,'#70644855',5)}}
if(z==='forest'){for(let j=0;j<5;j++){let xx=px+11+rand(j+12)*43,yy=py+12+rand(j+32)*42;rect(xx-2,yy+5,4,11,'#59442e');pathPoly([[xx-13,yy+6],[xx,yy-15],[xx+13,yy+6]],j%2?'#254d39':'#2f5d3e','#244f36',2);pathPoly([[xx-11,yy+1],[xx,yy-19],[xx+11,yy+1]],j%2?'#3b6a48':'#477951');}}
if(z==='hill'||z==='mountain'){let n=z==='hill'?2:3;for(let j=0;j<n;j++){let xx=px+14+j*18,yy=py+44-(j%2)*8;pathPoly([[xx-19,yy+9],[xx+3,yy-28],[xx+25,yy+9]],z==='hill'?'#7a7967':'#666b68','#555a54',2);pathPoly([[xx+3,yy-28],[xx-6,yy-13],[xx+11,yy-12]],z==='hill'?'#b5a88a':'#d6d7c2');}}
if(z==='water'||z==='bridge'){for(let j=0;j<4;j++){const yy=py+9+j*14;line(px+8,yy,px+25,yy-2,'#9fd9d177',2);line(px+36,yy+4,px+51,yy+2,'#b4d1db66',2);}if(z==='bridge'){rect(px+3,py+22,58,24,'#8e7856','#564937');for(let j=0;j<6;j++)line(px+5+j*10,py+23,px+5+j*10,py+45,'#4d3e2d',1);}}
ctx.strokeStyle='#10242138';ctx.lineWidth=1;ctx.strokeRect(px+.5,py+.5,63,63);}
function drawBuilding(b){let x=b.x*S,y=b.y*S;let bg={0:'#6fd1ee',1:'#f08e7b','-1':'#e7cf9d'}[b.owner];ctx.save();ctx.shadowColor='#0008';ctx.shadowBlur=6;ctx.shadowOffsetY=3;if(b.type==='town'){rect(x+13,y+32,37,22,'#d0b18b','#604e40');pathPoly([[x+9,y+33],[x+32,y+14],[x+54,y+33]],'#7c4c3e','#5d3d36',2);rect(x+27,y+37,9,17,'#4c5150');rect(x+16,y+38,7,7,'#f4df96');rect(x+40,y+38,7,7,'#f4df96')}else if(b.type==='ruins'){rect(x+12,y+38,41,14,'#9d9687');for(let i=0;i<3;i++)rect(x+15+i*13,y+17+(i%2)*8,8,29,'#8c8d7d');}else{rect(x+10,y+28,44,29,'#a8a395','#4b4e49');rect(x+17,y+40,31,17,'#bbb4a0');pathPoly([[x+9,y+28],[x+32,y+8],[x+55,y+28]],b.type==='keep'?'#685a5e':'#675349','#4e3a3c',2);rect(x+25,y+39,12,18,'#5e5344');for(let j=0;j<4;j++)rect(x+9+j*12,y+23,8,8,'#a9aa96');}ctx.shadowBlur=0;rect(x+5,y+4,12,13,bg,'#2a3030');ctx.restore();}
const frame=$('mapFrame');
function scaleLabel(){
 const fit=frame.classList.contains('fit')||(!frame.classList.contains('zoom')&&innerWidth>780);
 $('scale').textContent=fit?'＋':({ru:'Обзор',en:'Fit',az:'Baxış'})[lang];
 $('scale').ariaLabel=fit?'Zoom +':$('scale').textContent;
 $('menu').querySelector('summary').ariaLabel=tr('guide')+' / '+tr('export');
}
$('scale').onclick=()=>{
 const fit=$('scale').textContent!=='＋';
 frame.classList.toggle('fit',fit);
 frame.classList.toggle('zoom',!fit);
 scaleLabel();
};
window.addEventListener('resize',scaleLabel);
document.addEventListener('click',e=>{if(!e.target.closest('summary'))$('menu').open=false});
function drawUnit(u){
 const ink='#10202e',light='#fff5cc',gold='#ffbf44',team=u.owner?'#ff5440':'#1caaff',shade=u.owner?'#861b36':'#153d89';
 ctx.save();ctx.translate(u.x*S,u.y*S);
 ctx.lineJoin='round';
 const paint=(d,c=light,w=2.6)=>{
   const path=new Path2D(d);ctx.fillStyle=c;ctx.fill(path);
   if(w){ctx.lineWidth=w;ctx.strokeStyle=ink;ctx.stroke(path)}
 };
 paint('M6 16L32 5 58 16 55 46 32 59 9 46Z',shade,4);
 paint('M8 16L32 7 56 16 53 40 32 52 11 40Z',team,0);
 const marks={
 rider:'M15 48L27 33 19 37 13 31 25 17 23 8 36 15Q52 19 49 48Z M26 24l4 -1 -2 3Z',
 catapult:'M12 42L26 22 38 42H46V47H12Z M15 10H32L27 19 49 38 44 42 20 21Z M13 46a6 6 0 1 0 12 0a6 6 0 1 0 -12 0 M37 46a6 6 0 1 0 12 0a6 6 0 1 0 -12 0',
 golem:'M12 24L21 18 23 10H40L43 19 53 25 51 44 42 42 39 49H24L21 42 11 44Z M24 23H40V28H24Z',
 wisp:'M31 49Q8 45 21 21L27 30 36 7Q38 19 46 26Q55 44 31 49Z M33 32L27 41 36 42Z',
 wyvern:'M32 47L22 32 15 36 7 12 27 22 32 10 37 22 57 12 49 36 42 32Z',
 medic:'M25 12H39V23H51V37H39V49H25V37H13V23H25Z',
 engineer:'M12 42L33 21 27 15 36 8 53 25 46 33 39 27 19 49Z',
 scout:'M13 44L31 10 51 44 32 34Z M31 24L27 31H36Z',
 mage:'M14 28L23 23 35 6 41 23 49 28Z M21 31H43L40 40 32 49 24 40Z',
 archer:'M20 9Q55 28 20 50L26 39Q42 28 26 20Z M10 27H44V21L55 30 44 39V33H10Z'
 };
 if(marks[u.type])paint(marks[u.type]);
 else{
   paint('M11 25L26 20 41 25 39 40 26 50 13 40Z');
   paint('M26 24L37 28 35 38 26 45Z',shade,0);
   paint(u.type==='spear'?'M43 49V23L38 24 46 4 54 24 49 23V49Z':'M43 47V38H37V32H42V13L46 6 51 13V32H55V38H49V47Z');
   paint(u.type==='king'?'M12 21L9 6 20 13 26 2 32 13 43 6 40 21Z':'M14 21Q15 3 29 9Q38 10 38 21Z',u.type==='king'?gold:light);
 }
 if(u.acted)paint('M6 16L32 5 58 16 55 46 32 59 9 46Z','#12203695',0);
 rect(8,53,48,9,ink);rect(10,55,44*u.hp/UT[u.type].hp,5,u.owner?'#ffa780':'#67ffdb');
 ctx.font='bold 14px Arial';ctx.lineWidth=3;ctx.strokeStyle=ink;ctx.strokeText(u.level,52,14);ctx.fillStyle=light;ctx.fillText(u.level,52,14);
 ctx.restore();
}
function fieldDetail(x,y,z){
 ctx.save();ctx.translate(x*S,y*S);
 if(z==='mountain'){pathPoly([[5,51],[30,8],[57,52]],'#485762','#273843',2);pathPoly([[5,51],[30,8],[24,44]],'#9da8a2');pathPoly([[18,29],[30,8],[44,31],[31,24],[27,32],[24,26]],'#fff3d6')}
 if(z==='grass'||z==='marsh'){
   for(let i=0;i<4;i++){
     const a=6+52*rnd(x,y,i+91),b=9+50*rnd(x,y,i+67);
     line(a,b,a-3,b-5,'#173c3380',2);line(a,b,a+2,b-7,'#e1ee9490',2);
     if(i===0)rect(a,b-9,3,3,z==='grass'?'#ffe5a0':'#b1ece3');
   }
 }
 if(z==='water'||z==='marsh'){
   for(let i=0;i<3;i++){
     const a=6+28*rnd(x,y,i+49),b=13+i*18;
     line(a,b,a+18,b,'#9cede888',2);line(a+6,b+4,a+13,b+4,'#dafbfbaa');
   }
 }
 ctx.restore();
}
function objective(b){
 if(!(b.type==='keep'||G.scenario<4&&b.x===7&&b.type==='castle'||G.scenario===4&&b.type==='town'||G.scenario===5&&b.x===5&&b.y===3))return;
 ctx.save();ctx.translate(b.x*S,b.y*S);
 ctx.strokeStyle='#382018';ctx.lineWidth=7;ctx.strokeRect(4,4,56,56);
 ctx.strokeStyle='#ffdb56';ctx.lineWidth=4;ctx.strokeRect(4,4,56,56);
 pathPoly([[0,13],[11,0],[22,13],[11,26]],'#ffe463','#472c1d',3);
 rect(8,10,6,6,'#60331b');ctx.restore();
}
function renderCanvas(){if(!G)return;ctx.clearRect(0,0,cv.width,cv.height);for(let y=0;y<H;y++)for(let x=0;x<W;x++){terrainTile(x,y,cell(x,y));fieldDetail(x,y,cell(x,y))}for(const b of G.buildings)drawBuilding(b);if(showThreat&&!lock){for(const k of threatMap(1)){const x=k%W,y=Math.floor(k/W);ctx.save();ctx.translate(x*S,y*S);rect(1,1,62,62,'#940d3659','#ffe2b8');
ctx.beginPath();ctx.rect(2,2,60,60);ctx.clip();
for(let n=-48;n<64;n+=16){line(n,64,n+64,0,'#561733ad',6);line(n,64,n+64,0,'#ffab8aaf',2)}ctx.restore();}}const u=selected?.type==='unit'?byID(selected.id):null;if(u&&u.owner===0&&!u.acted&&!lock){for(const k of Object.keys(moves)){let x=(+k)%W,y=Math.floor((+k)/W);rect(x*S+3,y*S+3,S-6,S-6,'#4dcfb344','#7de8bc');}for(const e of G.units.filter(e=>e.owner===1&&attackPossible(u,e))){rect(e.x*S+2,e.y*S+2,S-4,S-4,'#e9504c45','#ff8466');}for(const b of G.buildings.filter(b=>canSiege(u,b))){rect(b.x*S+2,b.y*S+2,S-4,S-4,'#e9504c45','#ff8466');}const b=buildingAt(u.x,u.y);if(b&&b.owner!==0&&UT[u.type].cap){rect(u.x*S+3,u.y*S+3,S-6,S-6,'#e6b34d55','#ffd477');}}for(const v of G.units)drawUnit(v);G.buildings.forEach(objective);if(selected){let x=selected.type==='unit'?byID(selected.id)?.x:selected.x;let y=selected.type==='unit'?byID(selected.id)?.y:selected.y;if(x!==undefined){ctx.strokeStyle='#ffe69b';ctx.lineWidth=3;ctx.strokeRect(x*S+2,y*S+2,S-4,S-4);ctx.strokeStyle='#6df1fb';ctx.lineWidth=1;ctx.strokeRect(x*S+6,y*S+6,S-12,S-12);}}}
cv.addEventListener('mousemove',e=>{if(!G||lock)return;const r=cv.getBoundingClientRect(),x=Math.floor((e.clientX-r.left)*cv.width/r.width/S),y=Math.floor((e.clientY-r.top)*cv.height/r.height/S);if(!inB(x,y))return;const defender=unitAt(x,y),attacker=selected?.type==='unit'?byID(selected.id):null;if(attacker&&attacker.owner===0&&defender&&defender.owner===1&&attackPossible(attacker,defender)){const hit=damageCalc(attacker,defender);const reply=hit<defender.hp?counterDamage(defender,attacker):0;$('statusLine').textContent=tr('damage')+': −'+hit+' HP · '+tr('counter')+': −'+reply+' HP · '+tr('defBonus')+': +'+(TERR[cell(x,y)].def+(buildingAt(x,y)?BUILD[buildingAt(x,y).type].def:0))+'%';}else if(attacker&&canSiege(attacker,buildingAt(x,y))){$('statusLine').textContent='✺ '+tr('damage')+': −'+Math.max(14,Math.round(UT[attacker.type].atk*(.65+.35*attacker.hp/UT[attacker.type].hp)+attacker.level*4))+' HP · '+tName(buildingAt(x,y).type);}else if(selected?.type==='unit'){$('statusLine').textContent=status();}});
cv.addEventListener('mouseleave',()=>{if(G)$('statusLine').textContent=status();});
cv.addEventListener('click',e=>{let rect=cv.getBoundingClientRect();let x=Math.floor((e.clientX-rect.left)*cv.width/rect.width/S),y=Math.floor((e.clientY-rect.top)*cv.height/rect.height/S);if(inB(x,y))selectAt(x,y);});
$('btnThreat').onclick=()=>{showThreat=!showThreat;render();};$('endTurn').onclick=endTurn;$('btnNew').onclick=()=>modal(tr('newGame'),tr('chooseMode'),[[tr('start')+' 1 · '+tr('easy'),()=>{closeModal();newGame(0,'easy')}],[tr('start')+' 1 · '+tr('normal'),()=>{closeModal();newGame(0,'normal')}],[tr('start')+' 1 · '+tr('hard'),()=>{closeModal();newGame(0,'hard')}],...[4,5].map(i=>[tr('scenarios')[i],()=>modal(tr('scenarios')[i],tr('missions')[i]+' '+tr('guideFrontier'),[...['easy','normal','hard'].map(d=>[tr(d),()=>{closeModal();newGame(i,d)}]),[tr('close'),closeModal]])]),[tr('close'),closeModal]]);$('btnGuide').onclick=()=>modal(tr('rules'),tr('rulesText')+' '+tr('guideFrontier'),[[tr('close'),closeModal]]);$('btnExport').onclick=exportSave;$('btnImport').onclick=()=>$('loadFile').click();$('loadFile').onchange=e=>{importSave(e.target.files?.[0]);e.target.value='';};$('clearLog').onclick=()=>{G.history=[];save();render();};$('lang').onchange=e=>{lang=e.target.value;localStorage.setItem(STORE+'-lang',lang);render();};document.addEventListener('keydown',e=>{if(e.key==='Escape')closeModal();if((e.key==='Enter'||e.key===' ')&&document.activeElement===document.body){e.preventDefault();if(!lock)endTurn();}});
window.__gameQA={getState:()=>JSON.parse(JSON.stringify(G)),newGame,selectAt,getMoves,damageCalc,attackPossible,canCounterAttack,counterDamage,threatMap,income,unitAt,buildingAt,moveUnit,resolveAttack,captureUnit,recruit,performTurn,aiTurn,startSide,validateGame,save,load,render,checkFinish,lang:()=>lang};
if(!load())newGame(0,'normal');
