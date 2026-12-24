()=>{
 let ok=(test,n)=>{if(!test)throw Error(n)}
 let a=Array(128).fill(null)
 for(let i of [57,58,59,60,43,51,67])a[i]={color:0,id:1}
 ok(lines(a).size===7,'cross')
 a.fill(null)
 for(let i of [6,7,8,9])a[i]={color:1,id:1}
 ok(!lines(a).size,'wrap')
 s=stage();spawn()
 s.piece.x=0;s.piece.rot=1
 ok(rotate()&&s.piece.x===1&&fits(s.piece),'left kick')
 s.piece.x=7;s.piece.rot=3;s.piece.y=2
 ok(rotate()&&s.piece.x===6&&fits(s.piece),'right kick')
 s.piece.x=0;s.piece.y=15;s.piece.rot=0
 ok(rotate()&&s.piece.y===14&&fits(s.piece),'floor kick')
 s.board[3]={color:2,id:1};s.serial=1;spawn()
 ok(s.phase==='lost'&&valid(s),'entry blocked')
 s=stage();s.board.fill(null)
 s.board[120]={color:2,id:0}
 s.board[112]={color:1,id:1};s.board[113]={color:0,id:1}
 ok(!gravity()&&!!s.board[113],'bond')
 s.board[112]=null;ok(gravity()&&s.board[121]?.id===1,'orphan')
 s=stage();s.board.fill(null);s.serial=9
 for(let i=116;i<=119;i++)s.board[i]={color:0,id:i-112}
 s.board[115]={color:1,id:4}
 for(let i=120;i<=122;i++)s.board[i]={color:1,id:i-119}
 scan()
 ok(valid(s)&&s.phase==='flash'&&s.chain===1,'flash')
 s.timer=127;paused=true;save()
 return s
}
