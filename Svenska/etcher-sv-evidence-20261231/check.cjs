const fs=require('fs'),vm=require('vm'),assert=require('assert');
function load(f){let s=fs.readFileSync(__dirname+'/'+f,'utf8');let body=s.slice(s.indexOf('const translation =')+'const translation ='.length,s.lastIndexOf('export default translation')).trim().replace(/;\s*$/,'');return vm.runInNewContext('('+body+')',Object.create(null),{timeout:1000,codeGeneration:{strings:false,wasm:false}}).translation}
function flat(o,p='',out={}){for(const [k,v] of Object.entries(o)){let key=p?p+'.'+k:k;if(typeof v==='string')out[key]=v;else flat(v,key,out)}return out}
const en=flat(load('new-en.ts')),sv=flat(load('sv.ts'));
assert.deepStrictEqual(Object.keys(sv).sort(),Object.keys(en).sort());
const vars=s=>(s.match(/{{[^}]+}}/g)||[]).sort();
let rows=[];
for(const k of Object.keys(en)){assert.deepStrictEqual(vars(en[k]),vars(sv[k]),k);rows.push({key:k,source:en[k],target:sv[k]})}
fs.writeFileSync(__dirname+'/ledger.json',JSON.stringify(rows,null,2)+'\n');
console.log(rows.length+' matching keys and interpolation placeholders');
