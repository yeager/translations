const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const sv = JSON.parse(fs.readFileSync('sv.json'));
const en = JSON.parse(fs.readFileSync('en.json'));
const location = new URL('https://example.test/index.html?lang=sv');
const document = {
  currentScript: {src: 'https://example.test/frontend/javascript/i18n.js'},
  documentElement: {},
  querySelectorAll: () => [],
};
const window = {location};
vm.runInNewContext(fs.readFileSync('i18n.js', 'utf8'), {
  window, document, URL, URLSearchParams, AbortController, setTimeout, clearTimeout,
  navigator: {languages: ['sv-SE']},
  fetch: async () => ({ok: true, json: async () => sv}),
  console,
});
window.LibreSpeedI18n.ready.then(() => {
  assert.equal(document.documentElement.lang, 'sv');
  assert.deepEqual(Object.keys(sv).sort(), Object.keys(en).sort());
  for (const [key, value] of Object.entries(sv)) {
    assert.equal(window.LibreSpeedI18n.t(key), value);
    const placeholders = s => [...s.matchAll(/\{(\w+)\}/g)].map(m => m[1]).sort();
    assert.deepEqual(placeholders(value), placeholders(en[key]), key);
  }
  assert.equal(window.LibreSpeedI18n.t('server.sponsor', '', {name: 'Exempel'}), 'Sponsor: Exempel');
  console.log(Object.keys(sv).length + ' Swedish strings and interpolation verified');
}).catch(error => { console.error(error); process.exitCode = 1; });
