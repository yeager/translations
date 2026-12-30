import i18next from 'i18next';
import {createRequire} from 'node:module';
import {readFileSync} from 'node:fs';
const require=createRequire(import.meta.url);
const config=require(process.argv[2]);
const catalog=JSON.parse(readFileSync(process.argv[3],'utf8'));
const flat=(obj,p='')=>Object.entries(obj).flatMap(([k,v])=>typeof v==='string'?[[p+k,v]]:v&&typeof v==='object'?flat(v,p+k+'.'):[]);
const i=i18next.createInstance();
i.use(config.use[0]);
await i.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:catalog}},cacheInBuiltFormats:false,interpolation:{escapeValue:false}});
const issues=[];let renders=0;
for(const [key,value] of flat(catalog)){
 const vars=[...value.matchAll(/\{\{-?\s*([^},]+?)(?:\s*,[^}]+)?\s*\}\}/g)].map(m=>m[1].trim());
 const options=Object.fromEntries(vars.map(n=>[n,12345]));
 try{
  const result=i.t(key,options);renders++;
  if(!i.exists(key)||typeof result!=='string'||/\{\{[^}]+\}\}/.test(result))issues.push({key,result});
 }catch(e){issues.push({key,error:String(e)});}
}
const examples={duration:i.t('common.duration',{value:90061}),bytes:i.t('common.bytes',{value:12345}),percent:i.t('common.percent',{value:42.5})};
console.log(JSON.stringify({keys:flat(catalog).length,renders,issues,examples},null,2));
if(issues.length)process.exitCode=1;
