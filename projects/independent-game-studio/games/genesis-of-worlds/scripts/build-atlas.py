"""Derive an independent Atlas candidate from the immutable R2 runtime."""
from pathlib import Path
import hashlib,base64,sys,re
root=Path(__file__).resolve().parent.parent
play=root/'play'
html=(play/'GenesisOfWorlds_v0.9.5.html').read_text()
def replace(a,b):
 global html
 if html.count(a)!=1:raise ValueError(a)
 html=html.replace(a,b)
def source(n):return (root/'src'/n).read_text()
replace('</style>',source('atlas.css')+'</style>')
replace('<p id="summary-status"></p>','<p id="summary-status"></p><details id="atlas"><summary id="atlas-title"></summary><div id="atlas-body"></div></details>')
replace('<button id="new" data-i="start"></button>','<button id="new" data-i="start"></button><button id="atlas-new"></button>')
replace('function menu(){','function menu(){$("atlas-new").hidden=chosen!=="mars";$("atlas-new").textContent=ATLAS_TEXT[lang].launch;')
replace('const WORLDS=',source('atlas.js')+'\nconst WORLDS=')
replace('&&validProgress(c.progress,c.planet.year)&&','&&validProgress(c.progress,c.planet.year)&&validAtlas(c)&&')
replace('civilTick(n);autoMarketTick(n);','civilTick(n);if(n.atlas)atlasTick(n);autoMarketTick(n);')
replace('storage="gow-v095-campaign-book"','storage="gow-atlas-v1-campaign-book"')
replace('let prior9=JSON.parse(localStorage.getItem("gow-v09-campaign-book"))','let prior9=JSON.parse(localStorage.getItem("gow-v095-campaign-book")||localStorage.getItem("gow-v09-campaign-book"))')
replace('function renderWorkspace(c){',source('atlas-ui.js')+'\nfunction renderWorkspace(c){renderAtlas(c);')
replace('tab=k;document.querySelectorAll("[data-pane]")','const changed=k!==tab;tab=k;if(changed&&k==="overview"&&current())renderAtlas(current());document.querySelectorAll("[data-pane]")')
replace('Genesis of Worlds — v0.9.5','Genesis of Worlds — Mars Atlas')
html=html.replace('v0.9.5 ·','Atlas ·')
(play/'GenesisOfWorlds_Atlas.html').write_text(html)
if len(sys.argv)>1:
 data=re.search(r'const molaBytes=Uint8Array.from\(atob\("([^"]+)"',Path(sys.argv[1]).read_text())[1]
 assert hashlib.sha256(base64.b64decode(data)).hexdigest()=='ca5e873a2a283cb717e9433ef3e06b2b4ee211c22eabb522965f5e865ace0e52'
 inject='const molaBytes=Uint8Array.from(atob("'+data+'"),c=>c.charCodeAt(0));const molaView=new DataView(molaBytes.buffer);installMola(Int16Array.from({length:64800},(_,i)=>molaView.getInt16(i*2,true)));'
 replace('/* GOW_MOLA_DATA */',inject)
 dst=root/'packages'
 dst.mkdir(exist_ok=True)
 (dst/'Genesis-Atlas.html').write_text(html)
 print(hashlib.sha256(html.encode()).hexdigest())
