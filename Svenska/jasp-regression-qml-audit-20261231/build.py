import json,polib
from pathlib import Path
units=json.loads(Path('live-units.json').read_text())
fixes={
205832546:"Välj vilken typ av residualer som ska läggas till. Råa residualer är skillnaderna mellan observationerna och modellens prediktioner. Varje standardiserad residual delas med en skattning av sin standardavvikelse (rstandard()). Varje studentiserad residual delas med en väntevärdesriktig skattning av sin standardavvikelse, beräknad genom att anpassa modellen på nytt utan den aktuella observationen (rstudent()).",
205832780:"Visar ett Q–Q-diagram där de modellvägda prediktionerna jämförs med residualerna.",
205832825:"Visar ett Q–Q-diagram där de modellvägda prediktionerna jämförs med residualerna.",
}
p=polib.POFile()
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
changes=[]
for u in units:
 assert len(u['source'])==len(u['target'])==1
 t=fixes.get(u['id'],u['target'][0])
 p.append(polib.POEntry(msgid=u['source'][0],msgstr=t,msgctxt='Weblate unit '+str(u['id'])))
 if u['id'] in fixes:
  changes.append({'id':u['id'],'source':u['source'][0],'before':u['target'][0],'after':t})
assert len(changes)==len(fixes)
p.save('catalog.po')
Path('changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print(len(p),'strings;',len(changes),'changes')
