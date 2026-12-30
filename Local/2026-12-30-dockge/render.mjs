import {createI18n} from 'vue-i18n';
import {readFileSync,writeFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const en=read('frontend/src/lang/en.json'), sv=read('frontend/src/lang/sv-SE.json');
const warnings=[];
const warn=console.warn;console.warn=(...v)=>warnings.push(v.join(' '));
const i=createI18n({legacy:false,locale:'sv-SE',fallbackLocale:false,missingWarn:false,fallthroughWarn:false,messages:{'sv-SE':sv}});
const issues=[];let renders=0;
for(const [k,s] of Object.entries(sv)){
 const names=[...s.matchAll(/\{([\w.:-]+)\}/g)].map(m=>m[1]);
 const named=Object.fromEntries(names.filter(n=>!/^\d+$/.test(n)).map(n=>[n,'VALUE_'+n]));
 const list=Array.from({length:Math.max(-1,...names.filter(n=>/^\d+$/.test(n)).map(Number))+1},(_,n)=>'VALUE_'+n);
 for(const n of s.includes(' | ')?[1,2]:[1]){
  try{
   const out=list.length?i.global.t(k,list,{plural:n}):i.global.t(k,named,{plural:n});
   renders++;
   if(out.includes('{')||out.includes(' | ')||names.some(n=>!out.includes('VALUE_'+n)))issues.push({k,n,out});
  }catch(e){issues.push({k,n,error:String(e)});}
 }
}
console.warn=warn;
const result={keys:Object.keys(sv).length,renders,issues,warnings};
writeFileSync('dockge-render-results.json',JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result));if(issues.length||warnings.length)process.exitCode=1;
