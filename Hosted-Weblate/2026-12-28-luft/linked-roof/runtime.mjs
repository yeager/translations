import { FluentBundle, FluentResource } from '@fluent/bundle';
import { parse } from '@fluent/syntax';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
const root=resolve(process.argv[2]);
let renders=0,errors=[];
function visit(n,vars,selectors){
 if(!n||typeof n!=='object')return;
 if(n.type==='VariableReference')vars.add(n.id.name);
 if(n.type==='SelectExpression'&&n.selector.type==='VariableReference')selectors.add(n.selector.id.name);
 for(const [k,v] of Object.entries(n))if(k!=='span')if(Array.isArray(v))v.forEach(x=>visit(x,vars,selectors));else visit(v,vars,selectors);
}
for(const file of readdirSync(join(root,'reviewed/sv')).filter(f=>f.endsWith('.ftl'))){
 const text=readFileSync(join(root,'reviewed/sv',file),'utf8');
 const tree=parse(text);const bundle=new FluentBundle('sv',{useIsolating:false});
 const add=bundle.addResource(new FluentResource(text));for(const e of add)errors.push([file,String(e)]);
 for(const entry of tree.body){
  if(entry.type!=='Message')continue;
  const vars=new Set(),selectors=new Set();visit(entry,vars,selectors);
  const msg=bundle.getMessage(entry.id.name);if(!msg)continue;
  for(const sample of [0,1,2,12]){
   const args=Object.fromEntries([...vars].map(v=>[v,selectors.has(v)?sample:'Exempel']));
   for(const pattern of [msg.value,...Object.values(msg.attributes)].filter(Boolean)){
    const errs=[];bundle.formatPattern(pattern,args,errs);renders++;
    for(const e of errs)errors.push([file,entry.id.name,String(e)]);
   }
  }
 }
}
const result={renders,errors};writeFileSync(join(root,'qa/runtime.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({renders,errors:errors.length}));
if(errors.length)process.exitCode=1;
