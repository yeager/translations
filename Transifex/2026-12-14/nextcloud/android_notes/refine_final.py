import json,pathlib,urllib.request
OUT=pathlib.Path(__file__).parent;BASE='https://rest.api.transifex.com';TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
REFS={
'app_name_long':('Nextcloud Anteckningar','Anpassa det långa appnamnet till den svenska korta appnamnsöversättningen och behåll Nextcloud som produktnamn.'),
'about_icons_disclaimer_mdi_icons':('Alla andra ikoner som används i appen ingår i %1$s. Google Inc. har skapat dem och licensierar dem enligt Apache License 2.0.','Aktiv formulering ger en naturligare licenstext.'),
'error_dialog_redirect':('Servern svarade med HTTP-statuskod 302. Det kan tyda på att Anteckningar-appen inte är installerad på servern eller att något är felkonfigurerat. Det kan bero på anpassade inställningar i en .htaccess-fil eller på Nextcloud-appar som OID Client.','Använd den svenska appbenämningen Anteckningar konsekvent för Notes-appen på servern.'),
'error_dialog_server_app_enabled':('Kontrollera att Anteckningar-appen är installerad och aktiverad på servern.','Använd den svenska appbenämningen Anteckningar konsekvent.'),
'error_dialog_tip_disable_battery_optimizations':('Inaktivera alla batterioptimeringar för Nextcloud-appen och Anteckningar-appen.','Använd det svenska appnamnet Anteckningar konsekvent.'),
'error_dialog_tip_files_force_stop':('Något verkar vara fel med Nextcloud-appen. Försök att tvångsavsluta både Nextcloud-appen och Anteckningar-appen.','Använd det svenska appnamnet Anteckningar konsekvent.'),
'error_sync_account_removed':('Det här kontot har tagits bort från Nextcloud Filer-appen. Logga in igen med samma konto (%1$s) för att fortsätta synkronisera.','Använd samma svenska produktnamn som i de andra Nextcloud Filer-meddelandena.'),
'error_sync_server_unreachable':('Det gick inte att nå servern. Kontrollera anslutningen och Nextcloud Filer-appen.','Samordna produktnamnet med övriga svenska texter.'),
'error_sync_unauthorized':('Din inloggning är inte längre giltig. Logga in igen i Nextcloud Filer-appen.','Samordna produktnamnet med övriga svenska texter.'),
'formatting_help_cbf_body_1':('Ett av de viktigaste designmålen för Anteckningar-appen är att vara ett verktyg utan distraktioner. Du kan ändå formatera text med Markdown. I flera av exemplen nedan kan du använda kortkommandon för att formatera anteckningar utan att skriva in koden.','Ersätt det inkonsekventa engelska appnamnet med det svenska appnamnet.'),
}
def req(url,data=None,method=None):
 with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=H,method=method),timeout=60) as r:return json.load(r)
d=json.loads((OUT/'android-notes-final.json').read_text());ledger=json.loads((OUT/'android-notes-reviewed.json').read_text());bykey={r['key']:r for r in d['rows']}
for key,(target,reason) in REFS.items():
 row=bykey[key]; old=row['target']; new=dict(old)
 form='other';new[form]=target
 if new==old:continue
 live=req(BASE+'/resource_translations/'+row['translation_id'])['data']['attributes']
 if (live.get('strings') or {})!=old:raise RuntimeError('prewrite mismatch: '+key)
 if live.get('reviewed')!=row['reviewed'] or live.get('proofread')!=row['proofread']:raise RuntimeError('flag mismatch before: '+key)
 payload={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}}
 req(BASE+'/resource_translations/'+row['translation_id'],json.dumps(payload,ensure_ascii=False).encode(),'PATCH')
 live=req(BASE+'/resource_translations/'+row['translation_id'])['data']['attributes']
 if (live.get('strings') or {})!=new:raise RuntimeError('readback mismatch: '+key)
 if live.get('reviewed')!=row['reviewed'] or live.get('proofread')!=row['proofread']:raise RuntimeError('flag mismatch after: '+key)
 row['target']=new
 l=next(x for x in ledger['rows'] if x['source_id']==row['source_id']);l['target_after']=new;l['review_reason']+=' '+reason;l['api_readback']=True
(OUT/'android-notes-final.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(OUT/'android-notes-reviewed.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'applied':len(REFS),'keys':list(REFS)},ensure_ascii=False))
