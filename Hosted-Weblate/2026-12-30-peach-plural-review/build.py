from pathlib import Path
import collections,json,re,polib
root=Path(__file__).resolve().parent
base=root/'inputs'
sk=json.loads((base/'skipped.json').read_text())
token=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
fix={
 ('catalog','entityPage.sampleCount','other'):'{{count, number}} prov',
 ('manage','taste.bookmarkCount','other'):'{{count, number}} bokmärken',
}
pairs=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in ['catalog','manage','server','dev']:
 en=dict(flat(json.loads((base/f'sources/{c}/en.json').read_text())))
 for item in sk:
  if item['component']!=c or item['reason']!='plural variants require separate handling':continue
  k=item['key']; row={'component':c,'key':k}
  for form in ['one','other']:
   src=en[k+'_'+form]
   target=fix.get((c,k,form),item[form])
   assert isinstance(target,str) and target,(c,k,form)
   assert collections.Counter(token.findall(src))==collections.Counter(token.findall(target)),(c,k,form)
   for pattern in [r'`[^`]+?`',r'(?<![\w-])--[a-z][a-z0-9-]*',r'https?://[^\s)<>]+',r'</?[A-Za-z][^>]*>']:
    assert collections.Counter(re.findall(pattern,src))==collections.Counter(re.findall(pattern,target)),(c,k,form,pattern)
   row[form]={'source':src,'swedish':target}
   po.append(polib.POEntry(msgctxt=c+'.'+k+'_'+form,msgid=src,msgstr=target))
  pairs.append(row)
assert len(pairs)==220
(root/'pairs.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2)+'\n')
po.save(str(root/'review.po'))
(root/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
print(f'{len(pairs)} plural pairs checked')
