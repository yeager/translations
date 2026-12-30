import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const pairs = JSON.parse(readFileSync(new URL('./pairs.json', import.meta.url)));
const rules = new Intl.PluralRules('sv-SE');
const counts = [0, 1, 2, 1000, 1.5];
let checked = 0;
for (const pair of pairs) {
  for (const count of counts) {
    const form = rules.select(count);
    assert.equal(form, count === 1 ? 'one' : 'other');
    assert.ok(pair[form].swedish, pair.key);
    assert.ok(pair[form].source, pair.key);
    checked++;
  }
}
console.log(`${pairs.length} pairs, ${checked} Swedish plural selections checked`);
