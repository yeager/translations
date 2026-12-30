import polib, pathlib, json, re, collections
p=pathlib.Path(__file__).resolve().parent
base=p.parent/'weblate-sv-batch-20261228/fdroid-missing-sv-20261229'
catalog=polib.pofile(str(p/'base.po'))
changes=[]
for line in (p/'part46.tsv').read_text().splitlines():
 i,t=line.split('|',1);i=int(i);t=t.replace('\\n','\n')
 e=catalog[i];t=t.rstrip()+('\n' if e.msgid.endswith('\n') else '')
 if e.msgstr!=t:
  changes.append({'index':i,'source':e.msgid,'before':e.msgstr,'after':t})
  e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy']
for i, old, new in json.loads((p/'corrections.json').read_text()):
 e=catalog[i]
 assert e.msgstr==old,(i,e.msgstr)
 changes.append({'index':i,'source':e.msgid,'before':old,'after':new})
 e.msgstr=new
catalog.save(str(p/'website-docs.sv.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in catalog)+'\n')
issues=[]
for i,e in enumerate(catalog):
 for name,pattern in [('url',r'https?://[^\s)>]+'),('inline-code',r'`[^`\n]+`'),('liquid',r'\{[:{%][^}]*\}'),('html',r'</?[A-Za-z][^>]*>')]:
  a=collections.Counter(re.findall(pattern,e.msgid));b=collections.Counter(re.findall(pattern,e.msgstr))
  if a!=b:issues.append({'index':i,'type':name,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
(p/'structure.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('entries',len(catalog),'changed',len(changes),'structural flags',len(issues))
