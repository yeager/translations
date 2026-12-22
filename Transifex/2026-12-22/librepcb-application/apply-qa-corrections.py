import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'))
fixes=[]
def fix(source,new,context=None,reason=''):
 matches=[r for r in rows if r['source_forms'].get('other')==source and (context is None or r.get('context')==context)]
 for r in matches:
  old=r['target_forms'].get('other','')
  if old!=new:
   fixes.append({'id':r['id'],'target_id':r['target_id'],'source':source,'context':r.get('context'),'old':old,'new':new,'reason':reason})
 return len(matches)
# Verified interface and terminology issues from l10n-lint, svlang, Hunspell and the electronics terminology check.
fix('None (no text)','Ingen text','CmpSigPinDisplayType','Remove an awkward duplicate and preserve the no-label meaning.')
fix('Hidden Grab Areas','Dolda greppområden','ColorRole','Use the same Swedish compound as Grab Areas.')
fix('Vias','Vior','ColorRole','Use attested Swedish PCB plural.')
fix('Stop Mask Top','Lödmask, ovansida','ColorRole','Use the established Swedish PCB term.')
fix('Stop Mask Bottom','Lödmask, undersida','ColorRole','Use the established Swedish PCB term.')
fix('Give Feedback && Get Support','Lämna återkoppling && få hjälp','EditorCommandSet','Replace English wording with natural Swedish.')
fix('ERROR: Unknown extension \'%1\'.',"FEL: Okänt filnamnstillägg '%1'.",'CommandLineInterface','Restore missing placeholder and source punctuation.')
fix("  - Minified '%1' from %2 to %3 bytes",'  - Minifierad "%1" från %2 till %3 byte','CommandLineInterface','Preserve indentation in CLI output.')
fix("Unsupported image file format '%1'. Supported formats are: %2","Bildfilformatet '%1' stöds inte. Format som stöds är: %2",'Image','Preserve the label colon.')
fix('NOTE','OBS','librepcb\\:\\:FileFormatMigration','Avoid adding a terminal exclamation not present in source.')
fix('Finished: %1 of %2 element(s) imported','Slutfört: %1 av %2 element importerades','librepcb\\:\\:eagleimport\\:\\:EagleLibraryImport:Placeholders are numbers','Match source terminal punctuation.')
fix('Finished: %1 of %2 element(s) imported','Slutfört: %1 av %2 element importerades','librepcb\\:\\:kicadimport\\:\\:KiCadLibraryImport:Placeholders are numbers','Match source terminal punctuation.')
fix('Bottom Solder Paste\n(Bottom Stencil):','Lödpasta, undersida\n(undre schablon):','librepcb\\:\\:editor\\:\\:GerberExcellonOutputJobWidget','Preserve source line break and use correct terminology.')
fix('Top Solder Paste\n(Top Stencil):','Lödpasta, ovansida\n(övre schablon):','librepcb\\:\\:editor\\:\\:GerberExcellonOutputJobWidget','Preserve source line break and use correct terminology.')
fix('Permanently hide this message.\nThis can be reverted in the workspace settings dialog.','Dölj meddelandet permanent.\nDet kan återställas i dialogrutan för arbetsytans inställningar.','librepcb\\:\\:editor\\:\\:MessageWidget','Preserve source line break.')
fix('Preferred Languages:\n(Highest priority at top)','Föredragna språk:\n(Högsta prioritet överst)','librepcb\\:\\:editor\\:\\:ProjectSetupDialog','Preserve label punctuation and line break.')
fix('Preferred Languages:\n(Highest priority at top)','Föredragna språk:\n(Högsta prioritet överst)','librepcb\\:\\:editor\\:\\:WorkspaceSettingsDialog','Preserve label punctuation and line break.')
fix('You have removed the write protection. Keep in mind: With great power comes great responsibility!','Du har tagit bort skrivskyddet. Kom ihåg: med stor makt följer stort ansvar!','ui\\:\\:BreakingChangesMessageBanner','Preserve the colon and terminal exclamation.')
fix('If marked as required, an ERC error is raised when this gate is not placed in the schematics','Om logikporten är obligatorisk uppstår ett ERC-fel när den inte placeras i schemat','ui\\:\\:ComponentGateListItem','Do not add terminal punctuation absent from source.')
fix("If you add or remove any signals, don't forget to update the pinout afterwards (on the next step)!",'Om du lägger till eller tar bort signaler ska du komma ihåg att uppdatera stifttilldelningen i nästa steg!','ui\\:\\:ComponentSignalsEditorTab','Preserve source terminal exclamation.')
fix('Put library under the Public Domain License CC0-1.0\\n(mandatory to publish it on librepcb.org)','Licensiera biblioteket under Public Domain License CC0-1.0\\n(krävs för publicering på librepcb.org)','ui\\:\\:CreateLibraryTab','Preserve the literal escaped newline sequence from source.')
fix("Themal Gap:",'Termiskt avstånd:','librepcb\\:\\:editor\\:\\:BoardPlanePropertiesDialog','Translate the PCB thermal clearance label; source contains a typo.')
# Preserve every explicit source line break in multiline dialog messages.
multiline={
'This library element was created with a newer application version.\nYou need at least LibrePCB %1 to open it.\n\n%2':'Det här bibliotekselementet skapades med en nyare programversion.\nDu behöver minst LibrePCB %1 för att öppna det.\n\n%2',
'If checked, circles will be imported as drills.\nIf unchecked (the default), circles will be imported as polygons.':'Om alternativet är markerat importeras cirklar som borrhål.\nOm det inte är markerat (standard) importeras cirklar som polygoner.',
'The import is currently in progress. Closing this window will abort it.\n\nDo you really want to close it?':'Importen pågår. Om du stänger fönstret avbryts den.\n\nVill du verkligen stänga det?',
"An operation is currently in progress. Closing this window will abort it.\n\nDo you really want to close it?":"En åtgärd pågår. Om du stänger fönstret avbryts den.\n\nVill du verkligen stänga det?",
"The library '%1' contains unsaved changes.\nDo you want to save them before closing it?":"Biblioteket '%1' innehåller osparade ändringar.\nVill du spara dem innan du stänger det?",
"The package '%1' contains unsaved changes.\nDo you want to save them before closing it?":"Kapslingen '%1' innehåller osparade ändringar.\nVill du spara dem innan du stänger den?",
'<p>LibrePCB stores settings, libraries and (optionally) projects in a directory called <i>workspace</i>.</p>\n<p>Workspaces are platform independent, so they can be used across different operating systems.</p>':'<p>LibrePCB lagrar inställningar, bibliotek och, om du vill, projekt i en katalog som kallas <i>arbetsyta</i>.</p>\n<p>Arbetsytor är plattformsoberoende och kan användas med olika operativsystem.</p>',
'Bottom Solder Paste\n(Bottom Stencil):':'Lödpasta, undersida\n(undre schablon):',
'Top Solder Paste\n(Top Stencil):':'Lödpasta, ovansida\n(övre schablon):',
'Permanently hide this message.\nThis can be reverted in the workspace settings dialog.':'Dölj meddelandet permanent.\nDet kan återställas i dialogrutan för arbetsytans inställningar.',
'Preferred Languages:\n(Highest priority at top)':'Föredragna språk:\n(Högsta prioritet överst)',
}
for src,new in multiline.items():
 matches=[r for r in rows if r['source_forms'].get('other')==src]
 for r in matches:
  old=r['target_forms'].get('other','')
  if old!=new:
   fixes.append({'id':r['id'],'target_id':r['target_id'],'source':src,'context':r.get('context'),'old':old,'new':new,'reason':'Preserve source line breaks and improve Swedish wording.'})
fix(' • And %1 more files!',' • Och %1 fler filer!','librepcb\\:\\:editor\\:\\:OutputJobsDialog','Preserve leading spacing and the source exclamation.')
# Make buss + segment explicit with a hyphen, per established project review policy.
for r in rows:
 old=r['target_forms'].get('other','')
 new=old.replace('busssegmentelement','buss-segmentelement').replace('busssegment','buss-segment')
 if new!=old:
  fixes.append({'id':r['id'],'target_id':r['target_id'],'source':r['source_forms'].get('other'),'context':r.get('context'),'old':old,'new':new,'reason':'Avoid a run of three identical letters in this compound, as requested.'})
# Avoid duplicates caused by the generic multiline and explicit label rules.
uniq={x['id']:x for x in fixes}
fixes=list(uniq.values())
(D/'corrections-proposed.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2))
print('proposed',len(fixes))
for x in fixes: print(x['context'],repr(x['old']),'->',repr(x['new']))
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
url='https://rest.api.transifex.com/resource_translations'
receipts=[]
for start in range(0,len(fixes),25):
 batch=fixes[start:start+25]
 payload={'data':[{'id':x['target_id'],'type':'resource_translations','attributes':{'strings':{'other':x['new']}}} for x in batch]}
 rr=s.patch(url,json=payload,timeout=60)
 if not rr.ok: raise RuntimeError(f'API PATCH {rr.status_code}: {rr.text[:1000]}')
 receipts.append({'batch':start//25+1,'count':len(batch),'response':rr.json()})
(D/'corrections-api-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2))
# Freshly read the whole resource back from the API.
all_data=[]; u=url; params={'filter[resource]':'o:librepcb:p:librepcb-application:r:librepcb','filter[language]':'l:sv'}
while u:
 rr=s.get(u,params=params if '?' not in u else None,timeout=60); rr.raise_for_status(); d=rr.json(); all_data.extend(d.get('data',[])); u=d.get('links',{}).get('next'); params=None
actual={x['id']:x.get('attributes',{}).get('strings',{}).get('other','') for x in all_data}
readback=[]
for x in fixes:
 val=actual.get(x['target_id'])
 readback.append({'id':x['id'],'source':x['source'],'old':x['old'],'expected':x['new'],'actual':val,'match':val==x['new']})
(D/'corrections-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2))
print('readback',sum(x['match'] for x in readback),'/',len(readback))
if not all(x['match'] for x in readback): raise SystemExit('API readback mismatch')
