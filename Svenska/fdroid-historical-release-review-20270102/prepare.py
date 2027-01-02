from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
664:[('innan det installeras från F-Droid','innan den installeras från F-Droid')],
669:[('rulla till den aktuella låten i kön','rulla fram till den aktuella låten i kövyn')],
672:[('Fönster i fritt format','Friformsfönster')],
673:[('Den förbättrar valet av datakälla och datakällorna som insticksmoduler, lägger till höjd för alla standardplatser och ett gränssnitt för höjd, en egen åtgärd vid långt tryck, många nya behörigheter och en _världskarta som visar dag, natt och månsken_.','Valet av datakälla och datakällorna i form av insticksmoduler har förbättrats. Alla standardplatser får höjduppgifter och det finns ett gränssnitt för att ange höjd, en egen åtgärd vid långt tryck, många nya behörigheter och en _världskarta som visar dag, natt och månsken_.')],
675:[('fälla ihop och expandera text med innehållsvarning i inlägg','fälla ihop och visa text i inlägg med innehållsvarning')],
679:[('användare med hög raderingsandel','användare vars uppladdningar ofta raderas')],
681:[('ytterligare en export för kalenderbokade möten','ytterligare ett exportalternativ för kalenderposter')],
684:[('originalupplösningen samt halv och en fjärdedels upplösning','originalupplösningen samt halva och en fjärdedel av den upplösningen')]
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
