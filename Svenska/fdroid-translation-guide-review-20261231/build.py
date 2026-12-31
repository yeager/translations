from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-review-process-review-20261231/website-docs.sv.po'))
rules={
1937:[('vår procedur för borttagning','vår rutin för borttagning')],
1940:[('Vissa appar som distributören tillhandahåller','Vissa appar som publiceras nedströms'),('Distributören ansluter inte','Den som distribuerar apparna ansluter inte'),('mot distributören','mot distributören')],
1943:[('Uppgifter som berör den personliga integriteten maskeras','Integritetskänsliga uppgifter maskeras')],
1946:[('Tredjepartsförråd','Förråd från tredje part')],
1957:[('den lokalanpassning du vill lägga till','de språk- och regionsinställningar du vill lägga till')],
1962:[('minst 70 % komplett','minst 70 % färdig')],
1967:[('krävs följande','krävs följande:')],
1974:[('så kallade lokaler','så kallade språk- och regionsinställningar')],
1985:[('För att hantera flera uppdateringar','För att hantera flera uppdateringar')],
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if i==1985:
  e.msgstr='För att hantera flera uppdateringar i metadata samtidigt kan det vara praktiskt att köra `fdroid update --interactive`. Det kontrollerar alla appar i förrådet. När uppdateringar behövs får du välja att redigera metadata (E), ignorera uppdateringen (I) eller avsluta (Q).'
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1936,1986)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
