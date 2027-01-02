from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
317:[('språk- och regionkoder enligt BCP 47','språktaggar enligt BCP 47'),('värdena är läsbar text','värdena är läsbara texter')],
402:[('författarens eller författarnas webbplats','författarens eller författarnas webbplats')],
417:[('Den bör vara lätt att använda för människor. Maskinläsbar källkod hanteras i fältet _Repo_.','Adressen bör vara lätt för människor att använda. Adressen till källkoden i maskinläsbart format anges i fältet _Repo_.')],
437:[('En kort sammanfattning av vad appen är.','En kort beskrivning av vad appen gör.'),('panelvyerna','rutnätsvyerna')],
441:[('ett ”.”','tecknet `.`')],
460:[('Platsen för binärfiler som används vid verifiering.','Platsen för de binärfiler som används vid verifieringen.')],
463:[('versionsbunden','specifik för versionen')],
605:[('så önskas inga nya versioner','så vill man inte ha nya versioner')],
619:[('med versionskoder beräknade genom respektive matematiska operation','med versionskoder som beräknas med var och en av de matematiska operationerna')],
625:[('för att slippa söka efter paketnamnet','för att hoppa över sökningen efter paketnamnet')],
648:[('den högsta version de kan,','den högsta version de kan rekommendera,')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 if before==e.msgstr: continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print(len(changes))
