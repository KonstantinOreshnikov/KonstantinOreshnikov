import json,random,statistics,collections
rows=list(map(json.loads,open('baseline.html.jsonl')))
assert len(rows)==576
rng=random.Random(2512)
for v in range(3):
 a=[r for r in rows if r['variant']==v]
 print('variant',v,'draws',sum(r['winner']==2 for r in a))
 for name in ['first','left']:
  wins=lambda r: .5 if r['winner']==2 else int(r['winner']==(r['lead'] if name=='first' else 0))
  groups=[[sum(wins(r) for r in a if r['map']==m and r['seed']==i) for i in range(100,124)] for m in range(4)]
  boot=sorted(sum(sum(rng.choices(g,k=24)) for g in groups)/192 for _ in range(10000))
  print(name, list(map(sum,groups)),sum(map(sum,groups)),boot[250],boot[9749],collections.Counter(sum(groups,[])))
print('mirror mismatches')
for v in [1,2]:
 pairs=[(r,next(t for t in rows if t['map']==r['map'] and t['seed']==r['seed'] and t['lead']!=r['lead'] and t['variant']==v)) for r in rows if not r['variant']]
 print(v,sum(a['winner']!=1-b['winner'] for a,b in pairs),'of',len(pairs))
