import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b019-candidates.json',encoding='utf-8'))
fixes={
'prefs_delete_local_files_summary':('Ta bort automatiskt nedladdade filer som inte är tillgängliga offline och som inte har använts på längre tid än den valda tidsgränsen.\nVald tid: %1$s','Gör den långa villkorssatsen tydligare och mer idiomatisk.'),
'clean_data_account_title':('Rensa lokal lagring','”Rensa” beskriver åtgärden bättre än ”ta bort” i den här dialogen.'),
'content_description_clean_account_storage':('Rensa kontots lagring','Genitivformen gör det tydligt vilken lagring som avses.'),
'content_description_image_previewed':('Förhandsvisad bild','Naturligare svensk benämning än ”Bild förhandsvisad”.'),
'content_description_add_new_content_expanded':('Alternativen för att lägga till innehåll visas','Beskriver tydligt det expanderade tillståndet för skärmläsare.'),
'content_description_edit_share':('Redigera delning','Återger att det är själva delningen som redigeras.'),
}
for r in rows:
 f=fixes.get(r['key'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b019-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Android','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['key']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; translation id: '+r['translation_id'];po.append(e)
po.save(str(D/'existing-audit-b019.sv.po'))
(D/'existing-audit-b019-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
