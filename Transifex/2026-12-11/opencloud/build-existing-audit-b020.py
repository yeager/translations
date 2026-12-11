import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b020-candidates.json',encoding='utf-8'))
fixes={
'feedback_dialog_get_in_contact_description':('<![CDATA[ Diskutera i vårt <a href="%1$s"><b>GitHub-kodförråd</b></a>]]>','”Kodförråd” är en tydlig svensk benämning på repository.'),
'release_notes_title_enhanced_bottom_nav_bar':('Textetiketter har lagts till i navigeringsfältet','”Navigeringsfältet” är tydligare än ”nederkanten”.'),
'release_notes_subtitle_bottom_nav_bar':('Textetiketter har lagts till; som standard visar en aktiv markering vilket avsnitt som är valt i navigeringsfältet','Rättar den oidiomatiska ”aktiva standardindikatorn” och använder korrekt gränssnittsbenämning.'),
'Quit':('Avsluta','”Avsluta” är den etablerade svenska etiketten för Quit.'),
'Advanced configuration':('Avancerad konfiguration','Rättar stavfelet ”Advancerad”.'),
'Configure files download:':('Konfigurera nedladdning av filer:','Rättar särskrivningen och gör etiketten naturlig.'),
'Restore default value':('Återställ standardvärdet','Svenskans sammansatta ord skrivs ihop.'),
}
for r in rows:
 f=fixes.get(r['key'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b020-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Android and Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['key']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; translation id: '+r['translation_id'];po.append(e)
po.save(str(D/'existing-audit-b020.sv.po'))
(D/'existing-audit-b020-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
