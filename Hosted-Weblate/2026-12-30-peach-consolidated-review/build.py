from pathlib import Path
import collections,json,re,polib
root=Path(__file__).resolve().parent
workspace=root.parent
components=['catalog','manage','server','dev']
token=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
report={}; delta=[]; skipped=[]
qa=polib.POFile()
qa.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
out=root/'candidates';out.mkdir(exist_ok=True)
for component in components:
 en=dict(flat(json.loads((root/f'sources/{component}/en.json').read_text())))
 sv=dict(flat(json.loads((root/f'sources/{component}/sv.json').read_text())))
 live=polib.pofile(str(root/f'sources/{component}/snapshot.po'))
 counts=collections.Counter()
 for entry in live:
  key=entry.msgctxt
  resolved=key if key in en else key+'_other' if key and key+'_other' in en else None
  if not resolved or resolved not in sv:
   skipped.append({'component':component,'key':key,'reason':'unmapped'});counts['unmapped']+=1;continue
  if resolved!=key:
   skipped.append({'component':component,'key':key,'reason':'plural variants require separate handling','one':sv.get(key+'_one'),'other':sv[resolved]});counts['plural_skipped']+=1;continue
  value=sv[resolved]
  if entry.msgstr==value:counts['unchanged']+=1;continue
  if (entry.msgid.startswith('\n'),entry.msgid.endswith('\n')) != (value.startswith('\n'),value.endswith('\n')):
   skipped.append({'component':component,'key':key,'reason':'newline boundary mismatch'});counts['newline_skipped']+=1;continue
  if collections.Counter(token.findall(en[resolved]))!=collections.Counter(token.findall(value)):
   skipped.append({'component':component,'key':key,'reason':'placeholder mismatch'});counts['skipped']+=1;continue
  patterns=[r'`[^`]+?`',r'(?<![\w-])--[a-z][a-z0-9-]*',r'https?://[^\s)<>]+',r'</?[A-Za-z][^>]*>']
  if any(collections.Counter(re.findall(pattern,en[resolved])) != collections.Counter(re.findall(pattern,value)) for pattern in patterns):
   skipped.append({'component':component,'key':key,'reason':'code, flag, URL or HTML mismatch'});counts['format_skipped']+=1;continue
  if entry.fuzzy or entry.obsolete:
   skipped.append({'component':component,'key':key,'reason':'fuzzy or obsolete'});counts['skipped']+=1;continue
  delta.append({'component':component,'key':key,'source_english':en[resolved],'before':entry.msgstr,'after':value})
  qa.append(polib.POEntry(msgctxt=component+'.'+key,msgid=en[resolved],msgstr=value))
  entry.msgstr=value;counts['proposed']+=1
 live.save(str(out/(component+'.po')))
 report[component]=dict(counts)
qa.save(str(root/'review.po'))
(root/'text.txt').write_text('\n'.join(x['after'] for x in delta)+'\n')
for name,value in [('summary',report),('delta',delta),('skipped',skipped)]:
 (root/(name+'.json')).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
