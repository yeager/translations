import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());review=[];changes=[]
fixes={
1702:('  hotkey.session.savedgames.delete – Ta bort det markerade sparade spelet och fråga om bekräftelse','Uses natural Swedish for a confirmation prompt.'),
1710:('Tryck på %(hotkey)s för att komplettera spelarnamn automatiskt.','Improves the word order and avoids the clumsy “automatiskt komplettera spelarnamn”.'),
1712:('Version: %(buildDate)s (%(version)s)','Uses the ordinary Swedish UI label for build/version information.'),
1731:('Ingen vinnare utses, även om alla spelare besegras.','Replaces awkward future/passive wording and clarifies the game context.'),
1735:('Stationera hjältar','Replaces the awkward compound “Hjältestationering” with a concise action label.'),
1742:('Spelare kan bilda allianser och förklara krig mot sina allierade.','Uses the idiomatic verb “bilda” and clarifies whose allies are meant.'),
1743:('Sista spelaren kvar','Replaces the literal calque “Sista man stående” with a natural, gender-neutral game-mode label.'),
1744:('Bara en spelare kan vinna matchen. Om de återstående spelarna är allierade fortsätter spelet tills bara en spelare återstår.','Corrects the passive “fortsätts matchen” and clarifies the referent.'),
1746:('Om en spelare vinner gör även spelarens allierade det. Om bara en allians återstår vinner den.','Avoids gendered pronouns and repeated “segrar”; makes the conditions concise.'),
1749:('Under den första minuten förblir övriga spelare neutrala.','Removes unnecessary future tense.'),
1750:({'one':'Övriga spelare förblir neutrala under %(min)s minut.','other':'Övriga spelare förblir neutrala under de första %(min)s minuterna.'},'Avoids redundant “första 1 minuten” in singular while preserving the duration placeholder and the plural’s ordinal meaning.'),
}
for i,r in enumerate(rows[1700:1750],1701):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; grammatik, spelterminologi, platshållare och interpunktion kontrollerade.'
 if i in fixes:
  value,rationale=fixes[i];after=value if isinstance(value,dict) else {'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against archived reviewed 0 A.D. manual PO and TM; identified and corrected prior awkward labels.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1701-1750.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1701,1750],'rows_reviewed':50,'previous_work_check':'Compared with github/yeager/translations/0AD/0ad-manual-sv-reviewed-20261011.po and current root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1701-1750.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1701-1750-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1701-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
