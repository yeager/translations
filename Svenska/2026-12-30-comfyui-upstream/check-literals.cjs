const fs=require('node:fs');
const {createI18n}=require(require.resolve('vue-i18n',{paths:[process.env.NODE_MODULES_ROOT]}));
const changes=JSON.parse(fs.readFileSync(__dirname+'/changes.json','utf8')).filter(x=>x.method==='escape literal Vue characters');
for(const x of changes){
 const i=createI18n({legacy:false,locale:'sv',messages:{sv:{test:x.sv}}});
 if(i.global.t('test')!==x.before)throw Error('Rendered text differs for '+x.key);
}
console.log('Verified literal rendering for '+changes.length+' messages');
