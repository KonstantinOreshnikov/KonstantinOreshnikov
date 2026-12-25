from playwright.sync_api import sync_playwright
from pathlib import Path
import os,sys,json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
 p=b.new_page(offline=True)
 for v in sys.argv[1:]:
  base,rc='1.3.1','1.4-rc1'
  file=lambda x:root/f'dist/KingdomsOfEmber_v{x}.html'
  p.goto(file({'ai-only':rc,'map-only':base}.get(v,v)).as_uri())
  if v in ('ai-only','map-only'):
   # Controlled ablation: switch only the initial map factory between releases.
   donor=file(base if v=='ai-only' else rc).read_text()
   factory=donor[donor.index('function frontier()'):donor.index('function towns(side)')]
   p.evaluate('()=>{frontier='+factory+'}')
  p.evaluate('()=>{render=()=>{};save=()=>{};endModal=()=>{};}')
  data=[]
  for i in (4,5):
   for d in ('easy','normal','hard'):
    for swap in (False,True):
     runs=p.evaluate("""([i,d,swap])=>[0,17,151,997,4099,7919].map(seed=>{
      newGame(i,d); if(seed)G.seed=seed;
      if(swap){for(const o of [...G.units,...G.buildings])if(o.owner>=0)o.owner=1-o.owner;G.gold.reverse()}
      let trace=[],details=[];
      for(let t=0;t<80&&!G.result;t++){
       let side=G.side,old=G.history[0],before=G.units.map(u=>({...u}));
       aiTurn(side);
       if(!seed&&d==='normal')details.push(G.history.slice(0,G.history.indexOf(old)).reverse().map(o=>o.msg));
       trace.push(G.buildings.slice(2).map(b=>b.owner<0?'-':b.owner===+swap?'W':'E').join(''));
       if(!G.result)startSide(1-side)
      }
      if(!G.result||!validateGame(G))throw Error('unfinished');
      return {i,d,swap,seed,winner:(G.result==='win')!==swap?'W':'E',turn:G.turn,points:G.points,trace,details}
     })""",[i,d,swap])
     print(v,i,d,swap,''.join(r['winner'] for r in runs),runs[0]['trace'])
     data+=runs
  (root/f'trials/{v}.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
 b.close()
