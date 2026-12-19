import json,xml.etree.ElementTree as ET,collections
from pathlib import Path
D=Path(__file__).parent
x=json.loads((D/'component-before.json').read_text());visible=x['missingStrings'];current=x['translationsByStringId']
approved_ids={a['translationId'] for a in json.loads((D/'approvals-before.json').read_text())}
byid={t['stringId']:t for t in current}
root=ET.parse(D/'source-release-en.ts').getroot();messages=[]
for context in root.findall('context'):
 name=context.findtext('name') or ''
 for m in context.findall('message'):
  source=m.findtext('source') or '';translation=m.find('translation');forms=[]
  if translation is not None:
   forms=[f.text or '' for f in translation.findall('numerusform')]
  loc=m.find('location')
  messages.append({'context':name,'source':source,'translation':translation.text if translation is not None and not forms else None,'pluralSourceForms':forms,'location':{'filename':loc.get('filename'),'line':loc.get('line')} if loc is not None else None,'messageType':m.get('type')})
by_source=collections.defaultdict(list)
for m in messages:by_source[m['source']].append(m)
entries=[];untranslated=[];needs_review=[];unmatched=[]
for s in visible:
 t=byid.get(s['id']);forms=None
 if t and 'plurals' in t:forms={p['pluralForm']:p['text'] for p in t['plurals']}
 translation_ids=([p.get('translationId') for p in t.get('plurals',[])] if t and forms else ([t.get('translationId')] if t else []))
 item={'stringId':s['id'],'revision':s['revision'],'source':s['text'],'context':s.get('context'),'identifier':s.get('identifier'),'hasPlurals':s.get('hasPlurals',False),'isIcu':s.get('isIcu',False),'translation':t.get('text') if t and 'text' in t else None,'pluralTranslations':forms,'matchRate':t.get('matchRate') if t else None,'matchType':t.get('matchType') if t else None,'provider':t.get('provider') if t else None,'qaIssuesStatus':t.get('qaIssuesStatus') if t else None,'translationId':t.get('translationId') if t else None,'translationIds':translation_ids,'isApproved':any(i in approved_ids for i in translation_ids),'tsMessages':[]}
 source_values=list(s['text'].values()) if isinstance(s['text'],dict) else [s['text']]
 for value in dict.fromkeys(source_values):item['tsMessages'].extend(by_source.get(value,[]))
 if not item['tsMessages']:unmatched.append({'stringId':s['id'],'source':s['text'],'context':s.get('context')})
 entries.append(item)
 if not t:untranslated.append(item)
 elif t.get('matchType')=='fuzzy' or t.get('qaIssuesStatus')=='failed':needs_review.append(item)
out={'phrases':len(visible),'sourceMessages':len(messages),'uniqueSourceTexts':len(by_source),'untranslated':len(untranslated),'existingTranslations':len(byid),'fuzzyOrQAFailed':len(needs_review),'unmatchedApiSources':len(unmatched),'pluralPhrases':sum(e['hasPlurals'] for e in entries),'entries':entries}
(D/'catalog.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(D/'untranslated-review-queue.json').write_text(json.dumps(untranslated,ensure_ascii=False,indent=2)+'\n')
(D/'existing-quality-review-queue.json').write_text(json.dumps(needs_review,ensure_ascii=False,indent=2)+'\n')
(D/'source-ts-match-audit.json').write_text(json.dumps({'messageCount':len(messages),'uniqueSourceTexts':len(by_source),'apiVisibleCount':len(visible),'unmatched':unmatched},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='entries'},ensure_ascii=False))
print('match types:',json.dumps(dict(collections.Counter(e['matchType'] for e in entries if e['translation'] is not None)),ensure_ascii=False))
print('QA statuses:',json.dumps(dict(collections.Counter(e['qaIssuesStatus'] for e in entries if e['translation'] is not None)),ensure_ascii=False))
