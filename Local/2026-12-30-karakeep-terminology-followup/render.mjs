import i18next from 'i18next';
import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const flat=(obj,p='')=>Object.entries(obj).flatMap(([k,v])=>typeof v==='string'?[[p+k,v]]:v&&typeof v==='object'?flat(v,p+k+'.'):[]);
const results=[];
for(const [area,path] of [['web',process.argv[2]],['mobile',process.argv[3]]]){
 const resource=read(path);
 const i=i18next.createInstance();
 await i.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:resource}},interpolation:{escapeValue:false}});
 const entries=flat(resource), keys=new Set(entries.map(([k])=>k)), issues=[];
 let renders=0,pluralPairs=0;
 for(const [key,value] of entries){
  let lookup=key,counts=[2];
  if(key.endsWith('_one')&&keys.has(key.slice(0,-4)+'_other')){lookup=key.slice(0,-4);counts=[1];pluralPairs++;}
  else if(key.endsWith('_other')&&keys.has(key.slice(0,-6)+'_one')){lookup=key.slice(0,-6);counts=[2];}
  const vars=[...value.matchAll(/\{\{-?\s*([^},]+?)(?:\s*,[^}]+)?\s*\}\}/g)].map(m=>m[1].trim());
  for(const count of counts){
   const options=Object.fromEntries(vars.map(n=>[n,n==='count'?count:'VALUE_'+n]));
   options.count=count;
   const out=i.t(lookup,options);renders++;
   if(!i.exists(lookup,{count})||typeof out!=='string'||/\{\{[^}]+\}\}/.test(out))issues.push({key,lookup,count,out});
  }
 }
 results.push({area,keys:entries.length,renders,pluralPairs,issues});
}
console.log(JSON.stringify(results,null,2));
if(results.some(r=>r.issues.length))process.exitCode=1;
