const fs=require('node:fs'),path=require('node:path');
const compiler=require(require.resolve('@intlify/message-compiler',{paths:[process.env.NODE_MODULES_ROOT]}));
const root=__dirname,old=path.join(root,'..','comfyui-sv-final-main-20261230');
function flat(x,p=[]){return x&&typeof x==='object'&&!Array.isArray(x)?Object.entries(x).flatMap(([k,v])=>flat(v,[...p,k])):[[p,x]]}
function check(file){
 const data=JSON.parse(fs.readFileSync(file,'utf8'));let errors=[];
 for(const [key,value] of flat(data))if(typeof value==='string'){
  try{compiler.baseCompile(value,{onError:e=>errors.push({key:key.join('.'),error:e.message})})}
  catch(e){errors.push({key:key.join('.'),error:e.message})}
 }
 return errors;
}
for(const name of ['main','settings','commands','nodeDefs']){
 const current=check(path.join(root,'sv-'+name+'.json'));
 const baseline=check(name==='nodeDefs'?path.join(old,'upstream','pr-sv-nodeDefs.json'):name==='main'?path.join(old,'sv-main.json'):path.join(root,'sv-'+name+'.json'));
 const previous=new Set(baseline.map(x=>JSON.stringify(x)));
 const introduced=current.filter(x=>!previous.has(JSON.stringify(x)));
 console.log(JSON.stringify({name,baseline:baseline.length,current:current.length,introduced:introduced.length,examples:introduced.slice(0,5)}));
 if(introduced.length)process.exitCode=1;
}
