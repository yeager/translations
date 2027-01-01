const { createRequire } = require('node:module');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const assert = require('node:assert/strict');
const project = resolve(process.argv[2]);
const i18next = createRequire(resolve(project, 'package.json'))('i18next').createInstance();
const read = f => JSON.parse(readFileSync(resolve(__dirname,f),'utf8'));
(async () => {
 const sv=read('sv-common.json'), en=read('source-en.json');
 await i18next.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:sv},en:{translation:en}}});
 function* entries(obj,prefix=[]) {
  for(const [k,v] of Object.entries(obj)) {
   if(v && typeof v==='object') yield* entries(v,[...prefix,k]);
   else yield [[...prefix,k].join('.'),v];
  }
 }
 let count=0;
 for(const [key,value] of entries(sv)) {
  assert.equal(i18next.getResource('sv','translation',key),value,key);
  if(!value.includes('{{')) assert.equal(i18next.t(key),value,key);
  count++;
 }
 assert.equal(count,967);
 for(const {key,after} of read('context-changes.json')) assert.equal(i18next.t(key),after,key);
 assert.equal(i18next.t('widget.missing_type',{type:'demo'}),'Widgettyp saknas: demo');
 console.log('Godkända resurser',count,'ändringar',read('context-changes.json').length,'interpoleringar',1);
})().catch(err=>{console.error(err);process.exitCode=1;});
