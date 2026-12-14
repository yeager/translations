import json
from pathlib import Path
import requests
D=Path(__file__).parent
snap=json.loads((D/'android-news-live.json').read_text()); lookup={r['key']:r for r in snap['rows']}
corrections={
 'pref_external_player_summary':{'other':'Spela upp poddar i din standardapp för medier'},
 'pref_display_browser_cct':{'other':'Inbyggda anpassade Chrome-flikar'},
 'content_desc_forward':{'other':'Spola framåt'},
 'content_desc_collapse':{'other':'Fäll ihop'},
 'login_dialog_text_news_app_not_installed_on_server':{'other':'Det verkar som att nyhetsappen inte är installerad eller aktiverad på servern. Följ instruktionerna här för att konfigurera den på servern: %1$s'},
 'login_dialog_text_zero_version_code':{'other':'Nyhetsappen på webben returnerade version ”0”. Se följande felrapport: https://github.com/nextcloud/news/issues/5#issuecomment-242883795'},
 'login_dialog_text_not_compatible':{'other':'Den här appversionen är inte kompatibel med Nextcloud News-appen. Uppgradera nyhetsappen och AppFramework.'},
 'login_dialog_text_security_warning':{'other':'Du använder inte HTTPS, vilket starkt rekommenderas. En angripare kan avlyssna trafiken och få åtkomst till känsliga uppgifter, till exempel ditt lösenord.'},
 'login_dialog_select_account_unknown_error_toast':{'other':'Något gick fel. Försök igen.'},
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
(D/'batch05-review-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':sum(bool(x.get('translation_id')) for x in receipt),'exact_readback':sum(x.get('readback')=='exact' for x in receipt),'reviewed_true':sum(x.get('reviewed_flag') is True for x in receipt)},ensure_ascii=False))
