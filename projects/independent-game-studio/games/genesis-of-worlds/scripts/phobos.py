from pathlib import Path
import hashlib,sys
root=Path(__file__).resolve().parents[1]
s=Path(sys.argv[1]).read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='90338264a3b1e78c479142715f57b740cb3694a3752ead3acb193e30876e35dd'
def add(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
read=lambda name:(root/'src'/name).read_text()
add('function validAtlas(c){',read('phobos-model.js')+'\nfunction validAtlas(c){')
add('&&validAtlas(c)&&','&&validAtlas(c)&&validPhobos(c)&&')
add('if(a.lift)add("credits",40);','if(a.lift){add("credits",40);phTick(c)}')
add('<details id="atlas">','<section id="phobos" hidden></section><details id="atlas">')
add('function renderAtlas(c){',read('phobos-ui.js')+'\nfunction renderAtlas(c){renderPhobos(c);')
add('</style>',read('phobos.css')+'</style>')
add('Genesis of Worlds — Atlas · Survey','Genesis of Worlds — Atlas · Phobos')
Path(sys.argv[2]).write_text(s)
