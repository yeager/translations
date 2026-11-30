import json
from pathlib import Path
p=Path('reviews/gnome-progress/plugin-term-corrections.json')
rows=json.loads(p.read_text())
by={(r['path'],r['reviewed']):r for r in rows}
extra={
 ('gnote/master/po','gnote.master.sv.reviewed.po'):[
  {'msgid':'Note plugin info %s already present','context':None,'before':'Anteckningsinsticksinfon %s redan tillgänglig','after':'Information om anteckningsinsticksmodulen %s finns redan'},
  {'msgid':'Note plugin info %s is absent','context':None,'before':'Anteckningsinsticksinfon %s saknas','after':'Information om anteckningsinsticksmodulen %s saknas'}],
 ('networkmanager-pptp/main/po','networkmanager-pptp.main.po.sv.reviewed.po'):[
  {'msgid':'unable to get editor plugin name: %s','context':None,'before':'kan inte erhålla namn för redigerarinstick: %s','after':'kan inte hämta namnet på redigeringsinsticksmodulen: %s'}],
}
for key,items in extra.items():
 r=by[key];r['changes'].extend(items);r['changed']=len(r['changes'])
rows=[r for r in rows if not (r['module']=='gnome-network-displays' and r['path']=='gnome-network-displays/master/po')]
rows.append({'module':'gnome-network-displays','branch':'master','path':'gnome-network-displays/master/po','reviewed':'gnome-network-displays.master.sv.reviewed.po','changed':2,'changes':[
 {'msgid':'One of the following codec plugins is required for audio support.\nClicking will start the installation process.','context':None,'before':'Ett av följande kodekinstick krävs för ljudstöd.\nKlicka för att starta installationsprocessen.','after':'En av följande insticksmoduler för kodek krävs för ljudstöd.\nKlicka för att starta installationsprocessen.'},
 {'msgid':'One of the following codec plugins is required for video support.\nClicking will start the installation process.','context':None,'before':'Ett av följande kodekinstick krävs för videostöd.\nKlicka för att starta installationsprocessen.','after':'En av följande insticksmoduler för kodek krävs för videostöd.\nKlicka för att starta installationsprocessen.'}
]})
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Status audit now contains each unique corrected catalog; append gnome-network-displays from reviewed archive metadata.
s=Path('reviews/gnome-progress/plugin-term-status-2026-11-29.json'); statuses=json.loads(s.read_text())
if not any(x['path']=='gnome-network-displays/master/po' for x in statuses):
 statuses.append({'path':'gnome-network-displays/master/po','reviewed':'gnome-network-displays.master.sv.reviewed.po','module':'gnome-network-displays','branch':'master','activity':'https://l10n.gnome.org/vertimus/gnome-network-displays/master/po/sv/','latest_pot_sha256':'not refreshed in terminology-only sweep','pot_messages':35,'upstream':{'percent':'100%','translated':35,'fuzzy':0,'untranslated':0},'local_missing':0,'local_fuzzy':0,'local_empty':0,'nontranslatable_blank':0,'local_complete':True,'changed_total_vs_original':6,'plugin_term_changes':2,'upstream_translation_differences':2,'external_reservation':'','current_actions':'Previously uploaded 2026-11-26; local terminology corrections not uploaded.','status':'Klar lokalt — lokal korrigering ej inskickad'})
s.write_text(json.dumps(statuses,ensure_ascii=False,indent=2)+'\n')
unique={ (r['path'],r['reviewed']):r for r in rows}
print('catalogs',len(unique),'unique corrections',sum(r['changed'] for r in unique.values()),'raw corrections',sum(r['changed'] for r in rows))
