import json,pathlib,urllib.parse,urllib.request
from collections import Counter
OUT=pathlib.Path(__file__).parent;BASE='https://rest.api.transifex.com';RID='o:nextcloud:p:nextcloud:r:android-notes';TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=60) as r:return json.load(r)
expected=json.loads((OUT/'android-notes-final.json').read_text())['rows'];before=json.loads((OUT/'android-notes-before.json').read_text())['rows'];oldledger=json.loads((OUT/'android-notes-reviewed.json').read_text())
q=urllib.parse.urlencode({'filter[resource]':RID,'filter[language]':'l:sv','include':'resource_string'});url=BASE+'/resource_translations?'+q;fresh=[]
while url:
 page=get(url); included={x['id']:x for x in page.get('included',[]) if x.get('type')=='resource_strings'}
 for x in page.get('data',[]):
  a=x.get('attributes',{}); sr=x.get('relationships',{}).get('resource_string',{}).get('data',{}); s=included.get(sr.get('id'),{}).get('attributes',{})
  fresh.append({'source_id':sr.get('id'),'translation_id':x['id'],'key':s.get('key'),'source':s.get('strings') or {},'target':a.get('strings') or {},'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
 url=page.get('links',{}).get('next')
if len(fresh)!=422 or len(expected)!=422:raise RuntimeError('row-count mismatch')
exp={r['source_id']:r for r in expected}; bfr={r['source_id']:r for r in before}; observed={r['source_id']:r for r in fresh}
for sid,e in exp.items():
 f=observed.get(sid); b=bfr.get(sid)
 if not f or f['key']!=e['key'] or f['source']!=e['source'] or f['target']!=e['target']:raise RuntimeError('API final mismatch: '+str(sid))
 if f['reviewed']!=b['reviewed'] or f['proofread']!=b['proofread']:raise RuntimeError('review flag changed: '+str(sid))
 if f['source']!=b['source']:raise RuntimeError('source changed during review: '+str(sid))
ledger_by={r['source_id']:r for r in oldledger['rows']}
for f in fresh:
 l=ledger_by[f['source_id']]; l['target_after']=f['target'];l['api_readback']=True;l['reviewed_after']=f['reviewed'];l['proofread_after']=f['proofread']
 l['decision']='improve' if f['target']!=bfr[f['source_id']]['target'] else 'keep'
reviewed={'project':'Nextcloud Notes for Android','resource':'android-notes','date':'2026-12-14','row_count':422,'rows':oldledger['rows']}
(OUT/'android-notes-reviewed.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
(OUT/'android-notes-final.json').write_text(json.dumps({'project':'Nextcloud Notes for Android','resource':'android-notes','fetched':'2026-12-14','row_count':422,'rows':fresh},ensure_ascii=False,indent=2)+'\n')
summary={'resource_id':RID,'rows':len(fresh),'source_forms_unchanged':422,'targets_match_api':422,'review_flags_preserved':422,'empty_targets':sum(not any(v for v in x['target'].values()) for x in fresh),'locked_reviewed_rows':sum(bool(x['reviewed']) for x in fresh),'changed_from_original':sum(x['target']!=bfr[x['source_id']]['target'] for x in fresh),'unchanged_rows':sum(x['target']==bfr[x['source_id']]['target'] for x in fresh),'review_decisions':dict(Counter(x['decision'] for x in oldledger['rows']))}
(OUT/'final-api-reconciliation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
