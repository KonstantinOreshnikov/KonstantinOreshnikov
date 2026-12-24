seed=>{
 s=stage(0,seed);paused=false
 let report=[]
 for(let level=0;level<10;level++){
 spawn()
 let route=[]
 for(let step=0;step<130&&s.phase==='fall';step++){
 let orig=s,best=-Infinity,out
 for(let r=0;r<4;r++)for(let col=0;col<8;col++){
 s={...orig,board:orig.board.slice()}
 for(let j=0;j<r;j++)rotate()
 let delta=col-s.piece.x
 while(s.piece.x!==col&&shift(Math.sign(delta),0)){}
 if(s.piece.x!==col)continue
 while(shift(0,1)){}
 lock()
 for(let j=0;j<150&&['flash','settle'].includes(s.phase);j++)advance()
 if(s.phase==='lost')continue
 let score=(remaining(orig)-remaining())*220+(s.score-orig.score)*.09
 for(let i=0;i<128;i++){
 let o=s.board[i]
 if(!o)continue
 let height=16-Math.floor(i/8)
 score-=height*height*.32
 if(!s.board[i+8]&&i<120)score-=6
 if(i<120&&s.board[i+8]){
 let q=s.board[i+8]
 score+=q.color===o.color?17:q.id?-16:-32
 }
 if(i%8&&s.board[i-1]?.color===o.color)score+=7
 }
 if(score>best){best=score;out={state:s,move:[r,delta]}}
 }
 if(!out){s=orig;break}
 s=out.state
 if(!valid(s))throw Error('bad state '+JSON.stringify([level,s.phase,s.score,s.serial]))
 route.push(out.move)
 }
 report.push([level,s.phase,route,s.score,remaining()])
 if(s.phase!=='clear')break
 s=stage(s.n+1,s.seed,s.score)
 }
 return report
}
