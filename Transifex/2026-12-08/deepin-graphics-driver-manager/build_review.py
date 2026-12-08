import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'current-before.json').read_text())
M={
'Apply':'Verkställ',
'Cancel':'Avbryt',
'Please ensure the driver works normally without blurred screen and screen tearing':'Kontrollera att drivrutinen fungerar som den ska och att skärmen inte blir suddig eller får bildstörningar',
'Syncing data to disk, 5-10 minutes needed, then auto reboot the system':'Synkroniserar data till disken. Det tar 5–10 minuter och sedan startas datorn om automatiskt',
'Confirm':'Bekräfta',
'Congratulations, you have switched to %1.':'Du har nu bytt till %1.',
'Auto restore to %2 after failed to switch to %1':'Återställ automatiskt till %2 om bytet till %1 misslyckas',
'Feedback':'Återkoppling',
'Switch':'Byt',
'Update':'Uppdatera',
'Reboot Now':'Starta om nu',
'Try Again':'Försök igen',
'OK':'OK',
'Your hardware is not supported currently, please wait for future version.':'Maskinvaran stöds inte för närvarande. Vänta på en framtida version.',
'Switching to the discrete graphics interface may cause a black screen.':'Om du växlar till det separata grafikkortet kan skärmen bli svart.',
'Switching to the integrated graphics interface may cause a black screen.':'Om du växlar till den integrerade grafiken kan skärmen bli svart.',
'Preparation failed for driver switching':'Det gick inte att förbereda drivrutinsbytet',
'Please reboot for switching to another driver, which may cost several minutes, please wait patiently':'Starta om datorn för att byta drivrutin. Det kan ta flera minuter, så vänta tills processen är klar',
'Reboot':'Starta om',
'Installing':'Installerar',
'It will auto reboot after the successful installation, please do not take any actions':'Datorn startas om automatiskt när installationen är klar. Gör inget under tiden',
'Installation successful':'Installationen lyckades',
'Your computer will reboot soon':'Datorn startas om snart',
'Installation failed':'Installationen misslyckades',
'Your computer will reboot soon and switch to the previous driver':'Datorn startas om snart och återgår till den tidigare drivrutinen',
'Reboot Now (%1)':'Starta om nu (%1)',
'Integrated Graphics':'Integrerad grafik',
'Switching to the discrete graphics interface may cause a black screen':'Om du växlar till det separata grafikkortet kan skärmen bli svart',
'Official driver':'Officiell drivrutin',
'Unofficial driver':'Inofficiell drivrutin',
'Only adaptive to parts of distributions and graphics cards, and it may cause a black screen':'Fungerar bara med vissa distributioner och grafikkort och kan göra skärmen svart',
'Poor performance, unstable in some graphics cards':'Låg prestanda och instabilitet med vissa grafikkort',
'Switching to the integrated graphics interface may cause a black screen':'Om du växlar till den integrerade grafiken kan skärmen bli svart',
'Integrated graphics driver':'Drivrutin för integrerad grafik',
'Bumblebee':'Bumblebee',
'Save power to reduce power consumption':'Spara ström och minska energiförbrukningen',
'PRIME':'PRIME',
'Best performance, for computers with hybrid graphics':'Bäst prestanda för datorer med hybridgrafik',
'Driver/Version: %1/%2':'Drivrutin/version: %1/%2',
'Graphics Driver Manager':'Hanterare för grafikdrivrutiner',
'Graphics Driver Manager is a compact and easy to use graphics driver management tool. It includes graphics card hardware detection, graphics driver installation, graphics driver solution switching,  graphics driver automatic recovery and other functions.':'Hanteraren för grafikdrivrutiner är ett kompakt och lättanvänt verktyg för att hantera grafikdrivrutiner. Det identifierar grafikkort, installerar drivrutiner, byter drivrutinslösning och kan automatiskt återställa drivrutinen.',
'Congratulations, you have switched to %1, please reboot to take effect.':'Du har bytt till %1. Starta om datorn för att ändringen ska börja gälla.',
'Submit Feedback':'Skicka återkoppling',
'Updating the driver, please wait...':'Uppdaterar drivrutinen. Vänta…',
'Deepin Graphics Driver Manager':'Deepins hanterare för grafikdrivrutiner',
'Deepin Graphics Driver Manager is a compact and easy  to use graphics driver managing tool.':'Deepins hanterare för grafikdrivrutiner är ett kompakt och lättanvänt verktyg för att hantera grafikdrivrutiner.',
}
assert len(rows)==54,len(rows)
missing=sorted({r['source'] for r in rows}-M.keys())
assert not missing,missing
for r in rows:
 r['target']=M[r['source']];r['review_status']='reviewed-locally-unpublished'
 r['review_note']='Transifex project archived; no upstream write.'
 for ph in ('%1','%2'):
  assert (ph in r['source'])==(ph in r['target']),(r['source'],r['target'],ph)
(D/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
header='''msgid ""
msgstr ""
"Project-Id-Version: Deepin Graphics Driver Manager\\n"
"Report-Msgid-Bugs-To: \\n"
"POT-Creation-Date: 2026-12-08 00:00+0000\\n"
"PO-Revision-Date: 2026-12-08 00:00+0000\\n"
"Last-Translator: Yeager Swedish Localization\\n"
"Language-Team: Swedish\\n"
"Language: sv\\n"
"MIME-Version: 1.0\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
"Plural-Forms: nplurals=2; plural=(n != 1);\\n"
'''
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n"\n"')+'"'
out=[header]
for r in rows:
 context=f"{r['resource_name']} | {r.get('context') or ''} | {r['id']}"
 out += [f"#. {r['resource_name']} — {r.get('context') or 'utan kontext'}; Transifex ID: {r['id']}",f'msgctxt {q(context)}',f'msgid {q(r["source"])}',f'msgstr {q(r["target"])}','']
(D/'deepin-graphics-driver-manager-reviewed.sv.po').write_text('\n'.join(out),encoding='utf-8')
(D/'reviewed-words.txt').write_text('\n'.join(r['target'].replace('\n',' ') for r in rows)+'\n',encoding='utf-8')
print('reviewed',len(rows),'all empty prior; reused 43 older suggestions plus 11 new rows')
