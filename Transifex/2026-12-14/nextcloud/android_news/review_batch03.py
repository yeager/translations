import json
from pathlib import Path
import requests
D=Path(__file__).parent
snap=json.loads((D/'android-news-live.json').read_text()); lookup={r['key']:r for r in snap['rows']}
corrections={
 'login_sso':{'other':'Logga in med Nextcloud Files-appen'},
 'pref_title_owncloudRootPath':{'other':'Nextclouds rotadress'},
 'error_field_required':{'other':'Det här fältet är obligatoriskt'},
 'marked_as_read_message':{'one':'Markerade %d artikel som läst','other':'Markerade %d artiklar som lästa'},
 'toast_downloaded_x_items':{'one':'Hämtade %d gammal artikel','other':'Hämtade %d gamla artiklar'},
 'toast_no_more_downloads_available':{'other':'Inga fler artiklar tillgängliga'},
 'fetched_items_so_far':{'one':'Hämtade %d artikel hittills …','other':'Hämtade %d artiklar hittills …'},
 'cache_is_cleared':{'other':'Cachen har rensats!'},
 'pref_general_sort_order_new_old':{'other':'Nyast → äldst'},
 'pref_general_sort_order_old_new':{'other':'Äldst → nyast'},
 'pref_general_search_in_body':{'other':'Brödtext'},
 'pref_general_search_in_both':{'other':'Båda'},
 'pref_title_AutoSyncOnStart':{'other':'Synkronisera vid start'},
 'pref_title_OpenInBrowserDirectly':{'other':'Hoppa över detaljvyn och öppna artikeln i webbläsaren'},
 'pref_title_BackButtonOpensDrawer':{'other':'Bakåtknappen öppnar navigeringspanelen'},
 'pref_title_ShowFastActions':{'other':'Aktivera snabbåtkomstfunktioner'},
}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
receipt=[]
for key,target in corrections.items():
 r=lookup[key]
 if r['target']==target: receipt.append({'key':key,'status':'already_correct','after':target}); continue
 resp=s.patch('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':target}}},timeout=60)
 if not resp.ok: raise RuntimeError(f"PATCH {key}: HTTP {resp.status_code}: {resp.text[:600]}")
 rb=s.get('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],timeout=60); rb.raise_for_status(); d=rb.json()['data']; actual=d['attributes'].get('strings') or {}
 if actual!=target: raise RuntimeError(f'readback mismatch: {key}: {actual!r}')
 receipt.append({'key':key,'translation_id':r['translation_id'],'before':r['target'],'after':actual,'readback':'exact','reviewed_flag':d['attributes'].get('reviewed')})
(D/'batch03-review-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':sum(bool(x.get('translation_id')) for x in receipt),'already_correct':sum(x.get('status')=='already_correct' for x in receipt),'exact_readback':sum(x.get('readback')=='exact' for x in receipt),'reviewed_true':sum(x.get('reviewed_flag') is True for x in receipt)},ensure_ascii=False))
