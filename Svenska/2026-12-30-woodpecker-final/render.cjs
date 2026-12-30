const fs=require('node:fs');
const {createI18n}=require(require.resolve('vue-i18n',{paths:[process.env.NODE_MODULES_ROOT]}));
const sv=JSON.parse(fs.readFileSync(__dirname+'/sv.json','utf8')), en=JSON.parse(fs.readFileSync(__dirname+'/en.json','utf8'));
const warnings=[],errors=[];const warn=console.warn;console.warn=(...v)=>warnings.push(v.join(' '));
const i=createI18n({legacy:false,locale:'sv',messages:{sv},missingWarn:true});let count=0;
function walk(d,p=[]){for(const [k,v] of Object.entries(d)){const path=[...p,k];if(v&&typeof v==='object')walk(v,path);else if(typeof v==='string'){
 const key=path.join('.');let s=en;for(const x of path)s=s[x];const names=[...s.matchAll(/\{([\w.:-]+)\}/g)].map(m=>m[1]);let args={};for(const n of names)args[n]='TEST';
 try{const result=i.global.t(key,args);if(!result||result===key)errors.push(key);count++;}catch(e){errors.push(key+': '+e.message)}
}}}walk(sv);console.warn=warn;
fs.writeFileSync(__dirname+'/render.json',JSON.stringify({count,errors,warnings},null,2)+'\n');console.log({count,errors:errors.length,warnings:warnings.length});if(errors.length)process.exitCode=1;
