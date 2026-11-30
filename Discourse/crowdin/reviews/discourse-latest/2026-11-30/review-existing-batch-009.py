import json,re
from pathlib import Path
import polib
B=Path('reviews/discourse-latest/2026-11-30');items=json.loads((B/'currently-translated-new-strings.json').read_text())
corrections={279278:'Länken har kopierats',279286:'Sekretess',279334:'Anslutna',279336:'Inte anslutna'}
rows=[]
for s in items:
 t=next((x for x in s['translations'] if x.get('text')),None)
 if not t:raise SystemExit('missing pretranslation '+str(s['id']))
 target=corrections.get(s['id'],t['text'])
 rows.append({'stringId':s['id'],'fileId':s['fileId'],'languageId':'sv','source':s['text'],'identifier':s.get('identifier'),'context':s.get('context'),'currentTarget':t['text'],'provider':t.get('provider'),'isPreTranslated':t.get('isPreTranslated'),'reviewedTarget':target,'decision':'correction' if s['id'] in corrections else 'retain','reason':{'279278':'Use a complete natural Swedish toast instead of a verbless fragment.','279286':'This is access control for a channel; “Sekretess” matches the related title “Sekretess för …” better than the privacy/data-protection sense of “Integritet”.','279334':'Use Swedish presence wording in the member-list heading.','279336':'Use Swedish presence wording in the member-list heading.'}.get(str(s['id']),'Reviewed against the source context and established Discourse terminology; the Swedish term is accurate and usable.')})
(B/'batch-009-existing-decisions.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
forms=json.load(open(B/'batch-009-proposed.json'))
for r in rows:
 if r['decision']=='correction': forms.append({'stringId':r['stringId'],'fileId':r['fileId'],'languageId':'sv','source':r['source'],'identifier':r['identifier'],'context':r['context'],'text':r['reviewedTarget'],'decision':'correction','pluralCategoryName':None})
(B/'batch-009-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse Core latest','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgctxt=str(r['stringId']),msgid=r['source'],msgstr=r['reviewedTarget']);e.tcomment=r.get('identifier') or '';e.comment=r.get('context') or '';po.append(e)
po.save(str(B/'batch-009-existing-reviewed.po'))
(B/'batch-009-existing-sv-only.txt').write_text('\n'.join(r['reviewedTarget'] for r in rows)+'\n')
pat=re.compile(r'%(?:\{[^}]+\}|[1-9]\$[a-zA-Z])|\$\{[^}]+\}|\{\{[^}]+\}\}')
errors=[]
for r in rows:
 if sorted(pat.findall(r['source']))!=sorted(pat.findall(r['reviewedTarget'])):errors.append([r['stringId'],'placeholder'])
 if 'plugin' in r['reviewedTarget'].lower():errors.append([r['stringId'],'banned plugin'])
 if re.search(r'(.)\1\1',r['reviewedTarget'],re.I):errors.append([r['stringId'],'triple-letter'])
checks={'reviewedPretranslated':len(rows),'retained':sum(r['decision']=='retain' for r in rows),'corrections':sum(r['decision']=='correction' for r in rows),'errors':errors,'passed':not errors}
(B/'batch-009-existing-custom-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(checks,ensure_ascii=False,indent=2))
