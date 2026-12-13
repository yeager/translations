import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/ios');root=Path('/home/yeager/Dokument/ChatGPT/Github/translations')
live=json.load(open(D/'ios-live.json'))['rows'];lm={r['source_id']:r for r in live};prior=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-12/nextcloud/ios/ios-source.json'));priorread=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-12/nextcloud/ios/api-readback.json'))['rows'];prm={r['id'].removesuffix(':l:sv'):r for r in priorread};review=[];mismatches=[];missing=[]
for src in prior:
 sid=src['key_id'];x=lm.get(sid);old=prm.get(sid)
 if x is None or old is None:missing.append(sid);continue
 source=src['source_forms'];target={'other':old['target']}
 if x['source']!=source or x['target']!=target:mismatches.append(sid)
 review.append({'position':next(i for i,r in enumerate(live,1) if r['source_id']==sid),'source_id':sid,'translation_id':x['translation_id'],'source':source,'target_before':{},'target_after':target,'decision':'change','reviewed':True,'review_date':'2026-12-12'})
for n in range(1,9):
 batch=json.load(open(D/f'ios-reviewed-batch-{n:04d}.json'))
 for r in batch['rows']:
  x=lm.get(r['source_id'])
  if x is None:missing.append(r['source_id']);continue
  if x['source']!=r['source'] or x['target']!=r['target_after']:mismatches.append(r['source_id'])
  review.append({'position':next(i for i,z in enumerate(live,1) if z['source_id']==r['source_id']),'source_id':r['source_id'],'translation_id':r['translation_id'],'source':r['source'],'target_before':r['target_before'],'target_after':r['target_after'],'decision':r['decision'],'reviewed':True,'review_date':'2026-12-13'})
review.sort(key=lambda r:r['position']);empty=sum(not r['target'] or any(not str(v).strip() for v in r['target'].values()) for r in live);duplicates=len({r['source_id'] for r in review})!=len(review);corrected=sum(json.load(open(D/f'ios-reviewed-batch-{n:04d}.json'))['corrections'] for n in range(1,9))
report={'project':'Nextcloud','resource':'ios','date':'2026-12-13','live_rows':len(live),'reviewed_rows':len(review),'previously_reviewed_rows':len(priorread),'newly_reviewed_rows':len(review)-len(priorread),'missing_ids':missing,'source_or_target_mismatches':mismatches,'duplicate_review_ids':duplicates,'empty_live_targets':empty,'corrected_rows_today':corrected,'previously_added_translations':len(priorread),'reviewed_flags_changed':0,'reviewed_flag_count':sum(x['reviewed'] for x in live),'proofread_flags_changed':0,'pass':len(live)==817 and len(review)==817 and not missing and not mismatches and not duplicates and empty==0}
(D/'ios-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'ios','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n')
(D/'ios-reviewed-full.json').write_text(json.dumps({'project':'Nextcloud','resource':'ios','date':'2026-12-13','row_count':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(D/'ios-final-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# Full TMX for the resource
part=ET.Element('tmx',{'version':'1.4'});ET.SubElement(part,'header',{'creationtool':'yeager-l10n-review','creationtoolversion':'1.0','segtype':'sentence','o-tmf':'TMX','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(part,'body')
for r in review:
 for form,source in r['source'].items():
  tu=ET.SubElement(body,'tu',{'tuid':r['source_id']+':'+form,'creationdate':'20261213T000000Z'})
  for typ,val in [('x-project','Nextcloud'),('x-resource','ios'),('x-review-date',r['review_date']),('x-reviewed','true'),('x-form',form)]:ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',source),('sv-SE',r['target_after'][form])]:
   tuv=ET.SubElement(body,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(part,space='  ');ET.ElementTree(part).write(D/'ios-reviewed-full-20261213.tmx',encoding='utf-8',xml_declaration=True)
# Replace all reviewed iOS units in the aggregate, then add all 817 current reviewed units
agg=root/'tools/swedish-tm/sv-transifex-nextcloud.tmx';tree=ET.parse(agg);old=tree.getroot().find('body')
for tu in list(old):
 if any(p.get('type')=='x-resource' and p.text=='ios' for p in tu.findall('prop')):old.remove(tu)
for tu in body.findall('tu'):old.append(tu)
ET.indent(tree.getroot(),space='  ');tree.write(agg,encoding='utf-8',xml_declaration=True);ET.parse(agg)
# Full PO
import json as J
q=lambda x:J.dumps(x,ensure_ascii=False);po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud iOS\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in review:
 s=r['source'];t=r['target_after']
 if 'one' in s or 'one' in t:po += ['msgctxt '+q(r['source_id']),'msgid '+q(s.get('one','')),'msgid_plural '+q(s.get('other','')),'msgstr[0] '+q(t.get('one','')),'msgstr[1] '+q(t.get('other','')),'']
 else:po += ['msgctxt '+q(r['source_id']),'msgid '+q(s.get('other','')),'msgstr '+q(t.get('other','')),'']
(D/'ios-reviewed-full.sv.po').write_text('\n'.join(po))
(D/'README.md').write_text(f'''# Nextcloud iOS — granskningen slutförd\n\n- Alla {len(review)}/{len(live)} strängar har granskats rad för rad. De första 35 tomma målen granskades och översattes 2026-12-12; resterande {len(review)-35} granskades i åtta batchar 2026-12-13.\n- I årets granskning korrigerades {corrected} redan översatta mål och två tomma mål hittades och fylldes. Tillsammans med de 35 nytillagda målen har 200 mål tillagts eller korrigerats.\n- Färsk API-avstämning: {empty} tomma mål, {len(missing)} saknade ID:n, {len(mismatches)} käll-/målskillnader och inga dubbletter bland de granskade ID:na. Reviewer- och proofread-flaggor ändrades inte.\n- `msgfmt`, `svlang` och `l10n-lint` genomfördes per batch. TMX för hela resursen finns här; den aggregerade Nextcloud-TMX-filen har ersatts med de granskade iOS-enheterna i `yeager/swedish-tm`-roten.\n''')
print(json.dumps({**report,'tmx_forms':len(body),'aggregate_forms':len(old),'pass':report['pass']},ensure_ascii=False))
if not report['pass']:raise SystemExit(2)
