const assert=require('node:assert/strict');
const fs=require('node:fs');
const {resolve}=require('node:path');
const {createRequire}=require('node:module');
const i18next=createRequire(resolve(process.argv[2],'package.json'))('i18next').createInstance();
const read=f=>JSON.parse(fs.readFileSync(resolve(__dirname,f),'utf8'));
(async()=>{
 const sv=read('sv-common.json');
 await i18next.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:sv}}});
 function* flat(obj,path=[]){for(const [k,v] of Object.entries(obj)){if(v&&typeof v==='object')yield* flat(v,[...path,k]);else yield [[...path,k].join('.'),v];}}
 let n=0;
 for(const [key,val] of flat(sv)){
  assert.equal(i18next.getResource('sv','translation',key),val,key);
  if(!val.includes('{{'))assert.equal(i18next.t(key),val,key);
  n++;
 }
 assert.equal(n,967);
 assert.equal(i18next.t('widget.missing_type',{type:'demo'}),'Widgettyp saknas: demo');
 for(const {key,after} of read('ledger.json'))assert.equal(i18next.getResource('sv','translation',key),after,key);
 console.log('Verifierade',n,'i18next-resurser och interpolering');
})().catch(e=>{console.error(e);process.exitCode=1});
