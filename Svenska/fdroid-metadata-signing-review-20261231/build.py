from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-building-apps-review-20261231/website-docs.sv.po'))
rules={
265:[('den senaste tillgängliga byggda och signerade versionen','den senaste tillgängliga versionen som har byggts och signerats')],
268:[('Signeringsnyckeln är det avgörande sättet att säkert identifiera','Signeringsnyckeln är avgörande för att säkert identifiera')],
269:[('Bara att hålla datorn utom offentlig insyn','Enbart det faktum att datorn hålls utom offentlig insyn')],
283:[('med löstagbar Wi-Fi-maskinvara som inte behöver binära blobbar','som har löstagbar Wi-Fi-maskinvara och inte kräver binära blobbar')],
287:[('den fysiska plats där','den fysiska platsen där')],
293:[('Ett säkerhetsskåp som står emot verktyg för nätanslutna kodsigneringsservrar','Ett säkerhetsskåp som står emot angrepp med verktyg, avsett för nätanslutna kodsigneringsservrar')],
309:[('en ”map” eller ”dictionary”','en mappning (”map” eller ”dictionary”)'),('nyckel/värde-par','nyckel–värde-par')],
311:[('nyckel/värde-par','nyckel–värde-par')],
317:[('värdena är läsbar text','värdena är läsbara texter')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(260,330)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
