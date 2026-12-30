import polib
from pathlib import Path
p=Path(__file__).resolve().parent
src=polib.pofile(str(p/'source-js.po'))
sv=[
'Tillgängliga %s',
'Här visas tillgängliga %s. Välj några i rutan nedan och klicka sedan på pilen ”Välj” mellan rutorna.',
'Skriv i rutan för att filtrera listan över tillgängliga %s.',
'Filtrera','Välj alla','Klicka för att välja alla %s på en gång.','Välj','Ta bort','Valda %s',
'Här visas valda %s. Välj några i rutan nedan och klicka sedan på pilen ”Ta bort” mellan rutorna.',
'Ta bort alla','Klicka för att ta bort alla valda %s på en gång.','%(sel)s av %(cnt)s valda',
'Du har osparade ändringar i enskilda redigerbara fält. Om du kör en åtgärd försvinner ändringarna.',
'Du har valt en åtgärd men har ännu inte sparat ändringarna i de enskilda fälten. Klicka på OK för att spara. Du behöver sedan köra åtgärden igen.',
'Du har valt en åtgärd utan att ändra några enskilda fält. Du letar förmodligen efter knappen Kör snarare än knappen Spara.',
'Obs! Du ligger %s timme före servertiden.','Obs! Du ligger %s timme efter servertiden.',
'Nu','Välj en tid','Välj en tid','Midnatt','Kl. 6','Mitt på dagen','Kl. 18','Avbryt','I dag','Välj ett datum','I går','I morgon',
'Januari','Februari','Mars','April','Maj','Juni','Juli','Augusti','September','Oktober','November','December',
's','m','t','o','t','f','l','Visa','Dölj','%s app tillagd','Lägg till','Ett fel uppstod när den skulle tas bort: %s',
'Ta bort skärmbild','Vill du ta bort den här skärmbilden från paketet?','Ta bort presentationsbild',
'Vill du ta bort presentationsbilden från paketet?','Ta bort version','Vill du ta bort den här versionen från paketet?',
'Bekräfta','Tillagd','Här kan du bara ladda upp bilder.','Laddar upp %s fil…','Försök dra och släppa igen!'
]
assert len(src)==len(sv),(len(src),len(sv))
import re
for e,t in zip(src,sv):
 assert re.findall(r'%\([^)]+\)[a-z]|%[a-z]',e.msgid)==re.findall(r'%\([^)]+\)[a-z]|%[a-z]',t),(e.msgid,t)
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy']
 if e.msgid_plural:
  plural={
   12:('Valda: %(sel)s av %(cnt)s','Valda: %(sel)s av %(cnt)s'),
   16:('Obs! Du ligger %s timme före servertiden.','Obs! Du ligger %s timmar före servertiden.'),
   17:('Obs! Du ligger %s timme efter servertiden.','Obs! Du ligger %s timmar efter servertiden.'),
   51:('%s app tillagd','%s appar tillagda'),
   63:('Laddar upp %s fil…','Laddar upp %s filer…'),
  }
  forms=plural[list(src).index(e)]
  e.msgstr='';e.msgstr_plural=dict(enumerate(forms))
src.save(str(p/'repomaker-javascript.sv.po'))
