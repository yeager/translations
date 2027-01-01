const assert=require('node:assert/strict');
const fs=require('node:fs');
const {resolve}=require('node:path');
const {createRequire}=require('node:module');
const i18next=createRequire(resolve(process.argv[2],'package.json'))('i18next').createInstance();
const read=f=>JSON.parse(fs.readFileSync(resolve(__dirname,f),'utf8'));
(async()=>{
 await i18next.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:read('sv-common.json')}}});
 for(const {key,after} of read('changes.json'))assert.equal(i18next.t(key),after,key);
 console.log('Tolv räknaretiketter verifierade');
})().catch(e=>{console.error(e);process.exitCode=1});
