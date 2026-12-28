import { FluentBundle, FluentResource } from '@fluent/bundle';
import { parse } from '@fluent/syntax';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(process.argv[2] ?? '');
const out = resolve(process.argv[3] ?? '/tmp/luft-runtime-results');
const components = JSON.parse(readFileSync(join(root, 'packages/i18n/components.json'), 'utf8'));
const manifest = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), 'supplements/manifest.json'), 'utf8'));
const groups = new Map();
for (const component of components) {
  const group = groups.get(component.bundle) ?? [];
  group.push(component.mask);
  groups.set(component.bundle, group);
}
const registered = new Set(components.map(c => c.mask.replace('*', 'en')));
for (const path of Object.values(manifest)) {
  if (!registered.has(path)) groups.set(path, [path.replace('/en/', '/*/')]);
}
function selectors(node, result = []) {
  if (!node || typeof node !== 'object') return result;
  if (node.type === 'SelectExpression' && node.selector.type === 'VariableReference') {
    for (const variant of node.variants) {
      const k=variant.key;
      const value=k.type === 'NumberLiteral' ? Number(k.value) :
        k.name === 'one' ? 1 : k.name === 'other' ? 2 : k.name;
      result.push([node.selector.id.name,value]);
    }
  }
  for (const [key,value] of Object.entries(node)) if (key !== 'span') {
    if (Array.isArray(value)) for (const item of value) selectors(item,result);
    else selectors(value,result);
  }
  return result;
}
const findings = [];
const counts = { groups: groups.size, patterns: 0, renders: 0, sourceErrors: 0, swedishErrors: 0 };
for (const [group, masks] of groups) {
  const bundles = {};
  const files = {};
  for (const locale of ['en', 'sv']) {
    const bundle = new FluentBundle(locale, { useIsolating: false });
    files[locale] = [];
    for (const mask of masks) {
      const file = mask.replace('*', locale);
      let text;
      try { text = readFileSync(join(root, file), 'utf8'); }
      catch { text = readFileSync(join(root, mask.replace('*', 'en')), 'utf8'); }
      const resource = new FluentResource(text);
      const errors = bundle.addResource(resource);
      for (const error of errors) findings.push({group, locale, file, stage:'add', error:String(error)});
      const variables = [...new Set([...text.matchAll(/\$([a-zA-Z][\w-]*)/g)].map(m=>m[1]))];
      const ids = [...text.matchAll(/^([a-zA-Z][\w-]*)\s*=/gm)].map(m=>m[1]);
      const syntax = new Map(parse(text, {withSpans:false}).body.filter(x=>x.type==='Message').map(x=>[x.id.name,x]));
      files[locale].push({file, variables, ids, syntax});
    }
    bundles[locale] = bundle;
  }
  for (let i=0;i<files.en.length;i++) {
    const en=files.en[i], sv=files.sv[i];
    for (const id of en.ids) {
      const source=bundles.en.getMessage(id), target=bundles.sv.getMessage(id);
      if (!source || !target) {findings.push({group,id,stage:'missing'});continue;}
      const attributes = [null,...Object.keys(source.attributes)];
      for (const attribute of attributes) {
        const a=attribute ? source.attributes[attribute] : source.value;
        const b=attribute ? target.attributes[attribute] : target.value;
        if (!a) continue;
        if (!b) {findings.push({group,id,attribute,stage:'missing-pattern'});continue;}
        counts.patterns++;
        const samples = [1,2, ...selectors(en.syntax.get(id)).map(([name,value])=>({name,value}))];
        for (const sample of samples) {
          const args=Object.fromEntries([...new Set([...en.variables,...sv.variables])].map(v=>[v,typeof sample==='number' ? sample : 2]));
          if (typeof sample === 'object') args[sample.name]=sample.value;
          const errors={en:[],sv:[]};
          bundles.en.formatPattern(a,args,errors.en);
          bundles.sv.formatPattern(b,args,errors.sv);
          counts.renders++;
          counts.sourceErrors+=errors.en.length;counts.swedishErrors+=errors.sv.length;
          if(errors.en.length || errors.sv.length)
            findings.push({group,id,attribute,sample,en:errors.en.map(String),sv:errors.sv.map(String)});
        }
      }
    }
  }
}
mkdirSync(out,{recursive:true});
writeFileSync(join(out,'findings.json'),JSON.stringify(findings,null,2)+'\n');
writeFileSync(join(out,'summary.json'),JSON.stringify(counts,null,2)+'\n');
console.log(JSON.stringify(counts));

if (findings.length) process.exitCode = 1;
