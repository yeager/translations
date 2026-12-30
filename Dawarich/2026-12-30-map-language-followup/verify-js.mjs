import fs from 'node:fs'
import { pathToFileURL } from 'node:url'
const data=JSON.parse(fs.readFileSync(process.argv[2],'utf8'))
globalThis.document={
 documentElement:{lang:'sv'},
 getElementById:id=>id==='i18n-translations'?{textContent:JSON.stringify(data)}:null
}
const {translate}=await import(pathToFileURL(process.argv[3]).href)
let checked=0,plural=0
const errors=[]
function check(key,value,count) {
 const values=Object.fromEntries([...value.matchAll(/%\{([^}]+)\}/g)].map(m=>[m[1], 'test-'+m[1]]))
 if(count!==undefined) values.count=count
 const expected=value.replace(/%\{([^}]+)\}/g,(_,name)=>values[name]??`%{${name}}`)
 const actual=translate(key,values)
 checked++
 if(actual!==expected)errors.push({key,count,expected,actual})
}
function walk(value,key='') {
 if(typeof value==='string')check(key,value)
 else if(value && typeof value==='object' && !Array.isArray(value)) {
  if(typeof value.one==='string' && typeof value.other==='string') {
   for(const count of [0,1,2,1000]) {
    const category=new Intl.PluralRules('sv').select(count)
    check(key,value[category]??value.other,count)
    plural++
   }
  } else for(const [k,v] of Object.entries(value))walk(v,key?`${key}.${k}`:k)
 }
}
walk(data)
console.log(JSON.stringify({node:process.version,checked,plural,errors},null,2))
process.exitCode=errors.length?1:0
