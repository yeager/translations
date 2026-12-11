import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b017-candidates.json',encoding='utf-8'))
fixes={
'prefs_logs_summary':('Loggar kan innehålla känslig information. Det är användarens eget ansvar att dela dem med andra','”Eget ansvar” är idiomatiskt och pronomenet syftar tydligt på loggarna.'),
'scoped_storage_wizard_intro':('Appen har uppdaterats. Den här uppdateringen flyttar dina filer till en säkrare plats på enheten. Den här engångsmigreringen av data krävs och kan ta en minut eller längre.','”Upp till en minut eller mer” är oidiomatiskt; den nya formuleringen uttrycker samma tidsåtgång naturligt.'),
'scoped_storage_wizard_not_enough_space_warning':('⚠️ Det finns för närvarande begränsat med ledigt utrymme på enheten. Vissa filer kanske inte kan migreras. Kontrollera efteråt att alla filer du har laddat ned fortfarande finns kvar på enheten.','Förtydligar att kontrollen gäller att nedladdade filer finns kvar efter migreringen.'),
'scoped_storage_wizard_title':('Ökad säkerhet för dina filer','”Ökad säkerhet” är naturligare svenska för den här rubriken.'),
}
for r in rows:
 f=fixes.get(r['key'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==4
json.dump(rows,open(D/'existing-audit-b017-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Android','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['key']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; translation id: '+r['translation_id'];po.append(e)
po.save(str(D/'existing-audit-b017.sv.po'))
(D/'existing-audit-b017-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
