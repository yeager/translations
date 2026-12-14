import json
from pathlib import Path
import requests
D=Path(__file__).parent
snap=json.loads((D/'android-news-live.json').read_text())
lookup={r['key']:r for r in snap['rows']}
corrections={
 'toast_img_download_wait':{'other':'Hämtar. Vänta …'},
 'toast_img_notwriteable':{'other':'Det gick inte att spara bilden.'},
 'action_feed_remove':{'other':'Ta bort flöde'},
 'action_feed_rename':{'other':'Byt namn på flödet'},
 'action_feed_open_in':{'other':'Inställningar för öppning'},
 'action_feed_open_in_general_setting':{'other':'Använd den allmänna inställningen'},
 'confirm_feed_remove':{'other':'Vill du verkligen ta bort flödet? Det går inte att ångra.'},
 'feed_move_list_description':{'other':'Välj mapp att flytta flödet till'},
 'move_feed_root_folder':{'other':'Rotmapp'},
 'confirm_folder_remove':{'other':'Vill du verkligen ta bort den här mappen? Det går inte att ångra.'},
 'notification_feed_unique':{'other':'Ta emot separata aviseringar för det här flödet'},
 'notification_feed_default':{'other':'Alla flöden med standardinställningarna visas i en gemensam avisering'},
}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
receipt=[]
for key,target in corrections.items():
 r=lookup[key]
 if r['target']==target:
  receipt.append({'key':key,'status':'already_correct','after':target}); continue
 resp=s.patch('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':target}}},timeout=60)
 if not resp.ok: raise RuntimeError(f"PATCH {key}: HTTP {resp.status_code}: {resp.text[:600]}")
 rb=s.get('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],timeout=60); rb.raise_for_status(); d=rb.json()['data']; actual=d['attributes'].get('strings') or {}
 if actual!=target: raise RuntimeError(f'readback mismatch: {key}: {actual!r}')
 receipt.append({'key':key,'translation_id':r['translation_id'],'before':r['target'],'after':actual,'readback':'exact','reviewed_flag':d['attributes'].get('reviewed')})
(D/'batch02-review-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':sum(bool(x.get('translation_id')) for x in receipt),'already_correct':sum(x.get('status')=='already_correct' for x in receipt),'exact_readback':sum(x.get('readback')=='exact' for x in receipt),'reviewed_true':sum(x.get('reviewed_flag') is True for x in receipt)},ensure_ascii=False))
