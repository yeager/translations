import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b024-candidates.json',encoding='utf-8'))
fixes={
'Copy URL to clipboard':('Kopiera webbadressen till urklipp','”Webbadress” är en naturlig svensk benämning i den här knappen.'),
'timeout':('tidsgräns','Översätter nätverksfelet till korrekt svensk term.'),
'Directory not accessible on client, permission denied':('Katalogen är inte åtkomlig från klienten: behörighet saknas','Rättar den oidiomatiska feltexten och gör orsaken tydlig.'),
'»%1« should be a folder but is not.':('»%1« ska vara en mapp, men är det inte.','”Ska vara” återger ett krav/förväntat filobjekt bättre än ”borde vara”.'),
'»%1« is not readable.':('»%1« går inte att läsa.','Enklare och könsneutralt uttryck för läsbehörighet.'),
'»%1« is not writable.':('»%1« går inte att skriva till.','Enklare, könsneutralt uttryck som bevarar filplatshållarens plats och meningspunktuation.'),
'Sync Activity':('Synkroniseringsaktivitet','Översätter rubriken i stället för att göra den till en uppmaning.'),
'Switching VFS mode on folder »%1«':('Byter VFS-läge för mappen »%1«','Naturligare svensk statusrad.'),
'The folder »%1« was created but was excluded from synchronization previously. Data inside it will not be synchronized.':('Mappen »%1« skapades, men var tidigare undantagen från synkronisering. Innehållet i den synkroniseras inte.','”Undantagen från” är naturligare svenska än ”exkluderades”.'),
'The file »%1« was created but was excluded from synchronization previously. It will not be synchronized.':('Filen »%1« skapades, men var tidigare undantagen från synkronisering. Den synkroniseras inte.','”Undantagen från” är naturligare svenska än ”exkluderades”.'),
}
plural_fixes={
'»%1« and %n other file(s) have been removed.':('»%1« och ytterligare %n fil har tagits bort.','»%1« och ytterligare %n filer har tagits bort.','Anpassar substantivets numerus till singular- och pluralformen.'),
'»%1« and %n other file(s) have been added.':('»%1« och ytterligare %n fil har lagts till.','»%1« och ytterligare %n filer har lagts till.','Anpassar substantivets numerus till singular- och pluralformen.'),
'»%1« and %n other file(s) have been updated.':('»%1« och ytterligare %n fil har uppdaterats.','»%1« och ytterligare %n filer har uppdaterats.','Anpassar substantivets numerus till singular- och pluralformen.'),
'»%1« has been renamed to »%2« and %n other file(s) have been renamed.':('»%1« har bytt namn till »%2« och ytterligare %n fil har bytt namn.','»%1« har bytt namn till »%2« och ytterligare %n filer har bytt namn.','Anpassar substantivets numerus till singular- och pluralformen.'),
'»%1« has been moved to »%2« and %n other file(s) have been moved.':('»%1« har flyttats till »%2« och ytterligare %n fil har flyttats.','»%1« har flyttats till »%2« och ytterligare %n filer har flyttats.','Anpassar substantivets numerus till singular- och pluralformen.'),
'»%1« and %n other file(s) have sync conflicts.':('»%1« och ytterligare %n fil har en synkroniseringskonflikt.','»%1« och ytterligare %n filer har synkroniseringskonflikter.','Anpassar substantiv och konfliktform till pluralmängden.'),
'»%1« and %n other file(s) could not be synced due to errors. See the log for details.':('»%1« och ytterligare %n fil kunde inte synkroniseras på grund av fel. Se loggen för mer information.','»%1« och ytterligare %n filer kunde inte synkroniseras på grund av fel. Se loggen för mer information.','Anpassar substantivets numerus till singular- och pluralformen.'),
}
corrected=0
for r in rows:
 forms=dict(r['target_forms']);comment=None
 if r['source'] in plural_fixes:
  one,other,comment=plural_fixes[r['source']];forms={'one':one,'other':other}
 elif r['source'] in fixes:
  target,comment=fixes[r['source']];forms={'other':target}
 if comment:
  r['reviewed_target_forms']=forms;r['reviewed_target']=forms.get('other','');r['comment']=comment;r['action']='corrected';corrected+=1
 else:
  r['reviewed_target_forms']=forms;r['reviewed_target']=forms.get('other','');r['comment']='Granskad rad för rad, inklusive pluralformer; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and corrected==17,(len(rows),corrected)
json.dump(rows,open(D/'existing-audit-b024-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 if len(r['source_forms'])>1:
  e=polib.POEntry(msgid=r['source_forms']['one'],msgid_plural=r['source_forms']['other'],msgstr_plural={0:r['reviewed_target_forms']['one'],1:r['reviewed_target_forms']['other']},msgctxt=r['translation_id'])
 else:e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['translation_id'])
 e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; key: '+str(r['key']);po.append(e)
po.save(str(D/'existing-audit-b024.sv.po'))
(D/'existing-audit-b024-targets.txt').write_text('\n'.join(v for r in rows for v in r['reviewed_target_forms'].values())+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',corrected,'plural rows',sum(len(r['source_forms'])>1 for r in rows))
