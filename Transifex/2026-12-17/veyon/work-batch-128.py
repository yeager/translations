import json,xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
RID='o:veyon-solutions:p:veyon:r:veyon_4_11'
live=[x for x in json.loads((P/'live-rows.json').read_text()) if x['resource']==RID]
current=json.loads((P/'veyon-4_11-api-current.json').read_text())['rows']
assert len(live)==len(current)==1208
api={x['translation_id']:x for x in current}
root=ET.parse('/home/yeager/Dokument/ChatGPT/l10n/translations/Veyon/veyon-4_11-sv-reviewed-20261012.ts').getroot()
old=defaultdict(list)
for c in root.findall('context'):
 for m in c.findall('message'):
  old[(c.findtext('name'),m.findtext('source'))].append(m.findtext('translation') or '')
fix={
('AboutDialog','Current language not translated yet (or native English).\n\nIf you\'re interested in translating Veyon into your local or another language or want to improve an existing translation, please contact a Veyon developer!'):'Nuvarande språk är ännu inte översatt (eller så används engelska).\n\nOm du vill översätta Veyon till ditt språk eller ett annat språk, eller bidra till att förbättra en befintlig översättning, kontakta en av Veyons utvecklare!',
('ComputerManager','Missing network object directory plugin'):'Det saknas en insticksmodul för nätverksobjektkatalogen',
('ConfigCommands','Upgrade and save configuration of program and plugins'):'Uppgradera och spara konfigurationen för programmet och insticksmodulerna',
('DesktopServicesConfigurationPage','Applications & websites'):'Program & webbplatser',
('DesktopServicesConfigurationPage','Predefined applications'):'Fördefinierade program',
('DesktopServicesConfigurationPage','Add new application'):'Lägg till nytt program',
('DesktopServicesConfigurationPage','Remove selected application'):'Ta bort markerat program',
('DesktopServicesFeaturePlugin','Start application "%1"'):'Starta programmet ”%1”',
('DesktopServicesFeaturePlugin','Custom application'):'Anpassat program',
('DocumentationFigureCreator','Custom application'):'Anpassat program',
('FeatureCommands','Displays a table with detailed information about all available features. This information include a description, the UID, the name of the plugin providing the respective feature and some other implementation-related details.'):'Visar en tabell med detaljerad information om alla tillgängliga funktioner. Informationen omfattar en beskrivning, UID, namnet på insticksmodulen som tillhandahåller respektive funktion och annan implementeringsrelaterad information.',
('FeatureCommands','Plugin'):'Insticksmodul',
('GeneralConfigurationPage','No user groups plugin was found. Please check your installation!'):'Ingen insticksmodul för användargrupper hittades. Kontrollera installationen!',
('LinuxPlatformPlugin','Plugin implementing abstract functions for the Linux platform'):'Insticksmodul som implementerar abstrakta funktioner för Linux-plattformen',
('MonitoringMode','Query application version of the server'):'Hämta serverns programversion',
('PluginCommands','List names of all installed plugins'):'Lista namnen på alla installerade insticksmoduler',
('PluginCommands','Show table with details of all installed plugins'):'Visa en tabell med information om alla installerade insticksmoduler',
('PluginCommands','Plugin-related CLI operations'):'Kommandoradsåtgärder för insticksmoduler',
('PluginCommands','Commands for managing plugins'):'Kommandon för hantering av insticksmoduler',
('StartAppDialog','Remember and add to application menu'):'Kom ihåg och lägg till i programmenyn',
('VeyonCore','Plugin not licensed'):'Insticksmodulen saknar licens',
('WindowsPlatformConfigurationPage','Windows'):'Windows',
('WindowsPlatformPlugin','Plugin implementing abstract functions for the Windows platform'):'Insticksmodul som implementerar abstrakta funktioner för Windows-plattformen',
('FeatureCommands','Failed to control feature on host %1'):'Det gick inte att styra funktionen på värddatorn %1',
('FileCollectController','The collection was cancelled.'):'Insamlingen avbröts.',
('FileCollectController','The file transfer was interrupted.'):'Filöverföringen avbröts.',
('FileCollectController','The announced file size is invalid.'):'Den angivna filstorleken är ogiltig.',
('FileCollectController','The file name is not supported on this computer.'):'Filnamnet stöds inte på den här datorn.',
('FileCollectController','The output path contains a hidden directory.'):'Sökvägen för utdata innehåller en dold katalog.',
('FileCollectController','The output directory could not be created.'):'Utdatakatalogen kunde inte skapas.',
('FileCollectController','The output path is outside of the collection directory.'):'Sökvägen för utdata ligger utanför insamlingskatalogen.',
('FileCollectController','The output file already exists.'):'Utdatafilen finns redan.',
('FileCollectController','The output file could not be opened for writing. It may be a link or belong to another user.'):'Det gick inte att öppna utdatafilen för skrivning. Den kan vara en symbolisk länk eller tillhöra en annan användare.',
('FileCollectController','The file is larger than announced.'):'Filen är större än den angivna storleken.',
('FileCollectController','The output file could not be written.'):'Det gick inte att skriva till utdatafilen.',
('FileCollectController','The file was skipped on the computer because it is still open in an application.'):'Filen hoppades över på datorn eftersom den fortfarande är öppen i ett program.',
('FileCollectController','The file transfer was not started.'):'Filöverföringen startades inte.',
('FileCollectDialog','<b>Warning:</b> The collection was cancelled. Files that were not collected are marked in the list above.'):'<b>Varning:</b> Insamlingen avbröts. Filer som inte samlades in är markerade i listan ovan.',
('FileCollectDialog','<b>Warning:</b> 1 file could not be collected. It is marked in the list above, the reason is shown as tooltip.'):'<b>Varning:</b> Det gick inte att samla in en fil. Den är markerad i listan ovan och orsaken visas som ett verktygstips.',
('FileCollectDialog','<b>Warning:</b> %1 files could not be collected. They are marked in the list above, the reason is shown as tooltip.'):'<b>Varning:</b> Det gick inte att samla in %1 filer. De är markerade i listan ovan och orsaken visas som ett verktygstips.',
('FileCollectTreeModel','1 file could not be collected.'):'Det gick inte att samla in en fil.',
('FileCollectTreeModel','%1 files could not be collected.'):'Det gick inte att samla in %1 filer.',
('FileCollectTreeModel','%1 (%2 not collected)'):'%1 (%2 kunde inte samlas in)',
('FileTransferConfigurationPage','Allow master to choose the destination directory'):'Tillåt Veyon Master att välja målkatalog',
('FileTransferPlugin','Could not receive the file because the destination directory is invalid.'):'Det gick inte att ta emot filen eftersom målkatalogen är ogiltig.',
('FileTransferPlugin','Could not receive the file because the destination directory could not be created.'):'Det gick inte att ta emot filen eftersom målkatalogen inte kunde skapas.',
('FileTransferPlugin','Could not receive the file because its name is invalid.'):'Det gick inte att ta emot filen eftersom filnamnet är ogiltigt.',
('MainWindow','Ctrl+Shift+S'):'Ctrl+Shift+S',
('MainWindow','Apply configuration (%1)'):'Tillämpa konfiguration (%1)',
('MainWindow','Could not open the file %1 for reading: %2'):'Det gick inte att öppna filen %1 för läsning: %2',
('MainWindow','The file %1 does not contain valid settings.'):'Filen %1 innehåller inga giltiga inställningar.',
('MainWindow','Could not open the file %1 for writing: %2'):'Det gick inte att öppna filen %1 för skrivning: %2',
('MainWindow','Could not write the settings to the file %1.'):'Det gick inte att skriva inställningarna till filen %1.',
('MonitoringMode','Identify users'):'Identifiera användare',
('MonitoringMode','Click this button to ask the users in guest sessions on the selected computers to enter their names again.'):'Klicka på den här knappen om du vill be användarna i gästsessioner på de markerade datorerna att ange sina namn på nytt.',
('ServiceConfigurationPage','Enter the full path of a registry value to read in the context of the session user.\n\nExample: HKEY_CURRENT_USER\\Software\\Example\\ValueName'):'Ange den fullständiga sökvägen till ett registervärde som ska läsas i sessionsanvändarens kontext.\n\nExempel: HKEY_CURRENT_USER\\Software\\Example\\ValueName',
('WebApiPlugin','Show help about command'):'Visa hjälp om kommandot',
('WebApiPlugin','Runs the WebAPI server in the foreground with the configured settings until the program is terminated.'):'Kör webb-API-servern i förgrunden med de konfigurerade inställningarna tills programmet avslutas.'
}
assert len(fix)==58,len(fix)
review=[];reused=[];seen=set()
for i,x in enumerate(live,1):
 c=x.get('context','');src=x['source_forms'].get('other','');apirow=api[x['translation_id']]
 assert apirow['source']==x['source_forms'],('API source drift',x['translation_id'])
 prior=old[(c,src)]
 if prior:
  prev=prior.pop(0)
  if prev==apirow['target'].get('other','') and (c,src) not in fix:
   reused.append({'global_row':3993+i,'resource_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':RID,'context':c,'source':src,'reviewed_target':apirow['target'],'prior_reviewed_target':prev,'review_status':'previously-reviewed-match-current-api','prior_review_file':'translations/Veyon/veyon-4_11-sv-reviewed-20261012.ts','api_snapshot_verified':True,'api_readback':apirow['target'],'reviewed_on':'2026-12-17'})
   continue
 target=fix.get((c,src))
 if target is None:
  raise RuntimeError(f'No reviewed proposal for current delta: {c} :: {src}')
 if (c,src) in seen:raise RuntimeError('Duplicate source/context proposal key')
 seen.add((c,src));review.append({'row':3993+i,'resource_row':i,'resource':RID,'context':c,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':apirow['source'],'old':apirow['target'],'target':target,'changed':apirow['target'].get('other')!=target,'basis':'Radvis granskning av uppdaterade Veyon 4.11-rader. Matchar äldre granskad fil där sådan fanns och rättar terminologi, platshållare, grammatik och svensk UI-text.','row_by_row_reviewed':True,'prior_reviewed_target':prior[0] if prior else None})
assert len(reused)==1150,(len(reused),len(review))
assert len(review)==58,(len(review),len(reused))
assert seen==set(fix)
(P/'review-batch-128.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-128-strings.txt').write_text('\n'.join(x['target'] for x in review)+'\n')
(P/'veyon-4_11-reused-reviewed-rows.json').write_text(json.dumps(reused,ensure_ascii=False,indent=2)+'\n')
from xml.sax.saxutils import escape
(P/'lint-128.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 4.11 delta</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in review)+'</context></TS>\n')
# Guard each proposal against the just-fetched API snapshot; bulk-patch only actual deltas.
before=[];payload=[]
for x in review:
 liveapi=api[x['translation_id']]
 if liveapi['source']!=x['source'] or liveapi['target']!=x['old']:raise RuntimeError('Snapshot mismatch: '+x['translation_id'])
 before.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':liveapi['source'],'target':liveapi['target'],'reviewed_flag':liveapi.get('reviewed')})
 if liveapi['target']!={'other':x['target']}:payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
S=requests.Session();env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};S.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
if payload:
 for off in range(0,len(payload),50):
  r=S.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload[off:off+50]]},timeout=120)
  if r.status_code not in (200,202):raise RuntimeError(f'Bulk PATCH failed: {r.status_code} {r.text[:500]}')
# Freshly fetch entire resource with source inclusions and verify all rows; this also provides API readback for reused rows.
S.headers['Accept']='application/vnd.api+json';url='https://rest.api.transifex.com/resource_translations?'+__import__('urllib.parse').parse.urlencode({'filter[resource]':RID,'filter[language]':'l:sv','include':'resource_string'});fresh=[];inc={}
while url:
 r=S.get(url,timeout=60);r.raise_for_status();body=r.json();fresh+=body.get('data',[]);inc.update({z['id']:z for z in body.get('included',[])});url=body.get('links',{}).get('next')
read=[];fm={}
for tr in fresh:
 sid=tr.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=tr.get('attributes',{});fm[tr['id']]={'source':inc.get(sid,{}).get('attributes',{}).get('strings',{}),'target':a.get('strings',{}),'reviewed_flag':a.get('reviewed')}
for x in review:
 got=fm.get(x['translation_id'])
 if got is None or got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('API readback mismatch '+x['translation_id'])
 read.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':got['source'],'target':got['target'],'reviewed_flag':got['reviewed_flag']})
for x in reused:
 got=fm.get(x['translation_id'])
 if got is None or got['source']!={'other':x['source']} or got['target']!=x['reviewed_target']:raise RuntimeError('Previously reviewed row changed: '+x['translation_id'])
 x['api_readback']=got['target']
(P/'review-batch-128-api-actions.json').write_text(json.dumps({'preflight':before,'patched':len(payload),'patch_history':payload},ensure_ascii=False,indent=2)+'\n')
(P/'review-batch-128-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload),'resource_readback_count':len(fresh),'reused_prior_review_count':len(reused)},ensure_ascii=False,indent=2)+'\n')
(P/'veyon-4_11-reused-reviewed-rows.json').write_text(json.dumps(reused,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'prior_review_matched_and_api_verified':len(reused),'delta_rows_rechecked':len(review),'api_patched':len(payload),'readback':len(read),'resource_readback':len(fresh)}))
