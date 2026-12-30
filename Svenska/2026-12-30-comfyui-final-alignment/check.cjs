const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const compiler=require(process.env.INTLIFY_COMPILER || '/tmp/comfy-version-qa/node_modules/@intlify/message-compiler');
const rows=JSON.parse(fs.readFileSync(path.join(__dirname,'changes.json')));
for(const row of rows){
  const errors=[];
  compiler.baseCompile(row.after,{onError:e=>errors.push(e.message)});
  assert.deepEqual(errors,[],row.key);
}
console.log('PASS:',rows.length,'Swedish Vue I18n messages compile');
