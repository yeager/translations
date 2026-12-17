import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); sel=rows[600:650]
fixes={
601:('Tid till havsnivåhöjning','Uses a concise, natural label for the time until sea level rises.'),
602:('Ange när vattennivån ska börja stiga.','Clarifies that the setting specifies when the water level starts rising.'),
605:('Antal minuter tills spelaren uppnår seger genom ett underverk','Uses a natural Swedish construction for winning by wonder.'),
609:('%(hotkey_civinfo)s / %(hotkey_structree)s: Visa civilisationsöversikten / byggnadsträdet\nDen senast öppnade vyn öppnas igen när du klickar.','Improves the sentence flow and makes clear that the last opened view reopens on click.'),
612:('Fortsätt vara redo','Uses idiomatic Swedish for remaining ready.'),
615:('Fortsätt vara redo även när spelinställningarna ändras.','Adds the definite form and uses natural Swedish.'),
617:('Återställ valda civilisationer till standardvalet (slumpmässigt).','Corrects the mistranslation “tillfälliga” (temporary) and clarifies random default selection.'),
618:('Återställ alla lag till standardinställningen.','Corrects the stray English “to” and the number agreement.'),
625:('Okänd spelare','Corrects unnecessary capitalization in a Swedish label.'),
640:('Fusk är aktiverat.','Uses singular neuter agreement for “fusk” as a feature/state.'),
641:('Rankat spel.','Uses the established competitive-gaming term and matches the source punctuation.'),
642:('Klicka för att växla till fliken %(name)s-inställningar.','Adds the missing word boundary and hyphen, and makes the tab action idiomatic.'),
649:('Spelet tillhör %(name)s','Avoids an unreliable Swedish genitive suffix after an arbitrary player name.'),
}
original_before={601:'Tid för höjning av havsnivån',602:'Välj tiden när vattnet börjar stiga.',605:'Antal minuter tills spelaren har vunnit Underverksseger',609:'%(hotkey_civinfo)s / %(hotkey_structree)s: Visa civilisationsöversikt / byggnadsträd\nSenast öppnad kommer att öppnas igen vid klick.',612:'Förbli redo',615:'Förbli redo även om spelinställningar ändras.',617:'Återställ alla civilisationer som har blivit valda till standardvärde (tillfälliga).',618:'Återställ alla lag to grundinställningarna.',625:'Okänd Spelare',640:'Fusk är aktiverade.',641:'Värderat spel.',642:'Klicka för att växla %(name)sinställningsfliken.',649:'%(name)ss spel'}
review=[]; changes=[]
for i,r in enumerate(sel,601):
 src=r['source'].get('other',''); before=original_before.get(i,r['target'].get('other',''))
 if i in fixes: after,reason=fixes[i]; decision='change' if after!=before else 'keep'
 else: after=before; reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.'; decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason}; review.append(item)
 if decision=='change': changes.append(item.copy())
(root/'line-review-0601-0650.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[601,650],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']: e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0601-0650.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[]; patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60); g.raise_for_status(); attrs=g.json()['data']['attributes']; live=(attrs.get('strings') or {}).get('other','')
 if live==x['after']:
  if attrs.get('reviewed') is not True:
   p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60); p.raise_for_status(); patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60); p.raise_for_status(); patches+=1
 else: raise RuntimeError(f'Preflight conflict at row {x["row"]}: {live!r}')
 g=s.get(url,timeout=60); g.raise_for_status(); attrs=g.json()['data']['attributes']; got=(attrs.get('strings') or {}).get('other','')
 if got!=x['after']: raise RuntimeError('Readback mismatch at row '+str(x['row']))
 if attrs.get('reviewed') is not True: raise RuntimeError('Reviewed status mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got}; rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0601-0650-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0601-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback)}))
