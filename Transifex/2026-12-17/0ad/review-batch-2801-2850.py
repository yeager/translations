import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={
2803:('Inga sparade spel hittades.','Naturligare och konsekvent form med “sparade spel”.'),2805:('Visa sparfiler som är kompatibla med den här versionen','Gör tydligt vad som filtreras; “saved games” är sparfiler.'),2812:('Språkvariant:','UI-begreppet locale avser språkvariant.'),2815:('ogiltig språkvariant','Översätter “locale” med begriplig svensk term.'),2817:('Skriftsystem:','Översätter “script” i språk-/locale-kontext, inte programspråkskod.'),2818:('Valfri fyrbokstavskod för skriftsystemet efter språkkoden (enligt ISO 15924)','Rättar grammatik och termen för script code.'),2819:('Variant (används inte):','Svensk parentesfras.'),2821:('Nyckelord (används inte):','Svensk parentesfras.'),2822:('Resulterande språkvariant:','Använder konsekvent termen språkvariant.'),2823:('Ordboksfiler som används:','Plural eftersom flera ordboksfiler kan användas.'),2828:('Alla kartor utom sjö- och demokartor.','Idiomatisk svensk uppräkning.'),2830:('Kartor där spelarna behöver skepp för att nå fienden.','Återger funktionaliteten idiomatiskt.'),2832:('Kartorna går inte att spela; de är bara avsedda för demonstration.','Rättar den grammatiskt felaktiga konstruktionen.'),2834:('Kartor som är helt nya i den här spelversionen.','Naturligare svensk ordföljd.'),2835:('Bäst för flerspelarläge','Skriver ut MP i stället för en oklar förkortning.'),2836:('Kartor som rekommenderas för flerspelarläge.','Använder samma term som kategorinamnet.'),2837:('Manuskartor','Svensk term som beskriver kartor med skriptade händelser.'),2838:('Kartor med förprogrammerade händelser där fiendeenheter kan dyka upp.','Översätter “spawn” naturligt och bevarar osäkerheten i “potentially”.'),2840:('Alla kartor av den valda karttypen.','Rättar sammansättningen “maptype”.'),2841:('Kartbläddrare','Etablerad och begriplig UI-term; behålls.'),2844:('%(hotkey)s: Stäng kartbläddraren och ta bort markeringen.','“Discard the selection” avser att kasta markeringen; åtgärdsverb hålls konsekvent.'),2847:('Sök efter karta:','Naturligare svensk fältetikett.'),2848:('Kartfilter:','Etablerad svensk term; behålls.'),2849:('Välj en slumpmässig karta','Naturligare ordföljd.'),2850:('Välj','Korrekt knapptext i kartbläddraren, till skillnad från “Markera” som används för snabbtangenter.')}
old=polib.pofile('/home/yeager/.codex/worktrees/0ad-review/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po')
review=[];changes=[];targets=[]
for i,r in enumerate(rows[2800:2850],2801):
 src=r['source'];before=r['target'];after=dict(before);note='Radgranskad mot källtext, tidigare svensk 0 A.D.-översättning och TM.'
 if i in fixes: after['other'],note=fixes[i]
 ctx=r.get('context') or '';m=[e for e in old if e.msgid==src.get('other','') and (e.msgctxt or '')==ctx]
 if not m:m=[e for e in old if e.msgid==src.get('other','')]
 prev={'other':m[0].msgstr} if m and m[0].msgstr else before
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'previous_review_forms':prev,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':note,'previous_work_check':'Compared against archived github/yeager/translations reviewed PO and current root TM.'}
 review.append(x);targets.extend(after.values())
 if after!=before:changes.append(x)
(root/'line-review-2801-2850.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[2801,2850],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO and root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review: po.append(polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other','')))
po.save(str(root/'batch-2801-2850.sv.po'));(root/'batch-2801-targets.txt').write_text('\n'.join(targets)+'\n')
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']: raise RuntimeError(f"Snapshot conflict row {x['row']}")
for x in changes:
 p=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes']
 if (a.get('strings') or {})!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=a.get('strings') or {};rows[x['row']-1]['reviewed_flag']=True
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
read=[]
for i,r in enumerate(rows[2800:2850],2801):
 g=s.get(base+r['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=r['target'] or a.get('reviewed') is not True:raise RuntimeError(f'Live verification failed row {i}')
 read.append({'row':i,'translation_id':r['translation_id'],'live_forms':got,'target_matches_snapshot':True,'reviewed':True})
(root/'batch-2801-2850-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_snapshot':50,'reviewed_true':50,'rows':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'live_verified':len(read),'reviewed_true':len(read)},ensure_ascii=False))
