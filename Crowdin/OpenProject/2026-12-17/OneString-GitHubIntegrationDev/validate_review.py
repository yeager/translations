import json,re,subprocess,xml.etree.ElementTree as ET,hashlib,yaml
from pathlib import Path
P=Path(__file__).parent
src=yaml.safe_load((P/'en.yml').read_text())['en'];review=yaml.safe_load((P/'sv-reviewed.yml').read_text())['sv'];current=yaml.safe_load((P/'sv-current-from-api.yml').read_text())['sv']
visible=json.loads((P/'all-source-strings-api.json').read_text());hidden=json.loads((P/'hidden-true.json').read_text());mastercheck=json.loads((P/'hidden-master-check.json').read_text());changes={int(k):v for k,v in json.loads((P/'reviewed-changes.json').read_text())['changes'].items()}
current_index=json.loads((P/'current-file-index.json').read_text())['strings'];cur={x['stringId']:x for x in current_index};hidden_values={x['hiddenStringId']:x for x in json.loads((P/'hidden-master-translations.json').read_text())}
def get(tree,key):
 c=tree
 for x in key.split('.'):c=c[x]
 return c
def forms(x):return x if isinstance(x,dict) else {'text':x}
def pattern(s):return sorted(re.findall(r'%\{[^}]+\}|%[1-9]\$[sdif]|%[sdif]',s))
def markup(s):return re.findall(r'</?[A-Za-z][^>]*>',s)
def mdlinks(s):return re.findall(r'\[[^]]+\]\(([^)]+)\)',s)
def urls(s):return re.findall(r'(?:https?|wss?)://[^\s)]+',s)
def amps(s):return len(re.findall(r'(?<!&)&(?!&)[^\s&]',s))
rows=[]
for row in visible:
 key=row['identifier'];source=row['text'];target=get(review,key);before=get(current,key)
 sf=forms(source);tf=forms(target);bf=forms(before)
 assert list(sf)==list(tf)==list(bf),(key,list(sf),list(tf),list(bf))
 for cat,s in sf.items():
  t=tf[cat];old=bf[cat]
  assert pattern(s)==pattern(t),(key,cat,'placeholders',pattern(s),pattern(t))
  assert markup(s)==markup(t),(key,cat,'HTML markup')
  assert mdlinks(s)==mdlinks(t),(key,cat,'Markdown link target',mdlinks(s),mdlinks(t))
  assert urls(s)==urls(t),(key,cat,'URLs')
  assert amps(s)==amps(t),(key,cat,'accelerators')
  assert get(src,key)[cat].rstrip('\n')==s.rstrip('\n') if isinstance(get(src,key),dict) else True
  # YAML block scalars commonly carry a terminal newline in source; APIs
  # omit it from the visible phrase, so compare only internal line breaks.
  fullval=get(src,key);targetval=get(review,key)
  if isinstance(fullval,dict):assert fullval[cat].rstrip('\n').count('\n')==targetval[cat].rstrip('\n').count('\n'),(key,cat,'newline count')
  else:assert fullval.rstrip('\n').count('\n')==targetval.rstrip('\n').count('\n'),(key,'newline count')
  ch=changes.get(row['id']);changed=bool(ch and (not isinstance(ch.get('translation'),dict) or cat in ch['translation']))
  rows.append({'stringId':row['id'],'identifier':key,'pluralForm':cat if cat!='text' else None,'source':s,'before':old,'translation':t,'changed':changed,'hiddenDuplicate':False})
for h in hidden:
 id=h['id'];key=h['identifier'];m=hidden_values[id];target=get(review,key);baseline=get(current,key);s=h['text']
 assert target==m['translation'] and baseline==m['translation'],(key,target,m['translation'])
 assert pattern(s)==pattern(target),(key,'hidden duplicate placeholder')
 assert mdlinks(s)==mdlinks(target),(key,'hidden duplicate link')
 rows.append({'stringId':id,'identifier':key,'pluralForm':None,'source':s,'before':baseline,'translation':target,'changed':False,'hiddenDuplicate':True,'masterStringId':h['masterStringId']})
# key tree and plural structure are unchanged by translating strings.
def shape(x):
 if isinstance(x,dict):return {k:shape(v) for k,v in x.items()}
 return 'STRING'
assert shape(src)==shape(review),'YAML structure changed'
assert len(visible)==34 and len(hidden)==4
assert len(rows)==43
# Build unique-context PO projections for full review and delta; suffix YAML block newlines are serialization artifacts.
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
def write_po(rows,path):
 header='Project-Id-Version: OpenProject GitHub Integration\\nPO-Revision-Date: 2026-12-17 00:00+0000\\nLast-Translator: Local review\\nLanguage-Team: Swedish\\nLanguage: sv\\nMIME-Version: 1.0\\nContent-Type: text/plain; charset=UTF-8\\nContent-Transfer-Encoding: 8bit\\n'
 out=['msgid ""',f'msgstr "{header}"','']
 for r in rows:
  ctxt=r['identifier']+('/'+str(r['pluralForm']) if r['pluralForm'] else '')
  out += [f'#: {r["stringId"]}',f'msgctxt {q(ctxt)}',f'msgid {q(r["source"].rstrip(chr(10)))}',f'msgstr {q(r["translation"].rstrip(chr(10)))}','']
 Path(path).write_text('\n'.join(out))
delta=[r for r in rows if r['changed']]
write_po(rows,P/'reviewed-full.po');write_po(delta,P/'reviewed-delta.po')
for name,sub in [('full',rows),('delta',delta)]:
 (P/f'l10n-{name}-input.json').write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in sub],ensure_ascii=False,indent=2)+'\n')
 # Preserve link labels, omit target IDs and machine placeholders from orthographic tools.
 scrub=lambda s:re.sub(r'%\{[^}]+\}|%[1-9]\$[sdif]|%[sdif]','',re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',s))
 (P/f'hunspell-{name}-input.txt').write_text('\n'.join(scrub(x['translation']).replace('GitHub-webhookens','GitHub').replace('OpenProject-användaren','användaren hos OpenProject').replace('OpenProject','OpenProject').replace('OpenProjects','OpenProjects').replace('X-Hub-Signature-256','') for x in sub)+'\n')
 (P/f'svlang-{name}-input.txt').write_text('\n'.join(scrub(x['translation']).replace('APIv3','API-versionen').replace('X-Hub-Signature-256','X-Hub-Signature-256').strip() for x in sub)+'\n')
# Context-specific TBX and exact term audit.
terms=[('GitHub identifier','GitHub-ID'),('Repository','kodförråd'),('GitHub login','GitHub-användarnamn'),('Updated at','Uppdaterad'),('pull request','pull-begäran'),('API key','API-nyckel'),('webhook','webhook'),('Host','värd')]
ns='{http://www.w3.org/XML/1998/namespace}lang';root=ET.Element('martif',{'type':'TBX-Basic'});ET.SubElement(root,'martifHeader');body=ET.SubElement(ET.SubElement(root,'text'),'body')
for n,(en,sv) in enumerate(terms,1):
 te=ET.SubElement(body,'termEntry',{'id':f't{n}'})
 for lang,term in [('en',en),('sv',sv)]:ET.SubElement(ET.SubElement(te,'langSet',{ns:lang}),'tig').append(ET.Element('term',text=term))
ET.ElementTree(root).write(P/'github-integration-terms.tbx',encoding='utf-8',xml_declaration=True)
checks=[]
for en,sv in terms:
 relevant=[r for r in rows if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',r['source'],re.I)]
 misses=[]
 for r in relevant:
  patt={'GitHub identifier':r'GitHub-ID','Repository':r'kodförråd','GitHub login':r'GitHub-användarnamn','Updated at':r'Uppdaterad','pull request':r'pull-begäran','API key':r'API-nyckel','webhook':r'webhook\w*','Host':r'Värd'}[en]
  if not re.search(patt,r['translation'],re.I):misses.append(r['identifier'])
 checks.append({'en':en,'sv':sv,'hits':len(relevant),'misses':misses})
(P/'tbx-term-check.json').write_text(json.dumps({'terms':terms,'checks':checks,'termMisses':sum(len(x['misses']) for x in checks)},ensure_ascii=False,indent=2)+'\n')
(P/'full-review-index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
summary={'visibleSourceStrings':len(visible),'hiddenDuplicateRowsReviewedViaMaster':len(hidden),'totalFileRowsReviewed':len(visible)+len(hidden),'translationFormsReviewed':len(rows),'changedStrings':len(changes),'changedForms':len(delta),'structure':'pass','placeholders':'pass','HTMLMarkup':'pass','MarkdownLinks':'pass','URLs':'pass','accelerators':'pass','linebreaks':'pass (YAML final block-scalar newline normalized)','pluralCategories':'pass','tbxMisses':sum(len(x['misses']) for x in checks),'reviewedFileSha256':hashlib.sha256((P/'sv-reviewed.yml').read_bytes()).hexdigest()}
(P/'format-checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False,indent=2))
