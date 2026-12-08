import json,pathlib,requests,polib,re,subprocess,datetime
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};summary={}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());before=json.loads((p/'before.json').read_text());old={x['id']:(x['attributes'].get('strings') or {}).get('other','') for x in before};url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};live=[]
 while url:
  q=s.get(url,headers=h,params=params,timeout=90);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
 assert len(rows)==len(live),(slug,len(rows),len(live));by={x['id']:x['attributes'] for x in live};mismatch=[]
 for x in rows:
  actual=by[x['id']].get('strings') or {}
  expected=x.get('plural_targets',{'other':x['target']})
  for form,value in expected.items():
   if actual.get(form)!=value:mismatch.append({'id':x['id'],'form':form,'expected':value,'actual':actual.get(form)})
  if 'one' not in expected and actual.get('other')!=x['target']:mismatch.append({'id':x['id'],'form':'other','expected':x['target'],'actual':actual.get('other')})
 assert not mismatch,mismatch[:5]
 (p/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
 changed=sum(x['target']!=old.get(x['id']) for x in rows);reviewed=sum(bool(a.get('reviewed')) for a in by.values());summary[slug]={'row_count':len(rows),'unique_sources':len(set(x['source'] for x in rows)),'changed_targets':changed,'readback_exact':True,'transifex_reviewed_flag_count':reviewed,'transifex_finalized_count':sum(bool(a.get('finalized')) for a in by.values()),'verification_flag_api_denied':True}
 (p/'verification-final.json').write_text(json.dumps(summary[slug],ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
(B/'verification-final.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
