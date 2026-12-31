const { createRequire } = require('node:module');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const assert = require('node:assert/strict');
const root = resolve(process.argv[2]);
const requireProject = createRequire(resolve(root, 'package.json'));
const i18next = requireProject('i18next').createInstance();
const read = f => JSON.parse(readFileSync(f, 'utf8'));
const sv = read(resolve(root, 'public/locales/sv/common.json'));
const en = read(resolve(root, 'public/locales/en/common.json'));
const changes = read(resolve(__dirname, 'rate-changes.json'));
(async () => {
 await i18next.init({ lng:'sv', fallbackLng:false, resources:{sv:{translation:sv},en:{translation:en}} });
 function* entries(obj, prefix = []) {
  for (const [k,v] of Object.entries(obj)) {
    if (v && typeof v === 'object') yield* entries(v,[...prefix,k]);
    else yield [[...prefix,k].join('.'),v];
  }
 }
 let count=0;
 for (const [key,value] of entries(sv)) {
   assert.equal(i18next.getResource('sv','translation',key),value,key);
   if (!value.includes('{{')) assert.equal(i18next.t(key),value,key);
   count++;
 }
 assert.equal(count,967);
 for (const {key,after} of changes) assert.equal(i18next.t(key),after,key);
 console.log('Verifierade resurser',count);
 assert.equal(i18next.t('auth.loginVia',{provider:'Example'}),'Logga in via Example');
 assert.equal(i18next.t('unraid.poolFree',{pool:'pool1'}),'Ledigt i pool1');
 console.log('Godkända etiketter',changes.length,'och 2 interpoleringar');
})().catch(err=>{console.error(err);process.exitCode=1;});
