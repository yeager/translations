const assert=require('node:assert/strict');
const fs=require('node:fs');
const {resolve}=require('node:path');
const {createRequire}=require('node:module');
const i18next=createRequire(resolve(process.argv[2],'package.json'))('i18next').createInstance();
const sv=JSON.parse(fs.readFileSync(resolve(__dirname,'sv-common.json'),'utf8'));
(async()=>{
 await i18next.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:sv}}});
 for(const [k,v] of Object.entries({'gotify.messages':'Meddelanden','technitium.totalDropped':'Kasserade','backrest.bytes_added_30':'Tillagda byte'}))assert.equal(i18next.t(k),v);
 console.log('Tre räknaretiketter verifierade');
})().catch(e=>{console.error(e);process.exitCode=1});
