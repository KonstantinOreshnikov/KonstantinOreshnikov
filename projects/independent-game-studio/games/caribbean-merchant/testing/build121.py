from pathlib import Path
import re,hashlib
s=Path('releases/CaribbeanMerchant_v1.2.html').read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='e70f0c6a91177dd630a81e695adc2475f81e4a23152e7b381e8528a77efd4b1e'
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('v1.2','v1.2.1 RC')
notes=iter(['Без визита 90 дней возможен рейд до 36 дней. Визит откладывает риск, победа сразу возвращает доход.','After 90 days away a raid may last up to 36 days. Visit to defer risk or win to restore income immediately.','90 gün səfər etməsəniz, basqın 36 günədək davam edə bilər. Səfər riski gecikdirir, qələbə gəliri dərhal bərpa edir.'])
s=re.sub("notice:'[^']*'",lambda m:"notice:'"+next(notes)+"'",s)
sub('function alertLevel',"""function riskDay(pid){
 const w=livingWorld();
 return Math.max(w.lastEventDay+60,w.visits[pid]+90,(w.guardUntil[pid]||0)+21,(w.restUntil?.[pid]||0));
}
function settleRaid(w,pid,day){
 delete w.threats[pid];
 (w.restUntil??={})[pid]=day+120;
 w.lastEventDay=day;
 log(LT('underControl')+' · '+portName(pid));
}
function alertLevel""")
sub('lastCityVisit(pid)>=22','!Object.keys(w.threats).length&&state.day>=riskDay(pid)-20')
sub('if(day===daysAfter)w.visits[state.current]=day;',"""if(day===daysAfter)w.visits[state.current]=day;
  for(const p of PORTS)if(!Object.keys(w.threats).length&&activeIndustryCount(p.id)&&day===riskDay(p.id)-20)
   log(LT('warning')+' · '+portName(p.id)+' · '+LT('notice'));""")
sub('if(day-th.lastDamage>=4)',"""if(day-(th.created??=day)>=36){settleRaid(w,pid,day);continue;}
   if(day-th.lastDamage>=4)""")
sub('protectedNow?1:fort?4:8','protectedNow?-5:fort?3:6')
sub('Math.max(0,th.control-', 'clamp(th.control-')
sub('fort?3:6));','fort?3:6),0,100);')
sub('if(th.control<=32&&day%12===0)','if(th.control<=32&&day===th.created+4)')
sub('lastOutpostDay>=14','lastOutpostDay>=35')
sub('lastEventDay>=9&&Object.keys(w.threats).length<3','lastEventDay>=60&&!Object.keys(w.threats).length')
sub('day-(w.visits[p.id]??day)>=30','day>=riskDay(p.id)')
sub('const old=state.day;empireDailyBeforeLiving(days);if(state.day>old)livingTick(old,state.day);','livingWorld();const end=state.day+days;while(state.day<end){empireDailyBeforeLiving(1);livingTick(state.day,end);}')
sub('function livingTick(daysBefore,daysAfter){','function livingTick(day,daysAfter){')
sub('for(let day=daysBefore+1;day<=daysAfter;day++){','{')
sub('delete w.threats[ref];','settleRaid(w,ref,state.day);')
sub('th.control+5','th.control+20')
sub(' +5%.',' +20%.')
sub('<p>${status}</p>',"""<p>${status}</p>${level==='ok'?'':'<small>'+LT('notice')+' · '+T('stats.day')+' '+(th?th.created+36:riskDay(pid))+'</small>'}""")
sub("th.control+'%':''","th.control+'%':' · '+LT('notice')")
sub("e.industries[pid][g]={level:1","if(!activeIndustryCount(pid))livingWorld().visits[pid]=state.day;e.industries[pid][g]={level:1")
sub("for(const g of needed){e.industries","if(!activeIndustryCount(pid))livingWorld().visits[pid]=state.day;for(const g of needed){e.industries")
sub("w.guardUntil||={};","w.guardUntil||={};w.restUntil??={};w.earliest??=state.day+21;")
sub("Math.max(w.lastEventDay","Math.max(w.earliest,w.lastEventDay")
sub("document.title='Caribbean Merchant v1.0'","document.title=T('title')")
sub("log(`${T('contractsActive')}: ${portName(c.to)}", "log(`${({ru:'Контракт просрочен',en:'Contract expired',az:'Müqavilənin müddəti bitdi'})[uiLang]}: ${portName(c.to)}")
sub("v1.2.1 RC","v1.2.1 RC2")
Path('play/CaribbeanMerchant_v1.2.1-RC.html').write_text(s)
