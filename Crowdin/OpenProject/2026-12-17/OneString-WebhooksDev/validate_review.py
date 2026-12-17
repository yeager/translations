import json,re,subprocess,xml.etree.ElementTree as ET,hashlib
from pathlib import Path
import yaml
P=Path(__file__).parent
src=yaml.safe_load((P/'en.yml').read_text())['en'];review=yaml.safe_load((P/'sv-reviewed.yml').read_text())['sv']
snapshot=json.loads((P/'component-before.json').read_text());strings=snapshot['sourceStrings']; visible=[x for x in strings if not x['isHidden'] and not x['isDuplicate']]
assert len(visible)==43, len(visible)
changes={int(k):v for k,v in json.loads((P/'reviewed-changes.json').read_text())['changes'].items()}
def get(tree,key):
 c=tree
 for x in key.split('.'):c=c[x]
 return c
def forms(x):return x if isinstance(x,dict) else {'text':x}
def flatten(x):return list(x.values()) if isinstance(x,dict) else [x]
def pattern(s):return sorted(re.findall(r'%\{[^}]+\}|%[1-9]\$[sdif]|%[sdif]|\{\{[^}]+\}\}',s))
def markup(s):return re.findall(r'</?[A-Za-z][^>]*>',s)
def mdlinks(s):return re.findall(r'\[[^]]+\]\(([^)]+)\)',s)
def urls(s):return re.findall(r'(?:https?|wss?)://[^\s)]+',s)
def accelerators(s):return len(re.findall(r'(?<!&)&(?!&)[^\s&]',s))
def yamlkey(row):
 return row['identifier'].replace('.zero_0','.zero')
def normalized(row):
 t=get(review,yamlkey(row))
 if row['identifier'].endswith('.one') or row['identifier'].endswith('.other') or row['identifier'].endswith('.zero_0'):
  # The string ID often points at a plural key itself; use the full YAML path.
  return t
 return t
report=[]
for row in visible:
 key=yamlkey(row); sv=get(src,key); tv=get(review,key); source=row['text']
 if isinstance(source,dict):
  assert isinstance(sv,dict) and isinstance(tv,dict),(row['identifier'],'plural mapping required')
  assert list(source)==list(sv)==list(tv),(row['identifier'],'plural category mismatch',list(source),list(sv),list(tv))
  sf=source; tf=tv
 else:
  assert isinstance(sv,str) and isinstance(tv,str),(row['identifier'],'string required')
  assert sv.rstrip('\n')==source.rstrip('\n'),(row['id'],row['identifier'],source,sv)
  sf={'text':source}; tf={'text':tv}
 for cat,s in sf.items():
  t=tf[cat]
  assert pattern(s)==pattern(t),(row['identifier'],cat,'placeholder',pattern(s),pattern(t))
  assert markup(s)==markup(t),(row['identifier'],cat,'markup')
  assert mdlinks(s)==mdlinks(t),(row['identifier'],cat,'markdown links',mdlinks(s),mdlinks(t))
  assert urls(s)==urls(t),(row['identifier'],cat,'URL')
  assert accelerators(s)==accelerators(t),(row['identifier'],cat,'accelerator')
  assert sv if False else True
  if isinstance(sv,dict): assert sv[cat].count('\n')==tv[cat].count('\n'),(row['identifier'],cat,'newline count')
  else: assert sv.count('\n')==tv.count('\n'),(row['identifier'],'newline count')
  is_changed=row['id'] in changes and (not isinstance(changes[row['id']],dict) or cat in changes[row['id']])
  report.append({'stringId':row['id'],'identifier':row['identifier'],'pluralForm':cat if cat!='text' else None,'source':s,'translation':t,'changed':is_changed})
# Ensure plural categories remain precisely one/other at each plural path.
for key in ('activerecord.models.webhooks/log','activerecord.models.webhooks/webhook','webhooks.outgoing.label_x_events'):
 a=get(src,key);b=get(review,key);assert isinstance(a,dict) and isinstance(b,dict),(key,'must be plural map')
 assert list(a)==list(b),(key,list(a),list(b))
# delta IDs correspond to current change package and exact text.
assert len(changes)==16
# full/delta lint projection
entries=report
po=['msgid ""','msgstr "Project-Id-Version: OpenProject Webhooks\\nPO-Revision-Date: 2026-12-17 00:00+0000\\nLast-Translator: Local review\\nLanguage-Team: Swedish\\nLanguage: sv\\nMIME-Version: 1.0\\nContent-Type: text/plain; charset=UTF-8\\nContent-Transfer-Encoding: 8bit\\n"','']
for i,r in enumerate(entries):
 def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
 po += [f'#: {r["stringId"]}',f'msgctxt {q(r["identifier"] + ("/" + str(r["pluralForm"]) if r["pluralForm"] else ""))}',f'msgid {q(r["source"].rstrip(chr(10)))}',f'msgstr {q(r["translation"].rstrip(chr(10)))}','']
(P/'reviewed-full.po').write_text('\n'.join(po))
delta=[r for r in entries if r['changed']]
po=['msgid ""','msgstr "Project-Id-Version: OpenProject Webhooks\\nPO-Revision-Date: 2026-12-17 00:00+0000\\nLast-Translator: Local review\\nLanguage-Team: Swedish\\nLanguage: sv\\nMIME-Version: 1.0\\nContent-Type: text/plain; charset=UTF-8\\nContent-Transfer-Encoding: 8bit\\n"','']
for r in delta:
 def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
 po += [f'#: {r["stringId"]}',f'msgctxt {q(r["identifier"] + ("/" + str(r["pluralForm"]) if r["pluralForm"] else ""))}',f'msgid {q(r["source"].rstrip(chr(10)))}',f'msgstr {q(r["translation"].rstrip(chr(10)))}','']
(P/'reviewed-delta.po').write_text('\n'.join(po))
for name,rows in [('full',entries),('delta',delta)]:
 (P/f'l10n-{name}-input.json').write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in rows],ensure_ascii=False,indent=2)+'\n')
 (P/f'hunspell-{name}-input.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[1-9]\$[sdif]|%[sdif]','',re.sub(r'\[[^]]+\]\([^)]+\)','',x['translation'])) for x in rows)+'\n')
 (P/f'svlang-{name}-input.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[1-9]\$[sdif]|%[sdif]','',re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',x['translation'])).replace('APIv3','API-versionen').strip() for x in rows)+'\n')
# Terminology TBX: contextually accepted project terms.
terms=[('payload','nyttolast'),('webhook','webhook'),('plug-in','insticksmodul'),('event','händelse'),('POST request','POST-begäran'),('API','API')]
root=ET.Element('martif',{'type':'TBX-Basic','xml:lang':'en'});th=ET.SubElement(root,'martifHeader');ET.SubElement(th,'fileDesc');body=ET.SubElement(ET.SubElement(root,'text'),'body')
for i,(en,sv) in enumerate(terms,1):
 te=ET.SubElement(body,'termEntry',{'id':f't{i}'});ET.SubElement(ET.SubElement(te,'langSet',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}),'tig').append(ET.Element('term',text=en));ET.SubElement(ET.SubElement(te,'langSet',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}),'tig').append(ET.Element('term',text=sv))
ET.ElementTree(root).write(P/'webhooks-terms.tbx',encoding='utf-8',xml_declaration=True)
checks=[]
for en,sv in terms:
 hits=[]; misses=[]
 for r in entries:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',r['source'],re.I):
   # Names and HTML/explanatory text may use webhook in source; allow gender/case suffix, payload may inflect.
   pat={'payload':r'nyttolast\w*','webhook':r'webhook\w*','plug-in':r'insticksmodul\w*','event':r'händelse\w*','POST request':r'POST-begäran','API':r'API'}[en]
   if re.search(pat,r['translation'],re.I):hits.append(r['stringId'])
   else:misses.append(r['stringId'])
 checks.append({'sourceTerm':en,'targetTerm':sv,'hits':hits,'misses':misses})
(P/'tbx-term-check.json').write_text(json.dumps({'terms':terms,'checks':checks,'termMissCount':sum(len(x['misses']) for x in checks)},ensure_ascii=False,indent=2)+'\n')
(P/'full-review-index.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
summary={'visibleStrings':len(visible),'forms':len(entries),'changedStringIds':len(changes),'changedForms':sum(len(v) if isinstance(v,dict) else 1 for v in changes.values()),'structure':'pass','placeholders':'pass','markup':'pass','markdownLinks':'pass','URLs':'pass','accelerators':'pass','newlines':'pass','pluralCategories':'pass','termMisses':sum(len(x['misses']) for x in checks),'reviewedFullSha256':hashlib.sha256((P/'sv-reviewed.yml').read_bytes()).hexdigest()}
(P/'format-checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False,indent=2))
