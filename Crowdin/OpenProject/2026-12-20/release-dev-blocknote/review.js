const ts=require('typescript'),fs=require('fs'),p=__dirname;
const read=n=>fs.readFileSync(p+'/'+n,'utf8'),json=n=>JSON.parse(read(n));
const raw=read('target-sv.yml'),sf=ts.createSourceFile('sv.ts',raw,ts.ScriptTarget.Latest,true),src=json('source-rows.json'),tr=json('translations.json'),old=new Set(json('target-rows-before.json').map(x=>x.stringId)),nodes=new Map();
function walk(n,path){if(ts.isObjectLiteralExpression(n))for(const prop of n.properties){if(!ts.isPropertyAssignment(prop))continue;let key=prop.name.text;walk(prop.initializer,[...path,key]);}else if(ts.isStringLiteral(n)||ts.isNoSubstitutionTemplateLiteral(n))nodes.set(path.join('.'),n)}
function scan(n){if(ts.isVariableDeclaration(n)&&n.initializer)walk(n.initializer,[n.name.text]);ts.forEachChild(n,scan)}scan(sf);
let edits=[],records=[];
for(const s of src){if(s.isHidden||old.has(s.id))continue;let key=s.context.split('\n')[0];let node=nodes.get(key),v=tr[s.id];if(!node||typeof v!=='string')throw Error('missing '+s.id+' '+key);
let sig=t=>JSON.stringify([t.match(/\{\{[^}]+\}\}/g)||[],(t.match(/\n/g)||[]).length]);if(sig(s.text)!==sig(v))throw Error('structure '+s.id);
if(node.text!==s.text)throw Error('source '+s.id);
edits.push([node.getStart(sf),node.end,JSON.stringify(v)]);records.push({stringId:s.id,identifier:s.identifier,source:s.text,translation:v})}
if(records.length!==Object.keys(tr).length)throw Error('count');
let out=raw;for(let [a,b,v] of edits.sort((a,b)=>b[0]-a[0]))out=out.slice(0,a)+v+out.slice(b);
fs.writeFileSync(p+'/reviewed-full-sv.ts',out);fs.writeFileSync(p+'/reviewed-changes.json',JSON.stringify(records,null,2)+'\n');
console.log('Validated',records.length)
