import json
from pathlib import Path
import requests
D=Path(__file__).parent
snap=json.loads((D/'android-news-live.json').read_text())
rows=snap['rows']
corrections={
'auto_sync_string':{'other':'Automatisk synkronisering'},
'title_activity_sync_interval_selector':{'other':'Synkroniseringsintervall'},
'empty_view_content':{'other':'Inga artiklar här'},
'empty_view_content_action':{'other':'Dra nedåt för att uppdatera'},
'toast_GettingMoreItems':{'other':'Hämtningen av fler artiklar har startat. Vänta …'},
'no_wifi_available':{'other':'Ingen Wi-Fi-anslutning'},
'do_you_want_to_download_without_wifi':{'other':'Vill du hämta bilder utan Wi-Fi-anslutning?'},
'current_version':{'other':'Du använder version %s'},
'widget_header':{'other':'Nextcloud News'},
'message_bar_scroll_top':{'other':'Uppdatera och rulla till toppen'},
'allUnreadFeeds':{'other':'Alla olästa artiklar'},
'starredFeeds':{'other':'Stjärnmärkta artiklar'},
'downloadedPodcasts':{'other':'Hämtade poddar'},
'title_activity_new_feed':{'other':'Lägg till nytt flöde'},
'menu_downloadMoreItems':{'other':'Hämta fler artiklar'},
'tv_showing_cached_version':{'other':'Visar den cachelagrade versionen'},
'action_read':{'other':'Läst'},
'action_playPodacst':{'other':'Spela upp podd'},
'action_removePodcast':{'other':'Ta bort nedladdade poddmedia'},
'action_openInBrowser':{'other':'Öppna i webbläsaren'},
'action_add_new_feed':{'other':'Lägg till nytt flöde'},
'action_add_new_folder':{'other':'Lägg till en ny mapp'},
'action_download_articles_offline':{'other':'Hämta artiklar för offlineanvändning'},
'notification_download_articles_offline':{'other':'Hämtar artiklar för offlineanvändning'},
'notification_download_images_offline':{'other':'Hämtar bilder för offlineanvändning'},
'notification_new_items_ticker':{'one':'Du har %d nya oläst artikel','other':'Du har %d nya olästa artiklar'},
}
# Fix singular grammar for one count explicitly.
corrections['notification_new_items_ticker']['one']='Du har %d ny oläst artikel'
# Additional row with context-aware notification copy.
corrections['notification_new_items_text']={'one':'%d ny oläst artikel tillgänglig','other':'%d nya olästa artiklar tillgängliga'}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
lookup={r['key']:r for r in rows}
receipt=[]
for key,target in corrections.items():
 r=lookup[key]
 if r['target']==target:
  receipt.append({'key':key,'status':'already_correct','target':target}); continue
 payload={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':target}}}
 resp=s.patch('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],json=payload,timeout=60)
 if not resp.ok:
  raise RuntimeError(f"PATCH failed {key}: HTTP {resp.status_code}: {resp.text[:1000]}")
 rb=s.get('https://rest.api.transifex.com/resource_translations/'+r['translation_id'],timeout=60); rb.raise_for_status()
 actual=rb.json()['data']['attributes'].get('strings') or {}
 if actual!=target: raise RuntimeError(f'readback mismatch {key}: {actual!r}')
 receipt.append({'key':key,'translation_id':r['translation_id'],'before':r['target'],'after':actual,'readback':'exact','reviewed_flag':rb.json()['data']['attributes'].get('reviewed')})
(D/'batch01-review-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':sum(x['status']!='already_correct' for x in receipt),'already_correct':sum(x['status']=='already_correct' for x in receipt),'readback_exact':sum(x.get('readback')=='exact' for x in receipt),'reviewed_flags':sum(x.get('reviewed_flag') is True for x in receipt),'keys':list(corrections)},ensure_ascii=False))
