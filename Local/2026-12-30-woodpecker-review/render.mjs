import {createI18n} from 'vue-i18n';
import {readFileSync} from 'node:fs';
const catalog=JSON.parse(readFileSync(process.argv[2],'utf8'));
const flat=(obj,p='')=>Object.entries(obj).flatMap(([k,v])=>typeof v==='string'?[[p+k,v]]:flat(v,p+k+'.'));
const warnings=[],errors=[];
const oldWarn=console.warn,oldError=console.error;
console.warn=(...v)=>warnings.push(v.join(' '));console.error=(...v)=>errors.push(v.join(' '));
const i=createI18n({legacy:false,locale:'sv',fallbackLocale:false,messages:{sv:catalog},missingWarn:false,fallbackWarn:false});
const issues=[];let renders=0;
for(const [key,value] of flat(catalog)){
 const vars=[...value.matchAll(/\{([\w.:-]+)\}/g)].map(m=>m[1]);
 const named=Object.fromEntries(vars.filter(n=>!/^\d+$/.test(n)).map(n=>[n,'VALUE_'+n]));
 const nums=vars.filter(n=>/^\d+$/.test(n)).map(Number);
 const list=Array.from({length:Math.max(-1,...nums)+1},(_,n)=>'VALUE_'+n);
 try{
  const result=nums.length?i.global.t(key,list):i.global.t(key,named);renders++;
  if(!i.global.te(key,'sv')||vars.some(n=>!result.includes('VALUE_'+n)))issues.push({key,result});
 }catch(e){issues.push({key,error:String(e)});}
}
console.warn=oldWarn;console.error=oldError;
console.log(JSON.stringify({keys:flat(catalog).length,renders,issues,warnings,errors},null,2));
if(issues.length||warnings.length||errors.length)process.exitCode=1;
