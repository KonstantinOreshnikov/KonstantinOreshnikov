"""Compose the visual edition without changing the Atlas source HTML or its simulation."""
from pathlib import Path
import re,base64,hashlib,json,sys
root=Path(__file__).resolve().parents[1]
read=lambda n:(root/n).read_text(encoding='utf-8')
html=read('play/GenesisOfWorlds_Atlas.html')
def swap(a,b):
 global html
 assert html.count(a)==1,a
 html=html.replace(a,b)
art=json.loads(read('assets/atlas-visual.json'))
resources=':root{'+''.join('--art-'+key+':'+url+';' for key,url in art.items())+'}\n'
for id in ('mars','earth','luna','mercury','venus','titan','europa','pluto'):
 resources+='[data-planet="'+id+'"],[data-world="'+id+'"]{--disk:var(--art-'+id+')}\n'
swap('</style>',resources+read('src/survey.css')+'</style>')
swap('RU / EN / AZ <select id="lang">','<select id="lang" aria-label="Language / Язык / Dil">')
a=html.index('<div class="hero">')
b=html.index('<hr>',a)
html=html[:a]+'''<div id="selector">
<div id="briefing">
<div class="dial" aria-hidden="true"></div>
<div class="brief-info"><small id="tier"></small><h2 id="destination"></h2><p id="destination-hint"></p><strong id="telemetry"></strong></div>
</div>
<section id="catalogue"><div class="head-row"><h2 data-i="chooseWorld"></h2><span>01 — 08</span></div><div id="worlds"></div></section>
<div id="launch-bar"><label><span data-i="difficulty"></span><select id="mode"></select></label><button id="new"></button><button id="atlas-new"></button></div>
</div>'''+html[b:]
swap('let m=$("mode"),v=m.value||"normal";','surveyMenu();let m=$("mode"),v=m.value||"normal";')
a=html.index('function atlasMap(')
b=html.index('function renderAtlas(',a)
html=html[:a]+read('src/survey.js')+'\n'+html[b:]
swap('const prefix=i<6?(i%3+1)+" · ":"";','const prefix="";')
swap('box.replaceChildren(el("p",L.guide),nav,image,el("small",L.caption+" · "+L.regions[r]));','''const legend=el("div",undefined,"key");
 for(const i of [3,4,5,6])legend.append(el("span",["+","◷","◇","✓"][i-3]+" "+SURVEY[lang][i]));
 box.replaceChildren(nav,image,legend,el("p",L.guide));''')
swap('const prefix="";','''row.dataset.status=complete?"online":state.job===i?"active":block?"blocked":"ready";
  const prefix="";''')
swap('$("atlas-title").scrollIntoView({block:"center"});','''$("atlas-title").scrollIntoView({block:"start"});''')
swap('<div class="globe">','<div class="globe"><i aria-hidden="true"></i>')
swap('if(!resources.children[i])resources.append(el("strong"));','if(!resources.children[i]){const item=el("strong");item.dataset.stock=k;resources.append(item)}')
swap('Genesis of Worlds — Mars Atlas','Genesis of Worlds — Atlas · Survey')
if len(sys.argv)>1:
 raw=re.search(r'const molaBytes=Uint8Array.from\(atob\("([^"]+)"',Path(sys.argv[1]).read_text())[1]
 assert hashlib.sha256(base64.b64decode(raw)).hexdigest()=='ca5e873a2a283cb717e9433ef3e06b2b4ee211c22eabb522965f5e865ace0e52'
 swap('/* GOW_MOLA_DATA */','const molaBytes=Uint8Array.from(atob("'+raw+'"),c=>c.charCodeAt(0));const molaView=new DataView(molaBytes.buffer);installMola(Int16Array.from({length:64800},(_,i)=>molaView.getInt16(i*2,true)));')
out=root/'packages/Genesis-Atlas-Visual.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html,encoding='utf-8')
print(hashlib.sha256(out.read_bytes()).hexdigest())
