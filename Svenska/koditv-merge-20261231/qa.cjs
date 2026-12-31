const fs=require('fs'),path=require('path'),assert=require('assert');
const tools='/tmp/koditv-qa-tools/node_modules/';
const ts=require(tools+'typescript'),astro=require(tools+'@astrojs/compiler');
const root=path.resolve(__dirname,'../koditv-merge-work-20261231');
const refs=JSON.parse(fs.readFileSync(path.join(__dirname,'refs.json')));
(async()=>{
 let tsCount=0,astroCount=0;
 for(const [i,name] of refs.paths.entries()){
  const source=fs.readFileSync(path.join(root,String(i),'merged'),'utf8');
  assert(!/^(<<<<<<< |=======|>>>>>>> )/m.test(source),name);
  if(name.endsWith('.tsx')||name.endsWith('.ts')){
   const r=ts.createSourceFile(name,source,ts.ScriptTarget.Latest,true,name.endsWith('.tsx')?ts.ScriptKind.TSX:ts.ScriptKind.TS);
   assert.equal((r.parseDiagnostics||[]).length,0,JSON.stringify(r.parseDiagnostics));tsCount++;
  }
  if(name.endsWith('.astro')){
   const r=await astro.transform(source,{filename:name});
   assert.equal((r.parseDiagnostics||[]).filter(d=>d.severity===1).length,0,JSON.stringify(r.parseDiagnostics));astroCount++;
  }
 }
 const source=fs.readFileSync(path.join(root,'5','merged'),'utf8');
 const js=ts.transpileModule(source,{compilerOptions:{module:ts.ModuleKind.CommonJS}}).outputText;
 const mod={exports:{}};new Function('exports','module',js)(mod.exports,mod);
 const {localizePath,switchLocalePath,getMessages}=mod.exports;
 for(const p of ['/','/blog','/addons/omega','/download/test']){
  const sv=localizePath(p,'sv');
  assert.equal(switchLocalePath(sv,'en'),p);
  assert.equal(switchLocalePath(sv+'?x=1#section','en'),p+'?x=1#section');
  assert.equal(switchLocalePath(p,'sv'),sv);
 }
 assert.equal(getMessages('sv').navigation.news,'Nyheter');
 console.log(JSON.stringify({typescript:tsCount,astro:astroCount,routeCases:12},null,2));
})().catch(e=>{console.error(e);process.exit(1)});
