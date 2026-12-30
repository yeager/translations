const fs=require('node:fs');
const c=require(require.resolve('@intlify/message-compiler',{paths:[process.env.NODE_MODULES_ROOT]}));
function flat(x,p=[]){return x&&typeof x==='object'&&!Array.isArray(x)?Object.entries(x).flatMap(([k,v])=>flat(v,[...p,k])):[[JSON.stringify(p),x]]}
function signature(s){
 const errors=[];const ast=c.createParser({onError:e=>errors.push(e.message)}).parse(s);
 const out=[];function visit(n){if(!n||typeof n!=='object')return;if(n.type===4)out.push('named:'+n.key);if(n.type===5)out.push('list:'+n.index);if(n.type===6)out.push('linked:'+JSON.stringify(n.key?.value));if(n.items)n.items.forEach(visit);if(n.cases)n.cases.forEach(visit)}visit(ast.body);return {sig:out.sort().join('|'),errors};
}
const report={};
for(const name of ['main','settings','commands','nodeDefs']){
 const a=new Map(flat(JSON.parse(fs.readFileSync('/tmp/comfy-en-'+name+'.json'))));
 const b=new Map(flat(JSON.parse(fs.readFileSync('/tmp/comfy-sv-'+name+'.json'))));
 const differences=[],unparsed=[];
 for(const [k,s] of a){const t=b.get(k);if(typeof s!=='string'||typeof t!=='string')continue;
  try {const x=signature(s),y=signature(t);if(x.errors.length||y.errors.length){unparsed.push(k);continue}
   if(x.sig!==y.sig)differences.push({key:JSON.parse(k),en:x.sig,sv:y.sig});
  }catch(e){unparsed.push(k)}
 }
 report[name]={source:a.size,target:b.size,differences,unparsed};
}
fs.writeFileSync(__dirname+'/placeholders.json',JSON.stringify(report,null,2)+'\n');
for(const [k,v] of Object.entries(report))console.log(k,v.differences.length,'mismatches',v.unparsed.length,'unparsed');
