import json,requests
from pathlib import Path
D=Path(__file__).parent; rows=json.loads((D/'rows.json').read_text())
fix={
'Offer delete after playback':'Fråga om borttagning efter uppspelning',
'Enable enhanced artwork (i.e. cover art)':'Aktivera förbättrat bildmaterial (t.ex. omslagsbilder)',
'Recently Added TV Shows':'Nyligen tillagda tv-serier',
'Favorite Shows':'Favoritserier',
'Boxsets':'Filmsamlingar',
'Random Items':'Slumpmässiga objekt',
'Recommended Items':'Rekommenderade objekt',
'Emby transcode':'Emby-omkodning',
'Paging - max items requested (default: 15)':'Sidindelning – max antal begärda objekt (standard: 15)',
'Playback':'Uppspelning',
'Ask to play trailers':'Fråga om filmtrailers ska spelas upp',
'Jump back on resume (in seconds)':'Hoppa tillbaka vid återupptagning (i sekunder)',
'Ignore specials in next episodes':'Ignorera specialavsnitt bland kommande avsnitt',
'Enable server restart message':'Aktivera meddelande vid omstart av servern',
'Enable new content':'Aktivera aviseringar om nytt innehåll',
'Duration of the video library pop up':'Visningstid för popup-fönstret i videobiblioteket',
'Duration of the music library pop up':'Visningstid för popup-fönstret i musikbiblioteket',
'Notifications (in seconds)':'Aviseringar (i sekunder)',
'Generate a new device Id':'Skapa ett nytt enhets-ID',
'Enable server offline':'Aktivera avisering vid serveravbrott',
'Paging - download threads (default: 3)':'Sidindelning – antal nedladdningstrådar (standard: 3)',
'Playback mode':'Uppspelningsläge',
'Enable artwork caching':'Aktivera cachelagring av bildmaterial',
'Paging tip: Each download thread requests your max items value from Emby at the same time.':'Tips om sidindelning: Varje nedladdningstråd begär samtidigt det angivna maxantalet objekt från Emby.',
'You have {number} updates pending. This may take a little while before seeing new content. It might be faster to update your libraries via launching the Emby add-on > update libraries. Proceed anyway?':'Du har {number} väntande uppdateringar. Det kan dröja en stund innan det nya innehållet visas. Det kan gå snabbare att uppdatera biblioteken via Emby-insticksmodulen > Uppdatera bibliotek. Vill du fortsätta ändå?',
'Forget about the previous sync? This is not recommended.':'Vill du glömma den föregående synkroniseringen? Det rekommenderas inte.',
'Processing updates':'Bearbetar uppdateringar',
'Plugin':'Insticksmodul',
'Restart Kodi to take effect.':'Starta om Kodi för att ändringen ska börja gälla.',
'Applies to Native and Add-on playback mode':'Gäller uppspelningslägena Inbyggt och Insticksmodul',
'Applies to Add-on playback mode only':'Gäller endast uppspelningsläget Insticksmodul',
'Enable artwork caching? If not, Kodi will still cache your artwork at a slower pace.':'Aktivera cachelagring av bildmaterial? Annars cachelagrar Kodi fortfarande bildmaterialet, men långsammare.',
'Find more info in the github wiki/Create-and-restore-from-backup.':'Mer information finns i GitHub-wikin under Create-and-restore-from-backup.',
'Install the server plugin Kodi Companion to automatically apply emby library updates at startup. This setting can be found in the add-on settings > sync options > Enable Kodi Companion.':'Installera serverinsticksmodulen Kodi Companion så att uppdateringar av Emby-biblioteket tillämpas automatiskt vid start. Inställningen finns under Insticksmodulens inställningar > Synkroniseringsalternativ > Aktivera Kodi Companion.',
'Cache all artwork':'Cachelagra allt bildmaterial',
'Reset existing artwork cache?':'Rensa befintlig bildmaterialcache?',
'Updating artwork cache':'Uppdaterar bildmaterialcachen',
'Compress artwork (reduces quality)':'Komprimera bildmaterial (försämrar kvaliteten)',
'Add-on (default)':'Insticksmodul (standard)',
'Native (direct paths)':'Inbyggt (direkta sökvägar)',
'You can sync libraries by launching the Emby add-on > Add libraries.':'Du kan synkronisera bibliotek via Emby-insticksmodulen > Lägg till bibliotek.',
'You can update your library manually rather than rely on the server plugin Kodi companion. Launch the add-on and update libraries (or per library). To remove content, you\'ll need to repair the library.':'Du kan uppdatera biblioteket manuellt i stället för att förlita dig på serverinsticksmodulen Kodi Companion. Öppna insticksmodulen och uppdatera biblioteken (eller ett bibliotek i taget). Reparera biblioteket om du vill ta bort innehåll.',
'Removing library':'Tar bort biblioteket',
'Please make sure your Emby server libraries are accessible to your Kodi installation and that you have path substitution configured on your server. For more information, check the FAQ in Emby for Kodi\'s github wiki.':'Kontrollera att Kodi-installationen har åtkomst till biblioteken på Emby-servern och att sökvägsersättning är konfigurerad på servern. Mer information finns i vanliga frågor i Emby for Kodi:s GitHub-wiki.',
'Paging':'Sidindelning',
'Latest release':'Senaste versionen',
'Transcode 10-bit (H264)':'Omkoda 10-bitarsvideo (H.264)',
'Transcode 10-bit (H265/HEVC)':'Omkoda 10-bitarsvideo (H.265/HEVC)',
'Display hidden users in selection':'Visa dolda användare i listan',
'Music database rescan patch':'Patch för omskanning av musikdatabasen',
'Enable simple play (external player friendly)':'Aktivera enkel uppspelning (anpassad för externa spelare)',
'Transcode Dvd (MPEG2)':'Omkoda DVD (MPEG-2)',
'Transcode Xvid (MPEG4)':'Omkoda Xvid (MPEG-4)',
'Transcode Divx (MSMPEG4V3)':'Omkoda DivX (MSMPEG4V3)',
'By first letter':'Efter begynnelsebokstav',
}
changes=[]
for x in rows:
 if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];x['reviewed_this_pass']=True;changes.append(x)
# exact catalog term is used for Playback; validate updates and post only changed translations.
assert len(changes)>0
(D/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};url='https://rest.api.transifex.com/resource_translations'
for i in range(0,len(changes),80):
 batch=changes[i:i+80];payload={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in batch]};r=requests.patch(url,headers=h,json=payload,timeout=90);r.raise_for_status();print('PATCH',len(batch),r.status_code)
(D/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('changed',len(changes),'of',len(rows))
