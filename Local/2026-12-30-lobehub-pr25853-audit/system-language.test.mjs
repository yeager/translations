import test from 'node:test';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const mod = await import(pathToFileURL(resolve(process.env.LOBEHUB_CHECKOUT || 'lobehub-sv', 'apps/desktop/src/common/systemLanguage.ts')));
test('Swedish and other system locale normalization', () => {
  for (const [input, expected] of [
    ['sv','sv-SE'],['sv-SE','sv-SE'],['sv-FI','sv-SE'],['sv_SE','sv-SE'],
    ['zh-Hans-CN','zh-CN'],['zh-Hant-TW','zh-TW'],['zh-HK','zh-TW'],
    ['en-SG','en-US'],['fr','fr-FR'],['pt-PT','pt-BR'],['ar-EG','ar'],
    ['fa','fa-IR'],[undefined,'en-US'],['','en-US'],['xx-XX','en-US']
  ]) assert.equal(mod.normalizeSystemLanguage(input),expected, String(input));
});
test('injected language argument', () => {
  assert.equal(mod.readSystemLanguageArg(['--other',mod.SYSTEM_LANGUAGE_ARG_PREFIX+'sv-SE']),'sv-SE');
  assert.equal(mod.readSystemLanguageArg([mod.SYSTEM_LANGUAGE_ARG_PREFIX]),undefined);
});
