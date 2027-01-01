const assert = require('node:assert/strict');
const fs = require('node:fs');
const {createRequire} = require('node:module');
const {resolve} = require('node:path');
const i18next = createRequire(resolve(process.argv[2],'package.json'))('i18next').createInstance();
const sv = JSON.parse(fs.readFileSync(resolve(__dirname,'sv-common.json'),'utf8'));
(async()=>{
 await i18next.init({lng:'sv',fallbackLng:false,resources:{sv:{translation:sv}}});
 assert.equal(i18next.t('prowlarr.numberOfFailGrabs'),'Misslyckade hämtningar');
 assert.equal(i18next.t('prowlarr.numberOfFailQueries'),'Misslyckade sökfrågor');
 assert.notEqual(i18next.t('prowlarr.numberOfGrabs'),i18next.t('prowlarr.numberOfQueries'));
 console.log('Tre Prowlarr-kontroller passerade');
})().catch(e=>{console.error(e);process.exitCode=1});
