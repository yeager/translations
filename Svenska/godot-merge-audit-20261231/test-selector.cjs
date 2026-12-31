const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path=require('node:path');
const labels=['en','sv','de','unknown'].map(textContent=>({textContent}));
const document={querySelectorAll(selector){assert.equal(selector,'.localize-language-label');return labels}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'localize.js'),'utf8'),{document});
assert.deepEqual(labels.map(x=>x.textContent),['English','Svenska','Deutsch','unknown']);
assert.match(fs.readFileSync(path.join(__dirname,'home.html'),'utf8'),/localize: \[[^\]]*"sv"/);
console.log('Swedish selector, existing languages and unknown fallback verified');
