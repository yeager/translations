import fs from 'node:fs'
import {translate} from './i18n.mjs'
const data=JSON.parse(fs.readFileSync(new URL('./fixture.json',import.meta.url)))
globalThis.document={documentElement:{lang:'sv'},getElementById:()=>({textContent:JSON.stringify(data)})}
let leaves=0, tests=0, failures=[]
function walk(obj,path=[]){
 if(typeof obj==='string'){
  leaves++
  const key=path.join('.'),tokens=[...obj.matchAll(/%\{([^}]+)\}/g)].map(m=>m[1])
  const values=Object.fromEntries(tokens.map(t=>[t,t==='count'?2:'VALUE']))
  const got=translate(key,values);tests++
  if(got===key||/%\{[^}]+\}/.test(got))failures.push({key,got})
 }else if(obj&&typeof obj==='object'){
  if(typeof obj.one==='string'&&typeof obj.other==='string'){
   for(const count of [1,2]){
    const template=obj[count===1?'one':'other']
    const values=Object.fromEntries([...template.matchAll(/%\{([^}]+)\}/g)].map(m=>[m[1],m[1]==='count'?count:'VALUE']))
    values.count=count
    const got=translate(path.join('.'),values);tests++
    if(got===path.join('.')||/%\{[^}]+\}/.test(got))failures.push({key:path.join('.'),count,got})
   }
  }
  for(const [k,v] of Object.entries(obj))walk(v,[...path,k])
 }
}
walk(data)
const report={leaves,tests,failures}
fs.writeFileSync(new URL('./result.json',import.meta.url),JSON.stringify(report,null,2))
console.log(JSON.stringify({leaves,tests,failures:failures.length}))
