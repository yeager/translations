const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const i18next = require(process.env.I18NEXT_PATH || 'i18next');
const pairs = JSON.parse(fs.readFileSync(path.join(__dirname, 'inputs/pairs.json')));
async function main() {
  let cases = 0;
  for (const component of ['catalog', 'manage', 'server', 'dev']) {
    const rows = pairs.filter(row => row.component === component);
    const resource = JSON.parse(fs.readFileSync(path.join(__dirname, 'merge-only', component + '.json')));
    const instance = i18next.createInstance();
    await instance.init({ lng: 'sv', fallbackLng: false, resources: { sv: { translation: resource } },
      interpolation: { escapeValue: false } });
    for (const row of rows) {
      for (const count of [0, 1, 2, 1000]) {
        const form = count === 1 ? 'one' : 'other';
        const raw = row[form].swedish;
        const values = { count };
        for (const match of raw.matchAll(/\{\{\s*([^},\s]+)/g)) {
          if (!(match[1] in values)) values[match[1]] = 3;
        }
        const result = instance.t(row.key, { ...values, returnDetails: true });
        assert.equal(result.exactUsedKey, row.key + '_' + form, row.key);
        assert.equal(typeof result.res, 'string', row.key);
        assert.ok(!result.res.includes('{{'), row.key + ': unresolved interpolation');
        cases++;
      }
    }
  }
  console.log('PASS:', pairs.length, 'plural pairs,', cases, 'Swedish i18next resolutions');
}
main().catch(error => { console.error(error); process.exitCode = 1; });
